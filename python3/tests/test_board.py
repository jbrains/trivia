import pytest

from board import Board
from category import Category


def original_category(position):
    """Copia da logica ORIGINAL (10 ifs) usada como oraculo de equivalencia."""
    if position in (0, 4, 8):
        return "Pop"
    if position in (1, 5, 9):
        return "Science"
    if position in (2, 6, 10):
        return "Sports"
    return "Rock"


@pytest.mark.parametrize("position", range(Board.SIZE))
def test_category_matches_original_logic_for_every_square(position):
    assert Board().category_at(position) == original_category(position)


@pytest.mark.parametrize(
    "position, expected",
    [(0, Category.POP), (1, Category.SCIENCE), (2, Category.SPORTS), (3, Category.ROCK),
     (4, Category.POP), (7, Category.ROCK), (11, Category.ROCK)],
)
def test_category_cycles_every_four_squares(position, expected):
    assert Board().category_at(position) is expected


@pytest.mark.parametrize("position", [-1, 12, 99])
def test_category_rejects_positions_outside_the_board(position):
    with pytest.raises(ValueError):
        Board().category_at(position)


@pytest.mark.parametrize(
    "position, roll, expected",
    [(0, 1, 1), (5, 6, 11), (11, 1, 0), (10, 5, 3), (11, 6, 5)],
)
def test_move_wraps_around_after_square_11(position, roll, expected):
    assert Board().move(position, roll) == expected


@pytest.mark.parametrize("position", range(Board.SIZE))
@pytest.mark.parametrize("roll", range(1, 7))
def test_move_matches_original_subtract_12_logic(position, roll):
    original = position + roll
    if original > 11:
        original -= 12
    assert Board().move(position, roll) == original
