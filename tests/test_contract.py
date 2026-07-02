"""Contract tests for Self-Driving Car Sim."""
import pytest
import numpy as np
from environment import DrivingEnv
from agent import DQNAgent

def test_env_reset_returns_observation():
    env = DrivingEnv()
    obs = env.reset()
    assert isinstance(obs, np.ndarray)
    assert obs.ndim >= 1

def test_env_step_returns_tuple():
    env = DrivingEnv()
    env.reset()
    obs, reward, done = env.step(1)
    assert isinstance(obs, np.ndarray)
    assert isinstance(reward, (int, float))
    assert isinstance(done, bool)

def test_agent_select_action():
    agent = DQNAgent(state_size=5, action_size=3)
    state = np.zeros(5)
    action = agent.select_action(state, epsilon=0.0)
    assert 0 <= action <= 2
