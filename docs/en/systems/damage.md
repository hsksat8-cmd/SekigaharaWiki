# Damage Calculation

[日本語版](../../systems/damage.md)

## Attack

| Factor | Weight |
|---|---:|
| Unit attack | 46% |
| Unit morale | 18% |
| Soldier-dot morale | 28% |
| Discipline | 8% |

## Defense

| Factor | Weight |
|---|---:|
| Unit defense | 48% |
| Unit morale | 18% |
| Soldier-dot morale | 26% |
| Discipline | 8% |

## Version 2.8.0: Fatigue Over Time

Starting with Version 2.8.0, **every individual soldier dot gradually loses HP over time due to fatigue**, including dots not directly taking enemy damage.

This update does not specify the fatigue HP loss rate or its exact formula.

## Version 3.0.0: Rear Engagement and Combat Effectiveness

The rear engagement morale penalty has increased to 5.3 per turn. This reduces combat effectiveness through morale; no change to the attack and defense weights above was specified. See [Morale](morale.md) and [Flank and Rear Engagement](flank-rear-engagement.md).
