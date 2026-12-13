# Route22 (3,15) stall at 3/24 HP: first action rule

At 3/24 HP on Route22 (3,15), repr-output turns repeated for 40+ steps (7252-7300+). Do not re-read the map or deliberate about the gate at (8,5). On the first unparsed turn, send one concrete press_buttons (UP to (3,14) is walkable per the latest reasoning). Then continue with one press per turn until the coordinate changes. If the coordinate does not change after 3 presses, try LEFT or RIGHT once and resume. Heal at the Viridian Pokemon Center is the only goal at this HP.
