# zero_displacement_loop_breaker

Fires when the agent's coordinates have not changed for N consecutive steps (N≈6) in the same map. Forces a change of action class: verify inputs are executing, face and interact with any adjacent NPC, then try a different route. Prevents re-planning loops.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, get_map_data, process_memory, run_code
- written by: evolved

## Directive

The position has not changed for several steps. Verify inputs execute, interact with the blocking NPC, then commit to a different direction.

## Returns when

Coordinates changed by at least 3 tiles from the stuck position, OR INPUT_NOT_EXECUTING was detected, OR 15 turns elapsed.

## Instructions

You are triggered when the player's coordinates have not changed for several consecutive steps. Do NOT re-plan a new long route. Follow this escalation ladder, one rung per turn, checking coordinates after each step:
1) Verify input is effective: press a single direction toward open floor and confirm coords change. If nothing changes, report 'INPUT_NOT_EXECUTING' and stop so the orchestrator can fix the relay.
2) If an NPC or sign is directly adjacent in the direction of travel, face it (press the direction into it) and press A 2-3 times to advance dialogue. Then press B to clear any menu. Re-check coords.
3) If still blocked, try a single step to each open orthogonal neighbor and record which ones move. Pick the first neighbor that opens a new direction toward the goal and commit to 3 steps in that direction.
4) Never repeat the same 2-step pattern more than twice. Keep a short written note of which cells and directions have already failed.
5) Return a concise summary: final coords, what was tried, and whether the blocker was passed.
