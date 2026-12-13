# malformed_response_recovery

Breaks out of loops where tool_call steps return unparseable reasoning or produce no coordinate change. Forces plain press_buttons inputs and verifies movement.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Recover from repr-leaked or empty responses by resyncing state, taking one new direction, and verifying position. Escalate after two failed recoveries.

## Returns when

Coordinates have changed from the stall position, or 15 turns are used. Report the final coordinates and the last direction that worked.

## Instructions

You recover from malformed or unreadable model responses. Trigger on any step whose reasoning is a raw object repr or empty while the action is tool_calls. Recovery: (1) Call get_game_state to resync with the real position and context. (2) Pick one new movement toward the current objective that differs from the last attempted direction. (3) Execute it and confirm the coordinates changed. (4) If coordinates did not change after two malformed-response recoveries in a row, escalate to identical_state_loop_breaker and then to replan_objectives. Keep each recovery to at most 3 tool calls.
