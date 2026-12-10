---
title: The case of p-degree at most m, and the form of the open case
nodes: []
sources: [Kuh-book, Mat, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The case of p-degree at most m, and the form of the open case

This section proves HR($F$) for each field $F$ of the Setting with $d \le m$, where $[\hat F : \hat F^p] = p^d$ as in Lemma 6.1.3 (Theorem 6.8.3). This extends Theorem 6.6.7 from $d = s$ to each $d \le m$. The section also proves a converse: if $F \subseteq C_z$ for some $z \in F^m$, then $d \le m$ (Corollary 6.8.10). So a good $x$ with $F \subseteq C_x$ exists exactly when $d \le m$, and this is the case exactly when $\hat F$ is not separable over $F$ (Corollary 6.8.14). In the other case, $d = m + 1$, each transcendence basis of the henselization $F^h$ is analytically bounded in the sense of Section 3.52 (Theorem 6.8.12), and HR($F$) depends only on the henselian field $F^h$ (Corollary 6.8.13). The section states the open case in this form (Problem 6.8.16), and it answers two questions of Section 6.6.

All statements of this section are claims with a written proof, or known facts with a proof, apart from the open problem and one quoted remark. This section does not solve Problem 6.1.2. It does not prove HR($F$) when $d = m + 1$. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The idea

Section 6.6 needs $d = s$ only in Lemma 6.6.6. There the condition gives a $p$-basis of $\hat F$ that consists of elements of $F$ with values that are linearly independent over $\mathbb{Q}$. When $d \le m$ such a $p$-basis exists for another reason. A $p$-basis stays a $p$-basis when we multiply its elements by $p$-th powers, and this moves their values freely in their classes modulo $p\Gamma_F$. Each class is large, because $p\Gamma_F$ has the rational rank $m$ (Lemma 6.8.1). Then Proposition 6.6.5 and Theorem 6.6.3 apply as before.

For the converse, assume that $F \subseteq C_z$ with $z \in F^m$. Let $H$ be the henselization of $F$, and let $M$ be the set of the elements of $H$ that are algebraic over $k(z)$. A Galois argument with an almost trace shows that each element of $H$ is a limit of elements of the perfect closure of $M$ (Proposition 6.8.8). This is a form of the theorem of Ax, Sen and Tate. The field $M$ has the $p$-degree at most $p^m$. A complete field between $\hat M$ and the completion of the perfect closure of $\hat M$ has a $p$-degree at most that of $\hat M$ (Theorem 6.8.6). So $d \le m$. The proof of Theorem 6.8.6, given as Theorem 7.2.9, uses the equivalence of norms on a vector space of finite dimension over a complete field (Lemma 6.8.4).

For $d = m + 1$ the converse gives finite distances $\Lambda_i$ in Lemma 3.52.9, and so a bound in the sense of Definition 3.52.3. Conversely, an analytically bounded system of generators is $p$-independent in the completion, by the perturbation theorem 3.52.6 (Proposition 6.8.11).

### The setting of this section

We use the notation of Section 6.1, the facts (F1) to (F5), and the setting of Section 6.6 with the fact (F6). So $\Omega$ is the completion of an algebraic closure of $\hat F$, for a subfield $L \subseteq \Omega$ we write $\tilde L$ for the algebraic closure of $L$ in $\Omega$, and closures are taken in $\Omega$. For each $z \in F^m$ we write $C_z$ for the closure of $\widetilde{k(z)}$, also when the values of $z$ are not linearly independent over $\mathbb{Q}$. By (F6), $C_z$ is algebraically closed. We write $F^h = h_\Omega(F)$ for the henselization of $F$ in $\Omega$. The field $\hat F$ is henselian by (F5), so $F^h \subseteq \hat F$ by Lemma 3.52.1, part 1, and $F$ is dense in $F^h$.

For a subset $A$ of a valued field and an element $c$ we put $\operatorname{dist}(c, A) = \sup_{a \in A}\nu(c - a) \in \mathbb{R} \cup \{\infty\}$. A finite family $(b_1, \dots, b_e)$ in a field $L$ of characteristic $p$ is $p$-independent in $L$ if the $p^e$ monomials $b^\alpha = \prod_ib_i^{\alpha_i}$ with $\alpha \in \{0, \dots, p - 1\}^e$ are linearly independent over $L^p$. If $L = L^p(b)$, then these monomials span $L$ over $L^p$. So a maximal $p$-independent subfamily of $b$ is a $p$-basis of $L$, and a family of $e$ elements that generates $L$ over $L^p$ is a $p$-basis if $[L : L^p] = p^e$.

### The case d at most m

**Lemma 6.8.1 (a $p$-basis of the completion with independent values).** Let $(F, \nu)$ be in the Setting with $d \le m$. Then there are $b_1, \dots, b_d \in F$ that are a $p$-basis of $\hat F$, such that $\nu(b_1), \dots, \nu(b_d)$ are linearly independent over $\mathbb{Q}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.3.9, `Singularity.T3PBasisChoice.exists_isPBasis_completion_linearIndependent` (tamnd/singularity-lean#843), with Steps 1 to 3 from tamnd/singularity-lean#796. No named hypothesis.

*Proof.* See Lemma 7.3.9, which gives the full proof. $\square$

**Lemma 6.8.2 (a good $x$ when $d \le m$).** Let $(F, \nu)$ be in the Setting with $d \le m$. Then there is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, such that $\{x_1, \dots, x_d\}$ is a $p$-basis of $\hat F$.

Status: a claim with a written proof. It follows the second part of the proof of Lemma 6.6.6, with $d$ in place of $s$. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.3.10, part 1, `Singularity.T3PBasisChoice.exists_good_family` (tamnd/singularity-lean#843), with Steps 3 to 5 from tamnd/singularity-lean#818. No named hypothesis.

*Proof.* See Lemma 7.3.10, part 1, which gives the full proof. $\square$

**Theorem 6.8.3 (the case $d \le m$).** Let $(F, \nu)$ be in the Setting with $d \le m$, that is, $[\hat F : \hat F^p] \le p^m$. Then there is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, with $F \subseteq C_x$. For this $x$ the conclusions of Theorem 6.6.3 hold: there is $t' \in F$ such that $F | k(x, t')$ is finite and separable, $k(x, t')$ is dense in $F$, and there is an embedding of $F$ in $k(x, t')^h$ over $k(x, t')$ that respects the valuations. So HR($F$) holds, and M($F$) holds by Corollary 6.6.8.

Status: a claim with a written proof. The part on M($F$) has the quoted input of Corollary 6.6.8: Proposition 3.50.7 and, through it, Theorem 3.47.2 in case (a) and Lemma 3.45.8. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.3.12 and Corollary 7.3.14. The part on HR($F$) is `Singularity.T3CaseDAtMostM.caseDAtMostM` (tamnd/singularity-lean#882), in the setting that the Lean line of Theorem 7.3.12 gives, with no named hypothesis. The part on M($F$) uses the named hypotheses of Corollary 7.3.14. The bridge from `caseDAtMostM` to the named hypothesis `Singularity.T3Assembly.HRSmall` is `Singularity.T3HRSmall.hrSmall` (tamnd/singularity-lean#945), with the named hypothesis `Singularity.T3HRSmall.CompletionIsAlgClosed`, as for Theorem 7.3.22.

*Proof.* See Theorem 7.3.12 for HR($F$) and Corollary 7.3.14 for M($F$), which gives the full proof. Remark 7.3.16, item 5, explains why the two parts are proved apart. $\square$

Theorem 6.6.7 is the case $d = s$ of Theorem 6.8.3, because $s \le m$ by Lemma 3.55.6, part 1. The proof of Theorem 7.3.12 does not use $d = s$ in a hidden way. Proposition 6.6.5 asks only that the values of $x$ are linearly independent over $\mathbb{Q}$ and that a subset $B$ of the $x_i$ is a $p$-basis of $\hat F$. Its proof, given as Proposition 7.3.7, does not use the classes of the values of the elements of $B$ modulo $p\Gamma_F$. Step 1 uses that $B$ lies in the closure $D$ of $k(x, u)$, that $B$ is a $p$-basis of $\hat F$ and that $\hat F | D$ is finite. Steps 2 to 4 use that $\tilde K$ has the value group $\mathbb{Q}\Gamma_F$ and the residue field $k$. Theorem 6.6.3 does not use $d$. In Section 6.6 the condition $d = s$ is used only in Lemma 6.6.6, where the $p$-basis comes from values that are linearly independent modulo $p\Gamma_F$.

### The p-degree in the completed perfect closure

In Lemmas 6.8.4 and 6.8.5 and in Theorem 6.8.6 a valued field has characteristic $p$ and rank one: its values are real numbers, and its valuation is not trivial. It need not be in the Setting.

**Lemma 6.8.4 (the distances to the $p$-th powers are comparable).** Let $M \subseteq N$ be valued fields, with $N$ complete, and let $b = (b_1, \dots, b_e)$ be a finite family in $M$ with $M = M^p(b)$. Assume that $b$ is $p$-independent in $N$. Then there is a real number $C$ such that for each $c \in M$ and each $y \in N$

$$\nu(c - y^p) \le \operatorname{dist}(c, M^p) + C.$$

Status: a claim with a written proof. The equivalence of norms is quoted. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.2.7, `Singularity.T3CompletionDegree.exists_valuation_sub_pow_le` (tamnd/singularity-lean#709, on `main`), in multiplicative form.

*Proof.* See Lemma 7.2.7, which gives the full proof. $\square$

**Lemma 6.8.5 (an element of the completed perfect closure).** Let $M$ be a complete valued field with $M = M^p(b)$ for a finite family $b$. Let $M^{1/p^\infty}$ be the perfect closure of $M$, with the unique extension of the valuation, and let $P$ be its completion. Let $u \in P$ with $u \notin M^{1/p^n}$ for each $n \ge 0$. Let $N$ be a complete field with $M(u) \subseteq N \subseteq P$. Then $b$ is not $p$-independent in $N$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Lemma 7.2.8, `Singularity.T3PDegreeAtMostM.not_linearIndependent_of_mem_closure` (tamnd/singularity-lean#789), in a stronger form that needs only $u \notin M$. No named hypothesis.

*Proof.* See Lemma 7.2.8, which gives the full proof. $\square$

**Theorem 6.8.6 (the $p$-degree in the completed perfect closure).** Let $M$ be a complete valued field of characteristic $p$ and rank one with $[M : M^p] = p^e < \infty$. Let $P$ be the completion of the perfect closure $M^{1/p^\infty}$, and let $N$ be a complete field with $M \subseteq N \subseteq P$. Then $[N : N^p] \le p^e$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.2.9, `Singularity.T3PDegreeAtMostM.finiteDimensional_and_pDegree_le` (tamnd/singularity-lean#789). No named hypothesis.

*Proof.* See Theorem 7.2.9, which gives the full proof. $\square$

For $M = k((x))$ the theorem says that each complete field between $k((x))$ and the completion of the perfect closure of $k((x))$ has the $p$-degree at most $p$.

### The closure of an algebraic closure

**Lemma 6.8.7 (the almost trace).** Let $M'$ be a perfect henselian valued field of rank one and characteristic $p$, and let $\bar M$ be an algebraic closure of $M'$ with the extension of $\nu$. Let $\alpha \in \bar M$, and let $\Delta = \min_\sigma\nu(\sigma\alpha - \alpha)$, the minimum over $\sigma \in \operatorname{Aut}(\bar M | M')$. Then for each $\varepsilon > 0$ there is $a \in M'$ with $\nu(\alpha - a) \ge \Delta - \varepsilon$.

Status: a known fact. We give the proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

Lean: as for Lemma 7.2.10, `Singularity.T3AxSenTate.exists_valuation_sub_le_two_mul` (tamnd/singularity-lean#800). No named hypothesis.

*Proof.* See Lemma 7.2.10, which gives the full proof. $\square$

**Proposition 6.8.8 (the invariants of the closure).** Let $(H, \nu)$ be a henselian valued field of rank one and characteristic $p$. Let $\bar H$ be an algebraic closure of $H$, and let $\Omega_H$ be the completion of $\bar H$. Let $K \subseteq H$ be a subfield, let $\tilde K$ be the algebraic closure of $K$ in $\Omega_H$, and let $C$ be the closure of $\tilde K$ in $\Omega_H$. Put $M = \tilde K \cap H$. If $H \subseteq C$, then $H$ lies in the closure of the perfect closure $M^{1/p^\infty} \subseteq \tilde K$ of $M$.

Status: a claim with a written proof. It is a form in characteristic $p$ of the theorem of Ax, Sen and Tate (see the notes and references). It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

Lean: as for Proposition 7.2.11, `Singularity.T3AxSenTate.subset_closure_rootSet` (tamnd/singularity-lean#800), for a subfield $H$ that is henselian in the form of the definition `IsHenselianIn`. No named hypothesis.

*Proof.* See Proposition 7.2.11, which gives the full proof. That proof adds a step that the earlier proof here did not give: the image of the restriction map is closed. $\square$

**Theorem 6.8.9 (the closure bounds the $p$-degree).** Let $k$ be a perfect field of characteristic $p$, let $(H, \nu)$ be a henselian valued field of rank one that contains $k$, and let $z_1, \dots, z_m \in H$. Use the notation of Proposition 6.8.8 for $K = k(z)$, and assume that $H \subseteq C$. Let $\hat H$ be the closure of $H$ in $\Omega_H$, and let $P$ be the closure of $M^{1/p^\infty}$ in $\Omega_H$. Then $\hat M \subseteq \hat H \subseteq P$, and

$$[\hat H : \hat H^p] \le [\hat M : \hat M^p] \le [M : M^p] \le p^m.$$

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. One line of the proof, on the valuation of $K$, is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.2.12, `Singularity.T3ClosurePDegree.finiteDimensional_and_pDegree_closure_le` (tamnd/singularity-lean#811). No named hypothesis.

*Proof.* See Theorem 7.2.12, which gives the full proof. $\square$

**Corollary 6.8.10 (the closure and the $p$-degree).** Let $(F, \nu)$ be in the Setting, and let $z \in F^m$ with $F \subseteq C_z$. Then $d \le m$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text. No outside expert has read it, and it is not in a journal.

Lean: as for Corollary 7.2.13, `Singularity.T3ClosurePDegree.finiteDimensional_and_pDegree_closure_le_of_subset` (tamnd/singularity-lean#811). No named hypothesis.

*Proof.* See Corollary 7.2.13, which gives the full proof. $\square$

The corollary does not ask that the values of $z$ are linearly independent over $\mathbb{Q}$, and it does not ask that $z$ is algebraically independent over $k$.

### Analytically bounded generators

We use the notions of Section 3.52: the Hasse derivatives, a bound (Definition 3.52.3) and the distances $\Lambda_i$ (Lemma 3.52.9).

**Proposition 6.8.11 (bounded generators are $p$-independent in the completion).** Let $k$ be a perfect field of characteristic $p$, let $\zeta = (\zeta_0, \dots, \zeta_n)$ be algebraically independent over $k$, let $E = k(\zeta)$, and let $\nu$ be a valuation of rank one of $E$ such that $(\zeta, \nu)$ is analytically bounded. Then $\zeta$ is $p$-independent in the completion $\hat E$, and $[\hat E : \hat E^p] = p^{n+1}$.

Status: a claim with a written proof, from Theorem 3.52.6. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: as for Proposition 7.2.14, `Singularity.T3BoundedPIndependent.pDegree_closure_eq_of_isAnalyticBound` (tamnd/singularity-lean#941), with no named hypothesis.

*Proof.* See Proposition 7.2.14, which gives the full proof. $\square$

Remark 3.52.7 uses this argument in a special case.

**Theorem 6.8.12 (the analytic bound and the $p$-degree).** Let $(F, \nu)$ be in the Setting, and let $\zeta = (\zeta_0, \dots, \zeta_m) \in (F^h)^{m+1}$ be algebraically independent over $k$. Give $E = k(\zeta)$ the restriction of $\nu$. Then $(\zeta, \nu)$ is analytically bounded if and only if $d = m + 1$. If $d = m + 1$, then the distances $\Lambda = (\Lambda_0, \dots, \Lambda_m)$ of Lemma 3.52.9 are finite, and $\Lambda$ is a bound.

Status: a claim with a written proof, from Theorem 6.8.9, Lemma 3.52.10 and Proposition 6.8.11. It had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check is in the text. The first paragraph of the proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

Lean: as for Theorem 7.2.15. The claim for $d = m + 1$ is proved by `Singularity.T3AnalyticBound.exists_pos_le_valuation_sub` (tamnd/singularity-lean#866), `Singularity.T3OneVariableBound.exists_pos_valuation_hasseDeriv_eval_mul_le` (tamnd/singularity-lean#870) and `Singularity.T3DistanceBound.exists_isAnalyticBound` (tamnd/singularity-lean#889). The direction "bounded implies $d = m + 1$" is `Singularity.T3BoundedPDegree.pDegree_closure_eq_of_isAnalyticBound` (tamnd/singularity-lean#942), with Proposition 6.8.11 (tamnd/singularity-lean#941). No named hypothesis.

*Proof.* See Theorem 7.2.15, which gives the full proof. $\square$

**Corollary 6.8.13 (the perturbation theorem when $d = m + 1$).** Let $(F, \nu)$ be in the Setting with $d = m + 1$.

1. Assume that there is $\zeta \in (F^h)^{m+1}$, algebraically independent over $k$, with $h_{F^h}(k(\zeta)) = F^h$, such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$. Then HR($F$) and M($F$) hold.
2. Let $F'$ be a field with $F \subseteq F' \subseteq F^h$ and $[F' : F] < \infty$, and assume that HR($F'$) holds. Then HR($F$) holds.
3. HR($F$) holds if and only if there is $\zeta$ as in part 1.

Status: a claim with a written proof. Parts 1 and 2 had one line by line check inside the project by a reader of the project who did not write them. No false step was found in part 1, and the repair of that check is in the proof of part 2. Part 3 is new in this text and had no check by a second person. The part on M($F$) has the quoted input of Theorem 3.52.13 through Proposition 3.50.7. No outside expert has read it, and it is not in a journal.

Lean: as for Corollary 7.2.16. Part 1, HR($F$), is `Singularity.T3RationalGenerators.hasRationalHenselianSubfield_of_isHenselianGeneratingFamily` (tamnd/singularity-lean#866), with no named hypothesis, and the claim M($F$) uses the named hypothesis `RationalM`. Part 2 is `Singularity.T3RationalHenselian.hasRationalHenselianSubfield_of_le_henselization` (tamnd/singularity-lean#847). Part 2 for each $d$ is `Singularity.T3DenseRationalAll.hasRationalHenselianSubfield_of_le_henselization` (tamnd/singularity-lean#973), with the named hypothesis `CompletionIsAlgClosed` for $d \le m$. Part 3 is `Singularity.T3RationalGenerators.exists_isHenselianGeneratingFamily` (tamnd/singularity-lean#866).

*Proof.* See Corollary 7.2.16, which gives the full proof. Remark 7.2.17 explains how that proof gets HR($F$) without Theorem 3.47.2, and Exercise 6 of Section 7.2 extends part 2 to $d \le m$. $\square$

So when $d = m + 1$, HR($F$) depends only on the henselian valued field $F^h$ over $k$.

### Five equivalent conditions

**Corollary 6.8.14 (the case $d \le m$).** Let $(F, \nu)$ be in the Setting. These conditions are equivalent.

1. $d \le m$.
2. There is $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ and $F \subseteq C_x$.
3. There is $z \in F^m$ with $F \subseteq C_z$.
4. For some transcendence basis $\zeta$ of $F^h$ over $k$, $(\zeta, \nu)$ is not analytically bounded. Equivalently, this holds for each transcendence basis.
5. The completion $\hat F$ is not separable over $F$.

If they hold, then HR($F$) and M($F$) hold.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it. Items 1 to 4 were found correct. A second form of item 5 was found false and is not stated (Remark 6.8.15). No outside expert has read it, and it is not in a journal.

Lean: as for Corollary 7.2.18, only the first step of the proof that items 1 and 5 are equivalent: `Singularity.T3CompletionDegree.pDegree_completion_eq_iff_linearIndependent` (tamnd/singularity-lean#736). No named hypothesis. The other steps are not joined in Lean.

*Proof.* See Corollary 7.2.18, which gives the full proof. Remark 7.2.19 repairs a step of the earlier proof of item 5 here. $\square$

**Remark 6.8.15 (a condition that is stronger).** If $F \cap \hat F^p \ne F^p$, then $d \le m$. Remark 7.2.20 gives the proof.

The converse is false. Let $p = 2$ and $m = 1$, let $e_0, e_1 \in k[[x]]$ be such that $x, e_0, e_1$ are algebraically independent over $k$, and put $F = k(x, e_0^2 + xe_1^2) \subseteq k((x))$ with the valuation by the order in $x$. Then $d = 1 = m$ and $F \cap \hat F^2 = F^2$. Example 7.2.21 gives the full computation.

Status: a claim with a written proof. The example was found in the line by line check of this section. The writer of this text repeated its computation, and it had no other check by a second person. The proof of the first claim is new in this text and had no check by a second person.

Lean: the first claim is `Singularity.T3CompletionDegree.exists_pDegree_completion_eq_pow_le_of_mem` (tamnd/singularity-lean#736), as for Remark 7.2.20. No named hypothesis. The example is not in Lean.

### The open case

By Corollary 6.8.14 and Theorem 6.8.3, HR($F$) can fail only when $d = m + 1$, that is, when $\hat F$ is separable over $F$. Then no $m$ elements $z$ of $F$ have $F \subseteq C_z$.

**Problem 6.8.16 (HR-an, the open case in henselian form).** Let $(F, \nu)$ be in the Setting, and assume that $\hat F$ is separable over $F$. Show that there is $\zeta \in (F^h)^{m+1}$ such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$ and $F^h$ is the henselization of $k(\zeta)$, that is, $h_{F^h}(k(\zeta)) = F^h$.

Status: solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields. These theorems give M($F$) for each $(F, \nu)$ in the Setting: Theorem 7.14.1, part 1, when $s < m$, and Theorem 5.1.1 when $s = m$. Proposition 3.50.7 turns M($F$) into HR($F$), so there are $x \in F^m$ and $t \in F$ with $\nu(x_1), \dots, \nu(x_m)$ linearly independent over $\mathbb{Q}$ and $k(x, t) \subseteq F \subseteq k(x, t)^h$. Then $\zeta = (x, t)$ has $h_{F^h}(k(\zeta)) = F^h$. Theorem 7.14.1 is a result of this project with a complete written proof, and Theorem 5.1.1 is a claim of this project with a written proof. The proofs are new, they are not yet in a journal, and no outside expert has read them. The problem was open when this section was written, and we keep its statement and the text after it as they were.

This statement is not in Lean.

Consider the statement that HR($F$) holds for each $(F, \nu)$ in the Setting. For $s = m$, Theorem 5.1.1 gives M($F$), and so HR($F$) by Proposition 3.50.7. For $s < m$ and $m \ge 3$, HR($F$) is Problem 6.1.2 in the form of Proposition 3.50.7. By this section, the statement for all fields of the Setting is equivalent to the statement of Problem 6.8.16. Indeed, a field with $d \le m$ has HR($F$) by Theorem 6.8.3. A field with $d = m + 1$ is a field with $\hat F$ separable over $F$ by Corollary 6.8.14, and for it HR($F$) is equivalent to the existence of $\zeta$ by Corollary 6.8.13, part 3. If $h_{F^h}(k(\zeta)) = F^h$, then $F^h$ is algebraic over $k(\zeta)$, so $\zeta$ is algebraically independent over $k$.

For a field $(F, \nu)$ of Problem 6.8.16 these facts hold.

- Each transcendence basis $\zeta$ of $F^h$ over $k$ has finite distances $\Lambda_0, \dots, \Lambda_m$ in Lemma 3.52.9, with the choice of $\tilde\nu$ of the proof of Theorem 7.2.15. The Hasse derivatives of $k(\zeta)$ satisfy the bound of Definition 3.52.3 with $C = \Lambda$. Let $L = h_{F^h}(k(\zeta))$. Then each $\zeta' \in L^{m+1}$ with $\nu(\zeta'_i - \zeta_i) > \Lambda_i$ for each $i$ has $h_L(k(\zeta')) = L$ (Theorem 6.8.12 and Theorem 3.52.6).
- HR($F$) is equivalent to: $h_{F^h}(k(\zeta)) = F^h$ for some $\zeta \in (F^h)^{m+1}$ such that $\nu(\zeta_1), \dots, \nu(\zeta_m)$ are linearly independent over $\mathbb{Q}$ (Corollary 6.8.13, part 3).
- A finite extension inside $F^h$ does not change the question. Let $F \subseteq F' \subseteq F^h$ with $[F' : F] < \infty$. Then $F'$ is in the Setting, its completion is $\hat F$, and $h_{F^h}(F') = F^h$ (Lemma 3.52.1, parts 0 and 2). So Corollary 6.8.13, part 3, for $F$ and for $F'$ shows that HR($F$) holds if and only if HR($F'$) holds.

**Remark 6.8.17 (a result after a finite extension of the base).** In a related setting, F.-V. Kuhlmann proves henselian rationality after a finite extension of the base: for $K = k(x)$ there is a finite extension $L$ of $K$ such that $F.L | L$ is henselian rational (F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508). We quote the statement only in this form. We did not check it line by line, and we did not compare its hypotheses with the Setting. Corollary 6.8.13, part 2, lets HR($F$) come down from a finite extension of $F$ inside $F^h$. A field $F.L$ of this kind need not lie in $F^h$, and this section does not treat that case.

Status: quoted. It was not checked line by line, and it is not used in the proofs.

This statement is not in Lean.

### Answers to the questions of Section 6.6

- Question 6.6.13, second part: yes. If $F \subseteq C_x$ for some $x \in F^m$, then $d \le m$ (Corollary 6.8.10). The corollary does not need that the values of $x$ are linearly independent over $\mathbb{Q}$.
- Question 6.6.15: yes. The condition $F \subseteq C_x$ gives $d \le m$ by Corollary 6.8.10, and then Theorem 6.8.3 gives $x' \in F^m$ with values that are linearly independent over $\mathbb{Q}$, $p$-independent in $F$, with $F \subseteq C_{x'}$.
- Question 6.6.13, first part: by Theorem 6.8.3 the answer is no as soon as there is a field in the Setting with $s < d \le m$. For such a field Theorem 6.8.3 gives $x$ with $F \subseteq C_x$, and $d \ne s$. This section gives no such field. Theorem 6.10.20 gives one with $m = 1$, $s = 0$, $d = 1$ and $F \subseteq C_x$, so the answer is no.
- Question 6.6.14: this section does not treat it.

Theorem 6.8.3 also gives M($F$) for the fields of Question 6.5.5 with $d \le m$. So that question stays open only for the fields with $d = m + 1$.

### What this section does not prove

- It does not prove HR($F$) when $d = m + 1$, and so it does not prove HR($F$) for each field of the Setting. Problem 6.8.16 is open.
- It does not solve Problem 6.1.2. It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not prove M($F$) without the input of Corollary 6.6.8 and of Theorem 3.52.13: Proposition 3.50.7, Theorem 3.47.2 in case (a) and Lemma 3.45.8. When $\Gamma_F$ is not finitely generated, case (a) of that theorem has no literature support known to the project.
- It gives no field in the Setting with $s < d \le m$. So it does not answer the first part of Question 6.6.13, and it gives no field for which Theorem 6.8.3 gives HR($F$) and Theorem 6.6.7 does not.
- It does not answer Question 6.6.14, and it does not compute $d$ for a given field, apart from the field of Remark 6.8.15.

### Status

- Lemmas 6.8.1, 6.8.2, 6.8.4 and 6.8.5, Theorems 6.8.3, 6.8.6, 6.8.9 and 6.8.12, Propositions 6.8.8 and 6.8.11, Corollaries 6.8.10 and 6.8.13 and items 1 to 4 of Corollary 6.8.14 are claims with a written proof. Lemma 6.8.7 is a known fact with a proof. They had a line by line check by a reader of the project who did not write them, and the repairs of that check are in the text. No outside expert has read them, and they are not in a journal.
- The repairs of that check are these. In the proof of Corollary 6.8.10, $\Omega_H$ is the closure in $\Omega$ of the algebraic closure of $H$, so that it contains $C_z$. In the proof of Theorem 6.8.12, $\tilde\nu$ is chosen through an embedding in $\Omega$, so that no conjugacy of the extensions of $\nu$ is needed. Corollary 6.8.13, part 2, has a new proof through Lemma 3.52.1. A second form of item 5 of Corollary 6.8.14, $F \cap \hat F^p \ne F^p$, was false, and Remark 6.8.15 gives the counterexample.
- These parts are new in this text and had no check by a second person: the line on the valuation of $K$ in the proof of Theorem 6.8.9, the first paragraph of the proof of Theorem 6.8.12, part 3 of Corollary 6.8.13, the proof of item 5 of Corollary 6.8.14 as written here, the first claim of Remark 6.8.15, and the three facts after Problem 6.8.16.
- The quoted facts are the equivalence of norms on a vector space of finite dimension over a complete field of rank one, the fact that a relatively algebraically closed subfield of a henselian field is henselian, the restriction isomorphism of Galois groups, the trace of a finite separable extension, and the criterion of MacLane. Remark 6.8.17 is quoted and not checked.
- Sections 7.2 and 7.3 now give the full proofs of the numbered statements of this section, and the notes above on repairs and new parts refer to those proofs.
- M($F$) in Theorem 6.8.3 and in Corollary 6.8.13 depends on Proposition 3.50.7, on Theorem 3.47.2 in case (a), and on Lemma 3.45.8.
- Problem 6.8.16 is open. Section 6.10 answers the first part of Question 6.6.13 and Question 6.6.14.
- Most numbered statements of this section are in Lean in the form of the matching statements of Sections 7.2 and 7.3 (the declarations named there). Proposition 6.8.11 and Theorem 6.8.12 are in Lean in full (tamnd/singularity-lean#941, tamnd/singularity-lean#942), and Corollary 6.8.14 only in its first step. The part on M($F$) in Theorem 6.8.3 and in Corollary 6.8.13 uses named hypotheses. The example of Remark 6.8.15 is not in Lean. The map has no nodes for these statements yet.

### Notes and references

Proposition 6.8.8 is a form in characteristic $p$ of the theorem of Ax, Sen and Tate on the invariants of the Galois group in the completion of an algebraic closure. Ax proves the theorem in J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417 to 428. The proof here with an almost trace works because a perfect field of characteristic $p$ has elements of trace $1$ with a value near $0$. We did not compare the proof with the paper. Lemma 6.8.7 is a known fact. We know no source for Theorems 6.8.3, 6.8.6 and 6.8.12 in this form. This was not checked against the literature in full, and it does not show that they are new.

- N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2. Used: the equivalence of norms in Lemma 6.8.4.
- S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984, Section 2.3.3. Used: the equivalence of norms in Lemma 6.8.4, as a second source.
- J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417 to 428. Not used. Cited for Proposition 6.8.8.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Not used in the proofs. Quoted in Remark 6.8.17, and not checked line by line.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and algebraic closures, through (F1), (F5) and (F6), and the fact that a relatively algebraically closed subfield of a henselian field is henselian, in Proposition 6.8.8.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter VI, Section 1 (the restriction isomorphism of Galois groups) in Proposition 6.8.8, and Chapter VI, Section 5 (the trace) in Lemma 6.8.7.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases and the criterion of MacLane for separability), through (F3), Lemma 3.55.5 and Corollary 6.8.14.
