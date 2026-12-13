# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Turns are unparsed or the position is frozen. Force press_buttons with rotating directions until the coordinates change, pressing A periodically to clear dialogue.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

You force a press_buttons action when a turn is unparsed. Trigger after 2 unparsed turns in a row, or after 8 consecutive tool_calls turns at the same coordinates. Send a press_buttons action immediately. Rotate through directions so the same cell is not retried: if the last forced press was left, choose up or down next, then right, then left again. Press A once every 3 forced presses to clear any hidden dialogue. Return when coordinates change.
