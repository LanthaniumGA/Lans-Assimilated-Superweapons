# Compatibility

Lan's Arsenal uses its own `lan_*` raid identifiers and the game's nuclear raid category. It does not replace vanilla nuclear raid definitions or use the Götterdämmerung Special Projects framework.

## Base-game definitions

In Hearts of Iron IV 1.20.2.1, the base game defines `fallout_atomic` and `fallout_thermonuclear` in:

```
common/dynamic_modifiers/wuw_dynamic_modifiers.txt
```

The vanilla nuclear raid files use `nuke_type` inside the `launch_nuke` effect. Lan's Arsenal uses the same documented parameter in its launch effects.

## Visual and audio integration

L.A.S. retains the native `launch_nuke` effect and adds its own tier-specific entity through the raid outcome's `visual_effect`. The interaction between those two visual paths is not exposed by the extracted engine source. The native path may therefore add its own presentation alongside the custom entity.

Custom tier impact sounds are attached to the custom entity's detonation events, not to raid-result `custom_sound` hooks. The big-nuke initial flash sound remains the vanilla event. Whether the built-in `launch_nuke` path emits any additional sound must be checked in-game.

## Other nuclear mods

Lan's Arsenal keeps its raid IDs separate from the vanilla IDs used by other nuclear mods. Compatibility with individual nuclear mods depends on how those mods handle raid outcomes, fallout and nuclear-strike hooks. Check each combination separately and review the game log for errors.
