"""bounded_unstick_sweep_verified_exit

Bounded direction sweep that presses one direction at a time, re-reads the player position after each press, and exits as soon as the position changes. Returns moved flag, start/end position, and try count. Use when idle or tool-call loops produce no movement.

effectiveness: high
"""
