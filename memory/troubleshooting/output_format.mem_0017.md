# Tool-call response parse failure

Tool-call response parse failure. Signature: reasoning field contains a ResponseAdapter object repr and action is 'tool_calls'. This means the output was not parsed and no game input was sent. Recovery: send press_buttons on the first such turn with a concrete direction and coordinate rationale.
