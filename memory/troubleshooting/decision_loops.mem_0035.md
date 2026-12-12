# Unparsed turns cause ~40-step idle stall (Route22 12,12)

Unparsed turns cause long idle stalls. Seen at Route22 (12,12) and (13,12), most recently steps 1651-1700 (~50 steps with no movement). After 2 unparsed or no-move turns, commit to a different direction immediately and move at least 3 tiles before re-planning.
