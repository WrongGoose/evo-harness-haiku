"""stuck_detector_check

stuck_detector_check did not trigger during the 36-step idle run at (3,14). Consider lowering its threshold or chaining it into the forced press breaker.

effectiveness: medium
"""
max_repeat = args.get('max_repeat', 4)
history = args.get('history', [])
st = tools['get_game_state']()
cur = {'pos': str(st.get('player_position')), 'text': str(st.get('state_text', ''))[:120]}
history.append(cur)
recent = history[-max_repeat:]
stuck = len(recent) == max_repeat and all(h == recent[0] for h in recent)
if stuck:
    tools['press_buttons'](buttons=['B'], reasoning='stuck_detector: repeated position and text, cancelling')
result = {'stuck': stuck, 'history': history[-20:], 'advice': 'Switch to a different target or route via bfs_walk_to_tile' if stuck else None}
