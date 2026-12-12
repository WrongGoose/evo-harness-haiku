# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Flag analysis-only tool calls that produce no movement. After 2 consecutive flags, force a physical press before any more analysis.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

No-effect tool call detector, strengthened. Flag any tool call (get_map_data, run_code, process_memory, process_trajectory_history, replan_objectives) that returns the same coordinates as the previous call with no press in between. After 2 such flagged calls in a row, block further analysis tools and require a press_buttons action. Log the flag to the attempt_ledger so repeated stalls become visible.
