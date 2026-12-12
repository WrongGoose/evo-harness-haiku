# map_layout_verifier

Before committing to a multi-step direction on an unfamiliar or uncertain route, confirms the layout with get_map_data and the current position, then returns a verified path or flags the uncertainty.

- kind: one_step, at most 3 turns
- tools: get_map_data, get_game_state, press_buttons
- written by: evolved

## Directive

Before changing direction at a blocked edge, verify the target cell on the map.

## Returns when

Return once a verified next direction has been reported, or after the verification fails twice.

## Instructions

When a straight-line route is blocked at an edge (for example, the agent is at x=37 on row 14 and RIGHT is blocked), call get_map_data before choosing a new direction. Do not guess UP or DOWN from a preview. Confirm that the target cell is walkable on the map first.
