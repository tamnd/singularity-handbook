---
title: The exact distance of an Artin-Schreier generator
nodes: []
sources: [Kuh10, Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The exact distance of an Artin-Schreier generator

This section proves an exact formula for the distance of an Artin-Schreier root to a union base, and it uses the formula for a second proof of the tie theorem, Theorem 5.3.7. Let $\theta$ be a root of $\wp(X) = g$. Assume that $\tau = \operatorname{dist}(\theta, K_{G_0})$ is finite, that the supremum is not attained, and that $\tau \le 0$. Then $\operatorname{dist}(g, K_{G_0}) = p\tau$ (Theorem 5.7.5, part 1). If $\theta$ generates a defect step over a henselian field with the value group $G_0$, then these hypotheses hold, and so $\operatorname{dist}(\theta, K_{G_0}) = \frac1p\operatorname{dist}(\wp(\theta), K_{G_0}) \le 0$ (Theorem 5.7.5, part 3). The formula needs no hypothesis on the value group of $K_{G_0}(\theta)$, and it proves the bound $\le 0$. Lemma 4.2.34 assumes both.

The input is that the henselization of a union base is defectless (Theorem 5.7.1). Theorem 5.2.6 proves only that it is algebraically maximal. Defectlessness gives best approximations in finite extensions, and with them the separation of an admissible element from the algebraic elements (Proposition 5.7.2). Remark 5.7.7 shows that algebraic maximality is sufficient for the formula if we use [Kap42, Theorem 3]. Example 5.7.6 shows that the formula fails over the field of Example 5.2.7, which is not algebraically maximal.

The section also moves Lemmas 4.2.33 to 4.2.41 and the route of Remark 4.2.42 to the union base (Propositions 5.7.2 and 5.7.3). With them, the lemmas on admissible pairs hold over a union base with no use of [Kap42, Theorem 3], and they hold for each admissible element of an algebraically closed field, not only for an element of a Hahn field (Proposition 5.7.4). Corollary 5.7.8 gives the exact distance of the element $T$ of the Frobenius reduction. Theorem 5.7.9 proves the conclusion of Theorem 5.3.7 again, for a coordinate $s$ in $\Omega_H$. Its last step finds a root of $\wp(X) = g^*$ in the field $N'$ and gets the contradiction there. It does not extend the embedding $\iota$ to that root. Remarks 5.7.10 and 5.7.11 compare the results with Theorems 4.4.2, 4.4.4, 5.3.7 and 5.3.8, and they say where Chapter 5 can drop [Kap42, Theorem 3].

The research notes of the project contain a first form of Theorems 5.7.1, 5.7.5 and 5.7.9. We checked each step. The last part of the section lists the changes.

### The setting of the section

Let $(G_0, \Gamma_0)$ be a union base pair (Definition 5.2.1). In this section we fix these data.

- (S1) A field $\Omega_*$ that is algebraically closed and contains $k$, with a valuation $\nu$ of rank one that is trivial on $k$ and has the residue field $k$.
- (S2) A homomorphism $G_0 \to \Omega_*^\times$, $g \mapsto x^g$, with $\nu(x^g) = g$ for each $g \in G_0$.

We use two cases. In case (a), $\Omega_*$ is an algebraic closure $\Omega_0$ of $H_{G_0}$ with the unique extension of $\nu$ (Proposition 5.3.3), and $x^g$ is the monomial $X^g$ of $H_{G_0}$. If $G \subseteq G_0$ with a finite index, we take $\Omega_0 = \Omega_H$. In case (b), $\Omega_*$ is the field $\Omega$ of Section 5.4, $G_0 \subseteq G' = n_0^{-1}G$, and $x^g = \varphi'(g)$ (Lemma 5.4.1, part 1). In both cases the residue field of $\Omega_*$ is algebraic over $k$, so it is $k$, and (S1) and (S2) hold.

Put $K_{G_0} = k(x^{G_0}) \subseteq \Omega_*$ and $B_0 = h_{\Omega_*}(K_{G_0})$, and let $A_0$ be the algebraic closure of $K_{G_0}$ in $\Omega_*$. The proof of Lemma 5.4.1, parts 2 and 3, uses only (S1) and (S2). So $K_{G_0}$ has the value group $G_0$ and the residue field $k$, and there is exactly one valued isomorphism $\iota_0 \colon B_0 \to h_{H_{G_0}}(k(X^{G_0}))$ with $\iota_0(x^g) = X^g$ for each $g \in G_0$. Also $B_0 = \bigcup_iB_i$ with $B_i = h_{\Omega_*}(K_{G_i})$ for a chain of levels $(G_i)$ (Lemma 5.2.2, part 6), and $B_0$ has the value group $G_0$ and the residue field $k$ (Theorem 4.2.11, part 2). In case (a), $B_0 \subseteq H_{G_0}$ by Theorem 4.2.11, part 1, and Lemma 5.2.4, part 3, and $\iota_0$ is the identity. The field $K_{G_0}$ is dense in $B_0$ (Theorem 4.2.11, part 3). So $\operatorname{dist}(u, K_{G_0}) = \operatorname{dist}(u, B_0)$ for each $u \in \Omega_*$, and one supremum is attained exactly when the other supremum is attained.

A pair $(K_{G_0}, s)$ with $s \in \Omega_*$ is *admissible* if $\operatorname{dist}(s, K_{G_0})$ is finite and the supremum is not attained. For an admissible pair, the numbers $\beta_j(h)$, the set $M(h)$ and the index $J(h)$ are as in Definition 4.2.3. A statement of Section 4.2 is *read over $K_{G_0}$ inside $\Omega_*$* when it is read over the union base $K_{G_0}$ as in Section 5.3, with $\Omega$ replaced by $\Omega_*$. In case (b), a statement on elements of the Hahn field is used through $\iota_0$.

### A union base is defectless

**Theorem 5.7.1 (a union base is defectless).** Let $D \subseteq \Omega_*$ be a finite extension of $B_0$, with the value group $\Gamma_D$. Then $D$ has the residue field $k$, and $[D : B_0] = (\Gamma_D : G_0)$. So $B_0$ is defectless, and it is algebraically maximal.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] (Lemma 5.2.5). For $G_0 = G$ in case (b), $B_0 = K_\infty$ (Lemma 5.4.1, part 3), and the statement is Lemma 3.55.14, part 3, with another proof. We do not claim that the statement is new. The argument of the research notes had one check by a reader of the project who did not write it. This text had no second reader. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The residue field of $D$ lies in the residue field $k$ of $\Omega_*$, so it is $k$. Write $D = B_0(\alpha_1, \dots, \alpha_n)$. Fix a level $G_i$, and put $L_i = B_i(\alpha_1, \dots, \alpha_n) \subseteq D$, $V_i = \Gamma_{L_i}$ and $A_i = V_i \cap G_0$. Each element of $G_0/G_i$ has a finite order, so $B_0$ is algebraic over $B_i$, the elements $\alpha_j$ are algebraic over $B_i$, and $L_i$ is a finite extension of $B_i$. It is henselian (Theorem 4.2.11, part 4), and its residue field is $k$.

The degree of $L_i$. The field $K_{G_i}$ is $k(x^{b_1}, \dots, x^{b_m})$ for a basis $b_1, \dots, b_m$ of $G_i$ of positive numbers, with the monomial valuation (Lemma 5.2.4, part 1, and Lemma 5.4.1, part 2). The proof of Lemma 5.2.5 uses only these facts. So $B_i$ is defectless, and $[L_i : B_i] = (V_i : G_i)$, because the residue degree is $1$.

The monomials in $L_i$. Let $a \in A_i$. Take $d$ prime to $p$ with $da \in G_i$. This is possible because $a \in G_0$ and $\Gamma_0 \subseteq G_i$. Then $(x^a)^d = x^{da} \in K_{G_i} \subseteq L_i$, and there is $z \in L_i$ with $\nu(z) = a = \nu(x^a)$. Lemma 3.55.10, part 3, with $N = L_i$, $y = x^a$ and this $z$, gives $x^a \in L_i$. Put $C_i = B_i(x^{A_i})$. Then $C_i \subseteq L_i \cap B_0$. The monomials $x^a$ for a system of representatives of $A_i/G_i$ have values in distinct classes modulo the value group $G_i$ of $B_i$, so they are linearly independent over $B_i$. The index $(A_i : G_i)$ is at most $(V_i : G_i)$, so it is finite, and $[C_i : B_i] \ge (A_i : G_i)$. So
$$[L_i : C_i] = \frac{[L_i : B_i]}{[C_i : B_i]} \le \frac{(V_i : G_i)}{(A_i : G_i)} = (V_i : A_i).$$
The count. The field $B_0L_i$ contains $B_0$ and each $\alpha_j$, and it lies in $D$, so it is $D$. A basis of $L_i$ over $C_i$ spans $B_0L_i$ over $B_0$, because $C_i \subseteq B_0$. So $[D : B_0] \le [L_i : C_i] \le (V_i : A_i)$. Next, $(V_i : A_i) = (V_i : V_i \cap G_0) = (V_i + G_0 : G_0) \le (\Gamma_D : G_0)$, because $V_i$ and $G_0$ lie in $\Gamma_D$. The fundamental inequality (Theorem 4.2.10) gives $(\Gamma_D : G_0) \le [D : B_0]$. So all these numbers are equal, and $[D : B_0] = (\Gamma_D : G_0)$.

Algebraic maximality. Let $D'$ be an immediate algebraic extension of $B_0$. We can take $D' \subseteq \Omega_*$, because $\Omega_*$ is algebraically closed and $B_0$ is henselian. For $\alpha \in D'$ the field $D = B_0(\alpha)$ is finite and immediate over $B_0$, so $[D : B_0] = (\Gamma_D : G_0) = 1$, and $\alpha \in B_0$. $\square$

The proof is the proof of Theorem 5.2.6, with a finite extension $D$ in place of an immediate one. Example 5.2.7 shows that the hypothesis on the orders in $G_0/\Gamma_0$ is needed: there $K_{G_0}^h$ has an immediate extension of degree $p$.

### The lemmas of Section 4.2 on exact distances

**Proposition 5.7.2 (Lemmas 4.2.33 to 4.2.41 over a union base).** Lemmas 4.2.33 to 4.2.36, Corollary 4.2.37, Lemma 4.2.39, Lemma 4.2.40 and Proposition 4.2.41 hold when they are read over $K_{G_0}$ inside $\Omega_*$. In Lemmas 4.2.35 and 4.2.36 and in Corollary 4.2.37 we are in case (a). Remark 4.2.38, part 1, holds for Theorem 5.3.7, over the union base $K_{G_\lambda}$.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] through Theorem 5.7.1 (Lemma 4.2.40 and Proposition 4.2.41). The proofs are those of Section 4.2 with the changed lines below. We do not claim that the statements are new. The changed lines had no check by a reader of the project who did not write them.

Lean: `Singularity.exists_forall_valuation_sub_le_of_card_mul_finrank_eq` (a best approximation in a finite extension with $ef = n$; in part: this is Lemma 4.2.40, part 2, with the equality $ef = n$ as a hypothesis, and Theorem 5.7.1 is not in Lean)

*Proof.* We list the changed lines.

1. Lemma 4.2.33. The hypothesis is that $K_{G_0}(u)$ has the value group $G_0$. Lemma 5.3.1 with $L = K_{G_0}$ replaces Lemma 4.2.18. Its proof uses only the monomial valuation, so it holds in $\Omega_*$. The classes of $\gamma_1, \dots, \gamma_m$ form a basis of $G_0/pG_0$ by Lemma 5.2.2, part 2. So the terms $z^aw_a^p$ with $a \ne 0$ have values outside $pG_0$, in pairwise distinct classes. The rest is unchanged.
2. Lemma 4.2.34. The proof uses Lemma 4.2.33, part 2, and Lemmas 4.2.15, part 4, and 4.2.21, part 2. It holds as it is.
3. Lemma 4.2.35. Lemma 5.2.2, part 5, replaces the first paragraph of the proof: it gives the unique form $\epsilon = p^{n(\epsilon)}\rho(\epsilon)$ with $\rho(\epsilon) \in G_0 \setminus pG_0$. For $\epsilon \in G_0$ and $i \le n(\epsilon)$, $\epsilon/p^i \in G_0$, so $x^{\epsilon/p^i} \in K_{G_0}$. For such a finite sum $b$, $R_{\mathrm{fin}}(b)$ is the element $R(b)$ of Lemma 5.3.2.
4. Lemma 4.2.36 and Corollary 4.2.37. The element $w$ lies in $H_{G_0}$, and the roots lie in $\Omega_0$. Lemmas 4.2.15 and 4.2.16 are read over $K_{G_0}$ (Proposition 5.3.3, item 3). The proofs hold as they are.
5. Remark 4.2.38, part 1. In Steps 3 and 4 of Theorem 5.3.7 the base is $K_{G_\lambda}$, and $w = \iota(g^*) \in H_{G_\lambda}$. Step 3 there shows that $O = \kappa\xi^p$ is odd for $G_\lambda$ with $\operatorname{acc}(O) = 0$ and that $\operatorname{acc}(z) > 0$. Corollary 4.2.37 over $K_{G_\lambda}$ (item 4) gives $e' \in K_{G_\lambda}$ with $\nu(\vartheta - e') \notin G_\lambda$, and Step 4 ends as before. We did not check part 2 of the remark over a union base.
6. Lemma 4.2.39. The proof uses Lemma 4.2.25, read over $K_{G_0}$ (Proposition 5.3.3 for $s \in H_{G_0}$, or Proposition 5.7.3 below for $s \in \Omega_*$), and that the residue field of $\Omega_*$ is $k$.
7. Lemma 4.2.40. The field $M \subseteq \Omega_*$ is a finite extension of $B_0$. Theorem 5.7.1 replaces "the argument after Theorem 4.2.5" in part 1. The classes are taken modulo $G_0$. Part 2 uses the density of $K_{G_0}$ in $B_0$.
8. Proposition 4.2.41. Here $s \in \Omega_*$, and $A$ is $A_0$. The proof uses the density, Lemma 4.2.40, part 2 (item 7), and that $A_0$ is algebraically closed. It holds as it is. $\square$

**Proposition 5.7.3 (admissible pairs without Kaplansky's theorem).** Let $(K_{G_0}, s)$ be admissible with $s \in \Omega_*$. Then Lemma 4.2.23, Corollary 4.2.24 and Lemmas 4.2.25, 4.2.26, 4.2.27 and 4.2.29 hold for $(K_{G_0}, s)$, read over $K_{G_0}$ inside $\Omega_*$, and Lemma 4.2.32 holds for each admissible $(K_{G_0}, T)$ with $T \in \Omega_*$. The proofs use neither Theorem 4.2.6 ([Kap42, Theorem 3]) nor Theorem 5.2.6. In particular $s$ is transcendental over $B_0$.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] through Theorem 5.7.1. This is the route of Remark 4.2.42, read over a union base. We do not claim that the statements are new. The changed lines had no check by a reader of the project who did not write them.

Lean: `Singularity.IsTranscendentalPseudoLimit.exists_valuation_sub_lt_iff`, `Singularity.IsTranscendentalPseudoLimit.exists_valuation_sub_lt_valuation_sub`, `Singularity.IsTranscendentalPseudoLimit.transcendental` and `Singularity.IsTranscendentalPseudoLimit.exists_eq_pow_of_isMin` (Lemma 4.2.26 in the form of a cut, the non-attainment, Corollary 4.2.24 and Lemma 4.2.27, for a sequence of transcendental type; in part: the transcendental type is a hypothesis there, and this proposition proves it on paper)

*Proof.* Let $(a_r)$ be a sequence in $K_{G_0}$ such that $\gamma_r = \nu(s - a_r)$ increases strictly to $\delta = \operatorname{dist}(s, K_{G_0})$. The first part of the proof of Lemma 4.2.23 uses only the density, and it shows that $(a_r)$ is pseudo Cauchy with no limit in $B_0$. The field $B_0$ is algebraic over $K_{G_0}$, so $B_0 \subseteq A_0$. Proposition 4.2.41, part 2, over $K_{G_0}$ (Proposition 5.7.2, item 8) gives, for each nonzero $P \in B_0[X]$, an $r_1$ with $\nu(P(a_r)) = \nu(P(s)) < \infty$ for each $r \ge r_1$. This is the last claim of Lemma 4.2.23, and it is Corollary 4.2.24, with no use of Theorem 4.2.6. The proofs of Lemmas 4.2.25, 4.2.26 and 4.2.27 use only Lemmas 4.2.13, 4.2.15, parts 4 and 5, 4.2.22 and 4.2.23. Part 4 of Lemma 4.2.15 holds in each valued field, and part 5 is the density. Lemma 4.2.29 uses Theorem 4.2.11, part 3, and Lemmas 4.2.25 and 4.2.26. Lemma 4.2.32 uses Corollary 4.2.24, Lemma 4.2.26, Krasner's lemma (Theorem 4.2.9) and Theorem 4.2.11. None of these proofs uses that $s$ lies in a Hahn field. $\square$

**Proposition 5.7.4 (the embedding of one admissible element).** Let $(K_{G_0}, u)$ be admissible with $u \in \Omega_*$ and $\delta = \operatorname{dist}(u, K_{G_0})$. Then $u$ is transcendental over $B_0$, and there are $y \in H_{G_0}$ and a valued isomorphism
$$\iota \colon h_{\Omega_*}(B_0(u)) \to h_{H_{G_0}}(k(X^{G_0})(y))$$
that extends $\iota_0$ and has $\iota(u) = y$. Also $\operatorname{dist}(\iota(v), k(X^{G_0})) = \operatorname{dist}(v, K_{G_0})$ for each $v \in h_{\Omega_*}(B_0(u))$, $\operatorname{dist}(y, k(X^{G_0})) = \operatorname{acc}(y) = \delta$, and $h_{\Omega_*}(B_0(u))$ is immediate over $B_0$. The proof uses neither [Kap42, Theorem 3] nor Theorem 5.2.6.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] through Proposition 5.7.3. The proof is the proof of Lemma 5.4.2, part 2, with the changed lines below. We do not claim that the statement is new. The changed lines had no check by a reader of the project who did not write them.

This statement is not in Lean.

*Proof.* Choose $d_s \in K_{G_0}$, $s \ge 1$, such that $\rho_s = \nu(u - d_s)$ increases strictly to $\delta$. This is possible because the pair is admissible. Then $\nu(d_{s + 1} - d_s) = \rho_s$. By Proposition 5.7.3 (Lemma 4.2.23), the sequence has no limit in $B_0$, and $\nu(P(d_s))$ is eventually constant for each nonzero $P \in B_0[X]$. This replaces part 1 of Lemma 5.4.2 and its use of Theorem 4.2.6. From here the proof is the proof of Lemma 5.4.2, part 2, with $W = u$ and $L = h_{\Omega_*}(B_0(u))$. It uses Lemma 4.2.17 in $H_{G_0}$, Lemma 4.2.22 for $z = u$ and for $z = y$, Theorem 4.2.11, part 1, and Lemma 4.2.15, part 2, read over $K_{G_0}$. It gives $y$, $\iota$ and the distances. By Lemma 4.2.22, $P(u) \ne 0$ for each nonzero $P \in B_0[X]$, so $u$ is transcendental over $B_0$. The image of $\iota$ lies in $H_{G_0}$, so its value group lies in $G_0$ and its residue field is $k$. The map $\iota$ keeps $\nu$, so $h_{\Omega_*}(B_0(u))$ has the value group $G_0$ and the residue field $k$, and it is immediate over $B_0$. $\square$

So Lemma 4.2.28 holds over a union base for each admissible element of $\Omega_*$. Lemma 5.4.2, parts 1 and 2, hold without [Kap42, Theorem 3]: there $(K_{G_0}, W)$ is admissible by Lemmas 4.5.1 and 4.5.2 (through Lemma 5.4.1, part 4), and Propositions 5.7.3 and 5.7.4 give the two parts.

### The exact distance

**Theorem 5.7.5 (the exact distance of an Artin-Schreier generator).** Let $\theta \in \Omega_*$, and put $g = \wp(\theta)$.

1. Let $(K_{G_0}, \theta)$ be admissible with $\tau = \operatorname{dist}(\theta, K_{G_0}) \le 0$. Then $\operatorname{dist}(g, K_{G_0}) = p\tau$, and the supremum is not attained. Also $\nu(g - \wp(b)) = p\nu(\theta - b)$ for each $b \in B_0$, so $\sup_{b \in B_0}\nu(g - \wp(b)) = p\tau$, and this supremum is not attained either.
2. Let $(K_{G_0}, \theta)$ be admissible with $\tau > 0$. Then $\operatorname{dist}(g, K_{G_0}) = \tau$. If $\operatorname{dist}(\theta, K_{G_0}) = \infty$, then $\operatorname{dist}(g, K_{G_0}) = \infty$.
3. Let $N \subseteq \Omega_*$ be a henselian field with $B_0 \subseteq N$, with the value group $G_0$ and the residue field $k$. Let $g \in N$, and assume that $N(\theta) | N$ is a defect step: $[N(\theta) : N] = p$, and $N(\theta) | N$ is immediate. Then for each $c \in N$ the pair $(K_{G_0}, \theta - c)$ is admissible, and
$$\operatorname{dist}(\theta - c, K_{G_0}) = \frac1p\operatorname{dist}(g - \wp(c), K_{G_0}) \le 0.$$
Both suprema are not attained. The elements $\theta - c$ and $g - \wp(c)$ are transcendental over $B_0$. In particular $g - \wp(c) \notin B_0$.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] through Theorem 5.7.1 and Proposition 5.7.2. The proof does not use [Kap42, Theorem 3]. We do not claim that the statement is new in substance: the equality $\nu(g - \wp(c)) = p\nu(\theta - c)$ for $\nu(\theta - c) < 0$ is classical. The argument of the research notes had one check by a reader of the project who did not write it. This text had no second reader. No outside expert has read it, and it is not in a journal.

Lean: `Singularity.valuation_sub_pow_sub_self_eq_pow`, `Singularity.one_lt_valuation_sub_algebraMap`, `Singularity.valuation_sub_pow_sub_self_eq_pow_of_forall` and `Singularity.not_exists_min_valuation_sub_pow_sub_self_iff` (in multiplicative form: $\nu(g - \wp(c)) = p\nu(\theta - c)$ when $\nu(\theta - c) < 0$; the bound $\nu(\theta - c) < 0$ for each $c \in N$, from the hypothesis that each element of value at least $0$ lies in $\wp(N)$; and the equivalence of the non-attainment for $c \mapsto \nu(g - \wp(c))$ and $c \mapsto \nu(\theta - c)$ on $N$; in part: the distance to $K_{G_0}$ and the separation step of part 1 are not in Lean)

*Proof.* (1) Let $b \in B_0$. The supremum $\tau$ is not attained over $B_0$ (the setting), so $\nu(\theta - b) < \tau \le 0$. Lemma 4.2.21, part 2, gives
$$\nu(g - \wp(b)) = \nu(\wp(\theta - b)) = p\nu(\theta - b) < p\tau.$$
So $\sup_{b \in B_0}\nu(g - \wp(b)) = p\tau$, and it is not attained. The elements $\wp(b)$ with $b \in K_{G_0}$ lie in $K_{G_0}$, so $\operatorname{dist}(g, K_{G_0}) \ge p\tau$. Now let $a \in K_{G_0}$. Take $\alpha \in \Omega_*$ with $\wp(\alpha) = a$. Then $\alpha$ is algebraic over $K_{G_0}$, so $\alpha \in A_0$. Proposition 4.2.41, part 1, over $K_{G_0}$ (Proposition 5.7.2, item 8) gives $\nu(\theta - \alpha) < \tau \le 0$. So Lemma 4.2.21, part 2, gives
$$\nu(g - a) = \nu(\wp(\theta - \alpha)) = p\nu(\theta - \alpha) < p\tau.$$
So $\operatorname{dist}(g, K_{G_0}) = p\tau$, and the supremum is not attained.

(2) Let $\tau > 0$. For $b \in K_{G_0}$, $\nu(\theta^p - b^p) = p\nu(\theta - b)$, so $\operatorname{dist}(\theta^p, K_{G_0}) \ge p\tau > \tau = \operatorname{dist}(-\theta, K_{G_0})$. Lemma 4.2.15, part 4, which holds in each valued field, gives $\operatorname{dist}(g, K_{G_0}) = \tau$. If $\operatorname{dist}(\theta, K_{G_0}) = \infty$, take $b_n \in K_{G_0}$ with $\nu(\theta - b_n) \to \infty$. Then $\nu(g - \wp(b_n)) \ge \nu(\theta - b_n)$ for large $n$, by Lemma 4.2.21, part 2, and $\operatorname{dist}(g, K_{G_0}) = \infty$.

(3) Let $c \in N$, and put $\theta_c = \theta - c$. Then $\wp(\theta_c) = g - \wp(c) \in N$, and $\theta_c \notin N$.

Claim A: $\nu(\theta_c - b) < 0$ for each $b \in N$. Assume that $\nu(\theta_c - b) \ge 0$. Then $\nu(\wp(\theta_c - b)) \ge 0$ by Lemma 4.2.21, part 2, and $\wp(\theta_c - b) = g - \wp(c + b) \in N$. Lemma 4.2.19 in the henselian field $N$ with the residue field $k$ gives $e \in N$ with $\wp(e) = \wp(\theta_c - b)$. By Lemma 4.2.21, part 1, $\theta_c - b - e \in \mathbb{F}_p$, so $\theta \in N$. This is false.

By Claim A with $b \in K_{G_0}$, $\tau_c = \operatorname{dist}(\theta_c, K_{G_0}) \le 0$. Also $\tau_c \ge \nu(\theta_c) > -\infty$, because $\theta_c \ne 0$. The field $N$ has the value group and the residue field of $B_0$, so $N(\theta) | B_0$ is immediate. Since $\theta_c \in N(\theta) \setminus B_0$, Lemma 4.2.21, part 3, says that $\{\nu(\theta_c - b) : b \in B_0\}$ has no largest element. By the density, the supremum $\tau_c$ is not attained over $K_{G_0}$. So $(K_{G_0}, \theta_c)$ is admissible with $\tau_c \le 0$. Part 1 for $\theta_c$ gives $\operatorname{dist}(g - \wp(c), K_{G_0}) = p\tau_c$, and this supremum is not attained. So $(K_{G_0}, g - \wp(c))$ is admissible too. Proposition 5.7.3 (Corollary 4.2.24) shows that $\theta_c$ and $g - \wp(c)$ are transcendental over $B_0$. $\square$

Part 1 needs no hypothesis on the value group of $K_{G_0}(\theta)$. Lemma 4.2.34 needs that the value group is $\Gamma_0$, and it assumes $\mu \le 0$. Part 3 proves $\mu \le 0$ for each representative $g - \wp(c)$, with $c \in N$, for each henselian $N$ as there. Lemma 4.2.30, part 2, proves it for $N = K_0(s)^h$ with $s \in H_0$ only. Claim A is the argument of Lemma 4.2.30, part 2, in a direct form.

**Example 5.7.6 (the formula fails without algebraic maximality).** Take the data of Example 5.2.7: $m = 1$, $\nu(x_1) = 1$, $\Gamma_0 = \mathbb{Z}$ and $G_0 = \mathbb{Z}[1/p]$, which is not a union base pair, and $\tilde\theta = \sum_{i \ge 1}x_1^{-1/p^i} \in H_{G_0}$ with $\wp(\tilde\theta) = x_1^{-1}$. Let $B = K_{G_0}^h \subseteq H_{G_0}$.

1. Each $b \in K_{G_0}$ lies in $k(x_1^{1/p^i})$ for some $i$, which is a monomial base. By Lemma 4.2.14 for this base, $\operatorname{supp}(b) \cap (-\infty, 0)$ is finite. The set $\operatorname{supp}(\tilde\theta)$ has infinitely many points in $(-1, 0)$. So $\tilde\theta - b$ has a negative point in its support, and $\nu(\tilde\theta - b) < 0$. The truncations $b_n = \sum_{i \le n}x_1^{-1/p^i}$ have $\nu(\tilde\theta - b_n) = -1/p^{n + 1}$. So $\operatorname{dist}(\tilde\theta, K_{G_0}) = 0$, and the supremum is not attained. The pair is admissible with $\tau = 0$.
2. But $g = \wp(\tilde\theta) = x_1^{-1} \in K_{G_0}$, so $\operatorname{dist}(g, K_{G_0}) = \infty \ne p\tau$. So Theorem 5.7.5, part 1, fails. The field $N = B$ is henselian with the value group $G_0$ and the residue field $k$, and $B(\tilde\theta) | B$ is a defect step (Example 5.2.7). With $c = 0$, $\operatorname{dist}(g - \wp(c), K_{G_0}) = \infty$, so part 3 fails too.
3. The algebraic element $\tilde\theta$ has $\nu(\tilde\theta - \tilde\theta) = \infty \ge \tau$. So the separation of Proposition 4.2.41, part 1, fails, and so do best approximation in $B(\tilde\theta)$ and the conclusion of Theorem 5.7.1.
4. The form with $\wp$ still holds: $\nu(g - \wp(b)) = p\nu(\tilde\theta - b)$ for each $b \in K_{G_0}$ by item 1, so $\sup_b\nu(g - \wp(b)) = 0 = p\tau$. Only the distance of $g$ to the field changes.

This statement is not in Lean.

**Remark 5.7.7 (algebraic maximality is sufficient, with Kaplansky's theorem).** Let $L \subseteq \Omega_*$ be a henselian field that is algebraically maximal, and let $s \in \Omega_*$ with $\delta = \operatorname{dist}(s, L)$ finite and not attained. Then $\nu(s - \alpha) < \delta$ for each $\alpha$ algebraic over $L$. Assume not. Take $b_r \in L$ such that $\nu(s - b_r)$ increases strictly to $\delta$. Then $\nu(\alpha - b_r) = \nu(s - b_r)$, so $(b_r)$ is pseudo Cauchy and $\alpha$ is a limit of it. A limit $b \in L$ would give $\nu(s - b) \ge \delta$, so there is none. Since $L$ has no proper immediate algebraic extension, Theorem 4.2.6 shows that $\nu(P(b_r))$ is eventually constant for each nonzero $P \in L[X]$. Lemma 4.2.22 with $z = \alpha$ then gives $P(\alpha) \ne 0$ for each such $P$. This is false for the minimal polynomial of $\alpha$. So the proof of Theorem 5.7.5, part 1, holds with $L$ in place of $K_{G_0}$ and $B_0$, and so does the proof of part 3 for a henselian $N \supseteq L$ with the residue field $k$ and $N | L$ immediate. This route uses [Kap42, Theorem 3]. Theorem 5.7.1 gives the separation over $B_0$ without it.

### The exact distance of $T$

**Corollary 5.7.8 (the exact distance of $T$ over a union base).** Take the setting of Proposition 5.3.6: $\wp(\theta) = g = f(t)$ is a defect step over $N = K_G(t)^h$, $r$ is a good index, $N_E = K_{G,E}(t)^h$, $T = \theta - c_r(t)$ with $\wp(T) = f^{(r)}(t)$, and $\mu' = \operatorname{dist}(f^{(r)}(t), K_{G,E})$. Then $(K_{G,E}, T)$ is admissible, $\mu' \le 0$, and
$$\operatorname{dist}(T, K_{G,E}) = \mu'/p.$$
Both suprema are not attained, also for $\mu' = 0$. The element $T$ is transcendental over $K_{G,E}^h$.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] through Theorem 5.7.5. It does not use Corollary 4.3.11, part 4, or Lemmas 4.2.33 and 4.2.34. The proof had no check by a reader of the project who did not write it.

This statement is not in Lean.

*Proof.* We apply Theorem 5.7.5, part 3, to the union base pair $(p^{-E}G, p^{-E}\Gamma)$ (Lemma 5.2.3, part 3), in case (a) with $\Omega_* = \Omega_H$. This is possible because $H_{p^{-E}G}$ is a finite extension of $H_G$ in $\Omega_H$ (Lemma 5.2.4, part 4). The field $N_E = N(y)$ is henselian, it contains $K_{G,E}^h$, and it has the value group $p^{-E}G$ and the residue field $k$ (Lemma 5.3.5, part 1, with $F_0 = N$). The field $N_E(\theta)$ is a defect step over $N_E$ (Proposition 5.3.6, item 7). The element $c = c_r(t)$ lies in $N_E$, because its coefficients lie in $K_{G,E}^h$ (Proposition 5.3.6, item 4). By Lemma 4.3.9, part 1, $\wp(T) = g - \wp(c) = f^{(r)}(t)$. Theorem 5.7.5, part 3, gives all the claims. $\square$

Corollary 4.3.12 gives the same equality over $K_E$ from Lemma 4.2.34. That route needs $\mu' \le 0$ from Corollary 4.3.11, part 4, and the value group from Corollary 4.3.11, part 1, and it gives the non-attainment only for $\mu' < 0$. Corollary 5.7.8 gets $\mu' \le 0$ from the defect step, and it gives the non-attainment also for $\mu' = 0$. It also gives the lower bound of Corollary 4.3.11, part 5, read over $K_{G,E}$, without the map $R$.

### Ties without the extension of the embedding

In this subsection we use the setting of Section 5.3 with the union base pair $(G, \Gamma)$ and the field $\Omega_H$. Put $B = K_G^h$.

**Theorem 5.7.9 (ties for an admissible element of $\Omega_H$).** Let $s \in \Omega_H$ with $(K_G, s)$ admissible, put $\lambda = \operatorname{dist}(s, K_G)$ and $N_s = K_G(s)^h$, and let $(a_r)$ be a sequence in $K_G$ such that $\nu(s - a_r)$ increases strictly to $\lambda$. Let $f \in B[T]$ and $g = f(s)$, and assume that $1 \in M(f)$ and $J = J(f) > 1$, over $(K_G, s)$. If $\wp(\theta) = g$ is a defect step over $N_s$, then $\beta_J \in pG$.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] through Theorem 5.7.1. The proof uses neither [Kap42, Theorem 3] nor Theorem 5.2.6. For $s = t \in H_G$ the conclusion is Theorem 5.3.7, and the proof is new. The argument of the research notes had one check by a reader of the project who did not write it. This text had no second reader. No outside expert has read it, and it is not in a journal.

Lean: `Singularity.exists_auxiliary_root_of_tie` and `Singularity.tie_value_mem_pGroup` (Step 1, the explicit root of Lemma 4.4.1, and the conclusion $\beta_J \in p\Gamma$ from the hypothesis `Singularity.TieObstruction`; in part: Step 2 below proves a form of that hypothesis on paper only, and the base change of Step 0 is not in Lean)

*Proof.* Assume that $\wp(\theta) = g$ is a defect step over $N_s$ and that $\beta_J \notin pG$. By Proposition 5.7.4 for the pair $(G, \Gamma)$, $s$ is transcendental over $B$ and $N_s$ is immediate over $B$. So $N_s$ has the value group $G$ and the residue field $k$, and $N_s(\theta)$ has them too. By Lemma 4.2.27, read over $K_G$ (Proposition 5.7.3), $J = p^\ell$ with $\ell \ge 1$.

Step 0 (the base change). Since $1, J \in M(f)$, $\beta_1 + \lambda = \beta_J + J\lambda$, and this number is finite. So $f^{[1]}(s)$ and $f^{[J]}(s)$ are nonzero elements of $N_s$, and $\beta_1, \beta_J \in G$. So $(J - 1)\lambda \in G$, and the order $d$ of $\lambda$ modulo $G$ divides $p^\ell - 1$. So $d$ is prime to $p$. Put $G_\lambda = G + \mathbb{Z}\lambda$. By Lemma 5.2.3, part 2, $(G_\lambda, \Gamma)$ is a union base pair. The proof of Lemma 5.3.4, part 3, gives $G \cap pG_\lambda = pG$. By Lemma 5.2.4, part 4, $H_{G_\lambda} \subseteq \Omega_H$, so we can use the pair $(G_\lambda, \Gamma)$ in case (a) with $\Omega_* = \Omega_H$.

The base. Put $B' = K_{G_\lambda}^h$. We show that $B' = B(x^\lambda) = \bigoplus_{0 \le i < d}Bx^{i\lambda}$. The values $i\lambda$ with $0 \le i < d$ lie in distinct classes modulo the value group $G$ of $B$, so the $x^{i\lambda}$ are linearly independent over $B$. Since $x^{d\lambda} \in K_G$, they span $B(x^\lambda)$. The field $B(x^\lambda)$ is finite over $B$, so it is henselian (Theorem 4.2.11, part 4), and it contains $K_{G_\lambda} = K_G(x^\lambda)$ (Lemma 5.3.4, part 1). So $B' \subseteq B(x^\lambda)$. Also $B \subseteq B'$ and $x^\lambda \in B'$ by Theorem 4.2.11, part 1. So $B' = B(x^\lambda)$.

The distance of $s$. We show that $\operatorname{dist}(s, K_{G_\lambda}) = \lambda$ and that the supremum is not attained. The bound $\ge$ holds because $K_G \subseteq K_{G_\lambda}$. Let $b \in K_{G_\lambda}$, and write $b = \sum_{0 \le i < d}b_ix^{i\lambda}$ with $b_i \in K_G$ (Lemma 5.3.4, part 1). If $b_i = 0$ for each $i \ge 1$, then $\nu(s - b) = \nu(s - b_0) < \lambda$. Otherwise the nonzero terms $b_ix^{i\lambda}$ with $i \ge 1$ have values in distinct classes modulo $G$, none of them $G$. So $m = \nu(\sum_{i \ge 1}b_ix^{i\lambda})$ is the least of these values, and $m \notin G$. The element $s - b_0 \in N_s$ is not $0$, so $\nu(s - b_0) \in G$, and $\nu(s - b_0) \ne m$. So $\nu(s - b) = \min(\nu(s - b_0), m) \le \nu(s - b_0) < \lambda$. So $(K_{G_\lambda}, s)$ is admissible, with the distance $\lambda \in G_\lambda$ and the same sequence $(a_r)$. The numbers $\beta_j$ do not depend on the base, so $M(f)$ and $J$ do not change.

The number $\mu$. Put $\mu = \operatorname{dist}(g, K_{G_\lambda})$. Lemma 4.2.26, read over $K_{G_\lambda}$ (Proposition 5.7.3), gives $\mu = \beta_1 + \lambda = \beta_J + J\lambda$, so $\mu \in G_\lambda$. We have $\beta_J \notin pG_\lambda$, because $G \cap pG_\lambda = pG$, and $J\lambda \in pG_\lambda$, because $p \mid J$. So $\mu \notin pG_\lambda$, and in particular $\mu \ne 0$.

The fields $N'$ and $N'(\theta)$. Put $N' = N_s(x^\lambda)$. It is henselian, it contains $B'$ and $s$, and it lies in $h_{\Omega_H}(B'(s))$, which contains $N_s$ and $x^\lambda$. So $N' = h_{\Omega_H}(B'(s))$. Proposition 5.7.4 for the pair $(G_\lambda, \Gamma)$ and $u = s$ shows that $N'$ is immediate over $B'$, so $N'$ has the value group $G_\lambda$ and the residue field $k$. The value group $G_\lambda$ of $N'$ has the index $d$ over the value group $G$ of $N_s$, and $[N' : N_s] \le d$, because $x^{d\lambda} \in N_s$. So $[N' : N_s] = d$. The degrees $d$ and $p$ are coprime, so $[N_s(\theta, x^\lambda) : N_s] = dp$ and $[N'(\theta) : N'] = p$. The field $N'(\theta) = N_s(\theta)(x^\lambda)$ has degree at most $d$ over $N_s(\theta)$, which has the value group $G$. Its value group contains $G_\lambda$. By the fundamental inequality its value group is $G_\lambda$, and its residue field is $k$. So $N'(\theta) | N'$ is a defect step.

The sign of $\mu$. Theorem 5.7.5, part 3, for the pair $(G_\lambda, \Gamma)$, the field $N'$ and $c = 0$, shows that $(K_{G_\lambda}, \theta)$ is admissible with $\operatorname{dist}(\theta, K_{G_\lambda}) = \mu/p \le 0$. Since $\mu \ne 0$, $\mu < 0$.

Step 1 (the root in $N'$). We use Lemma 4.4.1 with $K_0 = K_{G_\lambda}$ and the admissible pair $(K_{G_\lambda}, s)$, with $\lambda \in G_\lambda$. Its proof uses $t \in H$ only in two places: the number $\beta_1$ is the value of an element of $K_0(t)^h$, and $K_0(t)^h$ has the residue field $k$. Here $\beta_1$ is the value of an element of $N'$, so $\lambda_g = \mu \in G_\lambda$, and $N'$ has the residue field $k$. Lemmas 4.2.25 to 4.2.27 are read over $K_{G_\lambda}$ by Proposition 5.7.3. The lemma gives $\kappa = c\,x^{-\mu}$ with $c \in k^\times$, a large $r$ and $X_r \in K_{G_\lambda}[s] \subseteq N'$ with $\nu(\wp(X_r) - \kappa(g - f(a_r))) > 0$. Lemma 4.2.19 in $N'$ gives $e_1 \in N'$ with $\wp(e_1) = \kappa(g - f(a_r)) - \wp(X_r)$. Put $Y = X_r + e_1 \in N'$ and $A = f(a_r) \in B$. Then
$$\wp(Y) = \kappa(g - A) =: g^*.$$
Step 2 (the contradiction in $N'$). Proposition 5.7.4 for the pair $(G_\lambda, \Gamma)$ and $u = \theta$ gives $\xi \in H_{G_\lambda}$ and a valued isomorphism $\iota \colon h_{\Omega_H}(B'(\theta)) \to h_{H_{G_\lambda}}(K_{G_\lambda}(\xi))$ with $\iota(\theta) = \xi$. It extends $\iota_0$, which is the identity on $B'$, and $\operatorname{acc}(\xi) = \mu/p$. The element $g^*$ lies in $B'(\theta)$, and
$$w = \iota(g^*) = \kappa\xi^p - \kappa\xi - \kappa A.$$
Put $O = \kappa\xi^p$. Its support lies in $-\mu + pG_\lambda$, which does not meet $pG_\lambda$, because $\mu \notin pG_\lambda$. So $O$ is odd for $G_\lambda$. Lemma 4.2.15, part 3, read over $K_{G_\lambda}$ (Proposition 5.3.3), gives $\operatorname{acc}(O) = -\mu + \mu = 0$ and $\operatorname{acc}(\kappa\xi) = -\mu + \mu/p > 0$.

The reduction of $w$. Let $R$ be the map of Lemma 5.3.2 for the pair $(G_\lambda, \Gamma)$. By Lemma 5.3.2, part 3, $R(O) = O_{<0}$, and by Lemma 4.2.15, part 1, its support has infinitely many points in $(-\epsilon, 0)$ for each $\epsilon > 0$. Since $\operatorname{acc}(\kappa\xi) > 0$, Lemma 4.2.15, part 1, says that $\operatorname{supp}(\kappa\xi) \cap (-\infty, 0)$ is finite, so $R(\kappa\xi)$ has a finite support (Lemma 5.3.2, part 4). The element $\kappa A$ lies in $B' \cap H_{G_\lambda}$, so $R(\kappa A)$ has a finite support (Lemma 5.3.2, part 5). The map $R$ is additive. So $R(w)$ has infinitely many support points, $R(w) \ne 0$, and $\delta = \nu(R(w))$ satisfies $\delta < 0$ and $\delta \in G_\lambda \setminus pG_\lambda$ (Lemma 5.3.2, part 2).

The end. Lemma 4.2.15, part 5, read over $K_{G_\lambda}$, gives $\operatorname{dist}(g^*, K_{G_\lambda}) = -\mu + \operatorname{dist}(g - A, K_{G_\lambda}) = -\mu + \mu = 0$, because $A \in B'$. Since $\delta < 0$, take $a \in K_{G_\lambda}$ with $\nu(g^* - a) > \delta$. The map $\iota$ fixes $a$ and keeps $\nu$, so $\nu(w - a) = \nu(g^* - a) > \delta$. Then $\nu(R(w) - R(a)) = \nu(R(w - a)) \ge \nu(w - a) > \delta$ by Lemma 5.3.2, part 2, so $\nu(R(a)) = \delta$. By Lemma 5.3.2, part 5, take $e \in B'$ with $\wp(e) = a - R(a)$. Then
$$\wp(Y - e) = (g^* - a) + R(a),$$
and this element has the value $\delta < 0$. Lemma 4.2.21, part 2, gives $\nu(Y - e) = \delta/p$, and $\delta/p \notin G_\lambda$, because $\delta \notin pG_\lambda$. But $Y - e \in N'$, whose value group is $G_\lambda$. This is a contradiction. So $\beta_J \in pG$. $\square$

The proof uses $\iota$ only to compute $R(w)$. The root $Y$ and the element $e$ lie in $N'$, so the contradiction comes from the value group of $N'$, and the proof needs no extension $\iota_1$ of $\iota$ to the root. The end can also use Lemma 4.2.36 over $K_{G_\lambda}$ (Proposition 5.7.2, item 4): its proof gives a finite truncation $b \in K_{G_\lambda}$ of $w$ and $e_0 \in K_{G_\lambda}$ with $\nu(\wp(\vartheta - e_0)) = \nu(R_{\mathrm{fin}}(b)) \notin pG_\lambda$ for a root $\vartheta$ of $\wp(X) = w$. The same computation with $Y$ and $g^*$ in place of $\vartheta$ and $w$ ends in $N'$ in the same way, because $\nu(g^* - b) = \nu(w - b)$.

**Remark 5.7.10 (comparison with Theorems 4.4.2, 4.4.4, 5.3.7 and 5.3.8).**

1. Theorem 5.7.9 and Theorem 5.3.7. The conclusion is the same, $\beta_J \in pG$. Theorem 5.3.7 is the case $s = t \in H_G$. For $s \in \Omega_H \setminus H_G$ the statement looks more general. It also follows from Theorem 5.3.7 for the element $y = \iota(s)$ of Proposition 5.7.4, with an extension of $\iota$ to $N_s(\theta)$ as in Remark 4.4.12. So we count Theorem 5.7.9 as a new proof of the same statement, and not as a stronger statement. The new proof differs in three places. It uses no [Kap42, Theorem 3]. It gets $\mu < 0$ from Theorem 5.7.5, part 3, in place of Lemma 4.2.30, part 2, which needs $s \in H_0$. Its last step ends in $N'$, and it does not extend $\iota$ to $\iota_1$. This last change is the main change. Section 5.3 already embeds only the field $K_{G_\lambda}(\theta)^h$ (Theorem 5.3.7, item 1 of its proof), and not the whole field $N_\lambda(\theta)$. So the gain is in Step 4 of Theorem 4.4.2 and Theorem 5.3.7, not in the size of the embedded field.
2. Theorem 4.4.2. With $G = \Gamma$, Theorem 5.7.9 gives the conclusion $\beta_J \in p\Gamma$ of Theorem 4.4.2, for each admissible $s \in \Omega$.
3. Theorems 5.3.8 and 4.4.4. This section does not prove these theorems again, and it does not prove them for $s \notin H_G$. Sub-case 2b of the proof of Theorem 4.4.4 reads the supports of $u_r = t - a_r$ (Remark 4.4.12), and Theorem 5.3.8, items 6 and 7 of its proof, does the same over $K_G$. The case $\mu' = 0$ in Theorem 4.4.4, Case 2, and in Theorem 5.3.8 is the argument of the handbook. Corollary 5.7.8 adds only that the supremum $\operatorname{dist}(T, K_{G,E}) = 0$ is not attained in this case.
4. Lemmas 4.2.30, 4.2.34 and Corollary 4.3.12. Theorem 5.7.5 is a stronger statement than Lemma 4.2.34 over a union base, in the sense of the remark after Theorem 5.7.5, and part 3 extends Lemma 4.2.30, part 2. Corollary 5.7.8 is a stronger statement than Corollary 4.3.12 read over $K_{G,E}$.

**Remark 5.7.11 (where Chapter 5 can drop [Kap42, Theorem 3]).** Proposition 5.7.3 can replace Proposition 5.3.3 in these places, with the same proofs: Proposition 5.3.3, item 5, and through it items 6, 7 and 10; Proposition 5.3.6, item 6; Lemma 5.4.2, parts 1 and 2 (after Proposition 5.7.4); and Lemma 5.5.2, step (d), where Theorem 4.2.6 is used over $K_{G_W}^h$ for the sequence $(W_{(n)})$. In the last case the pair $(K_{G_W}, W)$ is admissible, because the $W_{(n)}$ lie in $K_{G_W}$ and Lemma 4.5.2 gives the non-attainment. We did not check each statement of Chapter 5 that quotes these results. So we do not claim that the proof of Theorem 5.1.1 is free of [Kap42, Theorem 3]. The cited input [Kuh10, Theorem 1.1] stays in each case.

### What this section does not prove

- It does not prove the theorem of the research notes on the full set of representatives of a defect step over a union base (Theorem A of the notes). The notes give its proof in parts that are not in the notes we read, and we did not check it.
- It does not prove the tie theorem in case (b), over the field $\Omega$ of Section 5.4, or over a base that is not a union base.
- It does not prove Theorem 5.3.8 or Theorem 4.4.4 for a coordinate $s \notin H_G$. Their sub-case 2b reads supports.
- It gives no new proof of the case $\mu' = 0$ of Theorems 4.4.4 and 5.3.8. That case is the argument of the handbook.
- Remark 5.7.7 depends on [Kap42, Theorem 3]. The rest of the section does not.
- It does not remove [Kap42, Theorem 3] from all of Chapter 5 (Remark 5.7.11), and it does not remove [Kuh10, Theorem 1.1].
- It does not check Remark 4.2.38, part 2, over a union base.
- It does not prove the open problem. The tame case of corank one and Theorem 5.1.1 are claims of this project with the status of Section 5.1.

### Status

- Theorems 5.7.1, 5.7.5 and 5.7.9 and Corollary 5.7.8 are results of this project. The arguments of the research notes for Theorems 5.7.1, 5.7.5 and 5.7.9 had one check by a reader of the project who did not write them. This text had no second reader. No outside expert has read it, and it is not in a journal.
- Propositions 5.7.2, 5.7.3 and 5.7.4 are ports of proofs of Sections 4.2 and 5.4 with the listed changed lines. The changed lines had no check by a reader of the project who did not write them.
- Example 5.7.6 is elementary. Remarks 5.7.7, 5.7.10 and 5.7.11 had no check.
- The section depends on [Kuh10, Theorem 1.1] through Lemma 5.2.5 and Theorem 5.7.1, and on Lemma 3.55.10, part 3. Only Remark 5.7.7 uses [Kap42, Theorem 3].
- Lean covers parts: `Singularity/Valuation/ArtinSchreierDistance.lean` (the value identity and the non-attainment of Theorem 5.7.5 over $N$), `Singularity/Valuation/DefectlessBestApproximation.lean` (Lemma 4.2.40, part 2, with $ef = n$ as a hypothesis), `Singularity/Valuation/TranscendentalDistance.lean` (Lemmas 4.2.24, 4.2.26 and 4.2.27 for a sequence of transcendental type, which is a hypothesis there) and `Singularity/Valuation/T1TieTheorem.lean` (Lemma 4.4.1 and the tie conclusion from the hypothesis `Singularity.TieObstruction`). Theorem 5.7.1, the separation and Step 2 of Theorem 5.7.9 are not in Lean. The map has no nodes for these statements yet.

### Notes and references

The research notes of the project contain a first form of Theorems 5.7.1, 5.7.5 and 5.7.9. We changed these points. The notes assume that the base is defectless for the formula. The formula needs only the separation of Proposition 4.2.41, which comes from best approximation (Theorem 5.7.1) or, with [Kap42, Theorem 3], from algebraic maximality (Remark 5.7.7). The notes state that the handbook embeds the whole field $N_\lambda(\theta)$ in the proof of the tie theorem. This is not so: Section 5.3 embeds only $K_{G_\lambda}(\theta)^h$, and the change is in the last step, which no longer extends $\iota$. The notes state that the handbook needs Kaplansky's theorem at the tie step. Chapter 4 already has the route of Remark 4.2.42 without it, and Chapter 5 did not port that route until Proposition 5.7.3. One lemma of the notes is Lemma 4.2.31. The notes ask for $\operatorname{dist}(w, K_{G_\lambda}) = 0$ in the last step, and the bound $\operatorname{dist}(g^*, K_{G_\lambda}) \ge 0 > \delta$ is sufficient. The notes call the auxiliary root $X$, and we call it $Y$, because $X$ is the variable of the Hahn field.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Lemma 5.2.5 in Theorem 5.7.1, with Theorem 2.3 of F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135. Compared with the source, as stated in Section 4.1.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in the form of Theorem 4.2.6, in Remark 5.7.7 only. Not compared with the source.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations (Theorem 4.2.11), the fundamental inequality and defectless fields, in the form of Section 4.2. The section numbers were not compared.
