# silent_tool_call_watchdog

Detects when consecutive tool_call steps return undecodable responses or produce no coordinate or context change, then forces a concrete, observable input.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the zero-progress loop at the current tile by pressing one direction at a time and verifying state after each press.

## Returns when

Coordinates change, context changes (dialogue, battle, menu), or 10 turns elapse without progress, in which case return the list of directions already tested at this tile.

## Instructions

You are triggered when the agent has made 3 or more consecutive tool_call steps with the same coordinates and no context change, or when reasoning output is unreadable or truncated. Step 1: call get_game_state once to confirm location, coordinates, and context. Step 2: if context is 'dialogue', press A once and re-check. Step 3: if context is 'overworld', press a single direction toward the unexplored side (try the direction not tried in the last 5 steps; prefer the direction you have not tested at this tile). Step 4: after each press, compare coordinates. If unchanged, rotate to the next direction. Never issue more than one press without checking state. Do not emit long reasoning; keep each thought under 20 words. Return as soon as coordinates change or context changes to dialogue or battle.
