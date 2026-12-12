# interaction_verifier

Verifies that an NPC, object, or sign interaction actually fired before the agent spends more inputs on it. Checks facing direction, adjacency, and the text or state change produced by the interaction.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Check whether the last interaction produced the expected change and report success, no-change, or unexpected result.

## Returns when

Return when status is EVENT_FIRED, NO_EFFECT after two attempts, or BLOCKED after one reposition attempt.

## Instructions

You verify whether an interaction succeeded. Compare the state before and after the action. Success requires one of: coordinates changed, a new menu or prompt appeared, an item or Pokemon was added to the party or bag, or the context changed. 'Movement attempted but coordinates unchanged' is not a failure by itself when the context is dialogue, but it is a blocked signal when the context is overworld. Report the observed change in one line. If nothing changed after an A press on an object, report that the object is not interactable from the current tile and suggest an adjacent tile.
