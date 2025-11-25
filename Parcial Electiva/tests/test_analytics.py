import pytest

from textutils.analytics import (is_anagram, normalize_whitespace, top_n_words,
                                 unique_items, word_count)


def test_normalize_whitespace_basic():
    assert normalize_whitespace("hola   mundo") == "hola mundo"
    assert normalize_whitespace("  a\n b\t c  ") == "a b c"


def test_word_count_and_top_n():
    text = "Hola, hola! mundo; MUNDO mundo. café Café"
    counts = word_count(text)
    assert counts["hola"] == 2
    assert counts["mundo"] == 3
    assert counts["café"] == 2
    top2 = top_n_words(text, 2)
    assert top2 == [("mundo", 3), ("café", 2)]


def test_top_n_zero_and_overflow():
    text = "uno dos dos tres tres tres"
    assert top_n_words(text, 0) == []
    assert top_n_words(text, 10)[0] == ("tres", 3)


@pytest.mark.parametrize(
    "a,b,expected",
    [
        ("Roma", "amor", True),
        ("Dormitorio", "ridomotor", True),
        ("Árbol", "labor", True),
        ("Cosa", "caso!", True),
        ("Python", "typhon?", True),
        ("No es", "Eso no", True),
        ("Casa", "saco", False),
    ],
)
def test_is_anagram(a, b, expected):
    assert is_anagram(a, b) is expected


def test_unique_items_order_and_types():
    assert unique_items([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert unique_items(["a", "b", "a"]) == ["a", "b"]
    assert not unique_items([])
