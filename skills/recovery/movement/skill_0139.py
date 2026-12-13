"""critical_hp_heal_before_progress

Critical HP heal-before-progress was not executed while HP stayed at 3/24. Pair it with a concrete route to the Pokecenter and a direct-press fallback so it does not stall in a tool_calls loop.

effectiveness: low
"""
