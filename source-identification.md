# Can a message reveal which side of reality sent it?

*Liquid Wood Labs · CER 04 · 1 January 2027 · Finite model, proof and reproducible experiment*

A tidal detector spells **Hello**. You ask it a question. It answers correctly. You change your next question depending on its answer, and it keeps up.

What have you learned about the sender?

[CER 03](branch-selection.md) separated the ability to read a continuation from the ability to select one. Here we grant a readable response and ask how far an experiment can locate its source. We can put a price on reproducing the conversation inside the world. We cannot infer an outside sender from the conversation alone.

## 1. A message needs a test fixed in advance

If the next 40 bits are independent fair flips, the chance of exactly the five ASCII bytes for “Hello” is $2^{-40}$ **when the word, decoder, start time and length were chosen in advance**. Search many windows, languages and encodings after seeing the data and that calculation no longer applies. A preprogrammed greeting also passes the test every time.

A better experiment makes the next question depend on something the responder may have forgotten.

## 2. The delayed question

1. Show the candidate responder a uniformly random four-bit word $X$. The verifier privately keeps the answer key.
2. Close access to the word. Under the model being tested, at most $M$ distinguishable classical states carrying information about $X$ survive on the responder’s side. Count every available record, including the environment.
3. Only now draw an independent uniform index $J$ from the four positions. Ask for the bit $X_J$.
4. Read one answer by a fixed deadline. Count missing answers as failures. Score every trial, including the inconvenient ones.

The timing matters. If the index is known in step 1, the responder can retain just the requested bit. If anything can consult the original word after step 3 and send a single bit back, it can also answer perfectly.

This is a classical random access coding exercise applied to CER. The novelty question for us is what the exercise can identify about a proposed physical interface. We claim no priority for the coding method.

## 3. The exact cost of answering

With a fixed memory state, a deterministic decoder has four possible questions. Its four answers form a word $y$. For a given challenge $x$, the best encoder stores the state whose answer word differs from $x$ in the fewest positions. Let $d$ count those positions.

$$
P^*(M)=1-\frac{1}{64}\min_{1\le |C|\le M}\sum_{x\in\{0,1\}^4}\min_{y\in C}d(x,y).
$$

The 64 cases are sixteen words times four equally likely questions. Fixing any shared or private random tapes independent of the challenge and question leaves a deterministic protocol. Averaging over tapes cannot beat the best fixed choice. The index must remain unpredictable to the encoder.

[The executable test](source_test.py) checks all 65,535 nonempty sets of distinct answer words. Repeated words cannot help. Adding an unused word cannot hurt, so checking sets of exactly $M$ suffices for a budget of at most $M$ states.

| Retained bits | Available states | Best correct answers out of 64 | Accuracy |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 32 | 50% |
| 1 | 2 | 44 | 68.75% |
| 2 | 4 | 52 | 81.25% |
| 3 | 8 | 56 | 87.5% |
| 4 | 16 | 64 | 100% |

One optimal single-bit strategy is surprisingly asymmetric. Remember the majority of three positions. Use it to answer any of those three questions, and always guess zero for the fourth. Accuracy is $(3/4)(3/4)+(1/4)(1/2)=11/16$. Simply remembering one of the four positions would score 62.5%.

For perfect worst-case recovery of $n$ arbitrary bits, any two different words must leave different states. Some later question separates them. Thus $2^n$ states are necessary and storing the word is sufficient. A single answer bit can force a much larger memory commitment **before the question is known**.

### A result that would change our minds

Precommit to 32 trials. Under the two-state model, if each trial uses fresh independent draws and the same bound holds conditional on the entire previous transcript, the chance of a perfect run is at most

$$
(11/16)^{32}\approx 0.000006205.
$$

That is about one in 161,000. It is a bound on a specified event under a specified model. It gives no posterior probability for a simulator. Repeated restarts until one run succeeds invalidate the stated test.

## 4. Three mechanisms, one transcript

| Mechanism | How it gets the answer |
| --- | --- |
| Parent archive | An outside process reads the archived word when it sees the index. |
| Internal register | An ordinary device inside the world keeps all four bits. |
| Late access | The responder retains nothing about the word. Another path supplies the requested bit after the index arrives. |

All three can return exactly $X_J$. The code compares every deterministic depth-two policy in a small interface. Pick a first word and index, then pick the second pair separately for each possible first answer. All $64^3=262,144$ policies produce identical transcripts across the three implementations. These policies test equivalence. They do not all satisfy the randomized scoring protocol.

**Why even adaptive interrogation can fail.** Suppose two mechanisms give the same conditional distribution of the next observable response for every reachable history and every allowed intervention. Start both experiments with the same empty transcript. Equal history distributions and the same questioning policy give equal distributions of the next question. The assumed response laws give equal distributions of the extended transcript. Induction covers any finite number of rounds, including a decision to stop based on the record.

This is a statement about a specified interface. If timing, energy, noise or side effects are observable, include them in the response. Equality of answer bits alone then stops being sufficient. For a finite test with finitely many possible transcripts, an unrestricted internal lookup table with access to the interaction history can reproduce the external response probabilities, assuming it can sample them. The table may be prohibitively expensive. That expense is exactly what CER can investigate.

## 5. Put the signal back into the detector

Use two toy traces that agree through the crossing, including every derivative. For dimensionless time $t>0$, set

$$
F_b(t)=(2b-1)2^{-1/t},\qquad b\in\{0,1\},
$$

and set both to zero at and before the crossing. Suppose absolute error is bounded by $2^{-10}$, sample time is exact and the baseline is known. At $t=1/k$ with positive integer $k$, the two error intervals are disjoint precisely when $k<10$. At $k=10$, either bit can produce a reading of zero.

A perfect sender can therefore fail an early test because the receiver cannot resolve the answer. Conversely, if observation noise depends on the hidden word, the detector may supply an extra path around the memory budget.

These are invented traces. The [smooth futures theorem discussed in CER 03](branch-selection.md#what-the-paper-supplies) supplies no such calibrated detector, repeatable crossings, writable labels, probability law or ability to send questions through a horizon. Varying a physical challenge also varies the past. This experiment compares separate preparations. It cannot turn a family with one fixed past into a transmitter.

## 6. Change what the inhabitants can do

In a second toy experiment, let the verifier erase the responder’s local register after showing the word and before giving the index. The test zeroes exactly that register. It compares all 64 inputs with and without erasure.

| Where the responder stores the word | Ordinary questioning | After local erasure |
| --- | ---: | ---: |
| Local register | 100% | 50% |
| Parent archive | 100% | 100% |
| Protected register inside the world | 100% | 100% |

The intervention separates two mechanisms that previously looked identical. Add a protected register inside the world and the ambiguity returns. The script checks that the protected register and parent archive agree on every individual answer in both conditions.

The host knows which memory the erasure reached. The residents need independent grounds to trust that boundary. Even perfect recall after erasure establishes only that some information survived outside the erased register, given the protocol assumptions. Outside a register is a long way from outside a universe.

**Which records must survive, or which paths must remain open, for a world to keep answering its inhabitants?** That question survives uncertainty about the world’s origin.

## Reproduce

Run `python3 source_test.py` with Python 3.10 or later. No dependencies or network access are required. The script prints witness decoders, checks the exact scores, compares the three devices and verifies the detector threshold and erasure results.
