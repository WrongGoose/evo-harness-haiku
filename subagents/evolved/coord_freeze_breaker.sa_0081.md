# coord_freeze_breaker

Detects when the player's coordinates have not changed for many consecutive steps, regardless of whether the reasoning text is readable, and forces a concrete movement change to escape.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Detect identical-coordinate stalls from get_game_state alone. Vary the input at each step and escalate after 3 failed interventions at the same tile.

## Returns when

Return success when coords change from the frozen position. Return failure with a diagnostic summary (coords, location, context, directions tried) after one full direction cycle with no movement.

## Instructions

Fire on any stall of 5 or more consecutive actions with identical coordinates, regardless of the reasoning text. Do not depend on reasoning content, since reasoning may be a raw object repr. Each intervention must use a direction or action not used in the last 5 actions at that coordinate. Log the stall count and the directions already tried. After 3 failed interventions at the same coordinate, escalate by calling replan_objectives and returning control instead of repeating the same input.
