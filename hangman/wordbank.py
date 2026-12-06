from pathlib import Path
from typing import Iterable
import random

class WordBank:
    """ Loads candidate words and serves them up by difficulty """

    DIFFICULTY_MAX_LEN = {
        "easy": 6,
        "medium": 9,
        "hard": 99, 
    }

    def __init__(self, words: Iterable[str]):
        self._words = [w.strip().lower() for w in words if w.strip()]

    @classmethod
    def from_file(cls, path: str | Path) -> "WordBank":
        """ Reads whitespace-separated words (handles one-per-line too) """
        text= Path(path).read_text()
        return cls(text.split())

    def words(self, min_len: int=1, max_len: int = 99) -> list[str]:
        pool = [w for w in self._words if min_len <= len(w) <= max_len]
        if not pool:
            raise ValueError(f"No words of length {min_len}-{max_len} in word bank")
        return pool

    def random_word(self, difficulty: str = "medium") -> str:
        max_len = self.DIFFICULTY_MAX_LEN.get(difficulty)
        if max_len is None:
            raise ValueError(f"Unkown difficulty: {difficulty!r}")
        return random.choice(self.words(min_len=3, max_len=max_len))
                             