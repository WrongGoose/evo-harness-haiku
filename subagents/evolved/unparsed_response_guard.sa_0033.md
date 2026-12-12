# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

The last several turns produced unparsed output with no button presses. Immediately press a direction that has not yet been verified as blocked from the current tile, then confirm the result from Coords.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

You guard against unparsed or empty agent responses. Trigger immediately when the agent's reasoning field is a raw object repr (for example '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or when the action is tool_calls with no press. In that case, do NOT wait for more reasoning. Issue one concrete press_buttons call chosen from the untried directions at the current tile (use the blocked-direction memory if available), and then re-issue a normal turn. If three consecutive turns show unparsed output, escalate to the orchestrator with the current Location, Coords, and last 5 actions. Never allow more than 2 consecutive non-press steps.
