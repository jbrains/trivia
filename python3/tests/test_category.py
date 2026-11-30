from category import Category


def test_category_values_match_original_game_text():
    assert [c.value for c in Category] == ["Pop", "Science", "Sports", "Rock"]


def test_category_prints_as_plain_name():
    assert "%s" % Category.ROCK == "Rock"
    assert str(Category.POP) == "Pop"


def test_category_is_compatible_with_plain_strings():
    # o QuestionDeck usa strings como chave; o Enum precisa continuar valendo
    assert Category.SCIENCE == "Science"
    assert {"Sports": 1}[Category.SPORTS] == 1
