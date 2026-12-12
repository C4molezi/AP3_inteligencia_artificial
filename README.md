# Atividade Prática 3 — Jogo da Velha com Minimax

**Disciplina:** Algoritmos e Teoria dos Grafos (Prof. Guilherme Schardong)  
**Aluno:** Gabriel Augusto Camolezi
**Matrícula:** 202513215  
**UFSM — Campus Cachoeira do Sul**

---

## Como Executar

```bash
python main.py
```

Dependências: apenas a biblioteca padrão do Python 3. Nenhuma instalação extra necessária.

O menu principal oferece três modos:
1. **Humano vs. Minimax** — partida interativa no terminal
2. **Comparação Minimax × Alfa-beta** — executa os 3 estados de teste e exibe a tabela
3. **Minimax × Jogador Aleatório** — executa 100 partidas por cenário

---

## Organização do Código

| Arquivo | Responsabilidade |
|---|---|
| `tictactoe.py` | Representação do jogo: estado, ações, transição, terminal, utilidade |
| `minimax.py` | Algoritmo Minimax com contagem de estados expandidos |
| `alphabeta.py` | Minimax com poda alfa-beta |
| `random_player.py` | Jogador que escolhe ação aleatoriamente |
| `main.py` | Interface em terminal e execução dos experimentos |

### Representação do Estado

O tabuleiro é representado por uma **tupla de 9 strings**, lida da esquerda para a direita, de cima para baixo:

```
índice:  0 | 1 | 2
         ---------
         3 | 4 | 5
         ---------
         6 | 7 | 8
```

O estado completo é o par `(tabuleiro, jogador_atual)`, onde `jogador_atual` é `'X'` (MAX) ou `'O'` (MIN).

---

## Parte 2 — Comparação Minimax × Alfa-beta

Três estados foram testados:

- **Estado 1:** tabuleiro completamente vazio (X joga primeiro)
- **Estado 2:** meio do jogo — X com diagonal vantajosa
- **Estado 3:** final iminente — X precisa reagir

| Estado | Algoritmo | Valor | Jogada | Expandidos |
|---|---|---:|---:|---:|
| 1 — Tabuleiro vazio | Minimax | 0 | 0 | 294 777 |
| 1 — Tabuleiro vazio | Alfa-beta | 0 | 0 | 10 966 |
| 2 — Meio do jogo (X) | Minimax | 1 | 3 | 135 |
| 2 — Meio do jogo (X) | Alfa-beta | 1 | 3 | 55 |
| 3 — Final iminente (X) | Minimax | −1 | 5 | 5 |
| 3 — Final iminente (X) | Alfa-beta | −1 | 5 | 4 |

**Observações:**

- Alfa-beta produz exatamente a **mesma jogada e o mesmo valor** que o Minimax completo em todos os casos.
- No Estado 1 (tabuleiro vazio, espaço de busca máximo), Alfa-beta expandiu apenas **10 966 estados** contra **294 777** do Minimax — uma **redução de 96,3%**.
- Nos estados mais avançados, onde há menos ramificações, a diferença é menor, mas ainda presente.

---

## Parte 3 — Minimax × Jogador Aleatório

100 partidas por cenário, semente aleatória fixa = 42.

| MAX | MIN | Vitórias MAX (X) | Empates | Vitórias MIN (O) |
|---|---|---:|---:|---:|
| **Minimax** | Aleatório | **98** | 2 | 0 |
| Aleatório | **Minimax** | 0 | 22 | **78** |

**Conclusão:**

- Quando Minimax joga como **X (MAX)**, vence 98 das 100 partidas e nunca perde — os 2 empates ocorrem porque o jogo da velha com jogadas ótimas de ambos os lados termina sempre em empate, e o aleatório eventualmente "empata por acidente".
- Quando Minimax joga como **O (MIN)**, o jogador aleatório não vence nenhuma partida — o Minimax impede qualquer vitória adversária, acumulando 78 vitórias e 22 empates.
- Estes resultados confirmam que o agente Minimax joga de forma **ótima**: nunca perde, independentemente do jogador adversário.
- A poda alfa-beta foi utilizada no agente durante os experimentos por ser funcionalmente equivalente ao Minimax completo e mais eficiente.
