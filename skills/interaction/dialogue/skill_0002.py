"""advance_dialogue

advance_dialogue: Caused a long loop in Oak's Lab. The agent pressed A dozens of times on the same Poke Ball text, with no bound and no check for whether dialogue had ended. Use press_a_until_overworld (capped) instead. Do not use A on ball or empty tiles to trigger scripted events; that only yields description text.

effectiveness: low
"""
