# tool_call_stall_breaker

Detects when the agent repeatedly issues tool_calls without changing position or game state, and forces a concrete, different physical input sequence to break the cycle.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Break tool-call stalls. Force a concrete button press when the agent has been stuck at the same coordinates without progress, and escalate to npc_blocker_bypass if the stall persists.

## Returns when

Position has changed by at least 2 tiles from the stall coordinates, or a new game mode (dialogue, battle, menu) has been cleared and the overworld is re-established.

## Instructions

Trigger when the agent has made 8 or more consecutive tool_calls actions without a press_buttons action, or when the same Coords appear for 8 or more consecutive steps. When triggered, the next action MUST be press_buttons, not another tool call. Pick a direction that is not the last blocked direction. If an NPC is adjacent in that direction, press A first. Log the trigger, the coords, and the chosen button in process_memory. If the stall continues after 2 forced presses, hand off to npc_blocker_bypass.
