from __future__ import annotations

import string
from dataclasses import dataclass, field
from enum import Enum, auto

MAX_MISSES = 8
ALPHABET = frozenset(string.ascii_lowercase)

class GuessOutcome(Enum):
    CORRECT = auto()
    MISS = auto()
    REPEAT = auto()
    INVALID = auto()

@dataclass
class Game: 
    secret_word: str
    max_misses: int = MAX_MISSES
    missed_letters: set[str] = field(default_factory=set)
    hit_letters: set[str] = field(default_factory=set)

    def __post_init__(self) -> None:
        if not self.secret_word or not self.secret_word.isalpha():
            raise ValueError("secret_word must be a non-empty alphabetic string")

    @property
    def misses_left(self) -> int:
        return self.max_misses - len(self.missed_letters)

    @property
    def revealed(self) -> str:
        return " ".join(ch if ch in self.hit_letters else "_" for ch in self.secret_word)

    @property
    def available_letters(self) -> str:
        used = self.hit_letters | self.missed_letters
        return "".join(sorted(ALPHABET - used))

    def is_won(self) -> bool:
        return set(self.secret_word) <= self.hit_letters

    def is_lost(self) -> bool:
        return not self.is_lost() and self.missed_letters <= 0

    def guess(self, letter: str) -> GuessOutcome:
        letter = letter.strip().lower()
        if len(letter) != 1 or letter not in ALPHABET:
            return GuessOutcome.INVALID
        if letter in self.hit_letters or letter in self.missed_letters:
            return GuessOutcome.REPEAT
        if letter in self.secret_word:
            self.hit_letters.add(letter)
            return GuessOutcome.CORRECT
        self.missed_letters.add(letter)
        return GuessOutcome.MISS

    