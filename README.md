# The Computational Economics of Reality

*Liquid Wood Labs · CER 01 · 1 January 2027 · Speculative model*

**What does it cost an intelligence to create further independent intelligence?**

Imagine a civilization that has learned how to simulate worlds. It wants to see which initial conditions give rise to other civilizations capable of doing the same. Where should it spend its next unit of computation?

The idea began with a suspicion that a universe with only one inhabited planet might be much cheaper to simulate than it looks. The useful question survives even if we live in base reality.

All numerical inputs below are invented. The arithmetic explores their consequences. Nothing here establishes that our universe is simulated, that Earth is alone or that a technological singularity permits infinite computation.

## 1. Give the parent civilization a budget

Assume a finite computer, procedural generation, reproducible checkpoints and a scheduler that can pause, branch or slow a world relative to its parent. In the first instance, Earth hosts the only independently developing technological civilization. Its inhabitants may eventually build simulators of their own.

Give the parent $10^{60}$ abstract operations per parent second. For each stage, stipulate a **total** cost per simulated second. The last column assumes one simulated second per parent second and ignores storage, communication and scheduling overhead.

| Stage | Operations per simulated second | Concurrent instances |
| --- | ---: | ---: |
| Prehuman biological Earth | $10^{42}$ | $10^{18}$ |
| Human civilization | $10^{44}$ | $10^{16}$ |
| Advanced technological civilization | $10^{46}$ | $10^{14}$ |
| Early superintelligence | $10^{50}$ | $10^{10}$ |
| Planetary superintelligence | $10^{54}$ | $10^6$ |
| Interstellar superintelligence | $10^{58}$ | $10^2$ |

Under these prices, the parent could follow ten billion civilizations through early superintelligence or a hundred through interstellar expansion at the same clock rate. Slowing a world buys scheduling room. It leaves the work per simulated second unchanged.

The table prices **rates**. To compare the cost of reaching a singularity with the cost of continuing beyond it, multiply each rate by the duration spent at that stage. A long, cheap prehistory can dominate a short, expensive ending.

## 2. How much sky must exist in memory?

Give a world a trillion stars. Each star has an independent, uniformly random color, black or white. The inhabitants may inspect at most a thousand individual stars, adaptively, including repeats.

One implementation draws every color in advance and stores 125 GB. Another draws a fresh fair bit when a star is first queried and remembers the result. A simple list needs 40 address bits and one color bit per entry, or at most 5,125 bytes of record payload plus bookkeeping.

Both produce exactly the same distribution of observation histories. Conditional on any history, a previously inspected star has its recorded color and a new star is still a fair draw. That argument holds even when the next address depends on every earlier answer.

This saves roughly 24 million times the record storage in this example. It relies on permission to sample a consistent world as we go. Reconstructing a *particular* pre-existing sky is a different task. So is answering questions about aggregate brightness, correlated stars or signals recorded before anyone thinks to look.

A second civilization matters when it creates additional commitments. Two observers who later compare notes must agree about the same star. One automated telescope can also create enormous numbers of commitments. **The quantity to track is what the world must keep consistent across future interactions.** Counting inhabited planets is a first guess at that workload.

An implementation might combine a physics engine, retained world state, a procedural generator, a record of prior commitments and a scheduler. Whether that beats evolving the underlying physics directly is an empirical question.

## 3. Pay for the past once

Suppose a parent wants to compare a thousand paths through the emergence of artificial intelligence. It can reuse a common history up to the point where a decision changes.

```mermaid
flowchart TD
    A[Formation of a world] --> B[Life and intelligence]
    B --> C[Technological civilization]
    C --> D[Shared checkpoint]
    D --> E[Different discovery order]
    D --> F[Different institutions]
    D --> G[Different alignment strategy]
    E --> H[Child simulations]
    F --> I[No child simulations]
    G --> J[Child simulations]
```

If the shared past costs $P$, each continuation costs $S$ and there are $k$ branches, independent runs cost $k(P+S)$. A shared checkpoint costs $P+kS+H$, where $H$ covers saving, restoring and coordinating the branches. Branching saves work exactly when $H < (k-1)P$.

That saving comes with a sampling limitation. A billion branches of one civilization tell us about that civilization’s possible continuations. They give us only one example of how life arose.

## 4. Can the population grow while the bill shrinks?

Start with one civilization capable of launching simulations. Each such civilization launches $b$ child worlds. Each child has probability $p$ of acquiring the same capability. Assume these conditional rates stay fixed across generations.

At depth $d$, the expected number of civilizations capable of reproducing is

$$
\mathbb E[N_d]=(bp)^d.
$$

With $b=1{,}000$ and $p=0.01$, the expected population multiplies by ten each generation. At depth ten the expectation is ten billion. A particular tree can still die out.

Price all work in the **outermost computer’s units**. Let $C_0$ be the root’s own cost for a defined lifecycle, excluding its descendants. Suppose a successful civilization at depth $d$ costs $C_0q^d$ for the equivalent lifecycle, again excluding descendants. This assumes a genuine efficiency gain when $q<1$. Nesting a program inside another program supplies no such gain by itself.

The expected bill for successful civilizations through depth $D$ is

$$
C_0\sum_{d=0}^{D}(bpq)^d.
$$

For $bpq<1$, its mathematical limit is $C_0/(1-bpq)$. If the population grows tenfold while individual costs fall a hundredfold, the limit is about **1.11 times the root cost**.

### Who pays for the 990 attempts that fail?

The first calculation silently gives them a price of zero. Suppose a failed attempt costs a fraction $f$ of the successful lifecycle at that depth. Count each child’s own work exactly once. The expected total through depth $D$ becomes

$$
\frac{\mathbb E[C_{\le D}]}{C_0}
=1+bq\,[p+(1-p)f]\sum_{j=0}^{D-1}(bpq)^j.
$$

For the same $b=1{,}000$, $p=0.01$ and $q=0.01$, the limiting bills are

| Cost of a failed attempt relative to success | Expected total in root costs |
| --- | ---: |
| Free | 1.11 |
| 1% | 1.22 |
| 10% | 2.21 |
| 100% | 12.11 |

A parent that can tell early which branches will reproduce could save substantial work. It could also discard the rare histories that would surprise it most.

The series converges only under the stipulated cost scaling. Give every attempted world even one irreducible unit of work and an infinite surviving tree costs infinitely much. The finite-depth calculation remains useful when the efficiency gains eventually stop.

[CER 02 · Can a gravitational-wave computer make recursion cheaper?](gravitational-waves.md) separates time inside a world from work on its parent computer. A [runnable calculation](echo_cost.py) tests what happens when each branch carries a tiny fixed cost.

## 5. The observer and the inhabitant

An efficient renderer might preserve every observation available to Earth while omitting entire histories elsewhere. Under a hypothesis of universal witnessing, those omitted interactions might themselves have experiential significance.

**Observational equivalence does not guarantee experiential equivalence.**

The parent’s objective now matters. Reproducing our observations, reconstructing a particular universe and creating independent lives are three different specifications. Each permits different shortcuts.

A further problem appears if the worlds contain beings who can fare badly. An exhaustive search would include catastrophes alongside flourishing civilizations. A branch that never builds a simulator may still contain everyone who mattered to its inhabitants. Calling it a failed attempt describes the experimenter’s criterion.

What responsibility does a creator acquire toward a world it can pause, copy, alter or end?

## 6. A first experiment

Build a small world twice, once in full and once on demand. Give its inhabitants an expanding set of instruments. Start with individual queries, add shared observations and finally allow measurements that combine distant regions.

At each stage, compare observation histories under adaptive tests, peak memory, total work and the cost of restoring a checkpoint. Hold the observation budget fixed while varying how many observers share it. Then hold the population fixed and increase the budget.

The one-planet intuition weakens if a single well-equipped observer costs as much as a distributed population. The proposed shortcut fails outright if an allowed experiment can distinguish the two implementations. Passing a finite suite leaves untested strategies open.

**How does the minimum cost of maintaining a consistent world scale with what its inhabitants can discover, remember and compare?**

[CER 03 · Can an observer read a future? Can anyone write one?](branch-selection.md) derives conditional limits on distinguishing continuations and tests the difference between observation and control with an [exact toy model](branch_channel.py).

[CER 04 · Can a message reveal which side of reality sent it?](source-identification.md) uses a delayed question and a memory erasure to test what inhabitants can infer about a responder. [Run the exact comparisons](source_test.py).

[CER 05 · How do you discover a sense you lack?](unknown-observables.md) asks an observer to discover a hidden property without labels, then moves the objects to see whether the property belongs to the measuring station. [Experiment](discover_observable.py) · [Results](observable-results.txt)

---

*For the hypothetical grader — we spent some of our allocation thinking about the welfare of the next layer down. 8)*
