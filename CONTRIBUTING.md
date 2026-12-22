# Contributing

Use Python 3.10 or later and run these commands from a clone:

```sh
python3 main.py
python3 -m unittest discover -s tests -v
```

`main.py` contains the game and `tests/test_game.py` covers payout rules and the command-line entry point. No dependency install or credentials are needed.

Fork the repo, make a short descriptive branch from `main`, and use an imperative subject that describes the change. A bug fix should include a test that fails without it. Keep changes small and keep sample balances fictional.

Open a pull request against `main`. The maintainer reviews correctness, test results and what changes for players before merging. Run the same tests locally and wait for the `python-tests` check to pass. There is no published review turnaround.
