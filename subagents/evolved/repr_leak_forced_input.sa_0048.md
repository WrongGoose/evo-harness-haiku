# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Restore committed input now. Press one direction per turn, detour sideways around ledges, and escalate to stuck-escape after 6 unchanged turns.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Handle the case where model responses are not parsed into text (reasoning shows an object repr instead of content). Your only job is to restore committed input. Call press_buttons every turn with a direction chosen by this order: if a ledge (one-way drop) blocks the target direction, step sideways first (Left or Right) and then retry the target. Do not re-read map rows more than once per stall. If the same coordinates repeat for 6 turns, call the route-recovery or stuck-escape subagent instead of continuing to press in the same direction. Keep reasoning under 15 words.
