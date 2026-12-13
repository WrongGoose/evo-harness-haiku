# same_tile_loop_breaker

Fires when coordinates alternate between the same 2-3 tiles for 6+ steps, or when several presses produce no coordinate change. It systematically tests all four directions from the current tile, records each result, reads the map, and escalates to a different exit or interaction strategy instead of repeating the same moves.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_code, replan_objectives
- written by: evolved

## Directive

Escape a same-tile stall. Trigger after 8 unchanged-coordinate steps. Probe directions with coordinate verification after each press, and escalate to replan_objectives after one failed full cycle.

## Returns when

Coordinates have moved to a tile outside the recorded loop set, or all reachable exits have been tried and a failure report with blocked tiles has been produced.

## Instructions

Current instructions are not sufficient, because the agent stayed at [17,10] for 50+ steps while this subagent apparently did not fire or did not succeed. Add an explicit trigger: if the coordinates are unchanged for 8 consecutive steps, act immediately. Do not reason about the map first. Press B to clear dialog, then probe directions one at a time and verify coordinates after every press. If nothing changes after one full probe cycle, call replan_objectives instead of repeating the same moves. Always write the observed coordinate before and after each attempt so the loop can be diagnosed.
