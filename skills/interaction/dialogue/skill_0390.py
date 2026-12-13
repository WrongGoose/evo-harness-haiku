"""dialogue_clear_then_verify_position

Before any movement attempt, advance open dialogue with A until the context returns to overworld (bounded to 5 presses), then record the position. Prevents repeated move presses that are swallowed by text boxes, which caused the loop of 'press UP, advance dialogue, press UP' in ViridianCity.

effectiveness: medium
"""
