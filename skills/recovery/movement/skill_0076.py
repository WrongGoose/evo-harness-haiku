"""no_tool_response_direct_press_fallback

no_tool_response_direct_press_fallback did not fire during a long unparsed tool_call stall. It should be invoked after roughly 3 consecutive unparsed or unchanged-position steps, and should verify position after each press.

effectiveness: low
"""
