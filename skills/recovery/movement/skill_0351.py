"""stall_detect_same_location_escalate

Detect a repeated same-location stall (same coords for N consecutive observations). Take a bounded escape action, then return the stall status so the caller can change strategy instead of repeating the same tool call.

effectiveness: medium
"""
