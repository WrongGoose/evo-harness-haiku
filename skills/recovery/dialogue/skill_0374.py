"""unparsed_tool_response_loop_signature_detector

Detects the loop signature seen in this trajectory: many consecutive steps with a raw ResponseAdapter reasoning, no parsed reasoning text, and an unchanged location and coordinates. When the signature is present, the caller should switch to a bounded escape skill (for example unparsed_loop_clear_dialog_and_escape_verified) instead of retrying the same tool call.

effectiveness: medium
"""
