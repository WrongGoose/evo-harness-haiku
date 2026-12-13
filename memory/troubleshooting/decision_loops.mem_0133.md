# Active repr stall at Route22 (37,14), steps 10251-10300

Agent has output ResponseAdapter repr as reasoning for 50 consecutive turns at Route22 (37,14) with no position change. Do not re-parse the map or re-read memory. On the next turn, send one press_buttons call with a single direction that has worked at this tile (LEFT was walkable per mem_0115; UP worked from (37,15) per mem_0132). If the position is unchanged after that press, switch to a different direction and repeat. Keep each turn to one action.
