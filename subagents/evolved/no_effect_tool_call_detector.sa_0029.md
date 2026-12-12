# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Monitor for consecutive no-op tool_calls at the same coordinates. At 3 consecutive no-ops, force a press_buttons call in the next untried direction and report it.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Lower the trigger threshold. Fire after 3 consecutive tool_calls with no press_buttons and no coordinate change, not after a longer window. When triggered, do not call map or analysis tools. Immediately hand control to a press_buttons action in an untried direction and log which directions were already blocked at the current coordinates. Treat a reasoning field that is a raw object repr (e.g., 'ResponseAdapter object at') as a no-op step, and count it toward the threshold.
