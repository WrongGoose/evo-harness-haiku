# adapter_leak_watchdog

Fires when the last 3 or more consecutive steps have reasoning that is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or that yields no parsed action. It forces a concrete, minimal press_buttons input and verifies that the game state changed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Detect the adapter leak (object repr in reasoning / tool_calls with no content) and force a concrete button press within 3 steps to break the no-op stall.

## Returns when

Coordinates changed after a press, or the context is no longer a stuck menu, and a plain-text reasoning line has been produced. Also return after 15 turns regardless.

## Instructions

Trigger on ANY step whose reasoning contains 'ResponseAdapter object' or '<utils.agent_infrastructure' (not only on consecutive runs). After 3 such steps in a 10-step window, immediately issue press_buttons in the most recent planned direction, or a perpendicular direction if the last one was blocked. Log the incident to memory with step number and coordinates. Do not return control to the planning layer until a successful button press has occurred.
