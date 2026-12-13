# Status at step 20500: stuck at (17,10), unparsed loop

At step 20500 the agent is at Viridian (17,10) after about 48 consecutive unparsed tool_calls (ResponseAdapter repr, no action executed). Only the press_buttons calls at steps 20451 and 20453 actually moved the character. The blockers are the girl NPC north at (17,9) and the sleeping old man at (18,9). Next turn: send press_buttons with one direction immediately, no deliberation. If at (18,10), try the west route per mem_0216 rather than re-testing north from column 17.
