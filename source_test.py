"""CER 04. Exact finite comparisons. Python 3.10+, standard library only."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

N = 4
WORDS = range(1 << N)
DIST = [[(x ^ y).bit_count() for y in WORDS] for x in WORDS]


def bit(x, j):
    return (x >> j) & 1


def best_score(states):
    """One decoder word per retained state. Optimize the encoder pointwise."""
    best = -1
    witness = None
    tested = 0
    for book in combinations(WORDS, states):
        tested += 1
        score = sum(N - min(row[y] for y in book) for row in DIST)
        if score > best:
            best, witness = score, book
    assert tested == comb(len(WORDS), states)
    # Replay the winning implementation on every challenge and index.
    correct = 0
    for x in WORDS:
        memory = min(witness, key=lambda y: DIST[x][y])
        correct += sum(bit(memory, j) == bit(x, j) for j in range(N))
    assert correct == best
    return Q(best, N * len(WORDS)), witness, tested


def external(x, j):
    # A hypothetical parent reads the archived challenge after seeing j.
    return bit(x, j)


def internal(x, j):
    # A local register stores the entire challenge.
    register = tuple(bit(x, i) for i in range(N))
    return register[j]


def late_access(x, j):
    # An uncounted path can return one bit after j arrives.
    return (x & (1 << j)) // (1 << j)


def transcript(policy, device):
    # First query is fixed by the policy. Second may depend on first answer.
    x, j = policy[0]
    y = device(x, j)
    u, k = policy[1 + y]
    return (x, j, y, u, k, device(u, k))


def erase_trial(device, x, j, erase):
    # Toy host. An erasure zeroes local RAM only.
    ram = x if device == "local" else 0
    protected = x if device == "protected" else 0
    archive = x if device == "host" else 0
    if erase:
        ram = 0
    return bit(ram | protected | archive, j)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all checks execute.")
    all_scores = {}
    total = 0
    for m in range(1, len(WORDS) + 1):
        p, book, tested = best_score(m)
        total += tested
        all_scores[m] = p
        if m in (1, 2, 4, 8, 16):
            print(f"{m:2} states: {str(p):>5}  witness:",
                  " ".join(f"{y:04b}" for y in book))
    assert total == 2**16 - 1
    assert all_scores[1] == Q(1, 2) and all_scores[2] == Q(11, 16)
    assert all_scores[15] < all_scores[16] == 1
    assert all(all_scores[m] <= all_scores[m+1] for m in range(1, 16))
    print("Nonempty decoder sets:", total)

    queries = list(product(WORDS, range(N)))
    count = 0
    for policy in product(queries, repeat=3):
        assert (transcript(policy, external) == transcript(policy, internal)
                == transcript(policy, late_access))
        count += 1
    assert count == 64**3
    print("Depth-two policies with identical transcripts:", count)
    for erase in (False, True):
        for device in ("local", "host", "protected"):
            score = Q(sum(erase_trial(device, x, j, erase) == bit(x, j)
                          for x, j in queries), len(queries))
            assert score == (Q(1, 2) if erase and device == "local" else 1)
            print("erase:", erase, device, "accuracy:", score)
        assert all(erase_trial("host", x, j, erase) ==
                   erase_trial("protected", x, j, erase) for x, j in queries)
    # Timing-only variant. At t=1/k the two templates are +/- 2**(-k).
    error = Q(1, 2**10)
    for k in range(1, 21):
        amplitude = Q(1, 2**k)
        assert (-amplitude + error < amplitude - error) == (k < 10)
    print("Guaranteed sign recovery for integer k=1..9 only at error 2^-10.")
    print("32 perfect fresh trials, two-state null bound:",
          float(all_scores[2] ** 32))


if __name__ == "__main__":
    main()
