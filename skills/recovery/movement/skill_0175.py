"""bounded_unstick_then_bfs_to_target

Code-only fallback for when the agent produces no usable output while stuck. Tries each direction, verifies position change, and stops after a bounded number of attempts. Once free, runs BFS to args target (x,y) on the current map grid.

effectiveness: medium
"""
