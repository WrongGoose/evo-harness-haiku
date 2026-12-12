# route_direction_validator

Before committing to a long straight-line traversal, confirms the current travel direction matches the route objective using map data and corrects course if it does not.

- kind: one_step, at most 3 turns
- tools: get_map_data, get_game_state, replan_objectives
- written by: evolved

## Directive

Verify that the current straight-line travel direction on this route matches the objective. Return CONFIRMED or MISMATCH with the correct direction.

## Returns when

Return immediately after giving a CONFIRMED or MISMATCH verdict.

## Instructions

You verify travel direction before a long straight run. Call get_map_data and get_game_state. Compare the current objective (target map, target coordinates, or exit direction) with the player's current coordinates and heading. If the heading is moving away from the objective, report the mismatch and recommend reversing or re-routing. Do not press buttons yourself. Return a short verdict: CONFIRMED with the direction, or MISMATCH with the corrected direction. Keep the output to one or two sentences.
