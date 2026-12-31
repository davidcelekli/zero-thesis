# Simulation: memory rules on 0/1 paths

**Status: first results, December 2026.** They are included in the papers. H1 remains a hypothesis. Codes refer to [Foundations](core.md). The script is [simulation.py](simulation.py). It lists every rule in a stated range and uses no random numbers, so anyone can repeat it:

```bash
python3 foundations/simulation.py
```

## In short

1. **Memory makes pattern.** The golden ratio appears at the very first step of memory, but it is one pattern among many.
2. **Memory alone does not make the future orderly.** If all paths are equally common, a perfectly orderly past says nothing about what comes next.
3. **Weighting by simplicity (H1) does make an orderly future likely.** It is enough, but it is not the only way.
4. **This does not show that H1 is true.** It shows what would follow if it were.

## Part 1. What different kinds of memory produce

### Memory as a limit

The last *k* places decide what *may* come next, but not what *will*. "Growth" is how fast the number of possible paths multiplies with each step. It is 1 when there is almost no freedom and 2 when there is no limit.

| Memory | Rules | Paths die out | Growth 1 | Golden growth | Other growth | No limit |
|---|---|---|---|---|---|---|
| 1 place | 16 | 3 | 10 | **2** | 0 | 1 |
| 2 places | 256 | 39 | 166 | 16 | 34 | 1 |
| 3 places | 65,536 | 8,023 | 44,174 | 680 | 12,658 | 1 |

**With one place of memory, the golden ratio is the only growth rate between no freedom and complete freedom.** The two rules are "no 11" and its exact opposite, "no 00". All 16 rules were checked, and there is a short proof (T13).

With more memory the golden ratio loses that place. There are 7 in-between rates with two places of memory and 167 with three. Golden rules fall from 12.5% of all rules to 1.0%.

### Short memory that fixes the next step

If the last *k* places fully decide the next one, every path ends up repeating, with a repeat no longer than 2ᵏ. There are only 2ᵏ possible memories, so one must come back. **Short, strict memory can never produce lasting novelty.**

### Memory of the whole past

Here a path grows by re-reading itself, as A4 suggests. It reads a place, adds one short block for a 0 or another for a 1, moves on, and repeats. There are 17,298 such rules with blocks of up to 4 places.

| Outcome | Rules treated alike | Weighted by simplicity |
|---|---|---|
| Stops: the memory runs out | 13.5% | 70.7% |
| Settles into a repeat | 32.4% | 22.5% |
| Ordered, but never repeats | 50.0% | 6.5% |
| Irregular | 4.1% | 0.2% |
| *Golden (part of the "ordered" row)* | *0.6%* | *1.1%* |

- The rule 0→01, 1→0 gives the Fibonacci pattern. Sixteen pairs of blocks give golden growth.
- When every place is read in turn, no path was irregular. Irregular paths appeared only when the rule **skips** places, so part of the past is never read.
- The shortest irregular rule reads every second place, with 0→1 and 1→110. In irregular paths, changing the first place typically changes about 46% of the later ones, close to the 50% expected of unrelated paths.
- "Irregular" is not "random". These paths still follow a short rule. By T12, most paths follow none.

## Part 2. Does an orderly past make an orderly future likely?

The table gives the chance that the pattern 0101… continues for 8 more places. Pure chance is 0.4%. Except in the first row, half of the total weight is given to paths that follow no rule.

| How paths are weighted | After 4 places | After 8 | After 12 | After 16 | After 24 |
|---|---|---|---|---|---|
| All paths equally common | 0.4% | 0.4% | 0.4% | 0.4% | 0.4% |
| All rules alike, memory up to 4 | 13% | 80% | 98% | 99.9% | 100% |
| All rules alike, memory up to 10 | 0.4% | 3% | 50% | 94% | 100% |
| All rules alike, memory up to 20 | 0.4% | 0.4% | 0.4% | 1.0% | 80% |
| **Simplicity (H1), memory up to 40** | **38%** | **91%** | **99%** | **99.96%** | **100%** |

What this shows:

- **Order needs more than A4.** With all paths equal, order never carries forward.
- **A5 alone is not enough.** "Some are more common" is true in every row but the first. Whether order carries forward depends on *which* are more common.
- **Simplicity is enough, but not strictly necessary.** Treating all rules alike also works if memory has a fixed limit and the past is longer than that limit. As the limit grows, that order disappears. Simplicity needs no limit.
- **The preference must be strong enough.** In this set of rules, a preference even slightly weaker than H1 fails once memory may be long. Stronger ones work.
- **Order survives even if rule-following is rare.** If all but one in a million of the weight goes to paths with no rule, an orderly past of 28 places is still enough for 90% confidence.
- **It is not only true of chosen examples.** Among all 16,384 pasts of 14 places, the 48 simplest hold about 47% of the weight, and their next place is predictable. For most of the others, the next place stays close to 50:50.

The balance in A5 also holds: every past was exactly as common as its opposite.

### The same test in a second set of rules

With the re-reading rules, the 0101… pattern gives almost the same figures under simplicity: 35%, 92%, 99%, 99.97% and 100%.

The Fibonacci path shows an important difference. After 16 places, the chance that it continues is 99.5% with re-reading rules and 0.4% with look-up rules, because no short look-up table can produce it. **What counts as simple depends on the kind of rule allowed.** The framework does not yet say which kind is right.

## A limit found later

The rules in Part 2 decide every next place. A later [experiment](experiments.md) showed that such look-up rules cannot learn a chance such as 70%. Rules that may leave a place open can. With them, order still carries forward, but more slowly: after 16 places, the 0101… pattern continues with a chance of 88% and not 99.96%.

## What this does not show

- That our world weights paths by simplicity. The step from "simple rules are common" to "simple patterns continue" is partly built into H1.
- Why paths should be weighted this way (O2), or why probabilities have the values they do (O1).
- Anything about consciousness, or about physical space, plants or particles. These are strings of 0s and 1s.
- What happens with longer blocks or longer memories than those listed.

## How it was checked

- The weights were compared with a direct count of every look-up rule of memory 0, 1 and 2.
- Growth rates were compared with direct counts for all 256 rules of memory 2.
- Known cases (Fibonacci, 0101…, Thue–Morse) are tested each time the script starts.
- Two errors were found and fixed. The first measure of irregularity missed every irregular path. An early test for repeats wrongly filed the Fibonacci rule as repeating.
- "Repeats", "ordered" and "irregular" are judged from paths of 4,096 places, with repeats confirmed on 32,768. A few rules near the border could be misplaced. "Irregular" means that the number of different words grows faster than the square of their length, the known ceiling when every place is read (Ehrenfeucht, Lee & Rozenberg, 1975, *Theoretical Computer Science*, 1, 59–75).
