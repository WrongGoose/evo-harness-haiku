# Map-parsing loop breaker

If more than 5 consecutive turns are spent reasoning about map rows without a coordinate change, stop analysis. Issue one press_buttons action in the most promising direction and re-evaluate from the new coordinates. Prefer short empirical probes over full-grid reconstruction.
