# Universal Fantasy Football Analyst

Universal Fantasy Football Analyst is an AI skill for **Fantasy Premier League (FPL)** and **UEFA Champions League Fantasy (UCL Fantasy)**. Use it to decide whether to spend a free transfer, compare two captain picks, or hold a player through a difficult fixture. It combines player statistics and team news with Python tools that calculate expected fantasy points under each game's scoring rules.

## Analyze your squad before the deadline

Load the [fantasy football skill](SKILL.md) in your agent, then share your squad as a screenshot or a list. Include the gameweek or matchday, your players’ selling prices, money in the bank, and free transfers. If you are planning ahead, say how many fixtures you want to cover.

> I have two free transfers and £0.8m in the bank in FPL. Over the next three gameweeks, is it worth replacing my second forward? Compare the move with rolling a transfer. Show the expected points gain and how much money I would have left. Answer in English.

> My UCL captain plays on Tuesday and my other candidate plays on Wednesday. Compare their expected minutes and scoring routes. What Tuesday score would make you keep the armband? Cite the team news behind your recommendation. Answer in English.

## How player projections and transfer rankings work

The analyst compares recent performance per 90 minutes with season form, then checks the opponent, expected playing time, injuries, and likely starting lineups. A late fitness update can change the minutes estimate even when the player's underlying numbers stay the same.

The points engine scores each match scenario using the [FPL scoring profile](platforms/fpl-2026-27.json) or the [UCL Fantasy scoring profile](platforms/ucl-2026-27.json). **Expected fantasy points (xFP)** are the average of those scores, weighted by how likely each scenario is. In the [UCL defender example](examples/scenarios.json), a clean sheet with six ball recoveries earns 8 points, conceding once with the same recoveries earns 4, and missing the match earns 0. At probabilities of 50%, 40%, and 10%, the projection is **5.6 xFP**.

The transfer optimizer compares keeping your squad with buying players from your shortlist. It ranks moves by projected squad points gained after transfer hits, using actual selling prices, available funds, position slots, and club quotas. The result shows who goes out, who comes in, the points cost, and the remaining bank.

## Run the Python examples

From the repository root, use Python 3.10 or later to reproduce the defender projection and compare the sample transfer plans.

~~~sh
python3 scripts/engine.py platforms/ucl-2026-27.json examples/scenarios.json
python3 scripts/optimizer.py examples/transfers.json
~~~

In the [transfer example](examples/transfers.json), replacing A and B with C and D gains **6 projected points** with two free transfers and a **0-point hit**. Edit the candidate prices or the number of free transfers and rerun the command to see whether the same move still pays off.
