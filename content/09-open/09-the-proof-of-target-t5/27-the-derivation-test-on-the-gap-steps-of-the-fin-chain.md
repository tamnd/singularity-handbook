---
title: "The derivation test on the gap steps of the FIN chain"
nodes: []
sources: [Ax70, EP, Kap42, Kuh10b, Kuh18, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The derivation test on the gap steps of the FIN chain

Section 9.25 found the Artin-Schreier step over $U^r$ at which the gap of the FIN chain appears (Theorem 9.25.11). The type of this gap step, dependent or independent in the sense of Kuhlmann, is the sign of a number $d'$, and it shows in the Frobenius levels of $t_1$ through an exact affine law. Section 9.25 also gave a test that can prove that a step is dependent: a bounded derivation that grows too fast on the Artin-Schreier constant (Lemma 9.25.15). It gave one such derivation, $d/dt_2$ on $U^r$ (Lemma 9.25.16). Three questions stayed open. Does the type of the gap step depend on the chain that the proof of Theorem 9.25.11 chooses? Can the test be applied on the gap step itself, which lies above $U^r$? And does the type of the gap say anything about M on (O2)?

This section answers the first two questions and reduces the third to two exact statements. The type of a gap step depends only on its base field (Lemma 9.27.1), so the right object is the set of all gap-step bases, and the types of the gap are defined on this set (Definition 9.27.2). In an abstract model with $p = 2$ the same tower carries an independent and a dependent gap step (Example 9.27.4). On (O2) the derivation $d/dt_2$ extends to the whole separable tower and to the $x$-inseparable tower, with the constant $\delta_2$ (Proposition 9.27.5). The test then fires on a step exactly when the best constant of the derivation jumps along the step (Proposition 9.27.8), and the jump is at most $(p - 1)$ times the absolute value of the distance of the step to $L(x^{1/p^\infty})$ (Theorem 9.27.11). This bound is sharp (Example 9.27.12). On a finite piece $N$ of $A(U)$ the best constant is a number $\Lambda(N)$ that a generator of $N$ computes (Proposition 9.27.16), and its comparison with $\Lambda_2 = \operatorname{dist}(t_2, K_0)$ is a property of the Hasse-Taylor expansion of $t_2$ (Lemma 9.27.17 and Corollary 9.27.18). The interval of possible constants is never a point on (O2) (Lemma 9.27.19). The Euler derivations $x_i\,d/dx_i$ are bounded and give a second test, which the $x$-inseparable directions do not blind (Proposition 9.27.20 and Corollary 9.27.21). Last, we look at the field $F'_q = K_0(t_1^q, t_2)$. Its gap is the gap of $F$ (Lemma 9.27.22), a transcendental type of $t_1^q$ over a finite piece of $A(U)$ gives M($F'_q$) (Lemma 9.27.23 and Proposition 9.27.24), and $F'_q$ is never dense in $F$ (Proposition 9.27.28).

The section does not decide the type of the gap on (O2), and it closes no case of (O2). It does not prove M on (O2). The two statements (MS1) and (MS2) that would exclude an independent gap on (O2) are stated as questions (Questions 9.27.26 and 9.27.27).

The tools are the derivation test of Lemma 9.25.15, the bound for $d/dt$ of Lemma 9.4.2, the extension of bounded derivations to the completion of Lemma 9.11.2, the full $p$-degree on (O2) of Corollary 9.12.3, and the pseudo Cauchy sequences of Kaplansky [Kap42]. Kuhlmann's classification [Kuh10b] enters only through Section 9.25.

### Setting

We use the setting and the notation of Section 9.25, and we do not repeat them. In particular $K_0 = k(x)$, $E = K_0(t_1)$, $U = K_0(t_2)$, $N_0 = N(U) = U^h$, $A = A(U)$, $U^r = U^h \cdot K_0^r$, $K^* = (U^r)^{1/p^\infty}$, $I = A \cdot K^*$, $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$, $\delta^* = \operatorname{dist}(t_1, K^*)$, $\kappa_L$ and $\wp(y) = y^p - y$ are as there. A gap at $U$ means $\delta^* < \delta^{ac}$. The *distance* of an Artin-Schreier step $L(\theta)/L$ is $\operatorname{dist}(\theta, L)$ (Lemma 9.25.2), and its type is given by Definition 9.25.3. We use the following results of Section 9.25 by number: Lemmas 9.25.2, 9.25.4, 9.25.9, 9.25.15 and 9.25.16, Propositions 9.25.5, 9.25.6, 9.25.7, 9.25.17 and 9.25.19, Corollaries 9.25.8 and 9.25.13, Theorem 9.25.11 and the steps of its proof, and Examples 9.25.14, 9.25.18 and 9.25.25.

New notation. For a field $L$ put $L^* = L^{1/p^\infty}$. For a field $L$ with $U^r \subseteq L \subseteq U^{sep}$ put $\Delta_l(L) = \operatorname{dist}(t_1, L^{1/p^l}) = p^{-l}\operatorname{dist}(t_1^{p^l}, L)$. Theorem 9.25.11 calls this number $D_l$ for $L = L'$. We also put $\delta_1 = \delta^{ac}$, $\Lambda_2 = \operatorname{dist}(t_2, K_0)$, $\lambda_2 = \operatorname{dist}(t_2, E)$ and $\delta_2 = \operatorname{dist}(t_2, E^{ac})$.

### Part A. The question

The proof of Theorem 9.25.11 chooses an element $a \in I$ close to $t_1$ and a chain of Artin-Schreier steps from $U^r$ to a field that contains $a$. The gap step is the first step at which the distance of $t_1$ to the perfect hull jumps. A priori its type can depend on $a$, on the chain, on the top field of the step and on its generator. We first remove all choices except the base.

A field $L$ is a *gap-step base* if $U^r \subseteq L \subseteq A \cdot U^r$, $[L : U^r] < \infty$, $\operatorname{dist}(t_1, L^*) = \delta^*$, and there is a field $L_+$ with $L \subseteq L_+ \subseteq A \cdot U^r$, $L_+/L$ Galois of degree $p$ and $\operatorname{dist}(t_1, L_+^*) > \delta^*$. We call $(L, L_+)$ a *gap step*, and $L_+$ a *jump extension* of $L$. By Theorem 9.25.11, part 1, the gap step $(L_s, L_{s+1})$ of each chain of that theorem is a gap step in this sense. Conversely, let $(L, L_+)$ be a gap step. Lemma 9.25.9, part 4, gives a chain of Galois steps of degree $p$ from $U^r$ to $L$. Along it the distance $\operatorname{dist}(t_1, \cdot^*)$ lies between $\operatorname{dist}(t_1, K^*) = \delta^*$ and $\operatorname{dist}(t_1, L^*) = \delta^*$. So the chain $U^r \subset \cdots \subset L \subset L_+$ jumps first at its last step, and it is some chain with the properties of Theorem 9.25.11, part 1. It need not be a chain that the proof of that theorem produces, since that proof starts from a specific element $a$.

**Lemma 9.27.1 (the type of a gap step is a function of its base).** Let $F$ be data of T5-R with $\delta^{ac} < \infty$ and a gap at $U$.

1. Let $(L, L_+)$ be a gap step, $L_+ = L(\theta)$ with $\wp(\theta) \in L$, and $d = \operatorname{dist}(\theta, L)$. Then $L_+/L$ is an immediate Artin-Schreier extension of degree $p$, and there is $l_0$ with $\Delta_l(L) = \delta^* + p^{-l}d$ for each $l \ge l_0$.
2. Hence $d = \lim_{l \to \infty} p^l(\Delta_l(L) - \delta^*)$. We write $e(L)$ for this limit. It depends on $L$ alone, not on $L_+$ and not on the generator. So all gap steps with the base $L$ have the same type: independent if $e(L) = 0$, dependent if $e(L) < 0$.
3. If $L \subseteq L'$ are gap-step bases, then $e(L) \le e(L')$. So each gap-step base that contains an independent one is independent, and each gap-step base inside a dependent one is dependent.
4. For the gap step of a chain of Theorem 9.25.11, $d' = e(L')$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it. It does not use [Ax70]. The existence of a gap step comes from Theorem 9.25.11, part 1, which no longer needs [Ax70]: Step 1 of its proof now uses Theorems 9.17.10 and 9.17.12, part 1, which now have proofs without [Ax70]. The proof in this section has not had an outside reading.

Lean: `Singularity.T5DerivationBound.levelLimit`, `Singularity.T5DerivationBound.tendsto_pow_mul_sub`, `Singularity.T5DerivationBound.levelLimit_eq`, `Singularity.T5DerivationBound.eq_of_eventually_eq`, `Singularity.T5DerivationBound.le_of_forall_le` and `Singularity.T5DerivationBound.eq_zero_and_neg_of_le` (parts 2 and 3, as statements about real sequences), tamnd/singularity-lean#925. The rest is not in Lean.

*Proof.* (1) The extension $L_+/L$ is Galois of degree $p$ in characteristic $p$, so it is an Artin-Schreier extension. It lies in $A \cdot U^r$, which is immediate over $U^r$ (Lemma 9.25.9, part 2), and $U^r \subseteq L$, so $L_+/L$ is immediate. Now we repeat Steps 4 and 5 of the proof of Theorem 9.25.11 with $N' = L^*$ and $L_+^*$ in the place of $F_{s+1}$. These steps use only four facts, and each holds here. First, $N' = L \cdot K^*$ is perfect, henselian and finite over $K^*$ (Corollary 9.25.8 and its proof). Second, for $b \in L_+^* \setminus L^*$ the extension $N'(b)/N'$ is Galois of degree $p$ and immediate, since $L_+^* = L_+ \cdot L^*$ and $L_+^* \subseteq I$, which is immediate over $K^*$ (Lemma 9.25.9, part 2, after the Frobenius scaling). Third, $\operatorname{dist}(t_1, N') = \delta^*$. Fourth, some $b \in L_+^*$ has $\nu(t_1 - b) > \delta^*$, because $\operatorname{dist}(t_1, L_+^*) > \delta^*$. Step 4 gives $\operatorname{dist}(b, N') = \kappa_{N'}(b) = \delta^*$ and $\operatorname{dist}(t_1, X) = \operatorname{dist}(b, X)$ for each subfield $X$ of $N'$. Step 5, with $L$ as base and Proposition 9.25.7 over $L^{1/p^l}$, whose splitting hypothesis is Lemma 9.25.9, part 5, gives $\Delta_l(L) = \delta^* + p^{-l}d$ for each $l \ge l_0$, where $b \in L^{1/p^{l_0}}(\theta)$.

(2) The left side of part 1 does not contain $L_+$. The type of $L_+/L$ is the sign of $d$ (Definition 9.25.3), and $d$ does not depend on the generator (Lemma 9.25.2, part 3).

(3) $L^{1/q} \subseteq L'^{1/q}$, so $\Delta_l(L) \le \Delta_l(L')$ for each $l$. Subtract $\delta^*$, multiply by $p^l$, and let $l \to \infty$. Since $e \le 0$ (Lemma 9.25.2, part 2), $e(L) = 0$ forces $e(L') = 0$, and $e(L') < 0$ forces $e(L) < 0$.

(4) This is part 1 for $(L_s, L_{s+1})$, or Theorem 9.25.11, part 2. $\square$

So the choices of the top field $L_+$ and of the generator play no role. What can still depend on the chain is the base. This gives a definition that uses no chain.

**Definition 9.27.2 (the types of the gap).** Let $F$ be data of T5-R with $\delta^{ac} < \infty$ and a gap at $U$. Let $\mathcal{B}(F)$ be the set of gap-step bases. It is nonempty by Theorem 9.25.11, part 1. The gap at $U$ is

1. *of independent type* if $e(L) = 0$ for some $L \in \mathcal{B}(F)$;
2. *of dependent type* if $e(L) < 0$ for each $L \in \mathcal{B}(F)$;
3. *uniformly independent* if $e(L) = 0$ for each $L \in \mathcal{B}(F)$;
4. *mixed* if it is of independent type and not uniformly independent.

By Lemma 9.27.1, part 4, and the converse before it, the gap is of independent type if and only if some chain with the properties of Theorem 9.25.11, part 1, has an independent gap step, and it is of dependent type if and only if each such chain has a dependent gap step.

Status: a definition of this project. It comes from the round 20 research notes, and the referee report on them checked it, after a repair, which we apply: the definition states that $\mathcal{B}(F)$ is nonempty, so that no type holds vacuously.

This statement is not in Lean.

The types can be tested without a chain.

**Proposition 9.27.3 (a test that uses no chain).** Let $F$ be data of T5-R with $\delta^{ac} < \infty$ and a gap at $U$.

1. The gap is of independent type if and only if there are a finite extension $L$ of $U^r$ inside $A \cdot U^r$ and a power $q$ of $p$ with $\operatorname{dist}(t_1, L^*) = \delta^* = \operatorname{dist}(t_1, L^{1/q})$, that is, with $\operatorname{dist}(t_1, L^*) = \delta^*$ and $\operatorname{dist}(t_1^q, L) = q\delta^*$.
2. If $\operatorname{dist}(t_1^q, U) = q\delta^*$ for some power $q$ of $p$, then the gap is uniformly independent. If $U^r \in \mathcal{B}(F)$, the converse holds.
3. The gap is of dependent type if and only if $\operatorname{dist}(t_1^q, L) < q\delta^*$ for each finite extension $L$ of $U^r$ inside $A \cdot U^r$ with $\operatorname{dist}(t_1, L^*) = \delta^*$ and each power $q$ of $p$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it. Parts 1 and 3 use Step 1 of the proof of Theorem 9.25.11, and part 2 uses Step 6 of that proof. It no longer needs [Ax70]: that Step 1 now uses Theorems 9.17.10 and 9.17.12, part 1, which now have proofs without [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) If $e(L) = 0$ for some $L \in \mathcal{B}(F)$, then $\Delta_l(L) = \delta^*$ for $l \ge l_0$ by Lemma 9.27.1, part 1. Conversely, let $L$ and $q = p^l$ be as stated. By Step 1 of the proof of Theorem 9.25.11 there is $a \in I$ with $\nu(t_1 - a) > \delta^*$. The field $L^* = L \cdot K^*$ is perfect, and it lies in $I$, since $I$ is the perfect hull of $A \cdot U^r$ (Step 0). Its absolute Galois group is an open subgroup of that of $K^*$, which is a pro-$p$ group (Step 2). So the normal closure of $L^*(a)/L^*$ has a $p$-group as its Galois group, and the argument of Lemma 9.25.9, part 4, gives a chain $L^* = F_0 \subset F_1 \subset \cdots \subset F_n = L^*(a) \subseteq I$ of Galois steps of degree $p$. Let $s$ be least with $\operatorname{dist}(t_1, F_{s+1}) > \delta^*$, and put $L_i = F_i \cap U^{sep}$. As in Step 3 of that proof, $L_i \subseteq A \cdot U^r$, $L_{i+1}/L_i$ is Galois of degree $p$, and $L_i^* = F_i$. Also $L_0 = L$, since an element of $L^* \cap U^{sep}$ is separable and purely inseparable over $L$. So $(L_s, L_{s+1})$ is a gap step with $L \subseteq L_s$. Now $\Delta_l(L_s) \ge \Delta_l(L) = \delta^*$, each $\Delta_{l'}(L_s)$ is at most $\operatorname{dist}(t_1, L_s^*) = \delta^*$, and $\Delta_{l'}(L_s)$ is nondecreasing in $l'$. So $\Delta_{l'}(L_s) = \delta^*$ for each $l' \ge l$, and Lemma 9.27.1, part 1, gives $e(L_s) = 0$.

(2) Step 6 of the proof of Theorem 9.25.11 (Lemma 9.18.6 with $K' = U^h$, and density) gives $\operatorname{dist}(t_1^q, U^r) = \operatorname{dist}(t_1^q, U)$, so $\Delta_l(U^r) = \delta^*$. Each $L \in \mathcal{B}(F)$ contains $U^r$, so $\Delta_l(L) \ge \delta^*$. As in part 1 this gives $\Delta_{l'}(L) = \delta^*$ for $l' \ge l$, and $e(L) = 0$. If $U^r \in \mathcal{B}(F)$ and $e(U^r) = 0$, then Lemma 9.27.1, part 1, gives $\operatorname{dist}(t_1^q, U) = \operatorname{dist}(t_1^q, U^r) = q\delta^*$ for each large $q$.

(3) This is the negation of part 1. $\square$

The condition $\operatorname{dist}(t_1, L^*) = \delta^*$ in part 1 is needed. Each field $L$ above the jump has $\operatorname{dist}(t_1^q, L) \ge q\delta^*$ with strict inequality for large $q$, so the condition $\operatorname{dist}(t_1^q, L) \ge q\delta^*$ alone says nothing.

Is the type of the gap independent of the base? The next example shows that the formal structure of Theorem 9.25.11 does not force this. It uses the elements of $F_*$ for $p = 2$ (Section 9.8). The field $F_*$ is in cell 3, so it is not in (O2). Its own gap on side 1 (Example 9.25.14) has the single step $E^r \subset E^r(\vartheta')$, and it gives no mixing. The configuration below is built from elements of $F_*$, but it is not the gap of any datum of T5-R.

Data. Let $p = 2$, let $k = k_*$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $H = k((u^{\Gamma_0}))$, $K_0 = k(u_1, u_2)$, and let $\vartheta'$, $t_1 = \vartheta'^2 + \vartheta'$, $z$, $z_N$ and $c'_N$ be the elements of Section 9.8. Put $E = K_0(t_1)$ and $B = K_0(\vartheta')$, so $E \subseteq B$. Put $\omega = u_1^{-2}z$, $\omega_N = u_1^{-2}z_N \in K_0$, $\zeta = \omega^2 + \omega$ and $t = \vartheta' + \omega$. The element $\omega$ is the element $w$ of Example 9.25.25. We take henselizations inside $H$, which is maximally complete and so henselian. Each field between $K_0$ and $H$ has the value group $\Gamma_0$ and the residue field $k$, so it is immediate over $K_0$. Put $L = h(E(\zeta))$ and $M = L(\vartheta', \omega)$.

We use three facts. (i) $\nu(\omega - \omega_N) = s_{N+1} - 1$ increases to $0$, and $(\omega_N)$ is a pCs in $B$ of transcendental type over $B$ with the limit $\omega$ (the proof of Example 9.25.25), hence also over $h(B)$ (Lemma 3.58.5, part 3). (ii) $\nu(\vartheta' - e) < -1$ for each $e \in E^h$ (Example 9.25.14), and $\nu(\vartheta' - c'_N) = s_{N+1} - 2$ increases to $-1$, with $c'_N \in K_0$ (Lemma 9.8.14, part 4). (iii) For a field $K_1 \subseteq H$, the henselization $h(K_1) \subseteq H$ lies in the completion of $K_1$, since the rank is one, and it lies in each henselian field $K_2$ with $K_1 \subseteq K_2 \subseteq H$.

**Example 9.27.4 (an abstract mixed configuration).** In this situation:

1. $\vartheta' \notin L(\omega) = h(E(\omega))$, and $\nu(\vartheta' - c) < -1$ for each $c \in L(\omega)$. So $\operatorname{dist}(\vartheta', L(\omega)) = \operatorname{dist}(\vartheta', L) = -1$, not attained.
2. $\omega \notin L(\vartheta') = h(B(\zeta))$, and $\operatorname{dist}(\omega, L(\vartheta')) = \operatorname{dist}(\omega, L) = 0$.
3. $M/L$ is Galois with the group $(\mathbb{Z}/2)^2$, and it is immediate. Its quadratic subextensions are $L(\vartheta')$, $L(\omega)$ and $L(t)$, with $t^2 + t = t_1 + \zeta$. The distances are $\operatorname{dist}(\vartheta', L) = -1$, $\operatorname{dist}(\omega, L) = 0$, $\operatorname{dist}(t, L) = -1$, $\operatorname{dist}(\omega, L(\vartheta')) = 0$, $\operatorname{dist}(\vartheta', L(\omega)) = -1$ and $\operatorname{dist}(\omega, L(t)) = 0$. So $L(\omega)/L$, $M/L(\vartheta')$ and $M/L(t)$ are independent, and $L(\vartheta')/L$, $L(t)/L$ and $M/L(\omega)$ are dependent.
4. Let $X^* = X^{1/2^\infty}$ inside $\mathbb{M}$. Then $\operatorname{dist}(t, L^*) = \operatorname{dist}(t, L(\vartheta')^*) = \operatorname{dist}(t, L(\omega)^*) = 0$, and $t \in L(t)$. Put $\delta^* = 0$.
5. Each of the three chains $L \subset L_1 \subset M$ has a first jump of $\operatorname{dist}(t, \cdot^*)$ above $\delta^*$. The chain through $L_1 = L(\vartheta')$ has the gap step $L(\vartheta') \subset M$, generated by $\omega$, with $d' = 0$: it is independent. The chain through $L_1 = L(\omega)$ has the gap step $L(\omega) \subset M$, generated by $\vartheta'$, with $d' = -1$: it is dependent. The chain through $L_1 = L(t)$ has the gap step $L \subset L(t)$, with $d' = -1$: it is dependent. In each case the affine law of Theorem 9.25.11, part 2, holds from $l = 0$: $\operatorname{dist}(t, X^{1/2^l}) = \delta^* + 2^{-l}d'$ for the base $X$ of the gap step.
6. So the type of the gap step of a chain is not determined by $(L, M, t)$. In the sense of Definition 9.27.2, with $t$ in the role of $t_1$, the configuration is mixed. The bases $L$ and $L(\omega)$ have $e = -1$, the base $L(\vartheta')$ has $e = 0$, and the inequality $e(L) \le e(L(\vartheta'))$ of Lemma 9.27.1, part 3, is strict.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it, after a repair, which we apply: the framing before the example says that $F_*$ is in cell 3, that its own gap on side 1 gives no mixing, and that the configuration is not the gap of a datum of T5-R. The cited input is Lemmas 3.58.3, 3.58.5 and 9.8.14, Examples 9.25.14 and 9.25.25, and Proposition 9.25.5, which is the statement after [Kuh10b, Proposition 4.2] in rank one. It does not use [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) First, $L(\omega) = h(E(\omega))$. The field $L(\omega)$ is algebraic over $L$, hence henselian. It lies in $H$ and contains $E(\omega)$, so it contains $h(E(\omega))$ by fact (iii). And $h(E(\omega))$ contains $\zeta \in E(\omega)$, hence $L = h(E(\zeta))$, and $\omega$. Let $c \in E(\omega)$, $c = f(\omega)/g(\omega)$ with $f, g \in E[X]$ and $g \ne 0$. The polynomial $P = \vartheta' g - f \in B[X]$ is not zero, since otherwise $\vartheta' = f_i/g_i \in E$ for a coefficient $g_i \ne 0$, against fact (ii). By fact (i) and Lemma 3.58.3, part 3, over the base $B$, the values $\nu(P(\omega))$ and $\nu(g(\omega))$ are the final values of $\nu(P(\omega_N))$ and $\nu(g(\omega_N))$. So for large $N$ we have $g(\omega_N) \ne 0$, the element $e_N = f(\omega_N)/g(\omega_N)$ lies in $E$, since $\omega_N \in K_0$, and $\nu(\vartheta' - c) = \nu(P(\omega)) - \nu(g(\omega)) = \nu(\vartheta' - e_N) < -1$ by fact (ii). Now let $b \in h(E(\omega))$, and suppose that $\nu(\vartheta' - b) \ge -1$. This includes the case $b = \vartheta'$. By fact (iii) there is $c \in E(\omega)$ with $\nu(b - c) > -1$. Then $\nu(\vartheta' - c) \ge -1$, which is false. So $\vartheta' \notin L(\omega)$, and $\nu(\vartheta' - b) < -1$ for each $b \in L(\omega)$. The values $\nu(\vartheta' - c'_N)$ with $c'_N \in K_0 \subseteq L$ increase to $-1$, so both distances are $-1$, not attained.

(2) As in part 1, $L(\vartheta') = h(B(\zeta))$, since $B(\zeta) = K_0(\vartheta', \zeta) \supseteq E(\zeta)$. The element $\omega$ is transcendental over $B$ (Lemma 3.58.3, part 3), so $[B(\omega) : B(\zeta)] = 2$, and $B(\omega)/B(\zeta)$ is Galois with the automorphism $\sigma : \omega \mapsto \omega + 1$. Since $\nu(\omega - \omega_N) < 0$, we have $\nu(\omega + 1 - \omega_N) = \nu(\omega - \omega_N)$, so $\omega + 1$ is also a limit of $(\omega_N)$ in $H$. Lemma 3.58.3, part 3, for both limits gives $\nu(P(\omega + 1)) = \nu(P(\omega))$ for each $P \in B[X]$. So $\sigma$ keeps the valuation, the decomposition group of $B(\omega)/B(\zeta)$ is the whole group, and $[h(B(\omega)) : h(B(\zeta))] = 2$. Hence $\omega \notin h(B(\zeta)) = L(\vartheta')$. The elements $\omega_N \in K_0 \subseteq L$ give $\operatorname{dist}(\omega, L) \ge 0$. Lemma 9.25.2, part 2, for the Artin-Schreier extension $L(\vartheta')(\omega)/L(\vartheta')$ gives $\operatorname{dist}(\omega, L(\vartheta')) \le 0$. Since $L \subseteq L(\vartheta')$, both distances are $0$.

(3) $\omega \notin L(\vartheta') \supseteq L$ gives $[L(\omega) : L] = 2$, and $\vartheta' \notin L(\omega)$ gives $[M : L(\omega)] = 2$. Both generators are Artin-Schreier generators over $L$, since $\vartheta'^2 + \vartheta' = t_1 \in L$ and $\omega^2 + \omega = \zeta \in L$. So $M/L$ is Galois with the group $(\mathbb{Z}/2)^2$, and its third quadratic subfield is $L(t)$ with $t^2 + t = t_1 + \zeta$. Since $M \subseteq H$, the extension $M/L$ is immediate. The distances of $\vartheta'$ and $\omega$ are parts 1 and 2. For $\operatorname{dist}(t, L)$: the elements $c'_N + \omega_N \in K_0$ give $\nu(t - c'_N - \omega_N) = s_{N+1} - 2$, so $\operatorname{dist}(t, L) \ge -1$. Let $c \in L$, and choose $N$ with $\nu(\omega - \omega_N) > -1$. Then $c - \omega_N \in L \subseteq L(\omega)$, so $\nu(\vartheta' - (c - \omega_N)) < -1$ by part 1, and $\nu(t - c) = \nu(\vartheta' - (c - \omega_N))< -1$. So $\operatorname{dist}(t, L) = -1$. For $\operatorname{dist}(\omega, L(t))$: it is at least $\operatorname{dist}(\omega, L) = 0$, and at most $0$ by Lemma 9.25.2, part 2, since $\omega \notin L(t)$. The types follow from Definition 9.25.3. All the steps are immediate, so the distances are not attained (Lemma 9.25.2, part 4).

(4) Let $X$ be one of $L$, $L(\vartheta')$ and $L(\omega)$. Then $X^*$ is perfect and henselian of rank one with the residue field $k$, and $M^* = M \cdot X^*$ has the same value group and residue field as $X^*$, so $M^*/X^*$ is immediate. The element $t$ is separable over $X$ and not in $X$, so $t \notin X^*$. If $X = L(\vartheta')$, then $t \equiv \omega$ modulo $X$, and if $X = L(\omega)$, then $t \equiv \vartheta'$ modulo $X$. In each case $X^*(t)/X^*$ is an immediate Artin-Schreier extension of degree $2$ of a perfect base. So it is independent (Proposition 9.25.5), and $\operatorname{dist}(t, X^*) = 0$. Last, $t \in L(t) \subseteq M$, so $\operatorname{dist}(t, L(t)^*) = \operatorname{dist}(t, M^*) = \infty$.

(5) By part 4 the first jump above $\delta^* = 0$ is at $L(t)$ in the chain through $L(t)$, and at $M$ in the two other chains. The distances are those of part 3. For the affine law, let $X$ be the base of the gap step and $y$ its generator ($t$, $\omega$ or $\vartheta'$), with $y \equiv t$ modulo $X$. By Lemma 9.25.4, part 2, $\operatorname{dist}(t, X^{1/2^l}) = \operatorname{dist}(y, X^{1/2^l}) = 2^{-l}\operatorname{dist}(y, X)$, which is $-2^{-l}$, $0$ and $-2^{-l}$ in the three cases.

(6) This follows from part 5. For the base $L$ the only quadratic subextension of $M$ with a jump is $L(t)$. For $L(\vartheta')$ and $L(\omega)$ the jump extension is $M$. $\square$

*Remarks on Example 9.27.4.*

1. The model is not a T5 gap. Its base $L$ has transcendence degree $2$ over $K_0$, while $U^r$ is algebraic over $U$, which has transcendence degree $1$ over $K_0$. Also $t$ lies in $M$, while $t_1$ is transcendental over $A \cdot U^r$. The second difference does no harm. In Theorem 9.25.11 the element $t_1$ enters only through the distances $\operatorname{dist}(t_1, X)$ for subfields $X$ of $N' = L_s^*$, and there it can be replaced by an element $b$ of the jump extension (Step 4). Here $t$ plays the role of $b$. We can also replace $t$ by $t + \epsilon$, with $\epsilon \in \mathbb{M}$ transcendental over $M^*$ and $\nu(\epsilon) = 1$. Each distance of parts 4 and 5 that is at most $0$ does not change, and the distances to $L(t)^*$ and $M^*$ become at least $1$, so the jumps stay where they are. The first difference is real. We know no model with a base of transcendence degree $1$ over $K_0$.
2. For $p = 2$ the splitting hypothesis of Propositions 9.25.6 and 9.25.7 is empty. The passage to the tame level, $L \cdot K_0^r$ in the place of $L$, does not change a distance, by Lemma 9.18.6, part 1.
3. The configuration is the one of Proposition 9.25.24 and Example 9.25.25, over the larger base $L$. The element $t = \vartheta' + \omega$ is the element $\vartheta' + w$ of Example 9.25.25, and $M = h(K_0(\vartheta', \omega)) = h(K_0(\vartheta', z))$ contains $F_*$. Part 3 says that over $L$ the step generated by $\vartheta'$ is dependent over $L(\omega)$, and the step generated by $\omega$ is independent over $L(\vartheta')$.

So the base cannot be removed in general. The object that has an intrinsic meaning is the function $e$ on $\mathcal{B}(F)$. For a datum of T5-R, and in particular on (O2), it is open whether $e$ takes both signs on $\mathcal{B}(F)$.

### Part B. Continuous derivations and the constant

The derivation test of Lemma 9.25.15 needs a derivation on the base of the step and a constant for it. We measure the constant as follows. For a field $L$ and a derivation $D$ of $L$ put
$$C_D(L) = \sup\{\nu(y) - \nu(Dy) : y \in L, Dy \ne 0\},$$
with $C_D(L) = -\infty$ if $D = 0$. Then $D$ is bounded with the constant $C$ in the sense of Lemma 9.11.2, part 1, if and only if $C_D(L) \le C$, and then $\nu(Dy) \ge \nu(y) - C_D(L)$ for each $y \in L$. We call $C_D(L)$ the *best constant* of $D$ on $L$. If $D$ extends a derivation $D'$ of a subfield $L'$, then $C_{D'}(L') \le C_D(L)$.

Lemma 9.25.16 gives $d/dt_2$ on $U^r$ with the constant $\Lambda_2$, but its proof does not pass through an immediate algebraic extension of $U^r$, and the gap step lies above $U^r$. On (O2) we can bring the bound down from $\hat F$ instead. Put
$$W = F^h \cdot K_0^r, \qquad W_X = W(x^{1/p^\infty}) = \bigcup_l W(x_1^{1/p^l}, \dots, x_m^{1/p^l}).$$

**Proposition 9.27.5 ($d/dt_2$ on $W$ and on $W_X$).** Let $F$ lie in (O2). By Corollary 9.12.3, part 1, the derivation $\partial_2 = d/dt_2$ of $F$, zero on $k(x, t_1)$, is bounded with the constant $\delta_2 < \infty$.

1. $\partial_2$ extends to a derivation $D_2$ of $W_X$ with $D_2(x_i^{1/n}) = 0$ for each $n \ge 1$, and $\nu(D_2y) \ge \nu(y) - \delta_2$ for each $y \in W_X$. So $C_{D_2}(L) \le \delta_2$ for each field $L \subseteq W_X$ that $D_2$ maps into itself.
2. $D_2$ is the only derivation of $W$ that extends $\partial_2$, and it is the only derivation of $W_X$ that extends $\partial_2$. For $l \ge 1$ the extension to $W(x^{1/p^l})$ is not unique. It is unique only under the normalization $D(x_i^{1/p^l}) = 0$.
3. On each separable algebraic extension $L$ of $U$ inside $W$, $D_2$ maps $L$ into $L$, and it is the only derivation of $L$ that extends $d/dt_2$ on $U$. On $U^r$ it is the derivation of Lemma 9.25.16. So the bound of part 1 holds on $A \cdot U^r$, on each finite extension of $U^r$ inside $A \cdot U^r$, on each gap-step base, on both fields of each gap step, on these fields with $x^{1/p^l}$ adjoined, and on $W$, which contains $t_1$. Also $D_2(t_1) = 0$.
4. $D_2$ does not extend to $W(t_2^{1/p})$.
5. For $q = p^l$ the map $D^{(q)}(y) = (D_2(y^q))^{1/q}$ is a derivation of $W_X^{1/q}$ with $D^{(q)}(t_2^{1/q}) = 1$ and $\nu(D^{(q)}y) \ge \nu(y) - \delta_2/q$. For $l \ge 1$ it vanishes on $W_X$, so it is not an extension of $D_2$. It is the Frobenius transport of $D_2$, and its test over $L^{1/q}$ is the test of $D_2$ over $L$ with all values divided by $q$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it, after repairs, which we apply: the proof shows that the restriction to $F^h$ maps $F^h$ into $F^h$; part 2 states where the extension is unique; part 4 states that there is no extension to the $t_2$-inseparable steps; and part 5 says that $D^{(q)}$ is a Frobenius transport and not an extension. The input is Corollary 9.12.3, part 1, alone. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.11.2, part 2, $\partial_2$ extends to a derivation $D$ of $\hat F$ with the same constant. The rank is one, so $F^h \subseteq \hat F$. The restriction of $D$ to $F^h$ maps $F^h$ into $F^h$: for $y \in F^h$ with the minimal polynomial $P$ over $F$, applying $D$ to $P(y) = 0$ gives $P^D(y) + P'(y)Dy = 0$, where $P^D$ is $P$ with $D$ applied to the coefficients. Since $F^h/F$ is separable, $P'(y) \ne 0$, and $Dy = -P^D(y)/P'(y) \in F^h$. So $D$ is a derivation of $F^h$ with $\nu(Dy) \ge \nu(y) - \delta_2$.

Let $n$ be prime to $p$, and let $W_n = F^h(x^{1/n})$. The polynomials $X^n - x_i$ are separable, so $D$ extends uniquely to $W_n$, and differentiation of $(x_i^{1/n})^n = x_i$ gives $D(x_i^{1/n}) = 0$. The field $F^h$ has the value group $\Gamma = \bigoplus_i \mathbb{Z}\nu(x_i)$. The monomials $x^{\alpha/n}$ with $0 \le \alpha_i < n$ have values in pairwise distinct cosets of $\Gamma$. So for $y_\alpha \in F^h$ the value of $\sum_\alpha y_\alpha x^{\alpha/n}$ is the least value of its terms. In particular these monomials are linearly independent over $F^h$, and they span $W_n$, so they form a basis with this property, a *valuation basis*. For $y = \sum_\alpha y_\alpha x^{\alpha/n}$ we get $Dy = \sum_\alpha D(y_\alpha)x^{\alpha/n}$, and
$$\nu(Dy) = \min_\alpha(\nu(D(y_\alpha)) + \nu(x^{\alpha/n})) \ge \min_\alpha(\nu(y_\alpha) + \nu(x^{\alpha/n})) - \delta_2 = \nu(y) - \delta_2.$$
By Lemma 9.25.9, part 2, $W$ is the union of the fields $W_n$, so $D$ extends to $W$ with the same bound.

The field $W$ has the value group $\mathbb{Z}_{(p)}\Gamma$ (Lemma 9.25.9, part 2). The monomials $x^{\alpha/p^l}$ with $0 \le \alpha_i < p^l$ have the values $p^{-l}\sum_i\alpha_i\nu(x_i)$, and these lie in pairwise distinct cosets of $\mathbb{Z}_{(p)}\Gamma$. As before, they form a valuation basis of $W(x^{1/p^l})$ over $W$, and $[W(x^{1/p^l}) : W] = p^{lm}$. So $W(x^{1/p^l}) = W[X_1, \dots, X_m]/(X_i^{p^l} - x_i)$. Define $D$ on $W[X]$ by applying $D$ to the coefficients and by $D(X_i) = 0$. It maps $X_i^{p^l} - x_i$ to $-D(x_i) = 0$, so it maps the ideal into itself and gives a derivation of $W(x^{1/p^l})$. The computation with the valuation basis gives the bound. The extensions for different $l$ agree, so they give $D_2$ on $W_X$.

(2) $W$ is separable algebraic over $F$, so the extension of $\partial_2$ to $W$ is unique. In $W_X$ each $x_i^{1/p^l}$ is the $p$-th power $(x_i^{1/p^{l+1}})^p$, so each derivation of $W_X$ kills it. Since $W_X$ is generated over $W$ by these elements, a derivation of $W_X$ is fixed by its restriction to $W$. At a finite level $W(x^{1/p^l})$ with $l \ge 1$, the derivative of $X^{p^l} - x_i$ vanishes, and the construction of part 1 works with each value of $D(X_i)$ in $W(x^{1/p^l})$. So there the extension is not unique.

(3) The field $U = k(x, t_2)$ lies in $F$, and $\partial_2$ restricts to $d/dt_2$ on $U$. A derivation of a field extends uniquely to a separable algebraic extension, and the formula $Dy = -P^D(y)/P'(y)$ of part 1, with $P$ the minimal polynomial of $y$ over $U$, shows that the values lie in $L$. The field $U^r$ is separable algebraic over $U$, and so is $A \cdot U^r$ (Lemma 9.25.9, part 1). Both lie in $W$, since $A \subseteq F^h$ and $U^h \subseteq F^h$. Each gap-step field lies in $A \cdot U^r$, and $x^{1/p^l}$ gives fields inside $W_X$. Last, $\partial_2(t_1) = 0$ by definition.

(4) If $D$ were a derivation of $W(t_2^{1/p})$ that extends $D_2$, then $D_2(t_2) = D((t_2^{1/p})^p) = 0$. But $D_2(t_2) = 1$.

(5) The Frobenius map $y \mapsto y^q$ is an isomorphism $W_X^{1/q} \to W_X$ that multiplies values by $q$. So $D^{(q)}$ is a derivation, and $\nu(D^{(q)}y) = q^{-1}\nu(D_2(y^q)) \ge q^{-1}(q\nu(y) - \delta_2)$. For $y \in W_X$ and $l \ge 1$, $y^q$ is a $p$-th power in $W_X$, so $D_2(y^q) = 0$. The last sentence holds because the Frobenius map carries the field $L^{1/q}$, the derivation $D^{(q)}$ and its constant to $L$, $D_2$ and $q$ times the constant. $\square$

So the bound holds on the whole separable tower and on the whole $x$-inseparable tower, but not on the Frobenius levels $L^{1/p^l}$ and on the perfect hulls $L^*$, where the gap is defined. The derivation in the other direction gives nothing on the steps that we need.

**Lemma 9.27.6 ($d/dt_1$ vanishes on $A \cdot U^r$).** Let $F$ lie in (O2), and let $D_1$ be the extension of $\partial_1 = d/dt_1$ to $W$, made as in Proposition 9.27.5 from the bound of Corollary 9.12.3, part 1. Then $D_1$ vanishes on $A \cdot U^r$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it. It is the form at the level of the bases of Proposition 9.16.10, part 1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* $D_1$ vanishes on $U = k(x, t_2)$, and $A \cdot U^r$ is separable algebraic over $U$ (Lemma 9.25.9, part 1). The zero derivation of $U$ extends uniquely to a separable algebraic extension, and the zero derivation is such an extension. $\square$

So among the derivations dual to the $p$-basis $(x, t_1, t_2)$ of $\hat F$, only $D_2$ and the derivations in the $x$-directions can say something about an Artin-Schreier step inside $A \cdot U^r$. We come back to the $x$-directions in Part F, after Question 9.27.15. From now on $C(L) = C_{D_2}(L)$.

**Proposition 9.27.7 (the constants of $D_2$).** Let $F$ lie in (O2).

1. $\Lambda_2 = \operatorname{dist}(t_2, K_0) = \operatorname{dist}(t_2, K_0^{ac})$, and $C(U) = C(U^r) = \Lambda_2$.
2. For each chain $U^r = L_0 \subset L_1 \subset \cdots \subset L_n \subseteq A \cdot U^r$, we have $\Lambda_2 = C(L_0) \le C(L_1) \le \cdots \le C(L_n) \le C(A \cdot U^r) \le \delta_2$.
3. Let $L$ be a separable algebraic extension of $U$ inside $W$. Then $(x, t_2)$ is a $p$-basis of $L$, $L = \bigoplus_{j < p} L^p(x)t_2^j$, and the kernel of $D_2$ on $L$ is $L^p(x)$. Also $C(L) \ge \operatorname{dist}(t_2, L^p(x))$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\Lambda_2 \le \delta_2 < \infty$, since $K_0 \subseteq E^{ac}$. The element $t_2 \in \hat F$ is transcendental over $K_0$ with a finite distance, so Proposition 9.8.6 gives $\operatorname{dist}(t_2, K_0^{ac}) = \operatorname{dist}(t_2, K_0)$. For $c \in K_0$ the element $y = t_2 - c \in U$ has $D_2y = 1$, so $C(U) \ge \sup_c\nu(t_2 - c) = \Lambda_2$. Lemma 9.25.16 gives $C(U^r) \le \Lambda_2$, and $C(U) \le C(U^r)$.

(2) The best constants increase along extensions, and Proposition 9.27.5, part 1, bounds them by $\delta_2$.

(3) $U = k(x, t_2)$ has the $p$-basis $(x, t_2)$, since $k$ is perfect. A finite separable extension keeps a $p$-basis (Lemma 9.8.18), and $L$ is the union of its finite subextensions. So the monomials $x^\alpha t_2^j$ with $\alpha_i, j < p$ form a basis of $L$ over $L^p$, and $L = \bigoplus_{j < p} L^p(x)t_2^j$. The derivation $D_2$ kills $L^p$ and $x$, and $D_2(t_2) = 1$. So $D_2(\sum_j y_jt_2^j) = \sum_j jy_jt_2^{j-1}$ for $y_j \in L^p(x)$, and this is $0$ only if $y_j = 0$ for $1 \le j < p$. For $c \in L^p(x)$ the element $t_2 - c$ has $D_2(t_2 - c) = 1$, which gives the last claim. $\square$

### Part C. The jump bound and its sharpness

With a constant $C$ valid on the base, Lemma 9.25.15 applies to an Artin-Schreier constant $a$ when $D$ grows too fast on $a$. The next result says when this happens for some generator: exactly when the best constant jumps along the step.

**Proposition 9.27.8 (the test fires exactly at a jump).** Let $L$ be a henselian valued field of rank one with the residue field $k$, in which each polynomial of degree less than $p$ splits into linear factors. Let $L(\theta)/L$ be an Artin-Schreier extension of degree $p$ with $\wp(\theta) = a \in L$, and for $c \in L$ put $a_c = a - \wp(c)$. Let $D$ be a derivation of $L(\theta)$ with $D(L) \subseteq L$, and assume that $C_0 = C_D(L)$ and $C_1 = C_D(L(\theta))$ are finite. Put
$$T = \sup\{\nu(\theta - c) - \nu(D(\theta - c)) : c \in L, D(\theta - c) \ne 0\}.$$

1. $D(a_c) = -D(\theta - c)$ and $\nu(a_c) = p\nu(\theta - c) < 0$ for each $c \in L$.
2. $C_1 = \max(C_0, T)$.
3. Let $C \ge C_0$. Lemma 9.25.15, with the constant $a_c$ and $\beta = -C$, applies if and only if $\nu(\theta - c) - \nu(D(\theta - c)) > C$. So it applies for some $c$ with $C = C_0$ if and only if $T > C_0$, that is, if and only if $C_1 > C_0$. With $C \ge C_1$ it applies for no $c$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it. In the setting of T5-R the hypotheses on $L$ hold for each $L$ finite over $U^r$ inside $U^{sep}$ (Lemma 9.25.9, part 5), and $D_2$ maps such $L$ into $L$ (Proposition 9.27.5, part 3). The proof in this section has not had an outside reading.

Lean: `Singularity.T5DerivationBound.derivation_sub_pow_add_eq` (part 1, the identity $D(a_c) = -D(\theta - c)$), and `Singularity.T5DerivationBound.forall_valuation_derivation_le_iff`, `Singularity.T5DerivationBound.valuation_derivation_le_max`, `Singularity.T5DerivationBound.valuation_derivation_mul_le`, `Singularity.T5DerivationBound.valuation_derivation_multiset_prod_le`, `Singularity.T5DerivationBound.aeval_eq_prod_of_splits` and `Singularity.T5DerivationBound.valuation_derivation_aeval_le_of_splits` (part 2), tamnd/singularity-lean#925. The rest is not in Lean.

*Proof.* (1) $a_c = (\theta - c)^p - (\theta - c)$, and $D$ kills $p$-th powers. The values are Lemma 9.25.2, part 1.

(2) $C_1 \ge C_0$, and $C_1 \ge T$ since $\theta - c \in L(\theta)$. Conversely, let $y \in L(\theta)$ with $y \ne 0$ and $Dy \ne 0$. Write $y = g(\theta)$ with $g \in L[X]$ of degree less than $p$. By the splitting hypothesis, $g = \lambda\prod_i(X - r_i)$ with $\lambda, r_i \in L$. So
$$Dy/y = D\lambda/\lambda + \sum_i D(\theta - r_i)/(\theta - r_i),$$
and, leaving out the terms with a zero numerator,
$$\nu(Dy) - \nu(y) \ge \min(\nu(D\lambda) - \nu(\lambda), \min_i(\nu(D(\theta - r_i)) - \nu(\theta - r_i))) \ge \min(-C_0, -T).$$
So $\nu(y) - \nu(Dy) \le \max(C_0, T)$.

(3) By part 1 the hypothesis $\nu(Da_c) < \nu(a_c)/p + \beta$ of Lemma 9.25.15 reads $\nu(D(\theta - c)) < \nu(\theta - c) - C$. The rest follows from part 2. $\square$

**Remark 9.27.9 (the normalization of the generator).** The test is not a property of one Artin-Schreier constant. Let $L$ be finite over $U^r$ inside $A \cdot U^r$, and write $a = \sum_{j < p} a_jt_2^j$ with $a_j \in L^p(x)$ (Proposition 9.27.7, part 3). For $c = -\sum_{j \ge 1} a_jt_2^j$ we get $a + c = a_0$ and $a_c = a - c^p + c = a_0 - c^p \in L^p(x)$. So $D_2(a_c) = 0$ and $D_2(\theta - c) = 0$. Each Artin-Schreier step over $L$ has a generator $\theta - c$ that is a constant for $D_2$, and for this generator Lemma 9.25.15 says nothing. By Proposition 9.27.8 the test is the property $T > C_0$ of the whole family of approximations $\theta - c$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it. The proof is in the remark.

This statement is not in Lean.

To compare a step with the $x$-inseparable directions, we need the base with $x^{1/p^\infty}$ adjoined. For a field $L$ finite over $U^r$ inside $A \cdot U^r$ put $L_X = L(x^{1/p^\infty}) \subseteq W_X$.

**Lemma 9.27.10 (the base with $x^{1/p^\infty}$ adjoined).** Let $F$ lie in (O2), let $L$ be finite over $U^r$ inside $A \cdot U^r$, and let $L(\theta)/L$ be an Artin-Schreier extension of degree $p$ inside $A \cdot U^r$.

1. $L_X$ is henselian of rank one with the residue field $k$, and each polynomial of degree less than $p$ over $L_X$ splits into linear factors.
2. $\theta \notin L_X$, and $L_X(\theta)/L_X$ is an Artin-Schreier extension of degree $p$.
3. $D_2$ maps $L_X$ into $L_X$ and $L_X(\theta)$ into $L_X(\theta)$, and $C(L_X) = C(L)$.

Status: a result of this project. It comes from the referee report on the round 20 research notes, which uses these facts in its sharper form of the jump bound. Part 3 is Proposition 20.11, part 1, of the round 20 research notes, which the referee report checked. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $L_X$ is algebraic over the henselian field $L$, so it is henselian, and it lies in $W_X$, so its residue field is $k$. The extension $L_X/L$ is purely inseparable, so restriction gives a bijection between the separable algebraic extensions of $L_X$ and those of $L$, with the same degrees. Let $g$ be an irreducible polynomial of degree $n < p$ over $L_X$. Since $n < p$, $g$ is separable, and a root of $g$ generates a separable extension of $L_X$ of degree $n$. It comes from a separable extension of $L$ of degree $n$. A primitive element of that extension has a minimal polynomial of degree $n < p$ over $L$, which splits by Lemma 9.25.9, part 5. So $n = 1$.

(2) $\theta$ is separable over $L$, and $L_X/L$ is purely inseparable. If $\theta \in L_X$, then $\theta$ is separable and purely inseparable over $L$, so $\theta \in L$, which is false. So $L_X(\theta)/L_X$ has degree $p$, with the Artin-Schreier constant $a \in L \subseteq L_X$.

(3) $D_2$ maps $L$ and $L(\theta)$ into themselves (Proposition 9.27.5, part 3), and it kills each $x_i^{1/p^l}$. The field $L$ is immediate over $U^r$ (Lemma 9.25.9, part 2), so its value group is $\mathbb{Z}_{(p)}\Gamma$. As in the proof of Proposition 9.27.5, part 1, the monomials $x^{\alpha/p^l}$ with $0 \le \alpha_i < p^l$ form a valuation basis of $L(x^{1/p^l})$ over $L$. For $y = \sum_\alpha y_\alpha x^{\alpha/p^l}$ with $y_\alpha \in L$ we get $D_2y = \sum_\alpha D_2(y_\alpha)x^{\alpha/p^l} \in L(x^{1/p^l})$ and
$$\nu(D_2y) \ge \min_\alpha(\nu(y_\alpha) - C(L) + \nu(x^{\alpha/p^l})) = \nu(y) - C(L).$$
So $C(L(x^{1/p^l})) \le C(L)$, and the other inequality holds since $L \subseteq L(x^{1/p^l})$. The union over $l$ gives $C(L_X) = C(L)$. The same formula over $L(\theta)$ shows that $D_2$ maps $L_X(\theta) = L(\theta)(x^{1/p^\infty})$ into itself. $\square$

**Theorem 9.27.11 (a jump bounds the dependence).**

1. In the situation of Proposition 9.27.8, let $d = \operatorname{dist}(\theta, L)$. Then
$$C_1 - C_0 \le (p - 1)|d|.$$
In particular, if $L(\theta)/L$ is independent, then $C_D(L(\theta)) = C_D(L)$ for each such derivation $D$.
2. Let $F$ lie in (O2), let $L$ be finite over $U^r$ inside $A \cdot U^r$, and let $L(\theta)/L$ be an Artin-Schreier extension of degree $p$ inside $A \cdot U^r$. Then
$$C(L(\theta)) - C(L) \le (p - 1)|\operatorname{dist}(\theta, L_X)|.$$

Status: a result of this project. Part 1 comes from the round 20 research notes, and the referee report on them checked it. Part 2 is the sharper form that the referee report on the round 20 notes proves and asks to state, and we state it. Part 1 does not need the extension to be immediate. The proof in this section has not had an outside reading.

Lean: `Singularity.T5DerivationBound.sub_le_mul_abs`, `Singularity.T5DerivationBound.le_of_eq_zero`, `Singularity.T5DerivationBound.ne_zero_of_lt`, `Singularity.T5DerivationBound.valuation_derivation_sub_le_of_jump` and `Singularity.T5DerivationBound.forall_valuation_derivation_le_of_jump` (part 1), and `Singularity.T5DerivationBound.sub_le_mul_abs_of_le_of_eq` (the inequality step of part 2), tamnd/singularity-lean#925. The rest is not in Lean.

*Proof.* (1) If $T \le C_0$, then $C_1 = C_0$ by Proposition 9.27.8, part 2. Let $T > C_0$, so $C_1 = T$. Note that $d \ge \nu(\theta) > -\infty$, since $0 \in L$. Let $0 < \epsilon < T - C_0$, and choose $c \in L$ with $\nu(\theta - c) - \nu(D(\theta - c)) > T - \epsilon$. By Proposition 9.27.8, part 3, Lemma 9.25.15 applies to $a_c$ with $\beta = -C_0$, and it gives
$$d \le (\nu(Da_c) + C_0)/p = (\nu(D(\theta - c)) + C_0)/p < (\nu(\theta - c) - T + \epsilon + C_0)/p \le (d - (T - C_0) + \epsilon)/p,$$
where the last step uses $\nu(\theta - c) \le d$. So $(p - 1)(-d) > (T - C_0) - \epsilon$. Let $\epsilon \to 0$. Then $T - C_0 \le (p - 1)|d|$.

(2) We apply part 1 to the step $L_X(\theta)/L_X$ with $D = D_2$ on $L_X(\theta)$. The hypotheses hold. $L_X$ is henselian of rank one with the residue field $k$, and it has the splitting property (Lemma 9.27.10, part 1). The step has degree $p$ (Lemma 9.27.10, part 2). $D_2$ maps $L_X$ into $L_X$ (Lemma 9.27.10, part 3). Both constants are finite: they are at least $C(U^r) = \Lambda_2$ and at most $\delta_2$ (Propositions 9.27.5 and 9.27.7). Part 1 gives $C(L_X(\theta)) - C(L_X) \le (p - 1)|\operatorname{dist}(\theta, L_X)|$. Now $C(L_X) = C(L)$ (Lemma 9.27.10, part 3), and $C(L(\theta)) \le C(L_X(\theta))$. $\square$

Since $L \subseteq L_X$, we have $\operatorname{dist}(\theta, L) \le \operatorname{dist}(\theta, L_X) \le 0$, so part 2 is stronger than part 1 for $D_2$. The bound is sharp, as the models of Proposition 9.25.17 show.

**Example 9.27.12 (the jump bound is an equality in the models).** Let $V$ satisfy the hypotheses of Proposition 9.25.17, with $\delta_V = \operatorname{dist}(V, K_0) \le 0$, let $t_2 = \wp(V)$, $U = K_0(t_2)$, and $D_2 = d/dt_2$, zero on $K_0$.

1. $C(U^r(V)) = \delta_V$, $C(U^r) = p\delta_V$, and $\operatorname{dist}(V, U^r) = \delta_V$. So $C(U^r(V)) - C(U^r) = (p - 1)|\delta_V|$, and Theorem 9.27.11, part 1, is an equality.
2. $\operatorname{dist}(V, U^r_X) = \delta_V$. So Theorem 9.27.11, part 2, is also an equality, with the same derivation on $U^r_X(V)$.
3. Admissible elements $V$ exist for $p = 2$ with $\delta_V = -1$ and with $\delta_V = 0$. Example 9.25.18 gives $V = \vartheta'$ and $V = u_1\vartheta'$. The element $\omega$ of Example 9.27.4 also has $\delta_\omega = 0$.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it, after a repair, which we apply: the elements $\vartheta'$ and $u_1\vartheta'$ are credited to Example 9.25.18, and the bound $\operatorname{dist}(\omega, K_0) \le 0$ is cited from Example 9.27.4, part 2. Part 2 is the evidence that the referee report gives for the sharper form. These are models of one Artin-Schreier step of the FIN shape, not fields of (O2). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $(c_n)$ be a pCs in $K_0$ of transcendental type with the limit $V$, with $\gamma_n = \nu(V - c_n)$ increasing to $\delta_V$. As in the proof of Proposition 9.25.17, no $\beta \in K_0^{ac}$ has $\nu(V - \beta) > \delta_V$, so $\operatorname{dist}(V, K_0^{ac}) = \delta_V$. From $V^p - V = t_2$ we get $D_2V = -1$, so $D_2 = -d/dV$ on $K_0(V)$. Lemma 9.4.2 with $B = K_0$, $\eta = V$ and $l = 1$ gives $\nu(D_2y) \ge \nu(y) - \delta_V$ on $K_0(V)$. As in the proof of Lemma 9.25.16 this passes to the completion, hence to $h(K_0(V)) = U^h(V)$ (Proposition 9.25.17, part 1), and then, with the valuation basis of Lemma 9.25.9, part 2, for $W = U^h(V)$, to $U^r(V) = U^h(V) \cdot K_0^r$. So $C(U^r(V)) \le \delta_V$. The elements $y = V - c_n$ give $\nu(y) - \nu(D_2y) = \gamma_n \to \delta_V$, so $C(U^r(V)) = \delta_V$. Next, $y = t_2 - \wp(c_n) \in U$ has $D_2y = 1$ and $\nu(y) = p\gamma_n \to p\delta_V$ (Lemma 9.25.2, part 1, over $U^h$), so $C(U^r) \ge p\delta_V$. If $\delta_V < 0$, then $\Lambda_2 = p\delta_V$ (the proof of Proposition 9.25.17, part 2), and Lemma 9.25.16 gives $C(U^r) \le p\delta_V$. If $\delta_V = 0$, then $C(U^r) \le C(U^r(V)) = 0$. So $C(U^r) = p\delta_V$. Last, $\operatorname{dist}(V, U^r) = \delta_V$ is Proposition 9.25.17, part 2.

(2) $\operatorname{dist}(V, U^r_X) \ge \operatorname{dist}(V, U^r) = \delta_V$. If $\delta_V = 0$, then also $\operatorname{dist}(V, U^r_X) \le 0$ by Lemma 9.25.2, part 2, over $U^r_X$, whose hypotheses hold by Lemma 9.27.10, parts 1 and 2. Let $\delta_V < 0$. By part 1 the test fires at $c = c_n$ for large $n$: $\nu(V - c_n) - \nu(D_2(V - c_n)) = \gamma_n > p\delta_V = C(U^r)$. We apply Lemma 9.25.15 over $U^r_X$ with $\beta = -C(U^r_X) = -C(U^r) = -p\delta_V$ (Lemma 9.27.10, part 3) and the constant $a_{c_n} \in U^r$. It gives $\operatorname{dist}(V, U^r_X) \le (\nu(D_2(V - c_n)) + p\delta_V)/p = \delta_V$, since $\nu(D_2(V - c_n)) = \nu(-1) = 0$.

(3) The elements of Example 9.25.18 satisfy the hypotheses of Proposition 9.25.17 by that example. For $\omega$: it lies in $H$, so $K_0(\omega)/K_0$ is immediate. It is transcendental over $B \supseteq K_0$ (Lemma 3.58.3, part 3). The elements $\omega_N \in K_0$ give $\operatorname{dist}(\omega, K_0) \ge 0$, and $K_0 \subseteq L(\vartheta')$ with $\operatorname{dist}(\omega, L(\vartheta')) = 0$ (Example 9.27.4, part 2) gives $\operatorname{dist}(\omega, K_0) \le 0$. The pCs $(\omega_N)$ is of transcendental type over $B$, hence over $K_0$, and over $K_0^h$ by Lemma 3.58.5, part 3. $\square$

With $V = \vartheta'$ the model is the step $E^r \subset E^r(\vartheta')$ of Example 9.25.14, with $E$ in the role of $U$. With $V = u_1\vartheta'$ or $V = \omega$ the first step is independent. Now we apply the jump bound on (O2).

**Corollary 9.27.13 (the $D_2$ test on (O2)).** Let $F$ lie in (O2) with a gap at $U$.

1. For each Artin-Schreier step $L \subset L(\theta)$ with $L(\theta) \subseteq W_X$, in particular each step of each chain inside $A \cdot U^r$, and each $c \in L$, we have $\nu(D_2a_c) \ge \nu(a_c)/p - \delta_2$. So Lemma 9.25.15 with the global constant $\delta_2$ of Proposition 9.27.5 applies to no step inside $A \cdot U^r$.
2. For a gap step $(L', L'(\theta))$ with $d' = \operatorname{dist}(\theta, L')$, we have $|d'| \ge (C(L'(\theta)) - C(L'))/(p - 1)$. The test with the best constant proves $d' < 0$ if and only if $C(L'(\theta)) > C(L')$.
3. For each chain $U^r = L_0 \subset \cdots \subset L_n \subseteq A \cdot U^r$ with the step distances $d_i = \operatorname{dist}(\theta_{i+1}, L_i)$,
$$(p - 1)\sum_i|d_i| \ge C(L_n) - \Lambda_2.$$
So if a finite extension $L$ of $U^r$ inside $A \cdot U^r$ has $C(L) > \Lambda_2$, then each chain from $U^r$ to $L$ has a dependent step.
4. If $\Lambda_2 = \delta_2$, then $C(L) = \Lambda_2$ for each $L$ with $U^r \subseteq L \subseteq W_X$ that $D_2$ maps into itself, and the test applies to no Artin-Schreier step between $U^r$ and $W_X$. By Lemma 9.27.19 below this case never occurs on (O2).

The inequality $d' \le 0$ is Lemma 9.25.2, part 2, and is not new.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

Lean: `Singularity.T5DerivationBound.sub_le_mul_sum_abs`, `Singularity.T5DerivationBound.exists_ne_zero_of_lt`, `Singularity.T5DerivationBound.exists_isDependent_of_lt` and `Singularity.T5DerivationBound.exists_isDependent_of_rise` (part 3, the telescoping step and its consequence), tamnd/singularity-lean#925. The rest is not in Lean.

*Proof.* (1) $D_2(a_c) = -D_2(\theta - c)$ with $\theta - c \in W_X$, so Proposition 9.27.5, part 1, gives $\nu(D_2a_c) \ge \nu(\theta - c) - \delta_2 = \nu(a_c)/p - \delta_2$. This is Proposition 9.27.8, part 3, with $C = \delta_2 \ge C_1$.

(2) Theorem 9.27.11, part 1, and Proposition 9.27.8, part 3, with Lemma 9.25.9, part 5.

(3) Apply Theorem 9.27.11, part 1, to each step, add the inequalities, and use $C(L_0) = \Lambda_2$ (Proposition 9.27.7, part 1). If $C(L) > \Lambda_2$, some $d_i$ is nonzero, and that step is dependent.

(4) Propositions 9.27.5 and 9.27.7 put $C(L)$ between $\Lambda_2$ and $\delta_2$. So $C_1 = C_0$ on each step, and Proposition 9.27.8, part 3, applies. $\square$

Part 1 says that the global constant that Corollary 9.12.3 gives is exactly the constant that we cannot use. A constant that we can use is the best constant of the base, and then the test measures the growth of the best constant along the step.

**Proposition 9.27.14 (the test does not see the $x$-directions).** Let $F$ lie in (O2), let $L$ be finite over $U^r$ inside $A \cdot U^r$, and let $L(\theta) \subseteq A \cdot U^r$ be an Artin-Schreier step of degree $p$.

1. If the test fires on $L(\theta)/L$ at $c \in L$ with the constant $C(L)$, then $\operatorname{dist}(\theta, L_X) \le (\nu(D_2(\theta - c)) + C(L))/p < 0$.
2. If $\operatorname{dist}(\theta, L_X) = 0$, the test fires on $L(\theta)/L$ for no $c \in L$, whatever the value of $\operatorname{dist}(\theta, L) \le 0$.

Status: a result of this project. It comes from the round 20 research notes (Proposition 20.11, parts 2 and 3), and the referee report on them checked it. Part 2 also follows from Theorem 9.27.11, part 2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Apply Lemma 9.25.15 over the field $L_X$, with $D_2$ on $L_X$, $\beta = -C(L_X) = -C(L)$ (Lemma 9.27.10, part 3), and the constant $a_c \in L \subseteq L_X$. Its conclusion bounds $\nu(\theta - c')$ for each $c' \in L_X$, and the hypothesis of the lemma gives the strict inequality $< \nu(a_c)/p^2 < 0$.

(2) This is the contrapositive of part 1. It also follows from Theorem 9.27.11, part 2: there is no jump, so the test does not fire by Proposition 9.27.8, part 3. $\square$

By Lemma 9.25.4 and Proposition 9.25.5, the dependence of a step $L(\theta)/L$ disappears over $L^* = L(x^{1/p^\infty}, t_2^{1/p^\infty})$. Proposition 9.27.14 says that the $D_2$ test sees only the part of the dependence that $x^{1/p^\infty}$ does not remove. We do not know whether a gap step on (O2) can have dependence that $x^{1/p^\infty}$ already removes.

**Question 9.27.15 (the converse of the jump bound).** Let $L$ be henselian of rank one with the residue field $k$ and the splitting property of Proposition 9.27.8, with a finite $p$-basis $(x_1, \dots, x_m, s)$. Let $D$ be the derivation dual to $s$ ($D(x_i) = 0$, $D(s) = 1$), let $L(\theta)/L$ be an immediate Artin-Schreier step, and assume that $D$ is bounded on $L(\theta)$ and extends to $L_X = L(x^{1/p^\infty})$ with $C_D(L_X) = C_D(L)$. Is $C_D(L(\theta)) - C_D(L) = (p - 1)|\operatorname{dist}(\theta, L_X)|$? In a weak form: does $\operatorname{dist}(\theta, L_X) < 0$ imply $C_D(L(\theta)) > C_D(L)$?

Status: open. It comes from the round 20 research notes, where it is a conjecture, and the referee report on them. The inequality "at most" is proved: it is Theorem 9.27.11, part 2, and the same proof works in this abstract setting under the stated hypotheses. The reverse inequality and the weak form are open. In Example 9.27.12 the equality holds. On (O2) the derivations dual to the $x_i$ are the only further derivations that could see the dependence that Proposition 9.27.14 hides. Part F shows that they exist and are bounded.

This statement is not in Lean.

### Part D. The exact constant on finite pieces, and Lemma R

On (O2) the constants are fixed only at the two ends: $C(U^r) = \Lambda_2$ and $C \le \delta_2$. On a finite piece of $A(U)$ we can compute the constant exactly, because Lemma 9.18.10 writes each finite piece as the henselization of a field $K_0(V)$.

**Proposition 9.27.16 (the constant of $N \cdot U^r$).** Let $F$ lie in (O2), and let $N$ be a field with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$. By Lemma 9.18.10, part 1, $N = h(K_0(V))$ with $V \in N$ transcendental over $K_0$ and $\mu_V = \operatorname{dist}(V, K_0) < \infty$.

1. Let $\partial_V$ be the derivation of $N$ that extends $d/dV$ on $K_0(V)$, zero on $K_0$. Then $D_2 = (D_2V)\partial_V$ on $N$, $D_2V \ne 0$, and $D_2V = 1/\partial_V(t_2)$.
2. $C(N) = C(N \cdot U^r) = \mu_V - \nu(D_2V) = \operatorname{dist}(V, K_0) + \nu(\partial_Vt_2)$. We write $\Lambda(N)$ for this number. It depends only on $N$, not on the choice of $V$.
3. $\Lambda_2 \le \Lambda(N) \le \delta_2$, and $\Lambda(N) \le \Lambda(N')$ for $N \subseteq N'$.
4. Each chain from $U^r$ to $N \cdot U^r$ has $(p - 1)\sum_i|d_i| \ge \Lambda(N) - \Lambda_2$.
5. If $[N : N(U)] = p$, then $N \cdot U^r/U^r$ is an immediate Artin-Schreier extension of degree $p$, and its distance $d$ satisfies $d \le -(\Lambda(N) - \Lambda_2)/(p - 1)$. So it is dependent as soon as $\operatorname{dist}(V, K_0) + \nu(\partial_Vt_2) > \operatorname{dist}(t_2, K_0)$. If also $\operatorname{dist}(t_1, (N \cdot U^r)^*) > \delta^*$, then $(U^r, N \cdot U^r)$ is a gap step, and $d = e(U^r)$.
6. If FIN holds at $U$, parts 2 to 4 apply to $N = A(U)$, and $A \cdot U^r = A(U) \cdot U^r$ contains each chain of Theorem 9.25.11.

Status: a result of this project. It comes from the round 20 research notes, and the referee report on them checked it, after repairs, which we apply: part 6 says "contains each chain" and not "is the top of each chain", the heuristic reading of the notes is left out (Lemma 9.27.17 replaces it), and the link with Corollary 9.25.13 below is stated with its citation. Parts 1 to 5 do not need FIN. The cited input is Lemma 9.18.10, Proposition 9.8.6, Lemma 9.4.2 and Corollary 9.12.3, part 1. It does not use [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $N$ is the henselization of $K_0(V)$, so it is separable algebraic over $K_0(V)$. So a derivation of $N$ that kills $K_0$ is fixed by its value at $V$. The derivation $D_2$ kills $K_0$ (Proposition 9.27.5), and so does $(D_2V)\partial_V$. The two agree at $V$. Since $t_2 \in N(U) \subseteq N$ and $D_2t_2 = 1$, we get $1 = (D_2V)\partial_V(t_2)$, so $D_2V \ne 0$.

(2) $V \in N \subseteq F^h \subseteq \hat F$ is transcendental over $K_0$ with a finite distance, so Proposition 9.8.6 gives $\operatorname{dist}(V, K_0^{ac}) = \mu_V$. Lemma 9.4.2 with $B = K_0$, $\eta = V$ and $l = 1$ gives $\nu(\partial_Vy) \ge \nu(y) - \mu_V$ on $K_0(V)$. By Lemma 9.11.2, part 2, this bound passes to the completion of $K_0(V)$, which contains $N$, since the rank is one. The restriction to $N$ maps $N$ into $N$ by the formula of the proof of Proposition 9.27.5, part 1, and it extends $d/dV$, so it is $\partial_V$. So $\nu(D_2y) \ge \nu(y) + \nu(D_2V) - \mu_V$ on $N$, that is, $C(N) \le \mu_V - \nu(D_2V)$. For $c \in K_0$ the element $y = V - c$ has $D_2y = D_2V$, so $C(N) \ge \sup_c\nu(V - c) - \nu(D_2V) = \mu_V - \nu(D_2V)$. Next, $N \supseteq N(U) = U^h$, so $N \cdot U^r = N \cdot K_0^r$. The field $N$ is immediate over $K_0$, and Lemma 9.25.9, part 2, with $W = N$ gives the valuation basis $x^{\alpha/n}$ of $N(x^{1/n})$ over $N$. As in the proof of Proposition 9.27.5, $C(N \cdot K_0^r) = C(N)$. The number $C(N)$ is defined by $N$ and $D_2$ alone.

(3) Proposition 9.27.7, part 1, Proposition 9.27.5, part 1, and the monotonicity of best constants.

(4) A chain exists by Lemma 9.25.9, part 4. Apply Corollary 9.27.13, part 3, with $L_n = N \cdot U^r$.

(5) Write $N = N(U)(y)$. By Corollary 9.25.13, $N \cdot U^r = U^r(y)$ is an immediate Artin-Schreier extension of degree $p$ of $U^r$. The field $U^r$ has the splitting property (Lemma 9.25.9, part 5), $D_2$ maps $U^r$ into itself, $C(U^r) = \Lambda_2$ (Proposition 9.27.7, part 1), and $C(U^r(y)) = \Lambda(N)$ by part 2. Theorem 9.27.11, part 1, gives $\Lambda(N) - \Lambda_2 \le (p - 1)|d|$, and $d \le 0$. If $\operatorname{dist}(t_1, (N \cdot U^r)^*) > \delta^* = \operatorname{dist}(t_1, (U^r)^*)$, then $U^r$ is a gap-step base with the jump extension $N \cdot U^r$, and Lemma 9.27.1 gives $d = e(U^r)$.

(6) Under FIN, $A(U)$ is finite over $N(U)$, and $A \cdot U^r = A(U) \cdot K_0^r$. Each chain of Theorem 9.25.11 lies in $A \cdot U^r$. $\square$

Part 5 combines with Corollary 9.25.13, and it needs no gap there. Let $y \in A$ with $[N_0(y) : N_0] = p$, let $\kappa = \kappa_{U^r}(y)$, and let $d$ be the distance of the step $U^r(y)/U^r$. Then for each power $q$ of $p$,
$$\operatorname{dist}(y^q, U) = q\kappa + d, \qquad d \le -(\Lambda(N_0(y)) - \Lambda_2)/(p - 1).$$
The equality is Corollary 9.25.13, and the bound is part 5 with $N = N_0(y)$.

So for the first step the test is a comparison of two numbers: $\operatorname{dist}(V, K_0) + \nu(\partial_Vt_2)$ and $\operatorname{dist}(t_2, K_0)$. The next lemma computes the second number from the expansion of $t_2$ in $V$. This makes exact the idea that a strict inequality between the two numbers means that terms of higher order in the Taylor expansion of $t_2$ in $V$ control the approximation of $t_2$ by $K_0$.

For the rest of Part D let $F$ lie in (O2), and let $N$ be a finite piece of $A(U)$, that is, $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$. Let $V$ and $\mu = \mu_V$ be as in Proposition 9.27.16, let $\partial_V^{[l]}$ be the Hasse derivative of order $l$ of $K_0(V)$ with respect to $V$, zero on $K_0$, and let $\Lambda(N)$ be the constant of Proposition 9.27.16. For a polynomial $f \in K_0[X]$ let $f^{[j]}$ be its Hasse derivative of order $j$ in $X$.

**Lemma 9.27.17 (Lemma R, the Hasse-Taylor form of the test).** Choose $r = g(V)/h(V) \in K_0(V)$, with $g, h \in K_0[X]$, such that

(R) $\nu(t_2 - r) > \Lambda_2$ and $\nu(t_2 - r) - \mu > \nu(\partial_Vt_2)$.

Such $r$ exists. For $j \ge 1$ put $Q_j = g^{[j]}h - gh^{[j]} \in K_0[X]$, $q_j = \nu(Q_j(V))$, with $q_j = \infty$ if $Q_j = 0$, and $\eta = \nu(h(V))$. Then:

1. $q_j$ is the final value of $\nu(Q_j(c_n))$ for each pCs $(c_n)$ in $K_0$ with the limit $V$ and with values $\nu(V - c_n)$ that increase to $\mu$.
2. $\Lambda(N) = q_1 + \mu - 2\eta$.
3. $\Lambda_2 = \min_{j \ge 1}(q_j + j\mu) - 2\eta$. The minimum is over the finite set of $j$ with $Q_j \ne 0$, so it is attained. What the lemma proves is that the limit of the values $\nu(r - r_n)$ in Step 5 below equals this minimum.
4. $\Lambda(N) - \Lambda_2 = (q_1 + \mu) - \min_j(q_j + j\mu) \ge 0$. So $\Lambda(N) > \Lambda_2$ if and only if some $j \ge 2$ has $q_j + j\mu < q_1 + \mu$.

Status: a result of this project. It comes from the round 21 research notes, which write out a sketch of the referee report on the round 20 notes, and the referee report on the round 21 notes checked it, after repairs, which we apply: Step 0 needs only that $N$ lies in the completion of $K_0(V)$, which holds in rank one; the general form after the proof needs $\Lambda_2 < \infty$ and $\partial_Vt_2 \ne 0$; and part 3 says that the attainment is trivial and that the content is the equality of the limit with the minimum. The proof in this section has not had an outside reading.

Lean: `Singularity.T5DerivationBound.exists_eventually_unique_min`, `Singularity.T5DerivationBound.exists_eventually_inf'_eq`, `Singularity.T5DerivationBound.tendsto_inf'`, `Singularity.T5DerivationBound.exists_eventually_unique_min_nat`, `Singularity.T5DerivationBound.le_of_eq_inf'` and `Singularity.T5DerivationBound.lt_iff_of_eq_inf'` (Step 5 and part 4, as statements about finitely many affine functions on the real line), tamnd/singularity-lean#925. Steps 0 to 4 are not in Lean.

*Proof.* Step 0 (the operators on $N$). By Proposition 9.8.6, $\operatorname{dist}(V, K_0^{ac}) = \operatorname{dist}(V, K_0) = \mu$. Lemma 9.4.2 with $B = K_0$ and $\eta = V$ gives $\nu(\partial_V^{[l]}y) \ge \nu(y) - l\mu$ for $y \in K_0(V)$. Each $\partial_V^{[l]}$ is additive and bounded, so it extends by continuity to the completion $\widehat{K_0(V)}$, and the extended family is again a higher derivation, since the Leibniz rules are closed conditions. The rank is one, so $N = h(K_0(V))$ lies in this completion, and the bound holds on $N$. The values on $N$ lie in $N$. Indeed, let $y \in N$ have the minimal polynomial $P$ over $K_0(V)$, and write the higher derivation as the ring map $\varphi : N \to \widehat{K_0(V)}[[T]]$, $y \mapsto \sum_l\partial_V^{[l]}(y)T^l$. Then $P^\varphi(\varphi(y)) = 0$, $\varphi(y) \equiv y$ modulo $T$, and $P'(y) \ne 0$, since $N/K_0(V)$ is separable. So $P'(y)$ is a unit of $N[[T]]$, and Hensel's lemma in $N[[T]]$ gives exactly one root of $P^\varphi$ that is congruent to $y$ modulo $T$. It lies in $N[[T]]$, and by uniqueness in $\widehat{K_0(V)}[[T]]$ it is $\varphi(y)$. So $\varphi(y) \in N[[T]]$. For $l = 1$ this is the derivation $\partial_V$ of Proposition 9.27.16, and $\Lambda(N) = \mu + \nu(\partial_Vt_2)$ by that proposition.

Step 1 (final values). By Proposition 9.8.6, $\nu(V - a) < \mu$ for each $a \in K_0^{ac}$. Since $\mu < \infty$, Lemma 9.6.1, part 2, gives the transcendental type of $V$ over $K_0$. So there is a pCs $(c_n)$ in $K_0$ with the limit $V$ and values $\gamma_n = \nu(V - c_n)$ that increase strictly to $\mu$, and for each nonzero $P \in K_0[X]$ the value $\nu(P(c_n))$ is constant for large $n$, equal to $\nu(P(V))$ (Lemmas 3.58.3 and 3.58.4). This is part 1, for each such pCs. In particular $\nu(h(c_n)) = \eta$ for large $n$, and $h(c_n) \ne 0$.

Step 2 (the choice of $r$). $N$ lies in the completion of $K_0(V)$, so there is $r \in K_0(V)$ with $\nu(t_2 - r) > \max(\Lambda_2, \mu + \nu(\partial_Vt_2))$. This $r$ satisfies (R). By Step 0, $\nu(\partial_V(t_2 - r)) \ge \nu(t_2 - r) - \mu > \nu(\partial_Vt_2)$, so $\nu(\partial_Vr) = \nu(\partial_Vt_2)$. For $c \in K_0$ we have $\nu(t_2 - c) \le \Lambda_2 < \nu(t_2 - r)$, so $\nu(r - c) = \nu(t_2 - c)$. Hence $\operatorname{dist}(r, K_0) = \Lambda_2$ and $r \notin K_0$. Now $\partial_Vr = Q_1(V)/h(V)^2$, so $\nu(\partial_Vt_2) = q_1 - 2\eta$, and Step 0 gives part 2.

Step 3 (reduction to the pCs). Put $r_n = g(c_n)/h(c_n) \in K_0$ for large $n$, and $s(n_0) = \sup_{n \ge n_0}\nu(r - r_n)$. We claim that $\operatorname{dist}(r, K_0) = s(n_0)$ for each $n_0$. The inequality $\ge$ is clear. Suppose that $c \in K_0$ has $\nu(r - c) > s(n_0)$. For $n \ge n_0$ we have $\nu(r - r_n) \le s(n_0) < \nu(r - c)$, so $\nu(r_n - c) = \nu(r_n - r) \le s(n_0)$. But $r_n - c = (g - ch)(c_n)/h(c_n)$, and $g - ch \ne 0$, since $r \notin K_0$. By Step 1, $\nu(r_n - c) = \nu((g - ch)(V)) - \eta = \nu(r - c)$ for large $n$, and this is larger than $s(n_0)$. This is a contradiction.

Step 4 (the expansion). In $K_0[X, Y]$ we have the identity
$$g(X)h(Y) - g(Y)h(X) = \sum_{j \ge 1}Q_j(Y)(X - Y)^j.$$
To see it, expand $g(X) = \sum_j g^{[j]}(Y)(X - Y)^j$ and $h(X)$ in the same way. The terms with $j = 0$ cancel, and the coefficient of $(X - Y)^j$ is $g^{[j]}(Y)h(Y) - g(Y)h^{[j]}(Y) = Q_j(Y)$. Put $X = V$ and $Y = c_n$:
$$r - r_n = \bigl(\sum_{j \ge 1}Q_j(c_n)(V - c_n)^j\bigr)/(h(V)h(c_n)).$$
The sum is finite, since $Q_j = 0$ for $j > \max(\deg g, \deg h)$, and $Q_1 \ne 0$, since $\partial_Vr \ne 0$ by Step 2 and $\partial_Vt_2 \ne 0$. For large $n$ the nonzero terms have the values $q_j + j\gamma_n$, by Step 1.

Step 5 (the limit). The finitely many affine functions $\gamma \mapsto q_j + j\gamma$ with $q_j < \infty$ have pairwise distinct slopes. So they cross at finitely many points, and there is $\epsilon > 0$ such that exactly one of them is the least on the interval $(\mu - \epsilon, \mu)$. For large $n$ the number $\gamma_n$ lies in this interval. So the least value of the terms in Step 4 is taken by exactly one term, and $\nu(r - r_n) = \min_j(q_j + j\gamma_n) - 2\eta$. This number is nondecreasing in $n$, since all slopes are positive, and it tends to $\min_j(q_j + j\mu) - 2\eta$. By Step 3, $\operatorname{dist}(r, K_0) = \lim_n\nu(r - r_n)$, and by Step 2 this is $\Lambda_2$. This gives part 3. Part 4 follows from parts 2 and 3, with $j = 1$ as one candidate in the minimum. $\square$

Only Steps 0 and 2 use the setting of (O2), through $N \subseteq A(U) \subseteq F^h$ and the finiteness of $\Lambda_2$ and $\mu$. Step 0 needs only that $N$ lies in the completion of $K_0(V)$. The rest holds for each $V$ of transcendental type over $K_0$ with a finite distance, and for each $t_2 \in h(K_0(V))$ with $\Lambda_2 = \operatorname{dist}(t_2, K_0) < \infty$ and $\partial_Vt_2 \ne 0$.

The numbers $q_j$ depend on the choice of $r$. The next corollary removes $r$.

**Corollary 9.27.18 (the intrinsic form of Lemma R).** In the setting of Lemma 9.27.17,
$$\Lambda_2 = \min_{l \ge 1}(\nu(\partial_V^{[l]}t_2) + l\mu), \qquad \Lambda(N) = \nu(\partial_Vt_2) + \mu.$$
The minimum is attained, and $\Lambda(N)$ is the term with $l = 1$. So $\Lambda(N) > \Lambda_2$ if and only if the minimum is attained only at indices $l \ge 2$. In words: at the radius $\mu = \operatorname{dist}(V, K_0)$, some Hasse term of higher order of $t_2$, as a function of $V$, is strictly smaller than the term of order one.

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it. It replaces a heuristic remark of the round 20 notes, as the referee report on those notes asked. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* First for $r$. The Leibniz rule for Hasse derivatives applied to $hr = g$ gives $g^{[j]} = \sum_{a + b = j}h^{[a]}r^{[b]}$, so
$$Q_j/h^2 = (g^{[j]} - rh^{[j]})/h = \sum_{b=1}^{j}(h^{[j-b]}/h)r^{[b]}.$$
Evaluate at $V$. Step 0 of the proof of Lemma 9.27.17 gives $\nu(h^{[a]}(V)) \ge \eta - a\mu$. So
$$q_j - 2\eta + j\mu \ge \min_{1 \le b \le j}(\nu(\partial_V^{[b]}r) + b\mu).$$
In the same relation the coefficient of $r^{[j]}$ is $h/h = 1$, so an induction on $j$ gives
$$\nu(\partial_V^{[j]}r) + j\mu \ge \min_{1 \le b \le j}(q_b - 2\eta + b\mu).$$
Let $j^*$ give the minimum in Lemma 9.27.17, part 3. The second inequality shows that each term $\nu(\partial_V^{[l]}r) + l\mu$ is at least $\Lambda_2$. The first, at $j^*$, shows that some $b \le j^*$ has $\nu(\partial_V^{[b]}r) + b\mu \le \Lambda_2$. So $\min_l(\nu(\partial_V^{[l]}r) + l\mu) = \Lambda_2$, and it is attained. Now pass to $t_2$. By Step 0 and (R), $\nu(\partial_V^{[l]}(t_2 - r)) + l\mu \ge \nu(t_2 - r) > \Lambda_2$ for each $l$. So each term for $t_2$ is at least $\Lambda_2$, and at an index where the term for $r$ equals $\Lambda_2$, the term for $t_2$ also equals $\Lambda_2$. The formula for $\Lambda(N)$ is Step 0. $\square$

A check. Take the model of Example 9.27.12, $t_2 = V^p - V$. Then $\partial_Vt_2 = -1$, $\partial_V^{[p]}t_2 = 1$, and the other Hasse derivatives of order $l \ge 1$ vanish. Corollary 9.27.18 gives $\Lambda_2 = \min(\mu, p\mu) = p\mu$ for $\mu \le 0$, and $\Lambda(N) = \mu$. So $\Lambda(N) - \Lambda_2 = (p - 1)|\mu|$, as in Example 9.27.12. In the notation of Lemma 9.27.17, with $g = X^p - X$ and $h = 1$, we have $q_1 = q_p = 0$ and $\eta = 0$.

By Corollary 9.27.18, the comparison of $\Lambda(N)$ with $\Lambda_2$ is a property of the Hasse jet of $t_2$ at $V$ and of the radius $\mu$. Since $V$ is algebraic over $U$, it is a property of a plane curve over $K_0$ together with the approximation type of $V$. The only link with (O2) is the condition $N \subseteq F^h$, and nothing that we know about (O2) puts a condition on the values $\nu(\partial_V^{[l]}t_2)$. So Corollary 9.27.18 does not decide the sign of $\Lambda(N) - \Lambda_2$ on (O2).

### Part E. The prerequisite $\Lambda_2 < \delta_2$

If $\Lambda_2 = \delta_2$, then all the constants are equal and the test is empty (Corollary 9.27.13, part 4). So before we look for a jump we must check that the interval $[\Lambda_2, \delta_2]$ is not a point. It is not, and this is a known consequence of the chapter.

**Lemma 9.27.19 ($\Lambda_2 < \delta_2$ on (O2)).** Let $F$ lie in (O2). Then
$$\Lambda_2 = \operatorname{dist}(t_2, K_0) \le \lambda_2 = \operatorname{dist}(t_2, E) < \delta_2 = \operatorname{dist}(t_2, E^{ac}) < \infty.$$

Status: a result of this project, and not new. The inequality $\lambda_2 < \delta_2$ is the side-2 form, by the swap of Theorem 9.11.10, parts 1 and 3, of the first consequence after Proposition 9.18.7: in cell 4, $\operatorname{dist}(t_1, U) < \delta^{ac}$. The inequality $\Lambda_2 \le \lambda_2$ holds since $K_0 \subseteq E$. It comes from the round 21 research notes, and the referee report on them checked it, after a repair, which we apply: we present it as this swapped form. We also give the direct proof. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* $\Lambda_2 \le \lambda_2$ since $K_0 \subseteq E$, and $\delta_2 < \infty$ is Corollary 9.12.3, part 1. By Theorem 9.11.10, part 1, the data with $t_1$ and $t_2$ exchanged are data of T5-R. So Lemma 9.17.8, part 1, with the roles of $t_1$ and $U$ taken by $t_2$ and $E$, gives $\nu(t_2 - a) < \delta_2$ for each $a \in E^{ac}$. Suppose that $\lambda_2 = \delta_2$. Then each $a \in E^{ac}$ has $\nu(t_2 - a) < \delta_2 = \lambda_2 = \operatorname{dist}(t_2, E)$. Since $\lambda_2 < \infty$, Lemma 9.6.1, part 2, gives the transcendental approximation type of $t_2$ over $E$. But $F$ lies in cell 4, so the type of $t_2$ over $E$ is algebraic. This is a contradiction. So $\lambda_2 < \delta_2$. $\square$

So Corollary 9.27.13, part 4, never applies on (O2), and the test is not empty for this reason. The inequality $\Lambda_2 \le \lambda_2$ can be an equality: in Test 2 (Example 9.9.4), $\operatorname{dist}(t_2, K_0) = -1 = \lambda_2$ (Exercise 3 of Section 9.11). That field is not in (O2). Lemma 9.27.19 does not say that some constant $C(L)$ is larger than $\Lambda_2$.

### Part F. The Euler derivations

Lemma 9.27.6 and Proposition 9.27.14 leave one family of derivations that could see dependence that $D_2$ cannot see: the derivations in the $x$-directions. Let $E_i = x_i\,d/dx_i$ be the derivation of $F = k(x, t_1, t_2)$ with $E_i(x_j) = \delta_{ij}x_j$ and $E_i(t_1) = E_i(t_2) = 0$. It kills $k$, since $k$ is perfect. We call $E_i$ the *Euler derivations*.

**Proposition 9.27.20 (the Euler derivations are bounded).**

1. (a) Let $F$ be data of T5-R. Then each derivation of $\hat F$ is bounded. (b) Let $F$ lie in (O2). Then each derivation of $F$ extends uniquely to a derivation of $\hat F$, so it is continuous on $F$. In particular $E_i$ and $\partial_{x_i} = d/dx_i$ are continuous on $F$. Let $c_i$ be the best constant of $E_i$ on $\hat F$. Then $c_i \ge 0$.
2. Let $F$ lie in (O2). Then $E_i$ maps $F^h$ into $F^h$, and it extends to a derivation of $W$ with $E_i(x_j^{1/n}) = (\delta_{ij}/n)x_j^{1/n}$ for $n$ prime to $p$. It is bounded on $W$ with the constant $c_i$.
3. On each field $L$ that is separable algebraic over $U$ inside $W$, in particular on $A \cdot U^r$, on each finite extension of $U^r$ inside it and on both fields of each gap step, $E_i$ maps $L$ into $L$, it is the only extension of $E_i$ on $U$, and $C_{E_i}(L) \le c_i$. The same holds for $\partial_{x_i} = x_i^{-1}E_i$, with the constant $c_i + \nu(x_i)$.
4. $E_i$ does not extend to $L(x^{1/p^\infty})$ for any such $L$.

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it, after repairs, which we apply: part 1 is split into (a), which holds for each datum of T5-R, and (b), which uses the full $p$-degree on (O2); and the proof of part 2 shows that $E_i$ maps $F^h$ into $F^h$. The input is Corollary 9.12.3, part 1, and Lemma 9.11.2, part 3. It does not use [Ax70]. It answers the half of Question 20.15 of the round 20 notes that asks for existence and boundedness. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1)(a) The Frobenius map multiplies values by $p$ and maps $\hat F$ onto $\hat F^p$, so $\hat F^p$ is complete. The field $\hat F^p(x, t_1, t_2)$ is finite over $\hat F^p$, hence complete, and it contains $F$, so it is $\hat F$. So $[\hat F : \hat F^p] \le p^{m+2} < \infty$. A derivation $D$ of $\hat F$ kills $\hat F^p$, since $D(y^p) = py^{p-1}Dy = 0$. Lemma 9.11.2, part 3, with $M_0 = \hat F^p$, shows that $D$ is bounded.

(b) On (O2), Corollary 9.12.3, part 1, gives $[\hat F : \hat F^p] = p^{m+2}$ and that $(x, t_1, t_2)$ is a $p$-basis of $\hat F$. It is also a $p$-basis of $F = k(x, t_1, t_2)$, since $k$ is perfect. A derivation of $F$ is fixed by its values on this $p$-basis. The derivation of $\hat F$ with the same values exists, since the elements are a $p$-basis of $\hat F$. Its restriction to $F$ agrees with the given derivation on a $p$-basis of $F$, so the two are equal. By (a) it is bounded, so the given derivation is continuous, and the extension is unique by continuity and density. Last, $c_i \ge 0$ since $E_i(x_i) = x_i$.

(2) $F^h \subseteq \hat F$, since the rank is one. For $y \in F^h$ with the minimal polynomial $P$ over $F$, $E_i(y) = -P^{E_i}(y)/P'(y) \in F^h$, as in the proof of Proposition 9.27.5, part 1. So $E_i$ is a derivation of $F^h$ with the constant $c_i$. Let $n$ be prime to $p$ and $W_n = F^h(x^{1/n})$. The polynomials $X^n - x_j$ are separable, so $E_i$ extends uniquely to $W_n$, and differentiation of $(x_j^{1/n})^n = x_j$ gives $E_i(x_j^{1/n}) = (\delta_{ij}/n)x_j^{1/n}$. With the valuation basis $x^{\alpha/n}$ of $W_n$ over $F^h$ (proof of Proposition 9.27.5, part 1), for $y = \sum_\alpha y_\alpha x^{\alpha/n}$,
$$E_iy = \sum_\alpha(E_i(y_\alpha) + (\alpha_i/n)y_\alpha)x^{\alpha/n}.$$
The scalar $\alpha_i/n$ lies in $\mathbb{F}_p$, so its value is $0$ or $\infty$, and $\nu(E_i(y_\alpha) + (\alpha_i/n)y_\alpha) \ge \nu(y_\alpha) - \max(c_i, 0) = \nu(y_\alpha) - c_i$. With the valuation basis this gives $\nu(E_iy) \ge \nu(y) - c_i$. The extensions for different $n$ agree, and their union is $W$.

(3) $L$ is separable algebraic over $U \subseteq W$, and $E_i$ maps $U$ into $U$. For $y \in L$ with the minimal polynomial $P$ over $U$, $E_i(y) = -P^{E_i}(y)/P'(y) \in L$, and this value is forced. So the restriction of $E_i$ to $L$ is the only extension of $E_i$ on $U$, and its constant is at most $c_i$. For $\partial_{x_i}$: $\nu(\partial_{x_i}y) = \nu(E_iy) - \nu(x_i)$. The fields listed are separable algebraic over $U$ inside $W$ by Proposition 9.27.5, part 3.

(4) In $L(x^{1/p^\infty})$ we have $x_i = (x_i^{1/p})^p$, so each derivation kills $x_i$. But $E_i(x_i) = x_i \ne 0$. $\square$

So the Euler derivations exist on the gap steps and are bounded. Part 4 is why they are not subject to the blindness of Proposition 9.27.14. Whether their best constants jump along a step is a different question, and it is open.

**Corollary 9.27.21 (the Euler test).** Let $F$ lie in (O2), and let $L \subset L(\theta)$ be an Artin-Schreier step of degree $p$ with $L$ finite over $U^r$ and $L(\theta) \subseteq A \cdot U^r$.

1. Proposition 9.27.8 and Theorem 9.27.11, part 1, apply to $D = E_i$: $C_{E_i}(L(\theta)) - C_{E_i}(L) \le (p - 1)|\operatorname{dist}(\theta, L)|$. So a jump of the best constant of $E_i$ proves that the step is dependent. If the step is independent, the constant of $E_i$ does not jump.
2. With the global constant $c_i$ the test never fires inside $A \cdot U^r$.
3. The argument of Proposition 9.27.14 does not apply to $E_i$, because it passes through $L(x^{1/p^\infty})$ (Proposition 9.27.20, part 4). So $E_i$ can, in principle, prove dependence that $D_2$ cannot see. We do not know whether this happens.
4. Each derivation of $L$ is an $L$-linear combination of $D_2$ and the $\partial_{x_i}$, since $(x, t_2)$ is a $p$-basis of $L$ (Proposition 9.27.7, part 3), and each such combination is bounded. So the family of all jump tests on $L$ is the family of tests for the derivations $a_0D_2 + \sum_ia_i\partial_{x_i}$ with $a_j \in L$.
5. Each Artin-Schreier step over $L$ has a generator $\theta - c$ whose constant $a_c$ lies in $L^p(x_j : j \ne i)(t_2)$, a subfield of the kernel of $E_i$. So, as for $D_2$ (Remark 9.27.9), the test is a property of the whole family $\theta - c$, not of one constant.

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it, after a repair, which we apply: part 5 uses only that the kernel of $E_i$ contains $L^p(x_j : j \ne i)(t_2)$, which holds without the $p$-basis. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Proposition 9.27.8 needs a henselian $L$ with the splitting property (Lemma 9.25.9, part 5) and a derivation $D$ of $L(\theta)$ with $D(L) \subseteq L$ and finite constants. Proposition 9.27.20, part 3, gives this.

(2) The step is immediate, since it lies in $A \cdot U^r$, so $\nu(\theta - c) < 0$ and $\nu(a_c) = p\nu(\theta - c)$ for each $c \in L$ (Lemma 9.25.2, part 1). Also $E_i(a_c) = -E_i(\theta - c)$, so $\nu(E_ia_c) \ge \nu(\theta - c) - c_i = \nu(a_c)/p - c_i$. So the hypothesis of Lemma 9.25.15 with $\beta = -c_i$ fails for each $c$.

(3) Proposition 9.27.20, part 4.

(4) The basis dual to the $p$-basis $(x, t_2)$ is $\partial_{x_1}, \dots, \partial_{x_m}, D_2$. Each of them kills $L^p$ and the other elements of the $p$-basis. A combination with coefficients in $L$ is bounded, since each summand is bounded and each $a_j$ has a finite value or is zero.

(5) $E_i$ kills $L^p$, $t_2$ and $x_j$ for $j \ne i$, so it kills $L_i' = L^p(x_j : j \ne i)(t_2)$. Since $(x, t_2)$ is a $p$-basis, $L = \bigoplus_{j < p}L_i'x_i^j$. Write $a = \sum_{j < p}a_jx_i^j$ with $a_j \in L_i'$, and put $c = -\sum_{j \ge 1}a_jx_i^j$. Then $a + c = a_0$, and $a_c = a - c^p + c = a_0 - c^p \in L_i'$. $\square$

What stays open is the same as for $D_2$: nothing puts the constant $C_{E_i}(L)$ along a chain inside $A \cdot U^r$ below $c_i$.

### Part G. The level $q$, and where the type of the gap can act

The derivation test acts at the base of the gap step. The property M acts at the top, through the type of $t_1$ over finite pieces of $A(U)$ (Lemma 9.18.10). In this part we pass to the field $F'_q = K_0(t_1^q, t_2)$, with $q = p^l$, of Remark 9.18.12, part 3, and Proposition 9.25.19, part 2, and we ask what each side gives there. The objects of Part A (the set $\mathcal{B}$, the numbers $e(L)$ and $\Delta_l(L)$) use only $U$, $A(U)$, $U^r$, $K^*$ and the element $t_1$. So they make sense for $F'_q$ with $t_1^q$ in the place of $t_1$. We mark them with a prime. We use them in this formal sense: we do not know that $F'_q$ is data of T5-R, or that it lies in (O2).

**Lemma 9.27.22 (the gap of $F'_q$).** Let $F$ lie in (O2), with $\delta^{ac} < \infty$ and a gap at $U$. In the formal sense of this part:

1. $A_{F'_q}(U) = A(U)$.
2. $\delta^*(F'_q) = q\delta^*$ and $\delta^{ac}(F'_q) = q\delta^{ac}$. So $F'_q$ has a gap at $U$, with the same $A(U)$.
3. $\mathcal{B}(F'_q) = \mathcal{B}(F)$, $\Delta'_l(L) = q\Delta_{l + l_q}(L)$ where $q = p^{l_q}$, and $e_{F'_q}(L) = e_F(L)$ for $L \in \mathcal{B}(F)$. So the type of the gap (Definition 9.27.2) is the same for $F$ and $F'_q$, base by base.
4. Let $L \in \mathcal{B}(F)$ with $e(L) = 0$, so $\Delta_l(L) = \delta^*$ for $l \ge l_0$ (Lemma 9.27.1, part 1). If $q \ge p^{l_0}$, then $\Delta'_{l'}(L) = q\delta^*$ for each $l' \ge 0$. So for $F'_q$ the Frobenius levels over $L$ are flat from level $0$. For the gap step of a chain of Theorem 9.25.11 and $q = q_0$ there is $b' \in L_{s+1}$ with $\operatorname{dist}(t_1^q, L') = q\delta^* = \kappa_{L'}(b') < \nu(t_1^q - b')$ (Proposition 9.25.19, part 2).
5. For each gap, of either type, and each large $q$, there is $b_0 \in A(U)$ with $\nu(t_1^q - b_0) > q\delta^*$.
6. If $L \in \mathcal{B}(F)$ has $e(L) = 0$ and $L_+$ is a jump extension of $L$, then $C_D(L_+) = C_D(L)$ for each derivation $D$ of $L_+$ with $D(L) \subseteq L$ and finite constants.

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it, after a repair, which we apply: the lemma is stated in the formal sense of this part. Part 5 is the last sentence of Corollary 9.18.11 in a form at each level, and it uses Step 1 of the proof of Theorem 9.25.11. It no longer needs [Ax70]: that Step 1 and the existence of a gap step (Theorem 9.25.11, part 1) now rest on Theorems 9.17.10 and 9.17.12, part 1, which now have proofs without [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is the last claim of Proposition 9.25.19, part 2. Its proof uses only two facts. First, $F^h = F_q'^h(t_1)$ is purely inseparable over $F_q'^h$. Second, $A(U)$ is separable algebraic over $U$ (Theorem 9.16.2, or Lemma 9.25.9, part 1). So an element of $A(U)$ is separable over $U \subseteq F_q'^h$ and purely inseparable over $F_q'^h$, and it lies in $F_q'^h$. The argument does not need independence.

(2) $U^{ac}$ and $K^*$ are perfect, and $y \mapsto y^q$ is a bijection of each of them that multiplies values by $q$. So $\operatorname{dist}(t_1^q, K^*) = q\operatorname{dist}(t_1, K^*)$, and the same holds for $U^{ac}$.

(3) For a field $L$ between $U^r$ and $A \cdot U^r$ the field $L^*$ is perfect, so $\operatorname{dist}(t_1^q, L^*) = q\operatorname{dist}(t_1, L^*)$, and the same holds for $L_+^*$. So the conditions that define a gap step for $F'_q$ are the conditions for $F$, scaled by $q$. The fields are the same, by part 1, so $\mathcal{B}(F'_q) = \mathcal{B}(F)$. Next,
$$\Delta'_l(L) = p^{-l}\operatorname{dist}(t_1^{qp^l}, L) = q \cdot p^{-(l + l_q)}\operatorname{dist}(t_1^{p^{l + l_q}}, L) = q\Delta_{l + l_q}(L).$$
By Lemma 9.27.1, part 2,
$$e_{F'_q}(L) = \lim_l p^l(\Delta'_l(L) - q\delta^*) = \lim_l p^{l + l_q}(\Delta_{l + l_q}(L) - \delta^*) = e_F(L).$$

(4) $\Delta'_{l'}(L) = q\Delta_{l' + l_q}(L) = q\delta^*$ once $l' + l_q \ge l_0$. The second claim is Proposition 9.25.19, part 2.

(5) Some $b \in I$ has $\nu(t_1 - b) > \delta^*$ (Step 1 of the proof of Theorem 9.25.11). Since $I$ is the perfect hull of $A \cdot U^r$ (Step 0), $b^q \in A \cdot U^r$ for large $q$, and $\nu(t_1^q - b^q) > q\delta^*$. The field $A(U)$ is henselian, since it is relatively algebraically closed in the henselian field $F^h$, and $A(U)(t_1^q) \subseteq F^h$ is immediate over $A(U)$. So Lemma 9.18.6, part 1, with $K' = A(U)$ and the field $A \cdot U^r \subseteq A(U)^r$, gives $b_0 \in A(U)$ with $\nu(t_1^q - b_0) \ge \nu(t_1^q - b^q)$.

(6) This is Theorem 9.27.11, part 1, with $d = 0$. The splitting hypothesis holds by Lemma 9.25.9, part 5. $\square$

So $F$ and $F'_q$ have the same gap, with the same type at each base. What can be gained at the level $q$ must come from M. The next lemma is the form at the level $q$ of the argument of Lemma 9.18.10, part 2.

**Lemma 9.27.23 (transcendental type at the level $q$ gives M($F'_q$)).** Let $F$ lie in (O2). Let $V$ be $t_2$, or an element given by Lemma 9.18.10, part 1, for a finite piece $N = h(K_0(V))$ of $A(U)$. If $t_1^q$ has transcendental type over $K_0(V)$, then M($F'_q$) holds.

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it, after a repair, which we apply: the finiteness of $\operatorname{dist}(V, E^{ac})$ is cited from Theorem 9.10.16, part 5, or Lemma 9.11.8. The cited input is Theorems 3.47.2, 3.58.7 and 9.4.6. It does not use [Ax70]. For $q = 1$ this is the argument of Lemma 9.18.10, part 2, which then contradicts the failure of M($F$) (Remark 9.19.1). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $K_0(V)$ is in Setting RF: $V$ is transcendental over $K_0$, and $K_0(V) \subseteq F^h$ is immediate over $K_0$. So Theorem 3.47.2, part 3, gives M($K_0(V)$), as in the proof of Proposition 9.2.1, part 3, for $K_0(t_2)$. The field $K_0(V, t_1^q) \subseteq F^h$ is a valued function field over $k$ of rank one. Theorem 3.58.7, with the base $K_0(V)$ and $t = t_1^q$, gives M($K_0(V, t_1^q)$). Now we apply Theorem 9.4.6 to the function field $F'_q$, with $B = K_0(t_1^q) \subseteq F'_q$ and $\eta = V$, and we check its hypotheses. First, $V \in F_q'^h$: for $V = t_2$ this is clear, and otherwise $V \in A(U) = A_{F'_q}(U) \subseteq F_q'^h$ by Lemma 9.27.22, part 1. Second, $F'_q \subseteq h(B(V))$: $t_1^q \in B$, and $t_2 \in N(U) \subseteq N = h(K_0(V)) \subseteq h(B(V))$. Third, M($B(V)$) = M($K_0(V, t_1^q)$) holds, as shown. Fourth, $\operatorname{dist}(V, B^{ac}) < \infty$: here $B^{ac} = E^{ac}$, since $t_1$ is purely inseparable over $B$. For $V = t_2$ this is $\delta_2 < \infty$ (Corollary 9.12.3, part 1). For the other $V$ it is Theorem 9.10.16, part 5, as used in the proof of Remark 9.18.13, part 3, or Lemma 9.11.8. So Theorem 9.4.6 gives M($F'_q$). $\square$

For a field $N'$ with $N(U) \subseteq N' \subseteq A(U)$ consider the condition

(UF$_q$ at $N'$) $\operatorname{dist}(t_1^q, N') = q\delta^{ac}$.

We write (UF$_q$) for $N' = A(U)$.

**Proposition 9.27.24 (uniform flatness at the top).** Let $F$ lie in (O2).

1. For each such $N'$, $\operatorname{dist}(t_1^q, N') \le q\delta^{ac}$. The condition (UF$_q$ at $N'$) holds if and only if $t_1^q$ has transcendental type over $N'$.
2. (UF$_q$) holds if and only if $\operatorname{dist}(t_1^q, A \cdot U^r) = q\delta^{ac}$, if and only if $t_1$ has transcendental type over $A(U)^{1/q}$. If (UF$_q$) holds, then (UF$_{q'}$) holds for each $q' \ge q$.
3. If (UF$_q$ at $N$) holds for a finite piece $N$ of $A(U)$, then M($F'_q$) holds. If FIN holds at $U$, then (UF$_q$) implies M($F'_q$).
4. (UF$_1$ at $N$) fails for each finite piece $N$, and under FIN (UF$_1$) fails.
5. If M($F'_q$) implies M($F$), then $\operatorname{dist}(t_1^q, N) < q\delta^{ac}$ for each finite piece $N$, and under FIN (UF$_q$) fails.

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it. The monotonicity in part 2 is elementary and does not use [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $N'^{ac} = U^{ac}$, and $\operatorname{dist}(t_1^q, U^{ac}) = q\delta^{ac}$ (Lemma 9.27.22, part 2). By Lemma 9.17.8, part 1, applied to $a^{1/q} \in U^{ac}$, each $a \in U^{ac}$ has $\nu(t_1^q - a) < q\delta^{ac}$. If $\operatorname{dist}(t_1^q, N') = q\delta^{ac}$, then Lemma 9.6.1, part 2, gives the transcendental type. Conversely, let the type be transcendental, and suppose that $s = \operatorname{dist}(t_1^q, N') < q\delta^{ac}$. Some $a \in U^{ac}$ has $\nu(t_1^q - a) > s$, and $a$ is algebraic over $N'$. This contradicts Lemma 9.6.1, part 1.

(2) Lemma 9.18.6, part 1, with $K' = A(U)$, which is henselian (proof of Lemma 9.27.22, part 5), and $L = A \cdot U^r$, gives $\operatorname{dist}(t_1^q, A \cdot U^r) = \operatorname{dist}(t_1^q, A(U))$. The Frobenius map carries $A(U)^{1/q}$ onto $A(U)$ and multiplies values by $q$, so the type of $t_1$ over $A(U)^{1/q}$ is the type of $t_1^q$ over $A(U)$. For the monotonicity: $A(U)^{1/q} \subseteq A(U)^{1/q'}$, so $q^{-1}\operatorname{dist}(t_1^q, A(U)) \le q'^{-1}\operatorname{dist}(t_1^{q'}, A(U)) \le \delta^{ac}$, and equality at $q$ gives equality at $q'$.

(3) Let $N = h(K_0(V))$ as in Lemma 9.18.10, part 1. The rank is one, so $K_0(V)$ is dense in $N$, and $\operatorname{dist}(t_1^q, K_0(V)) = \operatorname{dist}(t_1^q, N) = q\delta^{ac}$. Also $K_0(V)^{ac} = U^{ac}$. By the proof of part 1, each $a \in U^{ac}$ has $\nu(t_1^q - a) < q\delta^{ac}$, so Lemma 9.6.1, part 2, gives the transcendental type of $t_1^q$ over $K_0(V)$. Lemma 9.27.23 gives M($F'_q$). Under FIN, $A(U)$ is itself a finite piece.

(4) Lemma 9.18.10, part 2, gives $\operatorname{dist}(t_1, N) < \delta^{ac}$. Under FIN take $N = A(U)$, as in Corollary 9.18.11, part 1.

(5) M($F$) fails (Remark 9.19.1), so M($F'_q$) fails. Part 3 then excludes (UF$_q$ at $N$). $\square$

**Corollary 9.27.25 (the level-$q$ dichotomy on (O2)).** Let $F$ lie in (O2). For each $q = p^l$ and each finite piece $N$ of $A(U)$, at least one of the following holds:

1. $\operatorname{dist}(t_1^q, N) < q\delta^{ac}$;
2. M($F'_q$) holds, while M($F$) fails.

Under FIN the same holds with $N = A(U)$.

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it, after a repair, which we apply: we state the plain dichotomy, without a link to Question 3.45.16, and without the claim that it is an exact form of Remark 9.18.12, part 2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Proposition 9.27.24, parts 1 and 3, and Remark 9.19.1. $\square$

This locates where a uniform estimate would act. To reach $q\delta^{ac}$ at one level $q$, over one finite piece, already gives M at that level. The numbers $p^{-l}\operatorname{dist}(t_1^{p^l}, A(U))$ increase to $\delta^{ac}$ under FIN (the last sentence of Corollary 9.18.11). So under FIN the first case for all $q$ says that the type of $t_1$ over $A(U)^{1/q}$ stays algebraic at each finite level, and becomes transcendental only over $A(U) \cdot K^*$ (Corollary 9.18.11, part 2).

The second case of Corollary 9.27.25 asks for a descent of M along the purely inseparable extension $F/F'_q$. We state it as a question on a class that is not defined by the failure of M.

**Question 9.27.26 ((MS1), the inseparable descent).** Let $F$ be data of T5-R in cell 4 with $\tau(F) = 2$, or data of T5-R with $F \not\subseteq \operatorname{cl}(t_1) \cup \operatorname{cl}(t_2)$, and let $q = p^l$. Does M($F'_q$) imply M($F$)?

Status: open. It comes from the round 21 research notes, and the referee report on them asked for this form. On (O2), where M($F$) fails (Remark 9.19.1), a positive answer says that M($F'_q$) fails for each $F$ in (O2) and each $q$. In particular, by Proposition 9.27.24, part 3, (UF$_q$ at $N$) then fails for each finite piece $N$. The converse is not known, since Lemma 9.27.23 gives only a sufficient condition for M($F'_q$). By Proposition 9.27.28 below, $F'_q$ is not dense in $F$ on (O2), so (MS1) is never a case of Question 3.45.16.

This statement is not in Lean.

**Question 9.27.27 ((MS2), the passage to the top).** Let $F$ lie in (O2) with a gap at $U$ of independent type. Does (UF$_q$ at $N$) hold for some $q$ and some finite piece $N$ of $A(U)$?

Status: open. It comes from the round 21 research notes. We do not conjecture an answer. The type of the gap lives at the base of the gap step, at the bottom of the tower over $U^r$ (Lemma 9.27.22, part 4), and M sees only the top, $A(U)$, through Lemma 9.27.23 and Proposition 9.27.24. On (O2), (MS1) alone already excludes (UF$_q$ at $N$) for each $q$ and $N$. So (MS1) and (MS2) together exclude an independent gap on (O2): (MS2) gives (UF$_q$ at $N$), Proposition 9.27.24, part 3, gives M($F'_q$), and (MS1) gives M($F$), against Remark 9.19.1. Fields of (O2) with a dependent gap, fields on which FIN fails, and statement (b) of Corollary 9.19.6 would all remain.

This statement is not in Lean.

Is $F'_q$ dense in $F$? If it were, (MS1) would be a case of Question 3.45.16. It is not.

**Proposition 9.27.28 (Proposition R21, $F'_q$ is not dense in $F$).** Let $F$ be data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$. This holds for each $F$ in (O2) (Lemma 9.8.5). Let $q = p^l$ with $l \ge 1$, and put $\rho_q = \operatorname{dist}(t_1, F'_q)$.

1. The closure of $F'_q$ in $\hat F$ lies in $\hat F^p(x, t_2)$, and $t_1 \notin \hat F^p(x, t_2)$. So $F'_q$ is not dense in $F$.
2. $\rho_q \le \delta_1 = \operatorname{dist}(t_1, U^{ac}) = \delta^{ac}$.
3. $\rho_q \ge \operatorname{dist}(t_1, A(U))$ if $F$ lies in (O2), and $\rho_q$ is nonincreasing in $q$.

Status: a result of this project. It comes from the referee report on the round 21 research notes, which proves it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $k$ is perfect and $t_1^q = (t_1^{q/p})^p$, so $F'_q = k(x, t_1^q, t_2) \subseteq F^p(x, t_2) \subseteq \hat F^p(x, t_2)$. The field $\hat F^p$ is complete, since the Frobenius map multiplies values by $p$, and $\hat F^p(x, t_2)$ is finite over it, hence complete, hence closed in $\hat F$. Theorem 9.12.2, part 1, gives $t_1 \notin \hat F^p(x, t_2)$, since $F \not\subseteq \operatorname{cl}(t_2)$. So $t_1$ is not in the closure of $F'_q$.

(2) By Theorem 9.12.2, part 1, $\delta_1$ is finite and $\partial_1$ is bounded on $F$ with the constant $\delta_1$, and by Lemma 9.11.2, part 2, also on $\hat F$: $\nu(\partial_1y) \ge \nu(y) - \delta_1$. It kills $F^p$, $x$ and $t_2$, hence $F'_q$. For $c \in F'_q$ put $y = t_1 - c$. Then $\partial_1y = 1$, so $0 \ge \nu(t_1 - c) - \delta_1$. Take the supremum over $c$. Last, $\delta_1 = \delta^{ac}$ by the definitions, since $U = K_0(t_2)$.

(3) $A(U) \subseteq F_q'^h$ by the proof of Lemma 9.27.22, part 1, which uses only that $F^h/F_q'^h$ is purely inseparable. The rank is one, so $F'_q$ is dense in $F_q'^h$. So $\rho_q = \operatorname{dist}(t_1, F_q'^h) \ge \operatorname{dist}(t_1, A(U))$. For the monotonicity: $F'_{pq} \subseteq F'_q$. $\square$

So (MS1) is never a case of Question 3.45.16 on (O2), and a positive answer to Question 3.45.16 would not help. Theorem 9.4.6 cannot be applied with $B = F'_q$ and $\eta = t_1$: its hypothesis $\operatorname{dist}(\eta, B^{ac}) < \infty$ fails, since $t_1$ is purely inseparable over $F'_q$, so $\operatorname{dist}(t_1, F_q'^{ac}) = \infty$. The finite quantity that we have instead is $\rho_q$, the distance to $F'_q$ itself, together with the bounded derivation $\partial_1$ that vanishes on $F'_q$. Under FIN, $\operatorname{dist}(t_1, A(U)) < \delta^{ac}$ on (O2) (Proposition 9.27.24, part 4), so the interval $[\operatorname{dist}(t_1, A(U)), \delta^{ac}]$ that contains $\rho_q$ has positive length.

**Remark 9.27.29 (the type of the gap and FIN).** Let $F$ lie in (O2).

1. Suppose that FIN holds at $U$. Then the field $F_V$ of Proposition 9.19.3 lies in (O2), has no gap on side 2, and M($F_V$) holds if and only if M($F$) holds. So, for the question whether (O2) is empty, each field of (O2) with FIN at $U$ can be replaced by a field of (O2) with no gap at its second base. On $F_V$ the type of the gap on side 2 is not defined.
2. If FIN holds at both bases for each field of (O2), then (O2) is empty if and only if statement (b) of Corollary 9.19.6 holds. The type of the gap plays no role in this equivalence.
3. The condition (UF$_q$) is the same for $F$ and for each field $F_N$ of Proposition 9.19.9, since these fields share $t_1$, $A(U)$ and $\delta^{ac}$ (Proposition 9.19.9, part 5). So (UF$_q$) is invariant along the chains of Remark 9.19.16, while the gap and its type need not be preserved: the gap can disappear (part 1).

Status: a result of this project. It comes from the round 21 research notes, and the referee report on them checked it, after a repair, which we apply: part 3 says "need not be preserved: the gap can disappear (part 1)". The proof is a list of citations: part 1 is Proposition 9.19.3, parts 3 to 5; part 2 is the last claim of Corollary 9.19.6, and the other direction holds vacuously; part 3 is Proposition 9.19.9, part 5, and the definition of (UF$_q$). The proof in this section has not had an outside reading.

This statement is not in Lean.

**Remark 9.27.30 (what Parts A to D give for FIN, for statement (b) and for M).** Let $F$ lie in (O2).

1. (FIN.) Nothing in Parts A to D implies FIN or its negation. If FIN holds at $U$, the gap need not be studied at $U$: by Proposition 9.19.3, part 5, and Corollary 9.19.6, $A(U) = U^h(V)$, and the field $F_{W,V}$ has no gap. In that case Proposition 9.27.16, part 6, gives the number $\Lambda(A(U))$, and $(p - 1)$ times the sum of the $|d_i|$ along each chain from $U^r$ to $A \cdot U^r$ is at least $\Lambda(A(U)) - \Lambda_2$. So $\Lambda(A(U)) - \Lambda_2$ bounds $(p - 1)$ times the sum of the $|d_i|$ from below.
2. (Statement (b).) Parts A to D give no information on statement (b) of Corollary 9.19.6. Its condition is $A(E) = N(E)$ and $A(U) = N(U)$. If $A(U) = N(U)$, then $A \cdot U^r = U^r$, so $A \cdot U^r/U^r$ is trivial, each chain is trivial, and $\mathcal{B}(F)$ is empty on that side (Proposition 9.25.19, part 1). The same holds for $A \cdot E^r/E^r$ on side 1. So the derivation test has nothing to act on in exactly the case that (b) is about.
3. (M.) No case of (O2) is closed. (a) For a gap of independent type, Proposition 9.25.19, part 2, applies at each gap-step base $L$ with $e(L) = 0$, and Lemma 9.27.1 makes this a condition on the base, not on the chain. This does not close the case: the descent along the non-dense purely inseparable step $F'_q \subseteq F$ (Remark 9.18.12, part 3, and Proposition 9.27.28) remains open; Question 3.45.16 does not apply to it. (b) For a gap of dependent type, a purely inseparable partner exists ([Kuh10b, Proposition 4.2] and Proposition 9.25.6). Over the perfect hull the step stays, but it becomes independent ([Kuh10b, Section 4.1, after Proposition 4.2] and Lemma 9.25.4). Proposition 9.27.16, part 5, gives a numerical criterion for this type, but no closure. (c) No mixed configuration is known in (O2). Example 9.27.4 is mixed, but its base has transcendence degree $2$.

Status: a result of this project. It comes from the round 20 research notes, where it is a proposition, and the referee report on them checked it, after repairs, which we apply: we cite Proposition 9.19.3, part 5; we say that the number bounds $(p - 1)$ times the sum of the $|d_i|$ from below; the pointer for the inseparable descent is Remark 9.18.12, part 3, and Question 3.45.16; the partner is cited from [Kuh10b, Proposition 4.2] and Proposition 9.25.6; the sentence on the perfect hull says that the step stays and becomes independent; the sentence on (b) is restricted to $A \cdot U^r/U^r$ and $A \cdot E^r/E^r$; and we say that no mixed configuration is known in (O2). We present it as a remark. The proof is the list of citations in it. The proof in this section has not had an outside reading.

This statement is not in Lean.

### What stays open

1. The sign of $e$ on $\mathcal{B}(F)$ for a datum of T5-R, and in particular on (O2). Whether a gap on (O2) can be mixed.
2. Whether $\Lambda(N) > \Lambda_2$ for some finite piece $N$ of $A(U)$ on (O2). By Corollary 9.27.18 this is a property of the Hasse jet of $t_2$ at a generator $V$ of $N$.
3. The reverse inequality in Question 9.27.15, and its weak form.
4. Whether the best constant of an Euler derivation $E_i$ jumps along a step inside $A \cdot U^r$.
5. Questions 9.27.26 and 9.27.27, (MS1) and (MS2).
6. Whether $\rho_q < \delta^{ac}$, and whether $\rho_q$ is attained.
7. The uniform estimate in $q$ for $p^{-l}\operatorname{dist}(t_1^{p^l}, A(U))$ that Remark 9.18.12, part 2, asks for.

### Exercises

1. Let $D$ be a derivation of a valued field $L$, and let $L'/L$ be an extension with a derivation $D'$ that extends $D$. Show that $C_D(L) \le C_{D'}(L')$, and that $C_D(L) = -\infty$ if and only if $D = 0$. *Hint:* the supremum over a larger set is larger; if $D \ne 0$, some $y$ has $Dy \ne 0$.
2. In the situation of Proposition 9.27.8, show directly that $C_1 = C_0$ if $d = 0$, without the $\epsilon$ argument. *Hint:* use Theorem 9.27.11, part 1, or show that $T \le C_0$ with Lemma 9.25.15.
3. Let $L$ be a field of characteristic $p$ that contains $x_1^{1/p}$. Show that no derivation $D$ of $L$ has $D(x_1) = x_1$. *Hint:* $x_1 = (x_1^{1/p})^p$.
4. For $g = X^p - X$ and $h = 1$, compute $Q_j = g^{[j]}h - gh^{[j]}$ for each $j \ge 1$, and check the identity of Step 4 of the proof of Lemma 9.27.17. *Hint:* $Q_1 = -1$, $Q_p = 1$, and the other $Q_j$ vanish, since $\binom{p}{j} \equiv 0$ modulo $p$ for $0 < j < p$.
5. In the model of Example 9.27.12 with $\delta_V < 0$, compute $\Lambda(N)$ and $\Lambda_2$ for $N = h(K_0(V))$ with Proposition 9.27.16, and check that $\Lambda(N) - \Lambda_2 = (p - 1)|\delta_V|$. *Hint:* $\partial_V t_2 = -1$.
6. Show that $e_{F'_q}(L) = e_F(L)$ from the identity $\Delta'_l(L) = q\Delta_{l + l_q}(L)$. *Hint:* write $p^l(\Delta'_l(L) - q\delta^*) = p^{l + l_q}(\Delta_{l + l_q}(L) - \delta^*)$.
7. Show that $\rho_q = \operatorname{dist}(t_1, F'_q)$ is nonincreasing in $q$, and that $\rho_q = \operatorname{dist}(t_1, F_q'^h)$. *Hint:* $F'_{pq} \subseteq F'_q$, and in rank one a field is dense in its henselization.

### What this section does not prove

1. It does not decide whether the gap at $U$ of a field of (O2) is of independent or of dependent type. It does not decide whether the function $e$ takes both signs on $\mathcal{B}(F)$ for some datum.
2. It does not prove that the best constant of $D_2$ or of an Euler derivation jumps along any step on (O2). By Corollary 9.27.18 the question for $D_2$ on the first step is a question about the Hasse jet of $t_2$, and nothing known about (O2) constrains it.
3. It does not prove the converse of the jump bound (Question 9.27.15).
4. It does not answer (MS1) or (MS2), and so it does not exclude an independent gap on (O2).
5. It does not prove FIN, statement (b) of Corollary 9.19.6, or M on (O2). Target T5 stays open.

### The next step

The descent across the purely inseparable step $F'_q \subseteq F$ is the place where M would have to pass. Theorem 9.4.6 does not apply there, since $t_1$ has infinite distance to $F_q'^{ac}$. What is available is the finite distance $\rho_q$ of $t_1$ to $F'_q$ itself and the bounded derivation $\partial_1$, which vanishes on $F'_q$ and has $\partial_1t_1 = 1$. The next step is to state and prove an analogue of Theorem 9.4.6 across a purely inseparable step built on these two facts. A candidate form is: let $E' \subseteq F$ with $F = E'(z)$, $z^q \in E'$, M($E'$), a derivation $D$ of $\hat F$ with $D(E') = 0$, $Dz = 1$, bounded with the constant $C$, and $\operatorname{dist}(z, E') < \infty$; then M($F$), under an extra hypothesis to be found. In the dense case of Question 3.45.16 such a $D$ cannot exist, so the analogue would cover exactly the case that is not dense. It should first be tested on fields outside (O2) where M is known. A second, independent step is to compute or bound $\rho_q$.

### Status

- Lemma 9.27.1, Proposition 9.27.3, Example 9.27.4, Propositions 9.27.5, 9.27.7, 9.27.8 and 9.27.16, Lemmas 9.27.6 and 9.27.10, Remark 9.27.9, Theorem 9.27.11, part 1, Example 9.27.12, Corollary 9.27.13 and Proposition 9.27.14 are results of this project from the round 20 research notes. The referee report on those notes checked them, and we apply its repairs. Definition 9.27.2 is from the same notes, with the repair that $\mathcal{B}(F)$ is nonempty.
- Theorem 9.27.11, part 2, and Lemma 9.27.10, parts 1 and 2, come from the referee report on the round 20 notes. Proposition 9.27.28 comes from the referee report on the round 21 notes.
- Lemma 9.27.17, Corollary 9.27.18, Lemma 9.27.19, Propositions 9.27.20 and 9.27.24, Corollaries 9.27.21 and 9.27.25, Lemmas 9.27.22 and 9.27.23 and Remark 9.27.29 are results of this project from the round 21 research notes. The referee report on those notes checked them, and we apply its repairs. Lemma 9.27.19 is not new: it is the swapped form of a consequence of Proposition 9.18.7.
- Remark 9.27.30 is a proposition of the round 20 notes, presented as a remark with all the repairs of the referee report.
- Questions 9.27.15, 9.27.26 and 9.27.27 are open.
- No result of this section uses [Ax70]. The existence of a gap step and Lemma 9.27.22, part 5, rest on Theorem 9.25.11, which no longer needs [Ax70].
- Parts of Lemma 9.27.1, Proposition 9.27.8, Theorem 9.27.11, Corollary 9.27.13 and Lemma 9.27.17 are in Lean, in `Singularity.T5DerivationBound` (tamnd/singularity-lean#925). These are the steps about real numbers and about one derivation on a split polynomial. None of the other statements is in Lean.
- No outside expert has read this section.

### Notes and references

The section takes the derivation test of Section 9.25 to the gap step itself. The step that makes this possible is that the bound is not pushed up through the immediate algebraic extension, but brought down from $\hat F$, where Corollary 9.12.3 gives it on (O2). The test is then a statement about the growth of a best constant (Proposition 9.27.8), and the jump bound (Theorem 9.27.11) is the derivation test of Lemma 9.25.15 read in reverse. The Hasse-Taylor form of Lemma 9.27.17 uses the pseudo Cauchy sequences of Kaplansky [Kap42] through Lemmas 3.58.3 and 3.58.4. Kuhlmann's classification of Artin-Schreier defects [Kuh10b], with the correction [Kuh18], enters through Section 9.25: Proposition 9.25.5 is the statement after [Kuh10b, Proposition 4.2] in rank one, and Proposition 9.25.6 rests on [Kuh10b, Proposition 4.2]. The correction [Kuh18] concerns [Kuh10b, Lemma 4.12], which we do not use. A referee of the project checked the round 20 and round 21 notes and asked for the repairs that are in this text. The sharper jump bound of Theorem 9.27.11, part 2, and Proposition 9.27.28 are the referee's own additions.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used it through Step 1 of the proof of Theorem 9.25.11, for the existence of a gap step and for Lemma 9.27.22, part 5. That step uses Theorems 9.17.10 and 9.17.12, part 1, which now have proofs without it.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations, $p$-bases and separable algebraic extensions, and the extension of derivations along them.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their two types, through Lemmas 3.58.3, 3.58.4 and 3.58.5, in Example 9.27.4 and Lemma 9.27.17.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: Proposition 4.2 and the statement after it, through Propositions 9.25.5 and 9.25.6, in Example 9.27.4 and Remark 9.27.30.
- [Kuh18] F.-V. Kuhlmann, Correction and notes to the paper "A classification of Artin-Schreier defect extensions and characterizations of defectless fields", Illinois J. Math. 63 (2019), 463-468, arXiv 1812.01836. Used: only to check that the results of [Kuh10b] that we cite are not affected.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations in rank one lie in the completion, and immediate extensions.
