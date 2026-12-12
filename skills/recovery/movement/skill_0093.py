"""garbled_reasoning_verified_sweep_route22_north

Fallback when reasoning output is garbled (e.g. repr of ResponseAdapter object) and position is not changing. Sends a bounded sequence of direction presses favoring north (toward Viridian City via the Route 22 gate), checks player_position after each press, and stops on the first real move. Does not depend on model reasoning. Trigger when reasoning contains 'ResponseAdapter object at' or the same coords repeat for 3+ steps.

effectiveness: medium
"""
