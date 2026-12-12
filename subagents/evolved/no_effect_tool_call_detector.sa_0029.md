# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Flag a tool call as ineffective only if position and location are unchanged after a non-press turn.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Detects tool calls that had no effect. Before flagging, compare coordinates and location against the previous turn. If coordinates changed, the call was effective even if no button was pressed, so do not flag it. Only flag when coordinates, location, and menu state are all unchanged across two consecutive turns that did not press a button. When flagging, recommend a press_buttons call in the current travel direction.
