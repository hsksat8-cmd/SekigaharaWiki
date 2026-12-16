# Scenario List

[日本語版](../../scenarios/index.md)

The game contains 20 built-in scenarios. Standard-map scenarios vary the behavior of the Mori, Kobayakawa and Shimazu forces and other initial conditions. Fictional Grand Battle scenarios use a larger map, while Formation Experiments compare user commanders. This guide describes the default settings; subscenarios and player orders may alter the outcome.

## Observation, participation and defection

When a scenario name says Kobayakawa Observes, Kobayakawa Hideaki and his four accompanying units remain on the sidelines for the entire battle. Mori Observes similarly keeps Mori Hidemoto and his three accompanying units observing. Kobayakawa and Mori Observe applies both restrictions.

A name without Observes does not by itself mean that either force will join. In many standard-map scenarios both begin by observing and may act later if their conditions and probability checks are met. They may remain inactive until the battle ends. A force described as Active or Fights for the West begins the battle active.

Kobayakawa can defect in Historical; Historical, Eastern Advantage; Historical, Western Advantage; Mori Joins; Mori Active; Shimazu Active; Fully Random; and Fully Random with Troop Counts. He begins observing and can instead join the Western Army; once he joins the West, he no longer defects. In the Kobayakawa Fights for the West scenarios and Mori and Kobayakawa Fight for the West, he begins active for the West and cannot defect.

The Mori followers are Kikkawa Hiroie, Chosokabe Morichika and Ankokuji Ekei. The Kobayakawa followers are Wakisaka Yasuharu, Kutsuki Mototsuna, Ogawa Suketada and Akaza Naoyasu.

In the fictional grand battles, Kobayakawa begins observing and is checked for participation on either side from turn 500. This is a choice of side while observing, distinct from the standard-map defection checks. Formation Experiments compare user commanders.

## Standard-map scenarios

| Scenario | Summary |
|---|---|
| [Historical](historical.md) | The East starts with a modest advantage (+3 initial morale). Mori and Kobayakawa may act after initially observing. |
| [Historical, Eastern Advantage](eastern-advantage.md) | Initial morale: +5 East, −5 West. Kobayakawa and related defections are more likely; Mori is less likely to join. |
| [Historical, Western Advantage](western-advantage.md) | Initial morale: +7 West. Kobayakawa is less likely to defect, and Mori may join. |
| [Fully Random](random.md) | Randomizes morale, aggression, loyalty, hesitation and other traits, as well as conditions for observers to join. |
| [Fully Random with Troop Counts](random-with-troop-counts.md) | Adds random troop allocation to Fully Random while preserving each army’s total under the allocation rules. |

## Scenarios emphasizing Mori, Kobayakawa and Shimazu

| Scenario | Summary |
|---|---|
| [Mori Joins](mori-joins.md) | Mori is checked each turn, with a 50% cumulative chance of joining after 60 checks. Kobayakawa may defect or join the West. |
| [Mori Joins, Kobayakawa Observes](kobayakawa-neutral.md) | Mori joins at the same rate as in Mori Joins. Kobayakawa’s force observes until the end and does not defect. |
| [Kobayakawa and Mori Observe](kobayakawa-mori-observe.md) | Both forces and their accompanying units observe until the end. |
| [Shimazu Active](shimazu-active.md) | Shimazu begins active. Mori and Kobayakawa follow separate participation rules. |
| [Mori Active](mori-active.md) | Mori begins active; initial Western morale +8. Kobayakawa may defect or join the West. |
| [Mori Active, Kobayakawa Observes](mori-active-kobayakawa-observes.md) | Mori begins active for the West; Kobayakawa observes until the end. |
| [Kobayakawa Fights for the West](kobayakawa-western.md) | Kobayakawa begins active for the West and cannot defect. Mori may join later. |
| [Kobayakawa Fights for the West, Mori Observes](kobayakawa-western-mori-observes.md) | Kobayakawa begins active for the West; Mori observes until the end. |
| [User Commander Crane Wing — Kobayakawa Fights for the West, Mori Observes](user-crane-kobayakawa-western-mori-observes.md) | Adds Western User Commander 1 (7,500 troops, Crane Wing formation) to the preceding scenario. |
| [Mori and Kobayakawa Fight for the West](mori-kobayakawa-western.md) | Both forces begin active for the West; Kobayakawa cannot defect. Initial morale: +14 West, −6 East. |

## Fictional Grand Battle scenarios

These scenarios use a map four times the size of the standard battlefield and add prominent daimyo to the Sekigahara forces. Eligible commanders are shuffled among deployment slots according to side and unit size. Initial targets and target-lock durations follow the slots.

Mori begins active. Kobayakawa and his four followers begin observing; from turn 500 they are checked each turn for participation on either side. This is a choice of side while observing, distinct from a unit already fighting for the West defecting later. The cumulative probability of participation after 200 checks is 50%. The side with fewer losses has the greater probability of receiving the force.

| Scenario | Summary |
|---|---|
| [Fictional Grand Battle](fictional-grand-battle.md) | Four-times-larger map using baseline commander abilities and shuffled deployment slots. |
| [Random Fictional Grand Battle](random-fictional-war.md) | Adds randomized morale and other traits to Fictional Grand Battle. |
| [Random Fictional Grand Battle with Troop Counts](random-fictional-war-with-troop-counts.md) | Adds individual troop-count variation to Random Fictional Grand Battle while preserving each army’s total under the allocation rules. |

## Formation Experiments

| Scenario | Summary |
|---|---|
| [Formation Experiment 1](formation-experiment-1.md) | A duel between User Commanders 1 and 2 for comparing formations, tactics and deployment positions. |
| [Formation Experiment 2](formation-experiment-2.md) | Swaps the deployment positions of User Commanders 1 and 2 to compare the effect of positioning. |

Formation Experiment results are excluded from the commander high-score ranking.

## Other standard-map rules

Where Kobayakawa can defect under standard-map rules, defection checks begin on turn 180. Permanent-observation and active-West scenarios use their own rules.

In ordinary standard-map scenarios, an observing Shimazu unit becomes eligible for a participation check when Ieyasu's troops fall below 75% of their initial strength. The fully random scenarios and Shimazu Active use different settings.

After Mori joins, certain units may receive special waiting or escort orders. An explicit player objective overrides the relevant scripted objective. Subscenario settings and player orders can change how a battle unfolds.

See [Sub-Scenarios](../gameplay/subscenarios.md) for changing the deployment and initial conditions, and [Unit Tactics](../systems/unit-tactics.md) for the distinction between the assigned tactic and actual behavior.
