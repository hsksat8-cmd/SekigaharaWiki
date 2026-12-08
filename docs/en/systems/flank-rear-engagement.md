# Tactical Restrictions During Flank and Rear Engagement

[日本語版](../../systems/flank-rear-engagement.md)

Version 2.8.0 introduced tactical restrictions when a unit is engaged from the flank or rear. Version 3.0.0 revised the troop threshold and rear morale penalty. V3.1.0 changes the angular classification and flank morale penalty. The following describes V3.1.0.

## Restriction Threshold

The troop-count condition introduced in V3.0.0 (no change to this threshold was announced in V3.1.0) is met when the **combined remaining troop count of enemy units engaging from the relevant direction** meets either of these thresholds:

- At least one-tenth (10%) of the unit's current troop count
- At least 1,000 troops

When the flank or rear engagement condition is met, the unit cannot use these tactical stances:

- Charge
- Aggressive
- Normal

The remaining troop counts of multiple enemy units engaging from the relevant direction are **combined**. Either threshold is sufficient; both need not be met.

## Angular Span of Enemy Contact

Regardless of unit facing, the angular span of enemy contact as viewed from the commander-in-chief or commander dot determines classification: at least 150° but less than 180° is flank engagement; at least 180° is rear engagement. Spans below 150° are excluded. Rear engagement requires contact equivalent to a pincer attack. Flank engagement reduces morale by 4 points per turn and rear engagement by 5.3.

| Classification | Angular span | Default tactic | Morale loss per turn |
|---|---|---|---:|
| Neither | Less than 150° | — | — |
| Flank | 150° or more, less than 180° | Defensive | 4 |
| Rear | 180° or more | Retreat | 5.3 |

The exact evaluation order and implementation of the angular span calculation have not been specified. Other factors may also change morale.

## Exception: Defensive Fences on Mt. Sasao

Defensive fences have been added to Mt. Sasao on the standard map. A **Western Army unit whose commander-in-chief or commander dot is within the fenced area** is exempt from flank and rear engagement detection. The condition does not require every soldier dot to be inside the fences. This exception concerns engagement detection; it does not imply immunity to ordinary combat damage.

In V3.1.0 each defensive fence on Mt. Sasao has its own durability value and disappears individually when that value reaches zero. Eastern Army dots outside a fence and within 1.35 units of it are included in flank and rear engagement detection for their respective units.

## Effect on Combat

Flank and rear attacks disrupt command and control, preventing a unit from continuing bold attacks as though it were unopposed.

- [Unit AI](ai.md)
- [Morale](morale.md)
- [Encirclement and Breakthrough](encirclement.md)
V3.1.0 excludes one-sided contact that lacks sufficient angular spread, even when it comes from behind the unit.

- [Version 3.1.0](../updates/v3.1.0.md)
- [Version 3.0.0](../updates/v3.0.0.md)
- [Version 2.8.0](../updates/v2.8.0.md)
