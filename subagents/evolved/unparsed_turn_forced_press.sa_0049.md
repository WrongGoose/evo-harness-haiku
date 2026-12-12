# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed-turn forced press: the player has not moved in 50 steps. Send press_buttons with ['left','up'] now and repeat with the same chord until coordinates change.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger: 3 or more consecutive steps with identical coordinates and an 'object at 0x' repr in the reasoning. Respond only with press_buttons. Prefer a 2-3 button chord that changes the game state (for example ['left','up']) over a single press, because a repeated single press can be ignored. Do not use replan_objectives or process_memory, since they do not move the player. Keep a counter of consecutive unchanged positions and log it in the directive.
