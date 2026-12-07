from hangman.game import Game, GuessOutcome
from hangman.renderer import CliRenderer
from hangman.wordbank import WordBank

class HangmanApp:
    def __init__(self, bank: WordBank, renderer: CliRenderer | None = None):
        self.bank = bank
        self.renderer = renderer or CliRenderer()

    def run(self) -> None:
        print("Welcome to Hangman!\n")
        wins, rounds = 0, 0
        while True:
            difficulty = self._ask_difficulty()
            if self.play_round(difficulty):
                wins += 1
            rounds += 1
            print(f"   Score:  {wins}/{rounds}")
            if self._ask_no_replay():
                break
        print(f"Final score: {wins} of {rounds}. Thanks for playing!")

    def play_round(self, difficulty: str) -> bool:
        game = Game(self.bank.random_word(difficulty))
        while not game.is_won() and not game.is_lost():
            self.renderer.draw(game)
            letter = input("\nGuess a letter:  ")
            outcome = game.guess(letter)
            self.renderer.announce(outcome, letter)
        self.renderer.game_over(game)
        return game.is_won()

    @staticmethod
    def _ask_difficulty() -> str:
        choice = input("Difficulty (easy/medium/hard) [medium]:").strip().lower()
        return choice if choice in ("easy", "medium", "hard") else "medium"

    @staticmethod
    def _ask_no_replay() -> bool:
        return input("Play again?  (y/n)").strip().lower().startswith("n")