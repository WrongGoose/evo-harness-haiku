"""no_tool_response_direct_press_fallback

Fallback for tool_calls turns with no tool response. Trajectory shows empty tool_calls turns (e.g., steps 5755-5759, 5786-5790) produced no movement, while a direct press_buttons on the intended direction succeeded right after. Use direct press immediately after 2 empty turns, not after longer streaks.

effectiveness: medium
"""
