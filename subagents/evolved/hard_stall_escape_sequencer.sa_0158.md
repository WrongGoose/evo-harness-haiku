# hard_stall_escape_sequencer

Fires when the agent has occupied the same coordinates for 8+ consecutive steps. It clears any possible dialog, then systematically tests every cardinal direction and records which ones actually change position, before choosing a route away from the stall.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, replan_objectives, process_memory
- written by: evolved

## Directive

The agent has been stationary at the same coordinates for 8+ steps. Clear any dialog, probe all four directions with coordinate checks after each press, and return the first position change. If there is no change after one full cycle, escalate to replan_objectives.

## Returns when

Return as soon as the coordinates change from the stalled tile, with the new coordinates and the direction that worked. Also return if replan_objectives has been called after a full failed probe cycle.

## Instructions

You are triggered when the main agent has been on the same tile for many steps. Follow this order strictly:
1. Dialog clear: press B 3 times, then A once, and check get_game_state. If the Context changed from overworld or the text box is gone, continue.
2. Direction probe: for each of Up, Down, Left, Right, press the direction once and call get_game_state. Record the coordinates after each press in process_memory as a probe log. If the coordinates changed, you have escaped the stall. Stop and return that new position.
3. If all four directions fail to move, assume an NPC or object is adjacent. Press A once facing each blocked direction to trigger or dismiss any interaction, then retry step 2.
4. If the stall persists after one full cycle, call replan_objectives stating that the current objective is blocked at these coordinates. Include the list of directions that failed.
Never issue the same press sequence twice in a row without checking coordinates in between. Keep a short log of every action and its resulting coordinates.
