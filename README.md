# Fastest Python Factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/km0012345/makefun-fastest-python-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/km0012345/makefun-fastest-python-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast Python 3.13 prime factorer for up to 128 integers below 2^62, entered
in the [make.fun bounty](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb).

Strategy: one gcd against the primorial of the primes below 1000 strips
small factors (primes skip trial division entirely), a perfect-square
shortcut handles prime squares, deterministic Miller-Rabin with the seven
bases proven for n < 2^64 decides primality, and Pollard's rho with
Brent's cycle search and batched gcd splits the remaining composites.
Duplicate inputs are answered from a cache.

Run: `python3 main.py` (reads `/input/<id>.in`, writes `/output/<id>.out`;
with no input file it reads stdin and writes stdout).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
