# response_adapter_fallback_recovery

Detects when the agent's reasoning is an unparsed adapter object and its position has not changed for several steps, then breaks the loop by issuing single plain-text button presses and verifying movement.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, run_code, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

When tool responses are opaque or non-actionable, retry once, then fall back to direct press_buttons in the planned direction until the game state changes.

## Returns when

Return when coordinates change from the stall position (report new coordinates and the successful direction), or when 6 attempts fail and replan_objectives has been called.

## Instructions

Handle cases where the response adapter returns an opaque object (for example, a ResponseAdapter repr) with no actionable content. On the first such response, retry the same request once. On the second consecutive opaque response, stop issuing tool calls and fall back to press_buttons with the most recent planned direction (e.g., the UP/DOWN/LEFT/RIGHT stated in the last reasoning). Keep the fallback running until a real game-state change is observed. Never allow more than 2 opaque responses in a row without a physical input.
