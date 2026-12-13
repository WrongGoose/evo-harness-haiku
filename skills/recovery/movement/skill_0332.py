"""same_tile_stall_detector_exit_to_recovery

Checks whether the agent has been on the same coordinate for several consecutive observations with no progress. When the stall is confirmed, it invokes the bounded clear-then-escape recovery. Intended to be called on every step when the loop warning fires, so the agent does not wait 50+ steps before breaking out.

effectiveness: medium
"""
