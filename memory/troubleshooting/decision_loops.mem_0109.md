# Stall at Route22 (16,14), steps 7952-8000

Repr-output stall at (16,14) lasted about 50 turns at 3/24 HP. Each turn was unparsed and the agent kept re-deliberating about the gate at (8,5). Rule: after 3 unparsed turns at any Route22 tile, send one press_buttons (RIGHT or LEFT first, since UP is blocked at x=2-19 on row 14) and do not re-read the map. Heal at Viridian Center is the goal; act first, then verify.
