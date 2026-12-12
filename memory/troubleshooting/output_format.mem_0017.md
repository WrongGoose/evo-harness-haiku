# Tool-call response parse failure

Tool-call responses frequently return as raw ResponseAdapter object text instead of reasoning (about 40 occurrences in steps 551-600). When reasoning is unreadable, take one concrete action (press_buttons with an expected coord change) instead of retrying the analysis.
