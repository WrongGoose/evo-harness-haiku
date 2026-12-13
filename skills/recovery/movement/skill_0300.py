"""same_tile_three_steps_force_press

Trigger rule: if the agent has issued three or more consecutive non-press tool calls at the same coordinates, immediately issue a press_buttons call in a walkable direction instead of another tool call. Prevents the 20+ step no-op loop observed at ViridianCity (20,10) and (19,10).

effectiveness: medium
"""
