"""no_output_stall_trigger_direct_mode

Trigger rule: if 3 or more consecutive steps return unparsed or empty tool responses, or the same position repeats for 5 or more steps, stop issuing tool_calls and switch to bounded_direct_press_position_escape. Once the position changes, resume normal navigation. If HP is below 25%, heal first at the nearest Pokemon Center before resuming progress.

effectiveness: high
"""
