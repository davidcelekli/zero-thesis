# Experiments on the open problems

**Status: first results, December 2026.** Codes refer to [Foundations](core.md). The scripts are [experiments.py](experiments.py) for part G [geometry.py](geometry.py), and for parts H to M [extensions.py](extensions.py). They use fixed random seeds, so every run gives the same figures. Parts A to F can be run separately:

```bash
python3 foundations/experiments.py A
```

## In short

| | Question | Result | For the framework |
|---|---|---|---|
| **A** | Can equal paths produce a 70% chance? (O1) | Yes, if paths are grouped. But strict rules, as first tested, fail | Mixed: H1 needs rules that leave some places open |
| **B** | Can 0/1 paths match quantum theory? (O5) | Not if every possible question already has an answer | Against the simplest reading of a path. The central theorems survive |
| **C** | Does order survive forgetting? (O8) | Yes. What matters is how much recent past is kept | For |
| **D** | Can a self be found from the path alone? (O3) | Only when it is fairly self-contained | Mixed: selves come in degrees |
| **E** | How can there be one shared world if facts are relative? (O5) | Facts that are copied widely look the same to nearly everyone | For |
| **F** | Why is a 70% chance 70%? (O1) | Symmetry and one further condition leave only the quantum rule | For, with one new assumption |
| **G** | Why do questions behave like directions? (O1, O5) | One distinction must form a ball. Two can be joined only in three dimensions | For, with two new assumptions |
| **H** | Can time exist inside a whole that never changes? (O5) | Yes, for a perspective that settles a clock | For, in part. The idea is known |
| **I** | Do shares lead to relativity? (O5) | They give its symmetry, with three dimensions of answers | Suggestive only |
| **J** | Is there another route to three dimensions? (O1) | Yes: only there does every question have its own change | Partly: it needs a new assumption, and free turning |
| **K** | Do simplicity and quantum chances fit? (O2) | Yes, if simplicity ranks laws. No, if it ranks outcomes | Mixed: one reading of H1 is ruled out |
| **L** | Can relations pin down a quality? (O4) | They can fix its position in a set, unless a swap keeps them all | Narrows the question, does not answer it |
| **M** | What should a perspective expect? (O1) | Its shares, if it favours nothing without a reason | Assumed, more than explained |

None of these tests says anything about axiom 1.

## A. Where could a 70% chance come from?

**Counting paths alone fails.** If all paths are equally common, a place is 1 half of the time. Paths with 65–75% ones become vanishingly rare:

| Length of path | 20 | 100 | 1,000 |
|---|---|---|---|
| Share with 65–75% ones | 13% | 0.18% | about 10⁻²¹ |

**Grouping works.** An outcome in the world need not be a single distinction. It can be a *group* of paths. Read the first few places as a number, and call the result "yes" if it is below 70% of the highest value. "Yes" then has a share of 70%, although every path is equally common. Repeat this with new places each time, and nearly all paths show about 70% "yes": 99.95% of them after 1,000 trials. Any chance can be made this way (T16).

This shows that unequal chances do not need unequal paths. It does not explain why nature groups paths as it does. **O1 has become a sharper question: why these groups?**

**Strict rules fail.** The first [simulation](simulation-results.md) used rules in which the remembered past fully *decides* the next place. Suppose a path has no pattern except that 70% of its places are 1. What do such rules expect next?

| True share of 1s | Places seen | Strict rules expect | Open rules expect |
|---|---|---|---|
| 50% | 300 | 50.0% | 50.0% |
| 70% | 30 | 51.2% | 60.4% |
| 70% | 100 | **50.0%** | 68.3% |
| 70% | 300 | **50.0%** | **70.0%** |
| 90% | 300 | **50.0%** | 90.1% |

Strict look-up rules never learn the 70%. That is a clearly wrong prediction, and the framework says that wrong predictions count against H1. The failure belongs to this kind of rule. A richer language of rules could also learn the share, but it was not tested.

**Open rules** repair it. In these, a remembered situation may either decide the next place or leave it open. This agrees with the definition of a rule as a *limit* on what comes later (D23), not a decision. The strict rules were narrower than the definition.

The repair has a cost. Confidence in a perfect pattern grows more slowly. The chance that 0101… continues for 8 more places becomes:

| Places seen | 4 | 8 | 12 | 16 | 24 |
|---|---|---|---|---|---|
| Strict rules | 38% | 91% | 99% | 99.96% | 100% |
| Open rules | 16% | 60% | 81% | 88% | 93% |

An orderly past still makes an orderly future likely. Opposites also remain equally common, as A5 requires.

**A missing symmetry.** Part of the lost confidence can be recovered. In 0101…, "after 0 comes 1" and "after 1 comes 0" are mirror images of a single rule. The program had treated them as two separate facts. Two changes were tested. In the first, a rule may treat opposites alike. In the second, H1 also applies to chances, so that simple shares such as 50:50 are more common than complicated ones.

| 0101… continues for 8 more, after | 8 | 16 | 24 | 40 |
|---|---|---|---|---|
| Open rules | 60% | 88% | 93% | 97.1% |
| + mirror symmetry | 75% | 94% | 97% | 98.7% |
| + simple shares | 55% | 91% | 97% | 99.1% |
| **+ both** | **75%** | **96.8%** | **98.9%** | **99.7%** |

The rules still learn a true 70%, as about 71%. The symmetry helps only patterns that mirror themselves. For 001001…, the chance after 16 places falls slightly, from 75% to 72%. The 99.96% of the strict rules does not return at 16 places, because it came from assuming that nothing is ever left open. The two changes were chosen after seeing the 88%, so they still need a test on new cases.

One caution: the open rules were given the ability to learn a share. The test shows that H1 *can* fit chance and order together. It does not derive chance.

## B. Quantum theory and paths

**Bell's test.** Suppose each path fixes in advance the answer to every question that could be put to two distant particles, and neither particle is affected by the question put to the other. All 16 possible answer sheets were checked. A certain score can never be above 2. No choice of weights can help, because an average cannot exceed the highest score. Quantum theory gives 2.828, and experiments agree that the limit of 2 is broken (Hensen et al., 2015).

**The Mermin square.** Nine yes/no questions about two particles are arranged in a 3 × 3 square. The three questions in any row or column can be asked together, and quantum theory fixes how their answers must combine. All 512 complete answer sheets were checked. **None works.** The best satisfy five of the six lines. There is a short proof (T18).

So a path cannot be a complete list of answers to every *possible* question, unless the answer to a question depends on which others are asked with it.

**What survives.** Now let a perspective settle only questions that can be asked together. There are 115 such perspectives in the square, counting the empty one. No complete sheet lies behind them. Yet:

| Result | In the square |
|---|---|
| Only the empty perspective excludes nothing (T1) | Holds |
| Only the empty perspective equals its own opposite (T2, T8) | Holds |
| The whole adds to zero, and everything outside a perspective is its inverse (T10, T15) | Holds |
| Settling more never includes more (first half of T4) | Holds |
| Including less always means settling more (second half of T4) | **Fails:** two answers can imply a third |
| Perspectives that agree can share a path (T5) | **Fails:** only 618 of 5,178 agreeing pairs can be held together |

The core of the framework, that the state which settles nothing includes everything and is balanced, does not depend on complete paths. The account of a *shared world* did.

**What was changed.** The model has since been rebuilt, so that a path holds only what can be settled together (D20). If implied answers count as settled, T4 holds in full. T5 now says that those who meet agree, and no longer that those who agree can meet. In the square, 186 of 714 agreeing pairs can meet. (The number differs from the table because perspectives that imply the same answers are now counted once.) [check_worlds.py](check_worlds.py) tests the rebuilt theorems on this square and on 300 random systems, and all of them hold. In a control where one possibility was left out, T1 failed, as it should.

These are results about small systems. They do not derive quantum theory.

## C. Forgetting

The path keeps its whole past, but a self may not be able to reach it. Suppose a self has lost the early part of its path and remembers only the last few places. How sure can it be that 0101… will continue for 8 more?

| Forgotten | Remembered | Chance |
|---|---|---|
| none | 16 | 99.96% |
| first 16 | 16 | 99.97% |
| none | 8 | 91.7% |
| first 8 | 8 | 92.9% |
| first 16 | 8 | 92.9% |
| none | 4 | 39.6% |
| first 16 | 4 | 44.8% |

**Losing the distant past costs nothing here.** What matters is the length of the recent past that is kept. Knowing that more time has passed even helps slightly, because strict rules with a short memory settle into a repeat.

This used strict rules with a memory of up to 4 places. It would not hold for rules in which the distant past keeps mattering.

There is also a firm limit. A self that can hold only a limited number of distinctions must, on an endless path, come back to exactly the same state (T17). It could not tell those moments apart from within.

## D. What makes part of a path a self?

The framework says that a self is a part of a path (D14). It does not say *which* parts. One natural idea is that a self is a part that is steered mostly from within.

This was tested on small worlds of six places that change step by step. Each world was built from two groups of three, and then links between the groups were added. A program that did not know the groups looked for the dividing line across which least influence passes. There were 300 worlds in each row.

| Links between the groups | Line found, total influence | Line found, influence per place |
|---|---|---|
| 0 | 100% | 100% |
| 1 | 89% | 99% |
| 2 | 58% | 95% |
| 4 | 7% | 75% |
| 6 | 0% | 34% |

- **A self that is mostly self-contained can be found from the outside.** Nobody has to say where it is.
- **As links grow, the line fades.** With many links, two reasonable measures usually disagree about where it lies.
- **In worlds with no built-in groups, the two measures agreed only 42% of the time.** A "best" line can nearly always be drawn, but it does not mark anything objective.

This suggests that being a self is a matter of degree. It gives a possible test for where a self is, not a reason why it is experienced. The worlds are tiny, and the measure is a simple relative of those used in network science and in Integrated Information Theory.

## E. How a shared world forms

If facts belong to perspectives (C12), why does everyone seem to live in one solid world?

Suppose something has settled in one of two equally common ways. Each small piece of its surroundings, such as a particle of light, carries away a faint copy. Two observers each read *different* pieces, in the best way quantum theory allows. How often do they find the same answer? Here one piece alone is a very poor copy (an overlap of 0.99, where 1 means no copy at all):

| Pieces read by each | 1 | 5 | 20 | 100 | 400 |
|---|---|---|---|---|---|
| Two observers agree | 51% | 55% | 67% | 93% | nearly 100% |
| Ten observers all agree | 0.4% | 1.4% | 9% | 70% | 99.9% |

**Agreement grows out of copying.** Nobody has to share a perspective, and no fixed world has to lie beneath them. This is the idea behind *quantum Darwinism* (Zurek, 2009). Over the whole, both answers remain equally common.

**Only one kind of question is shared in this way.** Suppose the copies are perfect, but both observers ask a different question, turned by an angle from the one that was copied:

| Turned by | 0° | 30° | 60° | 90° |
|---|---|---|---|---|
| They agree | 100% | 88% | 63% | 50% (chance) |

So a common world (D27) is made of the questions that the surroundings have answered many times over. It is solid for those questions, and has nothing to say about others.

This calculation *uses* quantum theory. It shows that relative facts are compatible with a common world. It does not show that facts are relative.

## F. Which chances are possible?

If every outcome is lived, what can "70% likely" mean, and why 70%? In this framework a chance is a *share*: how much of the whole, among the paths open to a perspective, has a given answer. The question is what fixes the shares.

**Counting outcomes fails.** Take a question with a 70:30 chance. Divide the 30 into finer and finer parts, which changes nothing about the 70. A good rule should not notice. Suppose shares follow some power of the quantum *amplitude*:

| Rule | 30 undivided | in 2 parts | in 3 parts | in 10 parts |
|---|---|---|---|---|
| Power 0: count outcomes | 50% | 33% | 25% | 9% |
| Power 1 | 60% | 52% | 47% | 33% |
| **Power 2: the quantum rule** | **70%** | **70%** | **70%** | **70%** |
| Power 3 | 78% | 83% | 86% | 92% |
| Power 4 | 84% | 92% | 94% | 98% |

Only the square holds steady.

**The same holds for a far wider set of rules.** In quantum theory each answer is a direction, and answers that exclude each other are at right angles. Require one thing, called **H2** here: *how common an answer is does not depend on what else is asked with it.* The program took all polynomial rules up to a given degree and counted, exactly, how many independent ones obey H2:

| | Degree 2 | Degree 4 | Degree 6 | Degree 8 | Quantum rule |
|---|---|---|---|---|---|
| Rules available, three answers | 9 | 25 | 49 | 81 | |
| **Rules that survive, three answers** | **6** | **6** | **6** | **6** | **6** |
| Rules that survive, two answers | 3 | 3 | 5 | 5 | 3 |

With three or more possible answers, nothing but the quantum family survives. This agrees with Gleason's theorem (1957), which covers all rules and not only polynomials. With only two answers, other rules slip through, as the theorem also allows. That is not a serious gap, because any real system together with its surroundings has more than two.

**Why 7 in 10?** A 70% answer can be divided into seven equal parts, and the 30% answer into three. Any two of the ten parts can be swapped, and the swap can be undone by acting only on the surroundings. So no part can be more common than another, and "yes" has 7 of 10. The argument is Zurek's (2005). It uses the same idea as A5: exchanging what is symmetrical never changes how common it is.

**Balance alone gives 50:50.** In the square of experiment B, every open question, from every perspective, is forced to be exactly even: 729 cases of 729. In 81 of these the question can be settled along with what is already settled. In the other 648 it can only be asked later, so the result also needs H7. So uneven chances do not come from the whole. They come from the *angle* between what a perspective has settled and what it asks next. A 70% chance is an angle of 33.2° (T21).

### What this does not show

- **It assumes the geometry.** That answers are directions, with exclusion as a right angle, is taken from quantum theory. Experiment G looks at where it comes from.
- **It assumes H2.** There is a reason for it: if H2 failed for distant questions, someone could change how common your answers are by choosing what to ask far away, and could use that to send messages instantly. But a reason is not a proof.
- **Critics doubt all derivations of this kind.** Mohrhoff (2004) argued that Zurek's is circular, and Hemmo and Pitowsky (2007) objected to similar arguments when every outcome occurs. The complaint is that such arguments show which numbers are *consistent*, and not why they should count as *chances*. That objection applies here too.

Experiments support the rule. A direct test with three slits found no sign of the extra interference that other rules would allow, to within about one percent of the ordinary kind (Sinha et al., 2010).

## G. Why do questions behave like directions?

```bash
python3 foundations/geometry.py
```

This one needs the numpy package.

### One distinction

Suppose nothing is left out, no settled state is favoured, and only one question can be settled at a time. Then the possible states form a **ball**. Settled answers are points on its surface, and opposite answers are opposite points. This can be proved in a few lines (T22). The chances then follow from the angle between two points, and they are the quantum ones.

The conditions matter. A "rounded square" leaves nothing out, but some of its states are special. Its chances depend on where you start:

| Angle between what is settled and what is asked | 0° | 30° | 60° | 90° | 120° | 180° |
|---|---|---|---|---|---|---|
| **Ball, from any starting point** | 100% | 93% | 75% | 50% | 25% | 0% |
| Rounded square, starting from a side | 100% | 96% | 59% | 50% | 41% | 0% |
| Rounded square, starting from a corner | 100% | 93% | 91% | 50% | 9% | 0% |

The proof does not say how many dimensions the ball has. A coin is a ball of dimension 1. A quantum distinction, such as the spin of an electron, is a ball of dimension 3.

### Two distinctions

Why 3? Take two balls and ask whether they can be *joined*: gradually turned, as a pair, in a way that is more than turning each alone. No share may ever fall below zero. The program looked at every possible gradual swap.

| Dimension of the ball | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Joinings that pass the first conditions | 0 | 4 | 18 | 48 | 100 | 180 |
| Kind 1 + kind 2 | – | 2 + 2 | 9 + 9 | 24 + 24 | 50 + 50 | 90 + 90 |
| Lowest share with one kind alone | – | −23% | −23% | −23% | −23% | −23% |

There are always two kinds, and they mirror each other. In one, the second part steers the first. In the other, the first steers the second. **Either kind alone gives impossible negative shares.** They have to be mixed, and only in dimension 3 can they be matched with each other (T23). There, the mixture matters:

| Mixture (0° is kind 1, 90° is kind 2) | 0° | 30° | 40° | **45°** | 50° | 60° | 90° |
|---|---|---|---|---|---|---|---|
| Lowest share | −38% | −19% | −7% | **0** | −7% | −19% | −38% |

**Only the equal mixture works.** It is exactly the set of joinings in quantum theory. Its mirror image, at 135°, works too, and is the same theory seen in a mirror. So two distinctions can be joined only if each steers the other in equal measure.

### What this does and does not show

- **From the four conditions of T22:** the ball, and the chances for one distinction. Two of the conditions resemble completeness and balance, but are stronger: *no consistent question is missing*, and *no settled state is favoured over any other*.
- **From two further hypotheses:** the number three. H3 says that a pair has nothing hidden from comparisons of its parts. H4 says that no separation is final. H4 fits the framework well. H3 is less obvious, and there are consistent theories without it.
- **Not new mathematics.** The general theorem is by Masanes, Müller, Pérez-García and Augusiak (2014). Hardy (2001) and others derived quantum theory from principles earlier. What this adds is the reading: which of their conditions correspond to completeness and balance, and which do not.
- **Not all of physics.** This covers one and two distinctions. It says nothing yet about many, or about space, time, energy or particular forces. The three dimensions here are those of a ball of answers. Nothing here shows that they explain the three dimensions of space.

Parts H to M can be run together, or one at a time by letter. They need numpy.

```bash
python3 foundations/extensions.py
```

## H. Can time exist inside a whole that never changes?

The program builds a small whole: a clock with 16 readings, and a system that turns a little with each reading. Then it moves *everything* on by one tick. **The whole stays exactly the same.** Yet for a perspective that has read the clock, the system has turned:

| Clock reading | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Share of "yes" for one question | 100% | 49% | 2% | 18% | 11% | 18% | 65% |
| Same share, clock not read | 33% | 33% | 33% | 33% | 33% | 33% | 33% |

In every part of the whole, the rates of the clock and the system add to **the same constant** (T24, C15). It can be called zero, but that is a convention: with another constant, the whole is just as still. As a control, a "whole" that contained only one moment did change when moved on. Including every moment is what makes it still.

This is the mechanism of Page and Wootters (1983). It assumes a clock. It shows change relative to that clock, not the order in which later moments include earlier ones (D22).

## I. Do shares lead to relativity?

No share can be negative. For one distinction this means that the total share must be at least as large as the length of its direction: a **cone**. The program looked for every gradual change that keeps the edge of the cone, without assuming the answer. In each dimension from 1 to 5 it found the Lorentz transformations, plus one change of overall scale. With three dimensions of answers, that is the symmetry of special relativity (T25). Only the turns among them keep the total share. The rest behave like filters that can fail.

**This should not be oversold.** It is a well-known fact about spin. It concerns answers and not places. It gives no distances, no gravity and no matter.

## J. What does a change leave alone?

In three dimensions, every turn has an axis, and every axis has its own turn. Counting shows that this is special:

| Dimension of the ball | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Turns that keep a given question | 0 | 0 | **1** | 3 | 6 | 10 | 15 |

If each question has exactly one change that leaves it alone (H5), the dimension must be 3 (T26). In physics, what a change leaves alone is energy. So there are two arguments for the number three: *distinctions can be joined* (T23), and *every question has its own change*.

**Both need every rotation to be allowed.** The table counts all rotations. In four dimensions there is a smaller family that can still carry any settled state to any other, and in it every question has exactly one turn that keeps it. The program checks this exception.

## K. Do simplicity and quantum chances fit together?

H1 says that simpler rules are more common. T21 says that quantum chances leave nothing to adjust. Can both hold?

**Ranking laws: yes.** A blend of quantum laws, weighted by simplicity, is itself of the quantum form. The program also let an observer learn an unknown chance of 69.1%, starting with more weight on simpler laws. After 1,000 results it expected 69.1%, give or take half a percent. Not knowing the law never cost more than the length of its description, here 5 binary digits.

**Ranking outcomes: no.** Take six pairs of linked particles, and make joint results with fewer changes more common. Then one side's results shift when the *other* side, however far away, turns its device:

| Strength of the preference for simple outcomes | 0 | 0.1 | 0.5 | 1 |
|---|---|---|---|---|
| Shift on the distant side | 0% | 3% | 14% | 24% |

That would allow instant messages. Favouring simplicity on one side only does not help. Suppose only side A's results are weighted. Then A sees nothing odd, but side B's results shift when A turns its device:

| Strength, on side A only | 0 | 0.1 | 0.5 | 1 |
|---|---|---|---|---|
| Shift in A's own results | 0% | 0% | 0% | 0% |
| Shift on the far side | 0% | 3% | 16% | 29% |

**So H1 should be about laws, and not outcomes** (T27).

## L. Can relations pin down a quality?

Could your red be my green, with every relation between colours unchanged? Only if the colours can be swapped without disturbing any relation (T28).

- On a perfectly even ring of eight qualities there are 16 such swaps. **No quality is pinned down.**
- For eight real colours, with distances taken from a standard scale of perceived difference (CIELAB), there are **none** apart from changing nothing. The nearest is to exchange blue and purple, with an average mismatch of 5.4 units. A difference of about 2.3 is just noticeable. The best swap that moves *every* colour has a mismatch of 32.

So relations may fix the *position* of red in this set. They do not say why red feels as it does, and a different set of qualities could have the same table. That part of O4 is untouched. Finding no exact swap is also what one would expect of almost any eight unequal distances, so the size of the nearest mismatch is the more useful figure. The colours are eight screen colours chosen by hand, and the scale is only a rough model of perception, so this is an illustration and not a measurement.

## M. What should a perspective expect?

If every outcome is lived, why expect the common one? Suppose a 70% answer is divided into seven equal parts and the 30% answer into three. Any two parts can be exchanged without changing anything the perspective has settled. A perspective that favours nothing without a reason (H6) then has no freedom left: it must expect "yes" to degree 7/10 (T29). If it may treat "yes" parts and "no" parts differently, one number is left free, and any chance is allowed.

So the link between share and expectation rests on H6, which is balance applied to expectation. The program only solves the equations that H6 gives. It is an illustration and not a test. Unequal parts can be made equal only with the help of the surroundings, and that needs one more assumption (T29). Critics such as Price (2008) reply that symmetry cannot settle what to expect when everything happens. That disagreement remains.

## How it was checked

- **A.** Both kinds of weighting were rebuilt separately for every path of 6 places. They agreed to within a few parts in a million. Allowing strict rules a memory of 40 places instead of 12 did not change their failure.
- **B.** The six line rules were calculated from the quantum operators themselves. The number of perspectives was also counted by hand.
- **C.** A second, slower program gave identical counts for memories of up to 3 places.
- **D.** Influence was calculated by two different formulas, with the same result.
- **E.** The formula was compared with a calculation from the full quantum state, for every entry in the first table.
- **F.** The counts of surviving rules use exact whole-number arithmetic, so no rounding is involved. They match the number that Gleason's theorem predicts.
- **G.** The first conditions leave a very clear gap between swaps that pass and swaps that fail. The joinings for dimension 3 were compared with those calculated from the quantum operators, and they match. A first version of the program let joinings through in every dimension, because it left out two conditions: that the even state stays as it is, and that every swap can be undone. The failure of one kind alone was also proved by hand.
- **H to M.** Each has a control that should fail, and does: a whole with one moment, dimensions other than three, zero preference for simple outcomes, an even ring, an expectation that may take sides, a clock with a different rate, and a smaller family of rotations in four dimensions. The colour formula was checked on the distance from black to white, which must be 100.

## References

- Clauser, J. F., Horne, M. A., Shimony, A., & Holt, R. A. (1969). Proposed experiment to test local hidden-variable theories. *Physical Review Letters*, 23, 880–884.
- Gleason, A. M. (1957). Measures on the closed subspaces of a Hilbert space. *Journal of Mathematics and Mechanics*, 6, 885–893.
- Hardy, L. (2001). Quantum theory from five reasonable axioms. [arXiv:quant-ph/0101012](https://arxiv.org/abs/quant-ph/0101012)
- Hemmo, M., & Pitowsky, I. (2007). Quantum probability and many worlds. *Studies in History and Philosophy of Modern Physics*, 38, 333–350.
- Hensen, B., et al. (2015). Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres. *Nature*, 526, 682–686.
- Masanes, Ll., Müller, M. P., Pérez-García, D., & Augusiak, R. (2014). Entanglement and the three-dimensionality of the Bloch ball. *Journal of Mathematical Physics*, 55, 122203. [arXiv:1111.4060](https://arxiv.org/abs/1111.4060)
- Mermin, N. D. (1990). Simple unified form for the major no-hidden-variables theorems. *Physical Review Letters*, 65, 3373–3376.
- Mohrhoff, U. (2004). Probabilities from envariance? [arXiv:quant-ph/0401180](https://arxiv.org/abs/quant-ph/0401180)
- Page, D. N., & Wootters, W. K. (1983). Evolution without evolution: dynamics described by stationary observables. *Physical Review D*, 27, 2885–2892.
- Price, H. (2008). Decisions, decisions, decisions: can Savage salvage Everettian probability? [arXiv:0802.1390](https://arxiv.org/abs/0802.1390)
- Sinha, U., et al. (2010). Ruling out multi-order interference in quantum mechanics. *Science*, 329, 418–421.
- Zurek, W. H. (2005). Probabilities from entanglement, Born's rule from envariance. *Physical Review A*, 71, 052105.
- Zurek, W. H. (2009). Quantum Darwinism. *Nature Physics*, 5, 181–188.
