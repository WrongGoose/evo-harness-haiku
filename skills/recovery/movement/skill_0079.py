"""route22_stall_no_tool_call_escape

Route22 specific: when the agent makes several consecutive tool_calls at the same coords with no button press, immediately run one press toward the open path (UP from the south-west stall tiles), then re-check position. Do not reason further before pressing.

effectiveness: medium
"""
