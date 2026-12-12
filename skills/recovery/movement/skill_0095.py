"""reasoning_missing_stall_detector

Detects when the reasoning field is not readable text (serialized object repr) combined with unchanged position for N consecutive steps. Runs the bounded verified sweep as the first corrective action and logs the state so the loop can be diagnosed.

effectiveness: low
"""
