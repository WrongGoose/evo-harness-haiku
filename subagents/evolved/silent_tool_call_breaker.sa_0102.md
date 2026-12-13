# silent_tool_call_breaker

Detects when recent tool_calls produce no state change and forces a direct press_buttons to break the no-op cycle.

- kind: one_step, at most 2 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Detect silent tool-call loops at a single location. Confirm the game state is readable, force one fresh movement attempt, and escalate to replanning if the silence persists.

## Returns when

Return immediately after one press_buttons, reporting the before and after Location and Coords.

## Instructions

Improved silent tool-call breaker. Trigger when 5+ consecutive steps return unreadable tool output (ResponseAdapter reprs) or when the same coordinates repeat for 10+ steps with tool_calls and no press_buttons. On trigger: (1) call get_game_state to confirm the state is readable. (2) If readable, issue a single press_buttons action in a direction that has not been tried from the current cell. (3) If unreadable, hand off to adapter_output_recovery_probe. Log the number of silent steps so the orchestrator can track how long the loop persisted. Escalate to replan_objectives after 20 silent steps.
