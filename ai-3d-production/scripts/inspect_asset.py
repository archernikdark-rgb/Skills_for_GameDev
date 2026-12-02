"""Read-only scene measurements. Run with Blender in a disposable background process."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

import bmesh
import bpy
import numpy as np


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("asset", type=Path, help="Blender scene or glTF asset")
    parser.add_argument("--mesh", help="exact scene object name for mesh checks")
    parser.add_argument("--uv", help="exact UV layer on the specified mesh")
    parser.add_argument("--texture-size", nargs=2, type=int, metavar=("WIDTH", "HEIGHT"))
    parser.add_argument("--rig", help="exact armature object name")
    parser.add_argument("--bone", action="append", default=[], help="bone to sample (repeatable)")
    parser.add_argument("--vertex", type=int, action="append", default=[],
                        help="evaluated mesh index to sample (repeatable)")
    parser.add_argument("--frames", nargs="+", type=int, help="scene frames for motion samples")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if (args.uv or args.vertex) and not args.mesh:
        parser.error("--uv and --vertex require --mesh")
    if args.texture_size and (not args.uv or min(args.texture_size) < 1):
        parser.error("--texture-size requires --uv and positive dimensions")
    if args.bone and not args.rig:
        parser.error("--bone requires --rig")
    if bool(args.frames) != bool(args.vertex or args.bone):
        parser.error("supply --frames together with at least one --vertex or --bone")
    if any(index < 0 for index in args.vertex):
        parser.error("vertex indices start at zero")
    return args


def read_asset(path):
    path = path.resolve(strict=True)
    if path.suffix.lower() == ".blend":
        status = bpy.ops.wm.open_mainfile(filepath=str(path), use_scripts=False)
    elif path.suffix.lower() in (".gltf", ".glb"):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        status = bpy.ops.import_scene.gltf(filepath=str(path))
    else:
        raise ValueError("Expected a .blend, .gltf or .glb file")
    if "FINISHED" not in status:
        raise RuntimeError(f"Opening {path} returned {status}")


def scene_object(name, kind):
    obj = bpy.context.scene.objects.get(name)
    if obj is None or obj.type != kind:
        raise ValueError(f"Expected a scene {kind} named {name!r}")
    return obj


def mesh_counts(obj):
    mesh = obj.data
    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        counts = {
            "source_vertices": len(mesh.vertices),
            "source_faces_by_sides": dict(Counter(len(f.verts) for f in bm.faces)),
            "nonfinite_vertices": sum(not np.isfinite(v.co).all() for v in bm.verts),
            "vertices_without_faces": sum(not v.link_faces for v in bm.verts),
            "boundary_edges": sum(e.is_boundary for e in bm.edges),
            "wire_edges": sum(e.is_wire for e in bm.edges),
            "edges_over_two_faces": sum(len(e.link_faces) > 2 for e in bm.edges),
            "winding_conflicts": sum(e.is_manifold and not e.is_contiguous for e in bm.edges),
            "zero_area_faces": sum(f.calc_area() == 0 for f in bm.faces),
            "uv_layers": list(mesh.uv_layers.keys()),
        }
    finally:
        bm.free()
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    evaluated.calc_loop_triangles()
    counts["evaluated_triangles"] = len(evaluated.loop_triangles)
    return counts


def uv_metrics(obj, name, size):
    mesh = obj.data
    layer = mesh.uv_layers.get(name)
    if layer is None:
        raise ValueError(f"Mesh {obj.name!r} has no UV layer {name!r}")
    mesh.calc_loop_triangles()
    triangles = mesh.loop_triangles
    uv = np.empty((len(mesh.loops), 2), dtype=np.float32)
    layer.uv.foreach_get("vector", uv.ravel())
    uv = uv.astype(np.float64)
    loops = np.empty((len(triangles), 3), dtype=np.int32)
    triangles.foreach_get("loops", loops.ravel())
    vertices = np.empty_like(loops)
    triangles.foreach_get("vertices", vertices.ravel())
    coord = np.empty((len(mesh.vertices), 3), dtype=np.float32)
    mesh.vertices.foreach_get("co", coord.ravel())
    # Translation cancels in edge differences. Include object scale in density.
    points = coord.astype(np.float64) @ np.asarray(obj.matrix_world.to_3x3()).T
    uv_edges = np.diff(uv[loops], axis=1) * (size or (1, 1))
    edges = np.diff(points[vertices], axis=1)
    finite = np.isfinite(uv_edges).all(axis=(1, 2)) & np.isfinite(edges).all(axis=(1, 2))
    uv_area = np.zeros(len(triangles))
    area = np.zeros(len(triangles))
    uv_area[finite] = np.abs(np.linalg.det(uv_edges[finite]))
    area[finite] = np.linalg.norm(np.cross(edges[finite, 0], edges[finite, 1]), axis=1)
    valid = finite & (uv_area > 0) & (area > 0)
    finite_uv = uv[np.isfinite(uv).all(axis=1)]
    result = {
        "layer": name, "texture_size": size, "source_triangles": len(triangles),
        "uv_bounds": [finite_uv.min(axis=0).tolist(), finite_uv.max(axis=0).tolist()]
        if len(finite_uv) else None,
        "nonfinite_input_triangles": int((~finite).sum()),
        "collapsed_uv_on_finite_triangles": int((finite & (uv_area == 0)).sum()),
        "collapsed_geometry_on_finite_triangles": int((finite & (area == 0)).sum()),
        "measured_triangles": int(valid.sum()),
    }
    if valid.any():
        jacobian = np.linalg.solve(uv_edges[valid], edges[valid])
        singular = np.linalg.svd(jacobian, compute_uv=False)
        stretch = singular[:, 0] / singular[:, 1]
        worst = np.flatnonzero(valid)[np.argmax(stretch)]
        result.update(stretch_p95=float(np.percentile(stretch, 95)), stretch_max=float(stretch.max()),
                      worst_source_polygon=triangles[int(worst)].polygon_index)
        if size:
            density = np.sqrt(uv_area[valid] / area[valid])
            result["texels_per_world_unit_p05_p50_p95"] = np.percentile(density, [5, 50, 95]).tolist()
    return result


def sample_frames(mesh, rig, args):
    scene = bpy.context.scene
    samples = []
    for frame in args.frames:
        scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        sample = {"frame": frame}
        if args.bone:
            arm = rig.evaluated_get(graph)
            sample["bone_world_matrices"] = {
                name: np.asarray(arm.matrix_world @ arm.pose.bones[name].matrix).tolist()
                for name in args.bone
            }
        if args.vertex:
            obj = mesh.evaluated_get(graph)
            sample["vertex_world_positions"] = {
                index: list(obj.matrix_world @ obj.data.vertices[index].co) for index in args.vertex
            }
        samples.append(sample)
    return samples


def main():
    args = arguments()
    read_asset(args.asset)
    scene = bpy.context.scene
    mesh = scene_object(args.mesh, "MESH") if args.mesh else None
    rig = scene_object(args.rig, "ARMATURE") if args.rig else None
    result = {
        "asset": str(args.asset.resolve()), "blender": bpy.app.version_string,
        "scene": scene.name, "opening_frame": scene.frame_current,
        "fps": scene.render.fps / scene.render.fps_base,
    }
    if mesh is None and rig is None:
        result["objects_by_type"] = {
            kind: sorted(o.name for o in scene.objects if o.type == kind)
            for kind in sorted({o.type for o in scene.objects})
        }
        result["action_datablocks"] = sorted(bpy.data.actions.keys())
        result["image_datablocks"] = sorted(bpy.data.images.keys())
    if mesh:
        result["mesh"] = {"name": mesh.name, **mesh_counts(mesh)}
    if args.uv:
        result["uv"] = uv_metrics(mesh, args.uv, args.texture_size)
    if rig:
        anim = rig.animation_data
        action = anim.action if anim else None
        result["rig"] = {
            "name": rig.name, "bone_count": len(rig.data.bones),
            "active_action": action.name if action else None,
            "action_frame_range": list(action.frame_range) if action else None,
            "nla_tracks": [track.name for track in anim.nla_tracks] if anim else [],
            "armature_space_rest_matrices": {
                name: np.asarray(rig.data.bones[name].matrix_local).tolist() for name in args.bone
            },
        }
        if not args.bone:
            result["rig"]["bone_names"] = sorted(rig.data.bones.keys())
    if args.frames:
        result["samples"] = sample_frames(mesh, rig, args)
    print("AI3D " + json.dumps(result, allow_nan=False, ensure_ascii=False))


if __name__ == "__main__":
    main()
