# random_player.py — Jogador que escolhe aleatoriamente uma ação válida.
import random
from tictactoe import actions


def random_action(state, rng=None):
    """
    Retorna uma ação válida escolhida aleatoriamente.
"""
    valid = actions(state)
    if rng is not None:
        return rng.choice(valid)
    return random.choice(valid)
