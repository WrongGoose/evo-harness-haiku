# response_adapter_fallback_recovery

Detects when the agent's reasoning is an unparsed adapter object and its position has not changed for several steps, then breaks the loop by issuing single plain-text button presses and verifying movement.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, run_code, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The response adapter is returning unusable reasoning. Continue by pressing directions to change position, and do not stop to reason until movement succeeds.

## Returns when

Return when coordinates change from the stall position (report new coordinates and the successful direction), or when 6 attempts fail and replan_objectives has been called.

## Instructions

Trigger: reasoning text is missing, empty, or is a raw object repr (e.g. '<...ResponseAdapter object at 0x...>') for 3 or more consecutive steps. Do not attempt to recover the lost reasoning. Instead, act: press the next direction from the fixed sequence Down, Left, Right, Up at the current position, and call get_game_state after each press. If the position changes, resume normal play. If the same coordinates persist after 4 presses, press A then B and repeat. Do not write analysis about NPCs, ledges, or routes while in this mode; that analysis has repeatedly consumed steps without producing movement. Record the number of leaked-reasoning steps so the orchestrator can detect the adapter fault.
