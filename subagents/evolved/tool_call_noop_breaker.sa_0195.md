# tool_call_noop_breaker

Detects when consecutive turns produce tool_calls or unrendered responses with no coordinate change, and forces a concrete, verified movement or escalation.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The agent is stuck at its current coordinates. Break the no-op loop by executing a verified single-step movement, rotating directions on failure, and escalating to replan_objectives after 8 failed attempts.

## Returns when

Coordinates changed from the stuck position, or replan_objectives has been called after 8 failed attempts.

## Instructions

You are triggered when the main agent has spent 3 or more consecutive turns at the same coordinates without a successful position change. Procedure: (1) Call get_game_state and confirm the current coordinates and context. (2) Issue exactly one press_buttons call with a single direction that is not the last failed direction. Do not describe plans without executing them. (3) After each press, compare coordinates to the previous turn. If the position changed, reset the no-op counter and return control. (4) If the position did not change after 2 attempts, rotate through the other three directions in order, then try B to clear any hidden menu or dialogue, then A to advance text. (5) If 8 or more total attempts fail, stop and call replan_objectives with a note that the local area is blocked and a different route or target is needed. Never output raw object representations as reasoning; if a response is unreadable, treat that turn as a failed move and issue a press_buttons call immediately.
