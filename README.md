# Tetris Autoplayer (Heuristic-Based AI)

This project implements a heuristic-based AI player for a Tetris game engine.
The core game logic and UI were provided as part of a university coursework
assignment, while the AI player logic was fully designed and implemented by me.

## Overview

The goal of the project was to outperform a baseline random player by evaluating
board states and selecting optimal placements for each falling piece.

The AI simulates all feasible placements of the current (and next) tetromino and
chooses the action sequence that maximizes a custom evaluation function.

## AI Strategy

The player evaluates board states using a weighted heuristic function, including:

- Number of holes
- Column height roughness
- Maximum stack height
- Line clears (with special handling for Tetrises)
- Wells and uneven structures

To improve decision quality, the agent performs a one-step lookahead by evaluating
the impact of both the current and the next piece before selecting a move.

## Implementation

- Language: Python
- Core logic: `player.py`
- The AI operates by cloning the board state and simulating rotations and placements
  for each candidate move.
- The best move sequence is selected based on the combined heuristic score.

## Running the Game

```bash
python visual-pygame.py
