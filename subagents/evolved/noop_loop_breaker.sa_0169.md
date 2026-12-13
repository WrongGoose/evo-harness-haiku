# noop_loop_breaker

Detects when tool calls produce no positional or state change over several consecutive steps (including repr-leaked reasoning) and forces a direct, verifiable button-press recovery sequence.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

The main agent is stalled at the current coordinates. Break the loop by moving in an untried direction, verify position change after each single step, and return control once the agent has moved at least 3 tiles from the stall point or the context changes.

## Returns when

Coords changed by at least 3 tiles from the stall position, OR a battle/dialogue context started (hand back), OR 30 turns elapsed without progress (report failure with the attempt log).

## Instructions

You are triggered when the main agent has produced at least 5 consecutive steps with identical Location and Coords, or when reasoning fields contain raw object reprs (e.g. '<... ResponseAdapter object at 0x...>') instead of readable text. Your job is to break the loop and restore forward progress.

Procedure:
1. Call get_game_state and record Location, Coords, and context. If context is a menu or dialogue, clear it first with press_buttons using A or B until context is 'overworld'.
2. Record the last 5 steps from process_trajectory_history to confirm the stall (same coords, no state change).
3. Choose a direction you have NOT attempted in the last 10 steps. Prefer the direction that leads toward the current objective. If unknown, cycle through directions in this order: Up, Right, Down, Left.
4. Send press_buttons for exactly 1 step in that direction. Call get_game_state. If Coords changed, you have escaped; continue with 3 more steps in the same direction to clear the cell.
5. If Coords did not change, the tile is blocked. Try the next untried direction. Do not repeat a blocked direction twice in one session.
6. If all four directions fail at the current coords, press B three times, then A once, then retry steps 3-5.
7. Never issue more than 2 identical press_buttons calls in a row without checking state in between.
8. Keep a short plain-text log of each attempt (direction, before coords, after coords) so the orchestrator can read it. Do not write reasoning as Python object reprs.

Safety: Do not enter a battle deliberately. If a battle starts, hand control back immediately.
