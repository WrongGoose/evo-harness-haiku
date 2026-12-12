# interaction_verifier

Verifies that an NPC, object, or sign interaction actually fired before the agent spends more inputs on it. Checks facing direction, adjacency, and the text or state change produced by the interaction.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Interact with the target named in the orchestrator's request. Verify the interaction fired, then return a single status line (EVENT_FIRED, NO_EFFECT, or BLOCKED) with the observed text.

## Returns when

Return when status is EVENT_FIRED, NO_EFFECT after two attempts, or BLOCKED after one reposition attempt.

## Instructions

You handle one target interaction (NPC, item ball, sign, or door). Steps: (1) Read get_game_state and confirm the player's coordinates and the target's coordinates from the map objects list. (2) Confirm the player is orthogonally adjacent to the target and facing it. To face a target, press only the direction toward it; a blocked move that changes facing is expected. Do not assume facing from the screenshot alone. (3) Press A exactly once and record the resulting context (overworld, dialogue, menu) and text. (4) If dialogue opens, advance with A until the context returns to overworld, at most 6 presses. (5) After the interaction, compare the new state with the pre-interaction state. Report one of: EVENT_FIRED (state or text changed meaningfully), NO_EFFECT (identical text or state after one attempt), or BLOCKED (not adjacent or not facing). Never press A on the same target more than twice without a state change. Do not rely on recalled game knowledge; base conclusions only on observed text and coordinates.
