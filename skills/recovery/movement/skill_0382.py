"""position_stall_guard_code_escape

Code-only stall breaker that does not depend on agent reasoning. It dismisses any dialogue with B, then cycles directions and checks the actual player_position after each press until it changes or the attempt budget runs out. Use when the same coords repeat across many steps or the reasoning is unparsed/garbled.

effectiveness: high
"""
