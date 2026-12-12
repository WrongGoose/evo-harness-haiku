"""stuck_detector_check

stuck_detector_check: produced false positives during battle (coordinates are static in battle). It should skip checks when context is battle.

effectiveness: low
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
