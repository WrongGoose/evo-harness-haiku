"""malformed_output_low_hp_retreat_guard

Guard for runs where reasoning comes back malformed (raw ResponseAdapter text) while HP is critical. Do not keep issuing unverified moves. First check the HP and location, then move toward the nearest Pokemon Center using a verified walk, and heal before resuming route progress.

effectiveness: medium
"""
