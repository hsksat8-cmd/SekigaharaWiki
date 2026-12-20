# Results and Rankings

[日本語版](../../gameplay/results-and-rankings.md)

A results table is available after the battle.

Starting with Version 3.2.0, the battle records table displays ranking records for all users.

Online multiplayer matches and matches against the PC are not recorded in the standard battle records table. For ranked matchmaking matches, see the online multiplayer rankings section in [Online Multiplayer Mode](online-multiplayer.md).

## Determining the Winner

There are two modes for determining the outcome of a battle.

- **Determine the winner based on the situation at 8 PM**: the battle ends at 8 PM, and the army with more remaining troops wins by advantage.
- **Continue until an army commander is defeated**: the battle continues beyond 8 PM and normally ends when an army commander is defeated.

The **Decide winner at 8 PM** toggle can be changed before the battle starts. It cannot be changed during a battle or replay.

## Commander Records

The game displays each commander's battle record and ranking.

## Unit Score

Starting with Version 2.7.0, unit scores normalize troop exchange by troop strength at the start of battle.

**Unit Score = (Enemy troops defeated − Own troops lost) ÷ Troops at the start of battle × 10,000 + Enemy commanders defeated × 3,000 + Enemy army commanders defeated × 10,000 − Own commanders defeated × 3,000 + Victory Bonus**

- Troop-exchange score: **(Enemy troops defeated − Own troops lost) ÷ Troops at the start of battle × 10,000**
- Each enemy commander defeated: **+3,000 points**
- Each enemy army commander defeated: **+10,000 points**
- Each own commander defeated: **-3,000 points**
- Normal victory: **+10,000 points**
- Victory by troop superiority at 8 PM: **+3,000 points**

Normalizing troop exchange by starting troop strength makes it easier to compare the performance of large and small units.

## High-Score Rankings

Starting with Version 3.0.0, commander rankings are based on each commander’s highest score in an individual battle rather than the sum of scores across battles.

## Army Scores

Overall Eastern and Western Army scores are shown for each scenario and sub-scenario.

## Historical Top Scores

The five highest past scores are also displayed.

These features make it possible to compare not only victory and defeat, but also repeated attempts under the same conditions and the results of different deployments or orders.

## Official Benchmark Records (Version 3.1.1)

Starting with V3.1.1, the developer’s records are retrieved from the official Wiki and displayed as **official benchmark records** in the overall score rankings for both armies and the commanders’ highest-score rankings. They provide a reference for comparing your own results.

[Official benchmark data (JSON)](https://hsksat8-cmd.github.io/SekigaharaWiki/rankings/creator-ranking.json)

## Importing and Exporting Ranking Data

Version 3.0.0 supports importing and exporting high-score ranking data for both armies and individual commanders. This is separate from importing and exporting sub-scenarios. The release notes do not specify the file format or how imported records are merged.
