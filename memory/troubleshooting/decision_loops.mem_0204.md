# Canonical repr-stall recovery (supersedes overlapping stall entries)

Canonical repr-stall recovery: after 5 consecutive unparsed turns (repr output, same coords), send press_buttons in a different direction from the last successful move, then alternate directions and A. Do not re-read the map. Evidence: Viridian (18,11) stall persisted steps 16851-16900 under the older 10-turn rule. Supersedes mem_0147, mem_0153, mem_0174, mem_0178, mem_0188-mem_0203.
