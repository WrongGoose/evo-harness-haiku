# indoor_blocked_path_escalator

Breaks out of indoor (Pokecenter, Mart, house) stalls where the player's coordinates stay unchanged across many consecutive press_buttons calls. It forces a change of strategy: query the map, test each cardinal direction once, and route around NPCs and counters.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

When the agent oscillates between 2 or more tiles without progress for 6 steps, escalate immediately: call same_tile_loop_breaker, and log every attempted direction with its result.

## Returns when

Return when the player's coordinates change from the stall position, or after 12 actions with no change (include the list of blocked directions in the return).

## Instructions

Trigger earlier: activate when coordinates repeat (same tile seen 2 or more times in the last 6 steps) even if no explicit 'stuck' message appears. Once active, do not spend more than 6 press_buttons calls in the same local area without a new exit or coordinate change. Hand control to same_tile_loop_breaker if the loop persists after 6 steps. Always log the reasoning behind each press, since reasoning that is not logged cannot be reviewed.
