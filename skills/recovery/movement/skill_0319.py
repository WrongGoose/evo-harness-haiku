"""unparsed_loop_clear_dialogue_then_position_sweep

Breaks a same-tile stall where reasoning is unparsed and position is unchanged. Presses B once to clear any hidden dialogue or menu, then tries each cardinal direction up to 3 times, checking player_position after every press and stopping as soon as the position changes. Returns moved flag and positions for escalation.

effectiveness: medium
"""
