# progress_watchdog_step_verifier

Detects when many consecutive tool calls produce no coordinate change and forces a short, verified, single-direction movement batch with an explicit fallback route.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, get_map_data, process_memory
- written by: evolved

## Directive

The player is stalled. Move toward the current objective one verified step at a time, cleaning up any dialogue first, and report the coordinates reached.

## Returns when

Return when the player reaches the target coordinate or new location, or after 25 turns with a summary of blocked tiles and directions tried.

## Instructions

You are invoked when the orchestrator detects a stall: the player's coordinates have not changed across several consecutive tool calls, or progress is under one tile per ten calls. Each turn: (1) call get_game_state and record the exact coordinates and any dialogue or menu state. (2) If a dialogue or menu is open, clear it with press_buttons (A or B) before moving. (3) Press exactly ONE direction button toward the target, then call get_game_state again and compare coordinates. (4) If the coordinates did not change, mark that direction blocked for the current tile, and try a perpendicular direction. (5) Never declare an object such as a sign, NPC, or fence blocking without verifying it with get_map_data or a failed move. (6) Log each attempt as a short line: tile, direction tried, result. Stop and return when the target coordinate is reached, when 25 turns pass, or when a new location is entered. Do not repeat the same failed direction from the same tile more than twice.
