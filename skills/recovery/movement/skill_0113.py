"""idle_tool_response_direct_press_guard

Guard against idle tool_calls turns. Prefer a direct press_buttons on the intended direction over repeated empty tool_calls; verify position after each press.

effectiveness: medium
"""
