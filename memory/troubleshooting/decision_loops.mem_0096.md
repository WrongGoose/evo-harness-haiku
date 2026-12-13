# Hard stop: map re-reading at low HP

Steps 6851-6900 (Route22 (2-3,14)): the agent looped for about 50 turns, reading row 11/13 map text without sending inputs, while Charmander sat at 3/24 HP. Rule: if a turn's reasoning is only map analysis or the output is an unparsed repr, send press_buttons in the same turn. Do not spend more than one turn on map reading before an input. At 3 HP, the goal is Viridian Center healing, so choose a move and execute it.
