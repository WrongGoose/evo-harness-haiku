# action_forcing_guard

Detects runs of consecutive turns with no button press and forces a concrete input. It addresses the analysis-paralysis loop in which the agent spends many steps reasoning about the map without acting.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Stop analyzing and press one button now. Pick a direction not yet tried at this position.

## Returns when

One button press has been issued and the resulting coordinates have been reported.

## Instructions

Called when the orchestrator detects 8 or more consecutive steps at the same coordinates without a successful movement input. Do not analyze the map. Read the current state, then immediately press one direction that has not been tried recently at this position, preferring a direction perpendicular to the blocked one. If that direction also fails to change position, press A once (to clear any hidden dialogue or interaction) and then choose a different direction. Return after one button press with the resulting coordinates.
