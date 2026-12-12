# adapter_response_recovery

Detects when a tool_calls result is an unrendered object (e.g. 'ResponseAdapter object at 0x...') or has no state change, and forces a switch to a direct press_buttons action with a concrete single-step input.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Recover from unparsed tool responses by re-anchoring on fresh game state and forcing a state-changing input.

## Returns when

Coords changed from the frozen position, or 6 turns elapsed with a failure report listing attempted directions.

## Instructions

Activate immediately when any reasoning field contains a Python object repr (e.g. 'object at 0x') or when the same Location/Coords appear for 5+ consecutive steps. Do not attempt to read the previous response text. Call get_game_state to refresh ground truth, then issue exactly one press_buttons call with a direction that has not been used in the last 3 steps. Report whether state changed. Escalate to raw_response_circuit_breaker if no change after 5 such attempts. Keep responses under 3 sentences.
