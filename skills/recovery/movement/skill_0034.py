"""stall_loop_hard_limit

Loop guard policy. If the same location and coordinates repeat for more than 5 consecutive steps, stop map analysis and BFS planning. Run a verified direction sweep, and if position still does not change, press A then B and re-query state. Log the stall so it can be escalated to a different route or goal.

effectiveness: medium
"""
