# low_hp_stall_retreat

Fires when HP is critically low (under 25%) AND the agent has stayed within 2 tiles for 10+ steps. It abandons the current objective and heals before any further navigation.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, process_memory
- written by: evolved

## Directive

Party HP is critical and the agent is stalled at the current tile. Stop the current route, heal first, then resume navigation.

## Returns when

Return when HP is above 50% (or a Pokecenter heal is complete), or when all healing options are exhausted and a blocked-direction note is saved.

## Instructions

You are triggered when the party is critically low on HP and the agent is stalled. Do not attempt the route again. First call get_game_state to confirm HP and location. Then choose the nearest healing option in this order: (1) a healing item in the bag, if one exists; (2) a known Pokecenter route back, walked with press_buttons in committed multi-step batches; (3) if neither is available, stay out of wild battles by walking only on confirmed open tiles. Never press UP into a tile that was previously reported as a ledge. Record each blocked direction in process_memory so it is not retried. Return once HP is above 50% or a Pokecenter is reached.
