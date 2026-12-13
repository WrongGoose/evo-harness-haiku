# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Monitor for no-progress loops. Trigger on 6 identical-coordinate steps or 8 non-action tool calls, then dispatch the appropriate recovery subagent.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Lower the trigger threshold: fire when the same coordinates appear across 6 consecutive steps with no change, or when more than 8 tool_calls occur without a press_buttons action or coordinate change. On trigger, stop issuing map or state reads, and hand control to npc_blockade_resolver if an NPC is adjacent, otherwise to stuck_cell_escape_prober. Do not allow more than 2 consecutive tool_calls that return no new state.
