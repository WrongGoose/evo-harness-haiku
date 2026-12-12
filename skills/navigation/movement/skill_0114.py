"""verified_direction_walk_bounded

Walks in a given direction one press at a time, verifying the position changes after each press. Stops after 2 consecutive non-moving presses (blocked) or after the requested number of steps. Avoids idle tool-call loops by always issuing a concrete press. Args: direction (UP/DOWN/LEFT/RIGHT, default LEFT), steps (default 10).

effectiveness: high
"""
