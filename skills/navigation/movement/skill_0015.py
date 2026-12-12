"""check_context_before_move

Reads game state before any directional input. If the context is dialogue, it returns a flag so the caller uses close_stuck_dialogue_with_b instead of moving. This prevents the no-op movement pattern seen in steps 79-125.

effectiveness: high
"""
