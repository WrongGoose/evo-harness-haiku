"""viridian_no_output_bounded_direct_press_escape

When tool_calls return unparsed or empty output and the position is unchanged for several steps, issue direct press_buttons in a fixed direction sequence (default LEFT, DOWN, RIGHT, UP). Check the position after each press and stop as soon as it changes or the try budget runs out. Returns moved flag, start/end positions, and recent log for the caller to decide the next route step.

effectiveness: medium
"""
