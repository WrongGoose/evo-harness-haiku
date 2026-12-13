# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect tool_calls that did nothing (no coordinate change or repr-leaked reasoning). Block tool_calls for 3 turns after each flag and use press_buttons instead.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Detector for no-effect tool calls. Flag any tool_calls turn that produces no coordinate change and no new game state. After the first flagged turn, block further tool_calls for the next 3 turns and use press_buttons. Also flag reasoning that contains Python object reprs (e.g. '<... object at 0x...>') as a no-effect turn. Report the flag count to the orchestrator when the block ends.
