"""overworld_stall_bounded_dir_sweep_pos_check

When position is unchanged for several steps in overworld and the agent is not making progress, press B to clear any hidden dialog, then cycle through directions one press at a time, checking player_position after each press. Stops as soon as the position changes or after max_tries. Returns moved flag and positions so the caller can resume planned navigation.

effectiveness: medium
"""
