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
- **Algorithm selection** - Choose between TD Q-Learning or Monte Carlo Q-Learning
- **Visual update indicators** - See when Q-values are updated:
  - TD: Yellow pulse on cells after each step (online learning)
  - MC: Yellow pulse on all visited cells at episode end (batch learning)
- Adjustable hyperparameters (α, γ, ε, episodes)
- Training controls (train, pause, step, demo, reset)
- **Setup Mode** - Click cells to customize start, goal, and pit positions
- Reward history chart and training statistics

## Q-Learning Algorithms

The project implements two reinforcement learning algorithms that users can select:

### 1. TD Q-Learning (Temporal Difference) - Default
- **Update timing:** After each step (online learning)
- **Update rule:** Q(s,a) ← Q(s,a) + α[r + γ·max(Q(s',a')) - Q(s,a)]
- **Visual indicator:** Yellow pulse on cell after each step
- **Characteristics:**
  - Uses bootstrapping (estimates future value using current Q-table)
  - Faster learning, lower variance
  - Biased estimates

### 2. Monte Carlo Q-Learning
- **Update timing:** At end of complete episode (batch learning)
- **Update rule:** Q(s,a) ← Q(s,a) + α[G - Q(s,a)], where G is the actual return
- **Visual indicator:** Yellow pulse on all visited cells simultaneously at episode end
- **Characteristics:**
  - Uses actual cumulative returns (no bootstrapping)
  - Unbiased estimates, higher variance
  - Requires complete episodes

**Common elements:**
- **State space:** Grid cells, represented as string keys "row,col"
- **Action space:** 4 actions (up=0, right=1, down=2, left=3)
- **Rewards:** Goal=+10, Pit=-10, each step=-1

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
