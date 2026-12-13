# Route22 (37,14) repr stall, steps 8851-8900

Route22 (37,14) repr stall, steps 8851-9000+: 50+ consecutive unparsed turns at the same tile. Root cause is a malformed press_buttons call. Fix: emit a valid list-argument call immediately, then move LEFT (known walkable). Do not re-parse the map.
