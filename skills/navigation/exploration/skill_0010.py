"""oak_intercept_route1_trigger

Game-specific trigger for Oak's starter intercept in Pallet Town. From Pallet Town, walk to the open column near x=10 and continue north until the player stands at the Route 1 tall-grass edge (around (10,1)). Oak then approaches from the south and starts a scripted dialogue: 'You need your own POKéMON', 'Here, come with me!'. Advance each line with A (use clear_dialogue_before_move). Do not re-enter Oak's Lab to trigger him; the lab balls and rival loop without advancing Oak's event. Expected: scripted walk back to the lab and the rival/starter sequence.

effectiveness: high
"""
