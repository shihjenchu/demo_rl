# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Q-Learning demonstration project implementing a simple grid world reinforcement learning environment. The agent learns to navigate a 2x4 grid from a start position to a goal while avoiding a pit.

## Running the Code

Open `index.html` in a browser (no server required - pure client-side JavaScript).

## Architecture

This project implements Q-Learning with an interactive browser visualization:

**index.html** - Interactive browser visualization
- Real-time visualization of agent learning
- Adjustable hyperparameters (α, γ, ε, episodes)
- Training controls (train, pause, step, demo, reset)
- **Setup Mode** - Click cells to customize start, goal, and pit positions
- Reward history chart and training statistics

## Q-Learning Algorithm

The implementation uses the following logic:
- **State space:** 8 cells in a 2x4 grid, represented as string keys "row,col"
- **Action space:** 4 actions (up=0, right=1, down=2, left=3)
- **Rewards:** Goal=+10, Pit=-10, each step=-1
- **Update rule:** Q(s,a) ← Q(s,a) + α[r + γ·max(Q(s',a')) - Q(s,a)]

Default hyperparameters: α=0.1, γ=0.9, ε=0.2, episodes=500

## Development Practices

### Git Workflow
- **ALWAYS create a new branch before making any changes**
- Use descriptive branch names (e.g., `feature/new-algorithm`, `fix/reward-calculation`)
- Never make changes directly on the master branch

### Coding Style Conventions

**JavaScript:**
- camelCase for functions and variables (e.g., `getNextState`, `totalReward`)
- UPPER_CASE for constants (e.g., `GRID_ROWS`, `ACTIONS`)
- Use `const` for values that don't change, `let` for variables
- 4-space indentation
- Prefer template literals for string interpolation
- Use string keys like `"row,col"` for Q-table state representation

### Testing
- Open the HTML file in a browser and verify the visualization works correctly
- Test hyperparameter edge cases (ε=0 for pure exploitation, ε=1 for pure exploration)
- Verify training converges (agent should reach goal consistently)

### Commits
- Use descriptive commit messages explaining what changed and why
- Keep algorithm changes and UI changes in separate commits when possible
- Test the implementation in a browser before committing algorithm modifications
