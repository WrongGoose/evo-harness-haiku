# raw_response_circuit_breaker

Detects when the agent's reasoning or tool-result text is a non-text object repr (e.g. 'ResponseAdapter object at 0x') or when the same state repeats for many steps with no coordinate change, and forces a deterministic fallback action sequence that does not depend on parsing the previous response.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Raw-response circuit is open. Use press_buttons only, reopen tool_calls only after sustained movement, and escalate if the stall repeats.

## Returns when

Return 'stall_cleared' once coordinates change, or 'stall_persists' after 12 turns with no change.

## Instructions

Circuit breaker for raw-response failures. Count consecutive steps where the reasoning is an unparsed object repr or the coordinates are unchanged. At 3 such steps, open the circuit: no tool_calls for the next 8 steps, press_buttons only. At 2 consecutive reopen failures, escalate to the orchestrator with a summary: location, coordinates, last 5 directions attempted, and the 'Same location as 2 steps ago' pattern count. Do not reset the circuit on a coordinate change alone; require 3 consecutive moves.
