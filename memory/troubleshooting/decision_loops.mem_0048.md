# Unparsed tool_calls stall recovery: use press_buttons

Unparsed tool_calls stall recovery: when tool_calls return unparsed for 3+ turns, switch to press_buttons with a single direction. This worked in the Route22 stalls and should be the default fallback.
