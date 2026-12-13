# Viridian (18,10) stall, steps 21151-21200: act first

Current state: Viridian (18,10), UP blocked by NPCs at (17,9)/(18,9). Since step 21154 nearly every turn returned an unparsed ResponseAdapter output. Do not re-read map rows or weigh (19,9) trigger and (19,8) private-property tiles on an unparsed turn. On any unparsed turn, send one press_buttons with a single direction (RIGHT to (19,10), then DOWN or LEFT to break the pattern), then reassess from the new state. One action per turn; reasoning should be one short sentence.
