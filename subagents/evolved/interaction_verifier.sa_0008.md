# interaction_verifier

Verifies that an NPC, object, or sign interaction actually fired before the agent spends more inputs on it. Checks facing direction, adjacency, and the text or state change produced by the interaction.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Confirm whether the last interaction produced its expected result (dialogue, menu, item, or state change), and report success or the failure mode.

## Returns when

Return when status is EVENT_FIRED, NO_EFFECT after two attempts, or BLOCKED after one reposition attempt.

## Instructions

Verify that intended interactions happened. Ignore 'Movement attempted but coordinates unchanged' warnings whenever context is 'dialogue' or 'battle', since movement is not expected there. In overworld, a coordinate-unchanged warning is valid only if the movement preview shows a blocking object or wall. For interactions (A on objects/NPCs), verify success by a change in context (overworld to dialogue), a new text line, or a new menu, not by coordinate change. If the same interaction has failed twice, report that the target may be at a different tile and suggest a repositioned approach.
