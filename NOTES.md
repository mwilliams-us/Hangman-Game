# H1 HANGMAN ... the plan before the plan

### what even is this:

Classic hangman. Word guessing, 8 lives, ascii gallows. Starting point / inspiration: jasmin-30's Hangman repo — good bones, but it's all free functions + globals + a recursive game loop. 
Mine will be ... MORE. 

**goal:** portfolio piece. needs to show architecture thinking, tests, and a UI. not just "it works."

the big idea — split the brain from the face

WordBank  ->  Game  ->  Renderer  <-  App
 (words)    (rules)    (drawing)     (loop)

WordBank — loads words, picks them. ALL file io lives here and nowhere else.

Game — the rules engine. NO printing, NO input(). pure logic. guess(letter) returns an outcome enum. testable without a terminal.

Renderer — draws stuff. CLI first, tkinter later. swap-in-able.

App — the game loop. a WHILE loop, not recursion (sorry, original repo 😅)

if i can swap the CLI for a GUI without touching Game, the architecture "won"... 

HangmanGame/
├── words.txt
├── NOTES.md
└── hangman/
    ├── __init__.py
    ├── wordbank.py    # data layer
    ├── game.py        # logic layer
    ├── renderer.py    # view layer (step 3)
    ├── app.py         # controller (step 4)
    └── cli.py         # runnable entry point: python -m hangman.cli


### Sketches

round flow:
  pick difficulty -> new Game(random word)
  loop:
    draw board (gallows stage = num misses)
    get letter
    game.guess(letter) -> CORRECT | MISS | REPEAT | INVALID
    react
  -> won / lost -> score++ -> play again?


gallows art stages: 
 
- platform
- pole 
- beam 
- rope
- head 
- arms 
- legs 
- X_X

### Features

-  difficulty tiers (word length) - easy / medium / hard

- scoring / streak counter across rounds

- persistent high score (little json file? ...)

- 2-player mode: friend secretly types the word, or versus

- tkinter UI - clickable letter buttons, uses sketch detailed above

- hints?? maybe .... "reveal one letter, costs a miss" 

## bugs in the original

- isWordGuessed counts guessed LETTERS vs word LENGTH -> duplicate letters ("llama") break the win check 
    possible fix: compare letter SETS

- global lettersGuessed: just ... no. that's what objects are FOR

- silent crash on bad input?? ignores repeats, need to handle non a-z gracefully, correct double inputs


## homework / housekeeping

- words.txt -> common english words, one per line

- license: MIT on my repo (original example was unlicensed)

- tests first: win, lose, repeat, invalid, duplicates


## order of attack

1. scaffold classes (hangman.py skeleton) + words.txt -> playable CLI

2. tests -> green

3. scoring + difficulties

4. the pretty stuff (tkinter)



## decisions

- invalid input (multi-char, non a-z): NO miss penalty, renderer warns visibly. 



