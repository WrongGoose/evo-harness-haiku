"""dialogue_loop_breaker

Dialogue loop breaker. Not needed in this trajectory because dialogue advanced normally with A presses. Use only when the same dialogue persists across several presses without a change.

effectiveness: medium
"""
max_steps = args.get('max_steps', 10)
closed = False
for i in range(max_steps):
    s = tools['get_game_state']()
    txt = str(s.get('state_text', ''))
    if 'Context: overworld' in txt:
        closed = True
        break
    tools['press_buttons'](buttons=['B'], reasoning='break dialogue loop')
result = {'closed': closed}
