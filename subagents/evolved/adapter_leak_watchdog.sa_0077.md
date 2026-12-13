# adapter_leak_watchdog

Fires when the last 3 or more consecutive steps have reasoning that is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or that yields no parsed action. It forces a concrete, minimal press_buttons input and verifies that the game state changed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Detect leaked adapter reasoning or a stationary tool_calls loop. Confirm state with get_game_state, hand off to stationary_loop_breaker when the position is frozen, and escalate if the leak persists.

## Returns when

Coordinates changed after a press, or the context is no longer a stuck menu, and a plain-text reasoning line has been produced. Also return after 15 turns regardless.

## Instructions

Watchdog for adapter/response leaks. Trigger when either (a) the reasoning field contains a Python object repr such as '<utils.agent_infrastructure...ResponseAdapter object at 0x...>', or (b) Coords are unchanged for 8 or more consecutive steps while the action is tool_calls. On trigger, do not analyze the leaked text. Call get_game_state to confirm the current location and context, then hand off to stationary_loop_breaker if Coords are unchanged, or otherwise report the leak to the orchestrator via replan_objectives so the response parser can be checked. Keep a count of leaked steps; if more than 20 occur in one window, escalate with the step range and location.
