"""stall_counter_trigger_recovery

Stall counter should trigger on about 3 consecutive tool_call steps with unchanged position in the overworld. The Route 22 episode ran roughly 6 such steps in a row at (19,4) and about 15 at (16,5) before any recovery was attempted.

effectiveness: medium
"""
