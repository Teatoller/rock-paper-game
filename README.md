# rock-paper-game

Simple command-line Rock, Paper, Scissors game where a player plays against the computer.

Prerequisites
- Python 3.8 or newer
- No external packages required
- Lightweight, zero-dependency Python CLI game.

Setup
1. Clone the repository
   ```sh
   git clone https://github.com/Teatoller/rock-paper-game.git
   cd rock-paper-game/rock-paper-game
2. (Optional) Create and activate a virtual environment:
   - python -m venv .venv
   - source .venv/bin/activate  (macOS / Linux)
   - .venv\Scripts\activate     (Windows)
3. No installation of dependencies is required.

How to run
- From the repository root, run:
  ```sh
  python game.py

How to run tests

1. run : python3 -m pip install pytest
2. run:  pytest test_play_game.py -v

or 
python3 -m pip install pytest-cov
pytest test_play_game.py --cov=game