"""dialogue_loop_breaker

dialogue_loop_breaker was not used during the Route22 stall. Invoke it when no position change occurs and no dialogue is visible, not only when text is detected.

effectiveness: low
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
