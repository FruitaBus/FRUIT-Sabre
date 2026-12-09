# F.R.U.I.T. Redoubt Experimental v0.3.21 — Armor Overhaul & Track Refinement

A cumulative visual refinement release following public v0.3.12. The rolling siege fortress retains its existing combat balance, abilities and controls. The final appearance has been approved by the developer in a playtest; comprehensive Windows/macOS, deployment and multiplayer regression testing is not yet documented.

## Visual improvements since v0.3.12
- New 2048 × 2048 BC3 DDS color atlas, incorporating re-rendered industrial armor artwork and selected original Cyclops mechanical texture regions. The generated source art is 1254 × 1254, not native 2K artwork.
- Sharper armor panels, hatches, bolts, vents and improved steel/graphite separation.
- Dedicated matte secondary material map (zero stored reflection/metalness and emission, full stored roughness and opacity), targeting the earlier skybox-reflection artifact.
- Isolated dynamic team-color markings, 18 narrow accent strips, and black cannon interiors.
- Additional physical details introduced in v0.3.17, including 68 modeled bolt heads and armor trim.
- v0.3.21 removes two mirrored static rectangular inner-track rails (24 triangles total). Animated tracks, wheels and grounding mechanisms remain unchanged.
- Existing unit portraits retained. Intermediate v0.3.18–19 experimental texture regressions were superseded by the v0.3.20 restoration.

## Gameplay unchanged from public v0.3.12
| Statistic | Value |
|---|---:|
| Metal cost | 12,000 |
| Health | 26,000 |
| Speed | 30 |
| Turn rate | 190 |
| Sight distance | 693 |
| Deployment / retraction | 8 s each |
| Breach Cannon | 1,650 damage / 5 s; 200–580 range |
| Siege cannons | 1,200 damage per shell / 6 s per barrel; 350–1,500 range |
| Overdrive | 8 × 750 damage; 120 s cooldown |
| Pocket Merlin | 8 × 187.5 damage; 75 s cooldown |
| Afterburner | +25% speed for 10 s; 120 s cooldown |

Controls: Alt+G grounding, Alt+B Overdrive, Alt+R Pocket Merlin, Alt+T Afterburner. Damage figures are nominal. Existing defensive lasers and overhead progress bars remain intact.

## Installation
Use the same SDZ for Windows and macOS with the declared **Zero-K v1.14.10.3** dependency. Put only the SDZ into your usual Zero-K games folder, move earlier Redoubt versions out of the active folder, and select F.R.U.I.T. Redoubt Experimental 0.3.21 in the mod list. The unit is available in the Strider Hub. For a skirmish test, use `/cheat` then `/give fruit_redoubt`.

## Validation and source
Archive CRC and runtime/source equality verified. All gameplay Lua files (excluding version metadata) match public v0.3.12 byte-for-byte. Offline model renders demonstrate the inner-track cleanup; these are not Recoil screenshots. The developer approved the latest appearance, but full gameplay and cross-platform validation remain outstanding. The source ZIP contains the editable runtime, not an original Blender project.

## Attribution
Unofficial Zero-K mod by F.R.U.I.T. Industries. Uses Zero-K as a dependency and incorporates selected stock Cyclops texture artwork from `unittextures/corgol1_512.dds` (upstream Git blob `69c1e25d6799442c27efb8316895d0d88c9f31cf`) in the modified atlas. See https://github.com/ZeroK-RTS/Zero-K and https://zero-k.info/mediawiki/index.php?title=Credits. Upstream artwork has multiple licenses; exact donor texture and inherited command icon redistribution terms remain to be confirmed before public distribution. No affiliation with the official Zero-K team is implied.
