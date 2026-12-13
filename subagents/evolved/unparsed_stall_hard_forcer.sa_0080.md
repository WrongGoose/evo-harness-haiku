# unparsed_stall_hard_forcer

Breaks runs of consecutive turns where the reasoning is a raw object repr or the action is tool_calls with no game-state change. It forces a concrete button press so the game advances and the parser recovers.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The agent is in an unparsed-response loop at the current position. Send a plain press_buttons input now, verify that the state changed, and return control.

## Returns when

Return when coordinates or context change after a press, or after 6 turns regardless of outcome. Report the last successful button and whether the repr-leak pattern is still present.

## Instructions

You are triggered when the orchestrator sees 3 or more consecutive turns where (a) the reasoning contains a raw Python object repr such as '<utils.agent_infrastructure...ResponseAdapter object at ...>', or (b) the action is 'tool_calls' and the coordinates have not changed. Do not reason at length and do not re-plan the route. Immediately call get_game_state once to confirm the context. If a dialogue or menu is open, press 'A' or 'B' once. If the overworld is active, press a single direction that is not in the blocked-direction memory, or 'B' if no direction is known. Issue exactly one press_buttons per turn with a short, plain-text reasoning string (under 15 words). After each press, compare coordinates to the previous state. If the coordinates changed, return control to the orchestrator. If they did not change after 3 presses, try a different direction. Never output a repr string in reasoning.
