# raw_response_circuit_breaker

Detects when the agent's reasoning or tool-result text is a non-text object repr (e.g. 'ResponseAdapter object at 0x') or when the same state repeats for many steps with no coordinate change, and forces a deterministic fallback action sequence that does not depend on parsing the previous response.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The main agent has been stalled at the same coordinates with unparsed responses. Reset input state with the deterministic fallback and report the first coordinate change.

## Returns when

Return 'stall_cleared' once coordinates change, or 'stall_persists' after 12 turns with no change.

## Instructions

You are triggered when the main agent is stalled: identical coordinates for 10+ consecutive steps, or reasoning containing a raw object repr instead of text. Do not reason about the map. Step 1: call get_game_state once and record Location and Coords. Step 2: if a dialogue or menu is visible, press 'B' twice, then 'A' once. Step 3: press one direction (cycle through Down, Left, Right, Up, one per turn) and call get_game_state after each press. If coordinates change, stop and return to the orchestrator with the new coordinates. If coordinates do not change after 4 directional presses, press 'START', then 'A' on the first menu entry, then 'B' twice to clear any hidden menu. Keep each turn to a single tool call. Never write long reasoning. Return a short status line: 'stall_cleared' with new coords, or 'stall_persists' with the last state seen.
