"""no_op_tool_loop_guard

Guard rule: if 3 or more consecutive steps return a non-string reasoning (ResponseAdapter object) or show no coordinate change, stop issuing tool_calls. Send a plain-string reasoning and call press_buttons directly. Re-check position after each press.

effectiveness: high
"""
