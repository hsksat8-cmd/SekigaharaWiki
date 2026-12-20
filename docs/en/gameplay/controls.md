# Controls and Menus

[日本語版](../../gameplay/controls.md)

The controls below apply to standard scenarios. For match-specific controls and unit settings, see [Online Multiplayer Mode](online-multiplayer.md).

## Controls and Menus

### Participation

Choose who you control.

- **Observe**: all units are AI-controlled.
- **Join Eastern Army / Join Western Army**: issue orders to participating commanders on that side.

The side cannot be changed after the battle starts.

### Start / Pause

Starts, pauses, or resumes turn progression. The button changes to Pause while the battle is running.

### Reset

Recreates the initial battle using the current scenario, soldiers-per-dot setting, HP scale, and subscenario settings, with a new random seed.

### Language

Switches the interface, unit details, battle status, and captions between Japanese and English.

### Speed

Changes the time between turns.

- Slow
- Normal
- Fast

This changes display speed only, not battle rules.

### Decide winner at 8 PM

- **On**: at 8 PM, the army with more remaining troops wins by advantage.
- **Off**: the battle continues beyond 8 PM, normally until an army commander is defeated.

This cannot be changed during a battle or replay.

### Scenario

Select a standard scenario, formation experiment, or saved subscenario. Changing it resets the battle.

### Save subscenario

Saves initial placement, commander states, targets, waiting periods, formations, formation-hold turns, unit composition, and unit tactical stances. Available before the battle starts.

### Rename / Delete

Renames or removes the selected saved subscenario.

### Join as commander

Select an existing commander to control, or create a user commander. Up to three commanders may participate. User commanders can have custom troop strength, abilities, placement, target, formation, formation-hold turns, unit composition, and an initial tactical stance.

### Arrival of Additional Commanders (Version 3.1.1)

Starting with V3.1.1, additional commanders arrive in sequence along the eastern and western roads. The arrival direction of historical commanders is determined by the location of their domains; players can select the arrival direction for user commanders. Commanders added during battle arrive in sequence, no earlier than 30 turns after being added.

### Unit Composition

Starting with Version 2.7.0, each unit can use either the **Normal** or **All-Cavalry** composition.

All-Cavalry can only be selected for units with 6,600 troops or fewer. Conversion reduces troop strength by 15%, and troop increases for an All-Cavalry unit consume 1.15 times the added amount from the army's troop-increase allowance. See [All-Cavalry Units](../systems/all-cavalry-units.md) for details.

### Unit Tactical Stance

Each unit can be assigned one of five tactical stances: **Charge, Aggressive, Normal, Defensive, or Retreat**.

- In a sub-scenario, the stance can be saved as the unit's initial tactical setting.
- During battle, right-click a controllable unit to open the unit command dialog and change its tactical stance as a user command.

The stance does not directly modify accuracy, attack power, or defense. Instead, it shifts the Unit AI's action decisions toward offense or defense. See [Unit AI](../systems/ai.md) and the [Unit Tactics Experiment](../systems/unit-tactics-experiment.md) for details. All experiment results are collected under [Experiments](../experiments/index.md).

### Remove user commander

Removes an added user commander from the current battle.

### Remove commanders

Removes selected scenario commanders from the current battle or saved subscenario. Default scenarios remain unchanged.

### Export / Import subscenarios

Saves all subscenarios to a file or loads them from one.

### Per dot

Sets how many soldiers one troop dot represents: 10 or 20. Changing it recreates the initial state.

### Dot HP

Sets the durability of all troop dots to 1/4×, 1/2×, Standard, 2×, 4×, or 8×. Changing this setting recreates the initial state. Higher values increase the number of turns before the battle is decided, making them useful when you want more time to consider the situation. In the mode that determines the winner based on the situation at 8 PM, the result is decided by the number of troops remaining at 8 PM. Therefore, higher Dot HP values favor the Western Army, which begins with the larger total force.

### Captions

Shows or hides automatic battle captions. It does not affect battle results or logs.

### Battle Results

Opens current battle rankings, army scores, and high-score rankings. Starting with V3.0.0, high-score ranking data for both armies and individual commanders can be imported and exported. Starting with V3.1.1, the developer’s records are retrieved from the official Wiki and displayed as **official benchmark records** in the overall score rankings for both armies and the commanders’ highest-score rankings. They provide a reference for comparing your own results. See [Results and Rankings](results-and-rankings.md).

### Automatic Overview button

Toggles Automatic Overview Mode on or off.

### `<<` / `>>` buttons

Returns to the previous scene or advances to the next scene in Automatic Overview Mode.

## Top Controls

### Official Wiki

Opens the official wiki in the selected language.

### Screen zoom

Zooms the entire application, including the map, menus, and text.

### Map zoom

Zooms only the battlefield map from 1× to 50×. At zoom above 1×, drag an empty map area with the left mouse button to pan.

### Collapsible Panels

Starting with Version 2.7.0, the **title, menu, log panel, and status panel** can be collapsed, allowing more screen space to be used for the battlefield map.

## Keyboard Controls

| Key | Action |
|---|---|
| `Enter` | Start / pause the battle |
| `←` / `→` | Select the previous / next unit |
| `Shift` | Hide unit callouts; also clears the current callout |
| `Ctrl` | Hide the cursor over the map |
| `Ctrl` twice quickly | While hovering a unit, show its name, troop count, and morale as a 4-second caption |
| `Ctrl` + left click | Toggle animation view on/off |
| `Ctrl` + mouse wheel | Zoom the map around the cursor |
| `Esc` | Cancel target or placement selection |

## Mouse Controls

| Control | Action |
|---|---|
| Hover a unit dot or banner | Show its unit data |
| Left click a unit dot or banner | Select that unit |
| Right click a controllable unit or banner | Open the unit command dialog; the unit tactical stance can also be changed there |
| Drag an empty map area | Pan the map when map zoom is above 1× |
| Before the battle begins, drag a unit dot | Move that unit’s initial position |
| Left click while choosing a target or placement | Confirm the selected map position |

Left- or right-clicking the map clears the currently displayed unit callout.

## Automatic Tactical Adjustment (Version 3.1.0)

Retreat tactics are automatically applied when the target unit has at least twice as many troops as the unit itself. Tactics explicitly assigned by the user during battle are exempt from this automatic adjustment. Tactics saved in sub-scenarios are initial settings and remain subject to it.
