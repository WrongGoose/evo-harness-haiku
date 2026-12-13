# Pokecenter nurse dialog advance

At Viridian Pokecenter (3,3) the nurse heal dialog only advances with press_buttons. If tool_calls return unparsed repr output for more than 2-3 turns during this dialog, send press_buttons immediately. The heal finished after about 2 press_buttons calls at steps 11784-11795. Next step after healing: leave the Pokecenter and choose a new exploration objective.
