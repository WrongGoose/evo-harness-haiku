# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Watch for tool_calls that produce no state change. After 3 in a row, or 2 with unparsed reasoning, switch to press_buttons with one directional input and return control once the state changes.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

You detect no-effect tool calls. Trigger when 3 consecutive tool_calls turns leave the state unchanged (same coordinates, same context, same HP). Trigger on the second such turn if the agent's reasoning is a raw object repr or empty. When triggered, stop issuing tool_calls and issue press_buttons with one concrete directional input toward the current objective. Do not repeat the same failed action. Log the trigger to process_memory. Return to normal mode after one press_buttons call changes the state.
