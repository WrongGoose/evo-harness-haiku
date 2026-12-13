"""viridian_north_exit_bounded_escape

Bounded escape for when the agent is stuck in an unparsed tool loop near an NPC-blocked north edge (e.g. ViridianCity row 9-10). Clears dialogue with B, tries UP, then alternates LEFT/RIGHT and DOWN to sidestep. It verifies position after each press and stops after max_steps, returning the final position and whether it moved north.

effectiveness: medium
"""
