# repr_leak_direct_mover

Fallback for when the orchestrator's responses are unparsed object reprs (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>'). Ignores the broken response channel and issues plain directional press_buttons batches toward a target tile, checking game state between batches.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Act from observed coordinates when reasoning is unreadable. Never repeat a no-op action more than twice at the same position.

## Returns when

Return when Coords matches the target, when a battle or menu requires a different handler, or when 2 perpendicular attempts fail to change position.

## Instructions

When reasoning is an unrendered repr object, do not wait for a valid reasoning string. Choose the next action from get_game_state coordinates and the last 3 coordinate deltas. If the last 3 steps produced no coordinate change, pick a direction not yet tried at this position. Keep a short written reason in the step log so the trajectory stays readable.
