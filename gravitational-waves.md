# Can a gravitational-wave computer make recursion cheaper?

*Liquid Wood Labs · CER 02 · 1 January 2027 · Thought experiment and reproducible calculation*

[The first CER model](README.md#4-can-the-population-grow-while-the-bill-shrinks) asks whether ten times as many civilizations could run for less total work at each generation. Suppose we could use a repeating pattern in spacetime itself as a clock. If each tick took half as long as the previous one, what would that buy us?

## The circuit in the manuscripts

In OpenAI’s proposed vacuum-collapse construction, the geometry affects how waves travel. The waves in turn affect the geometry. The authors arrange those interactions so that a disturbance changes the signal that will act on the disturbance later.

- [Paper I, description of the optical circuit](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L12334) describes a resonant interaction of four inputs that sends a high-frequency wave along a chosen path. A write gate emits radiation that contributes to a later stage. Two contributions can cancel at the reference state, yet a small travel-time change shifts their relative phase and produces a signal. That gives the circuit a way to sense an error.
- [Paper IV, logic gates](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-IV-Stabilization-by-focused-gravitational-waves-December-30-2026/build/main.tex#L23643) gives geometric conditions on the interacting waves. A gate here operates on wave profiles. The name alone implies no Boolean instruction set.
- [Paper V, delayed feedback](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-V-Stable-attractors-and-curvature-growth-in-vacuum-collapse-December-30-2026/build/main.tex#L25383) addresses the delay between emission and detection. By the time the error can be measured, further propagation has already occurred.

The interesting feature for CER is that **a physical process can carry its own feedback forward**. In the proposed construction, that feedback helps sustain collapse. OpenAI describes the [collection](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185) as research material at varying stages of verification. We take no position on the proof. These passages do not establish a programmable processor, an accessible infinite sequence of answers or an engineering method for building one.

## Two clocks and a bill

Here the physics analogy ends. We invent a clock, assign one tick to each generation of CER and put all members of a generation in parallel. The papers supply none of these prices or branching rules. A gravitational echo does not itself produce a child universe.

1. **Inside the world**, tick $n$ takes $2^{-n}$ time units, starting at $n=0$. Through depth $D$ the elapsed time is $2-2^{-D}$. Every finite run finishes before time 2 on this clock.
2. **At the interface**, suppose we timestamp each tick on a global binary grid with spacing at most one sixteenth of its duration. At depth $n$ that takes $n+4$ fractional bits. A simulator that encodes the tick index symbolically may avoid that representation cost. The grid is a design choice.
3. **On the parent computer**, count work across all branches. If it can sustain $B$ work units per parent second, a bill of $W$ needs at least $W/B$ parent seconds. The parent can let the inside clock fall behind.

Keep CER 01’s tenfold growth and hundredfold reduction in variable cost. Isolate the successful branches here. Add a fixed charge $c$ per branch per generation for handling a separately accessible result. Count this charge in units of the root’s variable cost. It is an assumption about the interface, independent of the cost of unsuccessful attempts in CER 01.

$$
W_D=\sum_{n=0}^D 10^n(100^{-n}+c)
=\frac{1-10^{-(D+1)}}{0.9}+c\frac{10^{D+1}-1}{9}.
$$

## What one millionth changes

Run [echo_cost.py](echo_cost.py) with Python 3. It checks the sums with exact fractions before rounding for display. Work columns are cumulative.

| Depth | Inside time | Fractional bits | Work if $c=0$ | Work if $c=10^{-6}$ |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1.000000 | 4 | 1.000000 | 1.000001 |
| 3 | 1.875000 | 7 | 1.111000 | 1.112111 |
| 6 | 1.984375 | 10 | 1.111111 | 2.222222 |
| 9 | 1.998047 | 13 | 1.111111 | 1,112.222222 |
| 12 | 1.999756 | 16 | 1.111111 | 1,111,112.222222 |

At depth 3 the fixed charge catches up with the variable cost **per branch**. By depth 6 the accumulated charges match the entire accumulated variable bill. By depth 12 the parent owes about a million times the ideal bill, while less than two time units have passed inside.

Make each tick a quarter as long as its predecessor instead. Inside time now approaches $4/3$. The code checks that the work columns stay identical. This follows directly from how we priced the work. Any claim of computational savings needs a mechanism linking the two clocks.

## What would actually change the economics?

Suppose the parent asks only whether the feedback stays within tolerance. A compact rule for evolving the error envelope might answer that question without enumerating every wave cycle. Now let each branch keep a private observation, accept a different intervention and later compare records with another branch. Does the shortcut still work?

A next experiment would compare a full trace with a compressed recurrence under both interfaces. Charge for preparing the state, maintaining precision, answering interventions and extracting the results. A single allowed query that distinguishes the shortcut from the reference defeats exact equivalence. If both pass, compare total parent work at matched accuracy.

That is the connection back to [the trillion-star example](README.md#2-how-much-sky-must-exist-in-memory). A short description of a repeating world may be enough to predict a shared pattern. **How much extra work buys the inhabitants the ability to do something different on the next repetition?**
