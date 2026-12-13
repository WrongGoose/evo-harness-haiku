# Canonical repr-stall recovery (supersedes overlapping stall entries)

Canonical repr-stall recovery: on the first unparsed or tool_call-only turn, issue one press_buttons with a direction that is walkable per the movement preview (e.g., Viridian (17,10) -> RIGHT). Do not deliberate, do not wait for a count. Overlapping stall entries are superseded by this rule.
