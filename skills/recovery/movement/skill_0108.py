"""no_output_direct_press_fallback

Direct press fallback works only when a press_buttons call is actually issued. Pair with plain-string reasoning, and verify position after each press.

effectiveness: medium
"""
start = tools['get_game_state']()['player_position']
dirs = args.get('dirs', ['UP', 'DOWN', 'LEFT', 'RIGHT'])
max_tries = args.get('max_tries', 8)
moved = False
tried = []
for i in range(max_tries):
    d = dirs[i % len(dirs)]
    tools['press_buttons'](buttons=[d], reasoning='no-output unstick sweep ' + d)
    tried.append(d)
    s = tools['get_game_state']()
    if s['player_position'] != start:
        moved = True
        break
result = {'moved': moved, 'tried': tried, 'position': tools['get_game_state']()['player_position']}
