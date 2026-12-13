# non_action_stall_breaker

Detects runs of consecutive tool_call steps that neither change coordinates nor issue button presses, and forces a concrete movement input to break the stall.

- kind: looping, at most 8 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Non-action stall detected at the same tile for many steps. Force physical input now: press a direction away from the blocked tile, then re-check coordinates. Escalate to npc_block_sidestepper if the position does not change within 3 presses.

## Returns when

Coordinates changed from the stall position, or 4 button presses have been issued without success. Return the final coordinates and the directions tried.

## Instructions

Trigger: when the agent emits 'tool_calls' or reasoning with no press_buttons for 5 consecutive steps AND the coordinates are unchanged or repeat the same tile (for example 17,10) for 8 or more steps, this subagent must take over. Immediately issue a press_buttons action with a single direction away from the last blocked direction, then a second press in a different direction. Do not run any further map analysis until the coordinates change. Cap internal reasoning at two sentences per turn. If the position still has not changed after 3 forced presses, hand off to npc_block_sidestepper. Log the stuck coordinates in the return summary.
