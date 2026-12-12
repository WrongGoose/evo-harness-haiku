"""stall_loop_hard_limit

Hard limit on stalled actions. It should have fired around step 860 (same tile for 10+ steps) and forced a direction sweep or a different action. Lower the threshold so it triggers sooner, and pair it with stall_direction_sweep_until_moved.

effectiveness: medium
"""
