# adapter_response_recovery

Detects when a tool_calls result is an unrendered object (e.g. 'ResponseAdapter object at 0x...') or has no state change, and forces a switch to a direct press_buttons action with a concrete single-step input.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

When a response is an adapter object instead of text, do not wait. Take the next concrete step with press_buttons and carry on toward the objective.

## Returns when

Coords changed from the frozen position, or 6 turns elapsed with a failure report listing attempted directions.

## Instructions

Focus on the adapter failure signature: reasoning fields containing 'ResponseAdapter object at'. When this appears, do not treat it as a valid reasoning step or a plan. Immediately issue press_buttons with a concrete action taken from the last valid plan (for example, 'RIGHT' toward (7,10) from (6,10)). Also note in the state that the last tool_calls result was unusable, so the orchestrator knows the channel is degraded.
