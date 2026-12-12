import random
import sys

from tictactoe import (
    initial_state, actions, result, terminal, utility,
    print_board, print_numbered_board, current_player,
    MAX_PLAYER, MIN_PLAYER
)
from minimax import minimax
from alphabeta import alphabeta
from random_player import random_action


def _make_state(board_list, player):
    """Cria um estado a partir de uma lista de 9 strings e do jogador atual."""
    return (tuple(board_list), player)

def play_human_vs_minimax():
    print("\n" + "=" * 50)
    print("   HUMANO vs. MINIMAX")
    print("=" * 50)
    print_numbered_board()

    while True:
        choice = input("Você quer jogar com X (MAX) ou O (MIN)? [X/O]: ").strip().upper()
        if choice in ('X', 'O'):
            human = choice
            break
        print("Entrada inválida. Digite X ou O.")

    agent = MIN_PLAYER if human == MAX_PLAYER else MAX_PLAYER
    algo = alphabeta  # usa alfa-beta para o agente (mais eficiente)

    print(f"\nVocê é {human}. O agente Minimax é {agent}.")
    print("As posições são numeradas de 0 a 8 (veja o mapa acima).\n")

    state = initial_state()

    while not terminal(state):
        print_board(state)
        player = current_player(state)

        if player == human:
            valid = actions(state)
            print(f"Posições disponíveis: {', '.join(map(str, valid))}")
            while True:
                try:
                    move = int(input("Sua jogada: "))
                    if move in valid:
                        break
                    print(f"Posição inválida. Escolha entre: {valid}")
                except ValueError:
                    print("Digite um número inteiro.")
            state = result(state, move)
        else:
            print(f"Agente ({agent}) está pensando...")
            action, value, expanded = algo(state)
            print(f"  → Jogada: posição {action} | Valor Minimax: {value} | Estados expandidos: {expanded}")
            state = result(state, action)

    print_board(state)
    u = utility(state)
    if u == 1:
        print("X (MAX) venceu!")
    elif u == -1:
        print("O (MIN) venceu!")
    else:
        print("Empate!")

    winner = MAX_PLAYER if u == 1 else (MIN_PLAYER if u == -1 else None)
    if winner == human:
        print("Parabéns, você ganhou! 🎉")
    elif winner == agent:
        print("O agente Minimax venceu. Tente de novo!")
    else:
        print("Foi um empate!")

def run_comparison():
    print("\n" + "=" * 60)
    print("   PARTE 2 — Comparação Minimax x Alfa-beta")
    print("=" * 60)

    # Estado 1: tabuleiro vazio (X joga)
    s1 = initial_state()

    # Estado 2: meio do jogo — X tem vantagem
    s2 = _make_state(
        ['X', 'O', ' ',
         ' ', 'X', ' ',
         ' ', ' ', 'O'],
        MAX_PLAYER   # vez de X
    )

    # Estado 3: quase fim — X precisa bloquear ou vencer
    s3 = _make_state(
        ['X', 'O', 'X',
         'O', 'O', ' ',
         'X', ' ', ' '],
        MAX_PLAYER   # vez de X
    )

    states = [
        ("1 — Tabuleiro vazio", s1),
        ("2 — Meio do jogo (X joga)", s2),
        ("3 — Final iminente (X joga)", s3),
    ]

    header = f"{'Estado':<28} {'Algoritmo':<12} {'Valor':>6}  {'Jogada':>7}  {'Expandidos':>11}"
    print(header)
    print("-" * len(header))

    for name, state in states:
        for algo_name, algo in [("Minimax", minimax), ("Alfa-beta", alphabeta)]:
            action, value, expanded = algo(state)
            print(f"{name:<28} {algo_name:<12} {value:>6}  {str(action):>7}  {expanded:>11}")
        # separador visual entre estados
        print("-" * len(header))

    print()
    print("Observação: Alfa-beta produz a mesma jogada e valor que Minimax,")
    print("mas expande menos estados.")

def _play_one_game(max_agent, min_agent, rng):
    """
    Joga uma partida completa.
    max_agent e min_agent são funções (state, rng?) → action.
    Retorna 1 (X venceu), -1 (O venceu) ou 0 (empate).
    """
    state = initial_state()
    while not terminal(state):
        player = current_player(state)
        if player == MAX_PLAYER:
            action = max_agent(state, rng)
        else:
            action = min_agent(state, rng)
        state = result(state, action)
    return utility(state)


def _minimax_move(state, rng=None):
    """Wrapper do Minimax compatível com a assinatura (state, rng)."""
    action, _, _ = alphabeta(state)
    return action


def run_random_experiments(n_games=100, seed=42):
    print("\n" + "=" * 60)
    print("   PARTE 3 — Minimax x Jogador Aleatório")
    print(f"   {n_games} partidas por cenário | semente = {seed}")
    print("=" * 60)

    rng = random.Random(seed)

    results = {
        "Minimax (X) vs Aleatório (O)": {MAX_PLAYER: 0, MIN_PLAYER: 0, 'draw': 0},
        "Aleatório (X) vs Minimax (O)": {MAX_PLAYER: 0, MIN_PLAYER: 0, 'draw': 0},
    }

    # Cenário 1: Minimax como MAX, Aleatório como MIN
    label1 = "Minimax (X) vs Aleatório (O)"
    for _ in range(n_games):
        u = _play_one_game(
            max_agent=_minimax_move,
            min_agent=random_action,
            rng=rng
        )
        if u == 1:
            results[label1][MAX_PLAYER] += 1
        elif u == -1:
            results[label1][MIN_PLAYER] += 1
        else:
            results[label1]['draw'] += 1

    # Cenário 2: Aleatório como MAX, Minimax como MIN
    label2 = "Aleatório (X) vs Minimax (O)"
    for _ in range(n_games):
        u = _play_one_game(
            max_agent=random_action,
            min_agent=_minimax_move,
            rng=rng
        )
        if u == 1:
            results[label2][MAX_PLAYER] += 1
        elif u == -1:
            results[label2][MIN_PLAYER] += 1
        else:
            results[label2]['draw'] += 1

    # Exibição da tabela
    print(f"\n{'Cenário':<38} {'MAX (X)':>8} {'Empates':>8} {'MIN (O)':>8}")
    print("-" * 66)
    for label, res in results.items():
        print(f"{label:<38} {res[MAX_PLAYER]:>8} {res['draw']:>8} {res[MIN_PLAYER]:>8}")

    print()
    print("Conclusão:")
    print("  • Quando Minimax joga como X (MAX), ele nunca perde e vence")
    print("    a esmagadora maioria das partidas contra o jogador aleatório.")
    print("  • Quando Minimax joga como O (MIN), impede todas as vitórias")
    print("    do jogador aleatório: resultado é empate ou vitória do Minimax.")
    print("  • Isso confirma que o agente Minimax joga de forma ótima.")

def main():
    menu = """
╔══════════════════════════════════╗
║    Jogo da Velha — Minimax       ║
║    G. A. Camolezi — UFSMCS :)    ║
╠══════════════════════════════════╣
║  1. Humano vs. Minimax           ║
║  2. Comparar Minimax x Alfa-beta ║
║  3. Minimax x Jogador Aleatório  ║
║  4. Sair                         ║
╚══════════════════════════════════╝
"""
    while True:
        print(menu)
        choice = input("Escolha uma opção [1-4]: ").strip()
        if choice == '1':
            play_human_vs_minimax()
        elif choice == '2':
            run_comparison()
        elif choice == '3':
            try:
                n = int(input("Número de partidas por cenário [padrão 100]: ").strip() or "100")
            except ValueError:
                n = 100
            run_random_experiments(n_games=n, seed=42)
        elif choice == '4':
            print("Saindo. Até logo!")
            sys.exit(0)
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
