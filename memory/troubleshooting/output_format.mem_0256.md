# ResponseAdapter repr signature = no action executed

If the reasoning field shows '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>' and the action is 'tool_calls', the model output was not parsed and nothing was executed. Do not wait for another turn. Issue press_buttons immediately with a concrete direction (e.g., 'UP' at (19,10) to test (19,9)) and a one-line rationale with coordinates. Each unparsed turn costs a step with no game progress.
