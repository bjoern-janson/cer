# How do you discover a sense you lack?

*Liquid Wood Labs · CER 05 · 1 January 2027 · Synthetic experiment*

Imagine that a creature can touch an object twice and recognize that it is the same object. It has eight instruments. Each one, by itself, produces a stream of perfectly uninformative symbols about a property the creature has never encountered.

What could prompt it to invent a new sense?

Give it one expectation about the world. **Something about an object might survive a change in how it appears.**

[CER 04](source-identification.md) gave the observer a question and a known way to read the answer. Here the observer must find a useful pair of instruments, discover which combinations of readings mean the same thing and use those distinctions on fresh objects. It never sees the hidden labels. We then ask whether it has learned something about the objects or about its own equipment.

## What the observer gets for free

It knows how to keep track of the same item during calibration, how to synchronize two instruments and how to try all 28 pairs. It knows each port returns one of four symbols. Each exposure uses exactly one pair. This is a search over a supplied experimental repertoire. Inventing a new physical detector remains open.

The observer receives two readings per item for each candidate pair. It has no class count, answer table, privileged pair or examples labeled with the hidden property. A later blind matching task measures usefulness. Its answers never train the observer.

## A world with an invisible property

Each object gets one of four equally likely states. The experimenter hides a relationship in one pair of ports. Here is a possible unshuffled relationship. A row is the first instrument’s symbol, a column is the second’s and a letter is the hidden state.

| First / second | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| 0 | A | B | C | D |
| 1 | B | C | D | A |
| 2 | C | D | A | B |
| 3 | D | A | B | C |

When shown an A, the active pair returns a uniformly chosen cell containing A. The cell is drawn afresh on every exposure. The experimenter permutes the rows, columns and state names and chooses a new active pair for each world. Inactive pairs produce independent uniform symbols.

Every letter appears once in every row and column. Therefore either instrument alone has exactly the same distribution in every state, even over repeated independent exposures. More surprisingly, **even the active pair looks uniformly random across fresh objects**. All sixteen cells are equally likely. A histogram of unrelated encounters cannot identify the pair.

Revisiting an object changes the experiment. Two different cells that keep appearing on the same item give the observer a reason to group them.

## Building the sense

For each instrument pair, draw sixteen dots, one per possible joint reading. Connect two dots whenever they occurred on successive views of the same item. Treat each connected group as one candidate percept. This gives a partition without specifying how many groups should exist.

Choose the pair that leaves the most ordered pairs of cells in different groups. For group sizes $s_i$ the score is $16^2-\sum_i s_i^2$. Ties go to the first pair in enumeration order. The score favors many distinctions and can be fooled by insufficient evidence. Freeze the chosen instrument and partition before testing.

Show a fresh reference item and two options in random order. One repeats the item. The other is an independent draw that can happen to share the same state. Pick the sole option in the reference group, guessing fairly on ties or no match.

Even a perfect noiseless sense succeeds only $3/4+(1/4)(1/2)=7/8$ of the time on average. It sees a property shared by objects. It cannot recognize individual identity within a class.

## The trap

We run three worlds under matched seeds.

- **Object.** The state follows the object when it moves to an independently assigned station.
- **Station.** The state belongs to the measuring station. During training and ordinary testing an item returns to its original station. In the transfer test we reassign the station independently.
- **Null.** Every exposure draws a fresh state. No property persists.

Object and station worlds generate identical calibration records and ordinary test observations under matched seeds. No analysis of those records alone can locate the property. The reassignment breaks that equivalence by changing what stays together. A different hidden feature that also follows the object could still explain success.

## Results

Each run uses 100 independently seeded worlds per condition. In each world we test 64 fresh choices per condition after calibration. The first run uses offset 0. The second uses offset 50000, with the rules frozen. Percentages pool 6,400 choices per column. Exact recovery means the selected pair is correct and every pair of cells is grouped or separated correctly, ignoring the names of the groups.

### Clean calibration

With 96 paired examples per instrument pair, the observer recovered the whole partition in all 100 object worlds in each run. That used 28 × 96 × 2 = 5,376 joint exposures per world.

| Hidden source | Original station, run 1 | Reassigned, run 1 | Original station, run 2 | Reassigned, run 2 |
| --- | ---: | ---: | ---: | ---: |
| Object | 88.00% | 87.58% | 87.64% | 87.27% |
| Station | 88.00% | 50.94% | 87.64% | 48.36% |
| Null | 49.72% | 49.41% | 50.20% | 50.64% |

Useful discrimination arrived before a complete reconstruction. With only 32 examples per pair, the instrument choice was correct in every clean object world across both runs. Exact partitions appeared in just 40 and 53 worlds respectively. Transfer accuracy was already 84.47% and 84.94%.

### When more observation destroys the sense

Replace an active reading with a fresh uniform pair with probability 5% per exposure, including at test time. The original rule trusts every link forever. One faulty observation can join two entire groups. With sufficiently many independent examples, every possible link will eventually occur and the partition collapses to a single group.

After observing the failure, we added a second rule. Require each unordered link to occur in at least 1% of all calibration examples for that pair. At 384 examples this takes four occurrences. This threshold is specific to the toy distribution. Rare genuine links could be discarded in another world.

| Object world, 5% faults | Exact partitions, run 1 / 2 | Reassigned accuracy, run 1 / 2 |
| --- | ---: | ---: |
| 96 examples, trust every link | 0 / 0 | 51.20% / 53.67% |
| 384 examples, trust every link | 0 / 0 | 49.45% / 50.64% |
| 384 examples, require repeated links | 96 / 100 | 84.80% / 83.92% |

Under the revised rule the reassigned station controls scored 51.16% and 49.61%. Null controls scored 48.86% and 50.25%. Repetition repairs a noise problem. It cannot resolve the confound between station and object without an intervention.

## What was discovered?

The observer acquired an operational distinction. It can sort previously unseen objects by a property that no individual instrument can detect, without a teacher naming that property. The important prior was the ability to encounter the same object twice. If every encounter had involved an unrelated object, even the right instruments would have produced the same data distribution as the null world.

This is a finite example of learning what to measure. It establishes nothing about undiscovered forces, subjective experience or the origin of the world. The evaluator planted the regularity, supplied the ports and chose the intervention. A real observer might have to invent all three parts of the experiment.

**The next difficulty is circular. How do you learn which readings belong to the same thing when your missing sense is exactly what would let you recognize it again?**

## Reproduce

Run [discover_observable.py](discover_observable.py) with Python 3.10 or later, standard library only. The [recorded output](observable-results.txt) was produced with Python 3.12.16.

```sh
python3 discover_observable.py
python3 discover_observable.py 50000
```

The script checks single-port blindness, enumerates the ideal matching score and verifies the false-link failure. In the logs, n counts repeated pairs per candidate, active and exact are world counts, and kept and moved refer to the station assignments. Pass counts use at least 48 correct out of 64, a descriptive threshold with a single-test fair-guess tail of about 0.000039. The multiple conditions share seeds and should not be treated as independent replications within a run.
