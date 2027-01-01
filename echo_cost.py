"""CER 02. Exact bookkeeping for an invented echo model, not a gravity solver."""
from fractions import Fraction as F


def ledger(depth, floor, *, shrink=F(1, 2), offspring=10, discount=F(1, 100)):
    """Return elapsed time, last resolution in bits, last work, total work."""
    if depth < 0 or floor < 0 or not 0 < shrink < 1:
        raise ValueError("invalid depth, floor or duration ratio")
    elapsed = total = F(0)
    duration = count = variable = F(1)
    for n in range(depth + 1):
        # Resolve one sixteenth of this duration with a fixed global clock.
        bits = 0
        while F(1, 2**bits) > duration / 16:
            bits += 1
        elapsed += duration
        work = count * (variable + floor)
        total += work
        duration *= shrink
        count *= offspring
        variable *= discount
    return elapsed, bits, work, total


def check():
    for d in range(21):
        t, bits, work, total = ledger(d, 0)
        assert t == 2 - F(1, 2**d)
        assert bits == 4 + d
        assert work == F(1, 10**d)
        assert total == (1 - F(1, 10**(d + 1))) / F(9, 10)
        for floor in (F(1, 10**6), F(1, 10**9)):
            slow = ledger(d, floor)
            assert slow[3] - total == floor * (10**(d + 1) - 1) / 9
            assert ledger(d, floor, shrink=F(1, 4))[2:] == slow[2:]
    # A single repeating process has linear overhead at constant cost.
    assert ledger(9, 0, offspring=1, discount=1)[3] == 10


if __name__ == "__main__":
    check()
    print("depth | elapsed | bits | ideal work | work with floor")
    for d in (0, 3, 6, 9, 12):
        t, b, _, ideal = ledger(d, 0)
        actual = ledger(d, F(1, 10**6))[3]
        print(f"{d} | {float(t):.6f} | {b} | {float(ideal):.6f} | {float(actual):,.6f}")
