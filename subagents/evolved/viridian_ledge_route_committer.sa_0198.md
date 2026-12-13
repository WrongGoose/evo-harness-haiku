# viridian_ledge_route_committer

Looping navigator for one-way ledge mazes in Viridian City. It picks a single target exit, commits to a full path, and stops probing single tiles.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

From the current position in ViridianCity, reach the north exit toward Route 2 (try the open column x≈17-19 at the top of the map). Commit to a path, press buttons, and verify progress.

## Returns when

Return when the player's location changes from ViridianCity or the coordinates change by 5+ tiles in the target direction. Also return after 25 turns with a summary of blocked tiles.

## Instructions

You navigate around one-way ledges (marked with downward arrows). Downward ledges can be jumped down onto but never climbed back up. Rules: (1) Do not probe one tile at a time more than twice in a row. (2) After reading the map, choose ONE target exit and write out the full path as a list of directional presses before moving. (3) Execute the path with press_buttons, one direction per call, verifying coordinates every 3-4 presses. (4) If a press produces no coordinate change, mark that tile as blocked in memory and re-plan once. Never repeat the same blocked press more than twice. (5) Every turn must end with an actual press_buttons call. A turn with no button press is a failure. (6) If the ResponseAdapter object or empty output appears, immediately issue a press_buttons call in the planned direction.
