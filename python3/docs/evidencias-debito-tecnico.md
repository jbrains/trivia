# Evidências do diagnóstico técnico (Etapa 2)

**Responsável pela coleta:** Yan · **Alvo:** `python3/trivia.py` **original** (165 linhas, commit `ba89bdb`)
**Ambiente:** Windows / PowerShell, Python 3.12. Todos os comandos abaixo foram reexecutados
e os números conferem com os prints.

Para reproduzir: `cd python3; pip install mypy flake8`.

## 1. Tipagem estática — `mypy`

| Comando | Resultado | Print |
|---|---|---|
| `python -m mypy trivia.py` | `Success: no issues found` | `evidencias/02-mypy-padrao.jpeg` |
| `python -m mypy --strict trivia.py` | **23 erros** | `evidencias/01-mypy-strict.jpeg` |

**Leitura:** o modo padrão aprova porque o `mypy` ignora funções sem anotação; o modo `--strict` mostra o
real estado de tipagem. Todos os 23 erros são do tipo `no-untyped-def` / `no-untyped-call`: **nenhum
método tem type hints** (base do item "type hints" do plano de atualização).

## 2. Estilo — `flake8`

`python -m flake8 --statistics --count trivia.py` → **50 violações** (`evidencias/03-flake8.jpeg`):

| Código | Qtde | Significado | Relação com o diagnóstico |
|---|---:|---|---|
| E701 | 18 | várias instruções na mesma linha | os `if ...: return 'X'` de `_current_category` e `if ...: self.current_player = 0` |
| E501 | 12 | linha acima de 79 caracteres | prints e `if` longos |
| E502 | 10 | barra invertida redundante entre parênteses | continuações com `\` (substituíveis por f-strings) |
| E128 | 6 | continuação sub-indentada | idem |
| E127 | 2 | continuação super-indentada | idem |
| E303 | 1 | linhas em branco demais | — |
| E402 | 1 | `import` fora do topo do arquivo | `from random import randrange` na linha 146 |

## 3. Verificações manuais (comportamento)

| # | Hipótese | Comando | Resultado | Print |
|---|---|---|---|---|
| 1 | `_did_player_win` devolve o oposto do nome | `g.purses[0]=6; g._did_player_win()` | **`False`** com 6 moedas → o método responde "ainda NÃO ganhou" | `04-did-player-win-invertido.jpeg` |
| 2 | Grafia inconsistente na mensagem de acerto | `Select-String -Pattern "corrent\|correct!!!!" trivia.py` | linha 99: `correct!!!!`; linha 120: **`corrent`!!!!** | `05-typo-corrent.jpeg` |
| 3 | Limite real de jogadores | adicionar `P1`…`P6` | `IndexError` em `add`, linha 32 (`self.places[self.how_many_players] = 0`) ao cadastrar o **6º** | `06-sexto-jogador-indexerror.jpeg` |

**Notas importantes para o relatório**

* **Item 2 não é descuido, é parte do comportamento de referência.** O autor manteve o "corrent"
  de propósito para igualar a versão Java (commit "Introduced an intentional typo…"). A saída esperada
  em `reference/result.txt` e os arquivos `tests/golden/*.txt` contêm essa grafia. Corrigir o
  texto **faz o golden master falhar**; se o grupo decidir corrigir, os arquivos golden devem ser
  regenerados no mesmo commit, com justificativa.
* **Item 3 tem uma causa-raiz:** `add` usa `how_many_players` (já incrementado) como índice, então grava
  na posição `n` em vez de `n-1`. As listas `[0]*6` mascaram o erro até o 6º jogador.
* O método `is_playable` (código morto) não é chamado em lugar nenhum de `trivia.py`; só é definido.

## 4. Pendente

* Complexidade ciclomática (`radon cc`) e relatório consolidado de débito técnico — não incluídos neste arquivo.
