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
9. Confirm whether the custom impact sound plays alongside the vanilla detonation sound.
10. Compare all four explosions at the same map zoom. Check the intended 1× / 3× / 8× / 12× progression, confirm that the main blast and upper cloud enlarge together without changing proportions, and record clipping or overlap with the native nuclear effect. Check the initial illumination progression separately from the actual particle/mesh size.
11. Check the effects on units in affected states.
12. Repeat with each supported nuclear compatibility mod enabled separately.

Do not treat static validation as a substitute for these checks. Record any relevant entries from `Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log`.
