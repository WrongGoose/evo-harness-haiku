# Tool-call response parse failure

Tool-call response parse failure: in steps 751-800 most responses were logged as a raw 'ResponseAdapter object' string instead of text, so reasoning was lost and the agent kept repeating the same tile. Keep reasoning short and include an explicit action on every turn so a parse failure does not produce a silent loop.
