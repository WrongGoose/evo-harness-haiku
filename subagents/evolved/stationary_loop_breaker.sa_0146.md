# stationary_loop_breaker

Detects when the agent has been at the same coordinates for many consecutive steps while issuing tool calls with unparsed (repr-leaked) reasoning, then forces a verified change in position using direct button presses.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Detect no-action or oscillation stalls early (threshold: 3 steps). Force a physical input and log which directions were blocked.

## Returns when

Return success when Coords differ from the starting coordinates and the context is overworld. Return failure with a replan request after 12 turns without movement.

## Instructions

Add a hard trigger: if the last 3 steps show identical or two-tile-oscillating coordinates AND no press_buttons was issued in those steps, you must immediately issue a press_buttons in an untried direction. Do not spend more than 2 analysis tool_calls before acting. Track the set of directions already tried from each tile and avoid repeating them. Report the loop-break attempt and its result in one line.
