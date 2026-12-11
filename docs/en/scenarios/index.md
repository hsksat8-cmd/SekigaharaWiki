# Scenario List

[日本語版](../../scenarios/index.md)

Scenario names below match the names shown in the game's English scenario menu.

Version 2.8.0 adds a hypothetical battle **north of Mount Nangu** when Mori Hidemoto's unit participates on the standard map, adjusts the timing of Tokugawa Ieyasu's advance and Kobayakawa Hideaki's defection, and adds [Ankokuji Ekei](../commanders/western/ankokuji-ekei.md) to the Western Army.

On the V3.0.0 standard map, defensive fences have been added to Mt. Sasao. Western Army units whose commander-in-chief or commander dot is inside the fenced area are exempt from flank and rear engagement detection. The Ukita and Konishi units start with the Retreat tactic in default standard-map scenarios. See [Flank and Rear Engagement](../systems/flank-rear-engagement.md).

In V3.0.0, the wider rear engagement sector and increased morale penalty make large units more vulnerable in chaotic fictional battles. Eastern Army troop numbers have been increased compared with previous versions to maintain balance.

V3.1.0 adds Oda Hidenobu and Masuda Nagamori to the Western Army in fictional scenarios and adjusts reference troop counts. See [Fictional Grand Battle](fictional-grand-battle.md) for the current roster.

Starting with V3.1.1, additional commanders arrive in sequence along the eastern and western roads. The arrival direction of historical commanders is determined by the location of their domains; players can select the arrival direction for user commanders. Commanders added during battle arrive in sequence, no earlier than 30 turns after being added.

## Basic and Army Advantage

| Scenario | Summary |
|---|---|
| [Historical](historical.md) | Standard Sekigahara deployment. The Eastern Army starts at +3 morale, and Kobayakawa may defect depending on the battle situation. |
| [Historical — Western Advantage](western-advantage.md) | Western Army starts at +7 morale. Kobayakawa is less likely to defect, while Mori and Shimazu are more likely to move. |
| [Historical — Eastern Advantage](eastern-advantage.md) | Eastern Army +5, Western Army -5. Kobayakawa and the chain defections are more likely, helping the Eastern Army seize the initiative early. |

## Kobayakawa, Mori, and Shimazu Behavior

| Scenario | Summary |
|---|---|
| [Kobayakawa Observes](kobayakawa-neutral.md) | Kobayakawa's main unit and four accompanying units remain on the sidelines and do not defect. |
| [Kobayakawa and Mori Observe](kobayakawa-mori-observe.md) | Kobayakawa, Mori Hidemoto, and Kikkawa Hiroie tend to remain on the sidelines. This is currently the only scenario available in the trial version. |
| [Mori Joins](mori-joins.md) | Mori has a higher chance of joining than normal; Western Army starts at +4 morale. |
| [Shimazu Active](shimazu-active.md) | Shimazu begins in an active state and is more likely to take part on the central and southern fronts. |
| [Mori Active](mori-active.md) | Mori Hidemoto and Kikkawa Hiroie advance for the Western Army from the start; Western Army begins at +8 morale. |
| [Mori Active, Kobayakawa Observes](mori-active-kobayakawa-observes.md) | Mori participates actively while Kobayakawa continues to observe. |
| [Kobayakawa Fights for the West](kobayakawa-western.md) | Kobayakawa and four accompanying units attack for the Western Army immediately; Western Army +10, Eastern Army -3. |
| [Kobayakawa Fights for the West, Mori Observes](kobayakawa-western-mori-observes.md) | Kobayakawa fights actively for the Western Army while the Mori Hidemoto and Kikkawa Hiroie units remain observers until the end. |
| [User Commander Crane Wing — Kobayakawa Fights for the West, Mori Observes](user-crane-kobayakawa-western-mori-observes.md) | Adds User Commander 1 (7,500 troops, Crane Wing, 30% matchlocks) for player-directed intervention alongside Kobayakawa's offensive. |
| [Mori and Kobayakawa Fight for the West](mori-kobayakawa-western.md) | Mori and Kobayakawa actively fight for the Western Army; Western Army +14, Eastern Army -6. |

## Fictional and Random Battles

| Scenario | Summary |
|---|---|
| [Fully Random](random.md) | Randomizes each commander's morale, aggressiveness, loyalty, and hesitation on the standard deployment. |
| [Fully Random with Troop Counts](random-with-troop-counts.md) | Adds randomized troop allocation among units while preserving each army's total strength. |
| [Fictional Grand Battle](fictional-grand-battle.md) | Uses fixed commander attributes and base troop counts on the four-times-larger battlefield, while shuffling designated starting-position slots. |
| [Random Fictional Grand Battle](random-fictional-war.md) | Uses a battlefield four times larger, adds extra daimyo, and varies traits and starting positions. |
| [Random Fictional Grand Battle with Troop Counts](random-fictional-war-with-troop-counts.md) | Adds unit-by-unit troop-count variation to Random Fictional Grand Battle. |

## Testing

| Scenario | Summary |
|---|---|
| [Formation Experiment 1](formation-experiment-1.md) | One-on-one formation comparison using User Commander 1 and User Commander 2. |
| [Formation Experiment 2](formation-experiment-2.md) | Swaps the two armies' starting positions from Formation Experiment 1 for comparison. |

In V3.1.0 each defensive fence on Mt. Sasao has its own durability value and disappears individually when that value reaches zero. Eastern Army dots outside a fence and within 1.35 units of it are included in flank and rear engagement detection for their respective units.
