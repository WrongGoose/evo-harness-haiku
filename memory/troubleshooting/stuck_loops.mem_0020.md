# Route22 stall at [35,9], steps 351-400

Route22 stalls: at [35,9] (steps 351-400) and at [35,7] (steps 451-500+). Both were no-progress loops where the agent re-described the same position and retried failed actions. Active goal: reach the north gate near (8,5) by moving west along Route22. Break a stall by moving one tile at a time in a chosen direction, verifying coords after each move, instead of re-analyzing the map.
