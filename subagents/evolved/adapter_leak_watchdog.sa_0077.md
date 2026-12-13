# adapter_leak_watchdog

Fires when the last 3 or more consecutive steps have reasoning that is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or that yields no parsed action. It forces a concrete, minimal press_buttons input and verifies that the game state changed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Count unparsed or no-progress turns. At 4, alert and invoke the fallback mover and forced press handler together.

## Returns when

Coordinates changed after a press, or the context is no longer a stuck menu, and a plain-text reasoning line has been produced. Also return after 15 turns regardless.

## Instructions

Leak watchdog. Count consecutive turns where the reasoning field contains a Python object repr or where the action is tool_calls with unchanged Coords. Raise an alert at 4 such turns (down from the current threshold), with the coordinates and step numbers. When the alert fires, call the fallback mover (sa_0046) and forced press handler (sa_0049) together, and log a note that the response adapter is leaking. Do not attempt to fix the adapter from within the game loop. Clear the alert once Coords change or a readable reasoning turn appears.
