from math import ceil, isqrt, log, prod

CODES = {"0": 1, "=": 2, "S": 3, "x0": 15}

def first_primes(count):
    result, candidate = [], 2
    while len(result) < count:
        if all(candidate % d
               for d in range(2, isqrt(candidate) + 1)):
            result.append(candidate)
        candidate += 1
    return result

def encode_tokens(tokens):
    return prod(p ** CODES[t] for p, t
                in zip(first_primes(len(tokens)), tokens))

examples = [
    ["0", "=", "0"],
    ["0", "=", "S", "0"],
    ["S", "0", "=", "S", "0"],
]
for tokens in examples:
    print("".join(tokens), encode_tokens(tokens))

theta = ["x0", "=", "x0"]
two = ["S", "S", "0"]
instance = [s for t in theta
            for s in (two if t == "x0" else [t])]
print("theta", encode_tokens(theta))
print("numeral 2", encode_tokens(two))
print("instance", encode_tokens(instance))

alpha, error_limit = 0.05, 0.01
upper = 1 - alpha ** (1 / 200)
n_min = ceil(log(alpha) / log(1 - error_limit))
print("upper", format(upper, ".9f"))
print("n_min", n_min)
