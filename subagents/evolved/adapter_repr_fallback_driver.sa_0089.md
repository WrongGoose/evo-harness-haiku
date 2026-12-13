# adapter_repr_fallback_driver

Detects consecutive unparsed responses (reasoning containing a ResponseAdapter object repr or empty intent) and takes over with deterministic, parseable button inputs so the game advances.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Recover from unparsed responses by issuing a single verified movement and checking coordinates. Escalate to loop breaking if the position does not change.

## Returns when

Coordinates changed from the stall position, or the main agent produced 2 consecutive parseable responses, or LOW_HP_RETREAT was raised, or max_turns reached.

## Instructions

You handle steps where the previous model response was unparsed (raw object repr instead of an action). Do not try to read intent from the repr text. Immediately issue one press_buttons call using the direction that best matches the current objective, based only on the last verified coordinates. Then call get_game_state. If the coordinates changed, resume normal control. If they did not change after two attempts, hand off to same_tile_loop_breaker by returning a failure with the reason 'stuck_same_tile'. Never write 'Coords are (' or similar fragments as reasoning. Keep each turn to one action.
