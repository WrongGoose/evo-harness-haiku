"""stall_escape_verified_direction_sweep

Stall escape by verified direction sweep. Did not trigger during a 50-step stall at Route22 (35,8). Replaced with an executable version that verifies each move and returns immediately on success. Trigger it automatically when coords are unchanged for 5+ consecutive steps.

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
