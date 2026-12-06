---
title: The problem
nodes: []
sources: [Kuh-book, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The problem

This section states the wild case of corank one as an open problem, and it fixes the notation of the chapter. It shows where the proofs of Chapters 4 and 5 use the tame hypothesis. It ends with bounds for the $p$-degree of the completion, the main invariant that the rest of the chapter uses.

### Notation

In this chapter $k$ is a perfect field of characteristic $p > 0$. Each statement says when $k$ must be infinite or algebraically closed. Each valuation is trivial on $k$, has rank one and has real values. For a valued field $(L, \nu)$ we write $\Gamma_L$ for its value group, $\hat L$ for its completion and $L^h$ for a henselization. A subfield of $\hat L$ carries the restricted valuation, and its closure in $\hat L$ is a completion of it. For a henselian field $H$ and a subfield $E \subseteq H$ we write $h_H(E)$ for the henselization of $E$ inside $H$, as in Lemma 3.52.1. We write $\wp(g) = g^p - g$.

For a field $L$ of characteristic $p$, the *$p$-degree* of $L$ is $[L : L^p]$. A finite set $B \subset L$ is *$p$-independent* in $L$ if the $p^{|B|}$ monomials $\prod_{b \in B}b^{a_b}$ with $0 \le a_b < p$ are linearly independent over $L^p$. It is a *$p$-basis* of $L$ if these monomials are a basis of $L$ over $L^p$. For a family $x = (x_1, \dots, x_m)$ and $a \in \mathbb{Z}^m$ we write $x^a = \prod_ix_i^{a_i}$.

We use the Setting of Section 3.50. There $k$ is algebraically closed, and $(F, \nu)$ is a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, a valuation of rank one, a value group $\Gamma_F$ of rational rank $m$, and the residue field $k$. HR($F$) is statement 3 of Proposition 3.50.7: there are $x_1, \dots, x_m, t \in F$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ and $k(x, t) \subseteq F \subseteq k(x, t)^h$. M($F$) is the property of Definition 3.45.3. Proposition 3.50.7 says that M($F$), HR($F$) and the existence of a good ring of $F$ are equivalent. Its proof of the step from HR($F$) to M($F$) uses Theorem 3.47.2, part 3, and Lemma 3.45.8.

### Quoted facts

The chapter uses these facts and does not prove them.

- (F1) A finite extension of a complete valued field of rank one is complete, and the valuation has exactly one extension to it [Kuh-book]. So a subfield of $\hat L$ that is finite over a complete subfield is complete, and it is closed in $\hat L$.
- (F2) The Krasner step, Lemma 3.45.11: if $(K, \nu)$ has rank one and $F$ is a finite separable extension of $K$ with an extension of $\nu$ such that $K$ is dense in $F$, then there is an embedding of $F$ in $K^h$ over $K$ that respects the valuations.
- (F3) The $p$-bases of a function field, Lemma 3.55.5: if $F$ is finitely generated over $k$ with $\operatorname{trdeg}_kF = n$, then $[F : F^p] = p^n$, and if $F = F^p(z_1, \dots, z_n)$, then $z$ is a $p$-basis and a separating transcendence basis of $F$, so $F | k(z)$ is finite and separable.
- (F4) The fundamental inequality: if $L | K$ is a finite extension of valued fields, then $[L : K] \ge e(L | K)f(L | K)$ [Kuh-book]. A dense subfield has the same value group and the same residue field (Lemma 3.45.5, part 2).
- (F5) The facts (a) and (b) of Section 3.45 on henselizations: a henselization exists and is unique up to a unique isomorphism, a complete field of rank one is henselian, and a finite extension of a henselian field is henselian.

Lean: two forms of (F1), the claim on closed subfields. `Singularity.T5ExchangeFailureHahn.finiteOverClosedIsClosed_holds` (tamnd/singularity-lean#1203) proves the named statement `Singularity.T5ExchangeFailureHahn.FiniteOverClosedIsClosed`: for each field $k$, if $L$ is a closed subfield of the Hahn field `HahnSeries ℝ k` and $y$ is algebraic over $L$, then $L(y)$ is closed. `Singularity.T5PDegreeCompletion.isClosed_of_finiteDimensional` and `Singularity.T5PDegreeCompletion.completeSpace_of_finiteDimensional` (tamnd/singularity-lean#1181) prove: in a field with a nontrivial valuation of rank one, a finite extension of a complete subfield on which the valuation is not trivial is closed and complete. The uniqueness of the extension of the valuation in (F1), and the facts (F2) to (F5), are not in Lean.

### The wild case

Put $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$. Lemma 3.55.6, part 1, gives $s \le m$. The case $s = m$ is the tame case of Chapter 5. The case $s < m$ is the *wild case*.

**Lemma 6.1.1 (the wild case and the monomials).** Let $(F, \nu)$ be in the Setting with $s < m$.

1. The group $\Gamma_F$ is not finitely generated.
2. Let $x_1, \dots, x_m \in F^\times$ have values that are linearly independent over $\mathbb{Q}$, and let $\Gamma_0 = \sum_i\mathbb{Z}\nu(x_i)$. Then $\Gamma_F/\Gamma_0$ is a torsion group, and it has an element of order $p$.

Status: elementary. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* See Lemma 7.2.1, which gives the full proof. $\square$

**Problem 6.1.2 (the wild case of corank one).** Let $k$ be algebraically closed of characteristic $p > 0$, let $m \ge 3$, and let $(F, \nu)$ be in the Setting with $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F < m$. Show that M($F$) holds. By Proposition 3.50.7 this is the same as HR($F$), and the same as the existence of a good ring of $F$.

Status: solved by Theorem 7.14.1, part 1, for each $m \ge 3$, as a result of this project with a complete written proof. The proof is new, it is not yet in a journal, and no outside expert has read it. This chapter does not solve the problem, and we keep its statement as it was. Section 6.3 gives a claim with a written proof of M($F$) for one class of these fields, the fields of separable dense type (Definition 6.3.1), and Section 6.5 lists what stays open.

This statement is not in Lean.

For $m \le 2$ the field $F$ has the transcendence degree at most 3. Then Theorem 3.48.7 gives M($F$) for each rank. That theorem is a result of the project, and it depends on the results of Cossart and Piltant and of Cossart, Jannsen and Saito that Section 3.48 quotes. So the problem starts at $m = 3$. For $m = 3$ the wild case lies in the cell $(3, 1)$ of the table of Section 2.7, and by Lemma 6.1.1, part 1, in kernel K2 (Conjecture 2.7.11). A solution of Problem 6.1.2 alone would not give $\mathrm{Res}(p, 4)$. The other parts of the table, among them kernel K3, and the patching statement of Section 2.9 would stay open.

### Where the tame proofs use the hypothesis

Chapter 4 needs a finitely generated value group. By Lemma 6.1.1, part 1, it does not apply in the wild case. The proof of Chapter 5 starts with Lemma 5.1.2: it chooses monomials $x_1, \dots, x_m$ in $F$ such that each element of $\Gamma_F/\Gamma_0$ has an order prime to $p$. By Lemma 6.1.1, part 2, no such choice exists when $s < m$. The union bases of Section 5.2 need the same condition on the orders. Example 5.2.7 shows that Theorem 5.2.6 fails without it: for the group $\mathbb{Z}[1/p]$ the henselization of the union base has an immediate extension of degree $p$. Section 3.55 notes the same obstacle in the reduction of the complete case: in the wild case the variables after a ramified step are not monomials in roots of the variables before it.

So in the wild case the value group forces $p$-power roots of monomials. This chapter takes the closure of the field that these roots generate as the base (Section 6.2). The completion $\hat F$ then has the main part, and its $p$-degree is the main invariant.

### The p-degree of the completion

**Lemma 6.1.3 (bounds for the $p$-degree of the completion).** Let $(F, \nu)$ be in the Setting, and let $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$. Then $[\hat F : \hat F^p] = p^d$ with $s \le d \le m + 1$.

Status: elementary. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* See Lemma 7.2.3, which gives the full proof. $\square$

Section 6.5 shows that $d = s$ when $\hat F$ is finite over one of the bases of Section 6.2 (Lemma 6.5.4).

### What this section does not prove

- Local uniformization in characteristic $p$ in dimension 4 or more is open in general. This section does not prove it. This chapter does not solve Problem 6.1.2. Theorem 7.14.1 solves it later, as a result of this project.
- The section does not compute $d$. It does not say which values of $d$ occur in the wild case.
- The chapter does not treat a residue field other than $k$, a rational rank less than $\operatorname{trdeg}_kF - 1$, or a valuation of rank two or more.
- Local uniformization does not give resolution of singularities (Section 2.9). The chapter proves nothing on resolution.

### Status

- Lemmas 6.1.1 and 6.1.3 are elementary. Lemma 6.1.3 had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Lemma 6.1.1 had no check by a second person.
- Section 7.2 now gives the full proofs of Lemmas 6.1.1 and 6.1.3.
- This chapter does not solve Problem 6.1.2. Theorem 7.14.1 solves it, as a result of this project that is not yet in a journal.
- No statement of this section is in Lean. The map has no nodes for these statements yet. Two forms of the quoted fact (F1) are in Lean (tamnd/singularity-lean#1181 and #1203). The Lean line after the quoted facts gives the details.

### Notes and references

The wild case is the case that Chapter 5 and Section 3.55 leave out. The $p$-degree of the completion is a classical invariant of a valued field of characteristic $p$.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and the fundamental inequality, in (F1), (F4) and (F5).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through Lemma 3.55.5.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A, through Lemma 3.55.5.
