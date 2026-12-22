# Python slot machine

A terminal slot-machine simulation for people learning Python loops, input and random choices. All balances and payouts are pretend. Nothing is bought, deposited or paid out.

## Run it

Use Python 3.10 or later. There are no third-party dependencies.

```sh
python3 main.py
```

When prompted, enter `10` for the starting balance. Press Enter to play, enter `1` for the number of lines, then `1` for the wager. The game prints a 3 × 3 grid and any matched lines. Type `q` at the next play prompt to quit and see the final balance.

`main.py` is the whole game. The payout tests use fixed boards, so they do not depend on the random number generator.

## Contribute

Run `python3 -m unittest discover -s tests -v`. See [CONTRIBUTING.md](CONTRIBUTING.md) for the review steps and [CHANGELOG.md](CHANGELOG.md) for unreleased changes. The project retains its [MIT license](LICENSE).
