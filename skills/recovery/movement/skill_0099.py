"""verified_unstick_sweep_code_breaker

Code-driven loop breaker for stalls with no or garbled reasoning. Presses B once to clear any hidden text box, then cycles UP/LEFT/RIGHT/DOWN, checking player_position from game state after each press. It stops on the first verified position change and returns the result. It runs without model reasoning, so it works when the agent is producing unusable output.

effectiveness: high
"""
