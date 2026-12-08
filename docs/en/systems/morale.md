# Morale

[日本語版](../../systems/morale.md)

Morale is one of the most important factors in battle.

## Conditions That Raise Morale

- Gaining the upper hand
- Approaching victory
- Driving the enemy back

## Conditions That Lower Morale

- Repeated setbacks
- Accumulated fatigue
- A worsening battle situation
- Encirclement
- Direct collision with a much stronger force

When morale falls, troop losses can accelerate rapidly.

## Flank and Rear Engagement Penalties (Version 3.1.0)

- **Rear engagement:** −**5.3** morale per turn
- **Flank engagement:** −**4** morale per turn

The rear penalty increased from 3.8 to 5.3 in V3.0.0. Western Army units whose commander-in-chief or commander dot is within the Mt. Sasao fenced area on the standard map are exempt from flank/rear engagement detection. Other factors can also change morale, so these values may not equal the net change during a turn. See [Flank and Rear Engagement](flank-rear-engagement.md) for the defined angle ranges and tactical restrictions.

## Retreat Behavior in Version 2.2.0

Version 2.2.0 added temporary retreat behavior when morale drops. This helps prevent small units from instantly collapsing at zero morale and allows them to alternate between withdrawal and renewed attacks.

V3.1.0 increased the flank penalty from 3 to 4 per turn. Regardless of unit facing, the angular span of enemy contact as viewed from the commander-in-chief or commander dot determines classification: at least 150° but less than 180° is flank engagement; at least 180° is rear engagement. Spans below 150° are excluded. Rear engagement requires contact equivalent to a pincer attack. Flank engagement reduces morale by 4 points per turn and rear engagement by 5.3.
