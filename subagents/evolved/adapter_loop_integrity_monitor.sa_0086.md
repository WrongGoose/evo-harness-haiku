# adapter_loop_integrity_monitor

Detects when the agent's responses are unparsed adapter objects or when coordinates have not changed across several actions. It forces a concrete, verifiable action and checks the result with get_game_state before continuing.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Watch for tool_call loops with no state change and for unparsed reasoning. Interrupt at 3 consecutive no-change tool_calls and route to a stall breaker.

## Returns when

Position has changed on at least 3 consecutive verified moves, or HP has been restored above 50%, or a heal source has been reached.

## Instructions

Monitor the agent loop for integrity failures. Flag these conditions: (a) reasoning field contains an unparsed object (e.g., ResponseAdapter) rather than text, which means intent is not being recorded; (b) 3 or more consecutive tool_calls with unchanged coordinates and context; (c) a 'possible loop' pattern lasting over 10 steps. When any of these fire, stop the current loop and hand off to dialogue_stall_breaker if context is dialogue or overworld, or to forced_press_unsticker otherwise. Do not allow tool_calls to repeat more than 3 times without a state change.
