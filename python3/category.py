from enum import Enum


class Category(str, Enum):
    """Categorias de perguntas do Trivia.

    Herda de ``str`` para continuar compativel com o ``QuestionDeck`` e com
    o texto impresso pelo jogo ("Pop", "Science", ...). O valor de cada
    membro eh exatamente o nome que o jogo original imprimia.
    """

    POP = "Pop"
    SCIENCE = "Science"
    SPORTS = "Sports"
    ROCK = "Rock"

    def __str__(self):
        return self.value
