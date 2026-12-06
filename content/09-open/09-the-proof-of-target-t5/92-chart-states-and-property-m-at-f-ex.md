---
title: "Chart states and Property M at F_ex"
nodes: []
sources: [Kap42, KK09, Cut15, Mat, CP19, CJS20, Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Chart states and Property M at $F_{ex}$

Section 9.90 reduced M($F_{ex}$) to a question about one ring. Theorem 9.90.19 gives M($F_{ex}$) if every problem of $F_{ex}$ has a state $R_V$ of the field $V_n$ with two properties: (i) $R_V$ is integral over a local ring of $U$, in the sense of the condition (QF) of Definition 9.90.8; (ii) the parameters of $R_V$ that matter come from $F_{ex}$ up to units. Question 9.90.20 asks whether such states exist. This section answers it for $m = 2$. The answer is yes, and so M($F_{ex}$) holds.

The results are these.

1. Each field $V_n$, $n \ge 2$, has explicit states, the chart states, built from a pseudo Cauchy sequence in $K_0$ with the limit $r_n$ (Lemma 9.92.1). All their parameters lie in $K_0$.
2. Over a chart state, the element $t_2$ becomes, after a translation and a scaling in $K_0$, a monic polynomial of degree $N = [V_n : U]$ in the chart coordinate (Lemma 9.92.2). This gives (QF) (Proposition 9.92.3).
3. M($F_{ex}$) holds, and SD($G_n/F_{ex}$) holds for every $n \ge 2$ (Theorem 9.92.5). The solving state of $F_{ex}$ is explicit (Corollary 9.92.6). So $F_{ex}$ is not in (O), $(E, t_2)$ is a datum of Theorem 9.4.6, and Question 9.90.20 has a positive answer (Corollary 9.92.7).
4. The defect of $V_n/U$ shows up as a finite ring map that is totally ramified and not monomial (Remark 9.92.8). The construction works for every step of the shape of Lemma 9.5.45, with a weaker hypothesis (Theorem 9.92.9).
5. In the monogenic states of Section 9.90, the parameter $b'$ satisfies (H1c) under a divisibility condition, and in general (H1c) for $b'$ is a statement about the primes of $R_V$ over one prime of $S$ (Proposition 9.92.10). Example 9.92.11 runs the construction at the smallest choice of Example 9.84.12.

The idea is simple. The proof of Theorem 9.85.14 takes the state $R_V$ of $V_n$ from M($V_n$), with no control over it. Here we choose $R_V$ by hand. The field $V_n = K_0(r_n)$ is a step of transcendental type over $K_0$ (Theorem 9.71.9, part 2), and the proof of Theorem 3.58.7 gives explicit states for such a step, in the form of Corollary 3.58.15. The base is $K_0$, and not $U$. The reason is that $V_n$ is algebraic over $U$. By Lemma 3.58.4, part 3, no element of $V_n$ is a limit of a pCs in $U$ of transcendental type, since such a limit is transcendental over $U$. So there is no chart over $U$. Over $K_0$ there is one, and all its parameters lie in $K_0 \subseteq F_{ex}$. This removes (H1c) at once. The additive equation $t_2 = R_n(0) + D_n(r_n)$ then gives (QF), and Theorem 9.90.7 gives (H1b).

The result is stated for $m = 2$. Corollary 9.96.22 proves M($F_{ex}$) for every $m \ge 2$, and Remark 9.96.23 shows that the proof of this section works for every $m \ge 2$. The result is about the fields $F_{ex}$ only. It does not decide T5-R, T5-HR or the emptiness of (O). For these statements $F_{ex}$ was the sharpest known test, and it now passes. This is evidence, not a proof.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the valued function fields of Definition 3.45.1, the states of Definition 3.45.2 with the rules (U), (C) and (D), and the property M of Definition 3.45.3. We use the Setting of Section 9.90 and its notation, with $m = 2$: $K_0 = k(x_1, x_2)$, $U = K_0(t_2)$, $F = F_{ex} = U(t_1)$, the level $n \ge 2$, $V = V_n = K_0(r_n)$, $b = b_n$, $N = Q_n/q_1 = [V : U]$, $W = W_n$, the fine pairs, $\omega$, $T$, the residue map $\rho$, the numbers $E_i$, the element $f_\omega$, the canonical representatives $H_y$, the lift $L(y) = H_y(t_1)$ and the set $\Lambda$ of Section 9.90. Problems, the set $\Sigma'$, the polynomials of $\mathcal{P}$, the elements $s_V$ and $c_{P,i}$, and the numbers $\lambda$ and $\gamma_0$ are as in Steps 1 to 3 of the proof of Theorem 9.85.14, as the Setting of Section 9.90 recalls them.

The additive polynomial. By Step 8 of the proof of Theorem 9.71.8, $t_2 = R_n(r_n)$ and $R_n(X) = R_n(0) + D_n(X)$ with $R_n(0) \in K_0$. The polynomial $D_n \in K_0[Y]$ is additive and monic of degree $N$, its roots form the group $W$, and its linear coefficient $e_n$ is not $0$ (proof of Theorem 9.71.9, part 2). We write
$$D_n(Y) = \sum_{d = 1}^{N}b_dY^d = \prod_{w \in W}(Y - w), \qquad b_N = 1, \quad b_1 = e_n \ne 0.$$
The coefficients $b_d$ lie in $K_0$. They have nothing to do with the element $b = b_n$. Put $\mu_n = \zeta/Q_n$ (Setting 9.71.6, (e)). By Theorem 9.71.9, part 1, each $w \in W \setminus \{0\}$ has $\nu(w) > \mu_n$. By the proof of Theorem 9.71.9, part 2, $\nu(r_n - d) < \mu_n$ for each $d \in K_0$.

Index sets. A pCs in $K_0$ is written $(c_\iota)_{\iota \in I}$, with the distances $\gamma_\iota$ as in Section 3.58. We write $I$ for the index set, because the letter $\Lambda$ has another meaning here.

### Part A. Chart states of $V_n$

This part builds the states and proves (QF) for them. The construction is Corollary 3.58.15 with $E = K_0$ and $t = r_n$. The only new point is the choice of the finite set $\Sigma_K$ on $K_0$, which makes the coefficients of the additive equation integral.

**Lemma 9.92.1 (chart states of $V_n$).** Let $n \ge 2$. Let $(A_V, D_A)$ be a state of $V$, and let $\Sigma_V \subseteq V^\times$ be finite. Then there are:

- a pCs $(c_\iota)_{\iota \in I}$ in $K_0$ of transcendental type with the limit $r_n$, and an index $\iota_0 \in I$;
- for any indices $\iota_0 \le \iota < \iota'$, the elements $c = c_{\iota'}$ and $\mu = c_{\iota'} - c_\iota$ of $K_0$, and $\xi = (r_n - c)/\mu$;
- for any finite set $\Sigma_K \subseteq K_0^\times$, chosen after $c$ and $\mu$, a state $(R_K, D_K)$ of $K_0$ with maximal ideal $\mathfrak{m}_K$ and a regular system of parameters $(y_1, y_2)$ that contains $D_K$,

with these properties.

1. $\nu(\mu) = \gamma_\iota < \mu_n$. The element $\xi$ has a positive value, it is transcendental over $K_0$, and $V = K_0(\xi)$.
2. The ring $R_V = R_K[\xi]_{(\mathfrak{m}_K, \xi)}$ with $D_V = D_K$ is a state of $V$, later than $(A_V, D_A)$. It has dimension $3$, the residue field $k$ and the regular system of parameters $(y_1, y_2, \xi)$.
3. Each $s \in \Sigma_V$ is $s = s_Kv_s$, where $s_K$ is a monomial of $(R_K, D_K)$ and $v_s \in R_V^\times$. So each element of $\Sigma_V$ is a monomial of $(R_V, D_V)$, and $\Sigma_V$ is totally ordered by divisibility in $R_V$.
4. Each element of $\Sigma_K$ is a monomial of $(R_K, D_K)$, and $\Sigma_K \cup \{1\}$ is totally ordered by divisibility in $R_K$.

The order of the choices is: first $(A_V, D_A)$ and $\Sigma_V$; then the finite set $Z \subseteq K_0[X]$ of the polynomials that Step 5 of the proof of Theorem 3.58.7 builds from them, the pCs and $\iota_0$; then $\iota$, $\iota'$, $c$ and $\mu$; then $\Sigma_K$; and last $(R_K, D_K)$. We call $(R_V, D_V)$ a chart state of $V$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repairs R1 (the chart form, Corollary 3.58.15, with the order of the choices) and R8 (M($K_0$) comes from Theorem 3.48.7 for $m = 2$). It rests on Theorem 9.71.9, parts 1 and 2, and the proof of part 2; Lemma 9.5.44; Lemma 3.58.4, part 2; Lemma 3.58.6; Corollary 3.58.15; Lemma 3.45.17; Theorem 3.48.7; Remark 9.85.16; and [Mat, Theorem 15.6]. Theorem 3.47.2, part 3, in case V, also gives M($K_0$), with no outside input, and for every $m \ge 2$ (Remark 9.96.23).

This statement is not in Lean. The chart form that it uses, Corollary 3.58.15, is in Lean in part (see its Lean line). The pCs with the limit $r_n$ and the field $V$ are not in Lean.

*Proof.* The field $V = K_0(r_n)$ is finitely generated over $k$, and the valuation $\nu$ on it has the value group in $\mathbb{R}$, so $(V, \nu)$ is a valued function field over $k$ of rank one (Remark 9.85.16). The set $\nu(r_n - K_0)$ lies below $\mu_n$, by the Setting. The element $r_n$ has a transcendental approximation type over $K_0$, by Lemma 9.5.44, as in the proof of Theorem 9.71.9, part 2. By Lemma 3.58.4, part 2, there is a pCs $(c_\iota)$ in $K_0$ with the limit $r_n$, and it is of transcendental type. For each $\iota$ we have $\gamma_\iota = \nu(r_n - c_\iota) \in \nu(r_n - K_0)$, so $\gamma_\iota < \mu_n$.

The field $K_0 = k(x_1, x_2)$ has transcendence degree $2$ over $k$, so M($K_0$) holds by Theorem 3.48.7. It also holds by Theorem 3.47.2, part 3, in case V, with the base $k(x_1)$ and $y = x_2$, as in Remark 3.58.10, and this source needs no outside input (Remark 9.96.23). So the hypotheses of Corollary 3.58.15 hold with $V$ in place of $F$, $E = K_0$ and $t = r_n$. Let $Z$ be the set of the polynomials of Step 5 of the proof of Theorem 3.58.7 for the state $(A_V, D_A)$ and the set $\Sigma_V$, and let $\iota_0$ be the index of Lemma 3.58.6 for $Z$. Let $\iota_0 \le \iota < \iota'$, and put $c = c_{\iota'}$ and $\mu = c_{\iota'} - c_\iota$. Then $\nu(\mu) = \gamma_\iota$. Let $\Sigma_K$ be given, and apply Corollary 3.58.15 with $\Sigma^* = \Sigma_K \cup \{1\}$ and with any state $(A_1, D_1)$ of $K_0$. It gives the state $(R_K, D_K)$.

Part 1 is Lemma 3.58.6, parts 1 to 3, together with $\gamma_\iota < \mu_n$. Part 4 is part 1 of Corollary 3.58.15, since $\Sigma^* = \Sigma_K \cup \{1\}$. Part 3 is part 4 of Corollary 3.58.15 for $(A_0, D_0) = (A_V, D_A)$ and $\Sigma = \Sigma_V$, and that part also says that $(R_V, D_V)$ is later than $(A_V, D_A)$. Part 2 of Corollary 3.58.15 says that $(R_V, D_V)$ is a state of $V$ of dimension $\dim R_K + 1$ with the regular system of parameters $(y_1, y_2, \xi)$.

It remains to compute $\dim R_K$ and the residue field. The ring $R_K$ is dominated by $\nu$, so its residue field lies in the residue field of $\nu$, which is $k$. So $\kappa(R_K) = k$. The ring $R_K$ is essentially of finite type over $k$ with fraction field $K_0$, so the dimension formula [Mat, Theorem 15.6] gives $\dim R_K = \operatorname{trdeg}_kK_0 - \operatorname{trdeg}_k\kappa(R_K) = 2$. So $\dim R_V = 3$. The residue field of $R_V$ is $\kappa(R_K)[\xi]/(\xi) = k$. $\square$

Part 2 says that $(R_V, D_V)$ can serve as the state of Step 3 of the proof of Theorem 9.85.14, once $\Sigma_V$ is the set of that step. Section 9.87 says, after Definition 9.87.13, that any state of $V_n$ with the listed properties may serve there. Its parameters $D_V = D_K$ lie in $K_0$. The coordinate $\xi$ is a regular parameter of $R_V$, but it is not in $D_V$.

The next lemma writes $t_2$ in the chart coordinate.

**Lemma 9.92.2 (the element $\eta$).** In the situation of Lemma 9.92.1, put $\alpha = R_n(0) + D_n(c) \in K_0$ and
$$\eta = \frac{t_2 - \alpha}{\mu^N}.$$
Then
$$\eta = \prod_{w \in W}\Big(\xi - \frac{w}{\mu}\Big) = \xi^N + \sum_{d = 1}^{N - 1}a_d\xi^d, \qquad a_d = b_d\mu^{d - N} \in K_0.$$
Each nonzero $a_d$ has a positive value, and $a_1 = e_n\mu^{1 - N} \ne 0$. Also $U = K_0(\eta)$, and $\eta$ is transcendental over $K_0$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct. It rests on Step 8 of the proof of Theorem 9.71.8, Theorem 9.71.9, part 1, and Lemma 9.92.1.

Lean: only the algebraic core, `Singularity.T5ChartState.exists_chartRelation` (tamnd/singularity-lean#1200). For a valuation $\nu$ on a field $K$, an element $\mu \ne 0$ and a finite family of roots $w$ with $\nu(w) > \nu(\mu)$, it proves that $P = \prod_w(X - w)$ gives $P(\mu X) = \mu^N Q$ with $N$ the number of roots and $Q$ monic of degree $N$, where each coefficient of $Q$ has value $\ge 0$ and each coefficient of degree $d < N$ has a positive value. `Singularity.T5ChartState.valuation_coeff_prod_X_sub_C`, `Singularity.T5ChartState.prod_X_sub_C_comp_C_mul_X` and `Singularity.T5ChartState.eval_mul_eq` are the steps. The link with $t_2$, $\alpha$, $R_n$ and $D_n$, the claim $a_1 \ne 0$, the claim $U = K_0(\eta)$ and the claim that $\eta$ is transcendental over $K_0$ are not in Lean.

*Proof.* The polynomial $D_n$ is additive, and $r_n = c + \mu\xi$. So
$$t_2 - \alpha = R_n(r_n) - R_n(0) - D_n(c) = D_n(r_n) - D_n(c) = D_n(\mu\xi) = \prod_{w \in W}(\mu\xi - w) = \mu^N\prod_{w \in W}\Big(\xi - \frac{w}{\mu}\Big).$$
Also $D_n(\mu\xi) = \sum_db_d\mu^d\xi^d$. Dividing by $\mu^N$ gives the two forms of $\eta$, with $a_d = b_d\mu^{d - N}$. For $d < N$, the coefficient $a_d$ is, up to a sign, the elementary symmetric function of degree $N - d$ of the elements $w/\mu$, $w \in W$. The term $w = 0$ contributes the root $0$, so $a_d$ is a sum of products of $N - d \ge 1$ factors $w/\mu$ with $w \ne 0$. Each such factor has the value $\nu(w) - \gamma_\iota > \mu_n - \gamma_\iota > 0$, by Theorem 9.71.9, part 1, and Lemma 9.92.1, part 1. So each nonzero $a_d$ has a positive value. The coefficient $a_1 = b_1\mu^{1 - N} = e_n\mu^{1 - N}$ is not $0$.

The elements $\alpha$ and $\mu$ lie in $K_0$, so $K_0(\eta) = K_0(t_2) = U$. The element $t_2$ is transcendental over $K_0$, so $\eta$ is too. $\square$

The degree of $\eta$ in $\xi$ is $N = [V : U]$, and $\eta$ is congruent to $\xi^N$ modulo the coefficients $a_d$, which have positive values. This is the source of (QF). We now choose $\Sigma_K$ so that the $a_d$ lie in $\mathfrak{m}_K$.

**Proposition 9.92.3 ((QF) for chart states).** In the situation of Lemma 9.92.1, let $\pi \in K_0$ with $\chi_{n-1} \le \nu(\pi) < \nu(t_1 - b)$, and let the numbers $E_i$ be those of Lemma 9.87.12 for this $\pi$. Let $\Sigma_K$ contain $1$, the nonzero $a_d$ for $1 \le d < N$ and the nonzero $E_i$. Put $C_\eta = R_K[\eta] \subseteq U$, and let $C'_\eta$ be the integral closure of $C_\eta$ in $V$.

1. Each $a_d$ lies in $\mathfrak{m}_K$, and each $E_i$ lies in $R_K$.
2. $R_K[\xi]$ is a free $C_\eta$-module with the basis $1, \xi, \dots, \xi^{N-1}$. It is a unique factorization domain, and $R_K[\xi] = C'_\eta$.
3. $R_V = (C'_\eta)_{\mathfrak n}$ with $\mathfrak n = (\mathfrak{m}_K, \xi)R_K[\xi]$, and $R_V/(y_1, y_2, \eta)R_V \cong k[\xi]/(\xi^N)$.
4. $(R_V, \pi)$ is a fine pair, and it satisfies (QF) with the ring $A = (C_\eta)_{\mathfrak n \cap C_\eta}$. The elements $y_1, y_2, \eta$ of $U$ form a system of parameters of $R_V$. They do not form a regular system of parameters, since the colength of $(y_1, y_2, \eta)R_V$ is $N \ge 2$.
5. Write $R_K = B_{\mathfrak q}$ with a finitely generated $k$-algebra $B$ and a prime $\mathfrak q$ of $B$. Then $B[\eta] \subseteq R_V \cap U$, and $B[\eta]$ is a finitely generated $k$-algebra with fraction field $U$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct. It rests on Lemmas 9.92.1 and 9.92.2, Lemma 9.87.12, the remark after Definition 9.87.13, the rules (C) and (U) of Definition 3.45.2, Proposition 9.86.9, part 1, and [Mat, Theorem 20.3].

Lean: only the algebraic core of parts 2 and 3 (tamnd/singularity-lean#1200). For a commutative ring $A$, a monic polynomial $f$ over $A$ of degree $N > 0$ and an element $t$ transcendental over $A$, `Singularity.T5ChartState.existsUnique_sum_pow_mul_aeval` proves that each element of $A[t]$ is $\sum_{i < N}t^iq_i(f(t))$ for exactly one family of polynomials $q_i$ over $A$. So $A[t]$ is free over $A[f(t)]$ with the basis $1, t, \dots, t^{N-1}$. The steps are `Singularity.T5ChartState.basisSum`, `Singularity.T5ChartState.exists_basisSum_eq` and `Singularity.T5ChartState.eq_zero_of_basisSum_eq_zero`. With $A = R_K$, $t = \xi$ and $f(\xi) = \eta$, this is the first claim of part 2, if the coefficients $a_d$ lie in $R_K$ (part 1). `Singularity.T5ChartState.map_eq_X_pow` proves that a monic polynomial $Q$ of degree $N$ whose coefficients of degree $d < N$ lie in an ideal $I$ is $X^N$ modulo $I$. This is the step of part 3 that gives the fibre $k[\xi]/(\xi^N)$. Part 1, the other claims of parts 2 and 3 (the unique factorization, the integral closure and the localization), and parts 4 and 5 are not in Lean.

*Proof.* 1. By Lemma 9.92.1, part 4, each element of $\Sigma_K$ is comparable with $1$ for divisibility in $R_K$. Each nonzero $a_d$ has a positive value (Lemma 9.92.2), so $a_d \in R_K$ by rule (C), and $a_d \in \mathfrak{m}_K$, since $R_K$ is dominated by $\nu$. The $E_i$ lie in $K_0(\pi) = K_0$ (Lemma 9.87.12), and each has $\nu(E_i) \ge 0$, because $\nu(\pi) \ge \chi_{n-1}$ (the remark after Definition 9.87.13). So each nonzero $E_i$ lies in $R_K$ by rule (C).

2. Put $g(X) = X^N + \sum_{d < N}a_dX^d \in R_K[X]$, so $\eta = g(\xi)$ by Lemma 9.92.2. The polynomial $g(X) - \eta \in C_\eta[X]$ is monic of degree $N$, and $\xi$ is a root. Let $h \in R_K[X]$. Division by $g(X) - \eta$ in $C_\eta[X]$ writes $h(\xi)$ as a $C_\eta$-combination of $1, \xi, \dots, \xi^{N-1}$. So these elements generate $R_K[\xi]$ over $C_\eta$. They are linearly independent over $U = \operatorname{Frac}(C_\eta)$, since $[V : U] = N$ (Proposition 9.86.9, part 1) and $V = U(\xi)$. So $R_K[\xi]$ is free over $C_\eta$ with this basis. In particular it is integral over $C_\eta$. The ring $R_K$ is a regular local ring, so it is a unique factorization domain [Mat, Theorem 20.3]. The element $\xi$ is transcendental over $K_0$, so $R_K[\xi]$ is a polynomial ring over $R_K$, and it is a unique factorization domain by Gauss's lemma. So it is normal. It has the fraction field $K_0(\xi) = V$, and it is integral over $C_\eta$. So it is the integral closure of $C_\eta$ in $V$.

3. The first claim is the definition of $R_V$ and part 2. For the second, $R_K[\xi]/(\mathfrak{m}_K, \eta) = k[\xi]/(\bar g(\xi))$, where $\bar g$ is the image of $g$ in $k[X]$. Part 1 gives $\bar g = X^N$. Here $\mathfrak{m}_K = (y_1, y_2)R_K$. The ring $k[\xi]/(\xi^N)$ is local with the maximal ideal $(\xi)$, so the localization at $\mathfrak n$ does not change it.

4. The ring $R_V$ is a regular local ring of $V$, essentially of finite type over $k$, with the residue field $k$, and dominated by $\nu$ (Lemma 9.92.1, part 2). The element $\pi$ lies in $K_0^\times \subseteq U^\times$ and is in the window. The $E_i$ lie in $R_K \subseteq R_V$ by part 1. So $(R_V, \pi)$ is a fine pair. The ring $A$ is a localization of the finitely generated algebra $B[\eta]$ of part 5, so it is a local ring of $U$: a local domain with fraction field $K_0(\eta) = U$ (Lemma 9.92.2), essentially of finite type over $k$. It contains the $E_i$, and $A \subseteq R_V$. Its maximal ideal contains $y_1$, $y_2$ and $\eta$, so $\mathfrak{m}_AR_V \supseteq (y_1, y_2, \eta)R_V$, which is $\mathfrak{m}_{R_V}$-primary by part 3. So (QF) holds. The ring $R_V$ has dimension $3$, so $(y_1, y_2, \eta)$ is a system of parameters. The length of $R_V/(y_1, y_2, \eta)R_V = k[\xi]/(\xi^N)$ is $N$, and $N \ge q_2 \ge 2$, so the ideal is not the maximal ideal.

5. We have $B \subseteq R_K \subseteq R_V$ and $\eta \in R_K[\xi] \subseteq R_V$, so $B[\eta] \subseteq R_V \cap U$. Its fraction field contains $K_0$ and $\eta$, so it is $U$. $\square$

So a chart state is integral over a local ring of $U$, and the extension of local rings $A \to R_V$ is finite and totally ramified: the closed fibre is $k[\xi]/(\xi^N)$, with one point and the length $[V : U]$. This is how the defect of $V/U$ appears (Remark 9.92.8).

**Remark 9.92.4 (consistency and robustness).**

1. Consistency with Proposition 9.87.20. That proposition says that $\mathfrak{m}_{R_V}$ is never generated by elements of $U$. Here the hypotheses of Proposition 9.87.20 hold by Proposition 9.92.3, part 5. If $a_1$ were a unit of $R_K$, then $\eta = \xi(a_1 + a_2\xi + \dots + \xi^{N-1})$ would be $\xi$ times a unit of $R_V$, and $\mathfrak{m}_{R_V} = (y_1, y_2, \xi) = (y_1, y_2, \eta)$ would be generated by elements of $U$. So Proposition 9.87.20 forces $a_1 \in \mathfrak{m}_K$. Proposition 9.92.3, part 1, gives this directly, since $\nu(a_1) > 0$. The two results agree.
2. Robustness. The proof of Proposition 9.92.3 uses Theorem 9.71.9, part 1, only to make every $a_d$ integral, which gives finiteness and freeness. Without it, (QF) still follows by another route. Put $M' = \min_d(\nu(b_d) + d\gamma_\iota)$, choose $\varpi \in K_0$ with $\nu(\varpi) = M'$ (the value group of $K_0$ is $\Gamma$, and $M' \in \Gamma$), and put $\eta'' = (t_2 - \alpha)/\varpi$. Then $\eta'' = \sum_{d \ge 1}(b_d\mu^d/\varpi)\xi^d$. Add the coefficients $b_d\mu^d/\varpi$ to $\Sigma_K$. Their values are at least $0$, with the value $0$ for some $d$. By rule (C) they lie in $R_K$, and by rule (U) the one of value $0$ is a unit of $R_K$. So $\eta''$ is a polynomial in $\xi$ over $R_K$ with no constant term and a nonzero image in $k[\xi]$, and $R_V$ is quasi-finite over the local ring of $U$ at the center of $\nu$ on $R_K[\eta'']$. Corollary 9.90.9 then applies after Zariski's Main Theorem. This paragraph is not used below.

Status: a remark of this project from the q65 research notes, checked by the referee report on them. We use its repair R2: the coefficients $b_d\mu^d/\varpi$ must be added to $\Sigma_K$. Item 1 rests on Proposition 9.87.20 and Proposition 9.92.3. Item 2 is a sketch and is not load-bearing.

This statement is not in Lean.

### Part B. Property M at $F_{ex}$

We now put the chart states into Step 3 of the proof of Theorem 9.85.14. The level $n$ is chosen after the problem, as in Proposition 9.87.14, so the proof uses a level for each problem, and it does not need the degree reduction of Section 9.89.

**Theorem 9.92.5 (M($F_{ex}$) for $m = 2$).** Let $m = 2$, and let $F_{ex}$ be the field of Setting 9.71.6 for an admissible choice. Then every problem of $F_{ex}$ is solved by a fine special state $(T, D_V)$ of some level $n \ge 2$, with $(R_V, D_V)$ a chart state, that satisfies (H1b) and (H1c). So M($F_{ex}$) holds, and SD($G_n/F_{ex}$) holds for every $n \ge 2$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R1 (the chart form and the remark after Definition 9.87.13) and its check that the level is chosen after the problem. It rests on Theorem 9.85.14 (Steps 1 to 4 of its proof), Lemma 9.85.12, Proposition 9.87.14, Lemma 9.92.1, Proposition 9.92.3, Theorem 9.90.7, Proposition 9.87.21, Corollary 9.87.23, Proposition 9.86.8, part 3, (T6) and Proposition 9.86.6, part 2. For every $m \ge 2$, M($F_{ex}$) is Corollary 9.96.22, part 1, and the proof of this theorem works for every $m \ge 2$ by Remark 9.96.23.

This statement is not in Lean.

*Proof.* Let $(A_0, D_0, \Sigma)$ be a problem of $F_{ex}$. Steps 1 and 2 of the proof of Theorem 9.85.14, with $B = U$ and $t = t_1$, give the set $\Sigma'$, the set $\mathcal{P}$ and the numbers $\lambda$ and $\gamma_0$. By (T4), $\nu(t_1 - b_n) \to \infty$. Choose $n \ge 2$ with $\nu(t_1 - b_n) > \max(\gamma_0, \lambda)$. As in the proof of Proposition 9.87.14, choose $\gamma \in \Gamma$ with $\max(\lambda, \chi_{n-1}) \le \gamma < \nu(t_1 - b_n)$, and put $\pi = t^\gamma \in K_0$. Let $\Sigma_V$ be the set of the elements $s_V$ for $s \in \Sigma'$, the elements $c_{P,i}$ for this $\pi$, and the nonzero $E_i$. Let $(A_V, D_A)$ be any state of $V$. It exists by (T6).

Apply Lemma 9.92.1 to $(A_V, D_A)$ and $\Sigma_V$. It gives $c$, $\mu$ and $\xi$. Let $\Sigma_K$ be the set of Proposition 9.92.3, and let $(R_K, D_K)$ and the chart state $(R_V, D_V)$ be as in Lemma 9.92.1. By Lemma 9.92.1, part 3, $\Sigma_V$ is monomial and totally ordered by divisibility in $R_V$. So $(R_V, D_V)$ is a state as in Step 3 of the proof of Theorem 9.85.14. Each $c_{P,i}$ has a value at least $0$ (Step 2 of that proof), and each $E_i$ has a value at least $0$ (the remark after Definition 9.87.13). They are comparable with $1 = s_V$ for $s = 1$. So they lie in $R_V$ by rule (C). Lemma 9.85.12 and Step 4 of the proof of Theorem 9.85.14 then give the special state $(T, D_V)$ with $T = R_V[\omega]_{(\mathfrak m, \omega)}$, and it solves the problem. It is fine, since $\pi \in K_0$, $\nu(\pi) \ge \chi_{n-1}$ and the $E_i$ lie in $R_V$ (Definition 9.87.13). Also $A_0 \subseteq T$.

(H1b). By Proposition 9.92.3, $(R_V, \pi)$ is a fine pair, and $R_V = (C'_\eta)_{\mathfrak n}$ for the subring $C_\eta \subseteq U$, which contains all $E_i$. So Theorem 9.90.7 applies: $\rho(T \cap F) = R_V$, and $T$ is isolated.

(H1c). Each $d \in D_V = D_K$ lies in $K_0^\times \subseteq F$. So $d \in T^\times \cdot F$. The ring $T$ is isolated, and $d$ is a regular parameter of $T$. By Proposition 9.87.21, $dT$ is the only height one prime of $T$ over $dT \cap (T \cap F)$.

So every problem of $F_{ex}$ is solved by a fine special state of some level $n \ge 2$ with (H1b) and (H1c). Corollary 9.87.23 gives M($F_{ex}$) and SD($G_n/F_{ex}$) for every $n \ge 2$. $\square$

The theorem also follows from Theorem 9.90.19. Its hypotheses on $R_V$ hold by Lemma 9.92.1, part 3, and by Proposition 9.92.3, parts 1 and 5. Its condition (i) is Proposition 9.92.3, part 4. Its condition (ii) holds because $D_V = D_K \subseteq U^\times \subseteq \Lambda$, and by Proposition 9.90.17, part 1. So Question 9.90.20 has a positive answer.

The level $n$ depends on the problem. This does not conflict with Theorem 9.89.2, which says that the degree reduction over the states of all $G \in \operatorname{Ext}(F_{ex})$ fails for every $d_0$, or with Theorem 9.85.21. Those results bound the level in terms of the degree of the problem. The proof above does not.

The proof gives the solving state of $F_{ex}$ in closed form.

**Corollary 9.92.6 (the descended state).** In the proof of Theorem 9.92.5, put $S = T \cap F$. Then $S$ is a regular local ring of $F_{ex}$ of dimension $4$, essentially of finite type over $k$, with the regular system of parameters
$$\Big(y_1,\ y_2,\ L(\xi) = \frac{L(r_n) - c}{\mu},\ f_\omega\Big).$$
The pair $(S, D_K)$ is a state of $F_{ex}$ that solves the problem, and $A_0 \subseteq S$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct. It rests on Theorem 9.87.18 and its last clause, Proposition 9.87.4, Theorem 9.87.5, Lemma 9.87.15, Proposition 9.90.6 and Step 4 of the proof of Theorem 9.85.14. For every $m \ge 2$ the same holds with $\dim S = m + 2$, see Remark 9.96.23.

This statement is not in Lean.

*Proof.* The ring $T$ is isolated (Theorem 9.92.5). By Proposition 9.87.4 and Theorem 9.87.5, $S$ is a regular local ring of $F$, essentially of finite type over $k$, and $T$ is essentially étale over $S$. By the last clause of Theorem 9.87.18, $f_\omega \in \mathfrak{m}_S \setminus \mathfrak{m}_S^2$, and $\rho$ induces an isomorphism $S/f_\omega S \cong R_V$. So $\dim S = \dim R_V + 1 = 4$.

The elements $y_1$ and $y_2$ lie in $K_0 \cap T \subseteq S$, and $\rho(y_i) = y_i$ (Lemma 9.87.15). The element $\xi$ lies in $C'_\eta$, so $L(\xi) \in C'_\eta[\omega] \subseteq T$ by Proposition 9.90.6 and Lemma 9.87.15. It lies in $F$, since $L(\xi) = H_\xi(t_1)$ with $H_\xi \in U[X]$. So $L(\xi) \in S$, and $\rho(L(\xi)) = \xi$ (Lemma 9.87.15). The map $L$ is $U$-linear with $L(1) = 1$, so $L(\xi) = (L(r_n) - c)/\mu$. The images of $y_1$, $y_2$ and $L(\xi)$ in $S/f_\omega S \cong R_V$ are $y_1$, $y_2$ and $\xi$, a regular system of parameters of $R_V$. So $(y_1, y_2, L(\xi), f_\omega)$ generates $\mathfrak{m}_S$, and it is a regular system of parameters, since $\dim S = 4$.

The set $D_K$ is a part of this system. So $(S, D_K)$ is a state of $F$. Let $s \in \Sigma'$. By Theorem 9.92.5, $s = u\prod_{d \in D_K}d^{a_d}$ with $u \in T^\times$ and integers $a_d$. Then $u \in F$, so $u$ and $u^{-1}$ lie in $T \cap F = S$, and $u \in S^\times$. So $s$ is a monomial of $(S, D_K)$. If $s'/s \in T$ for $s, s' \in \Sigma'$, then $s'/s \in T \cap F = S$. So $\Sigma'$ is totally ordered by divisibility in $S$. The ring $A_0$ lies in $T \cap F = S$. The elements of $D_0$ lie in $\Sigma'$. So $(S, D_K)$ is later than $(A_0, D_0)$ and solves the problem. $\square$

The parameters $y_1$ and $y_2$ lie in $K_0$, the parameter $f_\omega$ is the divisor of Proposition 9.87.16, and $L(\xi)$ is a lift of the chart coordinate. We do not know a closed formula for $L(r_n)$ (What stays open, item 4).

**Corollary 9.92.7 (consequences at $F_{ex}$).** Let $m = 2$, and let $F_{ex}$ be as in Theorem 9.92.5.

1. SD($G_n/F_{ex}$) holds for every $n \ge 2$, and Question 9.85.25 has a positive answer at $F_{ex}$.
2. $F_{ex}$ does not lie in (O) or in (O1-K), and $(E, t_2)$ is a datum of Theorem 9.4.6.
3. $F_{ex}$ is an M-gap field.
4. M($G_n$) holds for every $n \ge 1$.
5. Question 9.90.20 has a positive answer, and the conclusion of Theorem 9.90.19 holds with no hypothesis.
6. The instance of (TERM)$_{(\mathrm O),\tau=1}$ of Definition 9.74.1, part 2, at $F_{ex}$ holds.
7. The Type I and Type II alternatives of Proposition 9.86.20 do not arise at $F_{ex}$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R9 (the list of places that change). It rests on Theorem 9.92.5, Remark 9.85.26, item 2, Corollary 9.71.11, parts 2 and 3, Corollary 9.77.6, part 5, Corollary 9.79.15, Corollary 9.79.5, part 3, Theorem 9.90.19 and Proposition 9.86.20. Parts 1 to 4, 6 and 7 hold for every $m \ge 2$, see Corollary 9.96.22, part 3, and part 5 holds for every $m \ge 2$ relative to Sections 9.87 and 9.90 at a general $m$, see Corollary 9.96.22, part 4.

This statement is not in Lean.

*Proof.* 1. The first claim is Theorem 9.92.5. By Remark 9.85.26, item 2, a positive answer to Question 9.85.25 at $F_{ex}$ is equivalent to M($F_{ex}$).

2. Corollary 9.71.11, part 3, says that $F_{ex}$ lies in (O), or in (O1-K), exactly when M($F_{ex}$) fails. Part 2 of that corollary says that $(E, t_2)$ is a datum exactly when M($F_{ex}$) holds.

3. This is Corollary 9.77.6, part 5.

4. This is Corollary 9.79.15, since $G_n = F(r_n)$ (T7).

5. This is the paragraph after Theorem 9.92.5.

6. This is Corollary 9.79.5, part 3.

7. Proposition 9.86.20, parts 2 and 3, assume that M($F_{ex}$) fails. By part 1 of that proposition, $F_{ex}$ is not a counterexample to Question 9.85.25. $\square$

Part 7 makes Propositions 9.89.5 and 9.89.7, Lemma 9.89.6 and Remarks 9.89.11 and 9.89.12 vacuous at $F_{ex}$, where they assume that M($F_{ex}$) fails. They stay true. The degree reduction DR$_F(d_0)$ of Definition 9.89.4 is a different statement, and Question 9.89.14 stays open.

### Part C. The shape of the defect

The extension $V/U$ is immediate and of degree $N$, so it has the defect $N$ (Theorem 9.71.9, part 2). The chart state shows where the defect goes in the rings.

**Remark 9.92.8 (the ring map is ramified and not monomial).** In the situation of Proposition 9.92.3, the element $\eta \in U$ is not a monomial of $(R_V, \{y_1, y_2, \xi\})$, and the map $A \to R_V$ is finite, with the closed fibre $k[\xi]/(\xi^N)$ of length $N = [V : U]$. So the defect $N$ of $V/U$ shows up as total ramification of a finite map between regular local rings of $V$ and of a local ring of $U$, and not as a monomial map.

Status: a remark of this project from the q65 research notes, checked by the referee report on them. We use its repair R3: the proof that $\eta$ is not a monomial uses unique factorization, because monomials may have negative exponents. The comparison with [Cut15] below is a heuristic. We recall the content of [Cut15] from its abstract, and we did not read the paper.

This statement is not in Lean.

*Proof.* The ring $R_V$ is a regular local ring, so it is a unique factorization domain [Mat, Theorem 20.3], and its regular parameters $y_1$, $y_2$ and $\xi$ are pairwise non-associated prime elements. Suppose that $\eta = vy_1^{e_1}y_2^{e_2}\xi^{e_3}$ with $v \in R_V^\times$ and $e_i \in \mathbb{Z}$. Since $\eta \in R_V$, the exponents are the multiplicities of these primes in $\eta$, so $e_i \ge 0$. Modulo $\mathfrak{m}_KR_V$, the element $\eta$ maps to $\xi^N \ne 0$ in $k[\xi]_{(\xi)}$. So $y_1$ and $y_2$ do not divide $\eta$, and $e_1 = e_2 = 0$. Next, $\eta = \xi h$ with $h = a_1 + a_2\xi + \dots + \xi^{N-1}$. Modulo $\xi$, $h$ maps to $a_1 \ne 0$ in $R_V/\xi R_V \cong R_K$. So $\xi$ does not divide $h$, and $e_3 = 1$. Then $h = v$ is a unit of $R_V$. Modulo $\mathfrak{m}_KR_V$ this gives $\xi^N = \bar v\xi$ in $k[\xi]_{(\xi)}$, with $\bar v$ a unit. So $\xi^{N-1}$ is a unit, which is false, since $N \ge 2$. The claims on $A \to R_V$ are Proposition 9.92.3, parts 2 to 4. $\square$

A comparison, as a heuristic only. [Cut15] gives counterexamples to local monomialization in positive characteristic: extensions of valued function fields for which no choice of regular local rings makes the ring map monomial. The ring map $A \to R_V$ above is not monomial either, and it comes from a defect extension. We do not claim that [Cut15] treats this extension. For property M the lack of a monomial form does no harm: Theorem 9.90.7 needs only that $R_V$ is a localization of an integral closure.

The construction of Part A uses only the shape of the step $U \subseteq V$. The next theorem states it in that generality.

**Theorem 9.92.9 (a far generator gives (QF)).** Let $(V, \nu)$ be a valued function field over $k$ of rank one, and let $K \subseteq U \subseteq V$ be subfields that contain $k$, with M($K$). Let $V = K(s)$, where $s$ has a transcendental approximation type over $K$. Let $A = X^q + a_{e-1}X^{p^{e-1}} + \dots + a_0X \in K[X]$ be a monic additive polynomial with $q = p^e \ge p$ and $a_0 \ne 0$, let $c' \in K$, and let $U = K(u)$ with $u = A(s) + c'$. Assume that
$$\nu(w) > \nu(s - d) \qquad \text{for all } d \in K \text{ and all roots } w \ne 0 \text{ of } A.$$
Let $(A_V, D_A)$ be a state of $V$ and let $\Sigma_V \subseteq V^\times$ be finite. Then there are a state $(R_K, D_K)$ of $K$, an element $\xi \in V$ with $V = K(\xi)$ and $\nu(\xi) > 0$, and $\eta \in U$ with $U = K(\eta)$, such that:

1. $R_V = R_K[\xi]_{(\mathfrak{m}_K, \xi)}$ with $D_V = D_K \subseteq K$ is a state of $V$, later than $(A_V, D_A)$, in which $\Sigma_V$ is monomial and totally ordered by divisibility;
2. $C'_\eta = R_K[\xi]$ is the integral closure of $C_\eta = R_K[\eta]$ in $V$, and it is free over $C_\eta$ of rank $q$;
3. $R_V$ is a localization of $C'_\eta$, and the closed fibre of $(C_\eta)_{\mathfrak n \cap C_\eta} \to R_V$ is $\kappa(R_K)[\xi]/(\xi^q)$, where $\mathfrak n = (\mathfrak{m}_K, \xi)$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct after its repairs. We use its repair R4: the hypothesis on the roots is weaker than the isoclinic hypothesis of Lemma 9.5.45, and the closed fibre is over $\kappa(R_K)$. It rests on Corollary 3.58.15, Lemma 3.58.4, Lemma 3.58.6, Lemma 3.45.17, the remark before Theorem 9.71.9 and [Mat, Theorem 20.3].

This statement is not in Lean.

*Proof.* The roots of $A$ form a group $W_A$ with $q$ elements, since $A$ is additive and separable (the remark before Theorem 9.71.9). By Lemma 3.58.4, part 2, $s$ is a limit of a pCs $(c_\iota)$ in $K$ of transcendental type, and each $\gamma_\iota$ lies in $\nu(s - K)$, so $\gamma_\iota < \nu(w)$ for each $w \in W_A \setminus \{0\}$. Now repeat Lemma 9.92.1 with $K$ in place of $K_0$ and $s$ in place of $r_n$. It gives $c$, $\mu$, $\xi = (s - c)/\mu$ with $\nu(\xi) > 0$ and $V = K(\xi)$, and a state $(R_K, D_K)$ of $K$ for any finite set $\Sigma_K$ chosen after $c$ and $\mu$. Part 1 is Lemma 9.92.1, parts 2 and 3, in this setting. Put $\eta = (u - c' - A(c))/\mu^q$. As in Lemma 9.92.2, $\eta = \prod_{w \in W_A}(\xi - w/\mu) = \xi^q + \sum_{d < q}a'_d\xi^d$ with $a'_d \in K$ of positive value, so $U = K(\eta)$. Take $\Sigma_K$ to contain $1$ and the nonzero $a'_d$. Then the $a'_d$ lie in $\mathfrak{m}_K$ by rule (C). The element $\xi$ is transcendental over $K$, and $\eta$ is a polynomial of degree $q$ in $\xi$, so $[K(\xi) : K(\eta)] = q$. With this in place of Proposition 9.86.9, part 1, the proof of Proposition 9.92.3, parts 2 and 3, gives parts 2 and 3, with $\kappa(R_K)$ in place of $k$. $\square$

The theorem compares with Lemma 9.5.45 as follows. Lemma 9.5.45 asks that all nonzero roots of $A$ have one value $\kappa$ and that $\nu(s - d) < \kappa$ for $d \in K$. These hypotheses imply ours. So every defect step built by Lemma 9.5.45 over a base $K$ with M($K$) carries chart states with the conclusions of Theorem 9.92.9. The theorem is about $V$ and $U$ only. It says nothing about a field $F = U(t)$ above $U$, or about isolation. Those need the further structure of Sections 9.87 and 9.90.

### Part D. Monogenic states and the smallest choice

The monogenic states of Section 9.90 are the other explicit family of states of $V_n$. Proposition 9.90.23 left (H1c) for their parameter $b'$ open in its case 3. In Proposition 9.92.10 the letters $c$, $b'$, $\beta_c$, $\ell_j$, $\tilde\Pi$, $y_2$ and $y_3$ have the meaning of Part F of Section 9.90, and not of Part A of this section.

**Proposition 9.92.10 (the parameter $b'$ of a monogenic state).** Let $C$ be a monogenic base, $R_V = C[b']$, $T$ the special state over it, and $S = T \cap F$.

1. Suppose that $\ell_0, \dots, \ell_{e-1} \in \beta_cC$. Then $b' \in T^\times \cdot F$, and $b'$ satisfies (H1c).
2. In case 3 of Proposition 9.90.23, put $\mathfrak p = b'T \cap S$. Then $b' \in T^\times \cdot F$ if and only if there is no prime element $q$ of $R_V$ with $qR_V \ne b'R_V$, $q$ dividing $\tilde\Pi(b')$ in $R_V$, and $qT \cap S = \mathfrak p$.

Status: a result of this project from the q65 research notes, checked by the referee report on them, which found it correct. The referee report places it as a new part of Proposition 9.90.23. We state it here, and Proposition 9.90.23 points to it. It rests on Propositions 9.90.22 and 9.90.25, Lemma 9.90.18, Proposition 9.87.21, Lemma 9.87.15 and [Mat, Theorem 20.3].

This statement is not in Lean.

*Proof.* 1. By Proposition 9.90.25, $\beta_c = b'^Nv$ with a unit $v$ of $R_V$, so of $T$. The element $\beta_c$ lies in $U \subseteq F$. So $b'^N \in T^\times \cdot F$. The ring $T$ is isolated (Proposition 9.90.22, part 5), and $b'$ is a regular parameter of $T$, since $(y_2, y_3, b')$ is a regular system of parameters of $R_V$ (Proposition 9.90.22, part 2). Lemma 9.90.18 gives $b' \in T^\times \cdot F$, and Proposition 9.87.21 gives (H1c) for $b'$.

2. By Proposition 9.87.21, $\mathfrak p = fS$ for a prime element $f$ of $S$, and $fT = b'q_1\cdots q_sT$, where $q_1T, \dots, q_sT$ are the height one primes of $T$ other than $b'T$ over $\mathfrak p$, and $b' \in T^\times \cdot F$ if and only if $s = 0$. In case 3 of Proposition 9.90.23, $\tilde\Pi(t') \in \mathfrak p$ with $t' = t_1 - c$, and $\rho(\tilde\Pi(t')) = \tilde\Pi(b')$ (Lemma 9.87.15). Let $q_iT$ be one of the primes over $\mathfrak p$ other than $b'T$. It contains $\beta_c = b'\tilde\Pi(b')$, since $\beta_c \in \mathfrak p$, and it does not contain $b'$. So it contains $\tilde\Pi(b')$. A height one prime of $T$ that contains an element of $R_V$ is not $\omega T$ (Lemma 9.87.15), so it contracts to a height one prime $qR_V$ of $R_V$ with $q \mid \tilde\Pi(b')$, and $qT$ is a prime, because $T/qT$ is a localization of $(R_V/qR_V)[\omega]$, a polynomial ring over a domain. Then $q_iT = qT$, and $qR_V \ne b'R_V$, since $T \cap V = R_V$. Conversely, a prime $q$ as in the statement gives a height one prime $qT \ne b'T$ over $\mathfrak p$. So $s = 0$ if and only if no such $q$ exists. $\square$

Part 1 covers the case where Proposition 9.90.25 applies. Part 2 turns case 3 into a question about the finitely many prime factors of $\tilde\Pi(b')$ in $R_V$. We do not decide it. Theorem 9.92.5 does not need it, since it uses chart states, not monogenic states.

The last statement runs Part A at the smallest choice.

**Example 9.92.11 (the level $2$ at the smallest choice).** Take the smallest choice of Example 9.84.12, with $p = 2$, $q_1 = 16$, $\zeta = 1$ and $n = 2$, so $N = 256$ and $\mu_2 = 1/4096$.

1. $D_2(Y) = Y^{256} - (x_1 - m_1)Y$ (Proposition 9.90.2, part 1). Each nonzero root $w$ has $\nu(w) = \theta_1/255$, and $\theta_1/255 > 1/3825 > 1/4096 = \mu_2$, as Theorem 9.71.9, part 1, says.
2. For any chart state of level $2$, $\eta = \xi^{256} + a_1\xi$ with $a_1 = -(x_1 - m_1)\mu^{-255}$ and $\nu(a_1) = \theta_1 - 255\gamma_\iota > 1/15 - 255/4096 = 271/61440 > 0$. The closed fibre of Proposition 9.92.3, part 3, is $k[\xi]/(\xi^{256})$, of length $[V_2 : U] = 256$.
3. The element $\pi = x_1^2$ is in the window: $\chi_1 \in (1.0669, 1.1297)$, so $\chi_1 < 2 < 2 + \theta_2 + \sigma_3 = \nu(t_1 - b_2)$.
4. Test 1. Take $\Sigma' = \{1, t_1\}$. Then $\mathcal{P} = \{1, X\}$, $\lambda = \varepsilon_0$, and $\Sigma_V$ is the set of $1$, $b_2$, $\pi/b_2$ and the nonzero $E_i$. Theorem 9.92.5 solves this problem at the level $2$ with $\pi = x_1^2$.
5. Test 2. Take the problem of Proposition 9.90.26, part 2, with $\Sigma = \{1, a^*, (t_1 - c_F)/a^*\}$, where $c_F \in U$ is the element of Part F of Section 9.90 and $\nu(b' - a^*) > \nu(b')$ for $b' = b_2 - c_F$. In a chart state the element $s_V = b'/a^*$ has the value $0$ and is comparable with $1$, so it is a unit of $R_V$, by the rules (C) and (U). The ring $R_V$ is not a monogenic state, so this does not conflict with Proposition 9.90.26, part 1.
6. Test 3. Take $\Sigma' = \{1, t_1, t_1 - a^*\}$ with $a^* = b_1 = t_2^{16} - x_1t_2 + c_1$. By Step 10 of the proof of Theorem 9.71.8, $\nu(t_1 - a^*) = \zeta + \rho_1 = 1 + \theta_1 + \sigma_2$. So $\lambda = \gamma_0 = 1 + \theta_1 + \sigma_2$. Since $a^* \in U$, $\lambda \le \chi_1 < 2$, so the window $[\chi_1, 2 + \theta_2 + \sigma_3)$ contains $2$, and $\pi = x_1^2$ works. The set $\Sigma_V$ contains $b_2 - a^*$, $\pi/b_2$ and $\pi/(b_2 - a^*)$.

Status: an example of this project from the q65 research notes, checked by the referee report on them, which found its arithmetic correct after its repairs. We use its repair R5 and drop a claim on the degree of $b_2 - a^*$ as a polynomial in $r_2$, which the report could not check. We did not compute $c$, $\mu$, $\iota_0$ or the polynomial $b_2 - a^*$ in $r_2$. It rests on Proposition 9.90.2, Setting 9.71.6, (f), Proposition 9.87.11, Example 9.89.13, part 2 (the bound $\delta_2 \le \chi_1$), and Step 10 of the proof of Theorem 9.71.8.

This statement is not in Lean.

*Proof.* 1. The form of $D_2$ is Proposition 9.90.2, part 1. Its nonzero roots satisfy $w^{255} = x_1 - m_1$, and $\nu(x_1 - m_1) = \theta_1$, since $\theta_1 < 1 = \nu(x_1)$. Setting 9.71.6, (f), gives $\theta_1 > \kappa_1 = 1/15$, so $\theta_1/255 > 1/3825$.

2. Here $b_{256} = 1$, $b_1 = -(x_1 - m_1)$ and all other $b_d$ are $0$. Lemma 9.92.2 gives the form of $\eta$ and $a_1 = b_1\mu^{-255}$. By Lemma 9.92.1, part 1, $\gamma_\iota < 1/4096$, so $255\gamma_\iota < 255/4096$, and $1/15 - 255/4096 = (4096 - 3825)/61440 = 271/61440$. The fibre is Proposition 9.92.3, part 3.

3. This is Proposition 9.87.11, part 1, and its proof.

4. Here $\beta_{X,0} = \nu(t_1) = \varepsilon_0$ and $\beta_{X,1} = 0$, so $\lambda = \varepsilon_0$. The elements of $\Sigma_V$ are $s_V$ for $s = 1, t_1$, that is $1$ and $b_2$, and $c_{X,1} = \pi/b_2$, and the $E_i$. Since $\varepsilon_0 < 1 < 2 + \theta_2 + \sigma_3$, the level $2$ satisfies the condition of Theorem 9.92.5 with $\gamma_0 = \lambda$.

5. The element $(t_1 - c_F)/a^*$ has $s_V = (b_2 - c_F)/a^* = b'/a^*$. Since $\nu(b' - a^*) > \nu(b')$, we get $\nu(a^*) = \nu(b')$, so $\nu(s_V) = 0$. It is comparable with $1 \in \Sigma_V$ in the chart state, so it lies in $R_V$ by rule (C) and is a unit by rule (U). Proposition 9.90.26, part 1, is a statement about $R_V = C[b']$ for a monogenic base $C$, whose regular system of parameters contains $b'$. A chart state has the regular system of parameters $(y_1, y_2, \xi)$.

6. For $P = X - a^*$ we have $\beta_{P,0} = 1 + \theta_1 + \sigma_2$ and $\beta_{P,1} = 0$, and for $P = X$ the quotient is $\varepsilon_0 < 1$. So $\lambda = 1 + \theta_1 + \sigma_2$, and we take $\gamma_0 = \lambda$. Example 9.89.13, part 2, gives $\nu(t_1 - a^*) \le \delta_2 \le \chi_1$, since $a^* \in U$. The elements of $\Sigma_V$ for $s = t_1 - a^*$ are $s_V = b_2 - a^*$ and $c_{X - a^*,1} = \pi/(b_2 - a^*)$. $\square$

In Test 3, $\Sigma_K$ must make the chart factors of $b_2 - a^*$ monomial. Lemma 9.92.1 does this through the set $Z$, but we did not write the polynomial of $r_2$ that gives $b_2 - a^*$, so we did not compute $\iota_0$.

**Remark 9.92.12 (a general $m$).** Theorem 9.92.5 is stated for $m = 2$. For a general $m \ge 2$ the same proof gives M($F_{ex}$). Remark 9.96.23 writes out the five places that change, and Corollary 9.96.22 proves M($F_{ex}$) for every $m \ge 2$ by a shorter route. The inputs are these. M($K_0$) for $K_0 = k(x_1, \dots, x_m)$ with its Abhyankar valuation comes from Theorem 3.47.2, part 3, in case V (Proposition 3.47.9), or from Theorem 4.1.1, as in Remark 3.58.10. Sections 9.85 to 9.87 are stated for $m \ge 2$. The proofs of Propositions 9.90.3 and 9.90.6 and of Theorem 9.90.7 do not use $m$. What must be redone are the dimension counts: $\dim R_K = m$, $\dim R_V = m + 1$ and $\dim T = m + 2$, in Lemma 9.92.1, Proposition 9.92.3 and Corollary 9.92.6, and the parts of Section 9.90 that were checked only at $m = 2$.

One family with $m \ge 3$ needs no new work. Let the choices of Setting 9.71.6 lie in a direct summand $\Gamma_0$ of $\Gamma$ of rank $2$ that contains $\gamma_1$. Then $F_{ex}$ is the padding of a field $F_0$ of Setting 9.71.6 with $m = 2$ (Proposition 9.84.6, part 1). M($F_0$) holds by Theorem 9.92.5, so M($F_{ex}$) holds by Proposition 9.84.6, part 2. For the fields $F_{ex}$ with $m \ge 3$ that are not such a padding, M($F_{ex}$) is Corollary 9.96.22, part 1.

Status: a remark of this project from the q65 research notes, checked by the referee report on them. We use its repairs R7 and R8. The statement for a general $m$ is no longer conditional. The dimension counts are written out in Remark 9.96.23, relative to Sections 9.87 and 9.90 at a general $m$, and Corollary 9.96.22 proves M($F_{ex}$) for every $m \ge 2$ with less input. The sentence on paddings is not in the referee report. It is Theorem 9.92.5 together with Proposition 9.84.6, part 2, and it is not conditional.

This statement is not in Lean.

### Exercises

1. In the situation of Remark 9.92.8, suppose for a moment that $a_1$ were a unit of $R_K$ and the other $a_d$ lay in $\mathfrak{m}_K$. Show that $\eta$ would then be $\xi$ times a unit of $R_V$, so a monomial of $(R_V, \{y_1, y_2, \xi\})$. Conclude that the proof of Remark 9.92.8 really uses $a_1 \in \mathfrak{m}_K$, and not only $a_1 \ne 0$. *Hint:* the image of $h = a_1 + a_2\xi + \dots + \xi^{N-1}$ in the residue field $k$ of $R_V$ is the image of $a_1$.
2. Show in two ways that $(y_1, y_2, \eta)R_V \ne \mathfrak{m}_{R_V}$ for a chart state: first by Proposition 9.92.3, part 3, and then by Proposition 9.87.20. *Hint:* for the second way, Proposition 9.92.3, part 5, gives the hypothesis of Proposition 9.87.20 on $R_V \cap U$, and $y_1$, $y_2$ and $\eta$ lie in $U$.
3. Let $K = k(x, y)$ with a valuation of rank one and the residue field $k$, let $a \in K^\times$, and let $A = X^p - aX$. Let $s$ have a transcendental approximation type over $K$ with $\nu(s - d) < \nu(a)/(p - 1)$ for each $d \in K$. Write down the chart state of Theorem 9.92.9 for $u = A(s)$, and compute $\eta$ and its closed fibre. *Hint:* the nonzero roots of $A$ have the value $\nu(a)/(p - 1)$, and $\eta = \xi^p - (a/\mu^{p-1})\xi$.

### What stays open

1. Question 9.90.30, whether (H1b) forces (QF). It is not needed for M($F_{ex}$).
2. Case 3 of Proposition 9.90.23, when some $\ell_j$ is not in $\beta_cC$: whether $b' \in T^\times \cdot F$. Proposition 9.92.10, part 2, reduces it to the prime factors of $\tilde\Pi(b')$. It is not needed for M($F_{ex}$).
3. M($F_{ex}$) for $m \ge 3$ is no longer open. It is Corollary 9.96.22, part 1, for every $m \ge 2$, and Remark 9.96.23 extends the proof of this section to every $m \ge 2$.
4. An explicit formula for the lift $L(r_2)$ at the smallest choice, and so for the parameter $L(\xi)$ of Corollary 9.92.6.
5. Whether Theorem 9.92.9 gives the descent of states, and so M, for other fields of Target T5 built from steps with a far generator. The theorem gives (QF) on $V$ and $U$ only.
6. The degree reduction DR$_F(d_0)$ over the states of $F_{ex}$ (Question 9.89.14).
7. Whether the kind (K2) is empty. By Corollary 9.77.6, part 5, and Theorem 9.92.5, it is not empty as soon as $F_{ex}^h$ has a finitely generated subfield $F \supseteq K_0$ with $h(F) = F_{ex}^h$ that is not of kind (K1).
8. T5-R, T5-HR and the emptiness of (O) in general. $F_{ex}$ is one field. That it passes the test is evidence, not a proof.

### What this section does not prove

1. It does not prove T5-R, T5-HR or the emptiness of (O). It does not prove a new case of local uniformization beyond the field $F_{ex}$.
2. It does not prove M($F_{ex}$) for $m \ge 3$, except for the paddings of fields with $m = 2$. Section 9.96 proves it for every $m \ge 2$ (Corollary 9.96.22 and Remark 9.96.23).
3. It does not decide Question 9.90.30, case 3 of Proposition 9.90.23, or Question 9.89.14.
4. It does not compute $L(r_2)$, the index $\iota_0$ or the polynomial $b_2 - a^*$ in $r_2$ of Example 9.92.11.
5. It formalizes only the algebraic core of Lemma 9.92.2 and of Proposition 9.92.3, parts 2 and 3, in Lean (see their Lean lines). Corollary 3.58.15, which it uses, is in Lean only in part.

### The next step

The general $m$ is now written out (Remark 9.96.23 and Corollary 9.96.22). The next step is to test the method on other fields of Target T5 with a defect step, using Theorem 9.92.9 for (QF). Here (H1c) was free, because the parameters lie in $K_0 \subseteq F$. By Corollaries 9.95.11 and 9.95.12, (H1c) is not needed for an isolated chart with residue field $k$, so the open point is isolation, (H1b). Section 9.95 gives a criterion for the isolation of the chart of a captured root (Theorem 9.95.18 and Corollary 9.95.20). For $m = 2$, Section 9.98 gives another proof of M($F_{ex}$), through captured roots and Section 9.95, relative to the theorems CP and CJS of Section 9.98 (Corollary 9.98.12, part 4). It does not use chart states.

### Status

- Lemmas 9.92.1 and 9.92.2, Propositions 9.92.3 and 9.92.10, Theorems 9.92.5 and 9.92.9, Corollaries 9.92.6 and 9.92.7 and Example 9.92.11 are results and examples of this project from the q65 research notes, checked by the referee report on them, which found them correct after its repairs R1 to R9. Remarks 9.92.4, 9.92.8 and 9.92.12 come from the same notes.
- Conditional statements: Remark 9.92.4, item 2, is a sketch that no proof uses. Remark 9.92.12 is no longer conditional: Section 9.96 writes out the general $m$ (Remark 9.96.23) and proves M($F_{ex}$) for every $m \ge 2$ (Corollary 9.96.22).
- Left out: the research notes give a plan for the handbook. We follow the corrected plan of the referee report instead. We drop the degree of $b_2 - a^*$ as a polynomial in $r_2$ (Example 9.92.11), which was not checked. We rephrase an exercise of the notes that claimed more than its hint gives.
- Relativity: as first written, Theorem 9.92.5 rests on Theorem 3.48.7, so on [CP19] and [CJS20], for M($K_0$). Theorem 3.47.2, part 3, in case V, gives M($K_0$) with no outside input, so this dependence can be dropped (Lemma 9.92.1 and Remark 9.96.23). It rests on the results of Sections 9.71, 9.85, 9.86, 9.87 and 9.90, which are results of this project that no outside expert has read.
- In Lean (tamnd/singularity-lean#1200): the algebraic core of Lemma 9.92.2 and of Proposition 9.92.3, parts 2 and 3. The Lean line of each statement gives the details. The other statements of this section are not in Lean.
- Section 9.95 shows that (H1c) is not needed for an isolated chart with residue field $k$. We change The next step to say so.
- Section 9.98 gives another proof of Theorem 9.92.5, through captured roots, relative to Theorems CP and CJS of Section 9.98 (Corollary 9.98.12, part 4). We add a sentence on it to The next step.
- No outside expert has read this section.

### Notes and references

The section rests on one choice. The state of $V_n$ is taken from a chart over $K_0$, and not from M($V_n$). This is the chart of a step of transcendental type, in the language of [KK09], and it is the content of the proof of Theorem 3.58.7. Its parameters lie in $K_0$, so they lie in $F_{ex}$, and the additive equation of $t_2$ over $r_n$ makes the chart integral over a local ring of $U$. The defect of $V_n/U$ is then a finite, totally ramified ring map, which is harmless for property M.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences of transcendental type, through Lemma 3.58.4, in Lemma 9.92.1 and Theorem 9.92.9.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: the steps of transcendental type and their charts, through Lemma 3.58.6 and Corollary 3.58.15, as background for Part A. We recall the form of their Lemma 3.9 from Section 3.58. No proof of this section cites it directly.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: background on defect extensions with an additive polynomial, for Remark 9.92.8 and Theorem 9.92.9. No proof of this section uses it.
- [Cut15] S. D. Cutkosky, Counterexamples to local monomialization in positive characteristic, Math. Ann. 362 (2015), 321-334, arXiv 1404.7459. Used: a heuristic comparison in the paragraph after Remark 9.92.8. We recall its content from the abstract, and no proof of this section uses it.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 15.6 (the dimension formula), in Lemma 9.92.1. Theorem 20.3 (a regular local ring is a unique factorization domain), in Propositions 9.92.3 and 9.92.10, Remark 9.92.8 and Theorem 9.92.9.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Theorem 1.1, through Theorem 3.48.7, for M($K_0$) in Lemma 9.92.1.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, Lecture Notes in Math. 2270, Springer, 2020, arXiv 0905.2191. Used: Corollary 0.4, through Theorem 3.48.7, for M($K_0$) in Lemma 9.92.1.

Cross-references: Section 3.58 (Corollary 3.58.15), Section 9.71 (Theorems 9.71.8 and 9.71.9, Corollary 9.71.11), Section 9.77 (Corollary 9.77.6), Section 9.79 (Corollaries 9.79.5 and 9.79.15), Section 9.85 (Theorem 9.85.14, Question 9.85.25), Section 9.86 (Propositions 9.86.6, 9.86.9 and 9.86.20), Section 9.87 (Corollary 9.87.23), Section 9.89 (Question 9.89.14), Section 9.90 (Theorems 9.90.7 and 9.90.19, Question 9.90.20).
