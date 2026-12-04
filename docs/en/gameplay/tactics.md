# Basic Tactics

[日本語版](../../gameplay/tactics.md)

## Positioning and Concentration Matter More Than Numbers Alone

Total troop strength does not decide the battle by itself. The position of each unit and the ability to concentrate force against a target are critical.

## Western Army: Encirclement and Defeat in Detail

Because its main force is weaker, the Western Army benefits from:

- Encircling an enemy with multiple units
- Destroying isolated enemy units one by one
- Applying pressure from the flanks while watching for a central breakthrough
- Avoiding an overly thin defense around its own commander

See the [Pincer Attack Experiment](../formations/pincer-experiment.md) for comparisons of pincer attacks using different formations and matchlock ratios.

For comparisons of pincer attacks using different formations, matchlock ratios, and rear-unit conditions, see [Comprehensive Pincer Attack Experiments](../experiments/pincer/index.md).

## Eastern Army: Central Breakthrough

The Eastern Army can use Tokugawa Ieyasu's powerful unit to break through the center and directly target the enemy commander.

Concentrating too heavily in the center, however, may leave units on the flanks isolated.

## Choosing Priorities

Depending on the situation, you may need to switch between:

- Advancing toward the enemy commander
- Protecting your own commander
- Completing an encirclement
- Defeating isolated enemies in detail
- Preserving a retreat route

## Importance of Initial Deployment

Units can be dragged to change their initial positions. Even small changes can alter the first contact, the possibility of encirclement, and the success of a central breakthrough.

## Choosing a Unit Tactical Stance

Starting with Version 2.6.1, each unit can be assigned **Charge, Aggressive, Normal, Defensive, or Retreat** in sub-scenarios and through user commands during battle.

The effect of a stance depends on the role of the unit rather than following a simple strongest-to-weakest order. In the comparison experiment, Aggressive was relatively stable in one-on-one battles, while the highest observed Western Army win rate in the pincer setup came from Normal on the front unit and Charge on the rear unit.

See the [Unit Tactics Experiment](../systems/unit-tactics-experiment.md) for the full conditions and results.

See [Experiments](../experiments/index.md) for all experiment results collected in one section.

## Flank and Rear Engagement (Version 3.0.0)

When the combined remaining troop count of enemy units engaging from the relevant flank or rear direction is at least 10% of the unit’s current troop count **or at least 1,000 troops**, Charge, Aggressive, and Normal are restricted. The defaults remain Defensive for flank engagement and Retreat for rear engagement. The rear sector is 120–240° and rear engagement reduces morale by 5.3 points per turn. Western Army units whose commander-in-chief or commander dot is inside the Mt. Sasao fenced area on the standard map are exempt from flank and rear engagement detection. See [Flank and Rear Engagement](../systems/flank-rear-engagement.md).

As a result, combinations that worked in earlier pincer-attack experiments may not remain available in the same situations under Version 3.0.0 rules. See [Flank and Rear Engagement](../systems/flank-rear-engagement.md).

In Version 3.0.0, the initial tactical stance of the Ukita and Konishi units is Retreat in default scenarios on the standard map.
