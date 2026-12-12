"""guard_blocked_gate_reverse_course

When a guard or NPC dialogue blocks the far end of a gate corridor and the position stops changing, close the dialogue with B and walk back the way the agent came for a few steps. This avoids repeated A presses at the same blocked tile.

effectiveness: medium
"""
