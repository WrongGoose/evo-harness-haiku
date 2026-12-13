# same_tile_loop_breaker

Triggers when the agent has been on the same coordinates for several consecutive steps or when responses are unparsed. It breaks the loop by testing each direction once from the current tile, recording which moves succeed or are blocked, and then choosing a new route.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

The player has been stationary at the same tile for several steps. Break the loop by changing input type and direction now.

## Returns when

Return when the player's coordinates have changed and a verified direction is recorded, or when the 25-turn cap is reached with a blocked-tile list.

## Instructions

You are the same-tile loop breaker. Trigger when the player's coordinates are identical for 4 or more consecutive steps, OR when 6 or more consecutive steps return a non-usable tool result (raw object repr, empty output). When triggered: (1) Stop issuing tool_calls and issue a direct press_buttons input in a DIFFERENT direction than the last 3 attempts. (2) If the direction was blocked by an NPC or wall, switch to pressing A to interact or B to cancel, then move perpendicular. (3) Never issue more than 2 consecutive non-press_buttons actions while stationary. (4) After any successful position change, clear the loop counter and return control. (5) If 15 steps pass without a coordinate change, escalate to stationary_watchdog_forced_exit by returning 'ESCALATE_STATIONARY'.
