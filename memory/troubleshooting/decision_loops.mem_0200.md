# Repr stall at Viridian (18,11): consolidated recovery

Steps 16251-16300+: reasoning field is a ResponseAdapter repr and the agent stays at ViridianCity (18,11) with no coordinate change. Memory cannot fix the parser. If unparsed output persists for 3 turns, issue one plain simple move (not a re-read of the map). If the position still does not change after that, treat it as an infrastructure fault and flag it to the operator rather than continuing to loop.
