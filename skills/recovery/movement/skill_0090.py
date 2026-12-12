"""idle_tool_call_forced_press_after_three

Guard for stalls where tool_calls return with no state change. If the position has not changed across 3 consecutive checks, stop issuing tool calls and send a direct press_buttons in the most plausible open direction. Repeat with direction rotation until the position changes. Prevents dozens of consecutive no-op steps.

effectiveness: medium
"""
