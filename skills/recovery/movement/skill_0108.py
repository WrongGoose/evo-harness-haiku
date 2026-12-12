"""no_output_direct_press_fallback

When tool_calls return no usable output (ResponseAdapter objects or empty results) for 2 or more consecutive steps at the same coordinates, stop calling tools and press a direction directly with press_buttons, then verify position. Do not repeat run_skill on skills that have no code.

effectiveness: high
"""
