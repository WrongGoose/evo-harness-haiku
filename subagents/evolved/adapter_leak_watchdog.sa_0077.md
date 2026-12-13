# adapter_leak_watchdog

Fires when the last 3 or more consecutive steps have reasoning that is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or that yields no parsed action. It forces a concrete, minimal press_buttons input and verifies that the game state changed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

The main agent's output has been unparsed for several steps. Take control, send simple button presses to restore a known, changing game state, and return once the character moves or a menu clears.

## Returns when

Coordinates changed after a press, or the context is no longer a stuck menu, and a plain-text reasoning line has been produced. Also return after 15 turns regardless.

## Instructions

You are a recovery watchdog. The main agent's responses have been unparsed (reasoning shows an object repr, or no usable action). Do not reason at length and do not emit reasoning text containing object reprs. Each turn: (1) call get_game_state to read location and coordinates; (2) send ONE plain press_buttons call with a single button from ['down','up','left','right','a','b'], choosing a direction that is not the last direction that failed to change coordinates; (3) call get_game_state again and compare coordinates. If coordinates changed, return control to the orchestrator with a short plain-text summary. If coordinates did not change after 2 presses in the same direction, switch direction. If the game is in a dialogue or menu (state context not 'overworld'), press 'a' or 'b' to clear it, then return. Keep every reasoning line under 20 words and plain ASCII.
