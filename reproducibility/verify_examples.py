"""Reproduce the article's finite examples using Python's standard library.

This is not a formalization of PA, representability, incompleteness, or the
statistical coverage theorem. The substitution example is quantifier-free.
"""

from itertools import combinations
from math import ceil, expm1, factorial, gcd, isqrt, log, prod


CODES = {"0": 1, "=": 2, "S": 3, "x0": 15}


def first_primes(count):
    primes, candidate = [], 2
    while len(primes) < count:
        if all(candidate % d for d in range(2, isqrt(candidate) + 1)):
            primes.append(candidate)
        candidate += 1
    return primes


def encode(tokens):
    return prod(p ** CODES[t]
                for p, t in zip(first_primes(len(tokens)), tokens))


def B(b, c, i, r):
    """Check the displayed remainder relation, using its quotient witness."""
    if min(b, c, i, r) < 0:
        return False
    modulus = 1 + (i + 1) * c
    q = b // modulus
    return r < modulus and q <= b and b == q * modulus + r


def crt_witness(values):
    """Construct the elementary CRT witness for this finite sequence."""
    step = factorial(len(values))
    c = (max(values) // step + 1) * step
    moduli = [1 + (i + 1) * c for i in range(len(values))]
    assert c > max(values)
    assert all(gcd(m, n) == 1 for m, n in combinations(moduli, 2))
    total = prod(moduli)
    b = sum(a * (total // m) * pow(total // m, -1, m)
            for a, m in zip(values, moduli)) % total
    assert all(B(b, c, i, a) for i, a in enumerate(values))
    return b, c, moduli


def double_seq_check(b, c, n, y):
    values = [b % (1 + (i + 1) * c) for i in range(n + 1)]
    return (B(b, c, 0, 1) and B(b, c, n, y)
            and all(B(b, c, i, values[i])
                    and B(b, c, i + 1, values[i + 1])
                    and values[i + 1] == values[i] + values[i]
                    for i in range(n)))


def main():
    print("INTEGER CODES")
    examples = [
        (["0", "=", "0"], 90),
        (["0", "=", "S", "0"], 15750),
        (["S", "0", "=", "S", "0"], 2263800),
    ]
    for tokens, expected in examples:
        value = encode(tokens)
        assert value == expected
        print("".join(tokens), value)

    theta = ["x0", "=", "x0"]
    two = ["S", "S", "0"]
    instance = [s for token in theta
                for s in (two if token == "x0" else [token])]
    assert encode(theta) == 9000000000000000
    assert encode(two) == 1080
    assert encode(instance) == 2630733585480
    print("theta", encode(theta))
    print("numeral_2", encode(two))
    print("Sub(theta,2)", encode(instance))

    print("\nB/CRT DOUBLING WITNESSES")
    for n in (0, 2, 4):
        values = [2 ** i for i in range(n + 1)]
        b, c, moduli = crt_witness(values)
        assert double_seq_check(b, c, n, 2 ** n)
        if n == 2:
            assert (b, c, moduli) == (1562, 6, [7, 13, 19])
            assert [b // m for m in moduli] == [223, 120, 82]
        print(f"n={n} b={b} c={c} y={2 ** n}")
        print("moduli", moduli)
        print("remainders", [b % m for m in moduli])
        print("quotients", [b // m for m in moduli])
        print("DoubleSeq_witness_valid", True)

    print("\nZERO-ERROR CONFIDENCE CALCULATIONS")
    alpha, error_limit = 0.05, 0.01
    for n in (200, 298, 299):
        upper = -expm1(log(alpha) / n)
        print(f"n={n} p_upper={upper:.15f}")
    ratio = log(alpha) / log(1 - error_limit)
    n_min = ceil(ratio)
    assert n_min == 299
    # Exact rational comparisons: (99/100)^n <= 1/20.
    assert 20 * 99 ** n_min <= 100 ** n_min
    assert 20 * 99 ** (n_min - 1) > 100 ** (n_min - 1)
    print(f"sample_size_ratio={ratio:.15f}")
    print("minimum_n", n_min)
    print("exact_298_boundary_fails", True)
    print("exact_299_boundary_holds", True)
    print("\nAll finite-example checks passed.")


if __name__ == "__main__":
    main()
