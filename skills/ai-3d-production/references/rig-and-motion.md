# Rig, skinning and motion

## Establish what drives the part

Inspect the existing skeleton, rest pose, hierarchy, bone roll and local axes, object transforms, constraints, drivers and actions. Identify the root-motion convention, target format, deforming bones and animator controls. Locate pivots at the physical joints. Choose joint axes and limits for the required motion. Test the intended pose before propagating a rig or replacing an existing chain. Check IK targets, pole behavior and contact reach near extension.

Use rigid binding for a rigid plate or segment. For bending tissue or cloth, distribute weights across sufficient sections on both sides of the bend. Inspect unweighted vertices, stray influences, normalization and the target's actual influence limit. Test the mesh through compression, extension and twist. Look for lost volume, seams opening, penetration and slip between attached layers. Distinguish a misplaced pivot, a poor weight field and too few vertices to represent a bend.

## Create, edit or transfer a clip

Identify the intended action and which properties it animates. Preserve the original action when the user requests a variant. Work from key poses, timing, contacts and the path of the end effector. Review interpolation between keys and play at the target frame rate. For a loop, compare value and velocity across the boundary, root displacement and contact phase. Check how the consumer handles a duplicated closing sample. Play several repeats to reveal a pause or a pop.

For a new mesh with a compatible skeleton, reuse the original rest pose, bone hierarchy, controls and action. Transfer weights by valid surface correspondence, isolating nearby parts that should move independently. Verify bind-space alignment and compare the driven surface in extreme and intermediate poses. Nearest rest-position matches are ambiguous on coincident seams or layered surfaces. If the skeleton changed, map joints by function, account for rest orientation, scale, root motion and parent-space differences, then compare the same clip phases. Matching bone names alone does not establish compatibility.

## Verify the delivered representation

If export is requested, retain the editable control rig in the native source and export the joints and clips the consumer needs. Bake evaluated constraints, IK or drivers to supported channels where necessary. In a clean import, check clip inventory, timing, root behavior, bind pose, weights and material/geometry contacts during motion. Allow for differing frame origins and bone display conventions. Compare deformation in a common coordinate system. Equal endpoint poses alone do not establish a smooth loop.

Use [inspect_asset.py](../scripts/inspect_asset.py) to sample named bones and corresponding evaluated vertices at chosen frames. Use `--rig NAME` alone to discover bone names and the assigned action, action range and NLA track names. Confirm which action or NLA strips actually drive the shot. For example, to sample a joint and point, pass `--rig NAME --bone JOINT --mesh NAME --vertex INDEX --frames 1 12 24`. It reports world-space bone poses, armature-space rest matrices and surface points by evaluated vertex index. Establish correspondence per file; export may split or reorder vertices and change bone axes. For incompatible indexing use reliable landmarks or matched surface regions. Compare the actual motion in addition to the sampled numbers. Asset-specific contacts and artistic timing require their own evidence.
