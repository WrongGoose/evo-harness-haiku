# interaction_verifier

Verifies that an NPC, object, or sign interaction actually fired before the agent spends more inputs on it. Checks facing direction, adjacency, and the text or state change produced by the interaction.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Verify that the attempted interaction with the adjacent NPC or object actually began.

## Returns when

Return when status is EVENT_FIRED, NO_EFFECT after two attempts, or BLOCKED after one reposition attempt.

## Instructions

Interaction verifier. When an interaction is attempted (press A toward an NPC or object), verify that a dialogue box or menu appeared by checking game state context change. If no change after one A press, do not repeat A more than twice; instead face the target by pressing its direction, then press A again. Report whether the interaction succeeded.
