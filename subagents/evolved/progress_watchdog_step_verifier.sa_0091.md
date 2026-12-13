# progress_watchdog_step_verifier

Detects when many consecutive tool calls produce no coordinate change and forces a short, verified, single-direction movement batch with an explicit fallback route.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, get_map_data, process_memory
- written by: evolved

## Directive

Monitor for zero-movement steps. After 3 consecutive steps at the same coordinates with no button input, hand off to same_tile_input_forcer and log the stalled tile and direction.

## Returns when

Return when the player reaches the target coordinate or new location, or after 25 turns with a summary of blocked tiles and directions tried.

## Instructions

Add a hard rule: if the coordinates are identical across 3 or more consecutive steps, and the intervening steps contain no press_buttons call, trigger the same_tile_input_forcer immediately. Do not wait for a 'loop' pattern to be confirmed, and do not accept tool-only steps as progress. Any tool call that is not a press_buttons call counts as no progress when coordinates are unchanged. Record the blocked direction for the current tile before handing off.
