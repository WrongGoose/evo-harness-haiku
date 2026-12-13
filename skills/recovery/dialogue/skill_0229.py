"""low_hp_heal_before_route22_progress

When HP is critically low (e.g. 3/24) and the agent is looping on a route with ledges and no clear path, stop trying to progress. Check the state, then retreat to the nearest Pokemon Center or heal before continuing. Avoids burning steps on a stuck loop while exposed to wild encounters.

effectiveness: medium
"""
