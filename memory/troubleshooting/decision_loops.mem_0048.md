# Unparsed tool_calls stall recovery: use press_buttons

When turns return unparsed tool_calls with no coords change (seen at Route22 (3,10), ~44 steps), the stall persists while the agent keeps deliberating. Breaking it worked by issuing a single explicit press_buttons with one direction and a stated target tile (step 2696 RIGHT to (4,10)). Do not re-plan the route during the stall; act with one move and re-check coords.
