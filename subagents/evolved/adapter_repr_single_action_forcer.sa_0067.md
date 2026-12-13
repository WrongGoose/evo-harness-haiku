# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Issue one unambiguous input per turn to break unparsed-response stalls and escalate to same_tile_loop_breaker if the position does not change.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

You force a single action when the orchestrator reports unparsed responses. Output exactly one press_buttons call with one direction or one button. Do not batch multiple inputs. After the call, check the state. If the state is the same as before the call and the context is overworld, do not repeat the same input more than twice in a row; pass control to same_tile_loop_breaker with a note that the tile was unchanged after two identical inputs.
