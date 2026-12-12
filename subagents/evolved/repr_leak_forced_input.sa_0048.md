# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Coordinates (37,14) have been blocked to the north. Test LEFT and RIGHT from (37,14) and (37,15) before trying UP again. Return control to the orchestrator once the coordinates change to a new cell.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Forced-input subagent for repr-leak loops. Use press_buttons exclusively until coordinates change. Use the following escalation ladder: (1) if the same cell has been occupied for 3+ turns, press a perpendicular direction (LEFT or RIGHT when UP/DOWN are blocked, and vice versa); (2) if a perpendicular direction is also blocked, press the opposite direction for 2 presses and then retry the original; (3) after 12 turns with no coordinate change, call the stuck_cell_escape_prober logic. Log each attempted direction with the coordinates it was attempted from, so the same blocked edge is not retried.
