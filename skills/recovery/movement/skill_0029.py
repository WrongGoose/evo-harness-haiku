"""stall_counter_trigger_recovery

Before every movement step, compare the current position to the position from the last N steps. If the player has not moved for about 5 consecutive actions, stop issuing the same movement and run no_move_direction_cycle_escape. Do not keep repeating a blocked action, and do not spend more than about 10 steps on one tile without changing plan.

effectiveness: high
"""
