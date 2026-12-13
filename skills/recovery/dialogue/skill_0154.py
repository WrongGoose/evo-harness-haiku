"""low_hp_retreat_to_pokecenter_before_progress

Policy skill: when the lead Pokemon is at or below about 25% HP and the agent is stuck, heal before pursuing the objective. Route to the nearest Pokemon Center (or stop progressing) and avoid wild encounters. Do not keep retrying blocked ledge moves at low HP. Route22 ledges at row 13 are one-way (drop-only), so an UP move onto a ledge tile fails and should not be retried more than once.

effectiveness: high
"""
