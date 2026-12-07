""" Entry point: python -m hangman.cli """
from pathlib import Path

from hangman.app import HangmanApp
from hangman.wordbank import WordBank

def main() -> None:
    word_file = Path(__file__).resolve().parent.parent / "words.txt"
    HangmanApp(WordBank.from_file(word_file)).run()


if __name__ == "__main__":
    main()