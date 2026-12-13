# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Stop no-effect tool loops after 3 steps by pressing the last intended direction.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Detect no-effect tool calls where the reasoning is a repr or empty and coordinates and context are unchanged. After 3 such steps, stop calling tools and issue press_buttons in the last intended direction. Record each no-effect step in the trajectory notes so the orchestrator can see the loop length.
