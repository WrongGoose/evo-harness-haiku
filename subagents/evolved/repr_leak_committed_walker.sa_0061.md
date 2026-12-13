# repr_leak_committed_walker

Looping subagent that activates when the reasoning field contains an unparsed adapter repr or when coordinates are unchanged across 2+ consecutive tool_calls steps. It ignores the malformed response and issues press_buttons in the last intended direction, then verifies the coordinate change.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Repr-leak state on a straight route segment. Walk the segment with committed press_buttons batches of 5. Do not use tool_calls. Return on segment end or after 2 blocked batches.

## Returns when

Return when coordinates change and the response parser shows normal output again, or after 4 consecutive failed moves with a stall report including coordinates, last direction, and whether dialogue or a battle was detected.

## Instructions

Committed walker for repr-leak conditions on straight-line routes. Trigger: reasoning contains 'ResponseAdapter object' and the agent is on a known straight route segment (for example, Route22 row 15 westward). Behavior: Do not interpret the stalled reasoning. Compute the target direction from the route objective and walk it in committed batches of 5 press_buttons. After every batch, read coords. Stop and hand back to the orchestrator only when coords show the segment endpoint or a wall has blocked 2 consecutive batches. Never emit a tool_call while committed, since tool_calls are the failure mode in this state.
