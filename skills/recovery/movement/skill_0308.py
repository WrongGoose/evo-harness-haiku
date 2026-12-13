"""bounded_unparsed_stall_direction_cycle_verified

Breaks an unparsed-response or no-output stall by cycling through a preferred direction list. After each press it re-reads the player position and exits as soon as the position changes, or after max_tries. Prevents endless tool_call loops such as the 50-step ViridianCity stall at (19,10)/(20,10). Avoid directions that lead onto known dialogue trigger tiles (e.g. UP from (19,10) toward (19,9)) by passing them out of the preferred list via args.

effectiveness: medium
"""
