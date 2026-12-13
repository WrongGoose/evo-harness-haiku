"""unparsed_toolcall_loop_break_direct_press

When consecutive steps return no parseable output (raw object reprs, empty reasoning, repeated tool_calls with unchanged position), stop issuing tool calls and send a direct button press. Cycles through A (advance or talk) and B (cancel), then a direction, checking position each time. Exits as soon as the state changes.

effectiveness: medium
"""
