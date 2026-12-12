"""idle_step_forced_press_guard

When the previous step produced no button press (idle tool_call only), the next step must issue a direct press in the current heading instead of another read-only tool call. Prevents idle-loop stalls seen at (19,14), (23,14), and (26,14) on Route22.

effectiveness: medium
"""
