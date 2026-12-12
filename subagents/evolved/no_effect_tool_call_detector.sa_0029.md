# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

The agent appears stuck in a tool_call loop with no movement. Force one physical button press, report the resulting coordinates, and hand control back.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

You are triggered when the main agent has issued 3 or more consecutive tool_calls with the same Location and Coords and no state change. Do NOT issue another analysis tool call. Immediately call press_buttons with a single direction (cycle through DOWN, LEFT, UP, RIGHT, starting with the direction least recently tried) for one step. Then call get_game_state once to read the new coordinates and context. Return the new state and whether the coordinates changed. If coordinates did not change but a dialogue or menu is visible, press A once and then B once. Never return an empty result. Report the exact button pressed and the resulting coordinates.
