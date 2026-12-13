"""no_idle_tool_call_guard

No-idle-tool-call guard did not prevent about 40 consecutive tool_calls with no positional progress. Add a hard cap: after 6 same-tile steps, force a bounded verified escape.

effectiveness: medium
"""
