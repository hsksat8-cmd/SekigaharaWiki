# Tactical Restrictions During Flank and Rear Engagement

[日本語版](../../systems/flank-rear-engagement.md)

Version 2.8.0 introduced tactical restrictions when a unit is engaged from the flank or rear. Version 3.0.0 revises the detection conditions and rear-engagement morale penalty. The following describes V3.0.0.

## Restriction Threshold

The troop-count condition for flank or rear engagement is met when the **combined remaining troop count of enemy units engaging from the relevant direction** meets either of these thresholds:

- At least one-tenth (10%) of the unit's current troop count
- At least 1,000 troops

When the flank or rear engagement condition is met, the unit cannot use these tactical stances:

- Charge
- Aggressive
- Normal

The remaining troop counts of multiple enemy units engaging from the relevant direction are **combined**. Either threshold is sufficient; both need not be met.

## Flank and Rear Sectors

Take the unit's **forward-facing direction as 0°**.

| Sector | Angle relative to facing | Default tactic | Morale loss from engagement |
|---|---|---|---:|
| Rear | 120°–240° | Retreat | 5.3 points per turn |
| Flank | 40°–320°, excluding the rear sector | Defensive | 3 points per turn |

The exact internal evaluation order for sector classification and tactical restrictions is not specified in this release note. The morale penalties shown here are attributable to flank/rear engagement; **other factors may also change morale**.

## Exception: Defensive Fences on Mt. Sasao

Defensive fences have been added to Mt. Sasao on the standard map. A **Western Army unit whose commander-in-chief or commander dot is within the fenced area** is exempt from flank and rear engagement detection. The condition does not require every soldier dot to be inside the fences. This exception concerns engagement detection; it does not imply immunity to ordinary combat damage.

## Effect on Combat

Flank and rear attacks disrupt command and control, preventing a unit from continuing bold attacks as though it were unopposed.

- [Unit AI](ai.md)
- [Morale](morale.md)
- [Encirclement and Breakthrough](encirclement.md)
The wider rear sector and increased morale penalty make rear engagement significantly more damaging to combat effectiveness. Large units are particularly vulnerable in chaotic fictional battles.

- [Version 3.0.0](../updates/v3.0.0.md)
- [Version 2.8.0](../updates/v2.8.0.md)
