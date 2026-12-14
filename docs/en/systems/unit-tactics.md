# Unit Tactics

[日本語版](../../systems/unit-tactics.md)

There are five basic unit tactical stances. A unit's actual behavior may change automatically depending on the battlefield situation. This page explains the tactic names shown in the commander status display and the meanings of the annotations that follow them.

## Tactical Stance in the Commander Status Display

The tactics field shows the assigned tactic name, with additional explanations of automatic changes and other conditions as appropriate. The status panel at the bottom right and the pop-up use the same display format.

## Basic Tactic Names

| Display | Description |
| --- | --- |
| Charge | Emphasizes charging the enemy. |
| Aggressive | Emphasizes attacking the enemy. |
| Normal | The standard tactical stance. |
| Defensive | Emphasizes defense. |
| Withdraw | Seeks to increase the distance from the enemy. Depending on the situation, however, the unit may act defensively. |

## Annotations Following the Tactic Name

“Normal” is used as an example of a basic tactical stance. The actual display shows the tactic assigned to the unit.

| Display example | Description |
| --- | --- |
| Normal (user order) | The user has specified a tactic and is enforcing it. This does not apply when Automatic Tactic Adjustment is on or when the tactic is an initial setting in a sub-scenario. |
| Normal (defensive tactics due to flank contact) | The conditions for flank contact have been met, so the unit is actually acting defensively. |
| Normal (withdrawal due to rear contact) | The conditions for rear contact have been met, so the unit is actually using the Withdraw tactic. |
| Normal (withdrawal due to rear contact; acting defensively) | Automatic withdrawal due to rear contact is in effect, but the unit is acting defensively under the conditions of the Withdraw tactic. |
| Normal (withdrawal due to troop disparity) | The target enemy unit has at least twice as many troops as this unit, so the Withdraw tactic is applied automatically. This does not apply when the user is enforcing a tactic. |
| Normal (withdrawal due to troop disparity; acting defensively) | Automatic withdrawal due to troop disparity is in effect, but the unit is acting defensively under the conditions of the Withdraw tactic. |
| Withdraw (acting defensively) | The basic tactic is Withdraw, but the unit is currently acting defensively. This may be displayed when the distance between the unit and its target unit is 20 or greater, or when the conditions for beginning withdrawal have not been met. |

## When Annotations Overlap

“user order” may appear together with annotations for flank or rear contact. For example, “Normal (user order) (withdrawal due to rear contact)” means that although the assigned tactic is Normal, the unit's actual behavior is subject to automatic withdrawal due to rear contact.

When multiple conditions are met at the same time, explanations are generally displayed in the following order of priority: rear contact, troop disparity, flank contact, and acting defensively. Not every reason is necessarily displayed.

## Related Pages

- [Unit AI](ai.md): how units select actions and how tactics modify their behavior
- [Flank and Rear Engagement](flank-rear-engagement.md): tactical restrictions and morale loss caused by engagement
- [Controls and Menus](../gameplay/controls.md): issuing unit commands and selecting tactics
- [Sub-Scenarios](../gameplay/subscenarios.md): saving initial tactical settings
- [Basic Tactics](../gameplay/tactics.md): choosing battlefield tactics
- [Unit Tactics Experiment](unit-tactics-experiment.md): comparison of tactical stances
