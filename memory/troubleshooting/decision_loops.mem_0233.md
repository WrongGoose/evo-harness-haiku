# Viridian (17,11) repr-stall, steps 19951-20000

At (17,11) in Viridian the agent produced unparsed ResponseAdapter output for 50 straight turns. Recovery: on the next turn, emit exactly one press_buttons call with a single direction (not a plan or deliberation), and include the coordinates in the rationale. Then follow mem_0204 (canonical repr-stall recovery). Do not re-read the map before acting.
