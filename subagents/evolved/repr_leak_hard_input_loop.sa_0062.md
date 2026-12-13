# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Escape the repr-leak stall at Route22 [16,15]. Get a coordinate change by probing directions one press at a time, and do not repeat a blocked direction.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Trigger: activate immediately when the reasoning field is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object') for 3 or more consecutive steps, OR when the same Coords persist across 4 or more consecutive steps while the agent is issuing tool_calls. Behavior: stop issuing tool_calls. Issue a single press_buttons call with one direction, then read Coords. If Coords did not change, that direction is blocked: record it and try a different direction in this order: perpendicular (up or down), then the reverse, then the original. Never repeat the same blocked direction more than twice in a row. Do not issue more than 3 presses without a coordinate change before rotating direction. If all four directions are blocked at the same cell, call replan_objectives or hand off to stuck_cell_escape_prober. Always log the coordinates before and after each press so the reasoning stays readable.
