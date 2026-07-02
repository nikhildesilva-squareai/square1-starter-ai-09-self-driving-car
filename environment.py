"""2D driving environment for reinforcement learning."""

from typing import Tuple
import numpy as np


class DrivingEnv:
    """A simple 2D driving environment."""

    def __init__(self, track_width: int = 100, track_length: int = 500):
        """Initialise the driving environment.

        Args:
            track_width: Width of the road in pixels.
            track_length: Length of the track.
        """
        raise NotImplementedError("TODO: implement DrivingEnv.__init__")

    def reset(self) -> np.ndarray:
        """Reset the environment and return initial observation.

        Returns:
            Observation array (e.g., sensor readings).
        """
        raise NotImplementedError("TODO: implement reset")

    def step(self, action: int) -> Tuple[np.ndarray, float, bool]:
        """Take an action and return (observation, reward, done).

        Args:
            action: Discrete action (e.g., 0=left, 1=straight, 2=right).

        Returns:
            (observation, reward, done) tuple.
        """
        raise NotImplementedError("TODO: implement step")
