---
title: "The field of Theorem 9.58.7 has a rational Krasner tower"
nodes: []
sources: [Kap42, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The field of Theorem 9.58.7 has a rational Krasner tower

Section 9.58 builds an explicit bi-closed Krasner limit field (Theorem 9.58.7). If this field lies in (O), then it lies in (O1-K) for both orders of its generators and in (O1-bi), so M for it is an instance of CP2' and of (N2-K). Section 9.58 leaves open whether M holds for it. This section proves that it does, for every $m \ge 2$. The field has a rational Krasner tower in the sense of Definition 9.96.1, and Theorem 9.96.14 applies.

The proof is short, because Theorem 9.58.7 already gives the approximants and their distances. The approximant $b_n = S_{n,0}(r_n)$ is a polynomial over $K_0$ in a root $r_n$ of $R_n(X) - t_2$, so it lies in the rational function field $K_0(r_n)$. The new input is the uniqueness condition (R2). We get it from the roots of the additive polynomial $D_n$: they are farther apart than $r_n$ is from $K_0$, so each conjugate $r_n + w$ has the same distances to $K_0$ as $r_n$. Then Kaplansky's lemma, in the form of Lemma 9.5.44, makes all these conjugates conjugate over the henselization, as in the proof of Lemma 9.5.45, part 1.

We prove these things.

- The roots of $R_n(X) - t_2$ are spread out, and $R_n(X) - t_2$ is irreducible over the henselization of $K_0(t_2)$, of degree exactly $p^{n-1}$ (Lemma 9.97.1).
- The elements $u'_n$ of Theorem 9.58.7, part 3, give a rational Krasner tower, and M($F$) holds (Theorem 9.97.2).

This section does not decide whether the field lies in (O). The data are bi-closed, and a field of (O) with bi-closed data may satisfy M (Corollaries 9.46.3 and 9.46.4).

### Setting

We use the construction of Part D of Section 9.58 and its notation, for any $m \ge 2$. So $H = k((t^\Gamma))$, $z \in \{x_1, x_1^{-1}\}$ with $\zeta = \nu(z) > 0$, $A(X) = X^p - zX$, and $\mu \le \zeta$ is real. We use the elements $s_n$ with $s_0 = g_0$, the monomials $c_n \in K_0$, the composites $A^{(k)}$, the polynomials $S_{n,j}$, the multipliers $m_n$ with the conditions (M1) to (M3), the polynomials $D_n$ and $R_n$, the set $W_n$ of the roots of $D_n$, the numbers $\omega_n$ and $\beta_n$, and $\epsilon_n = t_2 - a_n$. We put $\mu_n = \mu/p^n$, as in Theorem 9.5.48. Let $F = k(x, t_1, t_2)$ be the field of Theorem 9.58.7, with $t_1 = u = g_0$ and $t_2 = \lim a_n$, and let $r_n$ be the roots of Theorem 9.58.7, part 1.

The base field. Put $U' = K_0(t_2) = k(x, t_2)$, as in Theorem 9.58.7. In this section $U'$ plays the part of the field $U$ of Section 9.96. The letter $U$ of Section 9.58 denotes the field $k(x, u) = K_0(t_1)$, and we do not use it.

The big field. As in Part D of Section 9.58, $\mathbb{M}$ is the completion $C$ of the algebraic closure of $N(k(x, g_0))$ in an algebraic closure of $H$. It is algebraically closed (proof of Corollary 9.5.49, part 1), and it contains $F^h$. We take $\Omega = \mathbb{M}$ in Definition 9.96.1, with $\bar\nu = \nu$, and we take henselizations inside $\mathbb{M}$. So $h(U')$ is the henselization of $U'$ inside $\mathbb{M}$.

Two facts from Section 9.58 and Section 9.5 are used often. By Step 2 of the proof of Theorem 9.58.7, $\nu(r_n - s_n) = \nu(\epsilon_n) - (n - 1)\zeta > \zeta/(p - 1)$. By Theorem 9.5.48, part 2, $\nu(s_n - d) < \mu_n$ for each $d \in K_0$, and the approximation type of $s_n$ over $K_0$ is transcendental.

### Part A. The spread of the roots

**Lemma 9.97.1 (the roots of $R_n(X) - t_2$).** Let $n \ge 1$.

1. $D_n = X^{p^{n-1}} + \sum_{i < n-1}b_iX^{p^i}$ with $b_i \in K_0$ and $\nu(b_i) \ge \zeta$ for each $i$.
2. Each $w \in W_n$ with $w \ne 0$ has $\nu(w) > \mu_n$.
3. $\nu(r_n - c) = \nu(s_n - c) < \mu_n$ for each $c \in K_0$. The approximation type of $r_n$ over $K_0$ is transcendental.
4. $R_n(X) - t_2$ is irreducible over $h(U')$. Its roots are the elements $r_n + w$, $w \in W_n$, and they are the conjugates of $r_n$ over $h(U')$. So $[K_0(r_n) : U'] = p^{n-1}$, and $\nu|_{U'}$ has exactly one extension to $K_0(r_n)$.

Status: a result of this project, checked by the referee report on it, with its repair R7 in the citations of parts 3 and 4. The report cites a fact (d) of Section 3.45 for the henselizations in part 4. The correct sources are fact (a) of Section 3.45 and Lemma 3.52.1, part 1, as in the proof of Lemma 9.5.45, part 1, and we use them. It rests on Step 2 of the proof of Theorem 9.58.7, Theorem 9.5.48, part 2, Lemma 9.5.44, Lemma 9.96.4 and condition (M2).

Lean: not yet formalized. A Lean plan exists: part 1 is the core `additive_coeff_bound`, and part 2 is the core `root_value_bound`. Parts 3 and 4 are not planned.

*Proof.* 1. We show by induction on $k \ge 1$ that $A^{(k)} = X^{p^k} + \sum_{i < k}a_{k,i}X^{p^i}$ with $\nu(a_{k,i}) \ge \zeta$. For $k = 1$ this is $A = X^p - zX$. Let it hold for $k$. Then $A^{(k+1)} = (A^{(k)})^p - zA^{(k)}$. In characteristic $p$, $(A^{(k)})^p = X^{p^{k+1}} + \sum_{i < k}a_{k,i}^pX^{p^{i+1}}$, with $\nu(a_{k,i}^p) \ge p\zeta \ge \zeta$. The coefficients of $zA^{(k)}$ are $z$ and the $za_{k,i}$, of values $\zeta$ and at least $2\zeta$. So the claim holds for $k + 1$. Now $D_n = \sum_{j=1}^nm_{j-1}A^{(n-j)}$, and the term $j = 1$ is $A^{(n-1)}$, since $m_0 = 1$. For $j \ge 2$ the term $m_{j-1}A^{(n-j)}$ has degree $p^{n-j} < p^{n-1}$. Its coefficients have values at least $\nu(m_{j-1})$, because the coefficients of $A^{(n-j)}$ have values at least $0$, and $\nu(m_{j-1}) > (j - 1)\zeta \ge \zeta$ by (M2). This gives the claim. All coefficients lie in $K_0$, because $z$ and the $m_j$ do.

2. For $n = 1$, $D_1 = X$ and there is nothing to prove. Let $n \ge 2$, put $q = p^{n-1}$, and let $w \ne 0$ with $\nu(w) \le \mu_n$. Let $i < n - 1$. We show $(q - p^i)\nu(w) < \zeta$. If $\nu(w) \le 0$, the left side is at most $0$. If $\nu(w) > 0$, then $(q - p^i)\nu(w) < q\mu_n \le q\zeta/p^n = \zeta/p$, since $\mu \le \zeta$. So $\nu(w^q) = q\nu(w) < p^i\nu(w) + \zeta \le \nu(b_iw^{p^i})$ for each $i$, by part 1. Hence $\nu(D_n(w)) = q\nu(w)$, which is finite. So $D_n(w) \ne 0$ and $w \notin W_n$.

3. We have $\mu_n \le \zeta/p^n < \zeta/(p - 1)$, since $\zeta > 0$ and $p^n > p - 1$. Let $c \in K_0$. Then $\nu(s_n - c) < \mu_n < \zeta/(p - 1) < \nu(r_n - s_n)$, by the two facts recalled in the Setting. So $\nu(r_n - c) = \nu(s_n - c)$. Lemma 9.5.44, with $L = \mathbb{M}$, $E = K_0$, $s = s_n$ and $s' = r_n$, shows that the approximation type of $r_n$ over $K_0$ is transcendental.

4. Since $R_n(X + Y) = R_n(X) + D_n(Y)$, we have $R_n(r_n + w) = t_2 + D_n(w)$. So the roots of $R_n(X) - t_2$ in $\mathbb{M}$ are the $r_n + w$ with $w \in W_n$. By Step 1 of the proof of Theorem 9.58.7, $D_n$ is separable of degree $p^{n-1}$, so $W_n$ has $p^{n-1}$ elements, and $R_n(X) - t_2$ has $p^{n-1}$ distinct roots. The element $t_2 = R_n(r_n)$ is transcendental over $K_0$, so $r_n$ is transcendental over $K_0$, and $U' \subseteq K_0(r_n) = U'(r_n)$.

Fix $w \in W_n$, and put $r' = r_n + w$. For $c \in K_0$ we have $\nu(r_n - c) < \mu_n < \nu(w)$ if $w \ne 0$, by parts 2 and 3. So $\nu(r' - c) = \nu(r_n - c)$ for each $c \in K_0$. Lemma 9.5.44, with $L = \mathbb{M}$, $E = K_0$, $s = r_n$ and $s' = r'$, gives an isomorphism $\tau \colon K_0(r_n) \to K_0(r')$ over $K_0$ that respects the valuations, with $\tau(r_n) = r'$. Then $\tau(t_2) = R_n(r') = t_2$, so $\tau$ is the identity on $U'$. The field $\mathbb{M}$ is algebraically closed, so it is henselian. We view $\mathbb{M}$ as an extension of $K_0(r_n)$ through $\tau$. By fact (a) of Section 3.45 there is an embedding $T \colon h(K_0(r_n)) \to \mathbb{M}$ that extends $\tau$ and respects the valuations. The field $h(K_0(r_n))$ is henselian and contains $U'$, so $h(U') \subseteq h(K_0(r_n))$ by Lemma 3.52.1, part 1. The restriction of $T$ to $h(U')$ and the inclusion are two embeddings of $h(U')$ into $\mathbb{M}$ over $U'$ that respect the valuations. By the uniqueness in fact (a) they are equal. So $T$ fixes $h(U')$, and $T(r_n) = r'$ is a root of the minimal polynomial of $r_n$ over $h(U')$.

This holds for each of the $p^{n-1}$ elements $w \in W_n$. So the minimal polynomial of $r_n$ over $h(U')$ has degree at least $p^{n-1}$. It divides the monic polynomial $R_n(X) - t_2$ of degree $p^{n-1}$, so it is equal to it. Hence $R_n(X) - t_2$ is irreducible over $h(U')$, and also over $U' \subseteq h(U')$, and $[K_0(r_n) : U'] = [U'(r_n) : U'] = p^{n-1}$. Finally, Lemma 9.96.4, applied to the pair $(r_n, r_n)$ in place of $(z_n, b_n)$, shows that $\nu|_{U'}$ has exactly one extension to $U'(r_n) = K_0(r_n)$. Its hypotheses (R0) and (R1) hold: $r_n \in F^h$ by Theorem 9.58.7, part 1, $r_n$ is transcendental over $K_0$, and $U' \subseteq K_0(r_n) = U'(r_n)$. $\square$

Part 4 sharpens Theorem 9.58.7, part 1, where $r_n$ has degree at most $p^{n-1}$ over $K_0(t_2)$. The degree is exactly $p^{n-1}$. The proof uses no Krasner bound. As in Lemma 9.5.45, the conjugates have the same distances to $K_0$, and the uniqueness of henselizations does the rest.

### Part B. The tower and property M

**Theorem 9.97.2 (the field of Theorem 9.58.7 has an RKT).** Let $F$ be the field of Theorem 9.58.7, for any $m \ge 2$, with $t_1 = u = g_0$ and $t_2 = \lim a_n$. For $n \ge 1$ put $b_n = u'_n = S_{n,0}(r_n)$ and $V_n = U'(b_n)$.

1. $F$ satisfies Setting (H) of Section 9.96 with $U = U'$.
2. There are $z_n \in F^h$ such that $(z_n, b_n)_{n \ge 1}$ is a rational Krasner tower for $t_1$ over $U'$. Its number $\kappa_n$ is $\beta_n$, and $V_n \subseteq K_0(r_n)$.
3. M($F$) holds, and SD($G/F$) holds for every $G \in \operatorname{Ext}(F)$. So $F$ is not a counterexample to CP2' or to (N2-K).

Status: a result of this project, checked by the referee report on it, with its repair R5. The report rejected the claim of the source that $F$ does not lie in (O), and we do not make it. It rests on Theorem 9.58.7, parts 1 to 4, Corollary 9.5.49, part 1, Lemma 9.1.2, Remark 9.96.2, Lemma 9.97.1, condition (M3) and Theorem 9.96.14.

Lean: not yet formalized. A Lean plan exists: it is an instance of the RKT hypotheses of the assembly for Theorem 9.96.14, with the inputs from Sections 9.5 and 9.58 as named hypotheses.

*Proof.* 1. By Corollary 9.5.49, part 1, $x, t_1, t_2$ are data of T5-R, and $m \ge 2$. So Setting (H) holds with $K_0 = k(x)$, by Lemma 9.1.2, parts 1 to 3. By Theorem 9.58.7, part 4, $t_1$ is transcendental over $L_{t_2}$, so it is transcendental over $U' \subseteq L_{t_2}$, and $F = U'(t_1)$.

2. Fix $n \ge 1$. The element $r_n$ lies in $F^h$ (Theorem 9.58.7, part 1), it is transcendental over $K_0$, and $U' \subseteq K_0(r_n)$, because $t_2 = R_n(r_n)$. The polynomial $S_{n,0}$ lies in $K_0[X]$, so $b_n \in K_0(r_n)$. By Lemma 9.97.1, part 4, $\nu|_{U'}$ has exactly one extension to $K_0(r_n)$. By Remark 9.96.2, with $r = r_n$ and $b = b_n$, there is $z_n \in F^h$, transcendental over $K_0$, with $V_n = U'(b_n) = K_0(z_n)$, and $\nu|_{U'}$ has exactly one extension to $V_n$. This gives (R0), (R1) and (R2).

Now we compute $\kappa_n$. Let $\sigma$ be a $U'$-embedding of $V_n$ into $\mathbb{M}$. It extends to a $U'$-embedding $\sigma'$ of $K_0(r_n) = U'(r_n)$, because $\mathbb{M}$ is algebraically closed. Then $\sigma'(r_n)$ is a root of $R_n(X) - t_2$, so $\sigma'(r_n) = r_n + w$ with $w \in W_n$, and
$$\sigma(b_n) = S_{n,0}(r_n + w) = S_{n,0}(r_n) + A^{(n)}(w) = b_n + A^{(n)}(w),$$
by the formula $S_{n,j}(X + Y) = S_{n,j}(X) + A^{(n-j)}(Y)$ of Section 9.58. Conversely, by Lemma 9.97.1, part 4, each $w \in W_n$ gives a $U'$-embedding of $K_0(r_n)$ with $r_n \mapsto r_n + w$, and its restriction to $V_n$ sends $b_n$ to $b_n + A^{(n)}(w)$. The embedding $\sigma$ is the inclusion if and only if $\sigma(b_n) = b_n$. So the values $\nu(b_n - \sigma(b_n))$ for $\sigma \ne \mathrm{id}$ are exactly the values $\nu(A^{(n)}(w))$ for the $w \in W_n$ with $A^{(n)}(w) \ne 0$. Hence $\kappa_n = \beta_n$, and both are $-\infty$ exactly when $V_n = U'$.

(R3). By Theorem 9.58.7, part 2, with $j = 0$ and $s_0 = g_0 = t_1$, we have $\nu(t_1 - b_n) = \nu(\epsilon_n) + \zeta$. By (M3), $\nu(\epsilon_n) = \nu(m_ns_{n+1}) > \beta_n - \zeta$. So $\nu(t_1 - b_n) > \beta_n = \kappa_n$.

(R4). $\nu(t_1 - b_n) = \nu(\epsilon_n) + \zeta \to \infty$, since $\nu(\epsilon_n) \to \infty$.

3. By parts 1 and 2, Theorem 9.96.14 applies, and it gives M($F$) and SD($G/F$). If $F$ lies in (O), then it lies in (O1-K) for both orders of the generators and in (O1-bi), by Theorem 9.58.7, part 6. So M($F$) is consistent with CP2' and with (N2-K) at $F$. If $F$ does not lie in (O), then $F$ is not a field of (O1-K) or of (O1-bi), and there is nothing to check. $\square$

Theorem 9.97.2 does not decide whether $F$ lies in (O). By Theorem 9.58.7, part 6, $F$ lies in (O) if and only if it lies in cell 4 and has no datum of Theorem 9.4.6, and Question 9.11.21 leaves this open for this field. Property M does not decide it. The data are bi-closed (Theorem 9.58.7, part 2). Corollary 9.46.3 says that M on (O) forces bi-closed data, so it does not exclude this field from (O). Corollary 9.46.4, part 2, needs data that are not bi-closed, and part 3 needs a field that lies in exactly one of $\operatorname{cl}(t_1)$ and $\operatorname{cl}(t_2)$. Neither applies. This is different from $F_{ex}$, where Corollary 9.71.11, part 3, turns M into "not in (O)" (Corollary 9.96.22, part 2).

In the swapped order of the generators, $t_2$ is Krasner approximable over $L_{t_1}$ (Proposition 9.16.24, part 3). We do not know whether $t_2$ has an RKT over $K_0(t_1)$. Theorem 9.97.2 does not need it, because property M does not depend on the order of the generators.

**Remark 9.97.3 (which other fields have an RKT).**

1. Fields built from towers of the steps of Lemma 9.5.45, as in Theorem 9.92.9. Whether they have an RKT is open. The proof of Theorem 9.97.2 is the model. It needs an approximant that is a polynomial over $K_0$ in a root of an equation "additive polynomial plus constant" over $U$, whose nonzero roots are farther apart than the distance of the root to $K_0$, as in Lemma 9.97.1, part 2. Then Lemma 9.5.44 gives (R2), and Lüroth's theorem gives (R1).
2. A field of $\mathcal K_i$ with no RKT. Whether one exists is open. An RKT needs each field $V_n$ to be rational over $K_0$. By Theorem 9.96.19 a field $V_n$ of positive genus over $K_0$ does not exclude a relative tower, with $V_n$ rational over another subfield $K_n \subseteq U$ with M($K_n$). So the obstruction from the genus is weaker than it looks.

Status: a remark of this project, checked by the referee report on it, which marks both items as open.

Lean: not yet formalized. A Lean plan exists: not planned.

### What stays open

1. Whether the field of Theorem 9.58.7 lies in cell 4, and whether it has a datum of Theorem 9.4.6. So whether it lies in (O) stays open (Question 9.11.21 and item 2 of What stays open of Section 9.58).
2. Whether $t_2$ has an RKT over $K_0(t_1)$ in the swapped order.
3. The two items of Remark 9.97.3.

### Exercises

1. For $n = 2$, show that $W_2 = \{0\} \cup \{w : w^{p-1} = z - m_1\}$, that $\nu(w) = \zeta/(p - 1)$ for $w \ne 0$, and check Lemma 9.97.1, part 2, directly. *Hint:* use the example after the proof of Theorem 9.58.7, and $\mu_2 \le \zeta/p^2 < \zeta/(p - 1)$.
2. For $n = 2$, compute the conjugates of $b_2$ over $U'$, and show that $\kappa_2 = \nu(m_1) + \zeta + \zeta/(p - 1)$. *Hint:* $A^{(2)}(w) = A(-m_1w)$ for $w \in W_2$, and the example after the proof of Theorem 9.58.7 computes $\beta_2$.
3. Show that $b_1 \in U'$, so that $V_1 = U'$ and $\kappa_1 = -\infty$. *Hint:* $R_1(X) = X$, so $r_1 = t_2$ and $b_1 = A(t_2) + c_1$.
4. In the proof of Lemma 9.97.1, part 4, explain why the case $w = 0$ needs no argument, and why Lemma 9.5.44 is applied twice. *Hint:* the first application gives the transcendental type of $r_n$, which the second one needs as its hypothesis.
5. Show that $V_n \ne K_0(r_n)$ is possible only if $A^{(n)}$ has a nonzero root in $W_n$. *Hint:* $[K_0(r_n) : V_n]$ is the number of $w \in W_n$ with $A^{(n)}(w) = 0$, by Lemma 9.97.1, part 4.

### What this section does not prove

1. It does not prove that the field of Theorem 9.58.7 lies in (O), and it does not prove that it lies outside (O).
2. It does not prove CP2' or (N2-K). It proves only that this field is not a counterexample to them.
3. It does not prove that the fields of Remark 9.97.3 have an RKT.
4. It does not formalize any statement in Lean.

### The next step

The next test of route (A) of Remark 9.96.25 is the class of fields built from towers of the steps of Lemma 9.5.45 (Remark 9.97.3, item 1). The model is Lemma 9.97.1: one needs the roots of the additive part to be farther apart than the distance of the generator to $K_0$. A separate test is the question of (O) for the field of Theorem 9.58.7, which is now a question on cell 4 and on the datum of Theorem 9.4.6 only.

### Status

- Lemma 9.97.1, Theorem 9.97.2 and Remark 9.97.3 are results of this project, checked by the referee report on them.
- Changed from the report: its repair R5 is applied, so the section makes no claim that the field lies outside (O). Its repair R7 is applied to the citations of Lemma 9.97.1, parts 3 and 4, with one correction: the report cites a fact (d) of Section 3.45, and the correct sources are fact (a) of Section 3.45 and Lemma 3.52.1, part 1. The application of Lemma 9.96.4 in Lemma 9.97.1, part 4, and the discussion after the proof of Theorem 9.97.2 are written for this section.
- Relativity: the section rests on Theorem 9.58.7 and on Theorems 9.5.48 and 9.96.14. No outside resolution theorem is used.
- Lean: not yet formalized. A Lean plan exists: the cores `additive_coeff_bound` and `root_value_bound` serve Lemma 9.97.1, parts 1 and 2, and Theorem 9.97.2 is an instance of the RKT hypotheses of the assembly for Theorem 9.96.14.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. The roots of the additive polynomial $D_n$ are farther apart than the generator $r_n$ is from $K_0$, so the conjugates of $r_n$ cannot be told apart from $K_0$. Kaplansky's lemma then makes them conjugate over the henselization, and this is the uniqueness condition of a rational Krasner tower.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the valued isomorphism of elements with the same distances, through Lemma 9.5.44, in Lemma 9.97.1, parts 3 and 4.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15 (the extensions of a valuation to a normal extension are conjugate), through Lemma 9.96.4, in Lemma 9.97.1, part 4.

Cross-references: Section 3.45 (fact (a)), Section 3.52 (Lemma 3.52.1), Section 9.1 (Lemma 9.1.2), Section 9.4 (Theorem 9.4.6), Section 9.5 (Lemmas 9.5.44 and 9.5.45, Theorem 9.5.48, Corollary 9.5.49), Section 9.11 (Question 9.11.21), Section 9.16 (Proposition 9.16.24), Section 9.46 (Corollaries 9.46.3 and 9.46.4), Section 9.58 (Part D, Theorem 9.58.7), Section 9.69 (Definition 9.69.1), Section 9.71 (Corollary 9.71.11), Section 9.92 (Theorem 9.92.9), Section 9.96 (Definition 9.96.1, Remark 9.96.2, Lemma 9.96.4, Theorems 9.96.14 and 9.96.19, Corollary 9.96.22, Remark 9.96.25).
