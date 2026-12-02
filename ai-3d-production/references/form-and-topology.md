# Form and topology

## Establish the shape

Inspect the available views yourself. Locate the outer contour, landmarks, negative spaces, repeated elements, contact points and distinctive small details. Use reliable scale cues and ratios between landmarks. Account for perspective, crop and overlap. Mark unseen depth, back surfaces and ambiguous joins as inferred. With only a written brief, build from the supplied descriptions and identify what cannot be visually checked.

With external notes from any source, compare your reading with the consequential claims. Carry supported observations forward. Preserve explicit design directions even when they depart from the reference. Distinguish authored information about hidden construction from a visible measurement. For a material disagreement, explain the evidence and which surface, joint or proportion changes under each reading. When two materially different proportions fit, offer two matched blockouts, profile overlays or dimensioned sketches when useful. Let the user choose before detailed work depends on that choice. Minor, reversible inferences can be stated and tested directly.

For a requested part, establish its local axes, attachment profile and scale against the adjoining mass. Review the actual junction in context. For exploratory assembly from independently authored parts, test fit, transitions and change propagation on a small pair before promising the method for a whole asset.

## Fit image references inside Blender

Set up the images before shaping the mesh. For each useful view, crop the reference sheet into separate panels with original proportions. Put each panel into its own named camera as a background image with adjustable opacity and a foreground toggle. Default to perspective when shaping and judging form. Use a perspective camera to fit photos, portraits, and illustrated panels with uncertain projection. Labels such as “front” and “profile” describe direction. Use an orthographic camera or image empty for a genuinely orthographic drawing or an isolated dimension check. Review the same form in perspective before detailing and delivery. Pack the images or keep the referenced files with the .blend. Review aids should stay outside the rendered/exported asset.

Match camera position and orientation first, then fit the field of view and framing to distributed landmarks. Camera distance changes the apparent size of near and far features. Focal length at a fixed camera position changes framing. For an illustration without camera data, fit an approximate perspective camera to the observed depth cues and record remaining inconsistencies. Keep landmarks used to align the image distinct from features used to evaluate the fit. Avoid stretching a panel to make a single contour line up. Use approximate matching where illustrated views disagree or lack camera data. Once the camera and image are set, preserve them across modeling passes. Confirm changes in another informative view. If you must change the alignment, document it and regenerate the previous comparison in the new framing.

Model with the reference visible and toggle between reference, neutral geometry and a translucent overlay. Follow a concrete set of anchors and contours in every relevant view. Save an overlay or an aligned contour comparison from the blockout or first corrected pass. Review the actual evidence before detailing. Reopen the scene to check the packaged images and view assignments. Camera backgrounds are viewport guides. For review delivered as an image, capture the camera view or composite the neutral render and the same aligned reference without changing the framing.

## Build the high-poly source

Judge broad masses and characteristic spaces in reference-matched views before refining them. Check depth in a second view when available. Give a shell, opening or rim the thickness its silhouette and reflected light require. Place sections where curvature changes. Set bevel radius and supports from the intended cross-section and highlight at viewing distance. Rotate the model or a grazing light across junctions to reveal pinching and uneven curvature. Preserve useful profiles, curves, unapplied modifiers and separable bake donors in the editable source.

## Choose low-poly topology for the intended use

Inspect the high-poly and the target view or movement together. Mark where the mesh must carry silhouette, holes with visible depth, parallax, hard contact, folds or changing curvature. Surface normals and color can carry shallow detail inside that boundary. Use an existing construction mesh, local reconstruction, surface projection or a suitable retopology tool according to which features survive.

Space vertices farther apart across broad, quiet fields. At hole rims and narrow bridges, preserve both sides, wall thickness, turning points and continuity into the surrounding surface. Check the shape of individual openings and the angle of transitions from both sides. A total count can mask a closed hole in one panel and an extra hole in another. For a static arch, test clearance or contact where it has a function. For a flexible sheet, allow enough cross-sections through the bend and check its attachment in representative poses. Rigid plates can follow a joint without bending.

Choose face layout for shading, deformation, later subdivision and editability. Triangulated static fields can be appropriate. Place poles and changes in edge density away from sensitive bend lines or highlights when possible. Test a local simplification or Decimate result against the same silhouette, shading, openings and poses. Use the cost of the exported mesh, material primitives and target usage when deciding where further reduction is worthwhile.

## Verify the changed region

Inspect source polygons separately from evaluated or exported triangles. A wire shader displays render triangulation. Check finite coordinates, degenerate faces, winding, loose elements and unexpected boundaries. Test manifoldness where the part is expected to be closed. Inspect thin slivers, poles, T-junctions, self-intersection and contacts according to the construction. Intentional layered intersections and open hems need their own interpretation. Compare a close-up with the intended viewing distance. After a geometry change, revisit affected UVs, normals, weights or shape keys.

For reproducible measurements, run [inspect_asset.py](../scripts/inspect_asset.py) from the skill directory in background Blender:

```sh
blender -b --disable-autoexec --python-exit-code 1 -P scripts/inspect_asset.py -- model.blend
```

This lists scene objects by type, including editable curves and attachment markers. Supply a .gltf or .glb to inspect a clean Blender import. The line beginning with `AI3D ` contains the JSON result. Add `--mesh NAME` for one mesh or use `--help` after `--` to see other measurements. Source counts describe the mesh datablock. Evaluated triangle counts describe the opening frame. Imported seams may split vertices, and the importer can add helper objects. Check visibility and construction directly before classifying an open edge or extra object as a defect. For assets dependent on script-driven evaluation, confirm that the inspection process reproduces the intended pose.
