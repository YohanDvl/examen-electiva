from __future__ import annotations

import re
import unicodedata
from collections import Counter
from typing import Iterable, List, Tuple, TypeVar

T = TypeVar("T")


def normalize_whitespace(text: str) -> str:
    return " ".join(text.split())


def _tokenize(text: str) -> List[str]:
    tokens = re.findall(r"[\wñÑáéíóúÁÉÍÓÚüÜ']+", text.lower())
    return tokens


def word_count(text: str) -> dict[str, int]:
    tokens = _tokenize(text)
    return dict(Counter(tokens))


def top_n_words(text: str, n: int) -> List[Tuple[str, int]]:
    counts = word_count(text)
    items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    return items[: max(0, n)]


def is_anagram(a: str, b: str) -> bool:
    def normalize_letters(s: str) -> set[str]:
        s_cf = unicodedata.normalize("NFD", s.casefold())
        letters = [ch for ch in s_cf if ch.isalpha() and unicodedata.category(ch) != "Mn"]
        return set(letters)

    return normalize_letters(a) == normalize_letters(b)


def unique_items(seq: Iterable[T]) -> List[T]:
    seen = dict.fromkeys(seq)
    return list(seen.keys())

__all__ = [
    "normalize_whitespace",
    "word_count",
    "top_n_words",
    "is_anagram",
    "unique_items",
]

