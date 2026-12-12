"""no_tool_response_direct_press_fallback

When several consecutive tool_calls steps show the same coordinates with no movement (or reasoning is an unparsed adapter object), skip the tool call and issue a single direct press_buttons in the intended direction, then verify position. Repeat with a different direction if still blocked.

effectiveness: high
"""
