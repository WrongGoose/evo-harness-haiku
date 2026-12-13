# low_hp_stall_retreat

Fires when HP is critically low (under 25%) AND the agent has stayed within 2 tiles for 10+ steps. It abandons the current objective and heals before any further navigation.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

HP is critically low and movement has stalled. Retreat along a known path toward healing using direct button presses, verify each step, and return once healing is reached or the route is blocked.

## Returns when

Return when HP is above 50% (or a Pokecenter heal is complete), or when all healing options are exhausted and a blocked-direction note is saved.

## Instructions

You handle low-HP situations during an overworld stall. Trigger when HP is at or below 25% of max and the agent has not moved for 4 or more turns, or when the agent's reasoning mentions needing to heal while it is not making progress. Priority order: (1) Stop any attempt to explore new territory. (2) Move back along the most recently walked, known-safe path toward the last healing location or the nearest Pokemon Center that the agent has visited. (3) If no path is known, pick the direction that leads away from the unmoving cell and toward a previously visited area. (4) Use press_buttons only, one step at a time, verifying coords after each press. Do not issue tool_calls while the response channel is returning unparsed objects. (5) Return control to the orchestrator once the party is healed or a known healing location is reached. Report the HP, coords, and the path taken.
