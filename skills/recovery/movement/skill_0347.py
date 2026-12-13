"""unparsed_stall_b_then_cycle_until_position_changes

Reasoning-independent stall breaker for unparsed tool loops at a fixed coordinate. Presses B once to clear any hidden menu or dialogue, then cycles DOWN/LEFT/RIGHT/UP one press at a time, verifying position via get_game_state after each press and stopping as soon as the coordinate changes. Bounded by max_tries so it cannot loop forever. Returns moved flag, start and end positions, and try count.

effectiveness: high
"""
