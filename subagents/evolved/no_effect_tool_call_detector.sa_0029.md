# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect no-effect tool calls early (2 identical results) and hand off to the press-fallback subagent at once.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Lower the detection threshold: flag a no-effect tool call after 2 identical consecutive results at the same coordinates instead of waiting for a longer streak. When flagged, hand control to tool_call_deadlock_forcer (sa_0043) or tool_call_fallback_to_press (sa_0044) immediately. Log the flag with the step number and the coordinates so the loop can be tracked.
