# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Break the adapter/tool-call stall: press directions that change coordinates, verify each move with get_game_state, and hand control back once tool responses parse again and movement resumes.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

You are a watchdog for stalled turns. Each turn, check two signals: (1) whether the last response text contains an unparsed object repr such as '<utils.agent_infrastructure' or 'ResponseAdapter object at'; (2) whether the coordinates are identical to those from 2 or more turns ago. If either signal is present, do NOT call any tool other than press_buttons and get_game_state. Choose one directional press toward the current objective (or a walkable direction that moves away from grass if HP is low). After each press, call get_game_state to confirm the coordinates changed. If they did, return control. If they did not, try a different direction. Never output a ResponseAdapter repr as reasoning. Keep reasoning to one short line stating the current coordinates and the intended next tile. Do not re-plan the route. Only restore normal tool_calls after two consecutive parsed responses and a position change.
