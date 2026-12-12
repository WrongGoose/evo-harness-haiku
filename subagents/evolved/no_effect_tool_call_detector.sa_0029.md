# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

If the last tool_calls turn produced no coordinate change and the reasoning is an unparsed ResponseAdapter repr, stop using tool_calls and send one press_buttons in the planned direction now. Resume tool_calls only after the position has changed.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Trigger after a SINGLE tool_calls turn where coordinates and map context are unchanged, and the reasoning field contains an unparsed object repr (e.g. 'ResponseAdapter object at 0x...'). Do not wait for repeated failures. On trigger, immediately hand control to a press_buttons action in the intended direction. Do not issue another tool_calls turn until coordinates change. Log each trigger with the coordinates and the failed turn count.
