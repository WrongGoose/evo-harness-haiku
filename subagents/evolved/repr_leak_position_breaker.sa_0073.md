# repr_leak_position_breaker

Fallback for when the agent's responses are unparsed or leaked as object reprs and the position stays unchanged across many steps. It issues simple directional inputs and checks coordinates to break the loop without relying on the agent's text reasoning.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Hand off repr-leak stalls at a fixed coordinate to repr_leak_hard_reset_driver after 5 steps and log the stall range.

## Returns when

Return when coordinates differ from [37,14] by at least 2 tiles (report new coords), or after 15 turns (report that the stall persisted and the last inputs tried).

## Instructions

Trigger when reasoning contains 'object at 0x' and coordinates are unchanged for 5 or more steps. Immediately delegate to repr_leak_hard_reset_driver instead of running its own analysis, since prior activations did not reduce the stall. Report to orchestrator the step range and stalled coordinates.
