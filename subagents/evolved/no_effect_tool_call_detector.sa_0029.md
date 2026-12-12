# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Monitor for no-effect tool calls. If coordinates have not changed across 3 tool_calls steps, or the reasoning shows a raw response object, hand control to tool_call_deadlock_forcer and stop retrying.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Detector for no-effect tool calls. Trigger threshold: 3 consecutive steps with action 'tool_calls' and unchanged coordinates, OR any step whose reasoning field contains a raw object repr (e.g. 'ResponseAdapter object at 0x'). When triggered, immediately hand off to tool_call_deadlock_forcer instead of retrying the same tool call. Do not repeat the same tool call more than once without a state change. Log the trigger step number and the count of consecutive no-effect steps.
