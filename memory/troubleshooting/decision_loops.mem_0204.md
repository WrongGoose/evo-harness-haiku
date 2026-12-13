# Canonical repr-stall recovery (supersedes overlapping stall entries)

Canonical repr-stall recovery (supersedes mem_0048, mem_0095, mem_0139, mem_0147, mem_0153, mem_0163, mem_0166, mem_0174, mem_0178, mem_0180, mem_0188, mem_0189, mem_0191-0196, mem_0200-0203, mem_0205). If reasoning shows a ResponseAdapter repr for 2+ consecutive turns, issue a concrete press_buttons immediately using the last known safe direction. Do not re-read the map during the streak. Switch direction after 10 unparsed turns.
