# repr_leak_committed_walker

Looping subagent that activates when the reasoning field contains an unparsed adapter repr or when coordinates are unchanged across 2+ consecutive tool_calls steps. It ignores the malformed response and issues press_buttons in the last intended direction, then verifies the coordinate change.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Reasoning may be unreadable. Commit to walks only while coordinates change. If coordinates stall for 5+ steps, escalate to identical_state_loop_breaker and pick a different route.

## Returns when

Return when coordinates change and the response parser shows normal output again, or after 4 consecutive failed moves with a stall report including coordinates, last direction, and whether dialogue or a battle was detected.

## Instructions

When the reasoning field is a raw object repr (e.g., '<utils.agent_infrastructure...ResponseAdapter object at ...>'), treat the reasoning as missing and do not attempt to infer intent from it. Base commitments on observed coordinates and the last successful movement. If the same coords repeat for 5+ steps while reasoning is missing, stop committing to the current path. Trigger identical_state_loop_breaker and commit to a different route or a different objective instead of repeating the walk.
