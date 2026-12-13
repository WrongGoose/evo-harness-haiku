"""unparsed_reasoning_stall_detector

Trigger rule. If 3 or more consecutive steps show the same coords and the reasoning is empty, a ResponseAdapter repr, or fragment text, stop planning. Call position_stall_guard_code_escape immediately. Do not write further narrative reasoning while stalled, because it adds to the loop.

effectiveness: high
"""
