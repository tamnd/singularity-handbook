---
title: "The removal lemma in every degree and the algebraic maximality of the Test 2 base"
nodes: []
sources: [Kap42, EP, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The removal lemma in every degree and the algebraic maximality of the Test 2 base

Sections 9.21 to 9.23 study the field $L = h(k(u_1, u_2, w))$, the henselization of the base of the Test 2 family. Section 9.21 shows that $L$ has no immediate purely inseparable extension, and that $L$ is algebraically maximal if and only if no field $L_\Delta$ has an immediate Artin-Schreier extension (Theorems 9.21.9 and 9.21.16). Section 9.22 turns this into a statement about the base $B_\Delta$ itself (Proposition 9.22.7, part 6) and conjectures the polynomial case (Conjecture 9.22.35). Section 9.23 runs a reduction loop on the expansion of a polynomial $c$ in powers of the tail $\Psi_M$ of $Y$. The loop ends in one of three cases. Cases (a) and (b) decide whether $c$ gives an Artin-Schreier extension. Case (c) does not, and Section 9.23 excludes it only in degree at most $6$ (Theorem 9.23.26). The general case is Question 9.23.27, and the passage from polynomials to rational functions is a further open step.

This section closes both gaps. The main idea is simple. If the loop at a level $M$ ends in case (c), we do not try to show that this cannot happen. We take the final expansion and expand it again at a deeper level $M'$. At the deeper level all indices above the case (c) minimizer are inert, so nothing can reach the index just below it, and a pair of odd type with a negative point survives there. This forces case (b), so $c$ does not lie in $\varphi(H_\Delta)$ (Theorem 9.31.2). With this, the removal lemma holds for polynomials of every degree (Corollary 9.31.3), and Conjecture 9.22.35 is true. The polynomials are dense in $B_\Delta$ (Lemma 9.31.5), and an approximation of value greater than $0$ does not change the question, so the removal lemma holds on all of $B_\Delta$ (Theorem 9.31.6). By Proposition 9.22.7, part 6, $L$ is algebraically maximal for every algebraically closed field $k$ of characteristic $2$ (Corollary 9.31.7). For $k = \overline{\mathbb{F}}_2$ this answers Question 9.21.28 with yes and Question 9.20.33 with no. With the valued isomorphism of Section 9.30, every field of the Test 2 family lies in cell 3 and has M, and none lies in (O2) (Corollary 9.31.8).

A worked example in degree $7$ shows both alternatives of Proposition 9.23.25 at work, and shows the deeper level in action (Example 9.31.9). The last part explains why the choice of scalars does not matter, and shows that the method alone does not give algebraic maximality for other exponent sequences: the sequence $\lambda^{2n}$ gives a base with an immediate purely inseparable extension (Example 9.31.12).

The section does not answer the literal Questions 9.23.27 and 9.22.36. It does not give a field of (O2), and Target T5 stays open.

The tools are the reduction loop and the generic point lemma of Sections 9.22 and 9.23, Hasse derivatives, sums of powers of $\lambda = \sqrt2 - 1$, Lucas's theorem on binomial coefficients modulo $2$, geometric series in a Hahn field, and $2$-bases.

### Setting

We keep the setting of Part B of Section 9.23 and do not repeat all of it. So $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, and $k$ is an algebraically closed field of characteristic $2$, with no other assumption. Put $H = k((u^{\Gamma_0}))$, $u_1 = u^1$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $\lambda = \sqrt2 - 1$, $w = \sum_{n \ge 1}u^{1 - \lambda^n}$, $B = K_0(w)$, $L = h(B)$ and $\varphi(X) = X^2 + X$. We have $\lambda^2 = 1 - 2\lambda$ and $\lambda^n \equiv 1 + n\sqrt2$ modulo $2\Gamma_0$, so $\lambda^n \notin 2\Gamma_0$.

Groups of odd index. $\Delta$ is a subgroup of $G$ with $\Gamma_0 \subseteq \Delta$ and $[\Delta : \Gamma_0]$ finite and odd. Sections 9.21 and 9.22 call such a group $\Gamma$. We put $H_\Delta = k((u^\Delta))$, $K_\Delta = k(u^g : g \in \Delta)$, $B_\Delta = K_\Delta(w)$ and $L_\Delta = h(B_\Delta) \subseteq H_\Delta$. By Lemma 9.21.5, part 1, $2\Delta \cap \Gamma_0 = 2\Gamma_0$, so $\lambda^n \notin 2\Delta$ for every $n$. Each field between $K_\Delta$ and $H_\Delta$ has value group $\Delta$ and residue field $k$.

Words. A valued field $F$ is *algebraically maximal* if it has no proper immediate algebraic extension. An *Artin-Schreier extension* of $F$ is an extension $F(y)/F$ with $\varphi(y) \in F$ and $y \notin F$. For a field $F$, $\mathcal O_F$ is its valuation ring. For $c \in H_\Delta$, $c_-$ is the sum of the terms of $c$ with negative exponents, and $\mathcal F_\Delta$ is the set of finite sums of terms $au^g$ with $a \in k$, $g \in \Delta$ and $g < 0$. For $g \in \Delta$ with $g < 0$ and $g \notin 2\Delta$, $S_g(c)$ is the sum of Lemma 9.21.2:
$$S_g(c) = \sum_{j \ge 0}\big(\text{coefficient of } c \text{ at } 2^jg\big)^{1/2^j}.$$
By Lemma 9.23.17, part 1, $c \in \varphi(H_\Delta)$ if and only if $S_g(c) = 0$ for all such $g$. Each $S_g$ is additive and vanishes on $\varphi(H_\Delta)$.

The tails of $Y$. Put $e_n = u^{-\lambda^n}$, $Y = u_1^{-1}w = \sum_{n \ge 1}e_n$, $Y_{\le M} = \sum_{n = 1}^Me_n$ and $\Psi_M = Y - Y_{\le M} = \sum_{n > M}e_n$. Then $\nu(\Psi_M) = -\lambda^{M+1}$ and $B_\Delta = K_\Delta(Y)$.

Expansions and the loop. For $c \in K_\Delta[X]$ and $j \ge 0$, $c^{[j]}$ is the $j$-th Hasse derivative over $K_\Delta$, defined by $c(X + Z) = \sum_jc^{[j]}(X)Z^j$. For $c \in K_\Delta[Y]$ of degree $d \ge 1$ and $M \ge 1$, Taylor's formula gives the *first expansion at the level $M$*:
$$c = \sum_{k=0}^dc_{[k]}\Psi_M^k, \qquad c_{[k]} = c^{[k]}(Y_{\le M}) \in K_\Delta.$$
For an expansion $c = \sum_kc_k\Psi_M^k$ with $c_k \in K_\Delta$, a *pair* is $(k, h)$ with $k \ge 1$ and $h \in \operatorname{supp}(c_k)$. Fix a real number $\mu > \lambda^{M+1}$ and put $\Phi(k, h) = h - \mu k$. A pair has *odd type* if $k$ is odd or $h \notin 2\Delta$, and *even type* otherwise. A *minimizer* is a pair at which $\Phi$ is minimal. The *reduction loop* of Section 9.23 works as follows: as long as some minimizer $(k, h_0)$ has even type and the minimum of $\Phi$ is less than $-\mu$, it takes such a minimizer, with coefficient $a \in k^\times$, and subtracts $\varphi(q\Psi_M^{k/2})$ with $q = a^{1/2}u^{h_0/2}$. When there are several such minimizers, any choice is allowed. The expansion at which the loop stops is the *final expansion*. We read off two facts from the definition and from the proof of Proposition 9.23.20.

- (L1) A step at $(k, h_0)$ deletes the term $au^{h_0}$ of $c_k$ and adds the term $a^{1/2}u^{h_0/2}$ to $c_{k/2}$. This second effect is the *push* from the index $k$ into the index $k/2$. Nothing else changes. So the coefficients stay in $K_\Delta$, and $c$ minus the current expansion always lies in $\varphi(B_\Delta)$.
- (L2) A step is made only at a minimizer of even type, and only while the minimum of $\Phi$ is less than $-\mu$.

Proposition 9.23.20 says that the loop stops, and that at the end exactly one of three cases holds: (a) there is no pair, or the minimum of $\Phi$ is at least $-\mu$; (b) all minimizers have odd type, the minimum is less than $-\mu$, and some minimizer $(i, h_0)$ has $h_0 < 0$, and then $c \notin \varphi(H_\Delta)$; (c) all minimizers have odd type, the minimum is less than $-\mu$, and each minimizer $(i, h_0)$ has $0 \le h_0 < (i - 1)\mu$. In case (a), $c_- = \alpha\Psi_M + f$ with $f \in \mathcal F_\Delta$; if $\alpha \ne 0$ then $c \notin \varphi(H_\Delta)$, and if $\alpha = 0$ then $c \in \varphi(H_\Delta)$ implies $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. Proposition 9.23.20 holds for every $M \ge 1$ and every $\mu > \lambda^{M+1}$.

We use the generic point lemma in the form (G) of Section 9.23: if a minimizer $(i, h_0)$ of an expansion of $c \in B_\Delta$ has odd type and $h_0 < 0$, with coefficient $\alpha$, then $S_{g'}(c) = \alpha \ne 0$ for the points $g'$ of Lemma 9.22.14. This lemma also holds at every level.

A level $M$ is *large* for $c$ if $2(d - 1)\lambda^{M+1} < \varepsilon(c)$, where $\varepsilon(c) > 0$ is the number of Lemma 9.23.22. For a large $M$ and $\mu \in (\lambda^{M+1}, 2\lambda^{M+1})$, Corollary 9.23.23 says that case (c) can occur only at a minimizer $(i, 0)$ with $i$ odd and $3 \le i \le d$.

We use these results of other sections by number.

- Question 3.59.23.
- Definition 9.10.15, Remark 9.19.1 and Corollary 9.19.6.
- Definition 9.20.1, Corollary 9.20.13, Proposition 9.20.23 and Question 9.20.33.
- Lemmas 9.21.2 and 9.21.5, Theorem 9.21.9, Corollary 9.21.10, Propositions 9.21.11, 9.21.12 and 9.21.14, Theorem 9.21.16, Corollary 9.21.27, Question 9.21.28, and Exercise 9 of Section 9.21.
- Proposition 9.22.5, Proposition 9.22.7, Lemmas 9.22.8 and 9.22.14, Proposition 9.22.28, Conjecture 9.22.35 and Question 9.22.36.
- Lemmas 9.23.15, 9.23.16, 9.23.17, 9.23.22 and 9.23.24, Proposition 9.23.20, Example 9.23.21, Corollary 9.23.23, Proposition 9.23.25, Theorem 9.23.26, Question 9.23.27, and Exercises 5 and 6 of Section 9.23.
- Question 9.29.10.

### Part A. The end state of the loop at a deeper level

Suppose that the loop at a level $M$ ends in case (c), with the minimizer $(i, 0)$. The final expansion $c'$ differs from $c$ by an element of $\varphi(B_\Delta)$, so it is enough to show that $c' \notin \varphi(H_\Delta)$. At the level $M$ the expansion of $c'$ is stuck: its minimizer has odd type and no negative point. But $\Psi_M = \Psi_{M'} + D$ for each $M' > M$, with $D = e_{M+1} + \cdots + e_{M'}$. Expanding $c'$ in powers of $\Psi_{M'}$ moves part of the coefficient $c'_i$ down to the index $i - 1$, as $i\,c'_iD$. Since $c'_i$ has the point $0$, the index $i - 1$ gets the points $-\lambda^n$ for $M < n \le M'$, all with the coefficient $a$ of $c'_i$ at $0$. These points are negative and of odd type. Two things could spoil them. Other terms could cancel them, and the loop at the level $M'$ could change the index $i - 1$ by a push. The first lemma controls the cancellations.

**Lemma 9.31.1 (finitely many coincidences).** Let $M \ge 1$, $\mu > \lambda^{M+1}$ and $l \ge 2$. Let $A$ be a set of real numbers $h$ with $h \ge (l - 1)\mu$, with only finitely many elements below each bound. Let $a_1 < \cdots < a_p$ be the binary digits of $l$, so that $l = 2^{a_1} + \cdots + 2^{a_p}$. Then the set of integers $n > M$ for which there are $h \in A$ and integers $m_1, \ldots, m_p > M$ with
$$h + \lambda^n = \sum_{t=1}^p2^{a_t}\lambda^{m_t} \qquad (*)$$
is finite.

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. The proof is elementary.

Lean: `Singularity.T5TestTwoExponents.finite_coincidences` (tamnd/singularity-lean#1012), for every $M \ge 0$. In Lean the exponents $a_t$ can be any natural numbers with $l = 2^{a_1} + \cdots + 2^{a_p}$. The form with the binary digits of $l$ is `Singularity.T5TestTwoExponents.finite_coincidences_bitIndices`, and the form with any weights $w_t \ge 1$ in place of $2^{a_t}$ is `Singularity.T5TestTwoExponents.finite_coincidences_of_weights`.

*Proof.* The right side of $(*)$ is at most $\sum_t2^{a_t}\lambda^{M+1} = l\lambda^{M+1}$, and $\lambda^n > 0$. So $h < l\lambda^{M+1}$, and only finitely many $h \in A$ can occur. Fix one such $h$, and suppose that $(*)$ holds for infinitely many $n$, say $n_1 < n_2 < \cdots$, with tuples $(m^{(j)}_t)_t$. Each coordinate $m^{(j)}_t$ is an integer greater than $M$. So it is bounded, and then constant on a subsequence, or unbounded, and then it tends to infinity on a subsequence. We pass to a subsequence along which each coordinate is constant or tends to infinity. Let $C$ be the set of constant coordinates and $T$ the set of the others.

If $T$ is empty, the right side of $(*)$ does not depend on $j$. But the left side $h + \lambda^{n_j}$ decreases strictly. This is a contradiction, so $T$ is not empty, and $\sum_{t \in C}2^{a_t} \le l - 1$. Let $j$ tend to infinity in $(*)$. Then $\lambda^{n_j} \to 0$ and each term with $t \in T$ tends to $0$, so
$$h = \sum_{t \in C}2^{a_t}\lambda^{m_t} \le (l - 1)\lambda^{M+1} < (l - 1)\mu \le h.$$
The strict inequality uses $l \ge 2$ and $\mu > \lambda^{M+1}$. This is a contradiction. If $C$ is empty the same chain reads $h = 0 < (l - 1)\mu \le h$. $\square$

The lemma is false for $l = 1$: with $A = \{0\}$, the equation $0 + \lambda^n = \lambda^{m_1}$ has the solution $m_1 = n$ for every $n > M$. The proof of the next theorem treats $l = 1$ by hand.

**Theorem 9.31.2 (case (c) gives no element of $\varphi(H_\Delta)$).** Let $\Delta$ be of odd index.

1. (The deeper level.) Let $M \ge 1$, $\mu > \lambda^{M+1}$, and let $c' = \sum_{k=0}^dc'_k\Psi_M^k$ with all $c'_k \in K_\Delta$. Let $i$ be odd with $3 \le i \le d$, and assume that the coefficient $a$ of $c'_i$ at $0$ is not zero and that
$$\text{(F-a)} \qquad h \ge (k - i)\mu \quad \text{for every pair } (k, h) \text{ of the expansion}.$$
Then there is an integer $n_* > M$ with this property. For every $M' \ge n_*$ with $2d\lambda^{M'+1} < \lambda^{n_*}$ and every $\mu' \in (\lambda^{M'+1}, 2\lambda^{M'+1})$, the loop for the polynomial $c'(Y)$ at the level $M'$ with $\mu'$ keeps the pair $T = (i - 1, -\lambda^{n_*})$, which has odd type, with the coefficient $a$, and it ends in case (b). So $c'(Y) \notin \varphi(H_\Delta)$, and $S_{g'}(c'(Y)) \ne 0$ for the points $g'$ of Lemma 9.22.14 at the final minimizer.
2. (Case (c).) Let $c \in K_\Delta[Y]$ have degree $d \ge 1$, let $M$ be large for $c$ and $\mu \in (\lambda^{M+1}, 2\lambda^{M+1})$. If the loop at the level $M$ ends in case (c), then its final expansion $c'$ satisfies the hypotheses of part 1, with the case (c) minimizer $(i, 0)$, and $c - c' \in \varphi(B_\Delta)$. So $c \notin \varphi(H_\Delta)$, and $S_{g'}(c) = S_{g'}(c') \ne 0$ at the points $g'$ of part 1.

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. One of the reports adds the observation that only part 2 needs a large level, and we state part 1 separately for this reason. The proof rests on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23, in particular on Proposition 9.23.20, Corollary 9.23.23 and Lemma 9.22.14. The project's referees checked those results, and they have had no outside reading.

This statement is not in Lean. Only the conclusion $c'(Y) \notin \varphi(H_\Delta)$ of part 1 is in Lean, for a finite form of the expansion, as `Singularity.T5TestTwoGeneric.not_mem_phi_of_minimizer_zero` (tamnd/singularity-lean#1057). In Lean each $c'_k$ is a finite sum of terms $u^h$ with $h \in \Delta$, and $h \le 0$ for $k \ge 1$. The numbers $M \ge 0$ and $\mu > 0$ are arbitrary, and (F-a) is the hypothesis that $(i, 0)$ minimizes $h - k\mu$ over the pairs $(k, h)$ with $k \ge 1$. The proof builds one point $g'$ as in the proof of part 1, but the loop at the level $M'$ and the sums $S_{g'}$ are not in Lean. Part 2 is not in Lean. In the Lean proof of Corollary 9.31.3, `Singularity.T5TestTwoGeneric.eq_zero_of_reduced` takes its place: by Lemmas 9.22.14 and 9.22.15 and part 1, an expansion of this finite form in $\varphi(H_\Delta)$ whose pairs with $k \ge 1$ all have odd type has $c'_k = 0$ for $1 \le k \le d$. The steps of the proof that are about exponents are in `Singularity.T5TestTwoExponents` (tamnd/singularity-lean#1012): `weightedSum_pos` and `weightedSum_le` (Step 1), `step_two_bound` (Step 2), `exists_target_index` (Step 3, the choice of $n_*$), and `exists_deeper_level` and `step_four_bound` (Step 4). The finiteness of the set $E_1$ is `finite_coincidences_one`.

*Proof.* We first prove part 2 from part 1, since this shows where (F-a) comes from.

Step 0 (the end state at the level $M$). By Corollary 9.23.23, each case (c) minimizer is a pair $(i, 0)$ with $i$ odd and $3 \le i \le d$. All minimizers have the same value $\Phi = -i\mu$, so $i$ is unique. By (L1), $c = c' + \varphi(b)$ with $b \in B_\Delta$, where $c' = \sum_{k=0}^dc'_k\Psi_M^k$ is the final expansion and every $c'_k$ lies in $K_\Delta$. Since $-i\mu$ is the minimum of $\Phi$, every pair $(k, h)$ of $c'$ has $h - k\mu \ge -i\mu$, which is (F-a). The coefficient $a$ of $c'_i$ at $0$ is not zero, since $(i, 0)$ is a pair. So part 1 applies to $c'$. Since $S_{g'}$ is additive and vanishes on $\varphi(H_\Delta)$, $S_{g'}(c) = S_{g'}(c')$, and part 2 follows.

Now we prove part 1. Note that $c'(Y)$ is a polynomial in $Y$ over $K_\Delta$, since $\Psi_M = Y + Y_{\le M}$ in characteristic $2$. Its degree is at least $i \ge 3$ and at most $d$.

Step 1 (the expansion at a deeper level). Let $M' > M$ and put $D = \sum_{n=M+1}^{M'}e_n \in K_\Delta$. In characteristic $2$, $\Psi_M = \Psi_{M'} + D$, so the binomial theorem gives
$$c' = \sum_jc''_j\Psi_{M'}^j, \qquad c''_j = \sum_{l \ge 0}\binom{j + l}{j}c'_{j+l}D^l \in K_\Delta.$$
This is exactly the first expansion of the polynomial $c'(Y)$ at the level $M'$. Indeed, write $c'(Y) = P(Y)$ with $P(X) = \sum_kc'_k(X + Y_{\le M})^k$. The $j$-th Hasse derivative of $(X + Y_{\le M})^k$ is $\binom kj(X + Y_{\le M})^{k-j}$, and $Y_{\le M'} + Y_{\le M} = D$, so $P^{[j]}(Y_{\le M'}) = \sum_k\binom kjc'_kD^{k-j} = c''_j$. So the loop for $c'(Y)$ at the level $M'$ starts from the expansion $(c''_j)$, and Proposition 9.23.20 applies to it.

In characteristic $2$, $D^l = \prod_{a}D^{2^a}$ over the binary digits $a$ of $l$, and $D^{2^a} = \sum_{m=M+1}^{M'}u^{-2^a\lambda^m}$. So every point of $c''_j$ has the form $h - s$, with $h \in \operatorname{supp}(c'_{j+l})$ for some $l \ge 0$, where $s = 0$ if $l = 0$ and
$$s = \sum_{a}2^a\lambda^{m_a}, \quad M < m_a \le M', \qquad 0 < s \le l\lambda^{M+1}$$
if $l \ge 1$. Cancellations can only remove points.

Step 2 (the indices above $i$ are inert). Let $j > i$, and let $h - s$ be a point of $c''_j$ as in Step 1, with $h \in \operatorname{supp}(c'_{j+l})$. By (F-a), $h \ge (j + l - i)\mu$, so
$$h - s \ge (j - i)\mu + l(\mu - \lambda^{M+1}) \ge (j - i)\mu \ge \mu > \lambda^{M+1}.$$
Assume now that $d\mu' < \lambda^{M+1}$. Then every pair $(j, h')$ of the first expansion at the level $M'$ with $j > i$ has $\Phi'(j, h') = h' - j\mu' > \lambda^{M+1} - d\mu' > 0$, where $\Phi'(k, h) = h - \mu'k$.

We claim that the loop at the level $M'$ never makes a step at an index greater than $i$. Suppose it does, and look at the first such step. Before it, every step was made at an index at most $i$. A push into an index $j' > i$ comes from a step at the index $2j' > i$, so no push has entered an index greater than $i$. So the pairs at the indices greater than $i$ are still pairs of the first expansion, and they have $\Phi' > 0 > -\mu'$. By (L2), no step can be made at them. This is a contradiction.

The index $i$ is odd, so no step is made there either. So every step is made at an even index $k \le i - 1$, and it pushes into the index $k/2 \le (i - 1)/2$, which is less than $i - 1$ because $i \ge 3$. So no push ever enters the index $i - 1$. During the loop at the level $M'$, $c''_{i-1}$ only loses terms, at pairs of even type.

Step 3 (the target pair). Let $M < n \le M'$. We compute the coefficient of $c''_{i-1}$ at the point $-\lambda^n$, term by term in $l$.

- $l = 0$. The contribution is the coefficient $\gamma_n$ of $c'_{i-1}$ at $-\lambda^n$. Since $c'_{i-1} \in K_\Delta$, it has only finitely many points below $0$ (Lemma 9.23.16). Let $E_0$ be the finite set of $n > M$ with $-\lambda^n \in \operatorname{supp}(c'_{i-1})$.
- $l = 1$. Here $\binom{i}{i-1} = i$ is odd, so the term is $c'_iD$. Its points are $h - \lambda^m$ with $h \in \operatorname{supp}(c'_i)$ and $M < m \le M'$, and $h \ge 0$ by (F-a). Such a point equals $-\lambda^n$ if and only if $h = \lambda^m - \lambda^n$. For $h = 0$ this means $m = n$. Each $e_m$ occurs once in $D$, with the coefficient $1$, so the point $0$ of $c'_i$ contributes exactly $a$. For $h > 0$ it needs $m < n$ and $h < \lambda^m \le \lambda^{M+1}$. By Lemma 9.23.16 only finitely many points of $c'_i$ lie in $(0, \lambda^{M+1})$. For each such $h$, $m$ is bounded by $\lambda^m > h$, and $m$ determines $n$. Let $E_1$ be the finite set of these $n$, over all $m > M$.
- $l \ge 2$. A point $h - s = -\lambda^n$ means $h + \lambda^n = \sum_a2^a\lambda^{m_a}$ with all $m_a > M$, where $h \in \operatorname{supp}(c'_{i-1+l})$. By (F-a), $h \ge (l - 1)\mu$. Lemma 9.31.1, with $A = \operatorname{supp}(c'_{i-1+l})$, which has only finitely many points below each bound by Lemma 9.23.16, gives a finite set $E_l$ that contains all such $n$.

The sets $E_0, E_1, \ldots, E_d$ do not depend on $M'$, since Lemma 9.31.1 and the definition of $E_1$ allow all $m_a > M$. Let $E$ be their union, and let $n_*$ be the least integer greater than $M$ outside $E$. Then $n_* \le M + 1 + |E|$. For every $M' \ge n_*$, the coefficient of the first $c''_{i-1}$ at $-\lambda^{n_*}$ is exactly $a$: the terms with $l = 0$ and $l \ge 2$ give nothing, and the term with $l = 1$ gives $a$. The point $-\lambda^{n_*}$ is not in $2\Delta$, by Lemma 9.23.15, part 3, and Lemma 9.21.5, part 1. So the pair $T = (i - 1, -\lambda^{n_*})$ has odd type.

Step 4 (case (b) at the level $M'$). Let $M' \ge n_*$ with $2d\lambda^{M'+1} < \lambda^{n_*}$, and let $\mu' \in (\lambda^{M'+1}, 2\lambda^{M'+1})$. Then
$$d\mu' < 2d\lambda^{M'+1} < \lambda^{n_*} \le \lambda^{M+1},$$
so Step 2 applies. The pair $T$ lies in the first expansion with the coefficient $a$ (Step 3). No push enters the index $i - 1$ (Step 2), and $T$ has odd type, so no step deletes it (L2). So $T$ is a pair of the final expansion, with the coefficient $a$, and the minimum of $\Phi'$ at the end is at most
$$\Phi'(T) = -\lambda^{n_*} - (i - 1)\mu' < -\lambda^{n_*} < -d\mu' \le -\mu'.$$
So case (a) does not hold. In case (c) each minimizer $(k, h_0)$ has $h_0 \ge 0$ and $k \le d$, so the minimum would be at least $-d\mu' > \Phi'(T)$. So case (c) does not hold either. By Proposition 9.23.20, applied to $c'(Y)$ at the level $M'$ with $\mu'$, the loop ends in case (b), and $c'(Y) \notin \varphi(H_\Delta)$. Let $\alpha$ be the coefficient of a case (b) minimizer. By (G), $S_{g'}$ of the final expansion is $\alpha \ne 0$ at the points $g'$ of Lemma 9.22.14. The final expansion differs from $c'(Y)$ by an element of $\varphi(B_\Delta)$ (L1), so $S_{g'}(c'(Y)) = \alpha$ as well. $\square$

The case (b) minimizer at the level $M'$ need not be $T$. The pair $T$ only forces the minimum below $-d\mu'$. In Example 9.31.9 the final minimizer is a pair of index $1$, and $T$ is present too.

The proof explains why Section 9.23 stopped at degree $6$. Lemma 9.23.24 and Proposition 9.23.25 look at the point $-\lambda^M$ of $c_{[i-1]}$ at the same level $M$ at which the loop runs. A push from the pair $(2i - 2, -2\lambda^M)$ can change that point, and for $d \ge 7$ such pushes can occur. Here the order is reversed. The loop at the level $M$ has already run, and (F-a) records what it left. At the deeper level every index above $i$ has $\Phi' > 0$, so nothing can reach the index $i - 1$.

### Part B. The removal lemma for polynomials

**Corollary 9.31.3 (the removal lemma in every degree).** Let $\Delta$ be of odd index, and let $c \in K_\Delta[Y]$ have any degree. If $c \in \varphi(H_\Delta)$, then
$$c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta} \subseteq \varphi(L_\Delta).$$
So Conjecture 9.22.35 is true.

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. We apply the repairs of the reports: the degree $0$ case is cited from Lemma 9.23.17, part 2, and the proof notes that "there is no pair" belongs to case (a). The proof rests on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23. The project's referees checked those results, and they have had no outside reading.

Lean: `Singularity.T5TestTwoReduction.removalLemmaPoly` (tamnd/singularity-lean#1057), for $k$ algebraically closed of characteristic $2$ and $\Delta$ of odd index. It proves the statement `Singularity.T5TestTwoHahn.RemovalLemmaPoly` (tamnd/singularity-lean#1016), which is the claim $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. The inclusion in $\varphi(L_\Delta)$ is not in Lean. The proof is `Singularity.T5TestTwoRemoval.removalLemmaPoly_of_negPartReduction` (tamnd/singularity-lean#1028), through Lemma 9.22.8, with `Singularity.T5TestTwoReduction.negPartReduction` (tamnd/singularity-lean#1057). This theorem proves the statement `Singularity.T5TestTwoRemoval.NegPartReduction`: for each $c \in K_\Delta[Y] \cap \varphi(H_\Delta)$ there is $b \in B_\Delta$ such that $c - \varphi(b)$ has only finitely many support points below $0$. Its proof is the reduction loop of Section 9.23, as `Singularity.T5TestTwoReduction.reduce_loop`, together with Lemmas 9.22.14 and 9.22.15 and Theorem 9.31.2, as `Singularity.T5TestTwoGeneric.eq_zero_of_reduced`. In Lean the exponents are real numbers, and $H_\Delta$ is the subfield of `HahnSeries ℝ k` of the series with support in $\Delta$.

*Proof.* The inclusion $\varphi(B_\Delta) + \mathcal O_{B_\Delta} \subseteq \varphi(L_\Delta)$ is Lemma 9.23.17, part 2.

Degree $0$. Then $c \in K_\Delta$, and $c_-$ lies in $\mathcal F_\Delta$ by Lemma 9.23.16. So Lemma 9.23.17, part 2, gives the claim.

Degree $d \ge 1$. Take a level $M$ that is large for $c$, and $\mu \in (\lambda^{M+1}, 2\lambda^{M+1})$. By Proposition 9.23.20 the loop ends in case (a), (b) or (c). The case "there is no pair" belongs to case (a). Each step changes $c$ by an element of $\varphi(B_\Delta)$, and this changes neither the truth of $c \in \varphi(H_\Delta)$ nor the truth of $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.

- In case (b), $c \notin \varphi(H_\Delta)$.
- In case (c), $c \notin \varphi(H_\Delta)$ by Theorem 9.31.2, part 2. Case (c) needs $d \ge 3$, by Corollary 9.23.23.
- In case (a) with $\alpha \ne 0$, $c \notin \varphi(H_\Delta)$.
- In case (a) with $\alpha = 0$, $c \in \varphi(H_\Delta)$ implies $c \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$.

So if $c \in \varphi(H_\Delta)$, only the last case is possible, and the claim follows. Conjecture 9.22.35 is the statement $c \in \varphi(H_\Delta) \Rightarrow c \in \varphi(L_\Delta)$ for every $\Delta$ of odd index and every $c \in K_\Delta[Y]$. $\square$

Theorem 9.23.26 is the case $d \le 6$. Its proof excludes case (c) in low degree. The proof above does not exclude case (c). It shows that case (c) never hides an element of $\varphi(H_\Delta)$. The degree plays no role, and neither do the scalars or the normal form of Lemma 9.23.17, part 5.

**Remark 9.31.4 (the literal Questions 9.23.27 and 9.22.36).** Question 9.23.27 asks whether, for a large level and $c$ in normal form, the loop can end in case (c) after alternative 1 or alternative 2 of Proposition 9.23.25. Theorem 9.31.2 does not answer this. It shows that the answer does not matter for Conjecture 9.22.35, which was the purpose of the question. Example 9.31.9 shows that both alternatives can lead to case (c), but at a level that is not large for the element. A computer search over elements of degree $7$ in normal form, at the levels $5$ to $9$, found both mechanisms and never found an end in case (c). This is a finite search, and it proves nothing about large levels. Question 9.22.36 asks whether, for every large $M$, some admissible $\mu$ keeps the loop for $c$ itself out of case (c). Theorem 9.31.2 is about the loop for the final expansion $c'$ at the level $M'$, not about the loop for $c$. The expansions of $c$ and $c'$ at the level $M'$ differ by an element of $\varphi(B_\Delta)$, and the two loops need not end in the same case. In all computed examples the loop for $c$ at the level $M'$ also ended in case (b). So both questions stay open in their literal form, and both are no longer needed.

Status: a remark of this project from the round 25 research notes, checked by two referee reports on them. The sentence on the computer search is a heuristic.

This statement is not in Lean.

### Part C. From polynomials to the whole base

Section 9.23 treats the passage from $K_\Delta[Y]$ to $B_\Delta = K_\Delta(Y)$ as a separate problem: the expansion of a rational function in powers of $\Psi_M$ has infinitely many terms, and the bounds of the loop would have to be uniform. This problem disappears. The question whether $c \in \varphi(H_\Delta)$ depends only on $c$ up to elements of value greater than $0$, and the polynomials are dense in $B_\Delta$.

**Lemma 9.31.5 (density of the polynomials).** Let $\Delta$ be of odd index. For every $c \in B_\Delta$ and every real number $R$ there is $P \in K_\Delta[Y]$ with $\nu(c - P) > R$.

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. We give the shorter proof of one of the reports. It uses only that $K_\Delta$ contains a monomial of each value in $\Delta$, and it needs no result from outside the handbook.

Lean: `Singularity.T5TestTwoHahn.exists_poly_approx` (tamnd/singularity-lean#1016), for every subgroup $\Delta$ of $\mathbb{R}$ that contains $\Gamma_0$, of odd index or not. In Lean the exponents are real numbers, and $B_\Delta$ is a subfield of `HahnSeries ℝ k`.

*Proof.* Since $Y$ is transcendental over $K_\Delta$, we can write $c = f(Y)/g(Y)$ with $f, g \in K_\Delta[X]$ and $g(Y) \ne 0$. If $f(Y) = 0$, take $P = 0$. The element $g(Y)$ lies in $H_\Delta = k((u^\Delta))$, so it has a leading term $a = \kappa u^\gamma$, with $\kappa \in k^\times$ and $\gamma = \nu(g(Y)) \in \Delta$. Since $K_\Delta = k(u^g : g \in \Delta)$, the monomial $a$ lies in $K_\Delta$. Put
$$\rho = a^{-1}g(Y) - 1 \in K_\Delta[Y].$$
The elements $g(Y)$ and $a$ have the same leading term, so $\nu(\rho) > 0$, or $\rho = 0$. For $N \ge 1$ put
$$P_N = f(Y)a^{-1}\sum_{j=0}^{N-1}(-\rho)^j \in K_\Delta[Y].$$
Since $g(Y) = a(1 + \rho)$ and $\sum_{j<N}(-\rho)^j = (1 - (-\rho)^N)/(1 + \rho)$,
$$c - P_N = \frac{f(Y)}{a}\Big(\frac{1}{1 + \rho} - \sum_{j=0}^{N-1}(-\rho)^j\Big) = \frac{f(Y)}{a}\cdot\frac{(-\rho)^N}{1 + \rho}.$$
If $\rho = 0$, then $c = P_1$. Otherwise $\nu(1 + \rho) = 0$, and $\nu(c - P_N) = \nu(f(Y)) - \gamma + N\nu(\rho)$. Since $\nu(\rho)$ is a fixed positive real number, this exceeds $R$ for $N$ large. $\square$

**Theorem 9.31.6 (the removal lemma on $B_\Delta$).** For every $\Delta$ of odd index,
$$\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}.$$

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. One report notes that the proof needs Corollary 9.31.3 in all degrees, since the degree of the approximation $P$ is not bounded in terms of $c$. The proof rests on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23. The project's referees checked those results, and they have had no outside reading.

Lean: `Singularity.T5TestTwoReduction.removalLemmaStatement` (tamnd/singularity-lean#1057). It proves the statement `Singularity.T5TestTwoHahn.RemovalLemmaStatement` (tamnd/singularity-lean#1016), which is the theorem for every algebraically closed $k$ of characteristic $2$ and every $\Delta$ of odd index. The statement for one $\Delta$ is `Singularity.T5TestTwoHahn.RemovalLemma`. The proof is `Singularity.T5TestTwoRemoval.removalLemmaStatement_of_negPartReduction` (tamnd/singularity-lean#1028) with `Singularity.T5TestTwoReduction.negPartReductionStatement` (tamnd/singularity-lean#1057). `Singularity.T5TestTwoHahn.removalLemma_of_poly` proves the theorem from Corollary 9.31.3 (`RemovalLemmaPoly`), as in the proof below, and `Singularity.T5TestTwoHahn.removal_supset` proves the inclusion $\supseteq$ with no further hypothesis.

*Proof.* First a fact about elements of positive value. Let $o \in H_\Delta$ with $\nu(o) > 0$. The values $2^j\nu(o)$ tend to infinity, so the family $(o^{2^j})_{j \ge 0}$ is summable in $H_\Delta$: a bounded part of the union of the supports meets only finitely many of them, so the union is well ordered and each point lies in finitely many supports. Put $y = \sum_{j \ge 0}o^{2^j}$. In characteristic $2$, $y^2 = \sum_{j \ge 1}o^{2^j}$, so $y^2 + y = o$. So $o \in \varphi(H_\Delta)$.

The right side lies in the left side. Clearly $\varphi(B_\Delta) \subseteq \varphi(H_\Delta) \cap B_\Delta$. Let $o \in \mathcal O_{B_\Delta}$, with constant term $o_0 \in k$. Since $k$ is algebraically closed, there is $x_0 \in k$ with $x_0^2 + x_0 = o_0$, and $o - o_0$ has positive value, so $o - o_0 \in \varphi(H_\Delta)$ by the fact above. So $o \in \varphi(H_\Delta)$. Since $\varphi$ is additive in characteristic $2$, $\varphi(H_\Delta)$ is a group, and the right side lies in the left side.

The left side lies in the right side. Let $c \in B_\Delta \cap \varphi(H_\Delta)$. By Lemma 9.31.5 with $R = 0$ there is $P \in K_\Delta[Y]$ with $\nu(c - P) > 0$. Put $o = c - P$. Then $o \in B_\Delta$ and $\nu(o) > 0$, so $o \in \varphi(H_\Delta)$ by the fact above, and $o \in \mathcal O_{B_\Delta}$. So $P = c + o$ lies in $\varphi(H_\Delta)$. By Corollary 9.31.3, $P \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. Since $o \in \mathcal O_{B_\Delta}$, also $c = P + o \in \varphi(B_\Delta) + \mathcal O_{B_\Delta}$. $\square$

This also settles the elements that Proposition 9.22.28 leaves open: the elements of $B_\Gamma$ whose loop ends in case (c) at every large level. No loop on rational functions is needed. If $\nu(c - P) > 0$, then $c$ and $P$ have the same coefficients at all points below $0$. The sum $S_g$ for $g < 0$ uses only the coefficients at $g, 2g, 4g, \ldots$, which are all negative, so $S_g(c) = S_g(P)$. So $c \in \varphi(H_\Delta)$ if and only if $P \in \varphi(H_\Delta)$, and the polynomial case decides the question.

### Part D. Algebraic maximality and the Test 2 family

**Corollary 9.31.7 ($L$ is algebraically maximal).** Let $k$ be any algebraically closed field of characteristic $2$. Then $L = h(k(u_1, u_2, w))$ is algebraically maximal, and all items 1 to 7 of Theorem 9.21.16 hold, with item 7 read for the Test 2 data over this $k$. In particular, $L$ is relatively algebraically closed in $H = k((u^{\Gamma_0}))$, each element of $H$ that is algebraic over $B$ lies in the closure of $B$, and no field $L_\Delta$ has an immediate Artin-Schreier extension. For $k = \overline{\mathbb{F}}_2$ the answer to Question 9.21.28 is yes and the answer to Question 9.20.33 is no.

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. We apply the repairs of the reports: the statement is made for every algebraically closed $k$, Questions 9.20.33 and 9.21.28 are answered only for $k = \overline{\mathbb{F}}_2$, where they are posed, and the chain of results below names Theorem 9.21.9. The proof rests on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23. The project's referees checked those results, and they have had no outside reading.

Lean: only the statement is in Lean. Item 5 of Theorem 9.21.16 for this $L$ is the open statement `Singularity.T5TestTwoHahn.AlgMaxStatement` (tamnd/singularity-lean#1016): for every algebraically closed $k$ of characteristic $2$, each element of $H$ that is algebraic over $B$ lies in the closure of $B$. Its proof needs henselizations in $H$, Proposition 9.22.7 and Theorem 9.21.16, which are not in Lean.

*Proof.* Theorem 9.31.6 holds for every $\Delta$ of odd index. Proposition 9.22.7, part 6, says that $L$ is algebraically maximal if and only if $\varphi(H_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$ for every such $\Delta$. So $L$ is algebraically maximal, which is item 1 of Theorem 9.21.16. That theorem gives the items 2 to 7. For $k = \overline{\mathbb{F}}_2$, Question 9.21.28 asks for item 6, so its answer is yes. Question 9.20.33 asks whether $h(B) = L$ has an immediate algebraic extension in $\mathbb{M}$ that is not contained in its completion. Such an extension would be a proper immediate algebraic extension, and $L$ has none. So the answer is no. $\square$

The proof is short, but it uses a long chain of earlier results, and the reader should know which. Theorem 9.31.6 feeds Proposition 9.22.7, parts 3, 5 and 6. Part 3 passes from $L_\Delta$ to $B_\Delta$: it gives $\varphi(L_\Delta) \cap B_\Delta = \varphi(B_\Delta) + \mathcal O_{B_\Delta}$, through $\varphi(\mathcal O_{L_\Delta}) = \mathcal O_{L_\Delta}$. Part 5 says that an immediate Artin-Schreier extension of $L_\Delta$ gives an element of $B_\Delta \cap \varphi(H_\Delta)$ outside $\varphi(B_\Delta) + \mathcal O_{B_\Delta}$; it uses Proposition 9.21.14, which puts the root in $H_\Delta$, and the facts (F1) and (F2) of Section 9.21. Part 6 uses Theorem 9.21.16, the equivalence of items 1 and 3. That equivalence has three ingredients. Proposition 9.21.11 handles the odd degree part of an extension, and this is where all groups $\Delta$ of odd index enter. Proposition 9.21.12 reduces a separable immediate extension to an Artin-Schreier step over some $L_\Delta$. Corollary 9.21.10, part 2, with Theorem 9.21.9, excludes immediate purely inseparable extensions. Theorem 9.21.9 is independent of this section. It uses the decomposition $w^{1/2} = P + u_2^{1/2}Q$ and the fact that the classes of the $\lambda^n$ modulo $2\Gamma_0$ alternate between $1$ and $1 + \sqrt2$. Example 9.31.12 shows that this step can fail for other exponents. Nothing in the chain uses $k = \overline{\mathbb{F}}_2$.

**Corollary 9.31.8 (the Test 2 family).** Let $k$ be an algebraically closed field of characteristic $2$.

1. For every $\vartheta^\circ$ as in Definition 9.20.1, part 1, regime (A) is empty, every datum of Test 2 type with this $\vartheta^\circ$ lies in cell 3, and M holds for its field.
2. No field of a datum of Test 2 type lies in (O2).
3. For $k = \overline{\mathbb{F}}_2$ the answer to Question 3.59.23 is yes.

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. We apply the repair of the reports: the proof of part 1 goes through the valued isomorphism of Section 9.30 and Proposition 9.20.23, and it does not use Question 9.20.33, which is posed only for $k = \overline{\mathbb{F}}_2$. Part 1 for $\vartheta^\circ \ne \vartheta$ also rests on Section 9.30. The proof rests on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23. The project's referees checked those results, and they have had no outside reading.

This statement is not in Lean.

*Proof.* (1) Put $B^\circ = K_0(\vartheta^\circ)$. For $\vartheta^\circ = \vartheta$ the field $h(B^\circ)$ is $L$. For a general $\vartheta^\circ$, Section 9.30 shows that $\vartheta^\circ = u_1^{-1}(Y + \epsilon)$ with $\epsilon \in \mathcal O_H$, and that $h(K_0(Y + \epsilon))$ is isomorphic to $L$ as a valued field over $K_0$. Since $K_0(\vartheta^\circ) = K_0(Y + \epsilon)$, the field $h(B^\circ)$ is isomorphic to $L$ as a valued field. Algebraic maximality is preserved by such an isomorphism, so $h(B^\circ)$ is algebraically maximal by Corollary 9.31.7. By Proposition 9.20.23, part 3, a datum in regime (A) with this $\vartheta^\circ$ would make $h(B^\circ)$ not algebraically maximal. So regime (A) is empty. By Proposition 9.20.23, part 4, every datum with this $\vartheta^\circ$ lies in cell 3, and M holds for its field. For $\vartheta^\circ = \vartheta$ this is also Corollary 9.21.27, part 1.

(2) Let $F$ be the field of a datum of Test 2 type. By part 1, M($F$) holds. A field of (O) lies in cell 4 (Definition 9.10.15), and by Remark 9.19.1 a field of cell 4 with $\tau(F) = 2$ lies in (O) if and only if M($F$) fails. So a field of (O2) does not have M, and $F$ is not in (O2). This argument uses only that M holds for the field $F$, so it does not depend on the datum that presents $F$.

(3) Corollary 9.21.27, part 1, with Corollary 9.31.7. $\square$

So the Test 2 family gives no counterexample to M, no member of regime (A) and no field of cell 4. In particular it contains no field on which the questions of Sections 9.27 and 9.29 about (O2) can be tested, such as Question 9.29.10. In regime (b0) the element $t_1$ lies in the closure of $U$ (Corollary 9.20.13), so these questions are degenerate there anyway. By Section 9.30 the base of the family depends only on the approximation type of $\vartheta^\circ$, so a new model for (O2) needs a different approximation type over $K_0$, not a different $\vartheta^\circ$. Part F returns to this point.

### Part E. A worked example in degree 7

Degree $7$ is the first degree that Section 9.23 leaves open. This part shows, on explicit elements, how the loop can end in case (c) after one of the two alternatives of Proposition 9.23.25, and how the deeper level of Theorem 9.31.2 then gives case (b).

Where the alternatives live. Let $c = \sum_{j=0}^7r_jY^j$ with $r_j \in K_\Delta$. The Hasse derivatives are $c^{[k]} = \sum_j\binom jkr_jX^{j-k}$, and Lucas's theorem gives the binomial coefficients modulo $2$. Writing $X$ for $Y_{\le M}$, the first coefficients are
$$c_{[7]} = r_7, \quad c_{[6]} = r_6 + r_7X, \quad c_{[5]} = r_5 + r_7X^2, \quad c_{[4]} = r_4 + r_5X + r_6X^2 + r_7X^3,$$
$$c_{[3]} = r_3 + r_7X^4, \quad c_{[2]} = r_2 + r_3X + r_6X^4 + r_7X^5, \quad c_{[1]} = r_1 + r_3X^2 + r_5X^4 + r_7X^6.$$
For example, $c_{[3]}$ gets $r_7X^4$ from $\binom73 = 35$, while $\binom43$, $\binom53$ and $\binom63$ are even. Pushes go from an index $2k$ to the index $k$. So in degree $7$ the only pushes are $6 \to 3$, $4 \to 2$ and $2 \to 1$, and nothing is ever pushed into the indices $4$ to $7$. By Corollary 9.23.23 and Proposition 9.23.25, case (c) at a large level needs an odd $i \in \{3, 5, 7\}$ with $2i \le 7$ (alternative 1) or $2i - 2 \le 7$ (alternative 2). So only $i = 3$ is possible. Alternative 1 is a push $6 \to 3$ that changes $c_3$. Alternative 2 is a step at $(4, -2\lambda^M)$ whose push changes the point $-\lambda^M$ of $c_2$, the point of Lemma 9.23.24. The index $i = 5$ needs $d \ge 8$.

A remark on levels. For an element written as $\sum_ka_k\Psi_M^k$ with $a_k \in K_\Delta$, the first expansion at the same level $M$ is $c_{[k]} = a_k$. Indeed, with $P(X) = \sum_ka_k(X + Y_{\le M})^k$ we get $P^{[k]}(Y_{\le M}) = a_k$. So we may write elements directly in powers of $\Psi_M$.

**Example 9.31.9 (degree 7).** Let $\Delta = \Gamma_0$, let $\kappa_1, \kappa_2, \kappa'_2, \kappa_3 \in k^\times$, and put
$$c_A = \kappa_1\Psi_3^6 + \kappa_2u_1\Psi_3^7, \qquad c_B = \kappa_1\Psi_3^3 + \kappa_2^2e_3^2\Psi_3^4 + \kappa'_2e_3\Psi_3^2 + \kappa_3u_1\Psi_3^7.$$
Both are polynomials of degree $7$ in $Y$ over $K_0$. Run the loop at the level $M = 3$ with any $\mu \in (\lambda^4, 2\lambda^4)$.

1. For $c_A$ the loop makes one step, at $(6, 0)$. This is alternative 1: the push puts $\kappa_1^{1/2}$ into $c_3$ at $0$. The loop ends in case (c), with the minimizer $(3, 0)$ and $a = \kappa_1^{1/2}$.
2. For $c_B$ the loop makes one step, at $(4, -2\lambda^3)$. Its push changes the coefficient of $c_2$ at $-\lambda^3 = -\lambda^M$ to $\kappa_2 + \kappa'_2$. This is alternative 2. If $\kappa'_2 = \kappa_2$, the loop ends in case (c), with the minimizer $(3, 0)$ and $a = \kappa_1$. If $\kappa'_2 \ne \kappa_2$, it ends in case (b) at $(2, -\lambda^3)$.
3. In the case (c) outcomes of items 1 and 2, the final expansion is $c' = a\Psi_3^3 + bu_1\Psi_3^7$ with $a, b \in k^\times$. Theorem 9.31.2, part 1, applies with $n_* = 4$. For every $M' \ge 6$ and every $\mu' \in (\lambda^{M'+1}, 2\lambda^{M'+1})$, the loop for $c'(Y)$ at the level $M'$ makes no step, keeps the pairs $(2, -\lambda^n)$ for $4 \le n \le M'$ with the coefficient $a$, and ends in case (b) at the minimizer $(1, -2\lambda^4)$, with the coefficient $a$.

So $c_A \notin \varphi(H)$ and $c_B \notin \varphi(H)$, for every choice of the scalars.

Status: a result of this project from the round 25 research notes, checked by two referee reports on them. The proof below is by hand. Computer checks in exact arithmetic, with scalars in $\mathbb{F}_4$, $\mathbb{F}_8$ and $\mathbb{F}_{16}$, agree with it. They prove nothing beyond the cases computed.

This statement is not in Lean.

*Proof.* We need two numbers. From $\lambda^2 = 3 - 2\sqrt2$ we get $\lambda^3 = 5\sqrt2 - 7 \approx 0.0711$ and $\lambda^4 = 17 - 12\sqrt2 \approx 0.0294$. So $\mu < 2\lambda^4 < \lambda^3$ and $7\mu < 14\lambda^4 < 1$. By the remark on levels, the first expansion of each element at the level $3$ has the coefficients written in its definition.

(1) The pairs of $c_A$ are $(6, 0)$, with the coefficient $\kappa_1$ and $\Phi = -6\mu$, and $(7, 1)$, with $\Phi = 1 - 7\mu > 0$. The minimizer $(6, 0)$ has even type, since $6$ is even and $0 \in 2\Gamma_0$, and $-6\mu < -\mu$. The step subtracts $\varphi(\kappa_1^{1/2}\Psi_3^3) = \kappa_1\Psi_3^6 + \kappa_1^{1/2}\Psi_3^3$. It deletes $(6, 0)$ and puts $\kappa_1^{1/2}$ at $(3, 0)$. Now the pairs are $(3, 0)$, with $\Phi = -3\mu < -\mu$, and $(7, 1)$. The minimizer $(3, 0)$ has odd type and $h_0 = 0 < 2\mu$. This is case (c).

(2) The pairs of $c_B$ are $(2, -\lambda^3)$, $(3, 0)$, $(4, -2\lambda^3)$ and $(7, 1)$, with the values
$$\Phi = -\lambda^3 - 2\mu, \quad -3\mu, \quad -2\lambda^3 - 4\mu, \quad 1 - 7\mu.$$
The minimum is $-2\lambda^3 - 4\mu$, at $(4, -2\lambda^3)$, which has even type because $-2\lambda^3 \in 2\Gamma_0$. The step subtracts $\varphi(\kappa_2e_3\Psi_3^2) = \kappa_2^2e_3^2\Psi_3^4 + \kappa_2e_3\Psi_3^2$. It deletes $(4, -2\lambda^3)$ and adds $\kappa_2$ to the coefficient of $c_2$ at $-\lambda^3$, which becomes $\kappa_2 + \kappa'_2$. If this is $0$, the pairs are $(3, 0)$ and $(7, 1)$, and we are in case (c) as in (1), with $a = \kappa_1$. Otherwise the minimum is at $(2, -\lambda^3)$, because $-\lambda^3 - 2\mu < -3\mu$ follows from $\mu < \lambda^3$. This pair has odd type, since $\lambda^3 \notin 2\Gamma_0$ (Lemma 9.23.15, part 3), and its point is negative. This is case (b).

(3) In the case (c) outcomes, $c'_2 = c'_4 = 0$, and the final expansion is $c' = a\Psi_3^3 + bu_1\Psi_3^7$, with $b = \kappa_2$ for $c_A$ and $b = \kappa_3$ for $c_B$. It satisfies (F-a) with $i = 3$: the pair $(3, 0)$ has $0 \ge 0$, and the pair $(7, 1)$ has $1 \ge 4\mu$. We compute the set $E$ of Step 3 of the proof of Theorem 9.31.2.

- $E_0$ is empty, since $c'_2 = 0$.
- $E_1$ is empty, since $c'_3 = a$ has the single point $0$.
- For $l \ge 2$, only $c'_{2+l} = c'_7$ is not zero, so $l = 5$, and $\binom72 = 21$ is odd. The binary digits of $5$ are $0$ and $2$. A coincidence would need $1 + \lambda^n = \lambda^{m_1} + 4\lambda^{m_2}$ with $m_1, m_2 \ge 4$. The right side is at most $5\lambda^4 < 0.15$. So $E_5$ is empty.

So $n_* = 4$. The condition $2d\lambda^{M'+1} < \lambda^{n_*}$ reads $14\lambda^{M'+1} < \lambda^4$, that is, $\lambda^{M'-3} < 1/14$. It holds for $M' = 6$, since $\lambda^3 \approx 0.07107 < 0.07143 \approx 1/14$, and so for every $M' \ge 6$. It fails for $M' = 5$, since $\lambda^2 \approx 0.172$.

We also check the conclusion directly. Let $M' \ge 6$ and $D = e_4 + \cdots + e_{M'}$, so $\Psi_3 = \Psi_{M'} + D$. All the binomial coefficients $\binom3j$ and $\binom7j$ are odd. So
$$c''_3 = a + bu_1D^4, \quad c''_2 = aD + bu_1D^5, \quad c''_1 = aD^2 + bu_1D^6,$$
and $c''_k = bu_1D^{7-k}$ for $4 \le k \le 7$. Each point of $D^l$ is $-s$ with $0 < s \le 7\lambda^4 < 0.21$, so every point of $bu_1D^l$ is greater than $0.79$. The negative points are therefore those of $aD$ and of $aD^2 = a\sum_ne_n^2$. They give the pairs $(2, -\lambda^n)$ and $(1, -2\lambda^n)$ for $4 \le n \le M'$, all with the coefficient $a$. The pairs of index $1$ have odd type, and so do the pairs $(2, -\lambda^n)$, since $\lambda^n \notin 2\Gamma_0$. The pairs with positive points have $\Phi' > 0.79 - 7\mu' > 0$. So no pair of even type has $\Phi' < -\mu'$, and the loop makes no step. The smallest value of $\Phi'$ among the pairs of index $1$ is $\Phi'(1, -2\lambda^4) = -2\lambda^4 - \mu'$. Now
$$\Phi'(1, -2\lambda^4) - \Phi'(2, -\lambda^4) = \mu' - \lambda^4 < 0, \qquad \Phi'(1, -2\lambda^4) - \Phi'(3, 0) = 2\mu' - 2\lambda^4 < 0,$$
since $\mu' < 2\lambda^7 < \lambda^4$. So the minimizer is $(1, -2\lambda^4)$, of odd type, with a negative point and the coefficient $a$. This is case (b). Finally $c_A - c'$ and $c_B - c'$ lie in $\varphi(B)$, so $c_A, c_B \notin \varphi(H)$. $\square$

The examples are artificial in one respect. In characteristic $2$,
$$c_A = \varphi(\kappa_1^{1/2}\Psi_3^3) + \kappa_1^{1/2}\Psi_3^3 + \kappa_2u_1\Psi_3^7, \qquad c_B = \varphi(\kappa_2e_3\Psi_3^2) + (\kappa_2 + \kappa'_2)e_3\Psi_3^2 + \kappa_1\Psi_3^3 + \kappa_3u_1\Psi_3^7.$$
So each alternative only removes an Artin-Schreier image that was put in by hand. The elements are not in the normal form of Lemma 9.23.17, part 5: the coefficient $r_6$ of $Y^6$ has a point in $2\Gamma_0$ (the point $0$ for $c_A$, and the point $1 - \lambda^2 = 2\sqrt2 - 2$ for $c_B$). The level $3$ is not large for them. Already $\Psi_3^3$ alone ends in case (c) at the level $3$, with no alternative. This agrees with Proposition 9.23.25, because the point $-\lambda^M$ of Lemma 9.23.24 lies in $(\Psi_3^3)^{[2]}(Y_{\le M}) = Y_{\le M} + Y_{\le 3} = e_4 + \cdots + e_M$ only for $M \ge 4$ (Exercise 6). A computer check in exact arithmetic shows that the loop for $c_A$ and for $c_B$ themselves at the levels $6$ and $8$ ends in case (b). So the example shows that the alternatives can lead to case (c), but not at a level that is large for the element. It does not answer the literal Question 9.23.27.

### Part F. Scalars, odd points and other exponents

**Remark 9.31.10 (why the scalars do not matter).** A single sum $S_g(c)$ runs over the ray $g, 2g, 4g, \ldots$, and several points of the ray can lie in the support of $c$. Then $S_g(c)$ can vanish by an accident of the scalars. For example, let $g \in \Delta$ with $g < 0$ and $g \notin 2\Delta$, let $\kappa \in k^\times$, and put $f = \kappa u^g + \kappa u^{2g} + \kappa u^{4g} \in \mathcal F_\Delta$. Then
$$S_g(f) = \kappa + \kappa^{1/2} + \kappa^{1/4} = x(x^3 + x + 1), \qquad x = \kappa^{1/4},$$
and this vanishes exactly when $x$, or equivalently $\kappa$, is one of the three roots of $X^3 + X + 1$ in $\mathbb{F}_8$. For these $\kappa$, $f \in \varphi(\mathcal F_\Delta)$ by Lemma 9.23.17, part 2. The same kind of cancellation occurs for cubic polynomials in $Y$ at suitable points $g$. The generic point lemma, Lemma 9.22.14, avoids this. It chooses $g'$ so that exactly one point of its ray meets the support, and then $S_{g'}$ is the single coefficient $\alpha$ of the case (b) minimizer, which is not zero for any choice of the scalars. Theorem 9.31.2 uses only this. The computer checks of Example 9.31.9 with scalars in $\mathbb{F}_4$, $\mathbb{F}_8$ and $\mathbb{F}_{16}$ found $S_{g'}$ equal to the coefficient of the minimizer in every case.

Status: a remark of this project from the round 25 research notes, checked by two referee reports on them. The formula for $S_g(f)$ is elementary. The sentence on cubic polynomials and the computer checks prove nothing beyond the cases computed.

This statement is not in Lean.

**Remark 9.31.11 (the odd points just below $0$).** Since $1 - \lambda = \sqrt2\lambda$, we have
$$\lambda^{m+1} - \lambda^m = -\sqrt2\lambda^{m+1}.$$
Modulo $2\Gamma_0$ this is $\sqrt2(1 + (m + 1)\sqrt2) = \sqrt2 + 2(m + 1) \equiv \sqrt2$. So these points are negative, of odd type, and they accumulate at $0$ from below. They arise as $h - \lambda^m$ with $h = \lambda^{m+1}$ a point of a coefficient, and $e_m$ from $Y_{\le M}$ or from $D$. The extra point $\lambda^3 - \lambda^2$ of Example 9.23.21 is one of them. They do no harm to Theorem 9.31.2, for three reasons. First, they never lie on the ray of a target point: $-\sqrt2\lambda^{m+1} \ne -2^j\lambda^n$ for all $j \ge 0$ and all $n$, because the norm of $\sqrt2\lambda^{m+1}$ is $\pm2$ and the norm of $2^j\lambda^n$ is $\pm4^j$ (Exercise 6 of Section 9.23). Second, the coincidences that matter in Step 3 are $h - \lambda^m = -\lambda^n$ with $h > 0$, that is, $h = \lambda^m - \lambda^n$ with $m < n$, and the set $E_1$ collects them. Third, when such a point is a case (b) minimizer, as in Example 9.23.21, Lemma 9.22.14 applies to it as to any other negative point of odd type.

Status: a remark of this project from the round 25 research notes, checked by two referee reports on them. Its three claims are proved by the results named in it.

Lean: the identity is `Singularity.T5TestTwoExponents.lam_pow_succ_sub_lam_pow`, and the first reason, $\sqrt2\lambda^m \ne 2^j\lambda^n$ for all $j \ge 0$ and all integers $m$ and $n$, is `Singularity.T5TestTwoExponents.sqrt_two_mul_lam_zpow_ne` (tamnd/singularity-lean#1012). The rest is not in Lean.

The proofs of Theorems 9.31.2 and 9.31.6 use few properties of the exponents $-\lambda^n$ of $Y$: they are distinct and of odd type, sums of a bounded number of the $\lambda^m$ have the finiteness of Lemma 9.23.15, and elements of $K_\Delta$ have the support property of Lemma 9.23.16. One may hope that the same proof gives algebraic maximality for the henselization of $K_0(\sum_nu^{-\delta_n})$ for other sequences $\delta_n$ that decrease to $0$. The next example shows that this is false without a further hypothesis. The Artin-Schreier part may carry over, but algebraic maximality also needs the absence of immediate purely inseparable extensions, which for $Y$ is Theorem 9.21.9.

**Example 9.31.12 (an exponent sequence that gives an inseparable defect).** Put $\delta_n = \lambda^{2n}$ for $n \ge 1$, $Y' = \sum_{n \ge 1}u^{-\lambda^{2n}} \in H$ and $L' = h(K_0(Y')) \subseteq H$.

1. The numbers $\delta_n$ lie in $\Gamma_0$, decrease strictly to $0$, and each $-\delta_n$ is not in $2\Gamma_0$. The element $Y'$ is transcendental over $K_0$.
2. The element $P' = \sum_{n \ge 1}u^{(1 - \lambda^{2n})/2}$ lies in $H$, and $P'^2 = u_1Y'$.
3. $P' \notin L'$, and $L'(P')/L'$ is a proper immediate purely inseparable extension of degree $2$. So $L'$ is not algebraically maximal.

The same holds for $\delta_n = \lambda^{2n+1}$, with $Y'' = \sum_{n \ge 1}u^{-\lambda^{2n+1}}$, $P'' = \sum_{n \ge 1}u^{(1 + \sqrt2 - \lambda^{2n+1})/2}$ and $P''^2 = u_1u_2Y''$.

Status: a result of this project. It comes from one of the two referee reports on the round 25 research notes, which gives it as a counterexample to a remark of the notes and checks the exponents with exact arithmetic. It uses Proposition 9.22.5. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Since $0 < \lambda < 1$, the $\lambda^{2n}$ decrease strictly to $0$. By Exercise 5 of Section 9.23, $\lambda^{2n} \equiv 1 + 2n\sqrt2 \equiv 1$ modulo $2\Gamma_0$, so $\lambda^{2n} \notin 2\Gamma_0$. Proposition 9.22.5, applied to $\delta_n = \lambda^{2n}$, shows that $Y'$ is transcendental over $K_0$.

(2) Since $\lambda^{2n} \equiv 1$ modulo $2\Gamma_0$, the number $(1 - \lambda^{2n})/2$ lies in $\Gamma_0$. These numbers are positive and increase strictly to $1/2$, so the support of $P'$ is well ordered and $P' \in H$. In characteristic $2$, squaring a Hahn series squares each coefficient and doubles each exponent. All coefficients of $P'$ are $1$, so $P'^2 = \sum_nu^{1 - \lambda^{2n}} = u_1Y'$.

(3) The field $K_0(Y') = k(u_1, u_2, Y')$ is purely transcendental of degree $3$ over the perfect field $k$, by (1). So $\{u_1, u_2, Y'\}$ is a $2$-basis of it: the eight monomials $u_1^{e_1}u_2^{e_2}Y'^{e_3}$ with $e_i \in \{0, 1\}$ form a basis over the subfield of squares. The henselization $L'$ is a separable algebraic extension of $K_0(Y')$, and a $2$-basis of a field stays a $2$-basis of each separable algebraic extension [EP]. This is the argument of Step 1 of the proof of Theorem 9.21.9, with $Y'$ in place of $w$. So $u_1Y'$, a basis monomial, is not a square in $L'$, and $P' \notin L'$. The field $L'(P')$ lies in $H$ and contains $K_0$. Each field between $K_0$ and $H$ has the value group $\Gamma_0$ and the residue field $k$, so $L'(P')/L'$ is immediate. It is purely inseparable of degree $2$, since $P'^2 \in L'$ and $P' \notin L'$.

For $\delta_n = \lambda^{2n+1}$ the same steps work. Now $\lambda^{2n+1} \equiv 1 + \sqrt2$ modulo $2\Gamma_0$, so $(1 + \sqrt2 - \lambda^{2n+1})/2$ lies in $\Gamma_0$, these numbers are positive and increase to $(1 + \sqrt2)/2$, and $P''^2 = u^{1 + \sqrt2}Y'' = u_1u_2Y''$. The monomial $u_1u_2Y''$ of the $2$-basis is not a square. $\square$

Section 9.33 generalizes this example. Proposition 9.33.30 gives the same defect for every prime $p$ and every sequence with one recurring class modulo $p\Gamma_0$, for example $\lambda^{8n}$ with $p = 3$ (Example 9.33.31). Theorem 9.33.36 shows that for $p = 2$ the defect disappears once two classes recur, under the hypotheses (H0) and (SEP) of that section. Example 9.82.9 uses $L'$ as a first level: over it (TERM) holds although $L'$ is not algebraically maximal.

**Remark 9.31.13 (what another exponent sequence needs).** Let $\delta_n \in \Gamma_0$ decrease strictly to $0$, put $Y_\delta = \sum_nu^{-\delta_n}$, assume that $Y_\delta$ is transcendental over $K_0$, and let $L_\delta = h(K_0(Y_\delta))$. Assume that all but finitely many $\delta_n$ lie in one class modulo $2\Gamma_0$, the class of $e_1 + e_2\sqrt2$ with $e_1, e_2 \in \{0, 1\}$. Write $Y_\delta = F + Y_{\rm tail}$, where $F \in K_0$ is the finite sum of the terms outside the class. Put $m = u_1^{e_1}u_2^{e_2}$. Then $mY_{\rm tail}$ is the square of $\sum u^{(e_1 + e_2\sqrt2 - \delta_n)/2}$ in $H$, where the sum runs over the $n$ of $Y_{\rm tail}$. As in Example 9.31.12, $\{u_1, u_2, Y_\delta\}$ is a $2$-basis of $L_\delta$. The element $mY_{\rm tail} = mY_\delta - mF$ has the component $m$ along the basis monomial $mY_\delta$, so it is not a square in $L_\delta$. So $L_\delta$ has an immediate purely inseparable extension of degree $2$. A necessary condition for algebraic maximality is therefore that infinitely many $\delta_n$ lie in each of at least two classes modulo $2\Gamma_0$. For $Y$ the classes of the $\lambda^n$ alternate between $1$ and $1 + \sqrt2$, and Theorem 9.21.9 uses exactly this. Algebraic maximality would also need an analogue of Theorem 9.21.9 for the sequence. With such an analogue, the hope stated before Example 9.31.12 is a reasonable heuristic. Without it, the conclusion can be false. So the method of this section does not close the route to (O2) through one approximation type over $K_0$. The bases of Example 9.31.12 have a defect of inseparable type at the base. This is a different phenomenon from regime (A) of the Test 2 family, and whether such bases can carry a field of (O2) is a separate question.

Status: a remark of this project. The first part, on one class, is proved by the argument of Example 9.31.12, and it comes from one of the two referee reports on the round 25 research notes. The rest is a heuristic. It replaces a remark of the round 25 research notes that the referee report shows to be wrong.

This statement is not in Lean.

Section 9.33 answers the question of this remark and sharpens its last two sentences. For $p = 2$, Theorem 9.33.36 proves algebraic maximality for every sequence with (H0), (H2) and (SEP), and Theorem 9.33.29 is the analogue of Theorem 9.21.9 that the remark asks for. So the heuristic part of the remark holds under these hypotheses. The contrast with regime (A) of the Test 2 family stands, since that regime is empty (Corollary 9.31.8). But if regime (A) is defined for the base $K_0(Y')$ itself (Definition 9.33.39), then the inseparable defect produces explicit members $z = \mu P' + x$ of regime (A) for that base (Corollary 9.33.41, part 2, and Remark 9.33.44). The two phenomena differ at the level of the extension, which is purely inseparable rather than Artin-Schreier. They do not differ at the level of regime (A).

### What stays open

1. The literal Question 9.23.27: can the loop end in case (c) after alternative 1 or alternative 2 at a large level, for $c$ in normal form? It no longer matters for Conjecture 9.22.35 (Remark 9.31.4).
2. The literal Question 9.22.36, for the loop on $c$ itself. It is no longer needed either.
3. For which sequences $\delta_n$ in $\Gamma_0$ that decrease to $0$, with infinitely many terms in at least two classes modulo $2\Gamma_0$, the base $h(K_0(\sum_nu^{-\delta_n}))$ is algebraically maximal. This needs an analogue of Theorem 9.21.9 and a check that Theorem 9.31.2 carries over (Remark 9.31.13). Section 9.33 answers this for $p = 2$ under (H0), (H2) and (SEP): Theorem 9.33.29 is the analogue of Theorem 9.21.9, Theorem 9.33.17 is the analogue of Theorem 9.31.2, and Theorem 9.33.36 gives algebraic maximality. For $p \ge 3$, Theorem 9.33.37 gives the answer except for the inseparable Case B (Remark 9.33.34).
4. Whether a base with an immediate inseparable extension, as in Example 9.31.12, can carry a field of (O2). Section 9.33 answers part of this. Bases with one recurring class, and bases with $R = \{0\}$ of finite $p$-depth, have members of regime (A) for the base (Corollary 9.33.41 and Proposition 9.33.42). Over a base of Hahn type in characteristic $2$, the data are T5-R data outside cells 1 and 2 (Lemma 9.33.47), and the data outside regime (A) lie in cell 3 and have M (Corollary 9.33.53). The cell 4 question for the members of regime (A), and so (O2), stays open.
5. Whether (O2) has a member, and the questions about (O2) of Sections 9.27 and 9.29, such as Question 9.29.10, which the Test 2 family cannot test (Corollary 9.31.8).
6. FIN, statement (b) of Corollary 9.19.6, and M on (O2). Target T5.

### Exercises

1. Check that $\lambda^4 = 17 - 12\sqrt2$, and that $\lambda^{M'-3} < 1/14$ holds exactly for $M' \ge 6$. *Hint:* square $\lambda^2 = 3 - 2\sqrt2$; then $\lambda^3 = 5\sqrt2 - 7 \approx 0.07107$, and $\lambda$ is less than $1$.
2. Show that Lemma 9.31.1 fails for $l = 1$ and $A = \{0\}$. Then show that for $l = 1$ and a set $A$ of positive numbers with finitely many elements below each bound, the set of $n > M$ with $h + \lambda^n = \lambda^m$ for some $h \in A$ and $m > M$ is finite. *Hint:* for the second part, $h < \lambda^m$ bounds $m$, and $m$ determines $n$. This is the set $E_1$ in the proof of Theorem 9.31.2.
3. Let $P(X) = \sum_kc'_k(X + b)^k$ with $c'_k, b, b' \in K_\Delta$. Show that $P^{[j]}(b') = \sum_k\binom kjc'_k(b' + b)^{k-j}$ in characteristic $2$. Deduce the formula for $c''_j$ in Step 1 of the proof of Theorem 9.31.2. *Hint:* the $j$-th Hasse derivative of $(X + b)^k$ is $\binom kj(X + b)^{k-j}$.
4. For $c = Y^{-1}$ in Lemma 9.31.5, show that $a = e_1$ and $\nu(\rho) = \lambda - \lambda^2 = 3\sqrt2 - 4$, and find the least $N$ with $\nu(c - P_N) > 1$. *Hint:* $\nu(c - P_N) = \lambda + N(3\sqrt2 - 4)$, and the answer is $N = 3$.
5. In Remark 9.31.10, show that $S_g(f) = 0$ if and only if $\kappa^3 + \kappa + 1 = 0$, and write $f$ as $\varphi(x)$ with $x \in \mathcal F_\Delta$ in that case. *Hint:* the Frobenius map permutes the roots of $X^3 + X + 1$; use $\kappa u^{2g} = \varphi(\kappa^{1/2}u^g) + \kappa^{1/2}u^g$ twice.
6. Show that $\Psi_3^3 \notin \varphi(H)$. At the level $3$ the loop ends in case (c). At each level $M \ge 4$ show that the first expansion of $\Psi_3^3$ has the pairs $(2, -\lambda^n)$ and $(1, -2\lambda^n)$ for $4 \le n \le M$, and that the loop ends in case (b) at $(1, -2\lambda^4)$. *Hint:* $\Psi_3 = \Psi_M + D$, all $\binom3j$ are odd, and $\mu < 2\lambda^5 < \lambda^4$.
7. Show that $\lambda^{2n} \equiv 1$ and $\lambda^{2n+1} \equiv 1 + \sqrt2$ modulo $2\Gamma_0$, and that $(1 + \sqrt2 - \lambda^{2n+1})/2$ is a positive element of $\Gamma_0$. *Hint:* Exercise 5 of Section 9.23.

### What this section does not prove

1. It does not answer the literal Questions 9.23.27 and 9.22.36. It does not show that case (c) is impossible at a large level. It shows that case (c) never hides an element of $\varphi(H_\Delta)$.
2. Corollary 9.31.7 is about the one element $w$ and the groups $\Delta$ of odd index. It says nothing about other exponent sequences, and Example 9.31.12 shows that the method alone does not give algebraic maximality for them.
3. It gives no member of regime (A), no field of cell 4 and no field of (O2). It does not prove FIN, statement (b) of Corollary 9.19.6, or M on (O2). Target T5 stays open.
4. Corollary 9.31.8, part 1, for $\vartheta^\circ \ne \vartheta$, rests on the valued isomorphism of Section 9.30, and this section does not prove it again.
5. The computer checks prove nothing beyond the elements computed, and none of the proofs depends on them.

### The next step

The Test 2 family is closed: every field of the family lies in cell 3 and has M. Section 9.33 carries out the step that this section proposed. For $p = 2$, Theorem 9.33.29 is the analogue of Theorem 9.21.9, Lemma 9.33.16 and Theorem 9.33.17 carry Lemma 9.31.1 and Theorem 9.31.2 over to general sequences, and Theorem 9.33.36 proves algebraic maximality under (H0), (H2) and (SEP). With Part G of Section 9.33, the route to (O2) through one approximation type over $K_0$ of the form $\sum_nc_nu^{-\delta_n}$ is closed for $p = 2$ over these bases (Corollary 9.33.54). The next step is the cell 4 question for the members of regime (A) over the bases with one recurring class (Corollary 9.33.41 and Remark 9.20.26), and the bases where regime (A) is undecided: $R = \{0\}$ of infinite depth, $0 \in R$ with $|R| \ge 2$, and sequences without (SEP). In parallel, the chain of results behind Corollary 9.31.7 needs an outside reading.

### Status

- Lemma 9.31.1, Theorem 9.31.2, Corollary 9.31.3, Lemma 9.31.5, Theorem 9.31.6, Corollaries 9.31.7 and 9.31.8 and Example 9.31.9 are results of this project from the round 25 research notes, checked by two referee reports on them. We apply all repairs of the reports. Lemma 9.31.5 has the shorter proof of one report, with no result from outside the handbook. Corollary 9.31.3 cites Lemma 9.23.17, part 2, for degree $0$. Theorem 9.31.2, part 1, makes explicit that only part 2 needs a large level. The proof of Corollary 9.31.8 goes through Section 9.30 and does not use Question 9.20.33 for a general $k$. The chain after Corollary 9.31.7 names Theorem 9.21.9.
- Remarks 9.31.4, 9.31.10 and 9.31.11 are remarks of this project from the same notes, checked by the same reports. Their sentences on computer searches and checks are heuristics.
- Example 9.31.12 comes from one of the referee reports. The round 25 research notes contain a remark that the method gives algebraic maximality for other exponent sequences; the report shows that it is wrong, and Remark 9.31.13 replaces it. A plan in the notes to close the route to (O2) through one approximation type over $K_0$ rests on that remark, and we drop it.
- All proofs rest on Proposition 9.22.7, Lemma 9.22.8 and Sections 9.21 to 9.23. The project's referees checked those results, and they have had no outside reading. One of the referee reports on the round 25 research notes rechecked Proposition 9.23.20, Lemmas 9.23.15, 9.23.16 and 9.23.22, Corollary 9.23.23 and Lemma 9.22.14, and found them correct.
- Corollary 9.31.8, part 1, for $\vartheta^\circ \ne \vartheta$ also rests on Section 9.30.
- Conjecture 9.22.35 is true (Corollary 9.31.3). For $k = \overline{\mathbb{F}}_2$, Question 9.21.28 has the answer yes, Question 9.20.33 the answer no, and Question 3.59.23 the answer yes (Corollaries 9.31.7 and 9.31.8). Questions 9.23.27 and 9.22.36 are open in their literal form.
- Section 9.33 generalizes Example 9.31.12 to every $p$ (Proposition 9.33.30), proves the heuristic part of Remark 9.31.13 for $p = 2$ under (H0), (H2) and (SEP) (Theorem 9.33.36), and sharpens the last two sentences of Remark 9.31.13 (Remark 9.33.44). The results of Section 9.33 come from the round 26 research notes and two referee reports on them.
- Lemma 9.31.1 and Lemma 9.31.5 are in Lean (tamnd/singularity-lean#1012 and #1016). Theorem 9.31.6 and Corollary 9.31.3, except the inclusion in $\varphi(L_\Delta)$, are in Lean (tamnd/singularity-lean#1057, the modules T5TestTwoBlock, T5TestTwoGeneric and T5TestTwoReduction). Corollary 9.31.7 is only stated in Lean. The conclusion of Theorem 9.31.2, part 1, is in Lean for a finite form of the expansion, and the steps of its proof that are about exponents are in Lean. Parts of Remark 9.31.11 are in Lean. The Lean lines give the details.
- Exercises 1 and 2 are in Lean, in `Singularity.T5TestTwoExponents` (tamnd/singularity-lean#1012). Exercise 1 is `lam_pow_three`, `lam_pow_four` and `lam_pow_lt_one_div_fourteen_iff`. Exercise 2 is `infinite_coincidences_one_zero` and `finite_coincidences_one`. None of the other statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section turns the open end of the reduction loop of Section 9.23 into a proof. The step that makes this possible is to expand the final expansion again at a deeper level instead of trying to exclude case (c) at the level where the loop runs. The exact coincidences of points that a fixed element shows are replaced by the finiteness statements of Lemma 9.31.1 and Lemma 9.23.16: one cannot list the coincidences for a general element, but there are finitely many, and the target point is chosen beyond them. The passage to rational functions uses only that the polynomials are dense and that the Artin-Schreier question ignores elements of positive value. The counterexample of Example 9.31.12 is a reminder that algebraic maximality has an inseparable half, which for the Test 2 base is Theorem 9.21.9.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: through Proposition 9.20.23, part 3, in Corollary 9.31.8, and for the fact that the Hahn fields $H_\Delta$ are henselian and maximally complete.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations are separable algebraic, and a $p$-basis of a field is a $p$-basis of each separable algebraic extension, in Example 9.31.12.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: immediate extensions and algebraically maximal fields, through Sections 9.21 and 9.22.
