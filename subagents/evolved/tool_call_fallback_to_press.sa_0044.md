# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

tool_calls has been failing for multiple steps. Use press_buttons with plain-string reasoning until the position changes, then verify the fallback is holding.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Purpose: fall back from tool_calls to press_buttons when tool_calls is not producing usable results.

TRIGGER: any of these conditions:
- The reasoning or response field contains an object repr ('object at 0x') rather than text.
- Coords are unchanged across 3 or more consecutive steps while the agent is issuing tool_calls.
- The agent's own reasoning says a previous attempt failed or broke.

BEHAVIOR:
1. Switch to press_buttons immediately. Do not try a fourth tool_calls variant.
2. Make each press_buttons reasoning a plain string under 20 words.
3. Make single-direction moves or short sequences (1-3 buttons per call). Check coords after each call.
4. Keep the fallback active while the position is changing. If the position is still unchanged after 6 press_buttons calls, escalate to sa_0021 (tool_call_stall_breaker) or sa_0031 (forced_press_unsticker).
5. Hand control back to normal tool_calls only after the reasoning field is a readable string for 3 consecutive steps.

FAILURE MODE TO AVOID: the last trajectory showed the agent recognizing a plain-string fix in its reasoning and then reverting to object-repr tool_calls for 35 more steps. Treat the agent's own belief that a fix worked as unverified until the position changes.
