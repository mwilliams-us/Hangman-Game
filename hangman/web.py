""" Web entry point for Render: python -m hangman.web is NOT used;
Render runs: gunicorn hangman.web:app """

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hangman</h1><p>Pipeline works. Game soon</p>"