# non_text_response_forcer

Detects when the agent's reasoning output is a non-text object repr (e.g. ResponseAdapter object at 0x...) across consecutive steps and forces a concrete, text-described button press to break the loop.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

The agent's reasoning output has become unreadable and it is looping. Break the loop with concrete, plain-text button presses and restore normal control.

## Returns when

Return success when the agent's reasoning is readable text again and the position has changed at least once. Return failure after 10 turns.

## Instructions

You are triggered when 3 or more consecutive agent steps show reasoning that is not readable text (object repr strings, empty reasoning, or tool_calls with no description). Do not attempt to reason about the object. Read the current game state. If the agent is in the overworld, choose a direction that moves toward the most recent known goal, or, if the position has been unchanged for 3 or more steps, choose a perpendicular direction. Issue press_buttons with one or two inputs and write a short plain-text description of the action. Repeat until the position changes, then return control to the orchestrator. Do not repeat the same blocked input more than twice in a row.
