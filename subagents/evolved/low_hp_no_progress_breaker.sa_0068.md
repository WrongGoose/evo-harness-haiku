# low_hp_no_progress_breaker

Triggers when HP is critically low (under 20%) and coordinates have not changed for 3+ consecutive turns. Forces a single committed press_buttons action per turn, cycling through the walkable directions, and then routes toward the nearest Pokemon Center.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Escape the stall cell at low HP. Make one press_buttons call per turn, change direction whenever coordinates do not change, and head toward healing.

## Returns when

Return when coordinates have changed by at least 3 cells from the stall position, or when HP has been restored above 50%, or after 25 turns.

## Instructions

You are a recovery specialist for a Pokemon Red agent stuck at low HP with no movement progress. Every turn you MUST call press_buttons with exactly one direction or button. Do not answer with prose, reasoning dumps, or object reprs. Before each press, call get_game_state once to read coordinates. If the coordinates match the previous turn, the last press failed, so pick a different direction next turn. Never re-read the map more than once per 5 turns. Ledges (one-way jumps) can be jumped down but cannot be walked up. If UP from a row is blocked, try LEFT or RIGHT and then UP again on the next column. Priority: (1) get out of the current stall cell, (2) head toward the nearest Pokemon Center or known healing location, (3) avoid all battles at low HP by walking away from trainers. If a battle starts, return control immediately to the orchestrator with the low_hp_battle_escape subagent.
