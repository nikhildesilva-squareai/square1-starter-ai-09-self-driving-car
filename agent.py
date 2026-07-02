"""Reinforcement learning agent for the driving simulator."""

import numpy as np


class DQNAgent:
    """Deep Q-Network agent for learning to drive."""

    def __init__(self, state_size: int, action_size: int, learning_rate: float = 0.001):
        """Initialise the DQN agent.

        Args:
            state_size: Dimension of state/observation space.
            action_size: Number of discrete actions.
            learning_rate: Learning rate for the neural network.
        """
        raise NotImplementedError("TODO: implement DQNAgent.__init__")

    def select_action(self, state: np.ndarray, epsilon: float = 0.1) -> int:
        """Select an action using epsilon-greedy policy.

        Args:
            state: Current observation.
            epsilon: Exploration rate.

        Returns:
            Selected action index.
        """
        raise NotImplementedError("TODO: implement select_action")

    def train(self, state, action, reward, next_state, done) -> float:
        """Train on a single transition.

        Args:
            state: Current state.
            action: Action taken.
            reward: Reward received.
            next_state: Next state.
            done: Whether episode ended.

        Returns:
            Training loss.
        """
        raise NotImplementedError("TODO: implement train")
