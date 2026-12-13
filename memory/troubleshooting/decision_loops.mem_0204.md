# Canonical repr-stall recovery (supersedes overlapping stall entries)

Canonical repr-stall recovery: if the reasoning field is a ResponseAdapter repr, issue a press_buttons on that same turn. Do not spend turns re-reading the map. Observed failure: steps 21551-21600 (50 turns) of unparsed tool_calls at Viridian (18,10) before a press broke it. This entry supersedes the overlapping stall rules listed below.
