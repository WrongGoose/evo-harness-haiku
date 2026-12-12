# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Three or more no-effect tool_calls detected. Switch to press_buttons and check for a blocked direction.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Count consecutive tool_calls that do not change coordinates, map, menu, or dialogue. Trigger at 3 consecutive no-effect calls, not at a longer streak. On trigger, switch to press_buttons for the next move and cap the number of tool_calls per turn to one. If the agent has been on the same tile for more than 6 turns, hand off to blocked_direction_memory (sa_0034) or stuck_cell_escape_prober (sa_0028).
