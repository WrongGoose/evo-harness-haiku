"""stall_detect_npc_blocker_on_same_tile

Trigger rule: if the agent has issued 3 or more tool calls at the same coordinates with no position change, or a press returned unchanged coordinates while an NPC is adjacent in the press direction, stop reasoning about that tile. Run npc_blocked_sidestep_then_resume toward a different goal or an alternate route instead of re-testing the same neighbor tiles.

effectiveness: medium
"""
