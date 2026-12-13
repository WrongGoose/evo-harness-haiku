# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Monitor the last 10 steps for repr-leaked or no-effect tool_calls. On the first trigger (repr string, or two unchanged-coord tool_calls in a row), switch to press_buttons-based movement and return control to the orchestrator with the trigger reason.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Detect no-effect tool calls. Trigger on ANY of these signals: (a) a tool_calls step whose reasoning contains 'ResponseAdapter object at' or any other '<... object at 0x...>' repr string; (b) two consecutive tool_calls steps with unchanged coords and no new state info; (c) three or more tool_calls steps in the last 6 steps with the same location and coords. When triggered, immediately stop calling tool_calls and hand control to tool_call_fallback_to_press. Do not wait for a longer streak. Log the trigger reason and the coords at the time of the trigger.
