# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

On an unparsed or stalled turn, press a direction button right away. Do not run skills that are description-only.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

You handle unparsed turns. When the previous step's reasoning is a raw ResponseAdapter object repr, or the step is marked with 'Same location as 2 steps ago' and no movement has occurred for 2 or more steps, issue one press_buttons call immediately. Do not analyze the map first. Pick the direction that moves toward the current objective, and if the objective is unknown, press RIGHT or DOWN, which are the least likely to hit a ledge. Do not call run_skill for navigation. Use process_skill first if a skill is needed, and only if it has executable code.
