# Revisão da Etapa 1 — Ficha técnica, funcionalidades e justificativa

**Revisor:** Yan · **Critério:** entregáveis da Etapa 1 do enunciado (1,0 ponto)

> Observação: este checklist foi montado a partir do enunciado e **conferido contra o código**
> do repositório. O texto escrito pela Yasmim deve ser comparado item a item com ele.

## Checklist do enunciado

- [ ] **Ficha técnica:** nome, objetivo principal e tecnologias legadas.
- [ ] **Mapeamento das funcionalidades atuais.**
- [ ] **Justificativa:** problemas preliminares + motivo da escolha.

## Fatos verificados no código (podem ser usados/conferidos na ficha)

**Ficha técnica**

* Projeto: *Trivia* (a.k.a. *Ugly Trivia*), repositório `jbrains/trivia`, de J. B. Rainsberger —
  *kata* de refatoração de código legado com a mesma implementação em dezenas de linguagens.
* Escopo escolhido pelo grupo: **`python3/trivia.py`** (um arquivo, ~165 linhas, uma classe `Game`).
* Tecnologias: Python 3, sem dependências, sem testes e sem tipagem no estado original;
  execução por `python3 trivia.py`.

**Funcionalidades atuais** (todas em `Game`):

1. Cadastro de jogadores (`add`, `is_playable`).
2. Rolagem do dado e movimentação em tabuleiro circular de 12 casas (`roll`).
3. Sorteio de pergunta por categoria: Pop, Science, Sports, Rock (`_ask_question`).
4. Resposta certa → ganha moeda (`was_correctly_answered`); errada → *penalty box* (`wrong_answer`).
5. Regra da *penalty box*: sai apenas com dado ímpar.
6. Fim de jogo ao atingir 6 moedas (`_did_player_win`).

**Problemas preliminares (confirmados no código original)**

| # | Problema | Onde |
|---|---|---|
| 1 | 10 `if` para descobrir a categoria (CC = 10) | `_current_category` |
| 2 | Lógica de movimento duplicada | `roll` (2 ocorrências) |
| 3 | Estado em listas paralelas `places`, `purses`, `in_penalty_box` | `__init__` |
| 4 | `in_penalty_box = [0]*6` mistura `int` e `bool` | `__init__` / `add` |
| 5 | Limite acidental: o **6º jogador** lança `IndexError` (suporta 5) | `add` |
| 6 | `_did_player_win` retorna o **oposto** do que o nome diz (`True` = ninguém ganhou) | `_did_player_win` |
| 7 | `wrong_answer` e `was_correctly_answered` retornam "não há vencedor", não um fato | idem |
| 8 | Regra de negócio e `print` misturados | `roll`, `was_correctly_answered` |
| 9 | Erro de digitação "corrent" **intencional** (mantido pelo autor para igualar a versão Java) | `was_correctly_answered` |
| 10 | Nenhum teste e nenhuma documentação no original | — |

> O item 9 é importante para o relatório: o "bug" foi mantido de propósito. O golden master
> da Camile preserva a grafia, e qualquer correção deve ser feita de forma explícita e justificada.

**Motivo da escolha (sugestão de argumento):** código curto o bastante para ser refatorado por 4
pessoas em paralelo, mas com *smells* clássicos reais (duplicação, números mágicos, nomes
enganosos, estado primitivo) e com uma referência de saída (`reference/result.txt`) que permite
provar que o comportamento não mudou.

## Pontos a conferir no texto da Yasmim

- [ ] Cita explicitamente que o escopo é só `python3/` (o repositório tem outras ~30 linguagens)?
- [ ] A justificativa menciona o limite de 5 jogadores e a inversão de `_did_player_win`?
- [ ] As funcionalidades estão descritas como comportamento do jogo, e não só como nomes de métodos?
