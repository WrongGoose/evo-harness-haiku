"""break_unparsed_tool_loop_direct_press

Direct-press fallback did not fire during the 50-step unparsed stall; the agent kept issuing tool_calls without press_buttons. Needs an explicit forced press after N consecutive no-output steps.

effectiveness: low
"""
