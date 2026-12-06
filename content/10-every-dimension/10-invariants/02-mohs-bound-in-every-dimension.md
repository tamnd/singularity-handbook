---
title: "Moh's bound in every dimension"
nodes: [SG00000015]
sources: [Moh87, HP19a, HP19b, Hau08, Hau10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Moh's bound in every dimension

This section proves that one point blowup raises the residual order by at most $p^{e-1}$, in every dimension $n$ and over every field of characteristic $p$. This is target G10.8. The theorem is due to Moh [Moh87]. Volume 7, Theorem 1.4.1, proves it with the same steps. Here we write the proof so that each step matches a lemma of the Lean proof, and we state it in the form of the Lean proposition `MohBoundInDim`, for each $p$ and $n$. The proof never uses $n$.

### Setting

Let $k$ be a field of characteristic $p > 0$, let $e \ge 1$ and $q = p^e$. We work in the polynomial ring $k[x] = k[x_1, \dots, x_n]$. We write $\operatorname{ord} P$ for the order of $P$ at the origin, $|\beta| = \beta_1 + \dots + \beta_n$ for $\beta \in \mathbb{N}^n$, and $e_i$ for the unit vectors. The boundary is a set $\Delta \subseteq \{1, \dots, n\}$, which stands for the divisor $V(\prod_{i \in \Delta} x_i)$.

**Definition 10.2.1 (clean part, monomial factor, residual order).** The *clean part* $C_q(F)$ of $F \in k[x]$ is the sum of the terms of $F$ whose exponent is not in $q \mathbb{N}^n$. The polynomial $F$ is *$q$-clean* if $F = C_q(F)$. For $P \ne 0$ the *monomial factor* along $\Delta$ is $x^{r}$, where $r_i$ is the least exponent of $x_i$ in the terms of $P$ for $i \in \Delta$, and $r_i = 0$ for $i \notin \Delta$. Then $P = x^r G$ with $G \in k[x]$. The *residual order* of $F$ along $\Delta$ is
$$d_{\Delta}(F) = \operatorname{ord} G, \qquad \text{where } C_q(F) = x^r G,$$
and $d_\Delta(F) = \infty$ if $C_q(F) = 0$.

Status: a definition. Lean: `Singularity.cleanPart`, `Singularity.IsClean`, `Singularity.divisorExponent`, `Singularity.residualOrderAlong` (Release 0.10.32).

The point blowup has the chart $\pi = \pi_{j, t}$ for an index $j$ and a vector $t \in k^n$:
$$\pi(x_j) = x_j, \qquad \pi(x_i) = x_j (x_i + t_i) \quad (i \ne j).$$
It is the $x_j$-chart of the blowup of the origin, moved so that the point with the chart coordinates $x_i = t_i$ is the new origin. The new boundary is
$$\Delta' = \{j\} \cup \{ i \in \Delta : i \ne j,\ t_i = 0 \}.$$
A component $x_i = 0$ with $t_i \ne 0$ does not pass through the new origin. Lean: `Singularity.pointChart`, `Singularity.blowupDivisor` (Release 0.10.32).

If $\operatorname{ord} F \ge q$, then each term $x^\beta$ of $F$ has $|\beta| \ge q$, and $\pi(x^\beta) = x_j^{|\beta|} \prod_{i \ne j} (x_i + t_i)^{\beta_i}$ is divisible by $x_j^q$. So $\pi(F) = x_j^q F'$ for a unique $F' \in k[x]$. For $f = z^q + F$ and $\pi(z) = x_j z$, the strict transform is $f' = z^q + F'$.

### The theorem

**Theorem 10.2.2 (Moh's bound).** Let $F \in k[x]$ be $q$-clean with $\operatorname{ord} F \ge q$, let $\pi = \pi_{j, t}$, and let $\pi(F) = x_j^q F'$. Put $d = d_\Delta(F)$ and $d' = d_{\Delta'}(F')$. Then
$$d' \le d + p^{e-1}.$$
If $q$ does not divide $\operatorname{ord} F$, then $d' \le d$.

Status: proved below, for each $p$, $e$ and $n$; [Moh87], in the form of [HP19a, Section 3]; Volume 7, Theorem 1.4.1.

Node: SG00000015 · Lean: `Singularity.moh_bound_holds`, `Singularity.moh_bound` (Release 0.10.32)

Lean, in every dimension: `Singularity.General.G10Invariants.mohBoundInDim_holds` and `Singularity.General.G10Invariants.mohBoundNotDvdInDim_holds` (on main, not yet in a release) give `MohBoundInDim p n` and `MohBoundNotDvdInDim p n` for each prime $p$ and each $n$, from `Singularity.residualOrderAlong_pointChart_le`, `Singularity.residualOrderAlong_pointChart_le_of_not_dvd` and `Singularity.moh_bound_holds` (Release 0.10.32). `Singularity.General.G10Invariants.moh_bound_of_mohBoundInDim` (on main, not yet in a release) gives back `Singularity.moh_bound`.

Three remarks on the hypotheses. The field $k$ need not be perfect, because the proof takes no $p$-th root: the clean part is defined by the exponents. The theorem does not need $\operatorname{ord} F' \ge q$. And $d'$ is computed in the coordinates of the chart, after cleaning, with no choice of better coordinates. The theorem is about a point blowup at a $k$-rational point of the exceptional divisor. It says nothing about larger centres.

### Tools

**Lemma 10.2.3 (binomial coefficients modulo $p$).** Let $a, h \ge 0$.

1. If $q \mid a$ and $q \nmid h$, then $\binom{a}{h} = 0$ in $k$. In particular this holds for $q \mid a$ and $0 < h < q$.
2. If $q \nmid a$, write $a = p^v b$ with $p \nmid b$. Then $v < e$, and $\binom{a}{p^v} = b \ne 0$ in $k$.

Status: proved here.

Lean: `Singularity.choose_cast_eq_zero`, `Singularity.exists_choose_ne_zero` (Release 0.10.32).

*Proof.* In $\mathbb{F}_p[s]$, $(1 + s)^{p^v b} = (1 + s^{p^v})^b$. For part 1, write $a = q c$. Then $(1 + s)^a = (1 + s^q)^c$ has only powers of $s^q$, so the coefficient of $s^h$ is $0$ for $q \nmid h$. For part 2, $v < e$ since $q \nmid a$, and the coefficient of $s^{p^v}$ in $(1 + s^{p^v})^b$ is $b$, which is prime to $p$. $\square$

A $k$-linear operator $S$ on $k[x]$ is *diagonal* with the weight $w \colon \mathbb{N}^n \to k$ if $S(x^\beta) = w(\beta)\, x^\beta$ for each $\beta$.

**Lemma 10.2.4 (diagonal operators).** Let $S$ be diagonal with the weight $w$, and let $P = \sum_\beta c_\beta x^\beta$. Then the coefficient of $x^\beta$ in $S(P)$ is $w(\beta) c_\beta$, the support of $S(P)$ lies in the support of $P$, and $\operatorname{ord} S(P) \ge \operatorname{ord} P$. If $w(\beta) = 0$ for each $\beta \in q \mathbb{N}^n$, then $S(P) = S(C_q(P))$.

Status: proved here.

Lean: `Singularity.IsDiag`, `Singularity.IsDiag.coeff`, `Singularity.IsDiag.ord_le`, `Singularity.IsDiag.map_cleanPart` (Release 0.10.32).

*Proof.* The operator acts on each term separately. The terms of $P - C_q(P)$ have exponents in $q \mathbb{N}^n$, and $S$ kills them. $\square$

For $h \ge 1$ and indices $i$, $j$ we use three diagonal operators. Each one is the coefficient of $s^h$ of a substitution from $k[x]$ to $k[x][s]$.

- $\Theta^{(h)}$, the coefficient of $s^h$ of $x_l \mapsto x_l (1 + s)$ for all $l$. Its weight is $\binom{|\beta|}{h}$.
- $\theta_j^{(h)}$, the coefficient of $s^h$ of $x_j \mapsto x_j (1 + s)$. Its weight is $\binom{\beta_j}{h}$.
- $x_i^h D_i^{(h)}$, where $D_i^{(h)}$ is the coefficient of $s^h$ of $x_i \mapsto x_i + s$, the Hasse derivative. Its weight is $\binom{\beta_i}{h}$.

Lean: `Singularity.isDiag_eulerTotal`, `Singularity.isDiag_eulerVar`, `Singularity.isDiag_hasseX` (Release 0.10.32).

**Lemma 10.2.5 (chain rules).** Let $P \in k[x]$, $h \ge 1$ and $i \ne j$.

1. $\theta_j^{(h)}(\pi(P)) = \pi(\Theta^{(h)}(P))$.
2. $D_i^{(h)}(\pi(P)) = x_j^h\, \pi(D_i^{(h)}(P))$.
3. If $h < q$, then $\theta_j^{(h)}(x_j^q P) = x_j^q\, \theta_j^{(h)}(P)$. For each $a \ge 0$, $D_i^{(h)}(x_j^a P) = x_j^a D_i^{(h)}(P)$.

Status: proved here.

Lean: `Singularity.eulerVar_pointChart`, `Singularity.hasse_pointChart`, `Singularity.eulerVar_X_pow_mul`, `Singularity.hasse_X_pow_mul` (Release 0.10.32).

*Proof.* (1) Both sides are linear in $P$, so take $P = x^\beta$. Each term of $\pi(x^\beta) = x_j^{|\beta|} \prod_{i \ne j} (x_i + t_i)^{\beta_i}$ has the $x_j$-exponent $|\beta|$, because the factors $x_i + t_i$ do not contain $x_j$. So $\theta_j^{(h)}(\pi(x^\beta)) = \binom{|\beta|}{h} \pi(x^\beta) = \pi(\Theta^{(h)}(x^\beta))$.

(2) Let $\psi$ be the substitution $x_i \mapsto x_i + s$ on $k[x][s]$, and let $\varphi$ be the composite of $x_i \mapsto x_i + s$ with the map that applies $\pi$ to the coefficients and sends $s$ to $x_j s$. On the generators, $\psi(\pi(x_i)) = x_j (x_i + s + t_i) = \pi(x_i) + x_j s = \varphi(x_i)$, and for $l \ne i$ both maps send $x_l$ to $\pi(x_l)$, since $\pi(x_l)$ does not contain $x_i$. So $\psi \circ \pi = \varphi$, that is, $\sum_h D_i^{(h)}(\pi(P))\, s^h = \sum_h \pi(D_i^{(h)}(P))\, x_j^h s^h$. Compare the coefficients of $s^h$.

(3) The weight of $\theta_j^{(h)}$ at $\beta + q e_j$ is $\binom{\beta_j + q}{h}$, the coefficient of $s^h$ in $(1 + s)^{\beta_j}(1 + s^q)$. For $h < q$ it equals $\binom{\beta_j}{h}$. The Hasse derivative $D_i^{(h)}$ is linear over the polynomials in the variables other than $x_i$. $\square$

**Lemma 10.2.6 (weak transform).** Let $H \in k[x]$, $H \ne 0$, with $\operatorname{ord} H = s$. Then $\pi(H) = x_j^s H_1$ with $H_1 \in k[x]$ and $\operatorname{ord} H_1 \le s$. More generally, let $P = x^r H$ with $r$ supported on $\Delta$. Then
$$\pi(P) = x_j^{|r| + s}\, x^{N'}\, U\, H_1,$$
where $N'_i = r_i$ for $i \ne j$ with $t_i = 0$, $N'_i = 0$ for the other $i$, and $U = \prod_{i \ne j,\ t_i \ne 0} (x_i + t_i)^{r_i}$ has $U(0) \ne 0$. In particular $\operatorname{ord} \pi(P) \le |r| + |N'| + 2s$.

Status: proved here; Volume 7, Theorem 2.2.2.

Lean: `Singularity.ord_pointChart_le` (Release 0.10.32).

*Proof.* Write $H = \sum_\beta c_\beta x^\beta$. Each $\beta$ with $c_\beta \ne 0$ has $|\beta| \ge s$, so $H_1 = \sum_\beta c_\beta\, x_j^{|\beta| - s} \prod_{i \ne j} (x_i + t_i)^{\beta_i}$ is a polynomial. Put $x_j = 0$. Only the terms with $|\beta| = s$ remain, and $H_1|_{x_j = 0}$ is the initial form $\operatorname{in}(H)$ with $x_j$ replaced by $1$ and $x_i$ by $x_i + t_i$. Distinct exponents $\beta$ with $|\beta| = s$ give distinct monomials after $x_j \mapsto 1$, so this dehomogenization is a nonzero polynomial of degree at most $s$, and the translation keeps it nonzero and keeps its degree. A nonzero polynomial of degree at most $s$ has order at most $s$. So $\operatorname{ord} H_1 \le \operatorname{ord} H_1|_{x_j = 0} \le s$. For $P = x^r H$, $\pi(x^r) = x_j^{|r|} \prod_{i \ne j} (x_i + t_i)^{r_i} = x_j^{|r|} x^{N'} U$. The order is additive on products, and $\operatorname{ord} U = 0$. $\square$

### The proof

*Proof of Theorem 10.2.2.* Let $m = \operatorname{ord} F$, and fix a term $x^\alpha$ of $F$ with $|\alpha| = m$. Since $F$ is clean, $C_q(F) = F = x^r G$ with $\operatorname{ord} G = d$, and $m = |r| + d$. Let $C = C_q(F')$, so that $d' = d_{\Delta'}(F')$ is the residual order of $C$.

*Step 1: the monomial factor of $F'$.* By Lemma 10.2.6 with $H = G$ and $s = d$, $\pi(F) = x_j^m x^{N'} U G_1$. So
$$F' = x^N U G_1, \qquad N = (m - q) e_j + N'.$$
Thus $x^N$ divides each term of $F'$, and so each term of $C$. The vector $N$ is supported on $\{j\} \cup \{i \in \Delta : i \ne j, t_i = 0\} = \Delta'$. So if $C \ne 0$, the monomial factor $x^{r'}$ of $C$ along $\Delta'$ has $r' \ge N$, and $d' = \operatorname{ord} C - |r'| \le \operatorname{ord} C - |N|$:
$$d' + |N| \le \operatorname{ord} C. \tag{1}$$
Lean: `Singularity.residualOrderAlong_add_le` (Release 0.10.32).

*Step 2: a diagonal operator on $F$.* Let $S$ be diagonal with a weight $w$ such that $w(\alpha) \ne 0$. By Lemma 10.2.4, $S(F)$ has the term $w(\alpha) c_\alpha x^\alpha \ne 0$, its order is $m$, and its support lies in that of $F$. So $S(F) = x^r H$ with $H \ne 0$ and $\operatorname{ord} H = m - |r| = d$. By Lemma 10.2.6,
$$\operatorname{ord} \pi(S(F)) \le |r| + |N'| + 2d = m + |N'| + d. \tag{2}$$
Lean: `Singularity.ord_pointChart_diag_le` (Release 0.10.32).

The ring map $\pi$ is injective, since $x_j$ and the $x_j(x_i + t_i)$ are algebraically independent. So $\pi(S(F)) \ne 0$.

*Step 3: the case $q \nmid m$.* By Lemma 10.2.3(2) there is $h = p^v$ with $v < e$ and $\binom{m}{h} \ne 0$ in $k$. Take $S = \Theta^{(h)}$. Its weight at $\alpha$ is $\binom{m}{h} \ne 0$. By Lemma 10.2.5(1) and (3), and since $h < q$,
$$\pi(\Theta^{(h)} F) = \theta_j^{(h)} \pi(F) = \theta_j^{(h)}(x_j^q F') = x_j^q\, \theta_j^{(h)} F' = x_j^q\, \theta_j^{(h)} C.$$
The last equality is Lemma 10.2.4: the weight $\binom{\beta_j}{h}$ vanishes on $q \mathbb{N}^n$ by Lemma 10.2.3(1). The left side is nonzero, so $C \ne 0$, and $\theta_j^{(h)}$ does not lower the order. With (2), $q + \operatorname{ord} C \le m + |N'| + d$. Since $|N| = m - q + |N'|$, (1) gives $d' \le \operatorname{ord} C - |N| \le d$. Lean: `Singularity.ord_cleanPart_add_le_of_not_dvd` (Release 0.10.32).

*Step 4: the case $q \mid m$.* Since $F$ is clean, $\alpha \notin q \mathbb{N}^n$. If $q \mid \alpha_i$ for each $i \ne j$, then $q \mid m - \sum_{i \ne j} \alpha_i = \alpha_j$, which is a contradiction. So there is an $i \ne j$ with $q \nmid \alpha_i$. By Lemma 10.2.3(2) there is $h = p^v$ with $v < e$ and $\binom{\alpha_i}{h} \ne 0$ in $k$. Take $S = x_i^h D_i^{(h)}$. Its weight at $\alpha$ is $\binom{\alpha_i}{h} \ne 0$. By Lemma 10.2.5(2) and (3),
$$\pi(x_i^h D_i^{(h)} F) = (x_i + t_i)^h x_j^h\, \pi(D_i^{(h)} F) = (x_i + t_i)^h D_i^{(h)} \pi(F) = (x_i + t_i)^h x_j^q\, D_i^{(h)} C,$$
where the last step uses that $D_i^{(h)}$ kills the terms with exponents in $q \mathbb{N}^n$ (Lemma 10.2.3(1), since $h < q$). The left side is nonzero, so $D_i^{(h)} C \ne 0$ and $C \ne 0$. The operator $x_i^h D_i^{(h)}$ does not lower the order, so $\operatorname{ord} C \le h + \operatorname{ord} D_i^{(h)} C$. With (2), $q + \operatorname{ord} C - h \le m + |N'| + d$. Then (1) gives $d' \le d + h \le d + p^{e-1}$. Lean: `Singularity.dvd_apply_of_dvd_degree`, `Singularity.ord_cleanPart_add_le_of_ne`, `Singularity.residualOrderAlong_le_of_bound` (Release 0.10.32). $\square$

The Lean proof follows these four steps. It defines the three operators as coefficients of substitutions, as above, and it proves the chain rules as identities of ring maps.

### Consequences and examples

**Corollary 10.2.7.** In the situation of Theorem 10.2.2, let $x^\alpha$ be a term of $F$ of degree $m = \operatorname{ord} F$, and let $i \ne j$ with $q \nmid \alpha_i$. Then $d' \le d + p^{v}$, where $p^v$ is the largest power of $p$ that divides $\alpha_i$. For $e = 1$, $d' \le d + 1$.

Status: proved; it is Step 4 of the proof with this choice of $h$, and the case $e = 1$ is $p^{e-1} = 1$. Lean, for $e = 1$: `Singularity.residualOrderAlong_pointChart_le_add_one` (Release 0.10.32) and `Singularity.General.G10Invariants.residualOrderAlong_pointChart_le_add_one_of_logJacobian` (on main, not yet in a release), which prove it by the route of Section 10.3.

Lean: not in Lean.

**Example 10.2.8 (the bound is attained).** In Example 10.1.5, $p = 2$, $e = 2$, $d = 5$ and $d' = 7 = d + p^{e-1}$. In the first step of the cycle of Example 10.1.6, $p = 2$, $e = 3$, $d = 2$ and $d' = 6 = d + p^{e-1}$. In Volume 7, Example 1.4.6, $p = 3$, $e = 2$, $d = 2$ and $d' = 4 < d + p^{e-1} = 5$.

Status: cited from Volume 7, Examples 1.4.2, 1.4.5 and 1.4.6, with the Lean names given there.

For $e = 1$ the bound $d' \le d + 1$ also follows from the log-Jacobian ideal (Corollary 10.3.12). That proof gives more: an increase happens only when an invariant $\tau \in \{0, 1\}$ switches from $0$ to $1$. For $e \ge 2$ no such invariant is known, and Example 10.1.6 shows that the increases can add up.

### Exercises

1. Let $p = 2$, $e = 3$ and $m = 12$. Find the $h$ of Step 3 and check $\binom{12}{h} \ne 0$ in $\mathbb{F}_2$.
2. Prove Corollary 10.2.7 in detail. Deduce that if some term of $F$ of the lowest degree has an exponent $\alpha_i$ prime to $p$ for some $i \ne j$, then $d' \le d + 1$.
3. Let $n = 2$, $j = 1$ and $t_2 = 1$ in Lemma 10.2.6. Show that $H = x_2^2$ gives $\operatorname{ord} H_1 = 0 < s = 2$, and that $H = (x_2 - x_1)^2$ gives $\operatorname{ord} H_1 = s$. In general, show that $\operatorname{ord} H_1 = s$ implies that $\operatorname{in}(H)$ is a polynomial in the forms $x_i - t_i x_1$ for $i \ge 2$. (Hint: $\operatorname{ord} H_1 \le \operatorname{ord} H_1|_{x_1 = 0}$, and use Exercise 1 of Section 10.3.) Show with $H = (x_2 - x_1)^2 + x_1^3$ that the converse fails.
4. Let $k = \mathbb{F}_2(a)$ with $a$ transcendental, $q = 4$, $\Delta = \{1, 2\}$ and $F = a x^4 + x^3 y^2$ in $k[x, y]$. Show that $a x^4$ is not of the form $h^4$ with $h \in k[x, y]$, and that $C_4(F) = x^3 y^2$. Show that if $\beta \in q \mathbb{N}^n$, then each exponent of $\pi(x^\beta)$ is in $q \mathbb{N}^n$. Deduce that $C_q(F')$ depends only on $C_q(F)$, so that Theorem 10.2.2 applies to $C_q(F)$ and gives the bound for $F$. Check that $d = 0$, and that the chart $\pi_{1, 0}$ gives $F' = a + x y^2$, $C_4(F') = x y^2$ and $d' = 0$.
5. Show that the hypothesis $\operatorname{ord} F \ge q$ is needed for $F'$ to exist, and give an example with $\operatorname{ord} F' < q$ to which Theorem 10.2.2 applies.

### Status

- Theorem 10.2.2 (G10.8): proved, for each $p$, $e$, $n$ and each field of characteristic $p$, for one point blowup at a rational point. Lean on main, not yet in a release, for each $p$ and $n$; the underlying theorems are in Release 0.10.32.
- Corollary 10.2.7: proved.
- The stability theorem of Moh: false for $e \ge 3$ [HP19a, Section 4], true for $e = 1$ [HP19a, Section 3].
- Larger centres: Theorem 10.2.2 does not treat them.

### Notes and references

The theorem is [Moh87], and [HP19a, Section 3] states it in this form. Hauser analyses the increase in [Hau10] and calls the points of increase kangaroo points in [Hau08]. Hauser and Perlega characterize the increase in [HP19b]. The Lean proof is in `Singularity/Threefold/Moh/Bound.lean` (Release 0.10.32), and the statements for each dimension are in `Singularity/General/G10Invariants/Moh.lean` (on main, not yet in a release).
