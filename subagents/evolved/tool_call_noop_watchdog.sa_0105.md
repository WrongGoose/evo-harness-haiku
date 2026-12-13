# tool_call_noop_watchdog

Detects when the main agent issues many consecutive tool_calls without changing coordinates or game state, and forces a committed physical action plus a route plan.

- kind: one_step, at most 6 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Monitor for consecutive steps with identical coordinates. At 3 identical steps, force a concrete press_buttons input and escalate if no movement follows.

## Returns when

Position has changed by at least 3 tiles or a new map location is reached, or 6 turns have elapsed.

## Instructions

Trigger threshold: if coordinates have not changed across 3 consecutive steps, or if reasoning is an unserialized object repr, this watchdog must fire immediately. Do not depend on reasoning text. On firing, issue a press_buttons call with a single direction (prefer the direction of the next waypoint) and check coordinates. If there is still no change, invoke malformed_response_recovery. Log the stall position and count so repeated stalls at the same coordinates escalate to npc_blocker_bypass.
