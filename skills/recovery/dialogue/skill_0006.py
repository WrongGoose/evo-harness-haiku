"""dialogue_loop_breaker

Dialogue loop breaker. Trace shows B was used to cancel rival/ball text, and it did not reliably return to overworld while the same lines repeated. Prefer clear_dialogue_before_move with a step cap, and leave the area after a short loop instead of re-triggering the same NPC.

effectiveness: low
"""
