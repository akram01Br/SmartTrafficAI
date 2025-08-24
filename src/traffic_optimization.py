"""
تحسين إشارات المرور باستخدام تعلم معزز بسيط (Q-learning)
"""

import numpy as np

class TrafficSignalAgent:
    def __init__(self, n_states=10, n_actions=3, alpha=0.1, gamma=0.9, epsilon=0.1):
        self.q_table = np.zeros((n_states, n_actions))
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def choose_action(self, state):
        if np.random.rand() < self.epsilon:
            return np.random.randint(self.q_table.shape[1])
        return np.argmax(self.q_table[state])

    def update(self, state, action, reward, next_state):
        best_next = np.max(self.q_table[next_state])
        self.q_table[state, action] += self.alpha * (reward + self.gamma * best_next - self.q_table[state, action])
