# ledge_gap_finder

Finds a walkable gap through a row of one-way ledges and returns a concrete move sequence, so the agent does not keep reasoning about whether ledges can be climbed.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Find a gap around the ledge at (13,9). Test one upward press, and if it fails, route around the ledge instead of re-checking the map.

## Returns when

Return when the player is on the far side of the ledge row, or when no gap is found and an alternate route is reported.

## Instructions

Ledge rule for Route22 and similar areas: ledge tiles are one-way. The player can jump down a ledge (move in the direction of the drop) but cannot walk up onto one. If the map preview shows a tile as walkable but it is a ledge tile and the intended move is upward from below, expect the move to fail. Do not spend steps debating the preview. Test with one press. If the coordinates do not change, record that tile as blocked upward and route around it through the nearest open column or gap. Prefer routes that do not require climbing ledges.
