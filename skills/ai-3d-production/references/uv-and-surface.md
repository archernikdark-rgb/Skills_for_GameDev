# UVs, texture maps and detail transfer

## UV for the receiving surface

Identify the receiver, UV layer, target resolution and intended sharing (unique bake, mirrored/stacked islands, tiles or UDIMs). Preserve a working layout when editing an existing asset. Place seams along useful boundaries and away from continuous visible patterns. Allow texture space for salient areas at the actual viewing distance. Check relative texel density, orientation, stretch, padding in final pixels, and unintended overlap under the chosen sharing policy. Automatic unwrap gives a candidate layout.

Inspect the island layout and an actual checker on the model, especially narrow rims, bends and mismatched adjacent parts. Measure tails and localize outliers in addition to reporting an average. Compare UV corners on corresponding faces after an edit if preserving an existing layout matters. Mark missing correspondence as unknown. A raster overlap or coverage measurement only describes samples at the stated resolution and mask.

## Transfer high-poly detail

Use the agreed low mesh and its intended triangulation, split normals, tangent basis and UV map. Keep functional openings, silhouette and projecting rims in geometry. Preserve the high source, including materials and relief. Map each receiver to its donors. For thin skins, nested shells and close joints, isolate corresponding pairs or move donor and receiver together for projection. Check ray misses, wrong-side hits and samples from neighboring parts. Adjust the cage or projection distance locally when required. Inspect coverage before dilation or filling hides gaps.

Bake or author only the channels the material needs. Keep base color free of baked lighting unless that is the intended look. Treat normals, roughness and metalness as data. Check target tangent convention, normal Y direction, channel packing, alpha interpretation and color management. Choose padding for the final resolution and mip use. Verify image paths or embedded textures and actual shader connections after export.

## Verify the material

Compare high and low under matched light, then rotate the light to reveal inverted relief, faceting or tangent seams. Inspect critical regions at final texture resolution and target distance. Use the material on the actual mesh and inspect across UV seams and in deformed poses where appropriate. Correct coverage and in-range UVs can coexist with wrong projections or uneven scale. A later change to topology, triangle diagonals, normals or UVs can invalidate a tangent-space bake. Recheck the affected map and region before delivery.

For a named UV layer, [inspect_asset.py](../scripts/inspect_asset.py) accepts `--mesh NAME --uv LAYER` and optional `--texture-size WIDTH HEIGHT`. Read the reported UV bounds, collapsed triangles, stretch and the worst source polygon in context. Overlap, island padding, bake coverage and material appearance need separate evidence. Independent texture-first work is exploratory when no receiving asset exists. Establish scale, tiling and light response on simple samples and verify UV-dependent properties on the eventual receiver.
