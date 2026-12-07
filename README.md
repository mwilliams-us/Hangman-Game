# Hangman — Classic Game, Modern Architecture

A browser-playable Hangman with a clean layered design: the game rules are a pure, fully-testable engine; the CLI and web versions are just interchangeable views on top of it.

▶ Play it live: https://hangman-game-fn3o.onrender.com (free-tier hosting: first load after ~15 min idle may take ~30–60s to wake)


## Features

🎮 Play in any browser — big tap-friendly letter buttons, mobile-first
🎚️ Three difficulties (word length): Easy / Medium / Hard
🔢 8 guesses, live ASCII gallows that grows with each miss
💬 Instant feedback: hits, misses, repeats (and gentle sass)
🍪 Session-backed state — no login, no database, per-player games
⌨️ Full CLI version too: python3 -m hangman.cli
🧪 Pure rules engine, unit-tested with pytest

## Architecture

The core principle: the brain never touches the face.

WordBank  ->  Game  ->  Renderer (CLI / Web)  <-  App / Routes
 (data)      (rules)      (views)                  (loop/HTTP)

Layer	Module	Responsibility
Data	hangman/wordbank.py	Loads words, filters by difficulty, picks at random. The only file I/O in the engine.
Logic	hangman/game.py	Pure rules: validating guesses, tracking hits/misses, win/loss detection. Zero printing, zero input — fully unit-testable.
View	hangman/renderer.py, hangman/templates/	Presentation. CLI prints; web produces HTML. Both read the same Game state (and share the same gallows art).
Controller	hangman/app.py, hangman/web.py	The game loop / HTTP routes. The only places allowed to touch input() or HTTP.
Because the engine has no I/O, swapping the CLI for a web UI (or a future Tkinter/GUI frontend) touches nothing in Game.

## Design decisions

Invalid input costs nothing — multi-character or non a–z guesses are rejected with a visible warning, not a lost life. Punishing terminal/typing accidents felt hostile; the renderer scolds instead.
Win detection uses set comparison (set(word) <= hits), immune to duplicate-letter words like "llama".
State travels, data deploys — game state rides in the signed session cookie; words.txt ships in the repo so the deployment image has it.
Inherited bugs (this is a rewrite, not a fork)

Inspired by an open-source Hangman implementation (jasmin-30/Hangman) — used as a design exercise: audit, then rebuild. Bugs found in the original and fixed here:

Unwinnable words — win check compared count of guesses to word length, so any word with a repeated letter could never be won.
Crash on multi-character input — "ab" was stored as a "letter" and crashed the next available-letters computation.
Display/logic contradiction — the board could look fully solved while the logic refused to declare a win (two different definitions of "won").
Global mutable state (global lettersGuessed) plus recursive restarts.
Module-level file loading — a missing word file killed the program at import, before the banner even printed.
Full audit notes live in NOTES.md.

## Run it

Web (local dev):

pip install flask
python3 -m flask --app hangman.web run
 then open http://localhost:5000

CLI:

python3 -m hangman.cli

## Tests:

Unit tests for the rules engine are planned — see the roadmap.



## Deployment

Hosted on Render (free tier):

Build: pip install -r requirements.txt
Start: gunicorn hangman.web:app
Every push to main auto-deploys.

## Roadmap

 Persistent high scores
 Hint system (reveal a letter, costs a miss)
 Two-player mode (friend picks the word)
 Tkinter desktop frontend (drop-in, thanks to the layered design)



