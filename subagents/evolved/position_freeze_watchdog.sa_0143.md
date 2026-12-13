# position_freeze_watchdog

Detects when the agent's coordinates have not changed across many consecutive steps despite movement or interaction inputs, then diagnoses the cause and forces a different action class to break out.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Monitor for 5+ consecutive identical coordinates during overworld navigation. On trigger, hand off to npc_blocked_tile_resolver (NPC-blocked) or perform a forced non-repeated move (other causes). Return control after the position changes.

## Returns when

Coordinates have changed from the frozen position, OR an overlay was cleared and the position changed, OR replan_objectives has been called due to an unreachable target. Also return after 15 turns regardless, with a summary of attempts.

## Instructions

Watch for position freezes. Trigger when the same coordinate repeats for 5 or more consecutive steps, even if the location string is unchanged and the agent's reasoning appears to be making progress. When triggered, do not repeat the last input. Call npc_blocked_tile_resolver if the blocked direction matches an NPC or object tile in the map data. Otherwise, call the stall escape routine. Always write a plain-text one-line reason for each action so the trace shows intent.
