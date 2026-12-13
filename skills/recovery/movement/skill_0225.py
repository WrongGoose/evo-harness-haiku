"""garbled_output_direct_walk_until_blocked

When reasoning output is garbled or unparsed (e.g., raw ResponseAdapter repr) or the agent has made no progress for several steps, skip the tool_calls path and issue direct press_buttons in a fixed direction. Verify position after each press and stop when the position stops changing (blocked) or the step budget runs out. Used successfully on Route22 row 14 to walk west from x=37 to x=24.

effectiveness: high
"""
