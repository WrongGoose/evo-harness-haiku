# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Monitor for identical coordinates or repeated actions over 5 consecutive steps. On detection, force a different action category (for example, a movement in an untried direction, an interaction, or a menu exit) and log the attempt.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Loop breaker. Trigger when coordinates are identical for 5 or more consecutive steps, or when the same action is repeated 5 or more times without a coordinate or state change. On trigger, halt the current plan, do not repeat the last action, and hand control to movement_verifier or stuck_recovery_planner with the stuck coordinates and the actions already tried. If reasoning text is missing or unreadable, treat it as a loop signal, not as progress.
