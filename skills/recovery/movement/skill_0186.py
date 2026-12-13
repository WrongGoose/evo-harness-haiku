"""bounded_walk_to_target_position_verified

Walks toward a target (x,y) one press at a time, re-reading position each step. Uses the greedy axis toward the target and falls back to a rotating direction sweep when position stops changing for 3+ steps. Exits on arrival, or after max_steps or 12 consecutive non-moves, so it cannot loop indefinitely. Returns reached flag, steps taken, and final position. Args: x, y, max_steps (default 40).

effectiveness: medium
"""
