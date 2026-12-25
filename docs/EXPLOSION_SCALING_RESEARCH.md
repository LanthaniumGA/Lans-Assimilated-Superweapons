# Nuclear visual scaling

## Vanilla visual sets

Hearts of Iron IV 1.20.2.1 provides two nuclear visual sets:

- The standard entity uses \`nuke_mesh\`, with the \`nuke_file\` / \`nuke_top_file\` particle sources.
- The large-nuke entity uses \`nuke_big_mesh\`, with the \`nuke_big_file\` / \`nuke_big_top_file\` particle sources.

Pure Fission uses the standard pair. Thermonuclear, Tsar Bomba and Antimatter use the large-nuke pair. The existing vanilla big-nuke particle structures are retained; L.A.S. does not create new particle shapes or alter their subsystem geometry.

## Configured scale values

The source configuration uses a 1× / 3× / 8× / 12× scale progression, with 1.00 as the baseline. Each tier multiplier is applied to the root entity, its main-blast particle registration and its upper-cloud particle registration.

| Weapon | Main / upper particle sources | Root mesh | Entity scale | Main scale | Upper scale |
|---|---|---|---:|---:|---:|
| Pure Fission | \`nuke_file\` / \`nuke_top_file\` | \`nuke_mesh\` | 1.00 | 1.00 | 1.00 |
| Thermonuclear | \`nuke_big_file\` / \`nuke_big_top_file\` | \`nuke_big_mesh\` | 3.00 | 3.00 | 3.00 |
| Tsar Bomba | \`nuke_big_file\` / \`nuke_big_top_file\` | \`nuke_big_mesh\` | 8.00 | 8.00 | 8.00 |
| Antimatter | \`nuke_big_file\` / \`nuke_big_top_file\` | \`nuke_big_mesh\` | 12.00 | 12.00 | 12.00 |

The main-blast and upper-cloud registrations receive identical multipliers so the configuration does not intentionally change their relative proportions.

## In-game observation: initial frame only

A recent in-game comparison showed that the particle-registration scale does have a visible effect, but only on the first frame / initial burst: the particles appear substantially larger at the start, then the remaining explosion continues at approximately its normal vanilla size.

Therefore, the configured 1× / 3× / 8× / 12× values must **not** be described as a confirmed sustained explosion-size progression. At present, they describe the configured scale values and the observed initial-frame enlargement only.

The cause of the later normal-sized appearance has not been isolated. It may involve the lifetime behaviour inside the vanilla particle assets, the separate native effect produced by \`launch_nuke\`, or both. The current evidence does not justify changing particle growth curves or inventing replacement particle assets. A controlled test that isolates the custom entity from the native nuclear effect is needed before making that change.

## Lights and initial flash

The standard Pure Fission entity retains vanilla \`nuke_light\` (radius 50, falloff 40). Each large-nuke entity uses its own L.A.S. copy of vanilla \`nuke_big_light\` for the initial flash. The red colour, intensity, position and fade animation are retained, while radius and falloff follow the configured tier progression:

| Weapon | Initial flash light | Radius | Falloff |
|---|---|---:|---:|
| Pure Fission | \`nuke_light\` | 50 | 40 |
| Thermonuclear | \`lan_thermonuclear_nuke_big_light\` | 270 | 240 |
| Tsar Bomba | \`lan_tsar_bomba_nuke_big_light\` | 720 | 640 |
| Antimatter | \`lan_antimatter_nuke_big_light\` | 1,080 | 960 |

The later \`nuke_flash\` light event from the vanilla big-nuke entity remains unchanged. Its definition was not found in the available extracted text, so L.A.S. does not invent a replacement for it.

Light radius and falloff affect illumination, not particle or mesh dimensions. They are configured separately from the particle and entity scale values.

## Detonation and result-menu audio

The same original WAV source is used for two distinct purposes:

- **On-map detonation:** four tier-specific 3D sound effects are attached to the custom entity detonation events at time 0.5. Their volume profiles are 0.28 / 0.42 / 0.68 / 0.90. Pure Fission uses \`falloff_nuke\`; the three large-nuke tiers use \`falloff_100\`.
- **Raid-result menu:** four corresponding 2D sound effects are referenced by \`custom_sound\` in the \`limited_success\`, \`success\` and \`critical_success\` outcome blocks. These have no positional falloff because they are UI/result sounds, not sounds emitted from a point on the map.

The large-nuke flash sound at time zero remains the vanilla \`nuke_big_light_flash\` event. The normal failure outcome does not receive a custom success sound.

## Validation limits

Static checks verify the root entity, both particle registrations, initial flash lights, event references, all twelve result-menu hooks, the eight sound-effect definitions and the WAV source. They cannot prove the exact final rendered size or that the engine composes entity and particle scale multiplicatively, additively or by another rule. The first-frame-only behaviour is an in-game observation; the underlying cause remains unresolved. Rendered dimensions, clipping, culling, audible distance, possible native audio overlap and performance still require controlled in-game comparisons.
