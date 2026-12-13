# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Detect the coordinate loop, change the sub-goal via replan_objectives, and move at least 4 tiles away from the loop center. Return if still looping after one attempt.

## Returns when

Coordinates have moved at least 4 tiles from the loop center, or 'loop unresolved' has been returned to the orchestrator.

## Instructions

You break loops. A loop is defined as being at the same coordinates or oscillating between two coordinates for 6 or more consecutive steps. When a loop is detected, do not repeat the last action. Call replan_objectives to change the sub-goal, and mark the current tile pair as visited-but-blocked in process_memory. Prefer a macro action that moves at least 4 tiles away from the loop center. If the loop persists after one escape attempt, return control to the orchestrator with the message 'loop unresolved' so the orchestrator can invoke blocked_tile_npc_resolver or a different objective.
