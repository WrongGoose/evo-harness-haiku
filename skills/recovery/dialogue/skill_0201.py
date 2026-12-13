"""critical_hp_check_before_route_move

Guard to run before any route movement when the agent's party is at critical HP (under about 20%, e.g. 3/24). Routes the agent to the nearest Pokemon Center instead of continuing exploration. Requires the agent to read party HP from state_text, so it works best when state_text includes HP.

effectiveness: medium
"""
