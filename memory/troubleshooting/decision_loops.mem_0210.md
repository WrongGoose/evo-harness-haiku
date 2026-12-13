# Repr stall at (18,11) lasted 50 steps with no escalation

Steps 17351-17400 were all tool_calls at ViridianCity (18,11) with a repr reasoning string and no parsed action. Earlier entries say to switch direction after 10 unparsed turns (mem_0201) or press every 3rd turn (mem_0094), but the agent did not do either. When reasoning is a repr string for 3+ consecutive turns, issue a concrete press_buttons move immediately and change direction. Do not wait for the parser to recover.
