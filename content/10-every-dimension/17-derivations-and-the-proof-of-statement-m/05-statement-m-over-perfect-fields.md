---
title: Statement M over perfect fields
nodes: [SG0V10170N, SG0V10170P]
sources: [NS14, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Statement M over perfect fields

We now put the pieces together. Corollary 17.4.2 gives local monomialization of every function field in $\Omega$ of transcendence degree at most $n$, and of every field finitely generated over $k$ with a real absolute value trivial on $k$. Theorem 13.1.11 turns local monomialization into the conclusion of Statement M. The result is Statement M over perfect fields, under Statement X, which is proved in Lean over perfect fields (Section 16.6), and [Statement T]{.unproved latex-cmd="hbwarn"}; the third Statement of Part IV, Statement O, is proved in Lean (Section 16.5). Recall from Section 8.3 that $\mathrm M_n(k)$ denotes Statement M for function fields of transcendence degree at most $n$ over $k$. A perfect field is F-finite, so Statement M makes sense over it.

### The main theorem of Part IV

**Theorem 17.5.1 (Statement M over perfect fields).** Let $k$ be a perfect field of characteristic $p$, and let $\Omega$ be the field of Chapter 14 for $k$. Assume Statement X in every transcendence degree $d \ge 1$, and Statement T. Then Statement M holds over $k$: $\mathrm M_n(k)$ holds for every $n \ge 0$.

Node: SG0V10170N · Lean: `Singularity.Monomialization.monomializationRatRank_of_perfect_of_statementT`

Lean: `Singularity.Monomialization.monomializationRatRank_of_perfect_of_statementT`, for one $n$, in the form of the book (`Singularity.RankOneMonomializationRatRankOver`, a monomial in $\operatorname{rr}(V)$ parameters), from Statement X over every perfect field of characteristic $p$ and Statement $\mathrm T_n$, with Statement O over a perfect field of characteristic $p$ from `Singularity.Monomialization.statementO_of_perfect` (tamnd/singularity-lean#3369, tamnd/singularity-lean#3378), and with no other hypothesis. The formal statement takes Statement X over every perfect field of characteristic $p$ as a hypothesis, which Lean proves as `Singularity.Monomialization.statementX_of_perfect`; so Statement X stays among the hypotheses of the theorem. As for the other hypotheses: Theorem 13.4.3 is proved, as `Singularity.Monomialization.mem_henselizationIn_gaussTower`, and Kaplansky's uniqueness theorem A.4.15, from which Lean proves Proposition 14.1.1(b), is proved, as `Singularity.Monomialization.kaplanskyUniqueness`. The weaker form recorded by `Singularity.RankOneMonomializationOver`, with a monomial in all the parameters, is `Singularity.Monomialization.monomialization_of_perfect`. With Statement O as a hypothesis the theorem is `Singularity.Monomialization.monomializationRatRank_of_perfect`. For $n = 3$ and $p > 0$, $\mathrm M_3(k)$ in the weaker form from Statement X in transcendence degree $2$ alone, with $\mathrm T_3$ from Corollary 17.2.14(b), is `Singularity.Monomialization.monomialization_three_of_statementO_two`, which also takes the cited resolution theorems A.7.1, A.7.2(b) and A.7.3 as hypotheses.

*Proof.* Let $K/k$ be a function field of transcendence degree $m \le n$, $V$ a valuation ring of $K$ of rank one with $k \subseteq V$, $A \subseteq V$ a finitely generated $k$-algebra with fraction field $K$, and $\Psi \subseteq K^\times$ finite.

*The absolute value.* Since $V$ has rank one, its value group is order isomorphic to a subgroup of $(\mathbb R, +)$ by Hölder's theorem (Section 4.1: archimedean groups embed in $\mathbb R$). Fix such an embedding $v$ of the valuation and put $|g| = e^{-v(g)}$ for $g \in K^\times$ and $|0| = 0$. This is a real absolute value on $K$ with valuation ring $V$. It is trivial on $k$, since $k^\times \subseteq V^\times$, and it is nontrivial, since $V \ne K$. In particular $K$ is not algebraic over $k$: a valuation ring containing $k$ of a field algebraic over $k$ contains every element, because each element is integral over $k$. So $1 \le m \le n$, and $\mathrm M_0(k)$ holds vacuously.

*Local monomialization.* Corollary 17.4.2, applied with $n$, uses Statement X in transcendence degree $d$ for $1 \le d \le n - 1$ and Statement $\mathrm T_n$, both of which are assumed. Its last assertion says that $(K, |\cdot|)$ has LM.

*Statement M.* By Theorem 13.1.11, LM of $(K, |\cdot|)$ for an absolute value with valuation ring $V$ gives the conclusion of Statement M for $(K, V)$, the model $A$ and the set $\Psi$: an affine model $B \subseteq V$ containing $A$, whose local ring at the centre $\mathfrak m_V \cap B$ is regular with a regular system of parameters $x_1, \dots, x_r, y_1, \dots, y_c$, where $r = \operatorname{rr}(V)$, such that every element of $\Psi$ is a unit times a Laurent monomial in $x_1, \dots, x_r$. $\square$

The passage from the abstract valued field $(K, |\cdot|)$ to a function field in $\Omega$ is the last sentence of Theorem 14.4.1: an isometric $k$-embedding into $\Omega$ (Proposition 14.1.1(b)), and the invariance of LM under isometric isomorphisms (Proposition 13.1.10(b)). Theorem 17.5.1 is stated, and later used, in this conditional form. Chapter 22 uses it in Theorem 22.1.3, the main theorem over perfect fields without Statement M, where Statement X is proved in Lean (Section 16.6) and Statement T comes from Statement F (Question 25.2.2). For a single $n$ the proof uses fewer instances of the Statements; Exercise 17.8.13 asks for the exact list.

### Local uniformization

Statement M with $\Psi = \emptyset$ is local uniformization of rank one valuations. With the reduction to rank one we obtain all valuations.

**Corollary 17.5.2 (local uniformization).** Let $k$ be a perfect field, and assume Statements X and T as in Theorem 17.5.1. Let $K/k$ be a function field.

(a) Every valuation ring $V$ of $K$ of rank one with $k \subseteq V$ has local uniformization: every finite subset $S \subseteq V$ lies in a finitely generated $k$-subalgebra $B \subseteq V$ with fraction field $K$ whose local ring at the centre $\mathfrak m_V \cap B$ is regular.

(b) Every valuation ring $V$ of $K$ with $k \subseteq V$ has local uniformization, in the same sense.

Node: SG0V10170P · Lean: in parts, below

Lean: part (a) for each $n$, `Singularity.Monomialization.localUniformization_of_perfect_of_statementT`, from Statement X over every perfect field of characteristic $p$ and Statement $\mathrm T_n$, with Statement O over a perfect field of characteristic $p$ from `Singularity.Monomialization.statementO_of_perfect`, and with no other hypothesis. The formal statement takes Statement X over every perfect field of characteristic $p$ as a hypothesis, which Lean proves as `Singularity.Monomialization.statementX_of_perfect`; so Statement X stays among the hypotheses of the corollary. With Statement O as a hypothesis it is `Singularity.Monomialization.localUniformization_of_perfect`; Kaplansky's uniqueness theorem A.4.15, which gives Proposition 14.1.1(b), is proved. Part (b) for each $n$ is `Singularity.Monomialization.localUniformization_of_perfect_of_reductionToRankOne`, from Statements X and T, with no other hypothesis, through Corollary 13.5.3 (`Singularity.Monomialization.localUniformization_of_lm`) and Theorem 13.5.2(a), which Lean proves (`Singularity.Monomialization.hasLocalUniformization_of_rankOne`); the cited Theorem 13.5.2(b) is not used.

*Proof.* (a) Write $K = k(\gamma_1, \dots, \gamma_s)$ with all $\gamma_i \ne 0$, and let $\gamma_i' \in \{\gamma_i, \gamma_i^{-1}\}$ be an element lying in $V$, which exists because $V$ is a valuation ring. The algebra $A = k[S, \gamma'_1, \dots, \gamma'_s]$ is finitely generated over $k$, lies in $V$ and has fraction field $K$. Theorem 17.5.1 with this $A$ and $\Psi = \emptyset$ gives a finitely generated $A$-subalgebra $B \subseteq V$ with fraction field $K$ whose local ring at the centre is regular. It contains $S$. This is Corollary 13.1.12, with Corollary 17.4.2 as its hypothesis.

(b) By Theorem 17.5.1, every rank one valuation of every function field over $k$ has local uniformization in the form in which a given finite set of elements of $K^\times$ is made a unit times a monomial in a regular system of parameters. This is the hypothesis of the reduction to rank one, Theorem 13.5.2 of Novacoski and Spivakovsky [NS14], whose conclusion is local uniformization of every valuation of every function field over $k$. $\square$

Part (b) rests on Theorem 13.5.2, which this book cites and does not prove. The residue fields met in the reduction are finitely generated over $k$, so they are function fields over the same perfect field $k$, and Theorem 17.5.1 applies to them.

### What is unconditional

Theorem 17.5.1 is conditional on two Statements. Some cases need neither of them.

**Remark 17.5.3 (what is unconditional).** (a) Every function field in $\Omega$ of corank $0$ has LM, in every transcendence degree, by Theorem 13.4.5, which rests on Theorem 13.4.3 and cites no theorem; in Lean this is `Singularity.Monomialization.lm_of_corank_eq_zero`. With Theorem 13.1.11 this gives the conclusion of Statement M for every Abhyankar valuation of a function field over a perfect field, with no Statement assumed, `Singularity.Monomialization.monomializationRatRank_of_isAbhyankarValuation`.

(b) Every function field of transcendence degree $1$ has LM (Corollary 14.4.3). Here every valuation is discrete, and Statement M is classical. [Over a perfect field every function field of transcendence degree $2$ has LM by Proposition 22.3.4, which cites the resolution of surfaces.]{.unproved latex-cmd="hbwarn"}

(c) Fix $d$ and assume $\mathrm{LM}_d(\Omega)$. The proof of Theorem 17.3.2 uses Statements O and X only when a state in case W-out or W-in is reached. If, for a given state, every state that the induction reaches is in case T or has first measure entry $0$, then the proof gives its resolving charts without the Statements. The cases that are met are not known in advance, so we do not state this as a theorem.

(d) For function fields of transcendence degree at most $3$, [resolution of singularities of threefolds over perfect fields is known, and local uniformization in transcendence degree at most $3$ follows]{.unproved latex-cmd="hbwarn"}; the resolution of threefolds is due to Cossart and Piltant [CP08, CP09] (Section 1.5). Theorem 17.5.1 does not reprove it: for $n = 3$ it still uses Statement X over bases of transcendence degree $2$, which is proved in Lean. [Over bases of transcendence degree $1$ it is Corollary 22.3.5, which rests on the resolution of surfaces. Statement T in transcendence degree $3$ it can take from Corollary 17.2.14, which itself rests on [CP08], [CP09] and [CJS20]]{.unproved latex-cmd="hbwarn"}.

Statement T in transcendence degree $n \ge 4$ is not known. [Corollary 17.2.14 proves it for $n \le 3$, with monomial charts from resolution theorems proved outside the book]{.unproved latex-cmd="hbwarn"}, and Remark 17.2.15 explains why this route is circular for $n \ge 4$. As Remark 17.2.10 says, the only approach that remains there is through Statement F. Over a perfect field Statement F does give Statement T: Question 25.2.2 has a positive answer, by a proof in Lean outlined in Section 19.3. Statement F is open, so Statement T in transcendence degree $n \ge 4$ stays open, and Theorems 22.1.3 and 22.1.4 assume Statement F and not Statement T. So Statement M over perfect fields in transcendence degree at least $4$, as proved here, depends on Part V as mathematics, even though Part IV uses no result of Part V as text.

There is no new example in this section. The examples of Section 17.4 and the logical chart of Figure 17.4.1 show the whole route: the arc valuation reaches Theorem 15.2.3 in one step, and Figure 17.4.1 shows which inputs a general field needs.
