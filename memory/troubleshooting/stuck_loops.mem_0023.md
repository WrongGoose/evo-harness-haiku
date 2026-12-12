# Break same-tile loops with a different direction

If coords are unchanged for 8+ consecutive steps (e.g., Route22 at [35,8] during steps 651-700), stop repeating the same move. Try a perpendicular or reverse move (up/down/right), then re-plan from the new tile. Do not spend a long turn re-deriving the map row by row; a short move that changes position is more useful than deliberation.
