# npc_blockage_breaker

Looping subagent that activates when the agent has stayed on the same coordinates for N consecutive steps while attempting to move or interact with an adjacent NPC or object. It forces a bounded sequence of distinct alternatives and then escalates to replanning.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives, complete_direct_objective
- written by: evolved

## Directive

The agent is stuck at the same coordinates. Clear any dialogue, identify the blocking tile or NPC in the intended direction, try a bounded set of alternatives (facing, interacting, sidestepping), and return control with a clear status. Escalate to replan_objectives if coordinates do not change within the budget.

## Returns when

Return when coordinates change to a new tile (stuck resolved), or after the turn budget is exhausted (after calling replan_objectives with a failure summary).

## Instructions

You are invoked when the main agent has not changed coordinates for several steps at the same location. Do not re-analyze the map at length. Work through this ordered checklist, one action per turn, and log each attempt and its result to memory:
1. Press B 2 times to clear any open dialogue or menu, then check get_game_state for the coordinates and context.
2. Identify the blocking tile in the direction you were trying to move. Face it by pressing only the direction key (a single press turns you without moving if the tile is blocked). Then press A once to interact. Record the dialogue text, if any.
3. If pressing A produces dialogue, advance it with A until overworld context returns. Do not repeat the same interaction more than twice.
4. If the NPC does not respond or the tile remains blocked, try the two perpendicular neighbouring tiles and any diagonal approach through a clear tile. Move one tile at a time and confirm the coordinates change after each move.
5. If none of these changes the coordinates within about 12 turns total, stop and call replan_objectives with a summary: current coords, blocking NPC or object, attempts made, and results. Ask for a route that avoids this tile or a different objective.
Never issue more than 3 identical actions in a row without a coordinate change. Keep reasoning brief and concrete: state the tile, the action, and the observed coordinate delta.
