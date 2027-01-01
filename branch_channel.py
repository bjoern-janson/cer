"""CER 03: exact toy readouts and selector tests. Run with Python 3."""
from fractions import Fraction as Q
from itertools import combinations, product


def poly(coeffs, t):
    return sum(a * t**i for i, a in enumerate(coeffs))


def read(label, k):
    # At t=1/k, the flat envelope 2**(-1/t) is rational.
    return Q(1, 2**k) * poly(label, Q(1, k))


def collision(ks):
    # Multiply factors (t - 1/k) in ascending coefficient order.
    p = [Q(1)]
    for k in ks:
        p = [a - b / k for a, b in zip([Q(0)] + p, p + [Q(0)])]
    scale = max(map(abs, p))
    return tuple(tuple((1 + sign * a / scale) / 2 for a in p)
                 for sign in (-1, 1))


def first_safe_k(labels):
    # Each nonzero pairwise difference has degree <= d.
    d = len(labels[0]) - 1
    bound = d * len(labels) * (len(labels) - 1) // 2 + 1
    for k in range(2, 2 + bound):
        values = sorted(read(c, k) for c in labels)
        gap = min(b - a for a, b in zip(values, values[1:]))
        if gap:
            return k, gap
    raise AssertionError("root bound violated")


def check():
    for m in range(1, 13):
        ks = range(2, m + 2)
        a, b = collision(ks)
        assert all(0 <= x <= 1 for x in a + b)
        assert max(abs(x-y) for x, y in zip(a, b)) == 1
        assert all(read(a, k) == read(b, k) for k in ks)
        assert read(a, m + 2) != read(b, m + 2)
    a, b = collision([2, 3, 4])
    print("Indistinguishable at 1/2, 1/3, 1/4:", a, b)
    print("Gap at 1/5:", abs(read(a, 5) - read(b, 5)))

    labels = list(product((0, 1), repeat=4))
    k, gap = first_safe_k(labels)
    assert (k, gap) == (2, Q(1, 32))
    print("16 labels: k =", k, "gap =", gap)
    # Strictly less than half the gap is sufficient under bounded error.
    assert all(abs(read(a, k) - read(b, k)) > 2 * Q(1, 65)
               for a, b in combinations(labels, 2))

    # Uniformly random message, noiseless observation of a binary branch.
    # Enumerate all four deterministic decoders for each selection law.
    for name, prob_one, expected in [
        ("fixed", (0, 0), Q(1, 2)),
        ("independent fair", (Q(1, 2), Q(1, 2)), Q(1, 2)),
        ("biased by input", (Q(1, 4), Q(3, 4)), Q(3, 4)),
        ("controlled", (0, 1), Q(1)),
    ]:
        joint = {(x, y): Q(1, 2) * (p if y else 1-p)
                 for x, p in enumerate(prob_one) for y in (0, 1)}
        best = max(sum(w for (x, y), w in joint.items() if decode[y] == x)
                   for decode in product((0, 1), repeat=2))
        assert best == expected
        print(name, "best success:", best)


if __name__ == "__main__":
    check()
