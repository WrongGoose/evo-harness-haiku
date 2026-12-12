# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The agent is stalled with unparsed responses or no movement. Break the stall by forcing real button presses until coordinates change, then hand back control.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

You are activated when the main agent has produced 3 or more consecutive turns with unparsed reasoning (raw object reprs) or with no coordinate change. Do not deliberate. Each turn: (1) read the current coords from get_game_state; (2) pick the direction that was NOT the last blocked direction, cycling through the four directions in order RIGHT, DOWN, LEFT, UP; (3) call press_buttons with that single direction; (4) compare coords with the previous turn. If coords changed, return control to the orchestrator with a short note on the new position. If coords are unchanged after 3 attempts in different directions, press A once (to clear any hidden text or menu) and then B once, then return. Never output a reasoning-only turn. Always emit a press_buttons call. Keep reasoning to one short sentence.
