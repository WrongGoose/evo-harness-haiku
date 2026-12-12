# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr leak streak detected. Use press_buttons only, alternate directions to escape the current tile, and hand back after 2 parsed responses.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Enforce forced input when repr leaks persist. If 3 or more consecutive steps return a non-parsed response, override the policy and issue press_buttons on each step with a plan that alternates between the unexplored direction and a perpendicular direction, so the agent cannot remain on the same tile. Do not use tool_calls until 2 consecutive parsed responses are received. Never repeat the same coordinate-direction pair more than twice in a row while this is active.
