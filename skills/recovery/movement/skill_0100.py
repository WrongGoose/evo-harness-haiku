"""no_reasoning_stall_auto_unstick_route22

Route22-specific trigger for when the same coords repeat for many steps with no usable reasoning. Runs the verified unstick sweep, preferring UP first since the route north is the known exit from this stall area. If the sweep fails, it presses A and B to clear any hidden dialogue, then sweeps again.

effectiveness: medium
"""
