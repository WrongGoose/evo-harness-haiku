# Repr stall at (18,11) persisted 50+ steps (15951-16000)

Steps 15951-16000 were all unparsed ResponseAdapter repr output at Viridian (18,11) with no movement. Memory rules to act after an unparsed streak did not break it. If repr output recurs for more than about 5 consecutive turns, issue a fixed fallback press_buttons sequence (e.g., one direction then A) instead of re-reading the map. Log the streak length so the harness owner can see the parse failure.
