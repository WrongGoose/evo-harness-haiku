# Viridian (21,10) repr stall, steps 14251-14300

About 50 consecutive turns at ViridianCity (21,10) returned unparsed repr output. The only parsed turn (14287) pressed UP and its result was not recorded. Rule: on the first unparsed turn at this tile, send one press_buttons immediately, then re-read state. Do not wait for the parser to recover, and do not repeat the same direction without checking whether the position changed.
