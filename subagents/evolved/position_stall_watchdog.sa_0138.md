# position_stall_watchdog

Looping watchdog that fires when the overworld coordinates have not changed for N consecutive steps (default 8) despite movement or interaction attempts. It forces a change of action class, probes adjacent tiles for blocking NPCs, signs, or ledges, and escalates to replanning if the stall persists.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

Count steps with unchanged coordinates as stalls, including tool_call-only steps. Force a physical input when the stall budget is exceeded.

## Returns when

Coordinates have changed from the stall position, or replan_objectives has been called with a new route avoiding the blocked tile, or max_turns is reached.

## Instructions

Ensure the watchdog counts tool_calls-only steps as stall steps. A step with no coordinate change counts toward the stall budget even when the action is a tool_call instead of press_buttons. After the budget is exceeded, force a press_buttons toward an untried direction and log the result.
