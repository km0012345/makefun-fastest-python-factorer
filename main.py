import os
import sys
from math import gcd, isqrt

# Sieve of Eratosthenes for the primes below 1000 (trial-division stage).
_sieve = bytearray(b"\x01") * 1000
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
PRIMES = [i for i in range(1000) if _sieve[i]]
# Primorial of those primes: one C-level gcd tells us whether a number has
# any prime factor below 1000, so primes skip trial division entirely.
PRIMORIAL = 1
for _p in PRIMES:
    PRIMORIAL *= _p

# Deterministic Miller-Rabin bases for every n < 2**64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    # n is odd here and coprime to every prime below 1000 (caller strips
    # small factors first), except when n itself is a small prime.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n (Brent's rho variant)."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        ys = 0
        x = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    diff = x - y
                    if diff < 0:
                        diff = -diff
                    q = (q * diff) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            # Batch overshot: replay the last block one step at a time.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                diff = x - ys
                if diff < 0:
                    diff = -diff
                g = gcd(diff, n)
            if g == n:
                c += 1
                continue
        return g


def _factor_rest(n, out):
    """Factor n (coprime to all primes < 1000) appending prime factors."""
    while n > 1:
        r = isqrt(n)
        if r * r == n:
            _factor_rest(r, out)
            _factor_rest(r, out)
            return
        if is_prime(n):
            out.append(n)
            return
        d = pollard_brent(n)
        _factor_rest(d, out)
        n //= d


def factor(n):
    out = []
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if g % p:
                continue
            while n % p == 0:
                out.append(p)
                n //= p
            if n == 1:
                return out
    if n > 1:
        _factor_rest(n, out)
        out.sort()
    return out


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    count = nums[0]
    values = nums[1 : 1 + count]
    cache = {}
    lines = []
    for v in values:
        line = cache.get(v)
        if line is None:
            line = " ".join(map(str, factor(v)))
            cache[v] = line
        lines.append(line)
    return ("\n".join(lines) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        try:
            with open(out_path, "wb") as fh:
                fh.write(result)
        except OSError:
            os.makedirs(out_dir, exist_ok=True)
            with open(out_path, "wb") as fh:
                fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
