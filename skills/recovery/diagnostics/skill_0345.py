"""log_integrity_check_before_stall_recovery

Diagnostic check for when the agent's reasoning is unreadable (non-string or object repr) across several consecutive steps while position is unchanged. Treat this as a silent stall: skip reasoning-dependent decisions and go straight to the position-verified stall breaker rather than waiting for a parsed plan.

effectiveness: medium
"""
