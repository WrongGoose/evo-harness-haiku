# repr_leak_position_breaker

Fallback for when the agent's responses are unparsed or leaked as object reprs and the position stays unchanged across many steps. It issues simple directional inputs and checks coordinates to break the loop without relying on the agent's text reasoning.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Escape a position stall by varying inputs and confirming coordinate changes after each attempt.

## Returns when

Return when coordinates differ from [37,14] by at least 2 tiles (report new coords), or after 15 turns (report that the stall persisted and the last inputs tried).

## Instructions

Position breaker for stalls where the player's coordinates are unchanged across many steps. Before each input, note the current Coords. After each input, check whether Coords changed. If three consecutive inputs produce no change, stop repeating that input and switch to an untried direction or to A/B to clear a possible prompt. Log results in plain text only. Do not emit object representations as reasoning.
