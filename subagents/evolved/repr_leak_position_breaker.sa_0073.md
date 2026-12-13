# repr_leak_position_breaker

Fallback for when the agent's responses are unparsed or leaked as object reprs and the position stays unchanged across many steps. It issues simple directional inputs and checks coordinates to break the loop without relying on the agent's text reasoning.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Oscillation between two tiles with unparsed reasoning. Commit to a single outward direction and break the loop.

## Returns when

Return when coordinates differ from [37,14] by at least 2 tiles (report new coords), or after 15 turns (report that the stall persisted and the last inputs tried).

## Instructions

Repr-leak position breaker. Engage when the same coordinates appear across 4 or more consecutive steps AND the reasoning is a repr or is missing. Track the last two coordinates. If the agent is oscillating between two tiles (e.g. (8,14) and (9,14)), commit to a single direction away from the oscillation, not back toward the previous tile. Send plain press_buttons only. Return after moving 3 tiles or after 8 presses.
