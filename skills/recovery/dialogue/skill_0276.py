"""unparsed_reasoning_immediate_press_on_repeat_position

When reasoning output is unparseable (ResponseAdapter object text) and the same coordinates repeat across steps, skip further reasoning and issue one direct press_buttons toward the most promising open direction, then re-verify position. This targets the failure seen at ViridianCity (18,11), where roughly 39 steps passed without any press.

effectiveness: high
"""
