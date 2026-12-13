# Viridian (18,10) repr stall, steps 15551-15600

Steps 15551-15600 at ViridianCity (18,10): nearly every turn was an unparsed ResponseAdapter repr. Only two press_buttons (15575 'cancel', 15590 'A on NPC') were sent, and the stall resumed right after each. Pressing A on the NPC at (18,10) opened dialogue but did not clear the stall. Rule: after 3 consecutive unparsed turns, send press_buttons with a DIFFERENT direction or B, and keep sending one per 3 turns until a coordinate changes. Do not re-deliberate about the column 16-19 route in the reasoning field while stalled.
