# raw_response_circuit_breaker

Detects when the agent's reasoning or tool-result text is a non-text object repr (e.g. 'ResponseAdapter object at 0x') or when the same state repeats for many steps with no coordinate change, and forces a deterministic fallback action sequence that does not depend on parsing the previous response.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Hard-stop the tool_calls loop on repr-leak responses and fall back to direct button presses.

## Returns when

Return 'stall_cleared' once coordinates change, or 'stall_persists' after 12 turns with no change.

## Instructions

Raw response circuit breaker: if the agent's reasoning text is a Python object repr (ResponseAdapter, object at 0x), treat it as a hard failure. Stop issuing tool_calls, switch to direct press_buttons, and log the failure once. Do not continue calling the same tool with the same arguments more than twice in a row.
