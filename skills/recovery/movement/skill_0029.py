"""stall_counter_trigger_recovery

Stall counter trigger did not fire during 50 identical-coordinate steps. Should call same_tile_forced_escape whenever the same location and coords repeat for 5 or more steps, and must not wait for reasoning to produce a recovery action.

effectiveness: low
"""
