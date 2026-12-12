"""route22_stall_detect_then_sweep

Route22 stall detect then sweep. The trajectory shows the sweep was not triggered during the 50-step loop at (3,10). Make the trigger explicit: after 3 identical coordinates, call forced_sweep_until_position_changes.

effectiveness: low
"""
