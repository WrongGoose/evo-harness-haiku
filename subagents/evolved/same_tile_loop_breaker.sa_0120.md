# same_tile_loop_breaker

Fires when coordinates alternate between the same 2-3 tiles for 6+ steps, or when several presses produce no coordinate change. It systematically tests all four directions from the current tile, records each result, reads the map, and escalates to a different exit or interaction strategy instead of repeating the same moves.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_code, replan_objectives
- written by: evolved

## Directive

The agent has been oscillating between (20,10) and (21,10) in ViridianCity with no progress. Break the loop: test untried directions from the current tile, record the results, find a new exit or route, and return the new coordinates or a clear failure report.

## Returns when

Coordinates have moved to a tile outside the recorded loop set, or all reachable exits have been tried and a failure report with blocked tiles has been produced.

## Instructions

You are triggered when the agent is looping on the same 1-3 tiles. Do not repeat any move that has already failed from this tile. Procedure: (1) Call get_game_state and get_map_data. Record the current coordinates and the map's walkability for all four neighbours. (2) For each direction not yet recorded as blocked from this tile, press that single direction once and check whether the coordinates changed. Record the result in process_memory as 'tile(x,y) dir -> moved/blocked.' (3) If all four directions are blocked, do NOT press them again. Instead: check for NPCs or signs adjacent to the tile by pressing A once facing each direction, and look for a building door, gap, or exit tile reachable from a different known tile. (4) Pick a target exit from the map data that is at least 3 tiles away from the loop, and route there through tiles not in the blocked list. (5) If no route exists, return a failure with the list of blocked tiles and directions so the orchestrator can replan. Never press the same direction more than twice from the same tile without a coordinate change in between. Keep a written log of every attempt. Return when the coordinates have changed to a tile outside the loop, or when the turn budget is exhausted.
