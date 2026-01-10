# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Q-Learning demonstration project implementing a simple grid world reinforcement learning environment. The agent learns to navigate a 2x4 grid from a start position to a goal while avoiding a pit.

## Running the Code

**Python CLI version:**
```bash
python naive_rl.py
```

**Web visualization:**
Open `index.html` in a browser (no server required - pure client-side JavaScript).

## Architecture

The project has two independent implementations of the same Q-Learning algorithm:

1. **naive_rl.py** - Command-line Python implementation
   - Trains for 500 episodes by default
   - Outputs learned policy as ASCII art
   - Demonstrates the learned behavior with a path trace

2. **index.html** - Interactive browser visualization
   - Real-time visualization of agent learning
   - Adjustable hyperparameters (α, γ, ε, episodes)
   - Training controls (train, pause, step, demo, reset)
   - Reward history chart and training statistics

## Q-Learning Algorithm

Both implementations use identical logic:
- **State space:** 8 cells in a 2x4 grid, represented as (row, col) tuples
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

**Python:**
- Follow PEP 8 style guidelines
- 4-space indentation
- snake_case for functions and variables (e.g., `get_next_state`, `total_reward`)
- UPPER_CASE for constants (e.g., `GRID_ROWS`, `EPSILON`, `ACTIONS`)
- Use docstrings for functions describing their purpose
- Maximum line length of 100 characters

**JavaScript:**
- camelCase for functions and variables (e.g., `getNextState`, `totalReward`)
- UPPER_CASE for constants (e.g., `GRID_ROWS`, `ACTIONS`)
- Use `const` for values that don't change, `let` for variables
- 4-space indentation to match Python style
- Prefer template literals for string interpolation

**General:**
- Keep Python and JavaScript implementations in sync when modifying the Q-learning algorithm
- The grid layout (GRID_ROWS, GRID_COLS, START, GOAL, PIT) is duplicated in both files - changes must be mirrored
- Python uses tuple keys like `(row, col)` for Q-table; JavaScript uses string keys like `"row,col"`

### Testing
- Run the Python script manually to verify training converges (agent should reach goal consistently)
- Open the HTML file in a browser and verify the visualization works correctly
- Test hyperparameter edge cases (ε=0 for pure exploitation, ε=1 for pure exploration)

### Commits
- Use descriptive commit messages explaining what changed and why
- Keep algorithm changes and UI changes in separate commits when possible
- Test both implementations before committing algorithm modifications
