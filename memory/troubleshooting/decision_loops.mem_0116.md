# Steps 8451-8500: ~15-turn repr stall at (36,15)/(35,15)

Steps 8451-8500 had repr-output tool_calls on almost every turn at (36,15) and (35,15), with only two press_buttons (8467 RIGHT, 8473 LEFT) in the first 15 turns. The 3-unparsed-turn rule was not applied. When reasoning is a repr object, send press_buttons immediately in the direction of the planned route (row 15 westward toward the gate). Do not wait for a parsed reply.
