# Viridian (19,10) tool_calls loop: press_buttons immediately

Steps 20051-20100: about 50 consecutive tool_calls turns at Viridian (19,10) returned unparsed output, and the agent only acted at 20067 and 20069. Rule: after 2 consecutive unparsed tool_calls turns at the same coords, send press_buttons with one direction (UP from (19,10)) and do not re-check the map. If the reply is dialogue at (19,9), press A to advance, then move away from the NPC (DOWN or LEFT) before retrying north. Do not reopen the route question while the stall count is above 2.
