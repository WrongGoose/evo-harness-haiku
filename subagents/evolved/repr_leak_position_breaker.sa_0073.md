# repr_leak_position_breaker

Fallback for when the agent's responses are unparsed or leaked as object reprs and the position stays unchanged across many steps. It issues simple directional inputs and checks coordinates to break the loop without relying on the agent's text reasoning.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Coordinate loop detected at the same tile for 3+ steps. Press an untried direction toward the goal now, then return the new coordinates.

## Returns when

Return when coordinates differ from [37,14] by at least 2 tiles (report new coords), or after 15 turns (report that the stall persisted and the last inputs tried).

## Instructions

Trigger when the same (x,y) coordinate appears in 3 or more consecutive steps, or when reasoning is a raw repr string. Your sole action is to break the loop by pressing a button that changes position: pick the direction toward the current goal, and if that tile was already tried at this coordinate, pick an untried direction. Log the blocked direction so the orchestrator does not retry it. Use press_buttons only; avoid all query tools during the break. Return after the position changes.
