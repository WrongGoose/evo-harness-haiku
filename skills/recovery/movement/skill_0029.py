"""stall_counter_trigger_recovery

stall_counter_trigger_recovery did not trigger during the Route22 loop. Lower the threshold to about 3 unchanged-position steps and have it call stall_escape_try_all_directions or navigate_bfs with a new target.

effectiveness: low
"""
