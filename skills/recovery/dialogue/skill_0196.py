"""critical_hp_pokecenter_escape_guard

Guard for when the active Pokemon is at critical HP while the agent is stuck in overworld. The skill stops repeated non-progress actions and prioritizes leaving the current tile toward a different walkable direction so the party can be healed at a Pokecenter. It does not attempt the same blocked move again.

effectiveness: medium
"""
