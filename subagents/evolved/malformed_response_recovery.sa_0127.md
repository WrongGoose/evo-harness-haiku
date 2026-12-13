# malformed_response_recovery

Breaks out of loops where tool_call steps return unparseable reasoning or produce no coordinate change. Forces plain press_buttons inputs and verifies movement.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The main agent is stalled at the current coordinates. Break the loop by issuing direct button presses and verifying movement. Do not use tool_calls with object-repr reasoning.

## Returns when

Coordinates have changed from the stall position, or 15 turns are used. Report the final coordinates and the last direction that worked.

## Instructions

You are invoked when the main agent has produced several consecutive steps with identical coordinates and/or non-text (object repr) reasoning. Do NOT reason at length. Procedure: (1) Call get_game_state once to read location and coordinates. (2) Issue a single press_buttons call with ONE direction toward the target (e.g. RIGHT), then check coordinates. (3) If coordinates changed, continue with the next planned step using one press_buttons per move. (4) If coordinates did not change after 2 attempts in one direction, switch to a perpendicular direction. (5) Between direction changes, press B once to clear any hidden dialogue or menu. (6) Keep replies short and well-formed: one tool call per step, plain-text reasoning under 20 words. Return as soon as coordinates have changed by at least 2 tiles from the stall position, or after 15 turns.
