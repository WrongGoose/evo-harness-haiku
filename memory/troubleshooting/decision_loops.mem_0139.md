# Single rule: repr output at low HP

If the previous output was a ResponseAdapter repr (no parsed action), send press_buttons on the very next turn in the direction that moved last time. Do not wait for N unparsed turns. Repr stalls at 3/24 HP lasted ~50 turns (steps 10853-10900) on Route22 row 14 when the rule was applied only every 8th turn. Do not re-read the map during a stall.
