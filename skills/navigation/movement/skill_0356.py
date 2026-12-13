"""npc_block_sidestep_then_route

When an NPC blocks the target direction, sidestep to an open adjacent column or row, verify the position changed, then continue. Prevents repeated re-planning at the same tile. Pass args['target_dir'] (e.g. 'UP') and args['sides'] (e.g. ['LEFT','RIGHT']).

effectiveness: medium
"""
