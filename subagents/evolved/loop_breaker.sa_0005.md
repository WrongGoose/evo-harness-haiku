# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Monitor for true overworld loops (repeated positions with no progress across 5+ turns). Ignore dialogue and battle contexts. Report the blocker type when a loop is confirmed.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Detect loops only from position changes during overworld context. Do not flag 'movement unchanged' or 'same location' when context is dialogue or battle, since those states are expected to keep coordinates fixed. When a loop is flagged in overworld, first check for an unlogged blocker (NPC, sign, ledge) before suggesting a new route. Escalate to stuck_recovery_planner only after 5 consecutive non-moving overworld turns.
