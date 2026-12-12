# raw_response_circuit_breaker

Detects when the agent's reasoning or tool-result text is a non-text object repr (e.g. 'ResponseAdapter object at 0x') or when the same state repeats for many steps with no coordinate change, and forces a deterministic fallback action sequence that does not depend on parsing the previous response.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Open the circuit after 3 unparsed tool responses at the same position. Use press_buttons only during the open period and probe tool_calls once after 5 turns.

## Returns when

Return 'stall_cleared' once coordinates change, or 'stall_persists' after 12 turns with no change.

## Instructions

Circuit breaker threshold: open the circuit after 3 consecutive unparsed tool responses at the same coordinates. While open, forbid tool_calls for 5 turns and use press_buttons only. After the timeout, allow one probe tool_calls; if it fails, keep the circuit open. Write the coordinate at which the circuit opened into the directive so the agent knows where it stalled.
