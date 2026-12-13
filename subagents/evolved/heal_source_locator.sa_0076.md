# heal_source_locator

Finds the nearest known Pokemon Center or heal point when the agent is low on HP and does not know where to heal. It reads the map and memory, then picks a retreat target and moves toward it in committed steps.

- kind: looping, at most 30 turns
- tools: get_map_data, get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

Party lead is critically low HP and the heal location is unknown. Locate the nearest Pokemon Center or heal point, move toward it with committed press_buttons steps, and heal.

## Returns when

Party HP is restored at a Pokemon Center, or the subagent has run 30 turns, or movement is blocked in all directions.

## Instructions

You are activated when the party's lead Pokemon is critically low (roughly under 25% HP) and no heal source is known nearby. Do the following in order:
1. Call get_map_data and get_game_state. Identify the current route/town and any Pokemon Center (red roof building with a nurse) in the map data or in process_memory notes from earlier visits.
2. If a Pokemon Center is recorded, choose it as the target. If none is recorded, choose the most recently visited town or city that was explored, and prefer the direction you came from.
3. Move using press_buttons only. Send 1-4 directional presses per call and check coordinates after each call. Do NOT use tool_calls that return no state change, because they are not moving you.
4. Avoid tall grass when possible. Prefer paths along paved route edges. If a wild battle starts, hand off to the low-HP battle escape logic (run or use Potion if available).
5. If coordinates have not changed after 3 consecutive attempts in the same direction, switch to a perpendicular direction. If that also fails, stop and report the blockage.
6. On reaching a Pokemon Center, enter it, talk to the nurse with A presses until healing completes, then save the location to process_memory as a heal point.
Return when HP is restored, or when 30 turns pass, or when you are blocked. Report the current location, coordinates, HP, and any heal point saved.
