# Viridian row 17 repr stall: send press_buttons at once

On row 17 in Viridian, unparsed repr turns repeated about 17 times per tile. Do not wait out the repr turns. After one unparsed turn, send press_buttons with direction right. Each press_buttons call moved exactly one tile east.
