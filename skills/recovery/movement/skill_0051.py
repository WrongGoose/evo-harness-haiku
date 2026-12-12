"""target_seek_blocked_memory_walk

Bounded walk toward a target tile. Each step picks the unblocked direction that minimizes Manhattan distance to the target plus a penalty for revisited tiles. A press that leaves the position unchanged marks that (tile, direction) pair as blocked so it is never retried from that tile. Verifies position after every press. Use args: target [x,y], max_steps. Returns final position and whether the target was reached.

effectiveness: medium
"""
