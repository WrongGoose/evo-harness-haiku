"""no_idle_tool_call_guard

No-idle-tool-call guard. The Route22 trace shows roughly 25 consecutive tool_calls steps producing no output at the same tile. This guard should enforce a hard cap of about 3 such steps before a direct press is forced.

effectiveness: medium
"""
