"""CLI renderer: draws the board. Reads Game state; prints; judges your typos."""
from hangman.game import Game, GuessOutcome


class CliRenderer:

    GALLOWS = [
        r"""



=========^^=========""",
        r"""

     |
     |
     |
     |
========^^=========""",
        r"""

  ----+----
     |
     |
     |
     |
========^^=========""",
        r"""

  ----+----
  |   |
      |
      |
      |
========^^=========""",
        r"""

  ----+----
  |   |
  O   |
      |
      |
========^^=========""",
        r"""

  ----+----
  |   |
  O   |
 /|\  |
      |
========^^=========""",
        r"""

  ----+----
  |   |
  O   |
 /|\  |
 / \  |
========^^=========""",
        r"""

  ----+----
  |   |
  X   |
 /|\  |
 / \  |
========^^=========""",
    ]

    def draw(self, game: Game) -> None:
        stage = self.GALLOWS[len(game.missed_letters)]
        print(stage)
        print(f"\n  Word:       {game.revealed}")
        print(f"  Misses:     {', '.join(sorted(game.missed_letters)) or '-'}")
        print(f"  Guess left: {game.misses_left}")
        print(f"  Available:  {game.available_letters}")

    def announce(self, outcome: GuessOutcome, letter: str) -> None:
        match outcome:
            case GuessOutcome.CORRECT:
                print(f"  ✓ '{letter}' is in the word!")
            case GuessOutcome.MISS:
                print(f"  ✗ '{letter}' is not in the word.")
            case GuessOutcome.REPEAT:
                print(f"  ! You already tried '{letter}'.")
            case GuessOutcome.INVALID:
                print("  ! Single letters a-z only. That one's free — this time.")

    def game_over(self, game: Game) -> None:
        print("\n" + "=" * 40)
        if game.is_won():
            print(f"  🎉 You won! The word was: {game.secret_word.upper()}")
        else:
            print(f"  💀 Out of guesses. The word was: {game.secret_word.upper()}")
        print("=" * 40)