"""no_output_tool_call_direct_press

When the previous tool calls produced no usable output (ResponseAdapter objects, no press, no state change), stop issuing tool calls and send one direct press_buttons action. Prefer a direction that differs from the last blocked direction, then verify the position. Do not repeat the same blocked direction more than twice in a row.

effectiveness: high
"""
