"""CER 05. Python 3.10+, no dependencies. Run without -O."""
import sys
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

PORTS = range(8)
SYMBOLS = range(4)
PAIRS = list(combinations(PORTS, 2))
WORLDS = 100
TRIALS = 64
PASS = 48


# World side. Each exposure requires a choice of two ports.
class World:
    def __init__(self, seed):
        r = Random(seed)
        self.active = r.choice(PAIRS)
        # Randomize the names of all symbols and hidden classes.
        a, b, c = [r.sample(list(SYMBOLS), 4) for _ in range(3)]
        self.key = {(i, j): c[(a[i] + b[j]) % 4]
                    for i, j in product(SYMBOLS, repeat=2)}
        self.views = [[v for v in self.key if self.key[v] == z]
                      for z in SYMBOLS]

    def read(self, pair, state, rng, fault=0):
        if pair == self.active and rng.random() >= fault:
            return rng.choice(self.views[state])
        return (rng.randrange(4), rng.randrange(4))


# Observer side. Input contains only port names and paired observations.
def partition(records, robust=False):
    # Connect views that occurred on repeated exposures of the same item.
    labels = {v: v for v in product(SYMBOLS, repeat=2)}
    if robust:
        # Keep links seen in >=1% of all repeated pairs, in either order.
        counts = Counter(tuple(sorted(row)) for row in records)
        records = [edge for edge, n in counts.items() if 100*n >= len(records)]
    for x, y in records:
        a, b = labels[x], labels[y]
        if a != b:
            for v in labels:
                if labels[v] == b:
                    labels[v] = a
    return labels


def diversity(labels):
    # Number of ordered pairs of possible views that remain separated.
    return len(labels)**2 - sum(n*n for n in Counter(labels.values()).values())


def discover(records, robust=False):
    candidates = [(pair, partition(rows, robust)) for pair, rows in records.items()]
    return max(candidates, key=lambda item: diversity(item[1]))


def choose(labels, reference, options, rng):
    match = [i for i, v in enumerate(options) if labels[v] == labels[reference]]
    return match[0] if len(match) == 1 else rng.randrange(2)


# Experimenter side. Hidden values are never supplied to discover or choose.
def train(world, mode, n, seed, fault, robust):
    rng = Random(seed)
    records = {}
    for pair in PAIRS:
        rows = []
        for _ in range(n):
            z = rng.randrange(4)
            other = rng.randrange(4) if mode == "null" else z
            rows.append((world.read(pair, z, rng, fault),
                         world.read(pair, other, rng, fault)))
        records[pair] = rows
    return discover(records, robust)


def test(world, mode, pair, labels, seed, moved, fault):
    rng, coin, tie = (Random(seed + i) for i in range(3))
    hits = 0
    for _ in range(TRIALS):
        # One option repeats the object. The other is drawn independently.
        # With no move the repeated object also reuses its original station.
        z, fresh, distractor = [rng.randrange(4) for _ in range(3)]
        shares = mode == "object" or (mode == "station" and not moved)
        ref, same, other = (world.read(pair, s, rng, fault)
                            for s in (z, z if shares else fresh, distractor))
        correct = coin.randrange(2)
        options = [same, other] if correct == 0 else [other, same]
        hits += choose(labels, ref, options, tie) == correct
    return hits


def exact_checks():
    world = World(10)
    # Each single active port has the same distribution in every class.
    for views in world.views:
        for i in (0, 1):
            assert sorted(x[i] for x in views) == list(SYMBOLS)
    ideal = partition([edge for vs in world.views for edge in product(vs, repeat=2)])
    assert diversity(ideal) == 192
    # Enumerate reference, repeated view and independent distractor.
    wins_twice = 0
    for vs in world.views:
        for ref, same, other in product(vs, vs, world.key):
            assert ideal[ref] == ideal[same]
            wins_twice += 1 if ideal[other] == ideal[ref] else 2
    assert wins_twice == 2 * 4 * 4 * 4 * 16 * 7 // 8
    # A single false link can merge two true components.
    bridged = partition([edge for vs in world.views for edge in product(vs, repeat=2)]
                        + [(world.views[0][0], world.views[1][0])])
    assert len(set(bridged.values())) == 3


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    offset = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    print("Seed offset:", offset)
    exact_checks()
    tail = sum(comb(TRIALS, k) for k in range(PASS, TRIALS+1)) / 2**TRIALS
    print(f"Chance of >= {PASS}/{TRIALS} under fair independent guesses: {tail:.8g}")
    print("mode n fault rule | active exact | kept% moved% | kept_pass moved_pass")
    for mode, n, fault, robust in [
        ("object", 8, 0, False), ("object", 32, 0, False),
        ("object", 96, 0, False), ("station", 96, 0, False),
        ("null", 96, 0, False), ("object", 96, .01, False),
        ("object", 96, .05, False), ("object", 384, .05, False),
        ("object", 384, .05, True), ("station", 384, .05, True),
        ("null", 384, .05, True)
    ]:
        active = exact = 0
        scores = [[], []]
        for i in range(WORLDS):
            w = World(offset+i)
            pair, labels = train(w, mode, n, offset+1000+i, fault, robust)
            if mode != "null" and pair == w.active:
                active += 1
                exact += all((labels[x] == labels[y]) == (w.key[x] == w.key[y])
                             for x, y in product(w.key, repeat=2))
            for moved in (0, 1):
                scores[moved].append(test(w, mode, pair, labels,
                                          offset+10000+10*i+4*moved, moved, fault))
        means = [f"{100*sum(s)/(TRIALS*WORLDS):.2f}" for s in scores]
        passed = [sum(v >= PASS for v in s) for s in scores]
        print(mode, n, fault, "1%" if robust else "any", "|", *(["-", "-"] if mode == "null" else [active, exact]),
              "|", *means, "|", *passed)


if __name__ == "__main__":
    main()
