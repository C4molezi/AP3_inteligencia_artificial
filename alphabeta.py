from tictactoe import actions, result, terminal, utility, current_player
from tictactoe import MAX_PLAYER, MIN_PLAYER


def alphabeta(state):
    """
    Retorna (ação_ótima, valor_minimax, estados_expandidos).
    Idêntico ao minimax(), mas usa poda alfa-beta internamente.
    """
    counter = [0]

    player = current_player(state)
    alpha = float('-inf')
    beta = float('inf')

    best_action = None
    
    if player == MAX_PLAYER:
        best_value = float('-inf')
        for action in actions(state):
            v = _min_value(result(state, action), alpha, beta, counter)
            if v > best_value:
                best_value = v
                best_action = action
            alpha = max(alpha, best_value)

    elif player == MIN_PLAYER:
        best_value = float('inf')
        for action in actions(state):
            v = _max_value(result(state, action), alpha, beta, counter)
            if v < best_value:
                best_value = v
                best_action = action
            beta = min(beta, best_value)

    return best_action, best_value, counter[0]


def _max_value(state, alpha, beta, counter):
    """Retorna o valor máximo com poda alfa-beta."""
    if terminal(state):
        return utility(state)

    counter[0] += 1
    value = float('-inf')
    for action in actions(state):
        value = max(value, _min_value(result(state, action), alpha, beta, counter))
        if value >= beta:
            return value  # poda β
        alpha = max(alpha, value)
    return value


def _min_value(state, alpha, beta, counter):
    """Retorna o valor mínimo com poda alfa-beta."""
    if terminal(state):
        return utility(state)

    counter[0] += 1
    value = float('inf')
    for action in actions(state):
        value = min(value, _max_value(result(state, action), alpha, beta, counter))
        if value <= alpha:
            return value  # poda α
        beta = min(beta, value)
    return value
