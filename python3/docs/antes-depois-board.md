# Antes vs. Depois: `Board` e `Category`

**Responsável:** Yan · **Etapa 3 (código + docs)** · **Módulo:** `python3/`

Este documento mostra a extração do **tabuleiro** e das **categorias** da classe `Game`
(código legado de J. B. Rainsberger, `python3/trivia.py`). O comportamento do jogo foi
preservado: os testes *golden master* da Camile (5 sementes + `reference/result.txt`)
continuam passando sem alteração.

---

## 1. Categoria da casa (`_current_category`)

### Antes (10 `if` encadeados, dentro de `Game`)

```python
@property
def _current_category(self):
    if self.places[self.current_player] == 0: return 'Pop'
    if self.places[self.current_player] == 4: return 'Pop'
    if self.places[self.current_player] == 8: return 'Pop'
    if self.places[self.current_player] == 1: return 'Science'
    if self.places[self.current_player] == 5: return 'Science'
    if self.places[self.current_player] == 9: return 'Science'
    if self.places[self.current_player] == 2: return 'Sports'
    if self.places[self.current_player] == 6: return 'Sports'
    if self.places[self.current_player] == 10: return 'Sports'
    return 'Rock'
```

### Depois (`category.py` + `board.py`)

```python
class Category(str, Enum):
    POP = "Pop"
    SCIENCE = "Science"
    SPORTS = "Sports"
    ROCK = "Rock"

class Board:
    SIZE = 12
    CATEGORY_CYCLE = (Category.POP, Category.SCIENCE, Category.SPORTS, Category.ROCK)

    def category_at(self, position):
        if not 0 <= position < self.SIZE:
            raise ValueError(...)
        return self.CATEGORY_CYCLE[position % len(self.CATEGORY_CYCLE)]
```

```python
# Game
@property
def _current_category(self):
    return self.board.category_at(self.places[self.current_player])
```

### Explicação técnica

| Problema no legado | Melhoria aplicada |
|---|---|
| A regra "a categoria repete a cada 4 casas" estava escondida em 10 comparações. | A regra virou **uma expressão**: `posição % 4`. |
| *Magic strings* (`'Pop'`, `'Rock'`) espalhadas; um erro de digitação passa despercebido. | `Category` (**Enum**): os valores ficam num único lugar e o IDE/`mypy` acusam nomes inválidos. |
| Regra do tabuleiro misturada com regra de jogo dentro de `Game` (baixa coesão). | `Board` concentra a geometria do tabuleiro; `Game` só pergunta "qual a categoria desta casa?". |
| Posição inválida caía silenciosamente em `'Rock'`. | `category_at` levanta `ValueError` para posição fora de 0–11. |

`Category` herda de `str` de propósito: `Category.POP == "Pop"` e o `QuestionDeck`
(que usa strings como chave) continua funcionando sem mudanças. O `__str__` devolve o
valor para que a saída impressa (`The category is Pop`) fique idêntica à original.

**Complexidade ciclomática (McCabe)** de `_current_category`, medida com `radon`:
**10 (B) → 1 (A)** no `Game`; o método novo `Board.category_at` tem **2 (A)**
(o `if` de validação).

---

## 2. Movimento no tabuleiro (lógica duplicada)

### Antes (copiada em dois lugares dentro de `roll`)

```python
# dentro do ramo "saiu da penalty box"
self.places[self.current_player] = self.places[self.current_player] + roll
if self.places[self.current_player] > 11:
    self.places[self.current_player] = self.places[self.current_player] - 12

# ... e a MESMA coisa no ramo "jogador normal"
self.places[self.current_player] = self.places[self.current_player] + roll
if self.places[self.current_player] > 11:
    self.places[self.current_player] = self.places[self.current_player] - 12
```

### Depois

```python
# Board
def move(self, position, roll):
    return (position + roll) % self.SIZE

# Game
def _move_current_player(self, roll):
    self.places[self.current_player] = self.board.move(
        self.places[self.current_player], roll
    )
```

### Explicação técnica

* **Duplicação removida** (*Extract Method* + *Move Method*, Fowler, 2018): a volta ao início do
  tabuleiro existe em um único ponto.
* Os números mágicos `11` e `12` viraram `Board.SIZE`; mudar o tamanho do tabuleiro deixa de
  exigir caçar literais no código.
* Para `roll` de 1 a 6 (o jogo usa 1 a 5), `(p + r) % 12` é **equivalente** a
  "somar e subtrair 12 se passar de 11". Isso é verificado por teste para todas as
  72 combinações (12 casas × 6 valores de dado).

---

## 3. Evidências de testes automatizados

| Arquivo | O que garante |
|---|---|
| `tests/test_board.py` | Equivalência com a lógica original em **todas** as 12 casas (usa uma cópia dos 10 `if` como oráculo); ciclo de 4 categorias; volta ao início; `ValueError` fora do tabuleiro; 72 combinações de movimento. |
| `tests/test_category.py` | Valores do Enum idênticos aos textos originais; impressão sem o prefixo `Category.`; compatibilidade com `str`. |
| `tests/test_golden_master.py` *(Camile)* | A saída completa de partidas inteiras é idêntica à gravada a partir do código original. É a rede de segurança que prova que a refatoração não mudou o comportamento. |

Resultado local: `116 passed` (`cd python3 && python -m pytest -v`).

---

## 4. Limitações conhecidas (fora do escopo desta etapa)

* `Game` ainda guarda `places`, `purses` e `in_penalty_box` em listas paralelas — é o alvo da
  classe `Player` (Yasmim).
* `Game.roll` ainda mistura regra e `print` — é o alvo da separação de saída (Ícaro).
* O limite de jogadores continua sendo uma consequência acidental de `[0] * 6`: adicionar o
  **6º** jogador lança `IndexError` (o jogo suporta no máximo 5). O `Board` não tem relação com
  isso; some quando `Player` substituir as listas.
