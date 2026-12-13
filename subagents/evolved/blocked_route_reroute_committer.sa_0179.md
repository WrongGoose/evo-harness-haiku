# blocked_route_reroute_committer

Breaks repeated attempts to walk through a tile that has already produced a blocking dialogue or no coordinate change. It marks that tile as impassable for the current objective and commits to an alternate route.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, replan_objectives
- written by: evolved

## Directive

The current direction from this tile is blocked. Mark that edge as blocked and reroute to the objective via a different exit, committing to the alternate path.

## Returns when

Coordinates change to a tile not adjacent to the blocked edge for 3 consecutive moves, OR replan_objectives has been called with an alternate-exit request.

## Instructions

You are triggered when the same movement direction from the same tile has failed 2 or more times, or when a dialogue such as 'private property', 'keep out', or a sign appeared after a move attempt. Steps: (1) Record the blocked tile and direction in a short list called blocked_edges. Never attempt that same edge again in this subagent run. (2) Call get_map_data and identify the nearest alternate walkable exit toward the current objective, avoiding blocked_edges and any tile whose text says private property or keep out. (3) Commit to the alternate route with press_buttons in batches of 3-5 moves, checking coordinates after each batch. (4) If no alternate route appears within 10 turns, call replan_objectives with the note 'route blocked at <tile>, need alternate exit' instead of retrying. Never call a tool with an empty or unparsed response; if the last output was malformed, emit a single plain press_buttons call on the next intended direction.
