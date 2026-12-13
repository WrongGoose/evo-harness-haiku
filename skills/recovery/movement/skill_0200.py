"""garbled_reasoning_bounded_press_until_moved

Fallback for when the agent emits garbled or empty reasoning (ResponseAdapter repr) and tool calls produce no movement. Cycles through a direction list with direct press_buttons, verifies position after each press, and stops after a bounded number of tries. Returns moved status and final position so the caller can escalate.

effectiveness: high
"""
