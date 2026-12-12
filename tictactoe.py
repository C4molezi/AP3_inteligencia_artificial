'''Funções básicas de Minimax'''

WINNING_LINES = [
    (0, 1, 2),  # linha 0
    (3, 4, 5),  # linha 1
    (6, 7, 8),  # linha 2
    (0, 3, 6),  # coluna 0
    (1, 4, 7),  # coluna 1
    (2, 5, 8),  # coluna 2
    (0, 4, 8),  # diagonal principal
    (2, 4, 6),  # diagonal secundária
] # É a lista de estados terminais

EMPTY = ' '
MAX_PLAYER = 'X'
MIN_PLAYER = 'O'


def initial_state():
    """Retorna o estado inicial: tabuleiro vazio com X jogando primeiro."""
    board = tuple([EMPTY] * 9)
    return (board, MAX_PLAYER)


def board(state):
    """Retorna o tabuleiro do estado."""
    return state[0]


def current_player(state):
    """Retorna o jogador que deve jogar neste estado."""
    return state[1]


def actions(state):
    """
    Retorna a lista de ações válidas (índices 0–8 das posições vazias).
    """
    b = board(state)
    return [i for i in range(9) if b[i] == EMPTY]


def result(state, action):
    """
    Retorna o novo estado após executar a ação dada.
    Não modifica o estado original.
    """
    b = board(state)
    player = current_player(state)

    if b[action] != EMPTY:
        raise ValueError(f"Posição {action} já está ocupada.")

    new_board = list(b)
    new_board[action] = player
    next_player = MIN_PLAYER if player == MAX_PLAYER else MAX_PLAYER
    return (tuple(new_board), next_player)


def _winner(b):
    """Retorna o vencedor ('X' ou 'O') ou None se não houver."""
    for (i, j, k) in WINNING_LINES:
        if b[i] != EMPTY and b[i] == b[j] == b[k]:
            return b[i]
    return None


def terminal(state):
    """
    Retorna True se o estado for terminal:
    - algum jogador venceu, ou
    - não há posições vazias.
    """
    b = board(state)
    if _winner(b) is not None:
        return True
    return EMPTY not in b


def utility(state):
    """
    Retorna a utilidade de um estado terminal do ponto de vista de MAX (X):
      +1 → X venceu
       0 → empate
      -1 → O venceu
    Deve ser chamada apenas em estados terminais.
    """
    b = board(state)
    winner = _winner(b)
    if winner == MAX_PLAYER:
        return 1
    elif winner == MIN_PLAYER:
        return -1
    return 0


def print_board(state):
    """Exibe o tabuleiro no terminal de forma legível."""
    b = board(state)
    rows = [
        f" {b[0]} | {b[1]} | {b[2]} ",
        "-----------",
        f" {b[3]} | {b[4]} | {b[5]} ",
        "-----------",
        f" {b[6]} | {b[7]} | {b[8]} ",
    ]
    print("\n".join(rows))
    print()


def print_numbered_board():
    """Exibe o mapa de numeração das posições."""
    rows = [
        " 0 | 1 | 2 ",
        "-----------",
        " 3 | 4 | 5 ",
        "-----------",
        " 6 | 7 | 8 ",
    ]
    print("Numeração das posições:")
    print("\n".join(rows))
    print()
