# Viridian (21,10) repr stall steps 12351-12400

Steps 12351-12400 at ViridianCity (21,10): 50 straight turns of unparsed ResponseAdapter output with no position change. The existing repr rule (press_buttons after one unparsed turn) was not followed. On any repr/unparsed output, the next action must be a press_buttons call with no map re-reading or deliberation. If position is unchanged after 2 presses, try a different direction.
