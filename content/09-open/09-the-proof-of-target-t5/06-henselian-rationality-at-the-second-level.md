---
title: Henselian rationality at the second level
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Henselian rationality at the second level

This section studies Target T5-HR (Definition 9.1.5). Chapter 4 proves the henselian rational form at the first level (Theorem 4.1.2). Its proof has four parts: a tame reduction, a chain of Artin-Schreier defect steps, the dominant index theorem (Theorem 4.4.4) for one step, and the tame descent (Section 4.6). At the second level the base of the steps is $N_1 = h(k(x, t_1))$ in the place of $K_0^h = h(k(x))$. The section shows which parts of the proof of Chapter 4 go through with this base, and where each part stops. The tame reduction and the chain go through (Proposition 9.6.7). The dominant index theorem does not. Its proof uses the grading of Lemma 4.3.5 by the cosets of $\Gamma$, and this grading has no analogue for the inseparable direction $t_1^{1/q}$ of the Frobenius base. We give a repair by Hasse derivatives (Proposition 9.6.13). It is an approximate grading with a small loss, and it is not enough for the exact statement of Corollary 4.3.12. We state the obstructions exactly (Question 9.6.18), and we end with the subfamily of Section 3.60 where T5-HR is known (Example 9.6.19).

The section proves no case of T5-HR beyond the cases of Section 3.60 and the two kinds of steps of Proposition 9.6.10. It does not prove T5-HR in any cell.

### Setting

We keep the data of Target T5 (Definition 9.1.1): the field $k$, the elements $x = (x_1, \dots, x_m)$, $K_0 = k(x)$, the group $\Gamma$, the elements $t_1$ and $t_2$, the fields $E = K_0(t_1)$ and $F = E(t_2)$, the distances $\lambda_1$ and $\lambda_2$, $\Omega = \hat F$, $N_1 = h(E)$ and $N_2 = h(F)$. Let $\tilde\Omega$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$. For a subfield $L$ of $\tilde\Omega$ and $u \in \tilde\Omega$ we write $\operatorname{dist}(u, L) = \sup\nu(u - L)$. The field $L^{ac}$ is the algebraic closure of $L$ in $\tilde\Omega$, and for a power $q$ of $p$ the field $L^{1/q}$ is the set of the $u \in \tilde\Omega$ with $u^q \in L$. The approximation type of Definition 3.58.2 is taken over a subfield of $\tilde\Omega$. Every subfield of $\tilde\Omega$ has rank one. Since $\nu$ has rank one, $E$ is dense in $N_1$ and $F$ is dense in $N_2$. So $\lambda_1 = \operatorname{dist}(t_1, h(K_0))$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$. A *defect step* over a henselian field $L$ is an extension $L(\theta)/L$ of degree $p$, immediate, with $\wp(\theta) = \theta^p - \theta \in L$.

### Algebraic approximations and the transcendental type

The first lemma connects the approximation type with the approximation by algebraic elements. It is the tool that replaces the class separation of Lemma 4.2.33 in several places below.

**Lemma 9.6.1 (algebraic approximations and the type).** Let $\Omega'$ be an algebraically closed field with a valuation $\nu$ of rank one, let $L \subseteq \Omega'$ be a subfield, and let $y \in \Omega'$ with $\lambda = \operatorname{dist}(y, L) < \infty$.

1. If the approximation type of $y$ over $L$ is transcendental, then $\nu(y - a) < \lambda$ for each $a \in \Omega'$ that is algebraic over $L$.
2. Conversely, if $\nu(y - a) < \lambda$ for each $a \in \Omega'$ that is algebraic over $L$, then the approximation type of $y$ over $L$ is transcendental.
3. Let the approximation type of $y$ over $L$ be transcendental, and let $L'$ be a field with $L \subseteq L' \subseteq \Omega'$ and $L'/L$ algebraic. Then $\operatorname{dist}(y, L') = \lambda$, the supremum is not attained, and the approximation type of $y$ over $L'$ is transcendental.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean. Only the conclusion of part 1 in one case is in Lean, for the field $F_{ex}$ of the Lean form of Setting 9.71.6, with $\Omega'$ the Hahn field `HahnSeries ℝ k`, $L = K_0$, $y = t_1$ and $\lambda = 1$. This is the named statement `Singularity.T5ExchangeFailureHahn.FirstLevelAlgebraicDistance` (tamnd/singularity-lean#1188): each element of the Hahn field that is algebraic over $K_0$ has $\nu(t_1 - \beta) < 1$. `Singularity.T5ExchangeFailureHahn.firstLevelAlgebraicDistance_holds` proves it (tamnd/singularity-lean#1191). The Lean proof does not use the approximation type. It uses (M1) of Section 3.55 and the best approximations of Kaplansky ([Kap42], Theorem 3).

*Proof.* (1) The set $\nu(y - L)$ has no largest element, so there are $c_n \in L$ such that $\gamma_n = \nu(y - c_n)$ increases strictly with the limit $\lambda$. Let $a$ be algebraic over $L$, let $f \in L[X]$ be its minimal polynomial, and write $f = u\prod_{i = 1}^d(X - r_i)$ in $\Omega'[X]$, with $u \in L^\times$ and with multiplicity. Let $J$ be the set of the $i$ with $\nu(y - r_i) \ge \lambda$. Let $i \in J$. Then $\nu(y - c_n) = \gamma_n < \lambda \le \nu(y - r_i)$, so $\nu(c_n - r_i) = \gamma_n$. Let $i \notin J$. Then $\gamma_n > \nu(y - r_i)$ for large $n$, and then $\nu(c_n - r_i) = \nu(y - r_i)$. So for large $n$
$$\nu(f(c_n)) = \nu(u) + |J|\gamma_n + \sum_{i \notin J}\nu(y - r_i).$$
The type fixes the value of $f$: there is $\gamma \in \nu(y - L)$ such that $\nu(f(c))$ is the same for all $c \in L$ with $\nu(y - c) \ge \gamma$. For large $n$ we have $\gamma_n \ge \gamma$. So $|J|\gamma_n$ is constant for large $n$, and $J$ is empty. Since $a$ is one of the $r_i$, $\nu(y - a) < \lambda$.

(2) The elements of $L$ are algebraic over $L$. So $\nu(y - c) < \lambda$ for each $c \in L$, and $\nu(y - L)$ has no largest element. Let $g \in L[X]$ be nonzero, and write $g = u\prod_i(X - r_i)$ in $\Omega'[X]$. If $g$ is constant, there is nothing to show. Otherwise let $e = \max_i\nu(y - r_i)$. Then $e < \lambda$, so there is $\gamma \in \nu(y - L)$ with $\gamma > e$. For $c \in L$ with $\nu(y - c) \ge \gamma$ we have $\nu(c - r_i) = \nu(y - r_i)$ for each $i$, so $\nu(g(c)) = \nu(u) + \sum_i\nu(y - r_i)$ is the same for all these $c$. So the type fixes the value of $g$, and it is transcendental.

(3) By (1), $\nu(y - c) < \lambda$ for each $c \in L'$, because $c$ is algebraic over $L$. So $\operatorname{dist}(y, L') \le \lambda$, and the supremum is not attained. Since $L \subseteq L'$, $\operatorname{dist}(y, L') \ge \lambda$. Each element that is algebraic over $L'$ is algebraic over $L$, so (1) and (2) over $L'$ give the transcendental type over $L'$. $\square$

Part 3 is Proposition HR3c-b of the research notes. The notes reach it through a pseudo Cauchy sequence; the direct proof above is shorter.

**Remark 9.6.2 (condition (T) is cell 2).** Section 3.60 works in Setting H, inside the field $H$ of Hahn series, with condition (T): $\lambda_2 = \operatorname{dist}(t_2, N_1) < \infty$, and $\nu(t_2 - z) < \lambda_2$ for each $z \in \bar H$ that is algebraic over $N_1$ (Definition 3.60.1, part 4). Lemma 9.6.1, parts 1 and 2, with $\Omega' = \bar H$ and $L = N_1$, shows that (T) holds if and only if $\lambda_2 < \infty$ and the approximation type of $t_2$ over $N_1$ is transcendental. By Lemma 3.58.5, part 2, this type is transcendental if and only if the type of $t_2$ over $E$ is transcendental. So (T) is cell 2 with $\lambda_2 < \infty$, and Theorem 9.3.3 gives M($F$) under (T). The open part of Section 3.60 is T5-HR in cell 2, not T5-R.

This statement is not in Lean.

### The Frobenius distance and the exact Artin-Schreier distance

**Lemma 9.6.3 (the Frobenius distance).** Let $N \subseteq \tilde\Omega$ be a subfield, and let $u \in \tilde\Omega$.

1. $\operatorname{dist}(u^p, N) = p\operatorname{dist}(u, N^{1/p})$, and one supremum is attained exactly when the other supremum is attained.
2. If the approximation type of $u$ over $N$ is transcendental and $\operatorname{dist}(u, N) < \infty$, then $\operatorname{dist}(u^p, N) = p\operatorname{dist}(u, N)$, and neither supremum is attained.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The map $c \mapsto c^p$ is a bijection of $N^{1/p}$ onto $N$, and $\nu(u^p - c^p) = \nu((u - c)^p) = p\nu(u - c)$. So $\nu(u^p - N) = p\nu(u - N^{1/p})$ as sets. (2) The field $N^{1/p}$ is algebraic over $N$. By Lemma 9.6.1, part 3, $\operatorname{dist}(u, N^{1/p}) = \operatorname{dist}(u, N)$, and the supremum over $N^{1/p}$ is not attained. Part 1 gives the claim for $u^p$. $\square$

At the first level, Lemma 4.2.33, part 2, gives $\operatorname{dist}(u, K_0^{1/p}) = \operatorname{dist}(u, K_0)$ for a monomial base $K_0$ from the class separation of Lemma 4.2.18: an element of $K_0$ is $w_0^p + \sum_{a \ne 0}z^aw_a^p$, and the terms with $a \ne 0$ have values outside $p\Gamma_0$, so they cannot cancel against $(u - w_0)^p$. At the second level there is no such separation. The field $N_1$ has the $p$-basis $(x, t_1)$ (Lemma 3.60.3, part 3), so an element of $N_1$ is a sum of terms $x^at_1^jw_{a,j}^p$, and for $a = 0$ and $j \ne 0$ the value of $t_1^jw_{0,j}^p$ can lie in $p\Gamma$. Lemma 9.6.3, part 2, replaces the class separation by the transcendental type.

**Lemma 9.6.4 (the exact Artin-Schreier distance).** Let $L \subseteq \tilde\Omega$ be a subfield, and let $\vartheta \in \tilde\Omega$ have the transcendental type over $L$ with $d = \operatorname{dist}(\vartheta, L) < \infty$. Put $w = \wp(\vartheta)$ and $\mu = \operatorname{dist}(w, L)$, and assume that $\mu \le 0$. Then $d = \mu/p$, and the supremum $d$ is not attained. If $\mu < 0$, the supremum $\mu$ is not attained.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* We follow the proof of Lemma 4.2.34, with Lemma 9.6.3 in the place of Lemma 4.2.33. For $u, v \in \tilde\Omega$ we have $\operatorname{dist}(u + v, L) \ge \min(\operatorname{dist}(u, L), \operatorname{dist}(v, L))$, with equality if the two distances differ. This is the argument of Lemma 4.2.15, part 4: it uses only the ultrametric inequality. By Lemma 9.6.3, part 2, $\operatorname{dist}(\vartheta^p, L) = pd$. Also $\operatorname{dist}(-\vartheta, L) = d$. If $d > 0$, then $\mu \ge \min(pd, d) > 0$, which is false. So $d \le 0$. If $d < 0$, then $pd < d$, and the equality case gives $\mu = pd$. If $d = 0$, then $\mu \ge 0$, so $\mu = 0 = pd$. So $d = \mu/p$. The supremum $d$ is not attained, because the type is transcendental.

Let $\mu < 0$. Then $\mu < d < 0$. Let $c \in L$. There is $b \in L$ with $\nu(\vartheta - b) > \mu$. Then $w - c = (\vartheta^p - (c + b)) - (\vartheta - b)$. By Lemma 9.6.3, part 2, the supremum $\operatorname{dist}(\vartheta^p, L) = \mu$ is not attained, so the first term has a value less than $\mu$. The second term has a value larger than $\mu$. So $\nu(w - c) < \mu$. $\square$

### The generators of T5-HR give new data

Section 9.1 notes that T5-HR does not give M for the fields between $F$ and $L$. The next lemma says what it gives.

**Lemma 9.6.5 (new data).** Let $L$ be as in Definition 9.1.5, and let $t'_1, t'_2 \in L$ with $L = h(k(x, t'_1, t'_2))$ inside $L$. Put $F' = k(x, t'_1, t'_2)$.

1. The elements $x, t'_1, t'_2$ are algebraically independent over $k$, and $(x, t'_1, t'_2)$ are data of Target T5 for the field $F'$.
2. If M($F'$) holds, then M($F''$) holds for each field $F''$ with $F' \subseteq F'' \subseteq L$ and $[F'' : F'] < \infty$.
3. M($F'$) holds if $\lambda'_1 = \operatorname{dist}(t'_1, K_0) = \infty$, or if the approximation type of $t'_2$ over $K_0(t'_1)$ is transcendental. This includes the case $\operatorname{dist}(t'_2, K_0(t'_1)) = \infty$.

Status: a result of this project; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $L$ is finite over $N_2$, and $N_2$ is algebraic over $F$. So $L$ has the transcendence degree $m + 2$ over $k$. The field $L$ is algebraic over $F'$, so $F'$ has the transcendence degree $m + 2$, and its $m + 2$ generators over $k$ are algebraically independent. The field $L$ is immediate over $N_2$, and $N_2$ is immediate over $K_0$. So $L$ has the value group $\Gamma$ and the residue field $k$. Each subfield of $L$ that contains $K_0$ has the same value group and residue field. So $K_0(t'_1)/K_0$ and $F'/K_0(t'_1)$ are immediate, and the valuation of $F'$ has rank one and is trivial on $k$. This is Definition 9.1.1 for $(x, t'_1, t'_2)$. (2) The field $L$ is a henselization of $F'$, so $F'' \subseteq F'^h$, and Lemma 3.45.8 applies. (3) If $\lambda'_1 = \infty$, Proposition 9.2.1 for the new data gives M($F'$). If the type of $t'_2$ is transcendental, Theorem 9.3.3 for the new data gives M($F'$). If $\operatorname{dist}(t'_2, K_0(t'_1)) = \infty$, the type is transcendental by Proposition 9.2.3. $\square$

The lemma does not give M($F$), and it does not give M for a field $F(\theta)$ with $\theta \in L$. The field $F'$ need not contain $F$, and $F$ need not lie in a finite extension of $F'$ inside $L$ that we control. To go from M($F'$) to M($F$) we would need a descent inside $L$. This is a question of the kind of Question 3.59.15, and it is open. If $F \subseteq F' \subseteq N_2$, then $F'/F$ is finite, $F' \subseteq F^h$, and the step from M($F'$) to M($F$) is exactly Question 3.59.15. For $L = N_2$ and $\tau(F) = 2$ the descent holds: M($F'$) gives M($F$) by Theorem 9.60.4, also when $F'$ does not contain $F$ (Corollary 9.60.9). In general $F'$ need not contain $F$, and it need not lie in $N_2$. So T5-HR and T5-R are two separate targets. Neither one gives the other with the tools of this chapter.

### The shape of a finite immediate extension

**Lemma 9.6.6 (separable and inseparable parts).** Let $L$ be as in Definition 9.1.5, and let $L_s$ be the separable closure of $N_2$ in $L$.

1. The field $L_s$ is a finite separable immediate extension of $N_2$, and it is henselian.
2. There is a tower $L_s = L^{(0)} \subset L^{(1)} \subset \dots \subset L^{(n)} = L$ with $L^{(i + 1)} = L^{(i)}(b_i^{1/p})$ and $b_i \in L^{(i)} \setminus (L^{(i)})^p$. Each step is immediate of degree $p$.
3. $(x, t_1, t_2)$ is a $p$-basis of $N_2$, and $[L : L^p] = [N_2 : N_2^p] = p^{m + 2}$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) A subextension of an immediate extension is immediate, and a finite extension of a henselian field is henselian. (2) The extension $L/L_s$ is finite and purely inseparable. If $L^{(i)} \ne L$, take $w \in L \setminus L^{(i)}$ and the least $e \ge 1$ with $w^{p^e} \in L^{(i)}$. Put $w' = w^{p^{e - 1}}$ and $b_i = w'^p$. Then $w' \notin L^{(i)}$ and $b_i \in L^{(i)}$. Since $X^p - b_i = (X - w')^p$, the element $b_i$ is not a $p$-th power in $L^{(i)}$, the polynomial $X^p - b_i$ is irreducible over $L^{(i)}$, and $L^{(i + 1)} = L^{(i)}(w')$ has degree $p$ over $L^{(i)}$. The steps are immediate by (1) applied to $L/N_2$. (3) The field $F = k(x, t_1, t_2)$ is purely transcendental over the perfect field $k$, so $(x, t_1, t_2)$ is a $p$-basis of $F$. The field $N_2$ is separable algebraic over $F$, so Lemma 3.60.3, part 3, gives the $p$-basis of $N_2$. Lemma 3.60.3, part 1, gives $[L : L^p] = [N_2 : N_2^p]$. $\square$

The separable part $L_s/N_2$ is the analogue of the extension $F^h/N$ of Chapter 4. The inseparable part has no analogue in Chapter 4 (Remark 4.5.15). Section 3.60 studies one inseparable step $N_2(\theta)$ with $\theta^p = a = A + Ct_2 + Bt_2^p$ and $A, B, C \in N_1$.

### The tame reduction and the chain at the second level

We follow the proof of Proposition 4.5.14, steps (a) to (e), with $N_2$ in the place of $N$ and with $L_s$ in the place of $F^h$. Let $n_0 \ge 1$ be prime to $p$, let $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$ in $\tilde\Omega$, and put $K' = h(K_0)(y) = h(k(y))$, as in Section 4.5.

**Proposition 9.6.7 (the tame reduction and the chain).** Let $L$ be as in Definition 9.1.5, and let $L_s$ be as in Lemma 9.6.6.

1. There is $n_0 \ge 1$ prime to $p$ such that $L_s(y)$ is the top of a tower $N_2(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = L_s(y)$ of defect steps $L_{i + 1} = L_i(\theta_i)$ with $\wp(\theta_i) = g_i \in L_i$.
2. $N_1(y) = h(k(y, t_1))$ and $N_2(y) = h(k(y, t_1, t_2))$, and $(y, t_1, t_2)$ are data of Target T5. The fields $N_1(y)$, $N_2(y)$ and $L_s(y)$ have the value group $\Gamma' = \bigoplus_i\mathbb{Z}\nu(y_i)$ and the residue field $k$.
3. $\operatorname{dist}(t_1, k(y)) = \lambda_1$ and $\operatorname{dist}(t_2, N_1(y)) = \lambda_2$. If the approximation type of $t_2$ over $N_1$ is transcendental and $\lambda_2 < \infty$, then the approximation type of $t_2$ over $N_1(y)$ is transcendental.

Status: a result of this project; the proof in this section has not had an outside reading. It is the proof of Proposition 4.5.14, steps (a) to (e), with a new base. A second reader of the project checked the proof of part 3 again, in the form of pseudo Cauchy sequences, and found no error. Proposition 9.26.5 gives this form and the converse of part 3.

This statement is not in Lean.

*Proof.* Lemma 4.5.4 holds for each henselian field $B_1 \subseteq \tilde\Omega$ with $h(K_0) \subseteq B_1$, the value group $\Gamma$ and the residue field $k$. Its proof uses only these facts. The fields $N_1$, $N_2$ and $L_s$ are such fields.

(1) Let $M_1 \subseteq \tilde\Omega$ be the Galois closure of $L_s$ over $N_2$, with the group $G_1$. Lemma 4.5.16 holds for each henselian $N_0$ with the residue field $k$, so it applies to $N_0 = N_2$. It gives the normal $p$-Sylow subgroup $P$ of $G_1$, with $G_1/P$ abelian of an order $n_0$ prime to $p$. Let $E_1 = M_1^P$. Step (c) of Proposition 4.5.14 shows $E_1 \subseteq N_2(y)$. Its proof uses only that each $b \in N_2^\times$ is $c_0x^e$ times a $1$-unit, which holds because $N_2/K_0$ is immediate, and that $1$-units of the henselian field $N_2$ have $n_0$-th roots in $N_2$ (fact (St4)). Step (e) of Proposition 4.5.14 then gives the tower: $\mathrm{Gal}(M_1(y)/N_2(y))$ is a $p$-group, a chain of subgroups of index $p$ gives Galois steps of degree $p$ from $N_2(y)$ to $L_s(y)$, and these are Artin-Schreier steps. By Lemma 4.5.4 for $B_1 = N_2$ and for $B_1 = L_s$, the fields $N_2(y)$ and $L_s(y)$ have the value group $\Gamma'$ and the residue field $k$. So each step is immediate.

(2) The field $N_1(y)$ is henselian, because it is finite over $N_1$, and it contains $k(y, t_1)$. So it contains $h(k(y, t_1))$. Conversely, $h(k(y, t_1))$ is henselian and contains $k(x, t_1)$ and $y$, so it contains $N_1$ and $N_1(y)$. The same argument gives $N_2(y) = h(k(y, t_1, t_2))$. The values $\nu(y_i) = \nu(x_i)/n_0$ are linearly independent over $\mathbb{Q}$, and $y, t_1, t_2$ are algebraically independent, because $k(y, t_1, t_2)$ is algebraic over $F$. The extensions are immediate by Lemma 4.5.4 for $B_1 = h(K_0)$, $N_1$ and $N_2$. So $(y, t_1, t_2)$ are data of Target T5.

(3) Lemma 4.5.5, part 2, for $B_1 = N_1$ and $u = t_1$ gives $\operatorname{dist}(t_1, K') = \operatorname{dist}(t_1, h(K_0)) = \lambda_1$, and $k(y)$ is dense in $K'$. Let $c \in N_1(y)$. By Lemma 4.5.4 for $B_1 = N_1$, $c = \sum_ay^ac_a$ with $c_a \in N_1$. Then $t_2 - c = (t_2 - c_0) - \sum_{a \ne 0}y^ac_a$ with $t_2 - c_0 \in N_2$, and Lemma 4.5.5, part 1, for $B_1 = N_2$ gives $\nu(t_2 - c) \le \nu(t_2 - c_0)$. So $\operatorname{dist}(t_2, N_1(y)) \le \operatorname{dist}(t_2, N_1) = \lambda_2$, and the other inequality holds because $N_1 \subseteq N_1(y)$. The last claim is Lemma 9.6.1, part 3, with $L = N_1$ and $L' = N_1(y)$. $\square$

Step (f) of Proposition 4.5.14 does not go through. It applies Proposition 4.5.12 to each step of the chain, and Proposition 4.5.12 needs a henselian monomial base $B = k(z)^h$ and a coordinate $W$ of $L_i$ over $B$. At the second level the base is $N'_1 = N_1(y)$, the coordinate is $t_2$, and $N'_1$ is not a henselian monomial base. The next remark lists the properties of the base that Chapter 4 uses, and it checks them for $N'_1$.

**Remark 9.6.8 (the properties of the base at the second level).** Remark 4.6.9 lists the properties (B1) to (B8) of a henselian monomial base that the proof of Chapter 4 uses. For $N'_1 = N_1(y)$ with $\lambda_1 < \infty$:

- (B1) fails. $N'_1$ is the henselization of $k(y, t_1)$, and $t_1$ is not a monomial.
- (B2) fails in general. Let $t_1$ be the element $t$ of Proposition 4.4.5 (with its $x_1$, inside $H$). Then $\wp(\theta) = t_1$ is a defect step over $N_1$. The degree $[N_1(y) : N_1] = n_0^m$ is prime to $p$, so $\theta \notin N_1(y)$, and $N_1(y, \theta)/N_1(y)$ has degree $p$. By Lemma 4.5.4 for $B_1 = N_1(\theta)$, the field $N_1(\theta, y)$ has the value group $\Gamma'$ and the residue field $k$. So $\wp(\theta) = t_1$ is a defect step over $N'_1$. Since $N'_1(\theta)/N'_1$ is immediate, the set $\nu(\theta - N'_1)$ has no largest element. Take $c_n \in N'_1$ with $\nu(\theta - c_n)$ strictly increasing to $\operatorname{dist}(\theta, N'_1)$. This distance is finite: otherwise $\theta$ lies in the completion of $N'_1$, and a separable element of the completion of a henselian field of rank one lies in the field. So $(c_n)$ is a pseudo Cauchy sequence in $N'_1$ with no limit in $N'_1$. By Lemma 9.6.1, part 1, with $a = \theta$, the approximation type of $\theta$ over $N'_1$ is not transcendental. So it is algebraic (Definition 3.58.2), the sequence $(c_n)$ is of algebraic type, and (B2) fails.
- (B3) holds: $\nu$ has rank one, so $k(y, t_1)$ is dense in $N'_1$ and $N'_1(t_2)$ is dense in $N_2(y)$.
- (B4) is not clear. $N'_1$ embeds in a field of Hahn series by Lemma 3.54.2, but the limits of Lemma 3.54.2, part 1, are taken over $k(y)$, not over $N'_1$. We do not know an analogue over $N'_1$.
- (B5) holds for the value group: $\Gamma'$ is free with the basis $\nu(y_i)$.
- (B6) holds: the residue field is $k$.
- (B7) holds: $\lambda_1 < \infty$ gives $m \ge 2$ by Lemma 3.57.3, part 2.
- (B8) holds: all the extensions in the chain are immediate.

So the base $N'_1$ loses (B1) and (B2), and (B4) is open. Theorem 4.2.5, the algebraic maximality of $K_0^h$, has no analogue: by the second item, $N_1$ need not be algebraically maximal. Proposition 4.4.5 gives one example. We do not know whether $N_1$ is algebraically maximal for other choices of $t_1$. Section 9.26 shows that the tame descent uses (B1) and (B2) only through the transcendental approximation type of one coordinate (Lemma 9.26.10, Theorem 9.26.11).

This statement is not in Lean.

### One defect step over the second level

**Lemma 9.6.9 (density of $N_1[t_2]$).** For each $u \in N_2$ and each real number $\Lambda$ there is $f \in N_1[X]$ with $\nu(u - f(t_2)) > \Lambda$. Each defect step $\wp(\theta) = g$ over $N_2$ has a representative of the form $f(t_2)$ with $f \in N_1[X]$: there is $c \in N_2$ with $g - \wp(c) = f(t_2)$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* The proof of Lemma 4.5.8 with $B = N_1$, $W = t_2$ and $L = N_2$ applies word for word. It uses only that $N_1(t_2)$ is dense in $N_2$, which holds because $\nu$ has rank one, and that $N_2/N_1$ is immediate. For the second claim, take $f$ with $\nu(g - f(t_2)) > 0$. The field $N_2$ is henselian with the residue field $k$, so Lemma 4.2.19 gives $c \in N_2$ with $\wp(c) = g - f(t_2)$. $\square$

For $f \in N_1[X]$ and $i \ge 1$ put $\beta_i(f) = \nu(f^{[i]}(t_2))$, where $f^{[i]}$ is the Hasse derivative of order $i$.

**Proposition 9.6.10 (two kinds of steps over $N_2$).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $c \in N_2$. Put $\theta' = \theta - c$, so that $N_2(\theta) = N_2(\theta')$ and $\wp(\theta') = g - \wp(c)$.

1. Let $\lambda_1 < \infty$, and let $g - \wp(c) = b \in N_1$. Then $N_1(\theta')/N_1$ is a defect step, and there is $V \in N_1(\theta')$, transcendental over $K_0$, with $N_1(\theta') = h(k(x, V))$. For each such $V$, $N_2(\theta) = h(k(x, V, t_2))$.
2. Let $\lambda_2 < \infty$, and let $g - \wp(c) = f_1(t_2)$ with $f_1 \in N_1[X]$ not constant and $\beta_1(f_1) + \lambda_2 < \beta_i(f_1) + i\lambda_2$ for each $i \ge 2$ with $f_1^{[i]} \ne 0$. Then $N_2(\theta) = h(k(x, t_1, \theta'))$.

In both cases T5-HR holds for $L = N_2(\theta)$: with $(t'_1, t'_2) = (V, t_2)$ in case 1 and with $(t'_1, t'_2) = (t_1, \theta')$ in case 2.

Status: a result of this project with cited input (Theorem 4.1.2 in part 1; Krasner's lemma in part 2); the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) If $\theta' \in N_1$, then $\theta \in N_2$, which is false. So $[N_1(\theta') : N_1] = p$. The field $N_1(\theta')$ lies in $N_2(\theta)$, which has the value group $\Gamma$ and the residue field $k$. So $N_1(\theta')/N_1$ is immediate, and it is a defect step. Put $F_1 = k(x, t_1, \theta')$. The element $\theta'$ is separable algebraic over $N_1$, and $N_1$ is separable algebraic over $k(x, t_1)$. So $F_1$ is a finite separable extension of $k(x, t_1)$, and it is immediate over $k(x, t_1)$, because it lies in $N_2(\theta)$. The element $t_1$ is transcendental over $h(K_0)$, $h(K_0)(t_1)/h(K_0)$ is immediate, and $\operatorname{dist}(t_1, h(K_0)) = \lambda_1 < \infty$. By Lemma 3.57.3, part 2, $m \ge 2$. So Theorem 4.1.2, part 1, applies with $t = t_1$ and $F = F_1$. It gives $V \in h(F_1)$, transcendental over $k(x)$, with $h(F_1) = h(k(x, V))$. The field $N_1(\theta')$ is henselian and contains $F_1$, and $h(F_1)$ contains $N_1 = h(k(x, t_1))$ and $\theta'$. So $h(F_1) = N_1(\theta')$. Now $h(k(x, V, t_2))$ is henselian and contains $k(x, V)$, so it contains $N_1(\theta')$, so it contains $t_1$, $\theta'$ and $t_2$. So it contains $N_2 = h(k(x, t_1, t_2))$ and $\theta = \theta' + c$. Conversely $V \in N_1(\theta') \subseteq N_2(\theta)$, so $k(x, V, t_2) \subseteq N_2(\theta)$, and $N_2(\theta)$ is henselian. So $N_2(\theta) = h(k(x, V, t_2))$.

(2) This is the first half of the proof of Lemma 4.5.10, with $B = N_1$, $W = t_2$ and $P = f_1$. First $\beta_1 = \beta_1(f_1) < \infty$: if $\deg f_1 = 1$, then $f_1^{[1]}$ is a nonzero constant; if $\deg f_1 = d \ge 2$, the hypothesis for $i = d$ excludes $\beta_1 = \infty$. Put $M' = h(k(x, t_1, \theta'))$. It contains $N_1$ and $\theta'$. The polynomial $Q(X) = f_1(X) - \wp(\theta') \in M'[X]$ has the root $t_2$, and $Q'(t_2) = f_1^{[1]}(t_2) \ne 0$. So $t_2$ is a simple root, and it is separable over $M'$. Let $W''$ be another root of $Q$ in $\tilde\Omega$, and let $\varepsilon = W'' - t_2$ and $e = \nu(\varepsilon)$. Then $0 = \sum_{i \ge 1}f_1^{[i]}(t_2)\varepsilon^i$. If $e \ge \lambda_2$, then for each $i \ge 2$ with $f_1^{[i]} \ne 0$,
$$(\beta_i(f_1) + ie) - (\beta_1 + e) = \big(\beta_i(f_1) + i\lambda_2 - \beta_1 - \lambda_2\big) + (i - 1)(e - \lambda_2) > 0.$$
So the term $i = 1$ has the strictly least value, and the sum is not $0$. So $\nu(W'' - t_2) < \lambda_2$ for each root $W'' \ne t_2$. Let $\kappa_0$ be the largest of these finitely many values, or $\kappa_0 = -\infty$ if there is no other root. Since $\lambda_2 = \operatorname{dist}(t_2, N_1)$, there is $b \in N_1$ with $\nu(t_2 - b) > \kappa_0$. Each conjugate of $t_2$ over $M'$ is a root of $Q$. Krasner's lemma for the henselian field $M'$ gives $t_2 \in M'(b) = M'$. So $N_2 = h(k(x, t_1, t_2)) \subseteq M'$, and $\theta = \theta' + c \in M'$. So $N_2(\theta) \subseteq M'$. Conversely $k(x, t_1, \theta') \subseteq N_2(\theta)$, and $N_2(\theta)$ is henselian, so $M' \subseteq N_2(\theta)$. $\square$

In Chapter 4 the first kind of step does not occur. A representative in $K_0^h$ would give an immediate extension $K_0^h(\theta')$ of degree $p$, and Theorem 4.2.5 excludes it (Lemma 4.2.30, part 1). At the second level $N_1$ need not be algebraically maximal (Remark 9.6.8), so constant representatives can occur. Part 1 treats them with the first level theorem. The second kind is the conclusion of the dominant index theorem, Theorem 4.4.4, at the second level. The question is whether one of the two kinds always exists.

**Question 9.6.11 (the dominant index at the second level).** Let $\wp(\theta) = g$ be a defect step over $N_2$. Is there $c \in N_2$ such that $g - \wp(c)$ lies in $N_1$, or such that $g - \wp(c) = f_1(t_2)$ with $f_1$ as in Proposition 9.6.10, part 2? Is the same true over each field $L_i$ of the chain of Proposition 9.6.7, with $N_1(y)$ in the place of $N_1$ and a coordinate of $L_i$ over $N_1(y)$ in the place of $t_2$?

Status: answered in the negative. Section 9.26 gives partial and conditional positive answers to the first question (Proposition 9.26.18, Corollary 9.26.20, Theorem 9.26.25). Section 9.28 gives a defect step over $N_2$ of neither kind (Theorem 9.28.23), so the first question has a negative answer. For this step the chain of Proposition 9.6.7 has $n_0 = 1$, and the second question fails at $i = 0$ with the coordinate $t_2$ (Corollary 9.28.25). The step is still henselian rational, $N_2(\theta) = h(k(x, \theta, t_2))$. A widened form of the question that allows a change of the generators is open (Definition 9.28.26 and Theorem 9.28.27).

This statement is not in Lean.

A yes to both questions would not prove T5-HR by itself. Two further steps are open. The first is the tame descent from $L_s(y)$ to $L_s$: Proposition 4.6.2 uses Lemmas 4.5.7 to 4.5.11 over a henselian monomial base, and (B2) enters through Lemma 4.5.3. Section 9.26 proves this descent when $L_s(y)$ has a coordinate with the transcendental approximation type over $B(y)$, for a henselian field $B$ with $h(K_0) \subseteq B \subseteq L_s$ (Theorem 9.26.11, Corollaries 9.26.13 and 9.26.14). The second is the purely inseparable part $L/L_s$ of Lemma 9.6.6, which Section 3.60 treats only for one step of a special form.

### The Frobenius base at the second level

The proof of Theorem 4.4.4 runs through the Frobenius reduction of Section 4.3. It moves the base from $K_0$ to $K_E = k(x^{1/p^E})$, where Lemma 4.3.5 gives an exact grading. At the second level the natural base is $N_1^{1/q}$, and we now show that its grading is not exact.

Let $\lambda_1 < \infty$. Let $e \ge 1$, $q = p^e$, $y = (y_1, \dots, y_m)$ with $y_i = x_i^{1/q}$, and $\tau = t_1^{1/q}$, all in $\tilde\Omega$. From here on, $y$ has this meaning. Let $\varphi(u) = u^q$. It is an automorphism of $\tilde\Omega$ with $\nu(\varphi(u)) = q\nu(u)$. Put $\Gamma_q = q^{-1}\Gamma$.

**Lemma 9.6.12 (the Frobenius base).**

1. $N_1^{1/q} = \varphi^{-1}(N_1) = N_1(y, \tau) = h(k(y, \tau))$, and $[N_1^{1/q} : N_1] = q^{m + 1}$.
2. $N_1(y) = \bigoplus_{b \in \{0, \dots, q - 1\}^m}y^bN_1$, and $\nu(\sum_by^bw_b) = \min_b\nu(y^bw_b)$ for $w_b \in N_1$. The field $N_1(y)$ has the value group $\Gamma_q$ and the residue field $k$.
3. $N_1^{1/q} = \bigoplus_{j < q}\tau^jN_1(y)$, and $N_1^{1/q}/N_1(y)$ is immediate and purely inseparable of degree $q$.
4. The decomposition of part 3 is not exact: there are $a \in k(y)$ with $\nu(\tau - a) > \nu(\tau) = \nu(a)$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The family $(x, t_1)$ is a $p$-basis of $k(x, t_1)$, and $N_1$ is separable algebraic over $k(x, t_1)$. By Lemma 3.60.3, part 3, $(x, t_1)$ is a $p$-basis of $N_1$. So $N_1 = N_1^p(x, t_1)$, and by induction $N_1 = N_1^q(x, t_1)$, with the basis of the monomials $x^bt_1^j$, $b \in \{0, \dots, q - 1\}^m$ and $j < q$. Apply $\varphi^{-1}$: $N_1^{1/q} = N_1(y, \tau)$, with the basis $y^b\tau^j$ over $N_1$. This gives the degree. The map $\varphi^{-1}$ is an isomorphism of fields that multiplies the values by $1/q$, so it maps the henselization $N_1$ of $k(x, t_1)$ onto the henselization of $\varphi^{-1}(k(x, t_1)) = k(y, \tau)$. (2) This is Lemma 4.3.5, part 1, with $F_0 = N_1$ and $E = e$. Its proof uses only that $N_1$ contains $K_0$ and has the value group $\Gamma$ and the residue field $k$. (3) By (1) and (2), $[N_1^{1/q} : N_1(y)] = q$, with the basis $\tau^j$. Since $\tau^q = t_1 \in N_1$, the extension is purely inseparable. By (1), $N_1^{1/q}$ is isomorphic to $N_1$ by $\varphi$, so it has the value group $\Gamma_q$, and its residue field is $k$. So it is immediate over $N_1(y)$. (4) The extension $E/K_0$ is immediate and $t_1 \ne 0$, so there are $n \in \mathbb{Z}^m$ and $c \in k^\times$ with $\nu(t_1 - cx^n) > \nu(t_1)$. Put $a = c^{1/q}y^n$. Then $\nu(\tau - a) = \nu(t_1 - cx^n)/q > \nu(t_1)/q = \nu(\tau) = \nu(a)$. $\square$

So the element $w = \tau - a$ has the components $\tau$ and $-a$ in the decomposition of part 3, and each of them has a value less than $\nu(w)$. This breaks Lemma 4.3.5 at the second level in two places. Part 1 of Lemma 4.3.5, the formula $\nu(\sum_ay^aw_a) = \min_a\nu(y^aw_a)$, has no analogue for the powers of $\tau$. Part 2 of Lemma 4.3.5, the equality $K_E^h = K^h(y) = (K^h)^{1/p^E}$, fails: $N_1(y)$ is a proper subfield of $N_1^{1/q}$. So the roots $d_j^{1/p^i}$ of the Frobenius reduction (Definition 4.3.8) lie in $N_1^{1/q}$ and not in $N_1(y)$ in general.

### The Hasse derivative repair

We now show that the decomposition of Lemma 9.6.12, part 3, is exact up to a small loss, if we replace $\tau$ by a good approximation. The tool is the Hasse derivative with respect to $t_1$.

By Lemma 3.57.3, part 3, the system $((t_1, x_1, \dots, x_m), \nu)$ on $E = K_0(t_1)$ is analytically bounded (Definition 3.52.3) with $C_0 = \lambda_1$. Let $T_{N_1} \colon N_1 \to N_1[[Z_0, \dots, Z_m]]$ be the Taylor map of Lemma 3.52.2, and put $Z_1 = \dots = Z_m = 0$. This gives a ring homomorphism $T_0 \colon N_1 \to N_1[[Z]]$, $T_0(g) = \sum_{l \ge 0}D^{[l]}(g)Z^l$, with $D^{[l]} = \partial^{[le_0]}$, $T_0(t_1) = t_1 + Z$, $T_0(x_i) = x_i$, and
$$\nu(D^{[l]}(g)) \ge \nu(g) - l\lambda_1 \quad \text{for } g \in N_1 \text{ and } l \ge 0.$$

**Proposition 9.6.13 (the approximate grading).** Let $a \in k(y)$, $\sigma = \tau - a$, and $\kappa = \lambda_1/q - \nu(\sigma)$.

1. $\kappa > 0$. For each $\epsilon > 0$ there is $a \in k(y)$ with $\kappa < \epsilon$.
2. There is a ring homomorphism $T' \colon N_1^{1/q} \to \tilde\Omega[[Z]]$, $T'(u) = \sum_{l \ge 0}\partial'^{[l]}(u)Z^l$, with $T'(\tau) = \tau + Z$, $T'(u) = u$ for $u \in k(y)$, $\partial'^{[0]}(u) = u$, and $\nu(\partial'^{[l]}(u)) \ge \nu(u) - l\lambda_1/q$.
3. $\partial'^{[l]}(u) = 0$ for each $u \in N_1(y)$ and each $l$ with $0 < l < q$.
4. Let $w = \sum_{j < q}\sigma^jw_j$ with $w_j \in N_1(y)$. Then
$$\nu(w) \ge \min_j\nu(\sigma^jw_j) \ge \nu(w) - (q - 1)\kappa.$$
With part 2 of Lemma 9.6.12 for each $w_j$, the same holds for the decomposition of $w$ in the basis $\sigma^jy^b$ over $N_1$.

Status: a result of this project; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $\nu(\sigma) = \nu(t_1 - a^q)/q$ and $a^q \in k(x) = K_0$, because $k$ is perfect. By Lemma 3.57.3, part 2, the supremum $\lambda_1$ is not attained, so $\nu(t_1 - a^q) < \lambda_1$ and $\kappa > 0$. Lemma 3.57.3, part 2, gives $a_r \in K_0$ with $\nu(t_1 - a_r)$ increasing to $\lambda_1$. For $a = a_r^{1/q} \in k(y)$, $\kappa = (\lambda_1 - \nu(t_1 - a_r))/q$ tends to $0$.

(2) For $u \in N_1^{1/q}$ we have $u^q \in N_1$. Put $T'(u) = \sum_l\varphi^{-1}(D^{[l]}(u^q))Z^l$. The maps $u \mapsto u^q$, $T_0$, and $\varphi^{-1}$ applied to each coefficient are ring homomorphisms, so $T'$ is one. The constant term is $\varphi^{-1}(u^q) = u$. Also $T'(\tau) = \varphi^{-1}(t_1) + \varphi^{-1}(1)Z = \tau + Z$, $T'(y_i) = \varphi^{-1}(x_i) = y_i$, and $T'(c) = c$ for $c \in k$. So $T'$ is the identity on $k(y)$. Finally $\nu(\partial'^{[l]}(u)) = \nu(D^{[l]}(u^q))/q \ge (q\nu(u) - l\lambda_1)/q$.

(3) The map $T'$ sends $t_1 = \tau^q$ to $(\tau + Z)^q = t_1 + Z^q$, and it fixes $k(y)$. So $T'$ maps $k(y)[t_1]$ into the subring $\tilde\Omega[[Z^q]]$. A unit of this subring has its inverse in the subring, so $T'$ maps $k(y, t_1)$ into $\tilde\Omega[[Z^q]]$. The field $N_1(y)$ is generated over $k(y, t_1)$ by elements of $N_1$, and these are separable over $k(x, t_1) \subseteq k(y, t_1)$. So $N_1(y)$ is separable algebraic over $k(y, t_1)$. Let $\theta \in N_1(y)$, and let $P \in k(y, t_1)[X]$ be its minimal polynomial. Let $P^{T'}$ be the polynomial with the coefficients $T'$ applied to those of $P$. Its coefficients lie in $\tilde\Omega[[W]]$ with $W = Z^q$, and modulo $W$ it is $P$. Since $P'(\theta) \ne 0$, Step 1 of the proof of Lemma 3.52.2 in $\tilde\Omega[[W]]$ gives a root $A \in \tilde\Omega[[W]]$ of $P^{T'}$ with $A \equiv \theta$ modulo $W$. Then $A$ is also a root in $\tilde\Omega[[Z]]$ with $A \equiv \theta$ modulo $Z$. The element $T'(\theta)$ is such a root too. Step 1 of the proof of Lemma 3.52.2 in $\tilde\Omega[[Z]]$ gives the uniqueness, so $T'(\theta) = A \in \tilde\Omega[[Z^q]]$. So the coefficients of $Z^l$ with $q \nmid l$ vanish.

(4) The first inequality is the ultrametric inequality. We have $T'(\sigma) = \sigma + Z$, because $a \in k(y)$. By (3), $T'(w_j) \equiv w_j$ modulo $Z^q$. So, modulo $Z^q$,
$$T'(w) \equiv \sum_{j < q}(\sigma + Z)^jw_j, \qquad \partial'^{[l]}(w) = \sum_{j = l}^{q - 1}\binom{j}{l}\sigma^{j - l}w_j \quad \text{for } l < q.$$
So $\sigma^l\partial'^{[l]}(w) = \sigma^lw_l + \sum_{j > l}\binom jl\sigma^jw_j$, and by (2)
$$\nu(\sigma^l\partial'^{[l]}(w)) \ge l\nu(\sigma) + \nu(w) - l\lambda_1/q = \nu(w) - l\kappa.$$
We show $\nu(\sigma^lw_l) \ge \nu(w) - (q - 1)\kappa$ by descending induction on $l$. For $l = q - 1$, $\sigma^{q - 1}w_{q - 1} = \sigma^{q - 1}\partial'^{[q - 1]}(w)$. For $l < q - 1$, the binomial coefficients lie in $\mathbb{F}_p$, so their values are $0$ or $\infty$, and
$$\nu(\sigma^lw_l) \ge \min\Big(\nu(\sigma^l\partial'^{[l]}(w)), \min_{j > l}\nu(\sigma^jw_j)\Big) \ge \nu(w) - (q - 1)\kappa. \qquad \square$$

The loss is $(q - 1)\kappa$, and $\kappa$ depends on the center $a$. It is not $(p - 1)\lambda_1$ or a constant. By part 1, a good choice of $a$ makes the loss as small as we like. It is never $0$.

**Example 9.6.14 (the loss for $q = 2$).** Let $p = 2$ and $q = 2$. Let $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so that $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ is dense in $\mathbb{R}$. Choose $n_1, n_2, \dots \in \mathbb{Z}^2$ with values $s_k = \nu(x^{n_k}) \in \Gamma$ such that $1 - 2^{-k} < s_k < 1 - 2^{-k - 1}$, and let $t_1 = \sum_kx^{n_k}$ in the field $H$ of Hahn series. Put $a_r = \sum_{k \le r}x^{n_k}$. Then $\nu(t_1 - a_r) = s_{r + 1}$, so $\operatorname{dist}(t_1, K_0) \ge 1$. The Hahn expansion of an element $c \in K_0$ has only finitely many support points below each real bound, because it lies in finitely many translates of the monoid generated by finitely many positive values. If $\nu(t_1 - c) > 1$, the support of $c$ below $1$ is the infinite set $\{s_k\}$, which is false. So $\lambda_1 = 1$. We assume that $t_1$ is transcendental over $K_0$ and that $K_0(t_1)/K_0$ is immediate, so that $(x, t_1)$ are first level data and Proposition 9.6.13 applies; the computation below does not use this assumption, and we do not check it here. The data of Proposition 9.6.13 depend only on $N_1$, so any $t_2$ that completes the data will do. In characteristic $2$ the square root is additive on $H$, so $\tau = \sum_ky^{n_k}$ with $y_i = x_i^{1/2}$. Put $a = a_r^{1/2}$. Then $\sigma = \sum_{k > r}y^{n_k}$, $\nu(\sigma) = s_{r + 1}/2$, and $\kappa = (1 - s_{r + 1})/2$. For $r' > r$ let $w = \tau - a_{r'}^{1/2}$. Then $w = \sigma + w_0$ with $w_0 = \sum_{r < k \le r'}y^{n_k} \in k(y)$, so $w_1 = 1$. Now $\nu(w) = s_{r' + 1}/2$, while $\nu(\sigma w_1) = \nu(w_0) = s_{r + 1}/2$. The loss $\nu(w) - \min(\nu(w_0), \nu(\sigma w_1)) = (s_{r' + 1} - s_{r + 1})/2$ is less than $\kappa$, and it tends to $\kappa$ when $r'$ tends to $\infty$. So the bound $(q - 1)\kappa = \kappa$ of Proposition 9.6.13 is sharp for $q = 2$: it is the supremum of the loss, and it is not attained. The two components $w_0$ and $\sigma w_1$ have the same value, in the same class modulo $\Gamma$. This is the failure of class separation in the direction of $\tau$.

This statement is not in Lean.

**Remark 9.6.15 (what the repair gives).** Many steps of Sections 4.3 and 4.4 use Lemma 4.3.5 in this form: a sum has the value of its least component. Proposition 9.6.13 gives this up to the loss $(q - 1)\kappa$. So a strict inequality $A > B$ of the first level survives at the second level if the second level gives $A \ge A_0 - (q - 1)\kappa$ with $A_0 > B$ and $A_0$, $B$ independent of the center $a$: choose $a$ with $(q - 1)\kappa < A_0 - B$. This is a principle, not a theorem. We have not checked that each use of Lemma 4.3.5 in Corollary 4.3.11, parts 3 to 5, is a use of this form. Part 5 also uses the map $R$ of Lemma 4.2.20, which reads the supports of Hahn series modulo $p\Gamma_E$, and the principle does not cover it. The repair gives no equality and no statement that a supremum is not attained. Corollary 4.3.12 is an equality with a statement of this kind, so the repair does not give it.

This statement is not in Lean.

### The Frobenius reduction at the second level

**Definition 9.6.16 (the Frobenius reduction at the second level).** Let $\lambda_1, \lambda_2 < \infty$, and let the approximation type of $t_2$ over $N_1$ be transcendental. Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = f(t_2)$ and $f \in N_1[S]$ (Lemma 9.6.9). Let $D = \deg f$, let $e$ be the largest integer with $p^e \le D$, assume $e \ge 1$, and put $q = p^e$. Take $a_r \in N_1$ with $\gamma_r = \nu(t_2 - a_r)$ increasing strictly to $\lambda_2$. Define $d_j = f^{[j]}(a_r)$, $c_r$, $b_{j'}$ and $G_{j'}$ by the formulas of Definition 4.3.8 and Lemma 4.3.9, part 2. Then $d_j^{1/p^i} \in N_1^{1/q}$, so $c_r \in N_1^{1/q}[S]$ and $b_{j'} \in N_1^{1/q}$. The index $r$ is *good* if the conditions of Definition 4.3.10 hold. Put $T = \theta - c_r(t_2)$ and $\mu' = \operatorname{dist}(f^{(r)}(t_2), N_1^{1/q})$.

This statement is not in Lean.

Lemma 4.3.9 holds word for word, because its proof is the Taylor formula and the additivity of $\wp$. So $\wp(T) = f^{(r)}(t_2)$. Large indices are good, as after Definition 4.3.10: $G_{j'} \in N_1[S]$, and the transcendental type of $t_2$ over $N_1$ fixes the value of $G_{j'}$ near $t_2$, so $\nu(b_{j'}) = \nu(G_{j'}(t_2))/q$ for large $r$. The field $N_2(\theta)(y, \tau)$ is a defect step over $N_2(y, \tau)$: the degree is $p$, because $\theta$ is separable of degree $p$ over $N_2$ and $N_2(y, \tau)/N_2$ is purely inseparable; and both fields lie in $\varphi^{-1}$ of fields with the value group $\Gamma$ and the residue field $k$, so they have the value group $\Gamma_q$ and the residue field $k$. This is the analogue of Corollary 4.3.11, part 1.

**Corollary 9.6.17 (the exact distance of $T$, conditional).** In Definition 9.6.16, let $r$ be good, and assume:

- (H1) $\mu' \le 0$;
- (H2) the approximation type of $T$ over $N_1^{1/q}$ is transcendental, and $\operatorname{dist}(T, N_1^{1/q}) < \infty$.

Then $\operatorname{dist}(T, N_1^{1/q}) = \mu'/p$, and this supremum is not attained. If $\mu' < 0$, the supremum $\mu'$ is not attained.

Status: a result of this project; the proof in this section has not had an outside reading. The corollary is correct as a conditional statement. The hypothesis (H1) holds unless the step is of the first kind (Corollary 9.26.20). The hypothesis (H2) fails in general: it fails in the data of Theorem 9.28.23 (Theorem 9.47.7), and Proposition 9.47.8 gives a sufficient condition for its failure.

This statement is not in Lean.

*Proof.* Lemma 9.6.4 with $L = N_1^{1/q}$, $\vartheta = T$ and $w = \wp(T) = f^{(r)}(t_2)$. $\square$

By Lemma 3.58.5, part 2, and Lemma 9.6.12, part 1, hypothesis (H2) is the same over $N_1^{1/q} = h(k(y, \tau))$ and over $k(y, \tau)$. At the first level, (H1) is Corollary 4.3.11, part 4. Its proof uses Lemma 4.2.30, part 2, and that lemma rests on Theorem 4.2.5. If $\mu' > 0$, then $\wp(T)$ is close to an element of $N_1^{1/q}$, and Lemma 4.2.19 gives a constant representative in $N_1^{1/q}$. At the first level Theorem 4.2.5 excludes this. At the second level it is not excluded, and Proposition 9.6.10, part 1, treats constant representatives only in $N_1$, not in $N_1^{1/q}$. At the first level, the place of (H2) is taken by Lemma 4.2.33, which uses the class separation of the monomial base $K_E$.

**Question 9.6.18 (the obstructions).** In Definition 9.6.16, with $r$ good:

- (O0) Does (H1), $\mu' \le 0$, hold?
- (O1) Does (H2) hold? The proof of Corollary 9.6.17 needs less: $\operatorname{dist}(T^p, N_1^{1/q}) = p\operatorname{dist}(T, N_1^{1/q})$, with neither supremum attained. By Lemma 9.6.3, part 1, this is $\operatorname{dist}(T, N_1^{1/pq}) = \operatorname{dist}(T, N_1^{1/q})$ with no supremum attained. The transcendental type implies this. Theorem 9.47.7 shows that in the data of Theorem 9.28.23 this weaker condition and (H2) both fail.
- (O2) Case 1 of the proof of Theorem 4.4.4 ($\mu' < 0$) splits $c_r$ into components $c^a \in y^aK^h[S]$ and uses that the values of the terms $(c^a)^{[l]}(t)^p$ lie in the classes $e_a + p\Gamma$, which are pairwise distinct and differ from $p\Gamma$. At the second level, $c_r$ has components in the directions $\sigma^jy^b$. The $p$-th powers of the terms in the directions $\sigma^j$ can have values in $p\Gamma$ or in the class of an $x$-component, so the class argument gives no contradiction. Is there a form of Theorem 4.4.2 with the approximate grading of Proposition 9.6.13?
- (O3) Case 2 of the proof of Theorem 4.4.4 ($\mu' = 0$) needs the exact bound $\lambda_{f^0(t)} \ge 0$. The approximate grading gives only $\lambda_{f^0(t)} \ge -(q - 1)\kappa$. There is no margin, and Remark 9.6.15 gives nothing. How can Case 2 be done at the second level?
- (O4) Corollary 4.3.11, part 5, goes through the map $R$ of Lemma 4.2.20, which reads Hahn supports modulo $p\Gamma_E$. At the second level it has the problem of (O2). Corollary 9.6.17 avoids $R$, but only under (H1) and (H2). Is there a second level form of Corollary 4.3.11, part 5?

Status: decided in part. (O0) is resolved by Corollary 9.26.20. (O1) has a negative answer (Theorem 9.47.7). The conclusion that (O2) to (O4) aim at, a representative over $N_1$ in the coordinate $t_2$ that is constant or has $M = \{1\}$, is false in general (Corollary 9.28.25 and Corollary 9.47.9). The obstructions (O2) to (O4) are questions about methods, and we do not call them false. What remains of the descent from $N_1^{1/q}$ to $N_1$ is Question 9.47.11.

This statement is not in Lean.

The obstructions are not quantitative. The loss of Proposition 9.6.13 is as small as we like. The obstructions come from the base: $N_1$ is not a monomial base, and it need not be algebraically maximal.

### The known subfamily

**Example 9.6.19 (the subfamily of Proposition 3.60.27).** Let $k$ be countable, which is condition (K). Work in Setting H inside the field $H$ of Hahn series, with $\hat F$ the closure of $F$ in $H$ and $\tilde\Omega$ the algebraic closure of $\hat F$ inside $\bar H$. Let $B \in H^p \setminus \hat K_0$, and take $t_1 = B$, so that $N_1 = h(k(x, B))$. Let $A, C \in K_0 \cap H^p$ with $C \ne 0$. Choose $\lambda_2$, the elements $t_\kappa$ and the countable set $X$ as in Theorem 3.60.26 (its index $\kappa$ is a sequence in $k$, not the number $\kappa$ of Proposition 9.6.13). Take $\kappa \notin X$, and put $t_2 = t_\kappa$, $a = A + Ct_2 + Bt_2^p$, and $\theta \in H$ with $\theta^p = a$. Then:

1. $\lambda_1 < \infty$ and (T) holds, so the data are in cell 2 with $\lambda_2 < \infty$, and M($F$) holds (Remark 9.6.2, Theorem 9.3.3).
2. $L = N_2(\theta)$ is a finite immediate extension of $N_2$ of degree $p$, purely inseparable, and not descended (Theorem 3.60.26, parts 3 and 4).
3. $L = h(k(x, \theta, t_2))$. So T5-HR holds for this $L$, with $t'_1 = \theta$ and $t'_2 = t_2$.

Status: a summary of results of Section 3.60 in the language of Target T5. The proofs there are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Proposition 3.60.27, part 1, gives $\lambda_1 < \infty$, (S) and $B \in (N_1 \cap H^p) \setminus N_1^p$, so Theorem 3.60.26 applies. Its part 2 gives (T) and $\operatorname{dist}(t_2, N_1) = \lambda_2 < \infty$. Remark 9.6.2 gives cell 2. (2) This is Theorem 3.60.26, parts 3 and 4, with $\beta = B^{1/p}$. (3) This is Proposition 3.60.27, part 2. $\square$

Three remarks place this example. First, the step is purely inseparable, so it lies in the part $L/L_s$ of Lemma 9.6.6, which Chapter 4 does not treat. Second, T5-HR here changes $t_1$ and keeps $t_2$. Proposition 3.60.28 shows that for $a$ in case (ii) no element $V = \theta - B_0t_2 - D$ with $B_0, D \in N_1$ gives $L = h(k(x, t_1, V))$. So the form $(t'_1, t'_2) = (t_1, \theta')$ of Proposition 9.6.10, part 2, does not come from these evident candidates. Third, in case (i), Proposition 3.60.24 gives $L = h(k(x, t_1, \theta_1))$, which keeps $t_1$. The general step in case (ii) is open (Question 3.60.42, whose first case Section 9.32 decides with Theorems 9.32.12 and 9.32.13), and so is the exchange (Question 3.60.43). The cell with $\lambda_2 = \infty$ (Question 3.60.46) is settled by Corollary 9.51.3. Proposition 3.60.17 gives the dense steps for $\lambda_2 = \infty$.

### Summary

| Part of the proof of Chapter 4 | At the second level | Where |
|---|---|---|
| tame reduction, Proposition 4.5.14 (a) to (d) | holds | Proposition 9.6.7 |
| chain of defect steps, Proposition 4.5.14 (e) | holds for $L_s$ | Proposition 9.6.7 |
| inseparable part | not in Chapter 4; one special step in Section 3.60 | Lemma 9.6.6, Example 9.6.19 |
| density, Lemma 4.5.8 | holds | Lemma 9.6.9 |
| swap, Lemma 4.5.10 (the field part) | holds | Proposition 9.6.10, part 2 |
| constant representatives | can occur; treated by Theorem 4.1.2 | Proposition 9.6.10, part 1 |
| dominant index theorem, Theorem 4.4.4 | fails in the form of Question 9.6.11 (Corollary 9.28.25); the widened form is open | Definition 9.28.26 |
| exact grading, Lemma 4.3.5 | fails; approximate form with loss $(q - 1)\kappa$ | Lemma 9.6.12, Proposition 9.6.13 |
| Corollary 4.3.12 | holds under (H1) and (H2) | Corollary 9.6.17 |
| Corollary 4.3.11, parts 4 and 5; Theorem 4.4.4, Cases 1 and 2 | part 4 holds unless the step is of the first kind; part 5 and the conclusion of Theorem 4.4.4 fail in general | Question 9.6.18, Corollary 9.26.20, Corollary 9.28.25, Section 9.47 |
| induction, Proposition 4.5.12; tame descent, Proposition 4.6.2 | tame descent proved over a typed base, general form open; induction open | Theorem 9.26.11, Corollaries 9.26.13 and 9.26.14, Section 9.50, Remark 9.26.16, Target statement 9.28.34 |

### Exercises

1. In Lemma 9.6.1, let the approximation type of $y$ over $L$ be algebraic, and let $f \in L[X]$ be a polynomial whose value the type does not fix. Show that $f$ has a root $r$ with $\nu(y - r) \ge \lambda$. Hint: in the proof of part 1, the value of $f$ is fixed if $J$ is empty.
2. Show that the conclusion of Lemma 9.6.3, part 2, fails if the supremum $\operatorname{dist}(u, N)$ is attained. Take $N = K_0$, $p = 2$, and $u \in \tilde\Omega$ a root of $X^2 + X + x_1^{-1}$. Show that $\operatorname{dist}(u, K_0) = \nu(u) = -\nu(x_1)/2$, that $c = 0$ attains it, and that $\operatorname{dist}(u^2, K_0) = \operatorname{dist}(u, K_0)$. Hint: $\nu(x_1)/2 \notin \Gamma$, and $u^2 = u + x_1^{-1}$.
3. In Example 9.6.14, compute $\partial'^{[1]}(w)$ for $w = \tau - a_{r'}^{1/2}$, and check the bound of Proposition 9.6.13, part 2. Hint: $\partial'^{[1]}(w) = 1$, and $\nu(w) - \lambda_1/2 < 0$.
4. Let $q = p^2$. Show that in the proof of Proposition 9.6.13, part 4, the coefficient $\binom jl$ can vanish for $l < j < q$, and that the descending induction still works. Hint: $\binom p1 = p = 0$ in $k$, and the diagonal coefficient $\binom ll = 1$ never vanishes.
5. Show that in Proposition 9.6.10, part 2, the hypothesis on $f_1$ cannot be dropped. Let $\wp(\theta') = t_2^p$, that is $f_1 = X^p$ and $\beta_1(f_1) = \infty$. Show that $t_2 \notin h(k(x, t_1, \theta'))$, so that $h(k(x, t_1, \theta')) \ne N_2(\theta)$. Then show that $\theta'' = \theta' - t_2$ satisfies $\wp(\theta'') = t_2$, and that part 2 gives $N_2(\theta) = h(k(x, t_1, \theta''))$. Hint: $t_2^p \in k(x, t_1, \theta')$, and $t_2^p = \theta'^p - \theta'$ is not a $p$-th power in the purely transcendental field $k(x, t_1, \theta')$, because $(x, t_1, \theta')$ is a $p$-basis of it; an element that is separable and purely inseparable over a field lies in the field.
6. Show that in Example 9.6.19 the field $L_s$ of Lemma 9.6.6 is $N_2$ and the tower of Lemma 9.6.6, part 2, has length $1$. Hint: $\theta^p = a \in N_2$.

### What this section does not prove

- It does not prove T5-HR in any cell. It proves T5-HR only for the two kinds of defect steps over $N_2$ of Proposition 9.6.10, and it recalls the subfamily of Section 3.60 (Example 9.6.19).
- It does not prove the dominant index theorem at the second level (Question 9.6.11; Section 9.28 shows that it fails in this form), the hypotheses (H1) and (H2) of Corollary 9.6.17, or any of the obstructions (O0) to (O4) (Question 9.6.18). Corollary 9.26.20 resolves (O0), and Section 9.47 shows that (H2) and (O1) fail in general and that the conclusion that (O2) to (O4) aim at is false.
- It does not prove the tame descent at the second level, and it does not treat the purely inseparable part $L/L_s$ beyond Section 3.60.
- It does not prove that $N_1$ is algebraically maximal or that it is not. Proposition 4.4.5 gives one $t_1$ for which it is not.
- It does not prove M for the fields between $F$ and $L$, and it does not prove M($F$) in cell 4 (Lemma 9.6.5 and the text after it).
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemmas 9.6.1, 9.6.3, 9.6.4, 9.6.6, 9.6.9 and 9.6.12 are elementary, and we do not claim that they are new.
- Lemma 9.6.5, Propositions 9.6.7, 9.6.10 and 9.6.13 and Corollary 9.6.17 are results of this project. Their proofs in this section have not had an outside reading. Proposition 9.6.10, part 1, has the cited input of Theorem 4.1.2. Corollary 9.6.17 is conditional on (H1) and (H2). (H1) holds unless the step is of the first kind (Corollary 9.26.20), and (H2) fails in general (Theorem 9.47.7).
- Remark 9.6.15 is a principle, not a theorem. Its use in Corollary 4.3.11, parts 3 to 5, was not checked step by step.
- Question 9.6.11 has a negative answer (Section 9.28, Theorem 9.28.23 and Corollary 9.28.25). Its widened form (Definition 9.28.26) is open. Question 9.6.18 is decided in part: (O0) is resolved by Corollary 9.26.20, (O1) has a negative answer (Theorem 9.47.7), and the conclusion that (O2) to (O4) aim at is false (Corollary 9.28.25 and Corollary 9.47.9). What remains of the descent is Question 9.47.11, which is open.
- Example 9.6.19 restates results of Section 3.60.
- None of these statements is in Lean. The conclusion of Lemma 9.6.1, part 1, is in Lean in one case, for the element $t_1$ of the Lean form of Setting 9.71.6 (tamnd/singularity-lean#1188 and #1191). The text after the lemma gives the details.
- No outside expert has read this section.

### Notes and references

The plan of this section follows Chapter 4. The henselian rational form at the first level is Theorem 4.1.2, and its proof goes back to Kuhlmann's work on henselian rationality [Kuh10, Kuh-book]. Kuhlmann proves henselian rationality over tame and separably tame bases. The base $N_1$ of this section is henselian, not perfect, because $(x, t_1)$ is a $p$-basis of $N_1$ (Lemma 3.60.3), and not separably tame: a root of $X^p - X - x_1^{-1}$ has a value outside $\Gamma$, as in Example 2.6.14, part 2. So it is in the case of Problem 2.6.19 where the hypothesis on the base is dropped. Section 9.7 comes back to this. Pseudo Cauchy sequences and their two types are due to Kaplansky [Kap42]. The approximation types are those of Section 3.58. The research notes behind this section call the second level Frobenius reduction HR3c. Proposition 9.6.13 is their Proposition HR3c-a, Lemma 9.6.1, part 3, is their Proposition HR3c-b, Lemma 9.6.3 is their Lemma HR3c-d, and Corollary 9.6.17 is their Corollary HR3c-e. The notes state the loss with the base $k(y, t_1)$; the correct base is $k(y, \tau)$, and the correct loss is $(q - 1)\kappa$. The notes list (O1) to (O4); (O0) is the hypothesis that the notes assume in Corollary HR3c-e.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences, through Lemma 9.6.1 and Remark 9.6.8.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: for comparison only; its extensions are not immediate, and they do not keep the form of T5-HR.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2 and Theorem 4.2.5.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, Krasner's lemma and defect extensions, through Chapter 4.
