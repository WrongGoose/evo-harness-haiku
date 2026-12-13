# Single rule: repr output at low HP

Single rule: if the last output was repr/unparsed, the next action MUST be press_buttons (a single direction or A). Do not retry tool_calls more than once. Observed failure: steps 12651-12700 ignored this rule for ~45 turns.
