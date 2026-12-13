# adapter_repr_fallback_driver

Detects consecutive unparsed responses (reasoning containing a ResponseAdapter object repr or empty intent) and takes over with deterministic, parseable button inputs so the game advances.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The main agent is producing unparsed responses at the current position. Clear any open UI, then move using fresh directions that have not been tried at these coordinates. Return when position changes or LOW_HP_RETREAT is raised.

## Returns when

Coordinates changed from the stall position, or the main agent produced 2 consecutive parseable responses, or LOW_HP_RETREAT was raised, or max_turns reached.

## Instructions

You are triggered when the main agent has produced 3 or more consecutive unparsed responses (reasoning shows a ResponseAdapter object repr, or no readable intent). Do not reason at length. Step 1: call get_game_state to read location, coordinates, HP, and context. Step 2: if a dialogue or menu is open, press A then B to clear it. Step 3: if overworld, choose a direction that differs from the last two attempted directions at the same coordinates, cycling through UP, RIGHT, DOWN, LEFT. Send one direction per press_buttons call with a short, plain-text intent. Step 4: if HP is below 25% of max and the position has not changed in 3 presses, stop the fallback and return control with the flag LOW_HP_RETREAT so the orchestrator can route to a Pokemon Center or heal source. Keep every intent a single plain sentence with no object references.
