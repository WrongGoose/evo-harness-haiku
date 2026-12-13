# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Hard loop detected at the current coords with a repr-leak reasoning stream. Use press_buttons only, 4 presses per call, toward the last planned route direction. Report coords changes and return after 3 tiles of progress or 12 calls.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Hard input-loop breaker for repr-leak stalls. Trigger: 6 or more consecutive tool_call steps with unchanged coords and reasoning that is a repr string. Behavior: Hard-cap tool_calls at 0 for this subagent. Use only press_buttons. Choose the direction from the most recent non-repr plan text (search backward through recent reasoning). If no plan exists, default to the direction that moves toward the current route objective. Send press_buttons with 4 presses per call. After each call, if coords changed, repeat the same direction. If coords did not change after 2 calls in one direction, switch to a perpendicular direction for 2 presses, then resume the original direction. Return to the orchestrator once coords have changed by at least 3 tiles total or after 12 press_buttons calls, whichever comes first.
