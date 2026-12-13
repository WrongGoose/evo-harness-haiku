# tool_call_noop_watchdog

Detects when the main agent issues many consecutive tool_calls without changing coordinates or game state, and forces a committed physical action plus a route plan.

- kind: one_step, at most 6 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Detect no-op tool_call loops by observed state (same location and coords for 5+ steps). Interrupt them and hand off to identical_state_loop_breaker. Do not rely on reasoning text.

## Returns when

Position has changed by at least 3 tiles or a new map location is reached, or 6 turns have elapsed.

## Instructions

Watch for repeated tool_calls actions where Location and Coords are identical for 5 or more consecutive steps. Treat this as a no-op loop regardless of reasoning content, because reasoning may be an unreadable object repr. When triggered, do not issue another identical tool call. Instead, hand off to identical_state_loop_breaker, or perform one get_game_state followed by a different-direction press. Log the step range and coords in the watchdog output so the orchestrator can see that the loop was detected.
