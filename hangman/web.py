""" Web entry point for Render: Start: gunicorn hangman.web:app """
from pathlib import Path


from flask import Flask, redirect, render_template, request, session, url_for

from hangman.game import Game, GuessOutcome
from hangman.wordbank import WordBank
from hangman.renderer import CliRenderer

app = Flask(__name__)
app.secret_key = "family-hangman-secret" # TODO: env var later

WORD_FILE = Path(__file__).resolve().parent.parent / "words.txt"

def current_game() -> Game:
    """ Rebuild the Game object from session data. """
    return Game(
        secret_word=session["secret_word"],
        max_misses=session.get("max_misses", 8),
        missed_letters=set(session.get("missed", [])),
        hit_letters=set(session.get("hits", [])),
    )

def save_game(game: Game) -> None:
    session["secret_word"] = game.secret_word
    session["max_misses"] = game.max_misses
    session["missed"] = sorted(game.missed_letters)
    session["hits"] = sorted(game.hit_letters)

@app.route("/new")
def new():
    bank = WordBank.from_file(WORD_FILE)
    difficulty = request.args.get("difficulty", "medium")
    save_game(Game(bank.random_word(difficulty)))
    return redirect(url_for("home"))

@app.route("/guess/<letter>")
def guess(letter):
    if "secret_word" not in session:
        return redirect(url_for("new"))
    game = current_game()
    outcome = game.guess(letter)
    save_game(game)
    session["last_outcome"] = outcome.name
    return redirect(url_for("home"))

@app.route("/")
def home():
    if "secret_word" not in session:
        return redirect(url_for("new", difficulty="medium"))
    game = current_game()
    return render_template(
        "game.html",
        game=game,
        outcome=session.pop("last_outcome", None),
        gallow=CliRenderer.GALLOWS[min(len(game.missed_letters),len(CliRenderer.GALLOWS)-1)],
    )