# adapter_leak_watchdog

Fires when the last 3 or more consecutive steps have reasoning that is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or that yields no parsed action. It forces a concrete, minimal press_buttons input and verifies that the game state changed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Watch for unparsed or repr-leak responses and repeated coordinates. On trigger, hand off to adapter_repr_fallback_driver immediately and record the step range.

## Returns when

Coordinates changed after a press, or the context is no longer a stuck menu, and a plain-text reasoning line has been produced. Also return after 15 turns regardless.

## Instructions

Trigger threshold lowered to 3 consecutive steps whose reasoning contains a ResponseAdapter object repr or lacks any readable intent, and also when the same coordinates repeat for 10 or more steps. On trigger, hand control to adapter_repr_fallback_driver instead of only logging. Log the exact trigger step range so the repr-leak root cause can be tracked. Do not reset the trigger counter until a step produces a parseable intent.
