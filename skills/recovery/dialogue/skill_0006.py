"""dialogue_loop_breaker

dialogue_loop_breaker: B-press loop breaker. Used at steps 122 and 125 and worked. Its success should have triggered a switch to movement, but the agent did not do that.

effectiveness: high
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
