from tictactoe import actions, result, terminal, utility, current_player
from tictactoe import MAX_PLAYER, MIN_PLAYER


def minimax(state):
    """
    Retorna (ação_ótima, valor_minimax, estados_expandidos).
    Determina a melhor jogada para o jogador atual.
    """
    counter = [0]  # contador mutável passado às funções auxiliares

    player = current_player(state)

    best_action = None

    if player == MAX_PLAYER:
        best_value = float('-inf')
        
        for action in actions(state):
            v = _min_value(result(state, action), counter)
            if best_value > v:
                best_value = v
                best_action = action

    elif player == MIN_PLAYER:
        best_value = float('inf')
        for action in actions(state):
            v = _max_value(result(state, action), counter)
            if best_value > v:
                best_value = v
                best_action = action

    return best_action, best_value, counter[0]


'''Perceba como a recursividade mútua ocorre devido ao fato de que ambos os jogadores
 passam as suas vezes depois de jogar'''

def _max_value(state, counter):
    """Retorna o valor máximo alcançável a partir deste estado."""
    if terminal(state):
        return utility(state)

    counter[0] += 1  # estado expandido: seus sucessores serão gerados
    value = float('-inf')
    for action in actions(state):
        value = max(value, _min_value(result(state, action), counter))
    return value


def _min_value(state, counter):
    """Retorna o valor mínimo alcançável a partir deste estado."""
    if terminal(state):
        return utility(state)

    counter[0] += 1
    value = float('inf')
    for action in actions(state):
        value = min(value, _max_value(result(state, action), counter))
    return value
