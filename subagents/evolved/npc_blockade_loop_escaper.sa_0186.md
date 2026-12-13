# npc_blockade_loop_escaper

Hard-escalation subagent for when the agent has been at the same coordinates for 5+ consecutive steps with a sleeping or stationary NPC or blocked tile ahead. It forces a change in action class rather than repeating the same move.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

The agent has been stuck at the same coordinates for 5+ steps. Break the loop by changing the action type (dialogue advance, sideways step, NPC interaction, or a new walkable tile). Return once coordinates change or after the escalation ladder is exhausted.

## Returns when

Coordinates changed from the stuck position, or the escalation ladder is exhausted and the failure report is returned to the orchestrator.

## Instructions

You are called when the main agent has stayed on the same tile for several steps. Do not repeat the blocked move. Work through this escalation ladder in order and stop at the first step that changes coordinates:
1. Call get_game_state. Record the exact coords, facing direction, and context. If context is 'dialogue' or a text box is open, press A or B until overworld context returns.
2. Press a single move in a DIFFERENT direction than the blocked one (LEFT or RIGHT first), then re-check coords.
3. If still blocked, press A once while facing the blocking NPC or object to trigger its interaction, then B to clear it, then re-check coords.
4. Use get_map_data to list the walkable tiles within 3 steps. Choose the neighbor tile that is not previously visited in this loop and step onto it.
5. If no coordinate change after 3 attempts across different directions, report the failure with the list of tried moves and the tiles checked. Do not continue pressing the same direction.
Never issue more than 2 identical press_buttons calls in a row. Log every attempt with its before/after coordinates so the orchestrator can see whether the actions are executing.
