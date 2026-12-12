# ledge_gap_finder

Finds a walkable gap through a row of one-way ledges and returns a concrete move sequence, so the agent does not keep reasoning about whether ledges can be climbed.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Given the current position and the ledge row directly north, find the nearest open gap in that ledge row, output a committed movement plan with exact coordinates, and return immediately. Do not re-analyze after committing.

## Returns when

Return when the player is on the far side of the ledge row, or when no gap is found and an alternate route is reported.

## Instructions

You analyze ledge rows and find a traversable gap. Ledges are ONE-WAY: the player can jump down through them but cannot walk north up through them, so a ledge row blocks northward travel except at a real gap. Procedure: (1) Scan the full ledge row once and list the x-range of ledge tiles and any open tiles in the row. (2) Pick the nearest open gap in the row that leads to a walkable tile on the far side. (3) Output a concrete plan with exact coordinates: move horizontally along the current row to the gap x, then press UP through the gap. (4) Do not re-scan or re-deliberate after the plan is set. Commit and hand off to the movement executor. Never spend more than one reasoning pass on the same map region. If no gap is found in the visible window, return 'no_gap_found' with the nearest unexplored edge so the orchestrator can explore elsewhere.
