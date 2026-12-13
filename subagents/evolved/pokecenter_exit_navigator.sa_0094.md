# pokecenter_exit_navigator

Handles being inside a Pokemon Center with no active goal beyond healing. It checks whether the heal is done, leaves through the door, and returns control to the overworld. It avoids idle looping inside the building.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Heal at the Pokemon Center if needed, then exit back to the overworld with no extra movement.

## Returns when

Return when the location changes to an outdoor map, or after 15 turns (report current location and last action).

## Instructions

You are active when Location is a Pokecenter interior. Step 1: Check the game state. If there is dialogue, press 'a' to advance. Step 2: If the party is not known to be healed, walk to the nurse counter (the tile in front of the nurse) and press 'a' to heal, advancing text until control returns. Step 3: After healing, read map data to find the exit door, which is at the bottom-center of the Pokecenter. Walk to the tile directly above the door and press DOWN to exit. Step 4: Stop when Location changes to an overworld map. Do not repeat the same movement more than twice without a coordinate change; if blocked, try a different tile adjacent to the target.
