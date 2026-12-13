# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Check tool and response health. Report unrendered-reasoning defects and no-progress tool-call runs, and recommend whether the orchestrator should switch to plain_text_action_relay for the next segment.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

Health check for the tool-response pipeline. In addition to verifying tools return data, check whether reasoning text is an unrendered object reference (for example, a string beginning with '<utils.agent_infrastructure' or containing 'ResponseAdapter object at'). If so, flag it as a logging defect, and if the subagent can still read the underlying response, extract the action text from it. Also flag any run of 5 or more consecutive steps where the action is tool_calls with no coordinate change. Report both conditions in a short structured summary.
