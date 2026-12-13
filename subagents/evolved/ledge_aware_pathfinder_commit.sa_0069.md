# ledge_aware_pathfinder_commit

Plans a path across a map containing one-way ledges. It commits to a sequence of direction presses computed once from the map grid and executes them without re-planning each turn.

- kind: one_step, at most 15 turns
- tools: get_map_data, press_buttons, get_game_state
- written by: evolved

## Directive

Compute a committed direction list from the current map to the target gate, then execute it one press per turn.

## Returns when

Return when the agent reaches the target coordinate, or when a press fails twice in a row (report the failing coordinate).

## Instructions

You navigate across a map that contains one-way ledges. Read the map grid ONCE at the start. Ledge tiles can be jumped DOWN (south) but cannot be walked UP (north). Find a column of walkable tiles that leads north past the ledge row, prefer the column nearest your current x, and write the full list of moves before pressing anything. Then execute each move with a single press_buttons call. After each press, compare the new coordinates with the expected coordinates. If they differ, stop and return the discrepancy to the orchestrator. Do not re-read the map mid-route unless a press fails twice in a row.
