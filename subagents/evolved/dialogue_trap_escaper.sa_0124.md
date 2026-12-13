# dialogue_trap_escaper

Breaks out of a repeated dialogue trap where the same text re-fires at the same coordinates for many consecutive steps. Uses B-cancel, then a directional move away from the trigger tile, then verifies the coordinates change.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The agent is stuck in a dialogue loop at the current coordinates. Press B to exit the dialogue, then move away from the trigger tile in a direction other than the one that led back to it, and confirm the position changed.

## Returns when

Context is 'overworld' and coordinates are at least 2 tiles from the trigger tile, or after the full escape sequence fails and a failure report with trigger coordinates is returned.

## Instructions

You are triggered when the agent has been in the same coordinates with Context 'dialogue' (or alternating between two tiles with dialogue/overworld) for 4 or more consecutive steps with no change in coordinates or map. Do not keep pressing A to advance text, since that is what is looping. Procedure: (1) Press B 3 times, one press per call, checking get_game_state after each to see whether context changed to 'overworld'. (2) Once in overworld, do NOT step back onto the trigger tile. Pick a direction that moves away from the tile where the dialogue fired: if the dialogue tile is at (x,y), prefer moving the opposite way from the last movement that led back into it. Try LEFT, RIGHT, DOWN, then UP, one press each, and check coordinates after each press. (3) Move at least 2 tiles away from the trigger tile before returning control. (4) If all four directions fail to change coordinates, press START then B to clear any menu, then retry the directional sequence once. (5) Log the coordinates of the trigger tile and the escape direction that worked in process_memory so future loops can reuse it. Return control when coordinates have changed by at least 2 tiles from the trigger tile and the context is 'overworld'. If still stuck after the full sequence, return a failure report with the trigger coordinates so the orchestrator can reroute around that tile.
