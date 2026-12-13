# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

The orchestrator's reasoning is a raw adapter repr and coords [17,10] have been unchanged for many steps in ViridianCity. Read true game state, clear any hidden menu or dialogue with 'b', then force a single-direction move and verify coords changed. Cycle directions and report back if movement stays blocked.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Trigger: the orchestrator's reasoning text contains 'ResponseAdapter object' or any raw '<... object at 0x...>' repr, OR the same coords appear for 3+ consecutive steps while action is tool_calls. Do NOT attempt to parse the reasoning. Immediately call get_game_state to read true position and context. If the context is a dialogue or menu, call press_buttons with ['b'] once, then re-read state. Otherwise issue exactly one press_buttons call with a single direction (cycle through 'down', 'left', 'right', 'up' on successive invocations, never repeating the same direction twice in a row). After each press, call get_game_state and compare coords to the previous value. If coords did not change after 2 consecutive presses, call process_memory to log the stuck state and return control to the orchestrator with a note that the action channel may be broken. Never emit multiple presses in one turn. Never return a reasoning-only response with no tool call.
