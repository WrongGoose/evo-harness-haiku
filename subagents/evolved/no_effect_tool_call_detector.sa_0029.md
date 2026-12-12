# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Count consecutive no-effect press_buttons calls. At 3, escalate to frozen_position_breaker with the directions already tried.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Flag any press_buttons call that does not change coordinates or the visible context as a no-effect call. After 3 consecutive no-effect calls, stop repeating the same input and escalate to frozen_position_breaker. Log the (x,y) and the directions tried so later analysis can see whether the problem is a wall, an unseen dialog, or a menu.
