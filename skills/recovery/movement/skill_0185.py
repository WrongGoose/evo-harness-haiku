"""no_output_loop_hard_stop

Detects when many consecutive steps show the same coordinates with no readable reasoning (raw object repr or empty reasoning). After about 8 such steps, stop issuing tool_calls with no output and run a direct action: bounded_verified_unstick_sweep_inline, then re-read state before reasoning again.

effectiveness: medium
"""
