# identical_state_loop_breaker

Detects when the game state (location and coordinates) has not changed across many consecutive steps despite repeated tool calls, and forces a change of action category: dismiss any hidden menu or dialogue, then try a different direction, then verify the result with get_game_state.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Break identical-state loops: any 3 consecutive steps with unchanged coords triggers an immediate, different, verified button input.

## Returns when

Coordinates or location have changed from the stuck position (return new coords and the successful input), OR the escalation ladder has run twice without success (return 'hard_blocked' with the list of attempted inputs).

## Instructions

Trigger on any step sequence where Location and Coords are unchanged for 3 or more consecutive steps, regardless of whether the step action is press_buttons or tool_calls. Treat tool_calls steps that did not produce a press_buttons action as no-ops. When triggered, do not produce analysis-only output. Immediately call press_buttons with a direction different from the last one tried, verify coords with get_game_state, and log the result. If the agent has tried the same direction 2+ times at the same tile, change direction or perform an A/B interaction instead. Escalate to tool_call_no_op_breaker if the loop persists for 6+ steps.
