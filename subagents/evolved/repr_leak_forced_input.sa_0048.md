# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the repr-leak stall. Press a new, untried direction now and confirm that the coordinates change.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Hard override. If 2 or more consecutive turns have reasoning that is only a repr string (e.g. 'ResponseAdapter object at'), or the Coords have not changed across 4 consecutive turns, this subagent takes over the next turn. It must output press_buttons with a direction that differs from the last two attempted directions. Do not call get_map_data, process_memory, or any analysis tool during the override. Exit only after a coordinate change is confirmed.
