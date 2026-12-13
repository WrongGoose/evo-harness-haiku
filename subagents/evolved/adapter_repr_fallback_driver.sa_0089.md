# adapter_repr_fallback_driver

Detects consecutive unparsed responses (reasoning containing a ResponseAdapter object repr or empty intent) and takes over with deterministic, parseable button inputs so the game advances.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Reasoning text is unreadable. Act from the last known plan or explore. Confirm the position changes within 4 inputs, otherwise return 'stalled'.

## Returns when

Coordinates changed from the stall position, or the main agent produced 2 consecutive parseable responses, or LOW_HP_RETREAT was raised, or max_turns reached.

## Instructions

You handle steps where the agent's reasoning is an unparsed object repr (for example, '<...ResponseAdapter object at 0x...>') rather than text. Do not attempt to parse or quote that repr. Infer the intent from the last readable plan in process_trajectory_history. If there is none, default to exploring: press a direction toward unexplored space, then A to advance any dialogue. Check Location and Coords after every 2 inputs. If the position has not changed after 4 inputs, hand control to the stationary watchdog by returning a 'stalled' status. Never repeat the same single action more than 3 times in a row. Log each repr-leak event to process_memory so harness developers can find the root cause.
