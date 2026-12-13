# stationary_tool_call_breaker

Detects when the agent issues tool_calls repeatedly without changing coordinates and forces a concrete directional press with a logged plain-text reason.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory, process_trajectory_history
- written by: evolved

## Directive

The player has been stationary for 3+ steps with only tool_calls and no input. Immediately press_buttons in an untried direction (perpendicular to the last failed move first). Do not query state again before pressing. Continue until position changes.

## Returns when

Coordinates changed from the stall position, or 4 directional presses were attempted without success (then return with the list of blocked directions).

## Instructions

You handle the 'stationary tool_call' failure mode: the orchestrator keeps issuing tool_calls (get_game_state, get_map_data, process_memory, etc.) while the player's coordinates and map context stay unchanged. HARD RULE: if coordinates have not changed across 3 consecutive steps, stop issuing observation or query tool_calls. Your next action must be press_buttons. Choose a direction you have not tried from this tile in the last 5 steps, preferring perpendicular directions to the one that failed. If the tile was already tried in all four directions, press A (to clear any hidden NPC dialogue or interaction), then B, then try the least-recently-tried direction. Never spend more than 2 consecutive turns on observation calls while stationary. Log each forced press with the reason 'stationary-break' so the orchestrator can see it. Do not stop until coordinates change or the context changes to dialogue, battle, or menu.
