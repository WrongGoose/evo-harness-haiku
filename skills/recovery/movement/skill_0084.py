"""garbled_reasoning_direct_press_then_verify

When the model response is unparsed (ResponseAdapter objects, no reasoning text), do not repeat tool_calls. Immediately send one press_buttons with the most recent intended direction, then check the position. Repeat only while the position changes.

effectiveness: high
"""
