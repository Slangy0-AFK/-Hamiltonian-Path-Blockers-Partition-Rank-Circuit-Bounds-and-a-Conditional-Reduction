# Research frontier and status

## What is and is not established

**Open:** `P` versus `NP`. `P ⊆ NP` is immediate from the definitions;
the reverse inclusion and its negation are both unproved. See the
[Clay problem description](https://www.claymath.org/millennium/p-vs-np/)
and [Cook's formal statement](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf).
No finite collection of counterexamples or computations in this
repository establishes either outcome.

**Proved controls:** the residual-count identities and explicit AND
composition examples in
[`counterexamples/residual-composition.md`](../counterexamples/residual-composition.md);
the edge-pivotal counterexample and the scoped reachability identity in
[`counterexamples/edge-pivotal.md`](../counterexamples/edge-pivotal.md).
The originally proposed pivotal residual identity is **refuted as
stated**, not a lemma available for a lower-bound proof.

**Not established:** a superpolynomial lower bound for a general
polynomial-time computation model from these controls; a general AND
composition lower bound; or any connection that turns these particular
residual counts into a `P ≠ NP` proof. A bounded-width, ordered, monotone,
or other restricted-model lower bound must name its model, variable order,
input family, and how its bound translates to the model being claimed.
Exponential residual counts for a particular variable partition, even if
proved, do not by themselves imply general circuit or time lower bounds.

## Barrier-aware questions

* **Relativization (proved barrier):** Baker, Gill, and Solovay construct
  oracles relative to which `P=NP` and others relative to which `P≠NP`.
  Consequently, an argument that applies unchanged to all oracles cannot
  settle the unrelativized question.
  [Original paper](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P=NP%20Question%20(Original).pdf).
* **Natural proofs (conditional barrier):** Razborov and Rudich show,
  under suitable pseudorandomness/hardness assumptions, limits on
  sufficiently constructive and large properties useful against general
  polynomial-size circuits. This is not an unconditional prohibition on
  every lower-bound method.
  [Original paper](https://www.sciencedirect.com/science/article/pii/S002200009791494X).
* **Algebrization (proved framework limitation):** Aaronson and Wigderson
  give oracle/low-degree-extension evidence that resolving `P` versus
  `NP` requires a non-algebrizing argument in their formal sense.
  [Paper](https://dl.acm.org/doi/epdf/10.1145/1490270.1490272).

## Next falsifiable milestones

1. State the target function family and the meaning of each restriction,
   including whether `X` is assigned or retained. Check empty, full,
   constant, and shared-variable cases before proposing an invariant.
2. Prove a nontrivial asymptotic bound with all quantifiers explicit:
   specify whether it holds for one partition/order or all of them,
   and distinguish bounds on one function from bounds on a family.
3. Give a theorem linking the invariant to a precise computational
   model, and prove that every allowed operation preserves the needed
   inequality. The AND examples show that an unqualified multiplicative
   lower bound cannot supply that link.
4. If the eventual target is general computation, explicitly bridge the
   restricted model to general polynomial-time algorithms. Analyze the
   above barriers and any assumptions; do not infer a separation merely
   from the failure of one algorithm or representation.

These are research tasks, not claims that the proposed route will work.
