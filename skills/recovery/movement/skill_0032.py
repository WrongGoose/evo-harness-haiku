"""stall_escape_verified_direction_sweep

stall_escape_verified_direction_sweep was not effective in the Route22 no-output loop. Use bounded_direct_press_position_escape instead.

effectiveness: low
"""
start = tools['get_game_state']()
start_pos = tuple(start['player_position'])
dirs = args.get('directions', ['DOWN', 'RIGHT', 'UP', 'LEFT'])
tried = []
moved = False
for d in dirs:
    before = tuple(tools['get_game_state']()['player_position'])
    tools['press_buttons'](buttons=[d], reasoning='stall_escape: sweep ' + d)
    after = tuple(tools['get_game_state']()['player_position'])
    tried.append({'dir': d, 'before': before, 'after': after})
    if after != before:
        moved = True
        break
result = {'moved': moved, 'start': start_pos, 'tried': tried}
