# Completeness and Perspective: A Formal Model

**David Celekli**
*With AI-assisted research and synthesis*

*Paper 2 of 4 in the series "The Complete State". Previously titled "Awareness as Symmetry-Breaking Function".*

---

> *"Draw a distinction."*
> George Spencer-Brown, *Laws of Form*

---

## Abstract

This paper gives a formal model of one claim: that a complete, undivided consciousness appears as endless limited perspectives without ever being divided. The model uses standard mathematics. A perspective settles finitely many two-valued questions and leaves the rest open. A path is as much as can be settled together. Not every question can be, so facts belong to perspectives and not to the whole. Three results follow. First, the description that settles nothing is exactly the one that includes everything, which gives a precise sense in which "everything" and "nothing" are one state. Second, every distinction limits what is included, so separation is limitation and not addition. Third, the symmetry of the whole is never broken: it only looks broken from within a single path. The paper also shows what the model cannot do. It does not prove that reality is conscious, which is an axiom. It does not explain why our world is orderly, or how one shared path contains many viewpoints. For a single two-valued question, the quantum rule for probabilities follows from four conditions, two of which are stronger relatives of completeness and balance. For two questions, two further hypotheses single out quantum theory among worlds of other dimensions. An earlier form of the model, in which every question had an answer on every path, conflicts with quantum theory. This version has been rebuilt to remove that conflict. This version withdraws several claims made in the first edition, which are listed in section 9.

**Keywords:** consciousness, idealism, distinction, perspective, symmetry, Cantor space, Laws of Form, Lawvere's theorem, plenitude, algorithmic information

---

## 1. Introduction

Suppose there is a complete state: one that lacks nothing. It would have no boundary, because a boundary would leave something out. It would favour nothing, because favouring one thing would set it apart from the rest. Described by what it *includes*, it is everything. Described by what is *set apart* in it, it is nothing.

"Nothing" here does not mean absence, an empty void or an empty container. It is a completeness, as it was in the first edition. It means a state in which no thing has been separated from any other.

This series takes that state to be consciousness. The assumption is stated openly as an axiom, and this paper does not try to prove it. The question here is narrower: **can the idea be stated precisely, without contradiction, and what follows if it is?**

Throughout, letters and numbers in brackets refer to the numbered statements in [Foundations](../foundations/core.md). **Axioms** (A) are assumed. **Definitions** (D) fix the meaning of words. **Theorems** (T) are proved mathematics about the model. **Consequences** (C) follow from the axioms by argument. **Open problems** (O) are unsolved.

### The five axioms

1. **Consciousness.** There is a complete state, and it is consciousness (A1).
2. **Living.** A perspective is included in the complete state only by being lived (A2).
3. **Distinction.** Every separation can be resolved into two-valued distinctions: this or not this, 1 or 0 (A3).
4. **Memory.** Along a path, distinctions accumulate, and each later moment must agree with the earlier ones (A4).
5. **Weight.** Every path is lived, but some kinds of path are more common than others. Exchanging opposites never changes how common a path is (A5).

---

## 2. Distinction

### 2.1 One distinction is enough for logic

George Spencer-Brown's *Laws of Form* (1969) starts from a single instruction: draw a distinction. A distinction divides a space into a marked side and an unmarked side. From this one idea, Spencer-Brown builds a calculus equivalent to Boolean algebra, and so to the logic of *and*, *or* and *not*.

This supports axiom 3. A two-valued distinction is enough to build all of propositional logic, and any finite set of alternatives can be encoded in such distinctions. It does not show that all of mathematics follows from one distinction. Arithmetic, for example, needs more.

### 2.2 Two laws

The calculus rests on two laws:

- **Calling.** Making the same distinction twice is the same as making it once.
- **Crossing.** Crossing a boundary and then crossing it again returns you to where you began.

The first says that a distinction adds nothing by being repeated. The second says that it can be undone. Both hold in the model below.

### 2.3 A form that refers to itself

Spencer-Brown also considers a form that re-enters its own space, so that it is defined in terms of itself. Take the equation *x = not x*. Neither 1 nor 0 solves it.

There are two ways to respond. One is to let the value alternate: 1, 0, 1, 0, and so on. The other is to add a third value, *undetermined*, written ⊥, as Varela (1975) did in extending the calculus. Then *not* ⊥ is ⊥, and the equation has a solution.

The second reading matters here. The only value equal to its own opposite is the one in which nothing has been settled (T8).

Spencer-Brown wrote that "a universe comes into being when a space is severed or taken apart" (1979 edition, prefatory note). That is a good image for this paper. It is not evidence for it.

### 2.4 Three kinds of opposite

The first edition said that every distinction creates a thing and its "inverse complement". That ran three different relations together (D13):

| Kind | Relation | Together they give | Example |
|---|---|---|---|
| **Alternatives** | this / not this | the possibility before the choice | heads / tails |
| **Remainder** | a part / all the rest | the whole | self / world |
| **Inverses** | *a* / −*a* | zero | +1 / −1 |

Spencer-Brown's marked and unmarked sides are alternatives. A set and its complement are a part and its remainder. A number and its negative are inverses. In general, only the third pair adds up to zero.

This matters most for self and world. The world is what remains once a self has been marked out (D15). A remainder is not always an inverse. But **in a balanced whole it is**, and section 5 shows that the complete state is such a whole.

---

## 3. The model

### 3.1 Questions, perspectives and paths

- A **question** is a distinction that could be drawn, with two opposite answers. Asking again later is a new question.
- Some questions can be settled together, and some cannot.
- A **perspective** settles one or more questions, always finitely many, and leaves the rest undetermined. Answers that follow from the ones it has count as settled too.
- A **path** is as much as can be settled together, with nothing more to add. The set of all paths is *X*.
- For a perspective *p*, **C(p)** is the set of all paths that contain *p*. It is everything still possible from there.
- The **empty perspective ∅** settles nothing. It is the limiting case, and it stands for the whole.

A path is not a list of answers to every possible question. Questions that it leaves out have no hidden answer on it. Section 8.1 explains why this matters.

Two conditions come from the axioms. **Completeness:** whatever can be settled one way can also be settled the other way, on some path. **Balance:** for every question there is an *allowed swap*, an exchange of opposites that reverses it and turns every path into a path. Which swaps are allowed is part of the description of a system. In the simple case below, one is enough: the *mirror*, which exchanges every 0 and 1 at once.

**The simple case.** If all questions can be settled together, and none implies another, a path is an infinite sequence of 0s and 1s. For example, let *p* settle the first place as 1 and the third as 0. Then C(p) contains every path of the form 1 _ 0 _ _ _ … The simple case also describes the *record* along a single path: the first thing settled, then the second, and so on. Sections 3.5 and 7 use it.

The simple case is known in mathematics as Cantor space. Markus Müller (2020) uses finite strings of 0s and 1s, including an empty one, to represent the states of observers. The general case is close to work by Abramsky and Brandenburger (2011) on answers that fit together locally but not globally. The mathematics is not new. What this paper adds is a way of reading it.

### 3.2 Everything and nothing coincide

**Theorem (T1).** C(p) contains every path exactly when *p* settles nothing.

*Proof.* If *p* settles nothing, every path contains it. If *p* settles even one question, then by completeness some path has the opposite answer, and that path is excluded. ∎

The first edition treated "everything is nothing" as a true contradiction. In this model it is not a contradiction at all. The two words describe one state in two ways: by what it includes (all of *X*) and by what it sets apart (no thing). The theorem shows that these two descriptions fit together. It does not prove that such a state exists.

### 3.3 Only the whole is balanced

Balance is defined as symmetry: being unchanged when opposites are exchanged (D6).

**Theorem (T2).** C(p) is unchanged by every allowed swap exactly when *p* settles nothing.

*Proof.* If *p* settles a question, some allowed swap reverses the answer. It turns C(p) into a set with no paths in common with it. If *p* settles nothing, C(p) is *X*, and every allowed swap maps *X* onto itself. ∎

A related result holds in ordinary logic. In a Boolean algebra, 0 equals 1 only if the algebra has a single element, and only there can anything equal its own opposite (T3). Where there are no distinctions, there is no difference between yes and no.

### 3.4 To distinguish is to limit

**Theorem (T4).** A perspective *q* settles everything that *p* settles exactly when C(q) lies within C(p).

The more a perspective settles, the less it includes. Separation therefore adds nothing to the whole. It limits what appears. Spinoza made the same point in his remark that determination is negation.

### 3.5 Endless division without loss

**Theorem (T6, simple case).** For every perspective *p*, the set C(p) has the same form as *X*.

*Proof.* Remove the finitely many places that *p* settles. What is left of each path is again an infinite sequence of 0s and 1s, and every such sequence occurs exactly once. ∎

So the whole can be divided without end, and what is open to each part is as rich as the whole. This gives an exact meaning to the claim that consciousness can split itself infinitely without being used up.

---

## 4. Why there are many perspectives

### 4.1 Separation needs no cause

Why would a complete state appear as limited perspectives at all? The answer proposed here is that completeness requires it. A complete state lacks no possible perspective (D2). If limited perspectives were missing, something would be lacking. Completeness therefore includes incompleteness within it (C3).

How is the whole itself lived? Not as one more experiencer beside the others. It is one consciousness, lived *as* every perspective, and whole because none is missing (D28). Perspectives are its limits, not pieces from which it is assembled.

**Theorem (T31).** No perspective contains all the others. And if any single path is left out, what remains is no longer balanced.

*Proof.* Two perspectives can settle the same question in opposite ways, and nothing that can be held together includes both. For the second part, some allowed swap turns the missing path into one that is still there. The remaining collection is therefore changed by a swap. ∎

So there is no giant observer who sees everything, and in this sense the whole needs every path. That *one* consciousness is lived as all of them is part of axiom 1. It is not proved.

By axiom 2, a perspective is included only by being lived. So every possible perspective is lived (C2).

The idea that reality must contain every possibility is old. Lovejoy (1936) called it the *principle of plenitude* and traced it from Plato to Spinoza and Leibniz. Here it is used for a particular purpose: to explain why one consciousness has many limited points of view.

### 4.2 Why perspectives are private

A perspective is defined by what it settles *and* by what it leaves out. If one perspective contained the whole of another, it would be a different, larger perspective. Privacy is therefore not an added barrier. It is what being a perspective means (C4).

### 4.3 How a world can be shared

Facts belong to perspectives (C12). An answer is settled *for* a perspective, and in the whole the opposite answer is lived too. How, then, can there be a common world?

Perspectives can **meet**. A meeting is a perspective that includes the records of several others (D26). What they all settle is their shared world, and the rest of each is private.

**Theorem (T5).** Perspectives that meet agree wherever both are settled. The reverse is not true in general: two perspectives may agree and still be unable to meet.

**Theorem (T19).** Everything included in a meeting is itself a perspective. But if A can meet B, and B can meet C, it does not follow that A can meet C. And if three can meet in pairs, it does not follow that all three can meet.

The proofs are in [Foundations](../foundations/core.md). So the shared world is not a single stage on which every perspective stands. It is a **web of meetings**, with agreement inside each one.

**Why the world seems solid.** The things around us are copied over and over: light carries traces of a chair in every direction. In a [calculation](../foundations/experiments.md) based on quantum theory, each separate trace was almost worthless. Two observers who each read one of them agreed 51% of the time, close to chance. When each read 400 different traces, ten observers all agreed 99.9% of the time. A *common world* (D27) is made of answers that have been recorded this widely. The idea that copying explains agreement is known as quantum Darwinism (Zurek, 2009).

**Why this is not solipsism.** That facts are relative does not make them private inventions. No self chooses its answers, and those who meet agree. What another person has settled, as it appears in a meeting, is itself a perspective, and in this framework every perspective is lived. **So if the person you meet is a self, that self is lived from within** (C13). The condition matters. The facts about a chair are also a collection of settled answers, and the model does not say which collections are selves. Self and world are parts of one path, and neither creates the other (C9).

One gap remains. The model explains why perspectives are private, but not why a shared path holds *these* selves and not others, or what makes one part of a path a self (O3). Philosophers call this the decomposition or decombination problem. Kastrup (2018) answers it by comparing individual minds to dissociated personalities. Albahari (2019) claims to avoid it, because in that view the ground is not a subject at all. This framework takes a third way (D28). The whole is not an experiencer that is divided into others, and not a ground that could exist without them. It is lived as all of them. That eases the problem but does not remove it: that what is lived in you and in me is *one* remains an assumption.

One possible answer was tested: a self is a part of a path that is steered mostly from within. In small simulated worlds, a program could find such a part without being told where it was. With no links to the rest, it always succeeded. As links were added, the line faded, and different measures began to disagree ([experiment D](../foundations/experiments.md)). This suggests that being a self is a matter of degree. It does not explain why a self is experienced.

---

## 5. Why the symmetry never breaks

The first edition defined awareness as a function, *D: U → S*, that takes an undifferentiated field and returns distinguished things. That cannot work as stated. A rule that treats all opposites alike, given a perfectly balanced input, must return a balanced output. It has no basis for returning this one and not that one.

**Theorem (T9).** No single path is unchanged by every allowed swap, so no balanced rule can pick one out. The set of all paths is unchanged by every allowed swap.

This is also the reason for saying that *every* outcome is lived. If only one became real, something would have to choose it, and the balance of the whole would be broken.

The function is therefore replaced:

> The whole is the empty perspective. A separation is a step from *p* to a perspective that keeps *p* and settles more. Every such step is lived. The whole is never changed.

"What broke the symmetry?" now has a clear answer: nothing did. All the outcomes together are as balanced as the whole. The symmetry looks broken only from within one path, where one outcome is seen and the others are not.

The same reasoning gives an exact form of the claim that everything sums to zero. Write the two answers to a question as +1 and −1. A path that does not settle the question counts as zero.

**Theorem (T10).** If no allowed swap changes how common a path is, the answers to every question average to zero.

*Proof.* Make an allowed swap that reverses the question. The weights do not change, but the sign of the average reverses. Only zero equals its own negative. ∎

This is a statement about all paths together. A single path need not balance, and neither need a single life.

### The world as the self's inverse

A result about self and world follows.

**Theorem (T15).** In a balanced whole, everything outside a part is that part's exact inverse, in whatever the balance concerns.

*Proof for a whole that adds to zero.* Part + rest = 0, so rest = −part. ∎ The general proof is in [Foundations](../foundations/core.md).

Now take a self, as a limited perspective, and *everything it is not*: all the paths that do not contain it. Take the simple case, and write 0 as −1 and 1 as +1. With five places, let a self settle the first place as 1 and the third as 0, and leave the rest open:

| | Place 1 | Place 2 | Place 3 | Place 4 | Place 5 |
|---|---|---|---|---|---|
| Total over the self's paths | +8 | 0 | −8 | 0 | 0 |
| Total over all other paths | −8 | 0 | +8 | 0 | 0 |
| **Whole** | **0** | **0** | **0** | **0** | **0** |

The self is one-sided exactly where it has drawn a distinction. Everything it is not is one-sided in the opposite way. **In the complete state, the world is the self's inverse** (C11).

Three limits belong to this claim:

- **"World" is meant in the wide sense:** everything the self is not, in the whole. The surroundings on one path need not be the inverse of the self, because a single path need not balance.
- **It holds for totals.** Added together, all the other paths are the opposite of the self at every place. No single one of them has to be. The world balances the self. It does not copy or reflect it.
- **It depends on axiom 5.** If exchanging opposites changed how common paths are, the result would fail.

---

## 6. Self-reference and its limits

### 6.1 What Lawvere's theorem shows

F. William Lawvere (1969) found a single pattern behind Cantor's diagonal argument and several related results. In simple form: if the members of *A* could describe every possible function from *A* to *B*, then every operation on *B* would leave some value unchanged.

Take *B* to be {0, 1} and the operation to be *not*. *Not* leaves no value unchanged. So the condition must fail:

**Theorem (T7).** No system contains a description of every two-valued distinction that can be drawn on it.

The first edition used this theorem to argue that a self-observing awareness must have a fixed point, which it called pure awareness. The theorem points the other way. Among separated things, where yes and no differ, it shows a **limit**: no self can fully contain itself.

Brouwer's fixed-point theorem has been removed. It concerns continuous maps on compact convex sets, and nothing here shows that awareness is one.

### 6.2 What is equal to its own opposite

There is still something in this area worth keeping. The only state equal to its own opposite is the one in which nothing is settled (T8). In that state, the difference between observer and observed has not arisen either.

This fits what many contemplative traditions call pure awareness. But the theorem is about an empty set of distinctions. Calling that state *consciousness* is axiom 1, not a result.

### 6.3 Recognition

A perspective cannot contain itself completely. It can still include the fact that it *is* a perspective, and not the whole. This is called recognition (D18). In the image of the dream, it is the moment of knowing that one is dreaming.

### 6.4 True contradictions are optional

The first edition relied on Graham Priest's logic of true contradictions. The model no longer needs it, because T1 is consistent.

One correction is still due. Nāgārjuna's four options (it is, it is not, both, neither) cannot all be expressed in Priest's Logic of Paradox, which has no value for "neither". They fit the four-valued system known as First Degree Entailment, which Priest himself uses for this purpose (Priest, 2010).

---

## 7. Time, memory and order

### 7.1 Time as inclusion

Along a path, each moment includes the ones before it (A4). Time is that order of inclusion (D22). The whole is not a moment, so it has no time (C5). For the same reason, it is wrong to say that the whole existed "before" separation, or that everything happens "at one instant".

Nothing travels along a path. Every moment is lived, and each appears to itself as now (C6, C7).

People forget, and axiom 4 seems to deny it. The answer adopted here is that the *path* keeps its whole past, while a *self* can reach only part of it. That part is its **recall** (D25).

**Theorem (T17).** A self that can hold only a limited number of distinctions must, on an endless path, return to the same state endlessly often.

It could not tell those moments apart from within. Forgetting need not destroy order, however. In a [test](../foundations/experiments.md) with short-memory rules, a self that had lost its distant past could expect a pattern to continue just as well as one that had lost nothing. What mattered was how much of the *recent* past it kept.

### 7.2 Memory can produce pattern

A **rule** is a limit that earlier distinctions place on later ones (D23). Even a very small rule can produce a famous pattern.

**Theorem (T11).** Allow every sequence of 0s and 1s except those with two 1s in a row. The number of allowed sequences of length 1, 2, 3, 4, 5 … is 2, 3, 5, 8, 13, … These are Fibonacci numbers, and the ratio between neighbours approaches the golden ratio.

*Proof.* An allowed sequence of length *n* ends either in 0, after any allowed sequence of length *n* − 1, or in 01, after any allowed sequence of length *n* − 2. So each count is the sum of the two before it. ∎

This shows that a memory of one step is *enough* to produce the golden ratio. It does not show that every memory does.

**Theorem (T13).** Suppose each place limits only the next one. Then the number of paths grows, in the long run, by a factor of 0, 1, the golden ratio or 2 at each step.

The proof is in [Foundations](../foundations/core.md). With the shortest memory, then, the golden ratio is the *only* rate between no freedom and complete freedom. That special place does not last. A [simulation](../foundations/simulation-results.md) of every rule in range found 7 in-between rates with two places of memory, and 167 with three.

The simulation also looked at two other kinds of memory:

- If a short memory fully *decides* the next place, every path ends up repeating.
- If a path grows by re-reading its own past, it may stop, repeat, or stay ordered without ever repeating. Among the rules tested, irregular paths appeared only when the rule skipped part of the past.

### 7.3 Most paths have no pattern

**Theorem (T12).** Fewer than one in 2ᵏ sequences of length *n* can be described in fewer than *n* − *k* digits.

*Proof.* There are fewer than 2ⁿ⁻ᵏ descriptions that short, and there are 2ⁿ sequences. ∎

For example, fewer than one sequence in a thousand can be shortened by ten digits or more. Two-valued distinctions alone do not lead to order. Almost everything they allow is chaotic.

### 7.4 Which paths are common?

Axiom 5 says that some kinds of path are more common than others. "Common" means how large a share of the whole they make up. It does not mean better or more real.

The axiom does not say *which* kinds. The working hypothesis is that simpler rules are more common: a rule that takes *n* digits to state has weight 2⁻ⁿ (H1). The idea comes from Solomonoff (1964), and Müller (2020) uses a version of it to derive the appearance of a stable, lawful world from the states of observers.

The hypothesis fits with balance. If a path has a short rule, so does its exact opposite: follow the same rule, then exchange 0 and 1. The two can be given equal weight at almost no cost.

**What the simulation shows.** Take a path that has alternated 0101… for 16 places. How likely is it to continue for 8 more?

| How paths are weighted | Chance |
|---|---|
| All paths equally common | 0.4%, the same as pure chance |
| All rules alike, memory up to 20 places | 1% |
| Simpler rules more common (H1) | 99.96% |

In the last two rows, half of the weight is given to paths that follow no rule. Three points follow:

- **Axiom 5 is not enough on its own.** Whether order carries forward depends on *which* paths are more common.
- **H1 is enough, but it is not the only way.** Treating all rules alike also works if memory has a fixed limit and the past is longer than that limit.
- **"Simple" depends on the kind of rule allowed.** After 16 places, the Fibonacci path continues with a chance of 99.5% under one kind of rule and 0.4% under another. The framework does not yet say which kind is right.

**One version of H1 has failed.** The look-up rules in the table decide every next place. Given a patternless path in which 70% of the places are 1, they keep expecting 50%, however long the path is. That is wrong. If a rule may also leave a place *open*, which is what the definition of a rule allows (D23), the expected share does approach 70%. Order still carries forward, but more slowly: 88% in place of 99.96% in the example above.

Much of that loss came from a missing symmetry. In 0101…, "after 0 comes 1" and "after 1 comes 0" are mirror images of one rule, but the program counted them as two. If a rule may treat opposites alike, and simple chances such as 50:50 are the more common ones, the figure rises to **96.8%**. This helps only patterns that mirror themselves, and it still needs a test on new cases ([experiment A](../foundations/experiments.md)).

**H1 therefore remains a hypothesis.** The simulation shows what would follow if it were true. It does not show that it is true, and part of the result is built into it. The details are in the [results](../foundations/simulation-results.md).

### 7.5 Where unequal chances can come from

If opposites are equally common, every single place is 50:50 as seen from the whole. How could anything have a chance of 70%?

**Theorem (T16).** Even if all paths are equally common, there is a group of paths with any share between 0 and 1. If it is tested again and again, it occurs with that frequency in all but a zero share of paths.

An event in the world may correspond to many paths, and some events to more of them than others. So a balanced whole can contain unequal chances. A chance is then a **share**: of the continuations in which a question is asked, the part that gets a given answer (C14). It does not mean that one outcome will be chosen, since every outcome is lived.

But why is a given share 70% and not 60%?

**Theorem (T20).** If an allowed swap leaves everything a perspective has settled as it is, but reverses a question, then the two answers are equally common for that perspective.

So symmetry alone gives even chances. Uneven ones need something else, and quantum theory supplies it. In quantum theory, answers are *directions*, and answers that exclude each other are at right angles. Two assumptions are added. **H2:** how common an answer is does not depend on what else is asked with it. **H7:** what a perspective has settled gives a chance to every question that can be asked next, even one that cannot be settled along with it. H7 is what makes these numbers shares of lived paths.

**Theorem (T21).** Under these conditions, what a perspective has settled fixes the chance of every other answer. The chance is the square of the cosine of the angle between them.

This is the quantum rule for probabilities, and it rests on a theorem by Gleason (1957). A 70% chance is an angle of 33.2° between what has been settled and what is asked. In a [test](../foundations/experiments.md) of all polynomial rules up to degree eight, only the quantum family survived. Simply counting outcomes fails: the chance of the same answer falls from 50% to 9% when the *other* answer is divided more finely.

### 7.6 Why questions behave like directions

The last theorem takes the geometry from quantum theory. Some of it can be derived.

**Theorem (T22).** Take the smallest kind of system, in which one question can be settled at a time. Suppose that shares mix in proportion, that no consistent question is missing, that no settled state is favoured over any other, and that a state which has settled one question has nothing more to settle. Then the possible states form a ball. Opposite answers are opposite points on its surface, and the chance of an answer is fixed by the angle between it and what has been settled.

*Idea of the proof.* If no settled state is favoured, all lie at the same distance from the centre. If no question is missing, every state on the boundary has settled some question, so there are no flat sides or gaps. A body whose whole boundary is at one distance from the centre is a ball. ∎

**So for one distinction, the quantum chances follow from these four conditions**, without H2. The second and third *resemble* completeness and balance, but they are stronger, and do not follow from the axioms.

The theorem does not say how many dimensions the ball has. An ordinary coin is a ball of dimension one. A quantum distinction has three. Two more hypotheses explain the number. **H3:** everything about a pair shows in the answers of its parts. **H4:** no separation is final, so two parts can always be gradually joined.

**Theorem (T23).** If H3 and H4 hold, and each ball can be turned freely, the dimension is three, and the joinings are those of quantum theory.

The general theorem is by Masanes and colleagues (2014). A [calculation](../foundations/experiments.md) for one to six dimensions shows why it is true. There are always two mirror kinds of joining: the first part steers the second, or the second steers the first. Either kind alone leads to impossible negative chances. Only in three dimensions can the two be combined, and only in equal measure. **Two distinctions can be joined only if each steers the other equally.**

This covers one and two distinctions, not the whole of physics. H3 and H4 are hypotheses. The three dimensions are those of a space of answers, and nothing here shows that they explain the three dimensions of space.

The proof of T22 is close to one by Masanes and Müller (2011), who should be credited with it. There is also a second route to the number three. If every question has exactly one kind of change that leaves it alone (**H5**), and the ball can be turned freely, only three dimensions are possible (T26). Without free turning this fails: there is an exception in four dimensions.

### 7.7 Why expect the common?

If every outcome is lived, why should anyone *expect* the one with the larger share? Divide a 70% answer into seven equal parts, and the 30% answer into three. Any two parts can be exchanged without changing anything that has been settled. So to expect one part more than another would be to favour it without a reason. If a perspective avoids that (**H6**), it must expect "yes" to degree 7/10 (T29).

This is balance applied to expectation. The link between share and expectation is therefore *assumed* and not explained. Critics deny that symmetry can settle the matter (Price, 2008; Hemmo & Pitowsky, 2007). It is also unclear what a perspective is uncertain *about*, if every outcome is lived.

### 7.8 Where simplicity belongs

There are now two sources of weight: simplicity (H1) and quantum chance (T21). They fit together in one way only. Simplicity may rank *laws*. If it ranked *outcomes*, a choice made in one place could change what is common in another, and messages could be sent instantly. In [experiment K](../foundations/experiments.md) this happened even when the outcomes on one side only were weighted (T27).

### 7.9 Time and the cone

Two features of physics have simple forms in the model. First, let the whole contain every reading of a clock, each joined to the matching state of everything else. Then moving everything on by one tick changes nothing. The whole is still, and yet **a perspective that reads the clock finds change** (T24). The mechanism is due to Page and Wootters (1983). This is not yet the same as time in section 7.1, where later moments include earlier ones. Clock readings exclude each other. How the two notions fit together is open.

Second, no share can be negative. For one distinction with three dimensions, the changes that respect this have the form of the transformations of special relativity (T25). Only some of them, the turns, are allowed swaps. This is a known fact about answers. It does not show that space or matter come from them.

---

## 8. What the model does not explain

- **Consciousness itself.** Placing consciousness first avoids having to derive it from matter. It does not explain why experience has the particular qualities it has, such as the look of red (O4).
- **Probability.** An event with a 70% chance keeps occurring about 70% of the time. For one distinction, the model fixes each chance (T22). For larger systems it needs H2 and H7, and either H3 and H4 or H5 (T21, T23, T26). Shares guide expectation only if H6 is accepted (T29, O1).
- **Quantum theory itself.** The model is compatible with the quantum example in section 8.1, and T22 and T23 derive part of its structure. T24 adds a form of time. It does not yet reach many distinctions, or places, matter, forces and gravity. It is a skeleton, not physics (O5). The first edition claimed to dissolve the measurement problem. That claim is withdrawn.
- **Its rivals.** A physicalist could accept every theorem here and reject axiom 1. No experiment can decide either, as long as the rival keeps the same structure and the same account of what is lived (T30, O6).

The closest existing view is probably Miri Albahari's perennial idealism (2019), in which a consciousness without perspective is the ground of all subjects. Kastrup (2018) also begins from one consciousness, and explains individual minds as dissociated parts of it. On the mathematical side, Standish (2006) had already argued that everything together contains no information and is therefore nothing, and Müller (2020, 2026) builds a detailed theory from first-person states weighted by simplicity. On the relation of one and all, the closest is Fazang, of the Huayan school of Buddhism, for whom a building and its rafter are what they are only through each other. What this paper adds is the combination of these ideas with one consciousness, and the use of completeness to explain why it has many perspectives. A [first search](../foundations/prior-work.md) did not find that combination elsewhere (O7).

### 8.1 Why facts belong to perspectives

An earlier version of this model gave every question a definite answer on every path. Quantum theory rules that out. Bell (1964) and Kochen and Specker (1967) gave the first proofs. A later one is very short:

**Theorem (T18).** Nine yes/no questions can be arranged in a square, with a rule for each row and column, so that no set of nine answers satisfies all six rules.

Quantum theory contains such a square (Mermin, 1990). All 512 answer sheets were also checked by computer, and none works. There are three ways out:

| Way out | Cost | Fit with this framework |
|---|---|---|
| Hidden answers exist, but depend on what else is asked (as in Bohm's theory) | Distant things are linked instantly, or choices are fixed in advance | Poor: distinction would only uncover what was already separate |
| Only one outcome becomes real | Something must select it | Poor: it breaks the balance of the whole (T9) |
| **Every outcome is lived, each for its own perspective** | Facts are relative to perspectives | **Good: it fits C2** |

This paper takes the third way. It is close to the views of Everett (1957) and Rovelli (1996). Experiments have not decided between the three, so this is a choice and not a result.

The price should be stated plainly. Bong and colleagues (2020) proved that, if quantum theory applies to observers, at least one of three beliefs is false: that measurement choices are free, that influences are local, or that observed events are the same for everyone. This framework gives up the last.

With that choice, the central results hold: only the perspective that settles nothing includes everything (T1), only that perspective is balanced (T2), the whole averages to zero (T10), and everything outside a perspective is its inverse (T15). They were [checked](../foundations/check_worlds.py) on the square and on 300 random systems.

The choice could turn out to be wrong. If experiments showed that quantum theory stops at some scale, and that one outcome is really selected there, this part of the framework would lose its support.

### 8.2 What could be tested, and who else predicts it

| Prediction | If it failed | Who else predicts it |
|---|---|---|
| Quantum theory has no scale at which one outcome is selected | H7 and T21 would not describe our world, and relative facts would lose their support. C2 would survive, because it speaks of everything possible | Many-worlds and relational views. *Not* theories in which the state collapses |
| No interference that needs three paths at once | H2, or the idea that answers are directions, would be wrong | Standard quantum theory |
| Chance results do not favour simple patterns | T27 would be the wrong way to combine simplicity and chance | Standard quantum theory |
| When the sense of self dissolves, the line between self and world dissolves too | D14 to D19 would not describe experience | Some views of the self as a model made by the brain |

Each could fail, so the framework can be wrong. But **none is unique to it**. T30 shows that this is no accident. Anyone who accepts the structure and denies axiom 1 makes the same predictions. A unique prediction would need an extra claim about how consciousness and structure are linked, and a rival could usually adopt that claim as well.

### 8.3 How strong are the links to other fields?

The first edition listed ten correspondences and said that they matched "precisely". They are analogies, of different strength:

| Field | Closest idea in the model | How far it holds |
|---|---|---|
| Laws of Form | Unmarked state and first distinction | Close: both formalise distinction |
| Particle physics | All vacua together keep the symmetry (T9) | Good: the same argument about symmetry |
| Quantum cosmology | A timeless whole with time inside it (C5) | Suggestive |
| Hegel | Undetermined being and nothing coincide (T1) | Suggestive: Hegel's method is different |
| Kashmir Shaivism | One consciousness appearing as many (C3) | Close in content; not formal |
| Nāgārjuna | Nothing stands alone | Partial: Nāgārjuna accepts no ultimate ground |
| Integrated Information Theory | None | It ties consciousness to physical structure, and is a rival |

---

## 9. What changed from the first edition

| First edition | Now |
|---|---|
| Awareness is a function *D: U → S* | Separation is a step to a more limited perspective |
| Every distinction creates an inverse | There are three kinds of opposite. In a balanced whole, remainder and inverse coincide |
| The world is your inverse | True in a balanced whole, in total (T15, C11) |
| "Everything is nothing" is a true contradiction | It is a consistent theorem (T1) |
| Lawvere's theorem proves pure awareness | It shows a limit on separated selves (T7) |
| Brouwer's theorem supports the thesis | Removed: not relevant |
| The empty category represents nothingness | Removed: it represents absence, which is not what "nothing" means here |
| The measurement problem is dissolved | Withdrawn. The series takes one known position on it: every outcome is lived |
| Presented as largely original | Close precedents are named: Standish, Müller, Masanes |
| Nothing and something are co-dependent, and neither comes first | Kept, and made more exact: the whole and its perspectives need each other (C17, D28, T31) |
| One world is given to all | A shared world is a web of meetings (T5, T19) |
| Convergence across fields is the strongest evidence | Analogies suggest where to look; they are not evidence |

---

## 10. Conclusion

The idea of a complete, undivided state that appears as endless perspectives can be stated precisely and without contradiction. In the model, the state that sets nothing apart is the one that includes everything. To distinguish is to limit. The whole can be divided without end and without loss, and its balance is never broken.

These are results about a model. Whether the model describes reality depends on the axioms, above all the first. What the mathematics shows is that the idea is coherent, and exactly where it still has work to do.

---

## References

- "Huayan Buddhism". *Stanford Encyclopedia of Philosophy*. [plato.stanford.edu](https://plato.stanford.edu/entries/buddhism-huayan/)
- Abramsky, S., & Brandenburger, A. (2011). The sheaf-theoretic structure of non-locality and contextuality. *New Journal of Physics*, 13, 113036.
- Albahari, M. (2019). Perennial idealism: a mystical solution to the mind-body problem. *Philosophers' Imprint*, 19(44).
- Bell, J. S. (1964). On the Einstein Podolsky Rosen paradox. *Physics*, 1(3), 195–200.
- Bong, K.-W., et al. (2020). A strong no-go theorem on the Wigner's friend paradox. *Nature Physics*, 16, 1199–1205.
- Everett, H. (1957). "Relative state" formulation of quantum mechanics. *Reviews of Modern Physics*, 29, 454–462.
- Gleason, A. M. (1957). Measures on the closed subspaces of a Hilbert space. *Journal of Mathematics and Mechanics*, 6, 885–893.
- Hemmo, M., & Pitowsky, I. (2007). Quantum probability and many worlds. *Studies in History and Philosophy of Modern Physics*, 38, 333–350.
- Kastrup, B. (2018). The universe in consciousness. *Journal of Consciousness Studies*, 25(5–6), 125–155.
- Kochen, S., & Specker, E. P. (1967). The problem of hidden variables in quantum mechanics. *Journal of Mathematics and Mechanics*, 17(1), 59–87.
- Lawvere, F. W. (1969). Diagonal arguments and cartesian closed categories. In *Category Theory, Homology Theory and their Applications II*. Springer.
- Lovejoy, A. O. (1936). *The Great Chain of Being*. Harvard University Press.
- Masanes, Ll., Müller, M. P., Pérez-García, D., & Augusiak, R. (2014). Entanglement and the three-dimensionality of the Bloch ball. *Journal of Mathematical Physics*, 55, 122203. [arXiv:1111.4060](https://arxiv.org/abs/1111.4060)
- Masanes, Ll., & Müller, M. P. (2011). A derivation of quantum theory from physical requirements. *New Journal of Physics*, 13, 063001.
- Mermin, N. D. (1990). Simple unified form for the major no-hidden-variables theorems. *Physical Review Letters*, 65, 3373–3376.
- Müller, M. P. (2020). Law without law: from observer states to physics via algorithmic information theory. *Quantum*, 4, 301. [arXiv:1712.01826](https://arxiv.org/abs/1712.01826)
- Müller, M. P. (2026). Algorithmic idealism: what should you believe to experience next? *Foundations of Physics*, 56. [arXiv:2412.02826](https://arxiv.org/abs/2412.02826)
- Page, D. N., & Wootters, W. K. (1983). Evolution without evolution: dynamics described by stationary observables. *Physical Review D*, 27, 2885–2892.
- Price, H. (2008). Decisions, decisions, decisions: can Savage salvage Everettian probability? [arXiv:0802.1390](https://arxiv.org/abs/0802.1390)
- Priest, G. (2010). The logic of the catuskoti. *Comparative Philosophy*, 1(2), 24–54.
- Rovelli, C. (1996). Relational quantum mechanics. *International Journal of Theoretical Physics*, 35, 1637–1678.
- Solomonoff, R. J. (1964). A formal theory of inductive inference. *Information and Control*, 7, 1–22 and 224–254.
- Spencer-Brown, G. (1969; 1979 edition). *Laws of Form*. Allen & Unwin; E. P. Dutton.
- Standish, R. K. (2006). *Theory of Nothing*. [PDF](https://hpcoders.com.au/theory-of-nothing.pdf)
- Varela, F. J. (1975). A calculus for self-reference. *International Journal of General Systems*, 2(1), 5–24.
- Zurek, W. H. (2009). Quantum Darwinism. *Nature Physics*, 5, 181–188.

---

*David Celekli, with AI-assisted research and synthesis. First edition February 2026; revised December 2026.*
