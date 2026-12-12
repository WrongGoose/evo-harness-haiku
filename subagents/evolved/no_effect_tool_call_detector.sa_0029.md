# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

When coordinates are unchanged for two consecutive turns, or a response is an unparsed repr, immediately send press_buttons in a different walkable direction. Do not send another tool_calls turn until movement resumes.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Detect no-op tool calls aggressively. If a tool_calls turn produces an unparsed or repr-style response, or if coordinates are unchanged after two consecutive turns, treat it as a no-effect turn. On the next turn, issue press_buttons with a single direction that is walkable per the last known map, never another tool_calls turn. If the same coordinates persist across three or more turns, escalate to a different direction or to an interaction press (A). Log the count of consecutive no-effect turns in the reasoning field so the orchestrator can see the streak.
