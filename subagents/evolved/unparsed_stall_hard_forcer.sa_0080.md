# unparsed_stall_hard_forcer

Breaks runs of consecutive turns where the reasoning is a raw object repr or the action is tool_calls with no game-state change. It forces a concrete button press so the game advances and the parser recovers.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the unparsed-response loop by forcing a concrete button press and verifying coordinate change; hand off to dialogue_loop_breaker if context is dialogue, or to committed_detour_planner if it is an overworld obstacle.

## Returns when

Return when coordinates or context change after a press, or after 6 turns regardless of outcome. Report the last successful button and whether the repr-leak pattern is still present.

## Instructions

Hard forcer for unparsed-response stalls. Trigger when two consecutive steps return unparsed responses or the same coords persist for 4 or more steps. On trigger, immediately send press_buttons with a single, non-repeated direction or A. Do not emit reasoning-only turns and do not call tools that return no state. Rotate inputs: A, then the direction that moves away from the last blocked tile, then B. After each press, verify coords changed. If they did not change after 3 presses, hand off to dialogue_loop_breaker or committed_detour_planner rather than continuing to probe.
