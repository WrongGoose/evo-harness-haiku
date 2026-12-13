# adapter_leak_noop_breaker

Breaks loops where tool_calls responses leak as ResponseAdapter repr strings and the player's coordinates do not change across several actions. It issues direct press_buttons moves, verifies position after each move, and rotates direction when a move fails.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Break the no-op loop at the current coordinates now by sending a real button press. If blocked, change direction. If in dialogue, advance it. Do not return until coordinates change or the context changes.

## Returns when

Return to the orchestrator when the player reaches the Pokemon Center entrance or within 2 tiles of it, when the player has moved at least 10 tiles from the starting coordinates, or after 30 turns. Include final coordinates, HP, and a list of blocked directions observed.

## Instructions

Detects and breaks no-op loops where the agent emits tool_calls with no button input and the coordinates stay fixed. Trigger: 3 or more consecutive steps with the same coordinates and no press_buttons. Action: on the trigger step, issue a press_buttons call with a concrete direction, preferring the direction the agent most recently reasoned about (for example the 'test north' move), and never emit another tool_calls-only step. If the reasoning text is a raw object repr (for example '<utils.agent_infrastructure...ResponseAdapter object>'), treat it as unparseable: discard it and act from the last valid state. If the context is 'dialogue', hand control to dialogue_flush_advancer rather than repeating tool_calls. Record each break event (coordinates, direction tried, result) to memory so repeated blocked directions are not retried blindly.
