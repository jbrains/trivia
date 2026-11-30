# Fundamentação Teórica

**Responsável:** Yan · **Etapa 4 (relatório)** · Texto-base para o capítulo do artigo (formatação ABNT final: Yasmim).

## 1 Software legado e evolução

Sistemas de software que permanecem em uso precisam ser continuamente modificados, caso contrário se tornam progressivamente menos úteis. Essa observação está na base das leis de evolução de software de Lehman (1980), em especial a da *mudança contínua* e a do *aumento da complexidade*: sem trabalho explícito para reduzi-la, a complexidade cresce a cada alteração. Feathers (2004) define código legado de forma pragmática, como código sem testes, pois sem eles não é possível alterar o sistema com a certeza de que o comportamento foi preservado.

O projeto *Trivia*, de Rainsberger, enquadra-se nessa definição: é um *kata* de refatoração que oferece o mesmo programa, propositalmente mal estruturado e sem testes, em dezenas de linguagens.

## 2 Débito técnico e manutenibilidade

A metáfora do débito técnico foi proposta por Cunningham (1992): decisões de projeto que aceleram a entrega no curto prazo geram "juros" na forma de esforço adicional de manutenção futura. A norma ISO/IEC 25010 (2011) trata a **manutenibilidade** como característica de qualidade do produto, decomposta em modularidade, reusabilidade, analisabilidade, modificabilidade e testabilidade, subcaracterísticas diretamente afetadas por duplicação, acoplamento e funções complexas.

## 3 Maus cheiros de código (*code smells*)

Fowler (2018) cataloga sintomas de projeto que sugerem refatoração. Os presentes no *Trivia* e tratados neste trabalho:

* **Código duplicado**: a regra de volta ao início do tabuleiro aparece duas vezes em `roll`.
* **Números e *strings* mágicas**: `11`, `12`, `'Pop'`, `'Rock'` espalhados pelo código.
* **Instruções condicionais repetidas** (*Repeated Switches*): dez comparações para mapear posição em categoria.
* **Obsessão por primitivos**: categoria como texto e jogador como índices em listas paralelas.
* **Nomes enganosos**: `_did_player_win` devolve o oposto do que o nome afirma.

## 4 Refatoração

Refatorar é alterar a estrutura interna do software, tornando-o mais fácil de compreender e modificar, **sem alterar seu comportamento observável** (FOWLER, 2018). As técnicas aplicadas na extração de `Board` e `Category` foram:

* *Extract Method*: isolar `_move_current_player`;
* *Move Method*: levar a regra de movimento e de categoria para `Board`;
* *Replace Conditional with Lookup/Arithmetic*: substituir dez `if` por `posição % 4`;
* *Replace Magic Literal with Constant/Enum*: `Board.SIZE` e `Category`.

## 5 Testes de caracterização e *golden master*

Para refatorar código sem testes, Feathers (2004) propõe **testes de caracterização**: registrar o que o sistema *efetivamente* faz, e não o que deveria fazer. A variante *golden master* grava a saída completa de execuções do código original e a compara byte a byte após cada mudança. Como o *Trivia* é determinístico quando dado e respostas são controlados, a mesma partida pode ser reproduzida, o que viabiliza a técnica. Isso também preserva "defeitos" intencionais do original, como a grafia *corrent*.

## 6 Complexidade ciclomática

Proposta por McCabe (1976), mede o número de caminhos linearmente independentes de um trecho de código; na prática, 1 mais o número de pontos de decisão. Valores altos indicam código difícil de testar e de compreender. No *Trivia*, `_current_category` tinha complexidade 10 (faixa B pela escala do `radon`) e passou a 1 após a extração, sendo a decisão substituída por aritmética modular.

## 7 Acoplamento, coesão e modularização

Stevens, Myers e Constantine (1974) estabelecem que bons projetos têm **alta coesão** dentro dos módulos e **baixo acoplamento** entre eles. Parnas (1972) complementa: módulos devem ser definidos para **esconder decisões de projeto que podem mudar**. Em `Game`, a geometria do tabuleiro (tamanho, ciclo de categorias) é uma decisão passível de mudança; ao encapsulá-la em `Board`, `Game` deixa de conhecê-la, e a alteração fica restrita a uma classe.

## 8 Enumerações como tipos de domínio

Enumerações (`enum`, PYTHON SOFTWARE FOUNDATION, 2024) representam conjuntos fechados de valores nomeados. Em vez de textos soltos, `Category` oferece valores únicos, comparáveis por identidade e verificáveis por ferramentas estáticas, reduzindo erros de digitação. Herdar de `str` permite manter compatibilidade com o código existente durante a migração.

## Referências

CUNNINGHAM, Ward. The WyCash portfolio management system. In: OOPSLA '92 – EXPERIENCE REPORT, 1992, Vancouver. **Anais** [...]. New York: ACM, 1992.

FEATHERS, Michael C. **Working effectively with legacy code**. Upper Saddle River: Prentice Hall, 2004.

FOWLER, Martin. **Refactoring**: improving the design of existing code. 2. ed. Boston: Addison-Wesley, 2018.

INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. **ISO/IEC 25010:2011**: systems and software engineering – systems and software quality requirements and evaluation (SQuaRE) – system and software quality models. Geneva: ISO, 2011.

LEHMAN, Meir M. Programs, life cycles, and laws of software evolution. **Proceedings of the IEEE**, v. 68, n. 9, p. 1060-1076, 1980.

McCABE, Thomas J. A complexity measure. **IEEE Transactions on Software Engineering**, v. SE-2, n. 4, p. 308-320, 1976.

PARNAS, David L. On the criteria to be used in decomposing systems into modules. **Communications of the ACM**, v. 15, n. 12, p. 1053-1058, 1972.

PYTHON SOFTWARE FOUNDATION. **enum — support for enumerations**. Python 3 documentation, 2024. Disponível em: https://docs.python.org/3/library/enum.html. Acesso em: 30 nov. 2026.

RAINSBERGER, J. B. **Trivia**: refactoring kata. GitHub, [s.d.]. Disponível em: https://github.com/jbrains/trivia. Acesso em: 30 nov. 2026.

STEVENS, Wayne P.; MYERS, Glenford J.; CONSTANTINE, Larry L. Structured design. **IBM Systems Journal**, v. 13, n. 2, p. 115-139, 1974.
