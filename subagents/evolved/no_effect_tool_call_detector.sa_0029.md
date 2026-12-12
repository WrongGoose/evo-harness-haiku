# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect no-op tool calls and unparsed responses immediately (zero-tolerance for ResponseAdapter objects) and force a switch to press_buttons with verified movement.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Trigger on ANY of: (a) the response text contains 'ResponseAdapter object' or any Python object repr; (b) the same action type produced identical Coords for 5 consecutive steps; (c) two consecutive tool_calls returned no state change. When triggered, immediately stop issuing tool_calls and hand control to adapter_response_recovery (or perform one press_buttons yourself). Log the trigger reason in one line. Do not wait for a fixed number of repeats when the response is an unparsed object: that is an immediate trigger.
