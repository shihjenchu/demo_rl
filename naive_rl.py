"""
Naive Reinforcement Learning: Q-Learning in a Grid World

The agent (A) must learn to reach the goal (G) while avoiding the pit (X).

Grid:
+---+---+---+---+
| A |   |   | G |
+---+---+---+---+
|   | X |   |   |
+---+---+---+---+

Actions: 0=up, 1=right, 2=down, 3=left
"""

import random

# Environment setup
GRID_ROWS = 2
GRID_COLS = 4
START = (0, 0)
GOAL = (0, 3)
PIT = (1, 1)

# Hyperparameters
ALPHA = 0.1       # Learning rate
GAMMA = 0.9       # Discount factor
EPSILON = 0.2     # Exploration rate
EPISODES = 500

# Actions
ACTIONS = [0, 1, 2, 3]  # up, right, down, left
ACTION_NAMES = ['UP', 'RIGHT', 'DOWN', 'LEFT']


def get_next_state(state, action):
    """Apply action and return new state (with boundary checking)."""
    row, col = state
    if action == 0:    # up
        row = max(0, row - 1)
    elif action == 1:  # right
        col = min(GRID_COLS - 1, col + 1)
    elif action == 2:  # down
        row = min(GRID_ROWS - 1, row + 1)
    elif action == 3:  # left
        col = max(0, col - 1)
    return (row, col)


def get_reward(state):
    """Return reward for reaching a state."""
    if state == GOAL:
        return 10
    elif state == PIT:
        return -10
    else:
        return -1  # Small penalty for each step


def is_terminal(state):
    """Check if state is terminal (goal or pit)."""
    return state == GOAL or state == PIT


def choose_action(q_table, state, epsilon):
    """Epsilon-greedy action selection."""
    if random.random() < epsilon:
        return random.choice(ACTIONS)  # Explore
    else:
        q_values = q_table[state]
        return q_values.index(max(q_values))  # Exploit


def train():
    """Train the agent using Q-learning."""
    # Initialize Q-table with zeros
    q_table = {}
    for r in range(GRID_ROWS):
        for c in range(GRID_COLS):
            q_table[(r, c)] = [0.0] * len(ACTIONS)

    rewards_per_episode = []

    for episode in range(EPISODES):
        state = START
        total_reward = 0

        while not is_terminal(state):
            # Choose action
            action = choose_action(q_table, state, EPSILON)

            # Take action
            next_state = get_next_state(state, action)
            reward = get_reward(next_state)
            total_reward += reward

            # Q-learning update
            # Q(s,a) = Q(s,a) + α * [r + γ * max(Q(s',a')) - Q(s,a)]
            best_next_q = max(q_table[next_state])
            q_table[state][action] += ALPHA * (
                reward + GAMMA * best_next_q - q_table[state][action]
            )

            state = next_state

        rewards_per_episode.append(total_reward)

        if (episode + 1) % 100 == 0:
            avg_reward = sum(rewards_per_episode[-100:]) / 100
            print(f"Episode {episode + 1}: Avg Reward (last 100) = {avg_reward:.2f}")

    return q_table, rewards_per_episode


def print_policy(q_table):
    """Print the learned policy."""
    print("\nLearned Policy:")
    print("+" + "-----+" * GRID_COLS)
    for r in range(GRID_ROWS):
        row_str = "|"
        for c in range(GRID_COLS):
            state = (r, c)
            if state == GOAL:
                row_str += "  G  |"
            elif state == PIT:
                row_str += "  X  |"
            else:
                q_values = q_table[state]
                best_action = q_values.index(max(q_values))
                symbols = ['^', '>', 'v', '<']
                row_str += f"  {symbols[best_action]}  |"
        print(row_str)
        print("+" + "-----+" * GRID_COLS)


def demonstrate_learned_behavior(q_table):
    """Show the agent following the learned policy."""
    print("\nDemonstration (following learned policy):")
    state = START
    path = [state]

    while not is_terminal(state) and len(path) < 20:
        q_values = q_table[state]
        action = q_values.index(max(q_values))
        state = get_next_state(state, action)
        path.append(state)

    print(f"Path: {' -> '.join(str(s) for s in path)}")
    if state == GOAL:
        print("Success! Agent reached the goal.")
    elif state == PIT:
        print("Failed! Agent fell into the pit.")


if __name__ == "__main__":
    print("=" * 50)
    print("Naive Q-Learning: Grid World Example")
    print("=" * 50)
    print(f"\nTraining for {EPISODES} episodes...")
    print(f"Learning rate (α): {ALPHA}")
    print(f"Discount factor (γ): {GAMMA}")
    print(f"Exploration rate (ε): {EPSILON}\n")

    q_table, rewards = train()

    print_policy(q_table)
    demonstrate_learned_behavior(q_table)

    print("\nQ-values for start state (0,0):")
    for i, action in enumerate(ACTION_NAMES):
        print(f"  {action}: {q_table[START][i]:.3f}")
