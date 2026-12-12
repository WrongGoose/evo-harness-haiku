# Tool-call response parse failure

Tool-call response parse failure: from about step 456 on, the reasoning field is logged as a raw 'ResponseAdapter object' repr instead of text, and the agent emits tool_calls with no visible reasoning. Treat these turns as unverified. If repeated, reduce the plan to one short action per turn.
