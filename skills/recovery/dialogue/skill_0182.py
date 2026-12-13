"""heal_before_route_walk_when_critical

Gate for when HP is critical (e.g. under 20%). Returns a flag so the caller goes to the Pokecenter instead of continuing to walk through grass and trainer routes. The agent should not run a long walk with a near-fainted lead Pokemon.

effectiveness: medium
"""
