LAN'S ARSENAL (L.A.S.)
Version 2.6.0

Lan's Arsenal adds four nuclear bomber raids to Hearts of Iron IV:

- Pure Fission
- Thermonuclear
- Tsar Bomba
- Antimatter (fictional)

RAID REQUIREMENTS

Weapon             Authorisation   Strategic bombers   Preparation   Command power   Blast rings
Pure Fission       200 PP          20                  20 days       20              1
Thermonuclear      350 PP          35                  20 days       20              2
Tsar Bomba         750 PP          60                  20 days       20              3
Antimatter         1,500 PP        100                 20 days       20              4

Each raid requires one ordinary nuclear bomb. Critical-success factors are 12%, 10%, 8% and 5%, respectively. The global raid-risk setting can affect final outcomes.

INSTALLATION

Extract the contents of Lans_Arsenal_LAS_v2.6.0.zip into:
Documents/Paradox Interactive/Hearts of Iron IV/mod/

Keep the Lans_Arsenal_LAS_v2.6.0 folder and its matching .mod descriptor side by side. Enable Lan's Arsenal (L.A.S.) in the launcher.

The mod uses the game's nuclear raid system and does not use the Götterdämmerung Special Projects framework.

VISUAL AND AUDIO IMPLEMENTATION

Pure Fission uses the standard vanilla nuclear entity and particle sources at the 1.00 baseline. Thermonuclear, Tsar Bomba and Antimatter use the vanilla big-nuke mesh and particle sources, with configured entity, main-particle and upper-particle scale values of 3.00, 8.00 and 12.00. In-game testing shows that particle scale enlarges the initial frame / burst, but the rest of the explosion returns to approximately its normal vanilla size. Sustained size scaling is not confirmed. The higher tiers also use corresponding tier-specific initial flash light radius and falloff values.

The original custom WAV plays as a 3D sound at each custom entity's detonation event and as a 2D sound when a limited-success, success or critical-success raid-result menu opens. Separate sound-effect definitions are used for the map and menu audio. The large-nuke initial flash sound remains the vanilla sound effect.

Final sustained rendered sizes and audible playback still require in-game verification.
