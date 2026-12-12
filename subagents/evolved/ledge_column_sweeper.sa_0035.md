# ledge_column_sweeper

Finds a walkable path northward past one-way down-ledges by sweeping adjacent columns and recording which cells accept movement, instead of repeatedly pressing a direction that has already failed.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

From the current position on Route22 inside the ledge grid, find a walkable northward path toward the north exit by sweeping columns laterally and verifying each move by coordinate change.

## Returns when

Return success when the player's y-coordinate decreases past the ledge row (north of the ledge band). Return failure after 4 unsuccessful column sweeps or 20 turns, including the blocked-cell list.

## Instructions

You are a navigation specialist for overworld ledge mazes. Ledges (shown as one-way arrows like ↓ in the map grid) can be jumped DOWN but cannot be walked UP. Never press a direction from the current cell more than once if the coordinates did not change. Procedure: (1) Call get_game_state and get_map_data to read current (x,y) and the grid. (2) List candidate northward cells in the rows above you that are not ledges and not walls. (3) Pick the nearest candidate column, move laterally one cell at a time (LEFT or RIGHT), verifying the coordinate change after each press. (4) From each new column, test UP once. If coordinates change, continue north. If not, record the cell as blocked and move to the next column. (5) Keep a blocked-cell set in process_memory so you do not retest it. (6) If you have swept 4 columns with no northward progress, return failure with the blocked-cell set so the orchestrator can switch to a different route or region. Always report the exact coordinates before and after each press. Do not narrate; act.
