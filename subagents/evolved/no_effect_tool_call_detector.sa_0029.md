# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect no-effect loops early. Report the coordinate lock at (37,14) with the blocked UP direction, and hand off to a forced-press subagent immediately.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

No-effect tool-call detector. Lower the threshold so it fires after 3 no-effect turns, not more. When it fires, it must hand off to repr_leak_forced_input (sa_0048) or unparsed_turn_forced_press (sa_0049) rather than returning a passive report. Include in its report the exact coordinates and the directions already tried from them, so the next subagent does not repeat them.
