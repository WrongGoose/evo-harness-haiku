"""post_escape_no_reenter_stalled_tile

After a successful escape step out of a stalled tile (e.g., (21,10) -> (20,10)), immediately commit to a new target away from the stalled tile using a direct walk, instead of returning to the prior tile. Prevents the ping-pong pattern seen at steps 13977-14000 where the agent stepped away and then fell back into the same unparsed loop.

effectiveness: medium
"""
