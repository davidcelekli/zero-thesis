# Complete sets that balance: a catalogue

This list collects cases where taking *all* of a set gives balance or completeness. It supports T14 in [Foundations](core.md) and section 12 of [Paper 1](../papers/01-everything-sums-to-zero.md). Examples marked ✓ are checked by [check_balance.py](check_balance.py). The others are standard textbook results. Sources are given for the less familiar ones.

"Complete" does not always mean "zero". There are three kinds of result:

| Kind | The whole gives | Example |
|---|---|---|
| **Cancellation** | Zero: each member is undone by the rest | A number and its negative |
| **Evenness** | No favourite: everything is present and nothing stands out | White light |
| **Unity** | One: the parts exactly make up the whole | Probabilities add to 1 |

## The strongest examples

In these, balance needs the *complete* set. Remove one member and it fails.

1. **A full electron shell.** Single *p*, *d* and *f* orbitals have lobes that point in particular directions. Add all the orbitals of a subshell and the result is a perfect sphere ✓ (Unsöld, 1927). Full shells have no net spin and no net orbital motion. This is why neon and argon hardly react: they are *complete*. (A half-full subshell is also spherical, but its spins do not cancel.)
2. **One full family of matter particles.** Take a neutrino, an electron, and an up and a down quark in each of three colours. Their electric charges add to exactly zero ✓. Leave out the three colours and they do not ✓. The Standard Model needs balances of this kind, called *anomaly cancellation*, to be consistent.
3. **A full energy band.** In a crystal, a completely filled band of electrons carries no current, because every motion is matched by an opposite one [1].
4. **The three quark colours.** One red, one green and one blue quark together are colour-neutral, as in every proton. So are a colour and its anticolour. Physicists chose the word "colour" because of the likeness to white light.
5. **The spin singlet.** Two particles can share a state whose total spin is exactly zero. Measured alone, each one gives a random result. Measured along the same direction, they always give opposite results. The whole is definite and balanced, while the parts look random.

## Mathematics

### Cancellation
- Every number with its negative: 0.
- The *n* equally spaced points on a circle around 0 (the *n*-th roots of 1): their sum is 0 for every *n* above 1 ✓.
- The corners of a regular polygon or a Platonic solid, measured from the centre ✓ (two solids checked).
- All directions in space, counted equally: no direction remains.
- One full turn of a sine wave: its average is 0.
- Distances from the average, for any set of numbers ✓.
- Any closed walk: all the steps add up to no movement.
- The outward faces of any closed solid, as arrows sized by area ✓.
- All orderings of two or more things: exactly half are even and half are odd ✓.
- All subsets of a non-empty set: as many have an even number of members as an odd number ✓.
- The Möbius values of all the divisors of any number above 1 ✓.
- The numbers 1 to *p* − 1 on a clock with an odd number *p* of hours ✓.
- **The boundary of a boundary is always zero.** The edge of a surface has no ends of its own. John Wheeler regarded this as a principle beneath both electromagnetism and gravity [2].

### Evenness
- All strings of 0s and 1s of a given length: 0 and 1 are equally common in every place ✓. This is the balance used in our own model (T9).
- All possible outcomes of a fair die: none is favoured.

### Unity
- The probabilities of all possible outcomes: 1.
- A set and everything outside it: the whole.
- sin² + cos² = 1 at every angle.
- The corner gaps of a Platonic solid always add to 720°, whatever its shape ✓. The total belongs to the whole, not to any corner. (Descartes proved this for all convex solids.)
- A complete set of basic directions, such as length, width and height: every direction can be built from them.

## Physics

### Cancellation
- All sound waves, each with its inverse: silence. One wave taken in *every* phase also gives silence ✓.
- All forces inside a closed system: they cancel in pairs, so a system cannot push itself along.
- All momentum in a system, seen from its centre of mass: 0.
- Gravity *inside* a hollow, even shell: the pulls from all sides cancel everywhere, not only at the centre. Electric force inside an evenly charged shell does the same.
- Even pressure on every side of an object: no net force.
- All currents at a junction: what flows in equals what flows out.
- Voltages around a closed loop, when no magnetic field is changing: 0.
- Three-phase electric power: the three balanced currents add to zero at every moment ✓.
- Magnetic field lines through any closed surface: as many leave as enter. No single magnetic pole has ever been confirmed.
- Protons and electrons in an atom: no net charge.
- The locked-in stresses inside toughened glass: pushes and pulls add to zero.
- Any full cycle of an engine: the working gas returns to its starting energy.

### Evenness
- All colours of light: white.
- Light with its waves pointing in all directions equally: unpolarised.
- An equal mix of all the states of a quantum system: no direction or state is preferred.
- Heat at equilibrium: the same temperature everywhere.
- The oldest light in the universe: the same in all directions to about one part in 100,000. The tiny differences became galaxies.
- All outcomes of a broken symmetry together: still symmetrical.

### Unity
- The chances of all results of a quantum measurement: 1.
- A complete set of quantum states: together they leave everything unchanged. Physicists call this the *completeness relation*.
- Total energy in a closed system: it changes form, but the total stays the same.

## Chemistry

- **Mirror molecules.** Many molecules exist in left-handed and right-handed forms. Each twists polarised light one way. An equal mix of both does not twist it at all [3].
- **Acid and base.** A strong acid and a strong base in equal amounts neutralise each other.
- **Salts and crystals.** Positive and negative ions add to zero charge.
- **Electrons in a reaction.** Those lost equal those gained.
- **Oxidation numbers** in a neutral compound: 0.
- **Symmetrical molecules.** In carbon dioxide, methane and boron trifluoride, each bond pulls to one side, but together the pulls cancel.
- **Benzene.** It is not one of its two main drawings but a blend of them, so all six carbon bonds are equal.
- **Energy around a closed cycle of reactions** (Hess's law): 0.
- **Chemical equilibrium.** Forward and backward reactions run at equal rates. Everything moves, yet the whole does not change.
- **Conservation of mass.** All the atoms that go in come out.

## Life and society

- **DNA.** In double-stranded DNA, A equals T and G equals C, because each strand is the complement of the other.
- **Double-entry bookkeeping.** All debits equal all credits.
- **World debt.** Every debt is someone else's asset, so all financial claims add to zero.
- **World trade.** All exports are imports. In practice the recorded figures do not quite match.

## The missing piece behaves like its opposite

This may be the most important pattern in the list.

If a complete set adds to zero, then **everything except one member is exactly that member's inverse**. The proof is one line: if *x* + rest = 0, then rest = −*x*. It was also checked by leaving out each point of a circle in turn ✓.

It is not only arithmetic:

- **Holes in a semiconductor.** A band with one electron missing acts like a single *positive* particle [1]. Transistors depend on this.
- **Atoms.** A subshell with one electron missing behaves like a subshell with one positive "hole".
- **Forces.** If an object is balanced and you remove one push, all the others together act as its exact opposite.
- **Sound.** If all waves together are silence and you take one away, what you hear is its inverse.

**This is the basis for the claim that the world is the self's inverse** (T15 and C11 in [Foundations](core.md)). In general, a remainder and an inverse are different relations (D13). In a balanced whole they coincide.

The claim has a condition and a limit. It holds only for a whole that is balanced. And it holds for totals: the rest of the world, added together, balances a self. No single thing in it has to be the self's opposite or reflection.

## Where it does not work

A list that contains only successes would prove little. These cases do not fit:

- **Matter and antimatter.** The visible universe has a large excess of matter.
- **Mass.** No negative mass is known, so masses only add up.
- **Gravity between ordinary bodies** only pulls. No push cancels it.
- **Entropy.** Its total grows.
- **Life's handedness.** Living things build proteins almost entirely from left-handed amino acids, not from an equal mix.
- **The weak nuclear force** treats left and right differently.
- **All tones at once, in step.** Every frequency played in the *same* phase gives a sharp click, not silence ✓. The phases have to be complete as well as the tones.
- **1 + 2 + 3 + …** The positive numbers without their mirrors grow without end.

## What the list shows, and what it does not

**It shows** that balance follows from completeness wherever the members of a set have mirrors. It also shows that imbalance marks a missing part.

**It does not show** that all these cases share a hidden cause. Many are the same piece of mathematics in different places. In others, such as bookkeeping and trade, the balance is there by definition. And examples chosen because they balance cannot be used to count how often nature balances. Whether reality as a whole is complete remains axiom 1.

## Sources

1. Tong, D. *Applications of Quantum Mechanics*, chapter 4. University of Cambridge lecture notes. [PDF](http://damtp.cam.ac.uk/user/tong/aqm/justfour.pdf)
2. Misner, C. W., Thorne, K. S., & Wheeler, J. A. (1973). *Gravitation*, chapter 15. W. H. Freeman.
3. IUPAC Gold Book, "racemate". [doi:10.1351/goldbook.R05025](https://doi.org/10.1351/goldbook.R05025)

Unsöld, A. (1927). Beiträge zur Quantenmechanik der Atome. *Annalen der Physik*, 82, 355–393. Anomaly cancellation within each family is described, for example, in [arXiv:1205.4483](https://arxiv.org/abs/1205.4483).
