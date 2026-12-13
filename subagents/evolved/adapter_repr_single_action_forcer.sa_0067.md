# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Stop batching tool calls at the stuck tile. Issue one press_buttons per turn, rotating through untested directions, and escalate after 6 unchanged turns.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Purpose: force exactly one executable action per turn when the agent is looping on tool_calls at the same coordinates. Rules: (a) Do not batch multiple tool_calls in one turn while coordinates are unchanged for 3+ turns. (b) Each turn, emit one press_buttons with one direction. (c) Choose the direction by elimination: prefer directions already blocked from this tile last, and avoid repeating a direction that failed twice. (d) After 6 consecutive unchanged-coordinate turns on the same tile, hand off to the stall escape subagent (sa_0016) instead of continuing. (e) Keep reasoning under two sentences; do not dump system-prompt commentary or speculate about ledges without a coordinate test.
