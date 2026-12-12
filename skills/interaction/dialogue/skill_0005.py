"""press_a_until_overworld

Presses A up to a fixed cap while the context is dialogue, then returns as soon as the game is back in overworld. Prevents the unbounded A-mashing seen in steps 9-19 and 32-50. If the cap is hit without leaving dialogue, it reports that so the caller can escalate instead of repeating.

effectiveness: medium
"""
