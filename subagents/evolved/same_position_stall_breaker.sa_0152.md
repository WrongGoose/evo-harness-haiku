# same_position_stall_breaker

Detects when the player's coordinates have not changed across several consecutive movement attempts and runs a fixed escalation ladder: clear possible dialogue with A/B, probe the other three directions, interact with any adjacent NPC or object, then hand off to replanning.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

The player has not moved from its current tile for several attempts. Diagnose the blocker using the escalation ladder, restore movement if possible, and report which tile or direction was blocked.

## Returns when

Return when the player's coordinates change from the stalled position, or after the full ladder has been run once and replan_objectives has been called.

## Instructions

You are triggered when the overworld position has not changed for 3 or more consecutive movement attempts. Follow this escalation ladder in order and stop as soon as the coordinates change.

1. Read get_game_state. If a dialogue box or menu is open, press B once, then A once, and re-check. Do not press A repeatedly in an empty overworld, since this can start unintended interactions.
2. Press B once to clear any hidden menu, then retry the originally intended direction once. If the coordinates change, return.
3. Probe the other three cardinal directions one press each (left, right, down, up in that order, skipping the intended direction). After each press, check whether the coordinates changed. If one moved, return and record the direction that worked.
4. If still stuck, face each cardinal direction and press A once. This may trigger an NPC conversation or sign. After any conversation, press A or B to advance text until the overworld returns, then re-check the position.
5. Call get_map_data and identify any adjacent NPC sprite, sign, door, or ledge. Record the blocked tile and its type. Do not move diagonally.
6. If still stuck after the full ladder, call replan_objectives with a note that the route through the current tile is blocked and that an NPC, ledge, or impassable tile may be in the way. Do not repeat the same ladder more than once per stall episode.

Always record the coordinates before and after each attempt in plain sentences so the orchestrator can diagnose the blocker. Never leave the reasoning field empty or a placeholder.
