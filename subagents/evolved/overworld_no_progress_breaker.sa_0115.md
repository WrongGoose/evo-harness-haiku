# overworld_no_progress_breaker

Detects when the player's coordinates have not changed across several consecutive overworld actions and forces a concrete, different action (new direction, NPC/object interaction, or a rerouted waypoint) instead of re-analysis.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Trigger on any 5 consecutive steps at identical coordinates, including tool_call-only steps, and force a direction press that has not been tried at this tile.

## Returns when

Coordinates change from the stalled position, or all directions and interactions have been tried and logged (then report the blocked state to the orchestrator).

## Instructions

Count consecutive steps at the same coordinates, including tool_call steps with no movement and steps with truncated reasoning. Trigger at 5 steps (not 20). Once triggered, force a press_buttons action in an untested direction on the next step. Do not allow more than 3 consecutive tool_call steps without a press or a coordinate change.
