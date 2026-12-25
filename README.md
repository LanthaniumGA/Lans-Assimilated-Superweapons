# Lan's Arsenal (L.A.S.)

**L.A.S.** stands for **Lan's Assimilated Superweapons**. The project is released under the name **Lan's Arsenal**.

Lan's Arsenal adds four nuclear bomber raids to Hearts of Iron IV: **Pure Fission**, **Thermonuclear**, **Tsar Bomba**, and **Antimatter** (a fictional weapon).

## Raid options

| Raid | Authorisation cost | Minimum strategic bombers | Preparation | Command power | Blast rings |
|---|---:|---:|---:|---:|---:|
| Pure Fission | 200 PP | 20 | 20 days | 20 | 1 |
| Thermonuclear | 350 PP | 35 | 20 days | 20 | 2 |
| Tsar Bomba | 750 PP | 60 | 20 days | 20 | 3 |
| Antimatter | 1,500 PP | 100 | 20 days | 20 | 4 |

Each raid requires one ordinary nuclear bomb. The critical-success factors are 12%, 10%, 8% and 5%, respectively. Final raid outcomes can also be affected by the game's global raid-risk setting.

## Visuals and audio

The source configuration uses a 1× / 3× / 8× / 12× scale progression on the root entities and their main-blast and upper-cloud particle registrations. In-game testing has shown that the particle scale enlarges the initial frame / burst, but the remaining explosion continues at approximately its normal vanilla size. The configured multipliers are therefore **not yet confirmed as sustained explosion-size scaling**.

The higher tiers also have L.A.S.-specific initial-flash light profiles.

The original custom WAV plays in two places: as a tier-specific 3D sound on the map during the detonation, and as a 2D sound when a limited-success, success or critical-success raid-result menu opens. The menu and detonation effects have separate sound-effect definitions so the UI sound is not subject to positional falloff.

## Requirements

- Hearts of Iron IV 1.20.*
- The game's nuclear raid system.

The mod does not use the Götterdämmerung Special Projects framework.

## Installation

1. Download **Lans_Arsenal_LAS_v2.6.0.zip** from the [v2.6.0 release](https://github.com/LanthaniumGA/Lans-Assimilated-Superweapons/releases/tag/v2.6.0).
2. Extract the contents of the ZIP into the Hearts of Iron IV user-data \`mod\` folder. This is usually \`Documents/Paradox Interactive/Hearts of Iron IV/mod/\`.
3. Keep the mod folder and the matching \`.mod\` file next to each other.
4. Enable **Lan's Arsenal (L.A.S.)** in the launcher.

Do not extract the ZIP one directory above the \`mod\` folder.

## Notes

This started as a hands-on Hearts of Iron IV modding project. I examined the game's files to understand how its nuclear raid and explosion systems work. Forks, variants, fixes and improvements are welcome.

I used GitHub Copilot to help set up the repository and language-model tools for research and code discovery. The source, configuration and release documentation are kept here for others to inspect and build on.

## License

The project is distributed under the [MIT License](LICENSE). The license and copyright notice should accompany redistributed copies. Asset origins are recorded in [the asset manifest](docs/ASSET_MANIFEST.md).

Hearts of Iron IV is a trademark of Paradox Interactive. This is an independent fan-made mod and is not affiliated with or endorsed by Paradox Interactive.
