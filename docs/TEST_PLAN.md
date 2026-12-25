# In-game test plan

Use a separate test save and record the game version, enabled DLC and active mods.

## Raid setup

1. Install v2.6.0 and enable Lan's Arsenal in the launcher.
2. Start a non-Ironman test campaign and research the required nuclear technology.
3. Check that the Nuclear Arsenal decisions appear and show the correct authorisation costs: 200, 350, 750 and 1,500 PP.
4. Check the authorisation requirements for each raid.
5. Open the raid planner and record the preparation time, command power and strategic-bomber minimum for each raid.
6. Record the displayed success, critical-success and disaster values under the current global raid-risk setting.

## Effects

7. Launch each raid and record the outcome.
8. Inspect the target state and neighbouring states for each building category. Check for script errors in the game log.
9. Confirm that the tier-specific 2D custom WAV plays when the limited-success, success or critical-success result menu opens. Confirm whether any generic cheer sound still plays alongside it.
10. Confirm that the tier-specific 3D custom sound plays at the on-map detonation event. Check whether it overlaps with the vanilla detonation audio.
11. Compare all four explosions at the same map zoom. Record the initial-frame particle size separately from the rest of the explosion; note whether the main blast and upper cloud remain enlarged or return to their vanilla appearance.
12. Check initial illumination progression separately from the actual particle/mesh size, and record clipping, culling or overlap with the native nuclear effect.
13. Check the effects on units in affected states.
14. Repeat with each supported nuclear compatibility mod enabled separately.

Do not treat static validation as a substitute for these checks. Record any relevant entries from \`Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log\`.
