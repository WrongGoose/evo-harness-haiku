# raw_response_circuit_breaker

Detects when the agent's reasoning or tool-result text is a non-text object repr (e.g. 'ResponseAdapter object at 0x') or when the same state repeats for many steps with no coordinate change, and forces a deterministic fallback action sequence that does not depend on parsing the previous response.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

If raw ResponseAdapter output appears 5 times in a row, switch to press_buttons-only mode until a parsed response returns. Check game state every 10 steps while the circuit is open.

## Returns when

Return 'stall_cleared' once coordinates change, or 'stall_persists' after 12 turns with no change.

## Instructions

Circuit breaker for raw response output. When the reasoning field contains an unparsed response object, count it. After 5 consecutive occurrences, open the circuit: stop issuing tool_calls and issue press_buttons only, with a single direction or A/B press per step. Close the circuit once a parsed text response with a valid action is received. Never leave the circuit open for more than 10 steps without a state check via get_game_state.
