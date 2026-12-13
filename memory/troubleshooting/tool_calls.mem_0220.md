# Tool call needs a short rationale with coordinates

When a tool_calls response fails to parse (reasoning shows a ResponseAdapter repr), emit one press_buttons call whose rationale is a single sentence of 5 to 12 words that includes the current coordinates, e.g. 'Moving left from (18,10) toward (17,10) to clear the stall.' Do not write long deliberation before the call. Check that the rationale field is present before sending.
