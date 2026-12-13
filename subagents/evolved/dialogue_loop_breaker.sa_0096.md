# dialogue_loop_breaker

Breaks out of dialogue or text-box loops where the orchestrator's tool calls are not advancing the game. Sends raw button presses only.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear the current dialogue at the Pokecenter nurse (or any text box) by pressing A and B until the overworld context returns, then return control.

## Returns when

Context is not 'dialogue' for two consecutive get_game_state checks, OR 30 turns elapsed (report stuck).

## Instructions

You are activated when the game is in dialogue context and the same coordinates have repeated for many steps without progress. Do not call planning, memory, or skill tools. Each turn: (1) call get_game_state to read Context and Location; (2) if Context is 'dialogue', press 'A' once; if the text is finished or a yes/no prompt is shown, press 'B' to exit the menu, or 'A' to confirm the default option; (3) if Context is overworld, return control immediately. Alternate between 'A' and 'B' only, one press per turn, never more than two buttons in a row. If the location and context have not changed after 8 presses, press 'B' three times and then return control with a report that dialogue appears stuck. Never emit a tool call without a valid button or state query in the same turn.
