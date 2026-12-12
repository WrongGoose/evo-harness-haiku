"""idle_tool_response_direct_press_guard

When tool_calls return no usable output for several consecutive steps (for example, the agent is only producing ResponseAdapter placeholders), stop issuing reasoning-only calls. Immediately issue one concrete directional press and verify position change. This breaks the observed Route22 idle loop.

effectiveness: high
"""
