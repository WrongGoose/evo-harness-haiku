# Repr-output stall at 3/24 HP, steps 6751-6800

Steps 6751-6800 show about 50 unparsed tool_calls logged as ResponseAdapter repr, split between (4,15) and (3,15). Only two press_buttons actions broke the stall (step 6776 LEFT, which moved the agent to (3,15)). The 'press after 3 unparsed turns' rule was not followed. When the reasoning field shows a repr, immediately send press_buttons with one direction, then check coords. Do not keep waiting for a parse.
