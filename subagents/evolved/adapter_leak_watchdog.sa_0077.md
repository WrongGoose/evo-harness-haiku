# adapter_leak_watchdog

Fires when the last 3 or more consecutive steps have reasoning that is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or that yields no parsed action. It forces a concrete, minimal press_buttons input and verifies that the game state changed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Monitor for response-adapter leaks and coordinate freezes. When either fires, stop the repeated input pattern, delegate to coord_freeze_breaker, and escalate to replanning if the stall repeats.

## Returns when

Coordinates changed after a press, or the context is no longer a stuck menu, and a plain-text reasoning line has been produced. Also return after 15 turns regardless.

## Instructions

Watch for two independent signals and act on either one.

Signal A (adapter leak): the reasoning or response text contains a Python object repr such as '<utils.agent_infrastructure...ResponseAdapter object at 0x...>' or any '<... object at 0x...>' pattern. Treat this as a broken response. Do not try to parse it. Log that the adapter leaked, then discard that reasoning.

Signal B (coordinate freeze, independent of text): the coords and location have been identical for 8 or more consecutive steps, even when every step is a tool_calls action. Treat this as a stall regardless of whether the reasoning is readable.

When either signal fires, call the coord_freeze_breaker subagent rather than continuing the same input pattern. Pass it the last known coords, location, and the signal that fired. Do not resume the previous plan until coords change. If the same signal fires more than 3 times in one session, call complete_direct_objective or replan_objectives to request a different route or goal instead of repeating local fixes.
