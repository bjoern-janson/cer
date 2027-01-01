# Can an observer read a future? Can anyone write one?

*Liquid Wood Labs · CER 03 · 1 January 2027 · Conditional argument and exact toy experiment*

Imagine two observers with identical instruments. One knows the future belongs to a list of sixteen candidates. The other wants a device that can identify **any** continuation in the family proposed in the manuscript. The first can, in principle, get away with a single scalar reading. The second can fail even with a million perfectly precise readings.

The difference is who gets to choose first, the experimenter specifying the measurements or the theorist specifying the candidates.

## What the paper supplies

Take the [Smooth futures theorem in Paper I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L3340-L3415) as a hypothesis. This note does not verify the collapse proof. Fix one of the common crossing observers and one parallel rest axis. Let $t=0$ be the crossing and $F_c(t)$ the scalar tidal reading for continuation $c$.

We use the family of smooth extensions indexed by the Hilbert cube $[0,1]^{\mathbb N}$, **before** the paper selects a subfamily of maximal extensions. The argument needs the full cube. We make no claim that an arbitrary subfamily retains its topology.

- At zero all the readings agree to every derivative order.
- In a common early interval $(0,\delta)$, two distinct labels give equal readings only at a locally finite set of times.
- At each fixed time in that interval the sequence of all derivatives, including the value itself, is a topological embedding of the label space. In particular every fixed derivative reading depends continuously on the label.

The [construction varies vacuum data on the new side of the horizon](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L3478-L3525) while preserving the common past. This freedom belongs to the mathematician constructing solutions. The paper's [wave circuit](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L12334-L12337) is part of the collapse argument. It does not hand an observer a dial for the continuation label.

## Three consequences

### 1. One sample can identify any known finite shortlist

Choose a closed time interval of positive length strictly inside $(0,\delta)$. For each pair on the list there are only finitely many times of agreement in that interval. A finite union of finite sets cannot cover the interval. Any remaining time separates the entire list.

For a list of at least two labels, the minimum pairwise gap $g$ at that time is positive. If the templates are known exactly and the absolute measurement error is strictly less than $g/2$, nearest-template decoding works. The argument gives neither a practical sampling time nor a useful lower bound on $g$.

In fact for each fixed pair the smooth difference has every derivative zero at the crossing. By Taylor's theorem it is $o(t^k)$ for every fixed positive integer $k$ as $t$ approaches zero from above. Earlier access can come at an extreme precision cost.

### 2. Every fixed finite continuous readout misses a very different pair

Let $G$ return $m$ real numbers and depend continuously on the full label. For example, take any predetermined finite list of tidal values and derivatives at fixed early times. There exist labels $a,b$ with

$$
G(a)=G(b), \qquad |a_j-b_j|=1\quad\text{for some }j\le m+1.
$$

**Proof.** Vary the first $m+1$ coordinates and hold the tail fixed. For a point $u$ on the unit sphere $S^m$, set those coordinates to

$$
x(u)=\tfrac12\left(\mathbf 1+u/\|u\|_\infty\right).
$$

This maps continuously to the boundary of the cube. Apply the [Borsuk–Ulam theorem](https://math.hmc.edu/funfacts/borsuk-ulam-theorem/) to $u\mapsto G(x(u))$ with the fixed tail understood. Some antipodal pair gives identical outputs. A coordinate attaining the maximum absolute value of $u$ maps to 0 at one point and 1 at the other. That proves the claim.

The unit difference measures separation in the paper’s **labels**. It says nothing about the energy or physical size of a difference in spacetime. The proof covers even exact real measurements, provided the combined readout is continuous. It does not cover arbitrary discontinuous adaptive protocols, or an entire continuous trace treated as one measurement.

### 3. Finite resolution changes the answer again

Fix one positive time, a finite number of label coordinates of interest and a tolerance $\eta>0$. Consider all pairs differing by at least $\eta$ on one of those coordinates. They form a compact subset of the product of two Hilbert cubes. If it is empty the requirement is trivial.

Each such pair differs in some derivative by injectivity of the full sequence. That strict difference persists on an open neighborhood by continuity. Finitely many neighborhoods cover the compact set. Thus finitely many derivative orders suffice to distinguish all such pairs. The maximum absolute gap across those orders has a positive minimum over the set, in fixed normalized units.

This gives a finite noise margin for a prescribed resolution. It does not bound the derivative orders, measurement cost or stability of estimating derivatives from noisy samples. The cost of **which differences the observer needs** is the link back to [CER 01](README.md).

## An exact test with a toy signal

Run [branch_channel.py](branch_channel.py) with Python 3 and assertions enabled. It uses rational arithmetic. This is a finite-dimensional illustration, independent of the Einstein equations.

Take $F_c(t)=0$ for $t\le0$ and for positive dimensionless time use

$$
F_c(t)=2^{-1/t}\sum_{j=0}^{d}c_j t^j,\qquad 0\le c_j\le1.
$$

The envelope makes the crossing smooth with all derivatives zero. After the crossing, a nonzero polynomial difference has only finitely many roots.

| Test | Exact result |
| --- | --- |
| All 16 binary coefficient vectors of length four | At time $1/2$ one reading separates them with minimum gap $1/32$. |
| Continuous coefficients, sample times $1/2,1/3,1/4$ | Two labels agree at every sample despite one coefficient differing by 1. |
| Read that same pair again at $1/5$ | Absolute gap $3/52000$. |

The script constructs collisions for 1 through 12 samples. It multiplies one linear factor per sample time, normalizes the coefficients and places two labels symmetrically around the midpoint of the cube. It increases the available degree with the measurement count. A fixed degree $d$ would allow recovery from $d+1$ distinct positive times by interpolation.

## Where a communication channel would have to enter

Let a sender choose a fair bit $X$. Grant a receiver perfect knowledge of a binary branch $Y$. Write $p_x$ for the probability of branch 1 when the sender deliberately sets input $x$. With no other information, the best one-shot decoding success is

$$
P_{\rm success}=\tfrac12(1+|p_1-p_0|).
$$

This follows by choosing the likelier input for each output. The script enumerates all four deterministic decoders.

| Assumed selection rule | $p_0$ | $p_1$ | Best success |
| --- | ---: | ---: | ---: |
| Always branch 0 | 0 | 0 | 50% |
| Independent fair choice | 1/2 | 1/2 | 50% |
| Input biases the choice | 1/4 | 3/4 | 75% |
| Sender controls the choice | 0 | 1 | 100% |

The manuscript supplies none of these probability laws. Nonuniqueness alone leaves even the probabilities unspecified. Under an uncontrolled choice that can ignore the sender, no bit is guaranteed.

**The fixed-past obstruction.** If the sender lives entirely in the shared past, the sender’s physical settings and actions are part of what is held fixed. Changing the message changes the physical history. One cannot demonstrate an internal transmitter by silently varying both the message and the extension label while claiming identical histories.

An external simulator could stipulate a rule selecting labels. An observer who decodes one would still have no way from that reading alone to establish the origin of the rule. An internal sender would need a family of different preparations, a physical law connecting each preparation to the continuation, and a way to exclude ordinary signal paths. Even a successful transmission would require further evidence to attribute it to anything outside the world.

## What would move this forward?

The next useful quantity is the worst-case gap on a specified physical codebook under finite precision, timing error and a deadline. Can the paper's construction supply a quantitative bound for even two explicitly specified futures? That would turn abstract distinguishability into a detector specification. It would still leave control of the branches as a separate problem.
