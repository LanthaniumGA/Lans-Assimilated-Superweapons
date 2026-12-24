# Compatibility

Lan's Arsenal uses its own `lan_*` raid identifiers and the game's nuclear raid category. It does not replace vanilla nuclear raid definitions or use the Götterdämmerung Special Projects framework.

## Base-game definitions

In Hearts of Iron IV 1.20.2.1, the base game defines `fallout_atomic` and `fallout_thermonuclear` in:

```
common/dynamic_modifiers/wuw_dynamic_modifiers.txt
```

The vanilla nuclear raid definitions also use these modifiers. Lan's Arsenal refers to the existing definitions and does not add duplicate copies.

The vanilla nuclear raid files use `nuke_type` inside the `launch_nuke` effect. Lan's Arsenal uses the same parameter in its launch effects.

## Other nuclear mods

Lan's Arsenal keeps its raid IDs separate from the vanilla IDs used by other nuclear mods. It also retains the native `launch_nuke` effect, which allows the game's normal nuclear-strike hooks to run.

Compatibility with individual nuclear mods depends on how those mods handle raid outcomes, fallout and nuclear-strike hooks. Check each combination separately and review the game log for errors.
