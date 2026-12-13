"""same_position_stall_escalate_to_bounded_skill

Trigger when the same coordinates persist for several consecutive steps (the 'possible loop' warning). Stop free-form deliberation, pick a bounded recovery skill (NPC-blocked interaction or direction sweep), and run it once. If position still does not change, switch to a different target or route rather than re-reasoning about the same tile.

effectiveness: medium
"""
