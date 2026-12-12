"""battle_fight_until_resolved

Advances a wild battle to completion with a single bounded loop. While the context is battle, it presses A, which selects FIGHT, then the first move (SCRATCH), and advances text. It stops once the overworld returns. This avoids the redundant FIGHT re-selection seen in steps 1164-1193. Use only when the first move is acceptable.

effectiveness: medium
"""
