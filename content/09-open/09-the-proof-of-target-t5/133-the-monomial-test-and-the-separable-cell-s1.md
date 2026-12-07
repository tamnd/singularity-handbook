---
title: "The monomial test and the separable cell (S1)"
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial test and the separable cell (S1)

Section 9.127 proved that the peeling of Proposition 9.116.12 stops for every additive separated class on the data of Theorem 9.28.23. Item 1 of its list "What stays open" asks about separated forms that are not additive, and its first case is the class $ct_1^{p+1} + E$. This section shows that HR for a separated step does not need the peeling to stop. Let $\wp(\theta) = D + E$ be a defect step over $N_2$ with $D \in N_1$ and $E \in E_2$. The right condition is that $[D]_{N_1}$ contains a generator of $N_1$, or that $[E]_{E_2}$ contains a generator of $E_2$. We call these conditions (S1) and (S2). Under (S1) or (S2), Corollary 9.28.28 gives HR in the form (b) of Theorem 9.28.27, on any data. In Setting H, every separated step whose peeling stops has (S1) or (S2). So the open separated case is the case with neither (S1) nor (S2), and in that case the peeling is infinite.

The main new tool is a monomial test. Let $M$ be a henselian field that contains $K_0$, let $F = \sum_mb_mX^m \in M[X]$, and let $F(s) \in M$. Put $\omega_m = \nu(b_m) + m\nu(s) + p^{v_p(m)}\Delta_s$, where $\Delta_s > 0$ is the gap between $\operatorname{dist}(s, K_0)$ and $\nu(s)$. If the least $\omega_m$ is attained at exactly one index, and $p$ does not divide that index, then $s \in M$. The test reads only the values of the coefficients. It needs no independence of $(t_1, t_2)$, no Kaplansky theory and no Setting H. It gives HR for every class $ct_1^m + E$ with $p \nmid m$, on any data. In particular, HR for $ct_1^{p+1} + E$ is now known on any data, and on the data of Theorem 9.28.23 it also follows from Proposition 9.28.44. Only the question whether the peeling of this class stops stays open.

We prove these things.

- The monomial test (Lemma 9.133.1, Proposition 9.133.2) and its consequences for classes with an (MT) representative, for leading monomials prime to $p$, and for monomial classes $ct_1^it_2^j$ (Corollaries 9.133.4 to 9.133.7).
- A comparison with Proposition 9.28.44 (Lemma 9.133.8). Example 9.28.46 satisfies the test, so its HR does not need Theorem 9.28.41, part 1 (Example 9.133.9).
- Separated steps (Lemma 9.133.11, Theorem 9.133.12). (S1) is equivalent to a representative $f(t_1)$ with $M(f) = \{1\}$. (S1) or (S2) gives HR on any data. In Setting H a stopped peeling gives (S1) or (S2).
- Bounds for an infinite peeling (Lemma 9.133.13, Corollary 9.133.14). The limit $v^*$ lies above every distance $\operatorname{dist}(D', K_0)$ with $D' \in [D]_{N_1}$, and below $p\min(\delta_D, \delta_E, 0)$, in all of Setting H.
- Theorem 9.127.14 under explicit hypotheses (Theorem 9.133.15), and its use for separated forms that are not additive (Theorem 9.133.16).
- The shift test (Lemma 9.133.19, Corollary 9.133.20, Example 9.133.21). The classes $c_1t_1^{2p}$, $c_1t_1^6$, $c_2t_2^{2p}$ and $c_2t_2^6$ have (S1) or (S2) above explicit bounds, also when they are ramified. Below these bounds the question is open (Remark 9.133.22).
- Polynomial representatives (Propositions 9.133.23 and 9.133.24) and the relation between separated forms and (a) (Proposition 9.133.26).

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.

### Setting

We keep the Setting of Section 9.116, with its words: HR, presentation, $\wp$, $[g]_B$, trivial, ramified, defect class, $\mathrm{Gen}(N_2)$, the alternatives (Alt1'), (Alt2') and (Alt3) of Definition 9.28.26, and the conditions (a), (b) and (c) of Theorem 9.28.27. So $k$ is algebraically closed of characteristic $p$, $K_0 = k(x)$, the values $\nu(x_i)$ form a basis of $\Gamma$, and
$$N_1 = h(k(x, t_1)), \qquad E_2 = h(k(x, t_2)), \qquad N_2 = h(k(x, t_1, t_2)).$$
The distances $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$ are finite (Corollary 9.60.6, part 1). As in Sections 9.28 and 9.116, these fields have the value group $\Gamma$ and the residue field $k$. We write $h(K_0)$ for the henselization of $K_0$ in $\tilde\Omega$. It is the field $K_0^h$ of Section 4.2. Setting H is that of Section 3.60: $t_1, t_2 \in H = k((x^\Gamma))$. We say that the data are in Setting H with $t_2$ a t-element over $N_1$ when we need Definition 9.26.2 for $t_2$.

Generators of one level. We put
$$\mathrm{Gen}(N_1) = \{u \in N_1 : N_1 = h(k(x, u))\}, \qquad \mathrm{Gen}(E_2) = \{u \in E_2 : E_2 = h(k(x, u))\}.$$
For $u \in N_1$ and $a \in h(K_0)$ we have $h(k(x, u + a)) = h(k(x, u))$, because each side is henselian, contains $h(K_0)$, and so contains the other generator. So $u \in \mathrm{Gen}(N_1)$ if and only if $u + a \in \mathrm{Gen}(N_1)$. The same holds for $E_2$.

Admissible pairs. A pair $(K_0, s)$ is *admissible* if $\operatorname{dist}(s, K_0) < \infty$ and the supremum is not attained (Definition 4.2.3). The pair $(K_0, t_1)$ is admissible by Lemma 4.2.28 with $L_1 = N_1$. The pair $(K_0, t_2)$ is admissible by Lemma 4.2.28 with $L_1 = E_2$, since $\operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, N_1) < \infty$. For an admissible pair we put
$$\delta_s = \operatorname{dist}(s, K_0), \qquad \Delta_s = \delta_s - \nu(s).$$
Then $\Delta_s > 0$: the element $0 \in K_0$ gives $\nu(s) \le \delta_s$, and equality would mean that the supremum is attained. We write $\Delta_1 = \Delta_{t_1}$.

Weights. For an admissible pair $(K_0, s)$ and a nonconstant $f \in h(K_0)[X]$ we use $\beta_j(f) = \nu(f^{[j]}(s))$ and the dominant set $M(f)$ of Definition 4.2.3: the set of the indices $j \ge 1$ where $\beta_j(f) + j\delta_s$ is least. Here $f^{[j]}$ is the Hasse derivative of order $j$. For $F \in E_2[X]$ we use the exchanged weights of Section 9.28: $w'_i(F) = \nu(F^{[i]}(t_1)) + i\lambda_1$, the least weight $\mu'_F$, and the set $M'(F)$ of the indices where it is attained.

The monomial condition. Let $(K_0, s)$ be admissible, and let $F = \sum_{m=0}^nb_mX^m$ have coefficients in a field that contains $K_0$. For each $m \ge 1$ with $b_m \ne 0$ put
$$\omega_m = \nu(b_m) + m\nu(s) + p^{v_p(m)}\Delta_s.$$
We say that $F$ satisfies (MT) at $s$ if the least of the numbers $\omega_m$ is attained at exactly one index $m_0$, and $p$ does not divide $m_0$.

Separated forms. A *separated form* of $g \in N_2$ is an element $D + E \in [g]_{N_2}$ with $D \in N_1$ and $E \in E_2$. For a separated form we use two conditions.

- (S1) The class $[D]_{N_1}$ meets $\mathrm{Gen}(N_1)$.
- (S2) The class $[E]_{E_2}$ meets $\mathrm{Gen}(E_2)$.

The peeling. We use the reduced odd part $R_H$ of Definition 9.116.32 and the words of Part B of Section 9.127. In Setting H there is $h_D \in H$ with $D - \wp(h_D) = R_H(D)$, unique up to $\mathbb{F}_p$, and $\delta_D = \operatorname{dist}(h_D, N_1)$. In the same way $\delta_E = \operatorname{dist}(h_E, E_2)$. The peeling of Proposition 9.116.12 *reaches stage $n$* if $P_n$ is defined and $[D - P_n]_{N_1}$ and $[E + P_n]_{E_2}$ are both ramified, and it *stops* if some stage is not reached. Stage $0$ has $P_0 = 0$. If the peeling never stops, the numbers $v_n$ of Proposition 9.116.12, part 3, increase to a limit $v^* \le 0$.

The data of Theorem 9.28.23. In Parts D and E we also use these data, as in the Setting of Section 9.127. So $p$ is any prime, $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, and we work in Setting H. The element $t_1 = \wp(\sigma)$ is that of Proposition 4.4.5, with
$$\sigma = \sum_{j \ge 0}x^{e_j}, \qquad e_j = -1 - \varepsilon^{j+1}, \qquad \varepsilon = \sqrt2 - 1.$$
So $\nu(\sigma) = -\sqrt2$, $\nu(t_1) = -p\sqrt2$, $\lambda_1 = -p$ and $\Delta_1 = p\sqrt2 - p = p\varepsilon$. The element $t_2 = t_\kappa$ is admissible in the sense of Section 9.127: its support is $\{\zeta_i\}$ with $0 = \zeta_1 < \zeta_2 < \dots$ in $\Gamma$ and the limit $1/2$, and it has the properties (E) of Lemma 9.28.22. So $t_2$ is a t-element over $N_1$, $\nu(t_2) = 0$, and the partial sums of $t_2$ lie in $K_0$ and approach $t_2$ with the values $\zeta_{r+1}$. Hence $\operatorname{dist}(t_2, K_0) \ge 1/2$, and $\operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, N_1) = 1/2$. So $\delta_{t_2} = 1/2$ and $\Delta_{t_2} = 1/2$. By "the data of Theorem 9.28.23" we mean the data $(x, t_1, t_2)$, not the single class of that theorem.

### Part A. The monomial test

The test rests on one fact about binomial coefficients modulo $p$.

**Lemma 9.133.1 (a Lucas fact).** Let $m \ge 1$, and write $m = p^em'$ with $p \nmid m'$. If $1 \le i \le m$ and $\binom mi \not\equiv 0 \pmod p$, then $p^e$ divides $i$, so $p^e \le i$. Also $\binom m{p^e} \not\equiv 0 \pmod p$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* Write $m = \sum_km_kp^k$ and $i = \sum_ki_kp^k$ in base $p$. By Lucas' theorem, $\binom mi \equiv \prod_k\binom{m_k}{i_k} \pmod p$, and $\binom{m_k}{i_k} = 0$ when $i_k > m_k$. The digits $m_k$ with $k < e$ are $0$. So the product is not $0$ only if $i_k = 0$ for every $k < e$, that is, only if $p^e$ divides $i$. For $i = p^e$ the only nonzero digit is $i_e = 1$, and $m_e \ge 1$ because $m_e$ is the last digit of $m'$ and $p \nmid m'$. So every factor is $\binom{m_k}{0} = 1$ or $\binom{m_e}{1} = m_e \not\equiv 0$. $\square$

**Proposition 9.133.2 (the monomial test).** Let $M \subseteq \tilde\Omega$ be a henselian field with $K_0 \subseteq M$. Let $s \in \tilde\Omega$ with $(K_0, s)$ admissible and $\nu(s - a) \in \Gamma$ for every $a \in K_0$. Note that $\Gamma \subseteq \nu(M^\times)$, since $K_0 \subseteq M$. Let $F = \sum_{m=0}^nb_mX^m \in M[X]$ be nonconstant with $F(s) \in M$, and assume that $F$ satisfies (MT) at $s$. Then $s \in M$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct after a change of wording in the hypothesis on value groups. It is proved here from Lemma 9.116.27.

This statement is not in Lean.

*Proof.* Choose $a_r \in K_0$ such that $\gamma_r = \nu(s - a_r)$ increases strictly to $\delta_s$. This is possible because the supremum is not attained. Since $\delta_s > \nu(s)$, we have $\gamma_r > \nu(s)$ for large $r$, and then $\nu(a_r) = \nu(s)$. We keep only these $r$. Put $d_r = \gamma_r - \nu(s)$. Then $d_r > 0$, and $d_r$ increases to $\Delta_s$.

Put $P(T) = F(T) - F(s) \in M[T]$. Then $P(s) = 0$, and $P^{[i]} = F^{[i]}$ for $i \ge 1$, with
$$F^{[i]}(a_r) = \sum_{m \ge i}\binom mib_ma_r^{m-i}.$$
A term with $\binom mi \equiv 0$ vanishes. A term with $\binom mi \not\equiv 0$ and $b_m \ne 0$ has the value $\nu(b_m) + (m - i)\nu(s)$. We call such a term *surviving*.

Index $1$. Here $\binom m1 = m$, so the surviving terms are those with $p \nmid m$. For them $p^{v_p(m)} = 1$, and the value of the term plus $\gamma_r$ is $\nu(b_m) + m\nu(s) + d_r = \omega_m - \Delta_s + d_r$. The index $m_0$ is the unique minimizer of all the $\omega_m$, and $p \nmid m_0$. So the term of $m_0$ has the strictly least value among the surviving terms, and
$$\nu(F'(a_r)) + \gamma_r = \omega_{m_0} - \Delta_s + d_r.$$
In particular $F'(a_r) \ne 0$.

Index $i \ge 2$. Let $m$ give a surviving term, and put $e = v_p(m)$. By Lemma 9.133.1, $p^e \le i$. The value of the term plus $i\gamma_r$ is
$$\nu(b_m) + (m - i)\nu(s) + i\gamma_r = \nu(b_m) + m\nu(s) + id_r = \omega_m - p^e\Delta_s + id_r.$$
We subtract the index $1$ quantity. Since $i - 1 \ge p^e - 1$ and $d_r > 0$, the difference is
$$(\omega_m - \omega_{m_0}) - (p^e - 1)\Delta_s + (i - 1)d_r \ge (\omega_m - \omega_{m_0}) - (p^e - 1)(\Delta_s - d_r).$$
- For $m = m_0$ we have $e = 0$, and the difference is $(i - 1)d_r > 0$.
- For $m \ne m_0$ we have $\omega_m - \omega_{m_0} > 0$, and $\Delta_s - d_r$ tends to $0$.

Only finitely many $m$ and $i$ occur. So for all large $r$, every surviving term at every index $i \ge 2$ has a value plus $i\gamma_r$ greater than the index $1$ quantity. Hence
$$\nu(P'(a_r)) + \gamma_r < \nu(P^{[i]}(a_r)) + i\gamma_r \quad \text{for each } i \ge 2,$$
where the right side is $\infty$ if $P^{[i]}(a_r) = 0$. Fix such an $r$. The element $T_0 = a_r$ lies in $K_0 \subseteq M$, and $\gamma_r = \nu(s - T_0)$ lies in $\Gamma \subseteq \nu(M^\times)$. Lemma 9.116.27 gives $s \in M$. $\square$

**Remark 9.133.3 (the same technique as Corollary 9.116.28).** Corollary 9.116.28 and Proposition 9.127.19 also apply Lemma 9.116.27 at a point $T_0 \in K_0$. Proposition 9.133.2 extends them in two ways. It allows any nonadditive $F$. And it reads its hypothesis from the values of the coefficients alone, with no evaluation at $s$. It uses no Kaplansky theory, no henselian monomial base, no independence of a pair, and no Setting H. The control case shows why $p \nmid m_0$ is needed: if the unique minimizer $m_0$ is divisible by $p$, its term vanishes in $F'$, and the index $1$ quantity does not see $\omega_{m_0}$.

Status: a reading of the proofs.

**Corollary 9.133.4 (an (MT) representative gives a generator).** Let $\wp(\theta) = g$ be a defect step over $N_2$. Assume that $[g]_{N_2}$ contains $w = F(t_1) = \sum_mb_mt_1^m$ with $F \in E_2[X]$, and that $F$ satisfies (MT) at $t_1$.
1. $N_2 = h(k(x, w, t_2))$. So $w \in \mathrm{Gen}(N_2)$ with the partner $t_2$.
2. Let $c \in N_2$ with $g - \wp(c) = w$. Then $N_2(\theta) = h(k(x, \theta - c, t_2))$. So (a), (b) and (c) of Theorem 9.28.27 hold.
3. (Alt1') holds for the presentation $(w, t_2)$.

The same holds with $t_1$ and $t_2$ exchanged: if $[g]_{N_2}$ contains $F(t_2)$ with $F \in N_1[X]$ satisfying (MT) at $t_2$, then $N_2 = h(k(x, F(t_2), t_1))$, and the conclusions hold with the partner $t_1$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. It holds on any data of the Setting.

This statement is not in Lean.

*Proof.* (1) Put $M = h(k(x, w, t_2)) \subseteq N_2$. The field $M$ is henselian and contains $K_0$ and $t_2$, so it contains $E_2$ and every $b_m$. Also $F(t_1) = w \in M$. The pair $(K_0, t_1)$ is admissible, and $\nu(t_1 - a) \in \Gamma$ for $a \in K_0$, because $N_1$ has the value group $\Gamma$. Proposition 9.133.2 gives $t_1 \in M$. So $M$ contains $k(x, t_1, t_2)$, and $M = N_2$.

(2) This is Theorem 9.28.27, (a) implies (b), with $\theta' = \theta - c$, as in the proof of Corollary 9.28.28.

(3) By part 1, $(w, t_2)$ is a presentation. Its first level $h(k(x, w))$ contains $w$, and $w \in [g]_{N_2}$.

For the exchanged form, $(K_0, t_2)$ is admissible (Setting), and the same proof applies with $M = h(k(x, F(t_2), t_1))$. $\square$

**Corollary 9.133.5 (leading monomials prime to $p$).** Let $\wp(\theta) = g$ be a defect step over $N_2$ whose class contains $ct_1^m + E$, with $c \in h(K_0)$ nonzero, $m \ge 1$, $p \nmid m$ and $E \in E_2$ arbitrary. Then the conclusions of Corollary 9.133.4 hold. In particular they hold for $ct_1^{p+1} + E$. The same holds for $ct_2^m + D$ with $D \in N_1$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. It holds on any data of the Setting.

This statement is not in Lean.

*Proof.* The polynomial $F = cX^m + E \in E_2[X]$ has exactly one index $m \ge 1$ with a nonzero coefficient. So (MT) holds with $m_0 = m$. Apply Corollary 9.133.4. The exchanged case is the same with $F = cX^m + D \in N_1[X]$ at $t_2$. $\square$

So HR for the class $ct_1^{p+1} + E$ of item 1 of the list "What stays open" of Section 9.127 is known on any data. On the data of Theorem 9.28.23 it also follows from Proposition 9.28.44: there $(t_1, t_2)$ is independent over $h(K_0)$ (Theorem 9.28.41, part 1), and $M'(cX^{p+1} + E) = \{1\}$ (Example 9.133.10 and Lemma 9.133.8). What stays open for this class is only the question whether its peeling stops.

**Corollary 9.133.6 (a leading monomial with an additive part).** Let
$$f = cX^m + a_1X + \sum_{l=1}^{L}c_lX^{p^l}$$
with $c, a_1, c_l \in h(K_0)$, $m > 1$ and $p \nmid m$, and let $E \in E_2$. For the nonzero coefficients put
$$\omega_m = \nu(c) + m\nu(t_1) + \Delta_1, \qquad \omega_1 = \nu(a_1) + \lambda_1, \qquad \omega_{p^l} = \nu(c_l) + p^l\lambda_1.$$
If the least of these numbers is attained exactly once, at the index $m$ or at the index $1$, then $F = f + E$ satisfies (MT) at $t_1$. So a defect step whose class contains $f(t_1) + E$ has the conclusions of Corollary 9.133.4.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* We have $\nu(t_1) + \Delta_1 = \lambda_1$. So $p^l\nu(t_1) + p^{v_p(p^l)}\Delta_1 = p^l\lambda_1$, and the listed numbers are the $\omega$ of the Setting for $F$ at $t_1$. The index $m$ is prime to $p$, and so is the index $1$. Apply Corollary 9.133.4. $\square$

For $c = 0$ the condition says that $a_1 \ne 0$ and $\omega_1 < \omega_{p^l}$ for each $l$ with $c_l \ne 0$. This is $(\nu(a_1) - \nu(c_l))/(p^l - 1) < \lambda_1$, the condition (N1') of Proposition 9.127.19 with $r_l = c_l$. So for $c = 0$, Corollary 9.133.6 is Proposition 9.127.19 in the $t_1$ direction. For $c \ne 0$ it adds a leading term $ct_1^m$ with $p \nmid m$.

**Corollary 9.133.7 (monomial classes).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and assume that $[g]_{N_2}$ contains $ct_1^it_2^j$ with $c \in h(K_0)$ nonzero, $i, j \ge 0$ and $(i, j) \ne (0, 0)$.
1. If $p \nmid i$, Corollary 9.133.4 applies to $F = (ct_2^j)X^i$. If $p \nmid j$, its exchanged form applies to $F = (ct_1^i)X^j$. This holds on any data of the Setting.
2. In Setting H, for every such $(i, j)$, the step satisfies (a), hence (b) and (c), and (Alt1') holds for some presentation.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. Part 2 uses Theorem 9.28.27, items 2 and 3.

This statement is not in Lean.

*Proof.* (1) A polynomial with a single index $m \ge 1$ with a nonzero coefficient satisfies (MT).

(2) Put $v_p(0) = \infty$, $q = p^{\min(v_p(i), v_p(j))}$ and $u = t_1^{i/q}t_2^{j/q}$. At least one of $i/q$ and $j/q$ is prime to $p$.
- If $p \nmid i/q$, apply Proposition 9.133.2 with $s = t_1$, $M = h(k(x, u, t_2))$ and $F = t_2^{j/q}X^{i/q} \in M[X]$. Then $F(t_1) = u \in M$ and (MT) holds, so $t_1 \in M$ and $N_2 = h(k(x, u, t_2))$.
- Otherwise $p \nmid j/q$. The same argument with $s = t_2$, $M = h(k(x, u, t_1))$ and $F = t_1^{i/q}X^{j/q}$ gives $N_2 = h(k(x, u, t_1))$.

In both cases $u$ has a partner $z$, and $(u, z)$ is a presentation. The element $ct_1^it_2^j = cu^q$ lies in $h(k(x, u))$, because $c \in h(K_0)$. So (Alt1') holds for $(u, z)$. By Theorem 9.28.27, item 2, (Alt1') with $\operatorname{dist}(u, K_0) < \infty$ gives (a) in Setting H, and by item 3 the case $\operatorname{dist}(u, K_0) = \infty$ does not occur. Then (b) and (c) follow from Theorem 9.28.27. $\square$

The proof of part 2 gives a general principle: in Setting H, a class that meets $h(k(x, u))$ for some $u \in \mathrm{Gen}(N_2)$ has (a).

### Part B. Comparison with Proposition 9.28.44

Proposition 9.28.44 needs an independent pair and the condition $M'(F) = \{1\}$. The test (MT) implies this condition.

**Lemma 9.133.8 ((MT) gives $M'(F) = \{1\}$).** Let $F \in E_2[X]$ be nonconstant and satisfy (MT) at $t_1$. Then $M'(F) = \{1\}$, and $\mu'_F = w'_1(F) = \omega_{m_0}$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Repeat the proof of Proposition 9.133.2 with $t_1$ in the place of $a_r$ and $\Delta_1$ in the place of $d_r$. At index $1$ the term of $m_0$ in $F'(t_1)$ is the unique term of least value, so $\nu(F'(t_1)) = \omega_{m_0} - \Delta_1 - \nu(t_1)$ and $w'_1(F) = \omega_{m_0}$, because $\nu(t_1) + \Delta_1 = \lambda_1$. At an index $i \ge 2$, a surviving term of $m$ with $e = v_p(m)$ has a value plus $i\lambda_1$ equal to $\omega_m - p^e\Delta_1 + i\Delta_1$, and $p^e \le i$ by Lemma 9.133.1. So it exceeds $\omega_{m_0}$ by at least $\omega_m - \omega_{m_0} > 0$ for $m \ne m_0$, and by $(i - 1)\Delta_1 > 0$ for $m = m_0$. Hence $w'_i(F) > w'_1(F)$ for each $i \ge 2$. $\square$

So on the data of Theorem 9.28.23, where $(t_1, t_2)$ is independent over $h(K_0)$, Corollary 9.133.4 is contained in Proposition 9.28.44. It adds two things. It needs neither independence nor the value of $\operatorname{dist}(t_1, E_2)$, and the open list of Section 9.28 asks whether $(t_1, t_2 - c)$ can be made independent for every t-element $t_2$ over $N_1$. And it is a termwise test on the values of the coefficients.

**Example 9.133.9 (Example 9.28.46 without independence).** Take the data of Theorem 9.28.23, and let $\kappa_0 = x_1^{1-p}$ if $p$ is odd and $\kappa_0 = x_1x_2^{-2}$ if $p = 2$. Let $\eta$ be an integer with $\eta \ge 3p$ if $p$ is odd and $\eta \ge 6$ if $p = 2$, and put $g = t_1 + \kappa_0(1 + x_1^\eta t_1^2)t_2^p$, as in Example 9.28.46. Then $g = F(t_1)$ with
$$F = X + \kappa_0t_2^p + \kappa_0x_1^\eta t_2^pX^2 \in E_2[X],$$
and $F$ satisfies (MT) at $t_1$ with $m_0 = 1$. So Corollary 9.133.4 gives $N_2(\theta) = h(k(x, \theta, t_2))$, which is Example 9.28.46, part 4, with no use of Theorem 9.28.41, part 1.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct and checked the numbers by exact computation in $\mathbb{Z}[\sqrt2]$.

This statement is not in Lean.

*Proof.* Recall $\nu(t_2) = 0$, $\nu(t_1) = -p\sqrt2$, $\lambda_1 = -p$ and $\Delta_1 = p\sqrt2 - p$. The index $1$ has $b_1 = 1$, so $\omega_1 = \lambda_1 = -p$. The index $2$ has $\nu(b_2) = \nu(\kappa_0) + \eta$.
- $p$ odd. Then $v_p(2) = 0$ and $\nu(\kappa_0) = 1 - p$, so $\omega_2 = 1 - p + \eta - 2p\sqrt2 + p\sqrt2 - p = 1 - 2p + \eta - p\sqrt2$. With $\eta \ge 3p$ this is at least $1 + p - p\sqrt2$, and $1 + p - p\sqrt2 > -p$ because $1 + p(2 - \sqrt2) > 0$.
- $p = 2$. Then $v_2(2) = 1$ and $\nu(\kappa_0) = 1 - 2\sqrt2$, so $\omega_2 = 1 - 2\sqrt2 + \eta - 4\sqrt2 + 2(2\sqrt2 - 2) = \eta - 3 - 2\sqrt2$. With $\eta \ge 6$ this is at least $3 - 2\sqrt2 > 0 > -2$.

So $\omega_2 > \omega_1$, and (MT) holds with $m_0 = 1$. Since $g = F(t_1)$, we take $c = 0$ in Corollary 9.133.4, part 2. $\square$

**Example 9.133.10 (the weights of $cX^{p+1}$).** Let $c \in h(K_0)$ be nonzero, and let $f = cX^{p+1}$, with the weights at $t_1$. The indices $j \ge 1$ with $f^{[j]} \ne 0$ are $1$, $p$ and $p + 1$. The weight at the index $p$ exceeds the weight at the index $1$ by $(p - 1)\Delta_1$, and the weight at the index $p + 1$ exceeds it by $p\Delta_1$. So $M(f) = \{1\}$, and the least weight is $\nu(c) + p\nu(t_1) + \lambda_1$. On the data of Theorem 9.28.23 it is $\nu(c) - p - p^2\sqrt2$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct and checked it by exact computation.

This statement is not in Lean.

*Proof.* In base $p$ the number $p + 1$ has the digits $1, 1$. By Lucas' theorem $\binom{p+1}j \not\equiv 0$ exactly for $j \in \{0, 1, p, p + 1\}$, and then $\binom{p+1}j \equiv 1$. So $f^{[1]} = cX^p$, $f^{[p]} = cX$ and $f^{[p+1]} = c$. The weights are $\nu(c) + p\nu(t_1) + \lambda_1$, $\nu(c) + \nu(t_1) + p\lambda_1$ and $\nu(c) + (p + 1)\lambda_1$. The differences from the first are $(p - 1)(\lambda_1 - \nu(t_1)) = (p - 1)\Delta_1$ and $p(\lambda_1 - \nu(t_1)) = p\Delta_1$. On the data, $p\nu(t_1) + \lambda_1 = -p^2\sqrt2 - p$. $\square$

### Part C. Separated classes

We now turn to a separated form $D + E$. Lemma 9.133.11 puts (S1) in polynomial form, and Theorem 9.133.12 shows which separated steps (S1) and (S2) cover.

**Lemma 9.133.11 ((S1) in polynomial form).** Let $D \in N_1$.
1. (S1) holds for $D$ if and only if $[D]_{N_1}$ contains $f(t_1)$ for some nonconstant $f \in h(K_0)[X]$ with $M(f) = \{1\}$.
2. (S1) for $D$ is equivalent to (S1) for $D + a$, for each $a \in h(K_0)$.
3. If $[D]_{N_1}$ contains $F(t_1)$ for some $F \in h(K_0)[X]$ that satisfies (MT) at $t_1$, then (S1) holds.

The same holds for $E \in E_2$, $t_2$ and (S2).

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. We use the simplification of the report: Lemma 4.2.32 for one direction of part 1, and Lemma 4.5.1 for the density.

This statement is not in Lean.

*Proof.* (1) First let $f(t_1) \in [D]_{N_1}$ with $M(f) = \{1\}$. The pair $(K_0, t_1)$ is admissible. Lemma 4.2.32 with $T = t_1$ and $q = f$ gives $h(K_0(t_1)) = h(K_0(f(t_1)))$, that is, $N_1 = h(k(x, f(t_1)))$. So $f(t_1) \in [D]_{N_1} \cap \mathrm{Gen}(N_1)$.

Conversely, let $u \in [D]_{N_1}$ with $N_1 = h(k(x, u))$. Put $B = h(K_0)$, a henselian monomial base in the sense of Section 4.5.
- The element $u$ is transcendental over $K_0$. Otherwise $N_1$ is algebraic over $B$ and immediate, so $N_1 = B$ by Theorem 4.2.5. Then $t_1 \in B$, and $\operatorname{dist}(t_1, K_0) = \operatorname{dist}(t_1, B) = \infty$ by Lemma 4.5.1. This contradicts $\lambda_1 < \infty$.
- $\operatorname{dist}(u, K_0) < \infty$. Otherwise $u$ lies in the closure of $K_0$, so $K_0(u)$ lies in this closure, which is a field. By Lemma 4.5.1, $K_0(u)$ is dense in $h(K_0(u)) = N_1$. So $t_1$ lies in the closure of $K_0$, and $\lambda_1 = \infty$. This is false.

So $t_1$ and $u$ are both coordinates of $N_1$ over $B$ in the sense of Section 4.5. Lemma 4.5.11 with $W = t_1$ and $W' = u$ gives a number $\epsilon$ such that each $f \in B[X]$ with $\nu(u - f(t_1)) > \epsilon$ has $M_{t_1}(f) = \{1\}$. Lemma 4.5.8 gives $f \in B[X]$ with $\nu(u - f(t_1)) > \max(\epsilon, 0)$. Then $u - f(t_1) \in \wp(N_1)$ by Lemma 9.28.1, part 1, so $f(t_1) \in [u]_{N_1} = [D]_{N_1}$. The weights of Section 4.5 at $W = t_1$ over $B$ are those of Definition 4.2.3, because $\operatorname{dist}(t_1, B) = \operatorname{dist}(t_1, K_0)$ (Lemma 4.5.1). The set $M(f)$ is defined, so $f$ is not constant.

(2) Let $u \in [D]_{N_1} \cap \mathrm{Gen}(N_1)$. Then $u + a \in [D + a]_{N_1}$, and $u + a \in \mathrm{Gen}(N_1)$ by the Setting. The converse is the same with $-a$. In the form of part 1: $(f + a)(t_1) \in [D + a]_{N_1}$, and $M(f + a) = M(f)$, because the Hasse derivatives of order at least $1$ agree.

(3) Apply Proposition 9.133.2 with $s = t_1$ and $M = h(k(x, F(t_1)))$. The field $M$ contains $h(K_0)$, so it contains the coefficients of $F$. It gives $t_1 \in M$, so $M = N_1$ and $F(t_1) \in \mathrm{Gen}(N_1)$.

For $E_2$ the same proofs apply, because $(K_0, t_2)$ is admissible and $\operatorname{dist}(t_2, K_0) < \infty$. $\square$

**Theorem 9.133.12 (separated steps).** Let $\wp(\theta) = g = D + E$ be a defect step over $N_2$ with $D \in N_1$ and $E \in E_2$.
1. On any data of the Setting: if (S1) or (S2) holds, then $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$, $N_2(\theta)$ is HR in the form (b) of Theorem 9.28.27, and (Alt1') holds for some presentation. This covers the case where $D + a$ is congruent to some $f(t_1)$ with $M(f) = \{1\}$ for some $a \in h(K_0)$, and the case where $[D]_{N_1}$ contains an (MT) polynomial in $t_1$ over $h(K_0)$, for instance $D = ct_1^{p+1}$, for any $E \in E_2$.
2. In Setting H with $t_2$ a t-element over $N_1$: if the peeling of $D + E$ stops, then (S1) or (S2) holds. Here the peeling may stop at stage $0$, where one of the two classes is not ramified.
3. In the same setting as part 2: if neither (S1) nor (S2) holds, then for every $a \in h(K_0)$ the classes $[D + a]_{N_1}$ and $[E - a]_{E_2}$ are both ramified, and the peeling of $D + E$ never stops.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. It is relative to Corollary 9.28.28 and Proposition 9.28.29, with their status.

This statement is not in Lean.

*Proof.* (1) Let (S1) hold, and let $u = D - \wp(c) \in \mathrm{Gen}(N_1)$ with $c \in N_1$. Corollary 9.28.28 gives $g - \wp(c) \in \mathrm{Gen}(N_2)$ with the partner $t_2$, and $N_2(\theta) = h(k(x, \theta - c, t_2))$. So (a) and (b) hold, and Proposition 9.116.13, part 5, gives (Alt1') for some presentation. Under (S2) use the exchanged form of Corollary 9.28.28. The listed cases have (S1) by Lemma 9.133.11, parts 1 to 3, and Example 9.133.10 or Corollary 9.133.5 for $ct_1^{p+1}$.

(2) Let the peeling stop at stage $n$, with $P_n \in K_0$. Then $[D - P_n]_{N_1}$ or $[E + P_n]_{E_2}$ is not ramified.
- Let $[D - P_n]_{N_1}$ be a defect class. Proposition 9.28.29 (Setting H and $\lambda_1 < \infty$) gives $c \in N_1$ with $N_1 = h(k(x, D - P_n - \wp(c)))$. So (S1) holds for $D - P_n$, and for $D$ by Lemma 9.133.11, part 2.
- Let $[D - P_n]_{N_1}$ be trivial. Then $g \equiv E + P_n$ modulo $\wp(N_2)$, and $[g]_{N_2}$ is a defect class (Lemma 9.28.2). The class $[E + P_n]_{E_2}$ is not trivial, since otherwise $g \in \wp(N_2)$ and $\theta \in N_2$. It is not ramified: otherwise it has an element of negative value outside $p\Gamma$, and this element lies in $[g]_{N_2}$, so $[g]_{N_2}$ is ramified by Lemma 9.28.1, parts 2 and 3. So $[E + P_n]_{E_2}$ is a defect class. Proposition 9.28.29 over $E_2$ applies, since $t_2$ is transcendental over $K_0$ and $\operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, N_1) < \infty$. It gives (S2) for $E + P_n$, hence for $E$.
- The two cases with $[E + P_n]_{E_2}$ not ramified are the same with the roles exchanged.

(3) Let $a \in h(K_0)$, and assume that $[D + a]_{N_1}$ is not ramified. Then $g = (D + a) + (E - a)$, and the argument of part 2 with $D + a$ and $E - a$ in the place of $D - P_n$ and $E + P_n$ gives (S1) for $D + a$ or (S2) for $E - a$. By Lemma 9.133.11, part 2, this gives (S1) or (S2). The same holds if $[E - a]_{E_2}$ is not ramified. So without (S1) and (S2) all these classes are ramified, and by part 2 the peeling never stops. $\square$

So on the data of the Setting, in Setting H with $t_2$ a t-element over $N_1$, the separated part of the problem is the following case.

(O-sep) $[D]_{N_1}$ contains no $f(t_1)$ with $f \in h(K_0)[X]$ and $M(f) = \{1\}$, and $[E]_{E_2}$ contains no $f(t_2)$ with $f \in h(K_0)[X]$ and $M(f) = \{1\}$.

In this case the peeling is infinite and all the shifted classes are ramified. This sharpens Remark 9.28.48: the separated steps that Corollary 9.28.28 does not cover are exactly those of (O-sep), and every stopped peeling lies inside the case that Corollary 9.28.28 covers.

### Part D. Bounds for an infinite peeling

In this part we bound the limit $v^*$ of an infinite peeling from both sides. For $D \in N_1$ and $E \in E_2$ put
$$s_1(D) = \sup\{\operatorname{dist}(D', K_0) : D' \in [D]_{N_1}\}, \qquad s_1(E) = \sup\{\operatorname{dist}(E', K_0) : E' \in [E]_{E_2}\}.$$
We write $\hat K_0$ for the closure of $K_0$ in $H$.

**Lemma 9.133.13 (two bounds for $v^*$).** Work in Setting H. Let $\wp(\theta) = D + E$ be a defect step over $N_2$ with $D \in N_1$, $E \in E_2$, and $[D]_{N_1}$ and $[E]_{E_2}$ both ramified. Assume that the peeling of Proposition 9.116.12 never stops, with $v_n \uparrow v^* \le 0$.
1. $\nu(D' - a) < v^*$ for every $D' \in [D]_{N_1}$ and every $a \in \hat K_0$, and $\nu(E' - a) < v^*$ for every $E' \in [E]_{E_2}$ and every $a \in \hat K_0$.
2. $s_1(D) \le v^*$ and $s_1(E) \le v^*$.
3. $v^* \le p\delta_D$ and $v^* \le p\delta_E$.

So
$$\max(s_1(D), s_1(E)) \le v^* \le \min(p\delta_D, p\delta_E, 0).$$

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. Part 3 is proved here as the report repairs it, from Proposition 9.116.12, part 3, and Theorem 9.127.6, parts 1 and 2. No part needs $t_2$ to be a t-element.

This statement is not in Lean.

*Proof.* We use two facts about $R_H$.
- For every $h \in H$, $\operatorname{supp}R_H(h) \subseteq [\nu(h), 0)$, and $R_H(h) = 0$ if $\nu(h) \ge 0$. Indeed, by Definition 9.116.32 the support of $R_H(h)$ lies in the set of the $p^{-e}\gamma$ with $\gamma \in \operatorname{supp}h$, $\gamma < 0$ and $e \ge 0$. Each such point is negative and at least $\gamma \ge \nu(h)$. If $\nu(h) \ge 0$, there is no such $\gamma$.
- $R_H(D') = R_H(D)$ for $D' \in [D]_{N_1}$, since $\wp(N_1) \subseteq \wp(H)$ (Lemma 9.116.33, part 2).

(1) Let $D' \in [D]_{N_1}$ and $a \in \hat K_0$. By Lemma 9.116.33, part 4, $R_H(D) = R_H(a) + R_H(D' - a)$. The series $R_H(a)$ has finite support: this is shown in the proof of Corollary 9.116.35. By Proposition 9.116.34, $R_H(D)$ has infinitely many support points below $v^*$. So $R_H(D' - a)$ has a support point $z < v^*$, and the first fact gives $\nu(D' - a) \le z < v^*$. The $E$ side is the same.

(2) Take the supremum over $a \in K_0$ in part 1. This gives $\operatorname{dist}(D', K_0) \le v^*$ for each $D'$.

(3) Let $n \ge 0$. By Proposition 9.116.12, part 3, the class $[D - P_n]_{N_1}$ is ramified with the supremum $v_n$, and $P_n$ is a finite sum of terms $cx^v$ with $c \in k$, $v < 0$ and $v \notin p\Gamma$. If $R_H(D) = P_n$, then $D - P_n \in \wp(H)$ (Lemma 9.116.33, parts 2 and 4), every element of the class has a value in $p\Gamma$ or a value at least $0$ (Lemma 9.28.1, part 4), and the class is not ramified. So $R_H(D) \ne P_n$. Theorem 9.127.6, part 1, with $P = P_n$ says that the class is ramified only if $u_0 = \min\operatorname{supp}(R_H(D) - P_n)$ is less than $p\delta_D$, and that the supremum is then $u_0$. So $v_n = u_0 < p\delta_D$. This holds for every $n$, so $v^* \le p\delta_D$. The bound $v^* \le p\delta_E$ follows in the same way from Theorem 9.127.6, part 2, and the class $[E + P_n]_{E_2}$. Finally $v^* \le 0$ because every $v_n$ is negative. $\square$

**Corollary 9.133.14 (a quantitative stop).** In Setting H, let $\wp(\theta) = D + E$ be a defect step over $N_2$ with $D \in N_1$ and $E \in E_2$. If $s_1(D) > \min(p\delta_D, p\delta_E, 0)$ or $s_1(E) > \min(p\delta_D, p\delta_E, 0)$, then the peeling of $D + E$ stops. This contains the case of Corollary 9.116.35 in which $[D]_{N_1}$ or $[E]_{E_2}$ contains an element of $\hat K_0$, where $s_1 = \infty$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, with the repair of Lemma 9.133.13, part 3.

This statement is not in Lean.

*Proof.* If both classes are ramified and the peeling never stops, Lemma 9.133.13 gives $s_1(D), s_1(E) \le v^* \le \min(p\delta_D, p\delta_E, 0)$. If one class is not ramified, the peeling stops at stage $0$. $\square$

The next theorem restates Theorem 9.127.14 with its hypotheses written out. The proof of Theorem 9.127.14 uses the infinite peeling only through three facts, and we name them. We use the notation of Section 9.127: reduced forms (Part A there), the elements $A$, $A'$, $U$, the numbers $a = \nu(A)$ and $b_0 = \nu(U)$, the odd part $V$ and the coefficients $C_l$ of Lemma 9.127.8, and the resonance (RES).

**Theorem 9.133.15 (Theorem 9.127.14 under explicit hypotheses).** Take the data of Theorem 9.28.23. Let
$$D = a_1t_1 + \sum_{l=1}^{L}r_lt_1^{p^l}, \qquad E = a_2t_2 + \sum_{k=1}^{K}d_kt_2^{p^k} + c$$
be reduced forms in the sense of Section 9.127, with $a_1, a_2, r_l, d_k, c \in K_0$ and every $r_l$ and every $d_k$ odd. Let $v^* \le 0$ be a real number, and assume:
- (F1) $\operatorname{supp}(R_H(D) + R_H(E)) \subseteq [v^*, 0)$;
- (F2) $R_H(D)$ has infinitely many support points below $v^*$;
- (F3) $v^* \le p\delta_D$.

Then the conclusions of Theorem 9.127.14 hold: $U \ne 0$, $A \ne 0$, $a = b_0 = 1$ and $v^* = 0$; $R_H(D + E) = 0$; and (RES) holds. By Theorem 9.127.15, (RES) does not hold. So no such triple $(D, E, v^*)$ exists.

Status: proved here, as a reading of the proofs of Corollary 9.127.12 and Theorems 9.127.14 and 9.127.15. It is relative to Lemma 9.28.14, through Lemma 9.127.9. The referee report on the sep2f research notes checked this reading and asked for this restatement.

This statement is not in Lean.

*Proof.* We go through the proofs of Section 9.127 and name the place where each uses the situation of Part D there.
- Lemma 9.127.8 and Lemma 9.127.11 use only the reduced form and the data. They do not use $v^*$ or the peeling.
- Corollary 9.127.12, part 1, uses that $R_H(D)$ and $-R_H(E)$ agree at the exponents below $v^*$. This is (F1). Part 2 uses $v^* \le 0$, Lemma 9.127.11 and part 1. Part 3 uses part 2.
- Theorem 9.127.14, Step 1, uses that $R_H(D)$ has infinitely many points below $v^*$, which is (F2), with Lemma 9.127.8, part 3, and Corollary 9.127.12, part 3. Step 2 uses the points $z_n < v^*$ of Step 1 and $v^* \le 0$. Step 3 uses Lemma 9.127.8, part 4, Corollary 9.127.12, part 2, and Step 2.
- Step 4 uses Lemma 9.127.9 and the bound $v^* \le p\delta_D$. The proof in Section 9.127 takes this bound from Theorem 9.127.6, part 3. Here it is (F3), in the same non-strict form.
- Part 2 of Theorem 9.127.14 uses $\operatorname{supp}R_H(D + E) \subseteq [v^*, 0)$ at $v^* = 0$. This is (F1) with Lemma 9.116.33, part 4. Then Lemma 9.116.33, part 2, gives $D + E \in \wp(H)$.
- Part 3 uses part 2, the fact (R1) of Section 9.120, Lemma 9.127.2, Lemma 9.116.47, part 1, and Corollary 9.127.12, part 2, at $v^* = 0$.
- Theorem 9.127.15 uses only (RES), the $\zeta_i$ and the elements $d_k$.

No other step uses that $D + E$ is a defect step, that its classes are ramified, or that the elements $P_n$ exist. So the proofs give the three conclusions under (F1) to (F3), and Theorem 9.127.15 excludes the third. $\square$

Now let the separated form be any polynomial form. Let $f_1, f_2 \in K_0[T]$ and $c \in K_0$, and put $D = f_1(t_1)$ and $E = f_2(t_2) + c$. Write $f_i = f_i^{\rm add} + f_i^{\rm na}$, where $f_i^{\rm add}$ is the sum of the terms of $f_i$ whose degree is a power of $p$, with $1 = p^0$, and $f_i^{\rm na}$ is the sum of the other terms, with the constant term. Put
$$\nu_i = \operatorname{dist}(f_i^{\rm na}(t_i), K_0),$$
which is $\infty$ if $f_i^{\rm na}$ is constant. If $f_i^{\rm na}$ is not constant, Lemma 4.2.26 gives $\nu_i = \min_{j \ge 1}(\beta_j(f_i^{\rm na}) + j\delta_{t_i})$.

**Theorem 9.133.16 (separated forms that are not additive).** Take the data of Theorem 9.28.23, and let $D$, $E$, $\nu_1$, $\nu_2$ be as above. Let $\wp(\theta) = D + E$ be a defect step over $N_2$ with $[D]_{N_1}$ and $[E]_{E_2}$ both ramified. If the peeling of $D + E$ never stops, with the limit $v^*$, then $\min(\nu_1, \nu_2) \le v^*$. In particular:
1. If $\nu_1 > \min(p\delta_D, p\delta_E, 0)$ and $\nu_2 > \min(p\delta_D, p\delta_E, 0)$, the peeling stops.
2. If $\nu_1 > 0$ and $\nu_2 > 0$, the peeling stops, $[D + E]_{N_2}$ contains an additive class $f_1^{\rm add}(t_1) + f_2^{\rm add}(t_2) + c'$ with $c' \in K_0$, and Theorem 9.127.16 applies to it.
3. The same holds for every choice of polynomial representatives $f_1(t_1)$ of $[D]_{N_1}$ and $f_2(t_2) + c$ of $[E]_{E_2}$. So an infinite peeling has $v^* \ge \min(\nu_1, \nu_2)$ for each such choice.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. It is relative to Theorems 9.127.14 and 9.127.15, through Theorem 9.133.15, and so relative to Lemma 9.28.14. It uses Lemma 9.133.13 with its repair.

This statement is not in Lean.

*Proof.* Assume that $\nu_1 > v^*$ and $\nu_2 > v^*$. Choose $a_i \in K_0$ such that $w_i = f_i^{\rm na}(t_i) - a_i$ has $\nu(w_i) > v^*$. Put
$$D' = f_1^{\rm add}(t_1), \qquad E' = f_2^{\rm add}(t_2) + c + a_1 + a_2.$$
Then $D = D' + w_1 + a_1$, $E = E' + w_2 - a_1$, and $D + E = D' + E' + w_1 + w_2$. Lemma 9.127.1 gives reduced forms $D''$ and $E''$ with $D'' - D' \in \wp(N_1)$ and $E'' - E' \in \wp(E_2)$. This changes neither $R_H$ (Lemma 9.116.33, part 2) nor $\delta$: if $D'' = D' - \wp(y)$ with $y \in N_1$, we may take $h_{D''} = h_{D'} - y$. We check (F1) to (F3) for $(D'', E'', v^*)$.

(F1). By Lemma 9.116.33, part 4, the terms $R_H(a_1)$ cancel, and
$$R_H(D'') + R_H(E'') = R_H(D) + R_H(E) - R_H(w_1) - R_H(w_2).$$
By Proposition 9.116.34, $\operatorname{supp}(R_H(D) + R_H(E)) \subseteq [v^*, 0)$. By the first fact in the proof of Lemma 9.133.13, $\operatorname{supp}R_H(w_i) \subseteq [\nu(w_i), 0) \subseteq (v^*, 0)$.

(F2). $R_H(D'') = R_H(D) - R_H(w_1) - R_H(a_1)$. The series $R_H(D)$ has infinitely many points below $v^*$ (Proposition 9.116.34), $R_H(w_1)$ has none, and $R_H(a_1)$ has finitely many (proof of Corollary 9.116.35). If $f_1^{\rm add} = 0$, then $R_H(D'') = 0$, and this already contradicts the count. So the assumption fails in that case.

(F3). Write $D = R_H(D) + \wp(h_D)$, $w_1 = R_H(w_1) + \wp(h_{w_1})$ and $a_1 = R_H(a_1) + \wp(h_{a_1})$. By additivity, $D' - \wp(h_D - h_{w_1} - h_{a_1}) = R_H(D')$, so we may take $h_{D'} = h_D - h_{w_1} - h_{a_1}$.
- Take $h_{w_1}$ as in the proof of Lemma 9.116.33, part 1: a root $z_+$ of positive value, a constant in $k$, and telescoping terms at the exponents $p^{-i}\gamma$ with $i \ge 1$ and $\gamma$ a negative point of $\operatorname{supp}w_1$. Each such exponent is at least $\gamma/p \ge \nu(w_1)/p$. So $p\nu(h_{w_1}) \ge \min(0, \nu(w_1)) \ge v^*$.
- Take $h_{a_1}$ in the same way. The element $a_1 \in K_0$ has finitely many terms at negative exponents (proof of Corollary 9.116.35). So its telescoping part is a finite sum of monomials in $K_0$, its constant lies in $k$, and its positive part lies in $K_0$ and has a positive value, so its root $z_+$ lies in $h(K_0) + \mathbb{F}_p$ (Lemma 9.28.1, part 1, over $h(K_0)$). So $h_{a_1} \in h(K_0) + \mathbb{F}_p \subseteq N_1$.

Hence $\operatorname{dist}(h_{D'}, N_1) \ge \min(\operatorname{dist}(h_D, N_1), \nu(h_{w_1}))$, and
$$p\delta_{D''} = p\delta_{D'} \ge \min(p\delta_D, p\nu(h_{w_1})) \ge \min(p\delta_D, v^*) = v^*,$$
because $v^* \le p\delta_D$ by Lemma 9.133.13, part 3.

So $(D'', E'', v^*)$ satisfies (F1) to (F3) with $v^* \le 0$. This contradicts Theorem 9.133.15. Hence $\min(\nu_1, \nu_2) \le v^*$.

(1) By Lemma 9.133.13, $v^* \le \min(p\delta_D, p\delta_E, 0)$. So under the hypothesis of part 1, $\min(\nu_1, \nu_2) > v^*$, and the peeling cannot be infinite.

(2) Since $v^* \le 0$, part 1 of the argument shows that the peeling stops. If $\nu_i > 0$, there is $a_i \in K_0$ with $\nu(f_i^{\rm na}(t_i) - a_i) > 0$, and this element lies in $\wp(N_1)$ or in $\wp(E_2)$ by Lemma 9.28.1, part 1. So $D + E$ is congruent to $f_1^{\rm add}(t_1) + f_2^{\rm add}(t_2) + c + a_1 + a_2$ modulo $\wp(N_2)$, and Theorem 9.127.16 applies to this additive class.

(3) For other representatives $D_1 = f'_1(t_1) \in [D]_{N_1}$ and $E_1 = f'_2(t_2) + c_1 \in [E]_{E_2}$, the classes $[D_1 - P]_{N_1}$ and $[E_1 + P]_{E_2}$ agree with $[D - P]_{N_1}$ and $[E + P]_{E_2}$ for every $P \in K_0$. So the peeling of $D_1 + E_1$, for the step $\wp(\theta - z) = D_1 + E_1$ with $z \in N_2$, has the same $v_n$ and the same $v^*$. Apply the main claim to it. $\square$

**Remark 9.133.17 (the reach of Theorem 9.133.16, and other data).**
1. For $D = ct_1^{p+1}$, Example 9.133.10 gives $\nu_1 = \nu(c) - p - p^2\sqrt2$. This is far below $0$ unless $\nu(c)$ is large. So Theorem 9.133.16 says little about this class. HR for it comes from Corollary 9.133.5 instead. Theorem 9.133.16 is useful for classes whose non-additive part is close to $K_0$, for example a small multiple of a monomial of high value.
2. Theorem 9.133.16 holds with the same proof on the data of Remark 9.127.25: Setting H, the facts (i) to (vi) listed there, and $t_2$ a t-element over $N_1$ where the peeling or Theorem 9.133.12, parts 2 and 3, need it. Theorem 9.133.16 adds nothing to that list, because the first fact in the proof of Lemma 9.133.13, Corollary 9.116.35 and Lemma 9.28.1 hold in all of Setting H.

Status: a reading of the proofs, checked by the referee report on the sep2f research notes. Part 1 uses Example 9.133.10.

### Part E. The shift test and the smallest open case

By Theorem 9.133.12 the open separated case is (O-sep). To find candidates for it, one looks for classes whose obvious representatives have no index prime to $p$ as their dominant index. Such a representative does not decide (S1), because (S1) asks about every element of the class. This part shows that a shift by an element of $\wp(N_1)$ often gives a representative with $M = \{1\}$, and it gives the exact ranges where a simple shift works.

**Example 9.133.18 (a tie at the index $p$).** Take the data of Theorem 9.28.23. Choose $a \in K_0$ with $\nu(t_1 - a) \in (-p - \varepsilon, -p)$. Such $a$ exists, because $\lambda_1 = -p$ is a supremum that is not attained. Let $f = X^{p+1} - a^pX$, and put $b = \nu(t_1^p - a^p) = p\nu(t_1 - a)$, so $b \in (-p^2 - p\varepsilon, -p^2)$. Then:
- $f^{[1]} = X^p - a^p$, so $\beta_1 = b$;
- $f^{[p]} = X$, so $\beta_p = \nu(t_1) = -p\sqrt2$, which lies in $p\Gamma$;
- $f^{[p+1]} = 1$, and $f^{[j]} = 0$ for $2 \le j \le p - 1$.

The weights are $b - p$, $-p\sqrt2 - p^2 = -p^2 - p - p\varepsilon$ and $-p^2 - p$. The second is the least, so $M(f) = \{p\}$. In the coordinate $y = t_1 - a$ we have $f(t_1) = t_1y^p = y^{p+1} + ay^p$, and (MT) at $y$ fails, with the least $\omega$ at the index $p$. So adding an additive term to $t_1^{p+1}$ can move the dominant index to $p$, and Corollary 9.133.6 does not apply to this representative. If $[f(t_1)]_{N_1}$ is a defect class, Proposition 9.28.29 gives (S1). If it is ramified and has no representative with $M = \{1\}$, then $f(t_1) + E$ is a test case for (O-sep). We do not know which case occurs. A shift by $\wp$ of a suitable polynomial in $t_1$, as in Lemma 9.133.19, may give a representative with $M = \{1\}$. Theorem 9.137.8 settles this question: a shift by $\wp$ of a polynomial of degree one in $t_1$ gives a representative with $M = \{1\}$, for every $a \in h(K_0)$, so (S1) holds.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct and checked it by exact computation for $p \in \{2, 3, 5, 7\}$. The question at the end is answered by Theorem 9.137.8.

This statement is not in Lean.

*Proof.* We have $\nu(a) = \nu(t_1)$, since $\nu(t_1 - a) > -p - \varepsilon > -p\sqrt2$. The Hasse derivatives follow from $\binom{p+1}j$, as in Example 9.133.10, and the $X$ term contributes only to $f^{[1]}$. With $\lambda_1 = -p$ the weights are $\beta_1 - p$, $\beta_p - p^2$ and $-(p + 1)p$. Since $b > -p^2 - p\varepsilon$, we get $b - p > -p^2 - p - p\varepsilon$. In the coordinate $y$, we have $\operatorname{dist}(y, K_0) = \lambda_1$, so $\Delta_y = -p - \nu(y)$, $\omega_{p+1} = p\nu(y) - p$ and $\omega_p = \nu(a) + p\lambda_1 = -p\sqrt2 - p^2$. Since $\nu(y) > -p - \varepsilon$, $\omega_{p+1} > -p^2 - p\varepsilon - p = \omega_p$. $\square$

**Lemma 9.133.19 (the shift test).** Take the data of Theorem 9.28.23. Let $c_1, d \in K_0$ with $d \ne 0$, and put $\gamma' = \nu(c_1 - d^p)$, which is $\infty$ if $c_1 = d^p$, and $\delta = \nu(d)$.
1. Let $p$ be odd. Then $c_1t_1^{2p} - \wp(dt_1^2) = f(t_1)$ with $f = (c_1 - d^p)X^{2p} + dX^2$. The weights of $f$ at $t_1$ are
$$W_1 = \delta - p\sqrt2 - p, \quad W_2 = \delta - 2p, \quad W_p = \gamma' - p^2\sqrt2 - p^2, \quad W_{2p} = \gamma' - 2p^2,$$
and no other index has $f^{[j]} \ne 0$. So $M(f) = \{1\}$ if and only if $\gamma' - \delta > p(p - 1)(1 + \sqrt2)$.
2. Let $p = 2$. Then $c_1t_1^6 - \wp(dt_1^3) = f(t_1)$ with $f = (c_1 - d^2)X^6 + dX^3$. The weights of $f$ at $t_1$ are
$$W_1 = \delta - 4\sqrt2 - 2, \quad W_3 = \delta - 6, \quad W_4 = \gamma' - 4\sqrt2 - 8, \quad W_6 = \gamma' - 12,$$
and $W_2 \ge \min(\delta - 2\sqrt2, \gamma' - 8\sqrt2) - 4$, with equality unless $\gamma' - \delta = 6\sqrt2$. So $M(f) = \{1\}$ if and only if $\gamma' - \delta > 2 + 4\sqrt2$.
3. The $E$ side. Let $c_2, d \in K_0$ with $d \ne 0$, and put $\gamma' = \nu(c_2 - d^p)$ and $\delta = \nu(d)$. For $p$ odd, $c_2t_2^{2p} - \wp(dt_2^2) = f(t_2)$ with $f = (c_2 - d^p)X^{2p} + dX^2$, and $M(f) = \{1\}$ at $t_2$ if and only if $\gamma' - \delta > -(p - 1)/2$. For $p = 2$, $c_2t_2^6 - \wp(dt_2^3) = f(t_2)$ with $f = (c_2 - d^2)X^6 + dX^3$, and $M(f) = \{1\}$ at $t_2$ if and only if $\gamma' - \delta > -1/2$.

Status: a result of this project, from the referee report on the sep2f research notes, which proves it and checks the criterion by exact computation in $\mathbb{Z}[\sqrt2]$ on 4000 random cases on each side. The converse in part 2 is checked here: the report states it off ties at the index $2$, and the only tie lies above the bound.

This statement is not in Lean.

*Proof.* (1) We have $\wp(dt_1^2) = d^pt_1^{2p} - dt_1^2$, which gives $f$. In base $p$, $2p$ has the digits $0, 2$, so $\binom{2p}j \not\equiv 0$ only for $j \in \{0, p, 2p\}$, with $\binom{2p}p \equiv 2$. So $f^{[1]} = 2dX$, $f^{[2]} = d$, $f^{[p]} = 2(c_1 - d^p)X^p$ and $f^{[2p]} = c_1 - d^p$, and $p \ge 3$ keeps the indices $2$ and $p$ apart. With $\nu(t_1) = -p\sqrt2$ and $\lambda_1 = -p$ this gives the four weights. Now $W_2 - W_1 = p\sqrt2 - p > 0$ and $W_{2p} - W_p = p^2\sqrt2 - p^2 > 0$. So $M(f) = \{1\}$ if and only if $W_1 < W_p$, that is, $\gamma' - \delta > p^2\sqrt2 + p^2 - p\sqrt2 - p = p(p - 1)(1 + \sqrt2)$.

(2) Here $\wp(dt_1^3) = d^2t_1^6 - dt_1^3$. Modulo $2$, $\binom6j \not\equiv 0$ exactly for $j \in \{0, 2, 4, 6\}$, and $\binom3j \equiv 1$ for $j \le 3$. So $f^{[1]} = dX^2$, $f^{[2]} = (c_1 - d^2)X^4 + dX$, $f^{[3]} = d$, $f^{[4]} = (c_1 - d^2)X^2$ and $f^{[6]} = c_1 - d^2$. With $\nu(t_1) = -2\sqrt2$ and $\lambda_1 = -2$ the two terms of $f^{[2]}(t_1)$ have the values $\gamma' - 8\sqrt2$ and $\delta - 2\sqrt2$, which differ unless $\gamma' - \delta = 6\sqrt2$. This gives the weights. Now $W_3 - W_1 = 4\sqrt2 - 4 > 0$, $W_6 - W_4 = 4\sqrt2 - 4 > 0$, and $(\delta - 2\sqrt2 - 4) - W_1 = 2\sqrt2 - 2 > 0$. Also $W_4 > W_1$ if and only if $\gamma' - \delta > 6$, and $\gamma' - 8\sqrt2 - 4 > W_1$ if and only if $\gamma' - \delta > 2 + 4\sqrt2$. Since $2 + 4\sqrt2 > 6$, $M(f) = \{1\}$ if $\gamma' - \delta > 2 + 4\sqrt2$. Conversely, let $\gamma' - \delta \le 2 + 4\sqrt2$. Then $\gamma' - \delta < 6\sqrt2$, so $\gamma' - 8\sqrt2 < \delta - 2\sqrt2$, there is no tie, and $W_2 = \gamma' - 8\sqrt2 - 4 \le W_1$. So $M(f) \ne \{1\}$.

(3) The same Hasse derivatives at $t_2$, with $\nu(t_2) = 0$ and $\delta_{t_2} = 1/2$. For $p$ odd the weights are $W_1 = \delta + 1/2$, $W_2 = \delta + 1$, $W_p = \gamma' + p/2$ and $W_{2p} = \gamma' + p$. So $M(f) = \{1\}$ if and only if $\delta + 1/2 < \gamma' + p/2$. For $p = 2$ they are $W_1 = \delta + 1/2$, $W_3 = \delta + 3/2$, $W_4 = \gamma' + 2$, $W_6 = \gamma' + 3$, and $W_2 = \min(\gamma', \delta) + 1$ unless $\gamma' = \delta$. If $\gamma' - \delta > -1/2$, then $W_2 > W_1$ and $W_4 > W_1$, so $M(f) = \{1\}$. If $\gamma' - \delta \le -1/2$, then $\gamma' < \delta$, $W_2 = \gamma' + 1 \le W_1$, and $M(f) \ne \{1\}$. $\square$

**Corollary 9.133.20 (where (S1) and (S2) hold).** Take the data of Theorem 9.28.23, and let $c_1, c_2 \in K_0$.
1. Let $p$ be odd. If $\nu(c_1) > p^2(1 + \sqrt2)$, then $[c_1t_1^{2p}]_{N_1}$ has (S1). If $\nu(c_2) > -p/2$, then $[c_2t_2^{2p}]_{E_2}$ has (S2).
2. Let $p = 2$. If $\nu(c_1) > 4 + 8\sqrt2$, then $[c_1t_1^6]_{N_1}$ has (S1). If $\nu(c_2) > -1$, then $[c_2t_2^6]_{E_2}$ has (S2).

In each case Theorem 9.133.12, part 1, gives HR for every defect step whose class contains $c_1t_1^{2p} + E$ (resp. $c_1t_1^6 + E$) with $E \in E_2$ arbitrary, or $D + c_2t_2^{2p}$ (resp. $D + c_2t_2^6$) with $D \in N_1$ arbitrary.

Status: a result of this project, from the referee report on the sep2f research notes, which proves it. It uses Lemma 9.133.11, part 1, and Theorem 9.133.12, part 1.

This statement is not in Lean.

*Proof.* Let $p$ be odd and $\nu(c_1) > p^2(1 + \sqrt2)$. Then $\nu(c_1)/p < \nu(c_1) - p(p - 1)(1 + \sqrt2)$, because this inequality is $\nu(c_1)(p - 1)/p > p(p - 1)(1 + \sqrt2)$. The group $\Gamma$ is dense in $\mathbb{R}$, so there is a monomial $d = x^v$ with $v$ strictly between these two numbers. Then $\nu(d^p) = pv > \nu(c_1)$, so $\gamma' = \nu(c_1 - d^p) = \nu(c_1)$, and $\gamma' - \delta = \nu(c_1) - v > p(p - 1)(1 + \sqrt2)$. By Lemma 9.133.19, part 1, $f(t_1) \in [c_1t_1^{2p}]_{N_1}$ has $M(f) = \{1\}$, and Lemma 9.133.11, part 1, gives (S1). For $p = 2$ take $v$ with $\nu(c_1)/2 < v < \nu(c_1) - 2 - 4\sqrt2$, which exists if and only if $\nu(c_1) > 4 + 8\sqrt2$. On the $E$ side take $v$ with $\nu(c_2)/p < v < \nu(c_2) + (p - 1)/2$, which exists if and only if $\nu(c_2) > -p/2$, and for $p = 2$ take $\nu(c_2)/2 < v < \nu(c_2) + 1/2$, which exists if and only if $\nu(c_2) > -1$. Then use Lemma 9.133.19, part 3. $\square$

These ranges contain ramified classes. A class with an element of negative value outside $p\Gamma$ is ramified (Lemma 9.28.1, parts 2 and 3), and then neither Proposition 9.28.29 nor Corollary 9.28.30 applies to it.

**Example 9.133.21 (ramified classes with (S1) or (S2)).** Take the data of Theorem 9.28.23.
1. $p = 3$, $c_1 = x_1^{22}$ and $d = x_1^{-11}x_2^{13}$. Here $c_1$ is not a cube, $\delta = -11 + 13\sqrt2 \approx 7.385$ and $3\delta \approx 22.154 > 22$, so $\gamma' = 22$. Then $\gamma' - \delta \approx 14.615 > 6 + 6\sqrt2 \approx 14.485$. The weights at the indices $1, 2, 3, 6$ are about $0.142$, $1.385$, $0.272$ and $4$, so $M(f) = \{1\}$. The element $f(t_1)$ has the value $22 - 18\sqrt2 \approx -3.456$, which is negative and not in $3\Gamma$. So $[c_1t_1^6]_{N_1}$ is ramified and has (S1).
2. $p = 2$, $c_1 = x_1^{-1}x_2^{12}$ and $d = x_1^4x_2^3$. Here $c_1$ is not a square, $\gamma' = -1 + 12\sqrt2 \approx 15.971$ and $\delta = 4 + 3\sqrt2 \approx 8.243$. The weights at the indices $1, 2, 3, 4, 6$ are about $0.586$, $0.657$, $2.243$, $2.314$ and $3.971$, so $M(f) = \{1\}$. The element $f(t_1)$ has the value $-1$, which is not in $2\Gamma$. So $[c_1t_1^6]_{N_1}$ is ramified and has (S1).
3. More generally, let $p$ be odd, and let $a$ be an integer with $p^2(1 + \sqrt2) < a < 2p^2\sqrt2$ and $p \nmid a$. Then $[x_1^at_1^{2p}]_{N_1}$ is ramified and has (S1). For $p = 3$ the possible $a$ are $22$, $23$ and $25$.
4. The $E$ side. Let $d = x_1^{-3}x_2^2$, so $\delta = -3 + 2\sqrt2 \approx -0.172$. For $(p, c_2) = (3, x_1^{-1})$, $(2, x_1x_2^{-1})$ and $(5, x_1^{-2})$ the class $[c_2t_2^{2p}]_{E_2}$ (resp. $[c_2t_2^6]_{E_2}$ for $p = 2$) is ramified and has (S2).

Status: a result of this project, from the referee report on the sep2f research notes, which checks parts 1, 2 and 4 by exact computation in $\mathbb{Z}[\sqrt2]$ and finds part 3 for $p = 5$ and $p = 7$ by search. The general form of part 3 is proved here.

This statement is not in Lean.

*Proof.* (1) and (2) The weights are those of Lemma 9.133.19, parts 1 and 2. In part 1, the two terms of $f(t_1)$ have the values $22 - 18\sqrt2$ and $\delta - 6\sqrt2 = -11 + 7\sqrt2 \approx -1.101$, so $\nu(f(t_1)) = 22 - 18\sqrt2$, and $22 \notin 3\mathbb{Z}$. In part 2 the values are $\gamma' - 12\sqrt2 = -1$ and $\delta - 6\sqrt2 = 4 - 3\sqrt2$, so $\nu(f(t_1)) = -1 \notin 2\Gamma$. By Lemma 9.28.1, parts 2 and 3, the classes are ramified. Lemma 9.133.11, part 1, gives (S1).

(3) The interval has the length $p^2(\sqrt2 - 1) > 3$, so such $a$ exist. Choose $v$ as in the proof of Corollary 9.133.20, with $a/p < v < a - p(p - 1)(1 + \sqrt2)$. Then $\gamma' = a$, $M(f) = \{1\}$, and the term $(c_1 - d^p)t_1^{2p}$ has the value $a - 2p^2\sqrt2 < 0$, which is not in $p\Gamma$ because $p \nmid a$. The term $dt_1^2$ has the value $v - 2p\sqrt2$, and $v > a/p > a - 2p^2\sqrt2 + 2p\sqrt2$, because the last inequality is $a(p - 1)/p < 2p\sqrt2(p - 1)$, that is, $a < 2p^2\sqrt2$. So $\nu(f(t_1)) = a - 2p^2\sqrt2$, and the class is ramified. For $p = 3$ the interval is about $(21.728, 25.456)$.

(4) For $p = 3$, $\nu(d^3) \approx -0.515 > -1$, so $\gamma' = -1$ and $\gamma' - \delta \approx -0.828 > -1$. For $p = 2$, $\nu(d^2) = -6 + 4\sqrt2 \approx -0.343 > 1 - \sqrt2$, so $\gamma' = 1 - \sqrt2$ and $\gamma' - \delta = 4 - 3\sqrt2 \approx -0.243 > -1/2$. For $p = 5$, $\nu(d^5) \approx -0.858 > -2$, so $\gamma' = -2$ and $\gamma' - \delta \approx -1.828 > -2$. Lemma 9.133.19, part 3, gives $M(f) = \{1\}$. Since $\nu(t_2) = 0$, $\nu(f(t_2)) = \min(\gamma', \delta) = \gamma'$, and $-1 \notin 3\Gamma$, $1 - \sqrt2 \notin 2\Gamma$ and $-2 \notin 5\Gamma$. So the classes are ramified, and Lemma 9.133.11, part 1, gives (S2). $\square$

**Remark 9.133.22 (the open range).** The bare representative $c_1t_1^{2p}$ has $M = \{p\}$ for $p$ odd, and $c_1t_1^6$ has $M = \{2\}$ for $p = 2$ (Lemma 4.2.27 and Lemma 9.133.1). One might expect that such a class has no (S1) when $c_1$ is not a $p$-th power. Example 9.133.21 shows that this is false. The class $[c_1t_1^{2p}]_{N_1}$ (resp. $[c_1t_1^6]_{N_1}$) is a candidate for (O-sep) only if $c_1$ satisfies:

(C1) no $f \in h(K_0)[X]$ with $f(t_1) \in [c_1t_1^{2p}]_{N_1}$ (resp. $[c_1t_1^6]_{N_1}$) has $M(f) = \{1\}$.

By Lemma 9.133.11, (C1) is the failure of (S1). By Lemma 9.133.19 and Corollary 9.133.20, (C1) needs these conditions:
- $\nu(c_1 - d^p) - \nu(d) \le p(p - 1)(1 + \sqrt2)$ for every nonzero $d \in K_0$ if $p$ is odd, and $\nu(c_1 - d^2) - \nu(d) \le 2 + 4\sqrt2$ if $p = 2$;
- in particular $\nu(c_1) \le p^2(1 + \sqrt2)$ if $p$ is odd, and $\nu(c_1) \le 4 + 8\sqrt2$ if $p = 2$.

On the $E$ side, $[c_2t_2^{2p}]_{E_2}$ (resp. $[c_2t_2^6]_{E_2}$) is a candidate only if $\nu(c_2 - d^p) - \nu(d) \le -(p - 1)/2$ for every nonzero $d \in K_0$ (resp. $\le -1/2$), and in particular $\nu(c_2) \le -p/2$ (resp. $\nu(c_2) \le -1$). These conditions are necessary only. Other shifts, by $\wp$ of polynomials with several terms, or by $\wp(dt_1^2)$ with $d \in h(K_0)$ not a monomial, may give a representative with $M = \{1\}$ below these bounds. Whether $c_1t_1^{2p}$ has (S1) for small $\nu(c_1)$ is open. The same question stands for the tie of Example 9.133.18. Section 9.137 answers these questions for odd coefficients and for the tie. For $c_1$ and $c_2$ with $\nu(c_1), \nu(c_2) \notin p\Gamma$ the bounds are sharp, and no shift of any kind gives (S1) or (S2) below them (Theorem 9.137.3), with the one exception $\nu(c_2) = -1$ for $p = 2$. The tie has (S1) (Theorem 9.137.8).

Status: proved here from Lemma 9.133.19, Corollary 9.133.20 and Example 9.133.21. This is the repair of the referee report on the sep2f research notes to the list of candidates. The question at the end is answered in Section 9.137 for odd coefficients and for the tie.

### Part F. Polynomial representatives and separation

**Proposition 9.133.23 (polynomial representatives in one coordinate).** Let $(K_0, t)$ be admissible, and put $N = h(k(x, t)) = h(K_0(t))$. Every $D \in N$ is congruent modulo $\wp(N)$ to $f(t)$ for some $f \in K_0[X]$. In particular, every $D \in N_1$, including rational functions of $t_1$ and elements of the henselization, is congruent to some $f_1(t_1)$, and every $E \in E_2$ is congruent to some $f_2(t_2)$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. It holds on any data of the Setting.

This statement is not in Lean.

*Proof.* Lemma 4.2.29 with $u = D$ and the bound $0$ gives $f \in K_0[X]$ with $\nu(D - f(t)) > 0$. The field $N$ is henselian, contains $K_0$, and has the value group $\Gamma$ and the residue field $k$. So $D - f(t) \in \wp(N)$ by Lemma 9.28.1, part 1. Apply this to $t = t_1$ and to $t = t_2$, which are admissible by the Setting. $\square$

The peeling of Proposition 9.116.12 depends only on the classes $[D - P]_{N_1}$ and $[E + P]_{E_2}$ with $P \in K_0$. The series $R_H(D)$ and the number $\delta_D$ depend only on $[D]_{N_1}$, by Lemma 9.116.33, part 2, and the rule $h_{D - \wp(y)} = h_D - y$. The conditions (S1), (S2) and (MT) concern elements of the classes. So the question of an infinite peeling for separated forms reduces to $D = f_1(t_1)$ and $E = f_2(t_2) + c$ with $f_1, f_2 \in K_0[X]$ and $c \in K_0$. This answers the first half of item 8 of the list "What stays open" of Section 9.116 as a reduction: an infinite joint peeling with $D$ outside $K_0[t_1]$ exists if and only if one exists with $D \in K_0[t_1]$.

**Proposition 9.133.24 (polynomial representatives in two coordinates).** Let $t_2$ be a t-element over $N_1$. Then every class $[g]_{N_2}$ contains $G(t_1, t_2)$ for some $G \in K_0[T_1, T_2]$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The element $t_2$ is a t-coordinate of $N_2$ over $N_1$ (Definition 9.26.2): it is a t-element over $N_1$, $N_2 = h(N_1(t_2))$, and $N_2/N_1$ is immediate. Lemma 9.26.10, part 1, gives Lemma 4.5.8 over $(N_1, N_2, t_2)$: there is $F = \sum_{j=0}^nb_jX^j \in N_1[X]$ with $\nu(g - F(t_2)) > 0$. Put $\mu = \min(0, \min_{0 \le j \le n}j\nu(t_2))$. By Lemma 4.2.29 there are $f_j \in K_0[X]$ with $\nu(b_j - f_j(t_1)) > -\mu$. Then each term $(b_j - f_j(t_1))t_2^j$ has a value greater than $-\mu + j\nu(t_2) \ge 0$. With $G = \sum_jf_j(T_1)T_2^j$ we get $\nu(g - G(t_1, t_2)) > 0$, and $g - G(t_1, t_2) \in \wp(N_2)$ by Lemma 9.28.1, part 1. $\square$

Write $G = \sum_mb_m(T_2)T_1^m$ with $b_m \in K_0[T_2]$. The class is *separated in $(t_1, t_2)$* if some such $G$ has no mixed monomials, up to $\wp(N_2)$.

**Corollary 9.133.25 (an (MT) representative in either variable).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and assume that $[g]_{N_2}$ contains $G(t_1, t_2)$ with $G \in K_0[T_1, T_2]$ such that one of these holds:
- $G$, as a polynomial in $T_1$ with the coefficients $b_m(t_2) \in E_2$, satisfies (MT) at $t_1$;
- $G$, as a polynomial in $T_2$ with coefficients in $N_1$, satisfies (MT) at $t_2$.

Then the step has (a), (b), (c), and (Alt1') for some presentation. In Setting H a single monomial $ct_1^it_2^j$ is always enough (Corollary 9.133.7).

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. Proposition 9.133.2 reads the values $\nu(b_m(t_2))$ of the coefficients in $E_2$ directly.

This statement is not in Lean.

*Proof.* This is Corollary 9.133.4, or its exchanged form, for $F = \sum_mb_m(t_2)X^m \in E_2[X]$, or for the analogous $F \in N_1[X]$ in $t_2$. $\square$

For a presentation $(t'_1, t'_2)$ of $N_2$ we put $N'_1 = h(k(x, t'_1))$, $E'_2 = h(k(x, t'_2))$, and $\mathrm{Gen}(N'_1) = \{u \in N'_1 : N'_1 = h(k(x, u))\}$, and likewise $\mathrm{Gen}(E'_2)$.

**Proposition 9.133.26 (separation and (a)).** Let $\wp(\theta) = g$ be a defect step over $N_2$.
1. If (a) holds, then $g$ has a separated form with (S1) in some presentation: there are a presentation $(t'_1, t'_2)$ and $g' \in [g]_{N_2}$ with $g' \in \mathrm{Gen}(N'_1)$.
2. Conversely, assume that for some presentation $(t'_1, t'_2)$ the class $[g]_{N_2}$ contains $D' + E'$ with $D' \in N'_1$, $E' \in E'_2$, and $[D']_{N'_1}$ meets $\mathrm{Gen}(N'_1)$, or $[E']_{E'_2}$ meets $\mathrm{Gen}(E'_2)$. Then (a) holds.
3. In Setting H, (a) holds if and only if (Alt1') holds for some presentation. (Alt1') is a separated form with $E' = 0$.

Status: a result of this project from the sep2f research notes, checked by the referee report on them, which found it correct. Part 3 uses Proposition 9.116.13, part 5, and Theorem 9.28.27, items 2 and 3.

This statement is not in Lean.

*Proof.* (1) Let $w \in [g]_{N_2} \cap \mathrm{Gen}(N_2)$ with the partner $z$. Take $(t'_1, t'_2) = (w, z)$ and $g' = w$. Then $N'_1 = h(k(x, w))$, and $w \in \mathrm{Gen}(N'_1)$ by definition.

(2) Let $D' - \wp(c) = u$ with $c \in N'_1$ and $N'_1 = h(k(x, u))$. The field $h(k(x, u + E', t'_2))$ contains $E'$, so it contains $u$, then $N'_1$ and $t'_1$, and so $N_2$. Hence $g - \wp(c) \equiv u + E'$ lies in $\mathrm{Gen}(N_2)$ with the partner $t'_2$, and (a) holds. This is Corollary 9.28.28 for an arbitrary presentation. The case of $E'$ is the same.

(3) Proposition 9.116.13, part 5, gives (Alt1') from (a). Theorem 9.28.27, items 2 and 3, gives (a) from (Alt1') in Setting H. $\square$

So a separated form in some presentation follows from (a). It gives (a) only together with (S1) or (S2) in that presentation. A separated form alone is not known to suffice, because of (O-sep). In the fixed presentation $(t_1, t_2)$, a class with an (MT) representative in neither variable leads to the dominant index question at the second level: does $[g]_{N_2}$ contain $F(t_1)$ with $M'(F) = \{1\}$, or $F(t_2)$ with $M(F) = \{1\}$? This is the question of Definition 9.26.17, Theorem 9.26.25 and Question 9.6.11. Proposition 4.5.12, which gives $M = \{1\}$ at the first level, needs a henselian monomial base, and it is not available over $E_2$ or $N_1$. Theorem 9.28.23 shows that the dichotomy of the first and the second kind fails in general.

**Remark 9.133.27 (what each result uses).**
1. Proposition 9.133.2, Corollaries 9.133.4 to 9.133.6, Corollary 9.133.7, part 1, Lemma 9.133.11 and Theorem 9.133.12, part 1, use only the admissible pairs $(K_0, t_1)$ and $(K_0, t_2)$, values in $\Gamma$, Lemma 9.116.27, Theorem 9.28.27, (a) implies (b), Corollary 9.28.28, and Section 4.5 over $h(K_0)$. They need no Setting H, no independence, and nothing from Remark 9.127.25. So they hold on any data of the Setting.
2. Corollary 9.133.7, part 2, and Proposition 9.133.26, part 3, add Setting H, for Theorem 9.28.27, items 2 and 3.
3. Theorem 9.133.12, parts 2 and 3, need Setting H and $t_2$ a t-element over $N_1$, through Proposition 9.28.29.
4. Lemma 9.133.13 and Corollary 9.133.14 need Setting H only: $R_H$, Proposition 9.116.34, Corollary 9.116.35, and Theorem 9.127.6, parts 1 and 2.
5. Theorems 9.133.15 and 9.133.16 need the data of Theorem 9.28.23, or the data of Remark 9.127.25.
6. Propositions 9.133.23 and 9.133.24 need admissibility, Lemma 4.2.29, and for Proposition 9.133.24 Lemma 9.26.10 with $t_2$ a t-element over $N_1$.

Status: a reading of the proofs.

### What stays open

1. (O-sep) on the data of Theorem 9.28.23: a defect step $f_1(t_1) + f_2(t_2) + c$ with neither (S1) nor (S2). Then the peeling is infinite, all shifted classes are ramified (Theorem 9.133.12, part 3), $\max(s_1(D), s_1(E)) \le v^* \le \min(p\delta_D, p\delta_E, 0)$ (Lemma 9.133.13), and $\min(\nu_1, \nu_2) \le v^*$ (Theorem 9.133.16). The candidates are $c_1t_1^{2p}$ for $p$ odd and $c_1t_1^6$ for $p = 2$ only for $c_1$ with (C1) of Remark 9.133.22, which needs $\nu(c_1) \le p^2(1 + \sqrt2)$, resp. $\nu(c_1) \le 4 + 8\sqrt2$, and on the $E$ side only for $\nu(c_2) \le -p/2$, resp. $\nu(c_2) \le -1$. For odd coefficients, with $\nu(c_1), \nu(c_2) \notin p\Gamma$, Theorem 9.137.3 shows that these bounds are sharp, and Theorem 9.137.6 shows that a pair of such candidates below the bounds is never a defect step. The tie $t_1^{p+1} - a^pt_1$ of Example 9.133.18 has (S1) by Theorem 9.137.8, so it is not a candidate. What remains is the case (O-sep-odd) of Section 9.137, with the necessary conditions of Proposition 9.137.12, and the even coefficients.
2. Whether the peeling of $ct_1^{p+1} + E$ stops (item 1 of the list "What stays open" of Section 9.127). HR for this class is known (Corollary 9.133.5 on any data, and Proposition 9.28.44 on the data of Theorem 9.28.23).
3. (O3) Classes with no separated form, and with no representative $F$ with $M'(F) = \{1\}$ in either order (Definition 9.26.17, Theorem 9.26.25, Question 9.6.11, Question 9.116.41). Whether every class has a separated form in some presentation. Also the classes (F-P), (F-u) and (F-0) over an algebraically maximal $N_1$ (item 6 of Section 9.116; Questions 9.75.19, 9.59.26, 9.70.11 and 9.70.12; Example 9.76.5). Theorem 9.116.25 gives (F-P) only over an $N_1$ that is not algebraically maximal.
4. (O4) Data in Setting H outside the list of Remark 9.127.25, and all data outside Setting H.
5. Whether HR in the general form implies (Alt1') for some presentation (item 4 of Section 9.116). Proposition 9.133.26, part 3, gives it only for HR in the form (b).
6. Whether defect steps outside (N1) exist on the data of Theorem 9.28.23 (Remark 9.120.6, part 3). This is not needed for HR.
7. Q-EG for partners or frame coordinates that are not homogeneous: the attainment at $D = 0$ (Question 9.52.23) and the criterion of Corollary 9.68.2 at $D < 0$ (item 4 of Section 9.120).
8. The case $D = \infty$ outside Setting H, and the twisted Theorem 9.28.27 for $q = p^a$ with $a \ge 2$ (item 7 of Section 9.116).
9. Whether an explicit $t_\kappa$, for instance with all $\kappa_i = 1$, has the properties (E).
10. Question 9.28.43: does $\mu_A$ depend on the normalization, and is $\mu_A = s_A$?
11. Whether $(t_1, t_2 - c)$ can be made independent over $h(K_0)$ for every t-element $t_2$ over $N_1$ (the list "What stays open" of Section 9.28). Proposition 9.133.2 and Corollary 9.133.4 avoid this question, but Propositions 9.28.44 to 9.28.47 need it.

### Exercises

1. Let $p = 3$ and $m = 6$. List the $i$ with $1 \le i \le 6$ and $\binom6i \not\equiv 0 \pmod 3$. *Hint:* $6 = 2 \cdot 3$ has the base $3$ digits $2, 0$, so Lemma 9.133.1 gives $i \in \{3, 6\}$.
2. Let $F \in h(K_0)[X]$ satisfy (MT) at $t_1$. Show that $M(F) = \{1\}$. *Hint:* the proof of Lemma 9.133.8, with $\delta_{t_1} = \lambda_1$.
3. Show that Corollary 9.133.5 fails for its representative when $m = p$: the polynomial $cX^p$ has $M = \{p\}$. Why does this not contradict Theorem 9.127.16 for the class $ct_1^p$? *Hint:* $ct_1^p$ is additive, and $ct_1^p \equiv c^{1/p}t_1$ modulo $\wp(N_1)$ when $c$ is a $p$-th power.
4. Let $p$ be odd. Show that $M(c_1X^{2p}) = \{p\}$ at $t_1$ for every nonzero $c_1$. *Hint:* the weights at $p$ and $2p$ differ by $p\Delta_1$.
5. For $p = 2$ in Example 9.133.18, list the three weights. *Hint:* $b - 2$, $-2\sqrt2 - 4$ and $-6$.
6. Check the weights of Example 9.133.21, part 1. *Hint:* $W_1 = \delta - 3\sqrt2 - 3$ and $W_3 = 22 - 9\sqrt2 - 9$.
7. Let $p = 5$. Find the integers $a$ of Example 9.133.21, part 3. *Hint:* $25(1 + \sqrt2) \approx 60.355$ and $50\sqrt2 \approx 70.711$, so $a \in \{61, \dots, 70\}$ with $5 \nmid a$.
8. Show that $h(k(x, u + a)) = h(k(x, u))$ for $a \in h(K_0)$. *Hint:* each side is henselian and contains $h(K_0)$.

### What this section does not prove

1. It does not prove (SEP) on cell 2. So it does not close the case $\tau = 2$ of T5-HR (Theorem 9.99.7), and it does not prove Target T5 or $\mathrm{Res}(p, 4)$ (Conjecture 2.2.2).
2. It does not decide (O-sep). It does not decide whether the classes of Remark 9.133.22 or the tie of Example 9.133.18 have (S1). Section 9.137 decides this for odd coefficients and for the tie.
3. It does not decide whether the peeling of $ct_1^{p+1} + E$ stops.
4. It does not treat classes with no separated form, except through (MT) representatives and monomials.
5. It does not treat cell-2 data outside Setting H, except through the results of Part A and Theorem 9.133.12, part 1, which hold on any data of the Setting.
6. It does not give a step that is not HR.
7. It does not rewrite Section 9.127. It adds one sentence after the list "What stays open" there.
8. It does not formalize any statement in Lean.

### The next step

The first task is the range of Remark 9.133.22. Lemma 9.133.19 shifts by $\wp(dt_1^2)$ with a monomial $d$. The next test shifts by $\wp$ of a polynomial $d_1t_1^2 + d_2t_1^{p+2} + \dots$, and asks for the least $\nu(c_1)$ at which some shift gives $M = \{1\}$. The same test applies to the tie of Example 9.133.18. If no shift works, the class is a real candidate for (O-sep), and the next step is to compute $R_H(c_1t_1^{2p})$ and $\delta_D$ in the way that Section 9.127 computed them for additive classes. The second task is (O3): a criterion for a class to contain a separated form in some presentation.

### Status

- All the numbered results of this section are new in this handbook. Most are results of this project from the sep2f research notes, checked by the referee report on them, which found no gap and nothing false among the results that we use. Lemma 9.133.19, Corollary 9.133.20 and Example 9.133.21 come from the referee report itself. We state only the results that the report lists as safe for the handbook.
- The repairs of the referee report, which we apply: Proposition 9.133.2 assumes $\Gamma \subseteq \nu(M^\times)$, not that $\Gamma$ is the value group of $M$; Lemma 9.133.11 uses Lemma 4.2.32 and Lemma 4.5.1; Lemma 9.133.13, part 3, takes $v^* \le p\min(\delta_D, \delta_E)$ from Proposition 9.116.12, part 3, and Theorem 9.127.6, parts 1 and 2, so it needs Setting H only; the expected candidates $c_1t_1^{2p}$, $c_1t_1^6$ and the same shape on the $E$ side are open only under the conditions of Remark 9.133.22, and Example 9.133.21 gives counterexamples outside them. We cite the numbers of Section 9.127, and Theorem 9.133.15 restates Theorem 9.127.14 with the hypotheses (F1) to (F3) written out.
- We drop one parenthetical remark of the research notes, a use of Corollary 4.2.24 in Corollary 9.133.25, which the report found not needed.
- Relativity. Theorem 9.133.12 is relative to Corollary 9.28.28 and Proposition 9.28.29. Theorems 9.133.15 and 9.133.16 are relative to Lemma 9.28.14, through Lemma 9.127.9. Corollary 9.133.7, part 2, and Proposition 9.133.26, part 3, are relative to Theorem 9.28.27, items 2 and 3.
- Elementary results, with no outside input beyond Lemma 9.116.27 and Section 4.2: Lemma 9.133.1, Proposition 9.133.2, Corollaries 9.133.4 to 9.133.6, Corollary 9.133.7, part 1, Lemma 9.133.8, Examples 9.133.9, 9.133.10 and 9.133.18, Lemma 9.133.19 and Proposition 9.133.23.
- The research notes and the referee report check Lemma 9.133.1, the inequality of Proposition 9.133.2, Lemma 9.133.8, the examples and Lemma 9.133.19 by exact computation in $\mathbb{Z}[\sqrt2]$. No proof depends on these computations.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The monomial test is a Newton polygon argument at a point of $K_0$. Lemma 9.116.27 says that a root of $P$ near $T_0$ is in $M$ when the linear term of the Taylor expansion of $P$ at $T_0$ dominates on the circle of radius $\nu(t - T_0)$. For $P = F - F(s)$, Lemma 9.133.1 shows that a monomial $b_mX^m$ with $m = p^em'$ can feed the Taylor coefficients only at the orders divisible by $p^e$. The weight $\omega_m$ records the best such order, $p^e$, at the limit radius $\delta_s$. So (MT) is a condition on the coefficient values alone. Lucas' theorem on binomial coefficients modulo $p$ is classical. The shift test of Part E is the same computation for a two-term polynomial, after a change of the representative by $\wp(dt_1^2)$. It shows that the dominant index of one representative does not decide (S1). The bounds of Part D combine the peeling criterion of Section 9.127 with the elementary fact that $R_H$ does not see terms of nonnegative value.

Cross-references: Section 2.2 (Conjecture 2.2.2), Section 3.60 (Setting H), Section 4.2 (Definition 4.2.3, Theorem 4.2.5, Lemmas 4.2.26 to 4.2.29 and 4.2.32), Section 4.4 (Proposition 4.4.5), Section 4.5 (Lemmas 4.5.1, 4.5.8 and 4.5.11, Proposition 4.5.12), Section 9.6 (Question 9.6.11), Section 9.26 (Definitions 9.26.2 and 9.26.17, Lemma 9.26.10, Theorem 9.26.25), Section 9.28 (Lemmas 9.28.1, 9.28.2, 9.28.14 and 9.28.22, Theorems 9.28.23, 9.28.27 and 9.28.41, Definition 9.28.26, Corollaries 9.28.28 and 9.28.30, Proposition 9.28.29, Question 9.28.43, Propositions 9.28.44 and 9.28.47, Example 9.28.46, Remark 9.28.48), Section 9.52 (Question 9.52.23), Section 9.59 (Question 9.59.26), Section 9.60 (Corollary 9.60.6), Section 9.68 (Corollary 9.68.2), Section 9.70 (Questions 9.70.11 and 9.70.12), Section 9.75 (Question 9.75.19), Section 9.76 (Example 9.76.5), Section 9.99 (Theorem 9.99.7), Section 9.116 (Propositions 9.116.12, 9.116.13 and 9.116.34, Theorem 9.116.25, Lemmas 9.116.27, 9.116.33 and 9.116.47, Corollaries 9.116.28 and 9.116.35, Definition 9.116.32, Question 9.116.41), Section 9.120 (Remark 9.120.6), Section 9.127 (Lemmas 9.127.1, 9.127.2, 9.127.8, 9.127.9 and 9.127.11, Theorem 9.127.6, Corollary 9.127.12, Theorems 9.127.14 to 9.127.16, Proposition 9.127.19, Remark 9.127.25).
