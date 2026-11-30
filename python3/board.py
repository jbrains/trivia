from category import Category


class Board:
    """Tabuleiro circular do Trivia.

    O tabuleiro tem 12 casas e as categorias se repetem em ciclo de 4
    (Pop, Science, Sports, Rock). Logo, a categoria de uma casa eh
    ``posicao % 4`` -- no codigo original isso eram 10 ``if`` seguidos.
    """

    SIZE = 12
    CATEGORY_CYCLE = (Category.POP, Category.SCIENCE, Category.SPORTS, Category.ROCK)

    def move(self, position, roll):
        """Devolve a nova casa depois de andar ``roll`` casas (volta ao inicio)."""
        return (position + roll) % self.SIZE

    def category_at(self, position):
        """Devolve a Category da casa ``position`` (0 a 11)."""
        if not 0 <= position < self.SIZE:
            raise ValueError(
                "posicao %s fora do tabuleiro (0 a %s)" % (position, self.SIZE - 1)
            )
        return self.CATEGORY_CYCLE[position % len(self.CATEGORY_CYCLE)]
