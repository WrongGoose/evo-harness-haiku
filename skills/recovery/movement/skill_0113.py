"""idle_tool_response_direct_press_guard

Guard for idle tool responses did not fire during the 50-step loop at Route22 (6,14). Trigger it earlier, e.g. after 3 identical-position steps with unrendered reasoning, and call press_buttons directly instead of returning tool_calls.

effectiveness: low
"""
