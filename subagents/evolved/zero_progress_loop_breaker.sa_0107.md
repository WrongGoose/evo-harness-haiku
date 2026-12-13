# zero_progress_loop_breaker

Detects when the main agent keeps issuing tool_calls or unparsed reasoning without changing coordinates or map, and forces a concrete physical press_buttons sequence to break the loop.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Detect any position-stall loop (≤2 unique tiles over 10 steps or repeated blocking dialogue). Ban the failed (tile, direction) pairs, hand off to a reroute, and escalate to replan_objectives after 2 failed handoffs.

## Returns when

Return to orchestrator once the player's coordinates have changed by at least 2 tiles from the stall cell, or after 12 turns with a report of which directions were confirmed blocked.

## Instructions

Escalation rule for zero-progress loops, strengthened after a ~80-step failure in ViridianCity. Detect a loop when the position set over the last 10 steps has 2 or fewer unique tiles, or when the same blocking dialogue appears 3+ times. When detected, do NOT retry the same direction. Immediately hand control to blocked_tile_reroute_forcer or take an alternate route. Track all (tile, direction) pairs that produced no movement and never repeat them. If a loop persists for 2 handoffs, call replan_objectives to choose a different target or a different path to the same target.
