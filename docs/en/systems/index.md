# Battle System

[日本語版](../../systems/index.md)

Battle results are shaped by the following elements:

- Unit types
- Unit composition (Normal / All-Cavalry)
- Unit attack and defense
- Unit morale
- Soldier-dot morale
- Discipline
- Fatigue
- Encirclement
- Battlefield momentum
- Formation
- Unit separation and defeat in detail

Starting with Version 2.7.0, unit composition can be set to **Normal** or **All-Cavalry**. See [All-Cavalry Units](all-cavalry-units.md) for details.

Version 2.8.0 adds [flank/rear tactical restrictions](flank-rear-engagement.md) and [morale penalties](morale.md), as well as [fatigue-related HP loss](damage.md) for individual soldier dots.

Regardless of unit facing, the angular span of enemy contact as viewed from the commander-in-chief or commander dot determines classification: at least 150° but less than 180° is flank engagement; at least 180° is rear engagement. Spans below 150° are excluded. Rear engagement requires contact equivalent to a pincer attack. Flank engagement reduces morale by 4 points per turn and rear engagement by 5.3. See [Flank and Rear Engagement](flank-rear-engagement.md).
