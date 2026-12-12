"""unparsed_response_immediate_press

When the model's response is empty, unparsed (e.g. a raw ResponseAdapter object), or contains no action, do not spend extra steps re-querying. Immediately issue the last intended direction press, or a press toward the current goal. Use this when several consecutive tool_calls steps show no reasoning and the position has not changed.

effectiveness: medium
"""
