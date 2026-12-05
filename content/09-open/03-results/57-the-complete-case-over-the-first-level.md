---
title: The complete case over the first level
nodes: []
sources: [KK09, Kap42, Kuh10, Kuh-book, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The complete case over the first level

This section presents the fifty-seventh research result. Let $k$ be an algebraically closed field of characteristic $p > 0$, let $x_1, \dots, x_m$ have values that are linearly independent over $\mathbb{Q}$, and let $K_0 = k(x)$. Section 3.55 treats a field $F$ that lies in the completion of $K_0$. This section goes one level up. Let $t_1$ be an element of the completion of $F$ such that $K_0(t_1)/K_0$ is immediate, and let $F$ lie in the completion of $k(x, t_1)$, with $\operatorname{trdeg}_kF = m + s$ for some $s \ge 1$. Theorem 3.57.5 shows that $F$ is henselian rational, and Corollary 3.57.6 gives the property M (Definition 3.45.3) and local uniformization for $F$. If $t_1$ is a limit of elements of $K_0$, then $F$ lies in the completion of $K_0$, and this case is known [KK09, Theorem 1.5]. The case that this section adds to the handbook is the case where $t_1$ has a finite distance to $K_0$. Then the field $k(x, t_1)$ is not an Abhyankar field, and we do not know if $F$ lies in the completion of some other Abhyankar subfield. Theorem 3.57.8 treats a tower of two levels. One part of it uses Hypothesis 3.57.7, which holds by Theorem 4.1.2, part 1. The section does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. These problems stay open.

Chapter 8 of this volume writes the proof of Theorem 3.57.5 and Corollary 3.57.6 again as one text for students, with complete proofs, examples and exercises (Theorem 8.1.2 and Corollary 8.1.3). It writes out the steps that the proofs of this section and of Section 3.45 leave implicit, and it says where. The statements and proofs of this section do not change.

### The idea

Let $\lambda$ be the distance of $t_1$ to $K_0$. If $\lambda < \infty$, then the system $(t_1, x_1, \dots, x_m)$ is analytically bounded (Lemma 3.52.12). Section 3.52 uses such a bound to change the generators of a henselization: if $\zeta'$ is near $\zeta$ and lies in the henselization, then $\zeta'$ generates the same henselization (Theorem 3.52.6). We need a form of this result for elements $\zeta'$ of the completion. The same Newton iteration works, and it gives less: $\zeta'$ generates a field that is dense in the completion (Lemma 3.57.4). This is enough. We take $\zeta' = (z, x)$ with $z \in F$ near $t_1$. Then $k(x, z)$ is dense in $F$. We choose $z$ so that $(x, z)$ is a part of a $p$-basis $y$ of $F$. Then $F$ is a finite separable extension of $k(y)$ in which $k(y)$ is dense, and the Krasner step (Lemma 3.45.11) puts $F$ in the henselization of $k(y)$. For the property M we use the completion principle (Theorem 3.45.12) over the base $k(x, z)$, which has M by Theorem 3.47.2.

The choice of $z$ needs care. A naive choice $z = t_1^p + a$ with $a$ near $t_1 - t_1^p$ is near $t_1$, but it can lie in the field $F^p(x, t_2)$ for another element $t_2$ of the $p$-basis (Proposition 3.57.10). Then $(x, z, t_2)$ is not a $p$-basis. Lemma 3.57.2 shows that we can always move $z$ out of $F^p(x)$ without moving it far from $t_1$.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $m \ge 1$. All valuations are trivial on $k$, and their values are real numbers. We use the notation of Section 3.55: $x_1, \dots, x_m$ are elements of a valued field with values that are linearly independent over $\mathbb{Q}$, $K_0 = k(x)$, $w(n) = \sum_in_i\nu(x_i)$ for $n \in \mathbb{Z}^m$, $\Gamma = w(\mathbb{Z}^m)$, $x^n = x_1^{n_1} \cdots x_m^{n_m}$, and $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$ in $\mathbb{R} \cup \{\infty\}$. The valuation of $K_0$ is the monomial valuation, with the value group $\Gamma$ and the residue field $k$. We use the facts (a), (b) and (c) of Section 3.45, the facts (M1) and (M2) of Section 3.55, Lemma 3.52.1, and the notions of Section 3.45: valued function field (Definition 3.45.1), the property M (Definition 3.45.3) and dense subfield (Definition 3.45.4). An extension of valued fields is *immediate* if it keeps the value group and the residue field. For an element $y$ of a valued field extension of $K_0$ we say that $y$ is *immediate over* $K_0$ if $K_0(y)/K_0$ is immediate.

Let $(\Omega, \nu)$ be a complete valued field with real values that contains $K_0$. Its valuation is not trivial, so $\Omega$ has rank one, and $\Omega$ is henselian by fact (b). For a subfield $A \subseteq \Omega$ we write $\bar A$ for the closure of $A$ in $\Omega$ and $h(A) = h_\Omega(A)$ for the henselization of $A$ in $\Omega$, as in Section 3.52. For a valued function field $(F, \nu)$ with real values we write $\hat F$ for its completion. In the main statements $\Omega = \hat F$, and then $F^h$ means $h(F)$.

A family $y_1, \dots, y_j$ of elements of a field $F$ of characteristic $p$ is *$p$-independent* if $[F^p(y) : F^p] = p^j$, and it is a *$p$-basis* if in addition $F^p(y) = F$. Here $F^p(y) = F^p(y_1, \dots, y_j)$. We use Lemma 3.55.5 on $p$-bases of function fields.

### Closures and $p$-bases

**Lemma 3.57.1 (closures).** Let $A \subseteq B$ be subfields of $\Omega$.

1. The closure $\bar A$ is a subfield of $\Omega$. It is complete, and it is henselian. So $h(A) \subseteq \bar A$.
2. If $A \subseteq B \subseteq \bar A$, then $\bar B = \bar A$.
3. Let $H$ be a henselian subfield of $\Omega$ with $A \subseteq H$. Then $h_H(A) = h(A)$.
4. $K_0$ is dense in $h(K_0)$. For each $y \in \Omega$ we have $\Lambda(y) = \sup_{b \in h(K_0)}\nu(y - b)$, and $\Lambda(y) = \infty$ if and only if $y \in \bar K_0$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean. Only part 1 is in Lean, for subfields of the Hahn field `HahnSeries ℝ k` with $\nu$ the order, as `Singularity.T5HenselInClosure.isHenselian_closureField` (the closure is henselian) and `Singularity.T5HenselInClosure.henselizationInClosure` ($h(A)$ lies in the closure) (tamnd/singularity-lean#1051). The closure is the subfield `Singularity.T5HenselInClosure.closureField`, and the completeness of $\Omega$ is `Singularity.T5HenselInClosure.exists_limit`. Parts 2 to 4 are not in Lean.

*Proof.* (1) Sums, products and inverses of nonzero limits of elements of $A$ are limits of elements of $A$, so $\bar A$ is a subfield. It is closed in the complete field $\Omega$, so it is complete. If $\nu$ is not trivial on $A$, then $\bar A$ is a complete valued field of rank one, and it is henselian by fact (b). If $\nu$ is trivial on $A$, let $(a_r)$ be a sequence in $A$ that converges to $c \in \Omega$. For large $r, s$ we have $\nu(a_r - a_s) > 0$, so $a_r = a_s$, because the values on $A^\times$ are $0$. So the sequence is eventually constant, $c \in A$, and $\bar A = A$. A field with the trivial valuation is henselian, because the trivial valuation has exactly one extension to each algebraic extension, the trivial one. So $\bar A$ is henselian in both cases, and Lemma 3.52.1 (1) gives $h(A) \subseteq \bar A$.

(2) We have $\bar A \subseteq \bar B$ because $A \subseteq B$. The set $\bar A$ is closed and contains $B$, so $\bar B \subseteq \bar A$.

(3) Apply Lemma 3.52.1 (3) to the inclusion $H \to \Omega$, which respects the valuations.

(4) The first claim is (M2) of Section 3.55 for the henselian field $\Omega$ of rank one. Let $b \in h(K_0)$. If $y = b$, then $y$ is a limit of elements of $K_0$ by the first claim, and both suprema are $\infty$. If $y \ne b$, there is $a \in K_0$ with $\nu(b - a) > \nu(y - b)$, and then $\nu(y - a) = \nu(y - b)$. So the two suprema are equal. The last claim is the definition of the closure. $\square$

**Lemma 3.57.2 ($p$-bases).** Let $F$ be a finitely generated field extension of $k$ with $\operatorname{trdeg}_kF = n$.

1. Let $y_1, \dots, y_j \in F$ be $p$-independent with $j < n$. Then there is $b \in F$ with $b \notin F^p(y)$. For each such $b$ the family $(y, b)$ is $p$-independent.
2. Let $z \in F^p(y)$, $c \in F^p(y)$ with $c \ne 0$, and $b \notin F^p(y)$. Then $z + cb \notin F^p(y)$.
3. Let $E \subseteq F$ be a subfield such that $F/E$ is finite and separable, and let $y_1, \dots, y_n \in E$ with $E = E^p(y)$. Then $F = F^p(y)$, so $y$ is a $p$-basis and a separating transcendence basis of $F/k$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) By Lemma 3.55.5 (1), $[F : F^p] = p^n$, and $[F^p(y) : F^p] = p^j < p^n$. So $F^p(y) \ne F$. Let $b \notin F^p(y)$. Since $b^p \in F^p$, the element $b$ is a root of $X^p - b^p = (X - b)^p$ over $F^p(y)$, so its minimal polynomial is $(X - b)^e$ with $1 < e \le p$. Its coefficient of $X^{e-1}$ is $-eb$, and it lies in $F^p(y)$. If $e < p$, then $e$ is a unit in $\mathbb{F}_p$, and $b \in F^p(y)$, which is false. So $e = p$, and $[F^p(y, b) : F^p] = p^{j+1}$.

(2) If $z + cb \in F^p(y)$, then $b = (z + cb - z)/c \in F^p(y)$, which is false.

(3) We have $E = E^p(y) \subseteq F^p(y)$. Let $\alpha \in F$. It is separable over $E$, so it is separable over $F^p(y)$. Its $p$-th power lies in $F^p$, so it is purely inseparable over $F^p(y)$. So $\alpha \in F^p(y)$. Lemma 3.55.5 (2) gives the last claim. $\square$

### The bound at the first level

**Lemma 3.57.3 (the first level).** Let $t \in \Omega$ be immediate over $K_0$, and let $\lambda = \Lambda(t)$.

1. $\lambda = \infty$ if and only if $t \in \bar K_0$.
2. Let $\lambda < \infty$. Then the supremum $\lambda$ is not attained, and $m \ge 2$. There are $a_r \in K_0$ for $r \ge 1$ such that $\nu(t - a_r)$ is strictly increasing with the limit $\lambda$. Each such sequence $(a_r)$ is pseudo Cauchy, with $\gamma_r = \nu(a_{r+1} - a_r) = \nu(t - a_r)$, and it has no limit in $k(x)^h$.
3. Let $\lambda < \infty$. Then $t$ is transcendental over $K_0$, and the system $((t, x_1, \dots, x_m), \nu)$ on $K_0(t)$ is analytically bounded (Definition 3.52.3), with the bound $C_0 = \lambda$ and $C_i = \nu(x_i) + \lambda - \nu(t)$ for $1 \le i \le m$.

Status: a result of this project, with cited input Lemma 3.52.12 ([Kap42] and [Kuh10], through Volume 5, Corollary 4.5.6). We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) This is Lemma 3.57.1 (4).

(2) Let $a_0 \in K_0$. Then $t \ne a_0$, because $\lambda < \infty$. The value $\nu(t - a_0)$ lies in $\Gamma$, because $K_0(t)/K_0$ is immediate. So $\nu(t - a_0) = w(n)$ for some $n \in \mathbb{Z}^m$. The residue of $(t - a_0)/x^n$ lies in the residue field $k$ of $K_0(t)$, and it is not $0$. Let $c \in k^\times$ be this residue. Then $\nu(t - a_0 - cx^n) > \nu(t - a_0)$, and $a_0 + cx^n \in K_0$. So no $a_0$ attains the supremum. If $m = 1$, then $\Gamma = \mathbb{Z}\nu(x_1)$ is discrete, and the set of the values $\nu(t - a)$ is a subset of $\Gamma$ that is bounded by $\lambda$. Such a set has a largest element, which is false. So $m \ge 2$. Since the supremum is not attained, there are $a_r \in K_0$ with $\nu(t - a_r)$ strictly increasing and with the limit $\lambda$. Then $\nu(t - a_{r+1}) > \nu(t - a_r)$ gives $\nu(a_{r+1} - a_r) = \nu(t - a_r)$. For $r < s < l$ we get in the same way $\nu(a_l - a_s) = \nu(t - a_s) > \nu(t - a_r) = \nu(a_s - a_r)$. So $(a_r)$ is pseudo Cauchy, with $\gamma_r = \nu(t - a_r)$. By fact (a), $k(x)^h$ is isomorphic over $K_0$ to $h(K_0)$, as valued fields. So it is enough to show that there is no limit $b \in h(K_0)$. Let $b \in h(K_0)$ be a limit, so that $\nu(b - a_r)$ is strictly increasing. As above, $\nu(b - a_r) = \nu(a_{r+1} - a_r) = \gamma_r$. So $\nu(t - b) \ge \min(\nu(t - a_r), \nu(a_r - b)) = \gamma_r$ for each $r$, and $\nu(t - b) \ge \lambda$. If $t = b$, then $t \in h(K_0) \subseteq \bar K_0$, and $\lambda = \infty$, which is false. So $\nu(t - b)$ is finite. By Lemma 3.57.1 (4) there is $a \in K_0$ with $\nu(b - a) > \nu(t - b)$. Then $\nu(t - a) = \nu(t - b) \ge \lambda$, so $a$ attains the supremum. This is false. So $(a_r)$ has no limit in $k(x)^h$.

(3) By part 2 the hypotheses of Lemma 3.52.12 hold for the sequence $(a_r)$, with $\Omega$ as the valued field extension and $t$ as the limit. Part 2 of Lemma 3.52.12 shows that $t$ is transcendental over $K_0$. Part 4 of Lemma 3.52.12 gives the bound. $\square$

### Perturbation inside the completion

In the next lemma we use the Setting of Section 3.52: $\zeta = (\zeta_0, \dots, \zeta_n)$ is algebraically independent over a field $k$, $E = k(\zeta)$ has a valuation $\nu$ of rank one, $L$ is a henselization of $E$, and $\hat L$ is the completion of $L$. We also use the maps $\sigma_z$ of Lemma 3.52.5.

**Lemma 3.57.4 (perturbation inside the completion).** Let $(\zeta, \nu)$ be analytically bounded with a bound $C$. Let $\zeta' \in \hat L^{n+1}$ with $\nu(\zeta'_i - \zeta_i) > C_i$ for each $i$, and let $M = k(\zeta')$. Then $\zeta'_0, \dots, \zeta'_n$ are algebraically independent over $k$, and $M$ is dense in $\hat L$: its closure $\bar M$ in $\hat L$ is $\hat L$.

Status: a result of this project, with cited input Section 3.52. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The algebraic independence is Lemma 3.52.5 (3) with $z = \zeta' - \zeta$. We use Lemma 3.57.1 with $\Omega = \hat L$, which is complete. For $y \in \hat L^{n+1}$ let $\delta(y) = \min_i(\nu(y_i - \zeta_i) - C_i)$ in $\mathbb{R} \cup \{\infty\}$.

Let $y \in \bar M^{n+1}$ with $0 < \delta(y) < \infty$, and let $\varepsilon = \delta(y)$. We show that there is $y^+ \in \bar M^{n+1}$ with $\delta(y^+) \ge 2\varepsilon$. Let $w = y - \zeta \in \hat L^{n+1}$. Then $\nu(w_i) > C_i$ for each $i$, and $\min_i(\nu(w_i) - C_i) = \varepsilon$. By Lemma 3.52.5 (2) and (4), $\sigma_w \colon \hat L \to \hat L$ is a homomorphism of fields with $\nu(\sigma_w(c)) = \nu(c)$, and $\sigma_w(L) = h_{\hat L}(k(\zeta + w)) = h_{\hat L}(k(y))$. The field $\bar M$ is henselian by Lemma 3.57.1 (1), and it contains $k(y)$. So $h_{\hat L}(k(y)) \subseteq \bar M$ by Lemma 3.52.1 (1), and $\sigma_w(L) \subseteq \bar M$. The map $\sigma_w$ is additive and $\nu(\sigma_w(c) - \sigma_w(c')) = \nu(c - c')$, so it is continuous. The field $L$ is dense in $\hat L$, and $\bar M$ is closed. So $\sigma_w(\hat L) \subseteq \bar M$. In particular $\sigma_w(w_i) \in \bar M$ for each $i$. Let $y^+_i = y_i - \sigma_w(w_i) \in \bar M$. Then $y^+_i - \zeta_i = w_i - \sigma_w(w_i)$, and Lemma 3.52.5 (1) gives $\nu(y^+_i - \zeta_i) \ge \nu(w_i) + \varepsilon$. So $\nu(y^+_i - \zeta_i) - C_i \ge \nu(w_i) - C_i + \varepsilon \ge 2\varepsilon$, and $\delta(y^+) \ge 2\varepsilon$.

Let $y^{(0)} = \zeta' \in M^{n+1}$, and let $\varepsilon_0 = \delta(\zeta') > 0$. If $\varepsilon_0 = \infty$, then $\zeta' = \zeta$. Otherwise we apply the step again and again. If some $y^{(j)}$ has $\delta(y^{(j)}) = \infty$, then $y^{(j)} = \zeta$ and we stop. Otherwise we get $y^{(j)} \in \bar M^{n+1}$ with $\delta(y^{(j)}) \ge 2^j\varepsilon_0$. So $\nu(y^{(j)}_i - \zeta_i) \ge C_i + 2^j\varepsilon_0$, and $y^{(j)}_i \to \zeta_i$. In each case $\zeta_i \in \bar M$, because $\bar M$ is closed. So $E = k(\zeta) \subseteq \bar M$. The field $E$ is dense in $\hat L$ (Setting of Section 3.52), so $\hat L = \bar E \subseteq \bar M \subseteq \hat L$. $\square$

Lemma 3.57.4 is the first step of the proof of Theorem 3.52.6, for elements $\zeta'$ of $\hat L$ in place of elements of $L$. In that proof the element $w$ lies in $L$, so the new element $y^+$ lies in the henselization of $k(\zeta')$. Here $w$ lies only in $\hat L$, so we get only the closure. The lemma does not say that $h_{\hat L}(k(\zeta')) = L$.

### The main theorem

**Theorem 3.57.5 (the complete case over the first level).** Let $(F, \nu)$ be a valued function field over $k$ with real values, let $x_1, \dots, x_m \in F$ have values that are linearly independent over $\mathbb{Q}$, let $K_0 = k(x)$, and let $\operatorname{trdeg}_kF = m + s$ with $s \ge 1$. Let $\Omega = \hat F$, and let $t_1 \in \hat F$ be immediate over $K_0$. Let $E_1 = K_0(t_1)$ and $\lambda = \Lambda(t_1)$. Assume that $F \subseteq \bar E_1$. Then:

1. $\hat F = \bar E_1$, $\Gamma_F = \Gamma$, and the residue field of $F$ is $k$. The family $x_1, \dots, x_m$ is $p$-independent in $F$, and it is a part of a $p$-basis of $F$.
2. Let $\lambda = \infty$. Then $F \subseteq \bar K_0$, and $F^h = h(k(x, b))$ for each $p$-basis $(x, b) = (x_1, \dots, x_m, b_1, \dots, b_s)$ of $F$.
3. Let $\lambda < \infty$. Then there is $z \in F$ with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$. For each such $z$ the family $(x, z)$ is a part of a $p$-basis $(x, z, s_2, \dots, s_s)$ of $F$, and for each such $p$-basis $F^h = h(k(x, z, s_2, \dots, s_s))$. If $t_1 \in F$ and $t_1 \notin F^p(x)$, then $z = t_1$ is allowed.
4. $F$ is henselian rational over $k$ (Definition 2.6.2): there is a transcendence basis $T \subset F$ of $F/k$ such that $F$ lies in the henselization of $k(T)$.

Status: a result of this project, with cited input Sections 3.45, 3.52 and 3.55. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal. Part 4 in the case $\lambda = \infty$ is known in substance: then $F$ lies in the completion of the Abhyankar field $K_0$, and [KK09, Theorem 1.5] applies (see the remark below).

This statement is not in Lean in this form. Part 4, in the form with $t_1 \in F$ and $k(x, t_1)$ dense in $F$, is the Lean statement `Singularity.T4Assembly.HenselianRationalCompleteFirstLevel`. It says that $F$ has a $p$-basis $B$ such that $F$ lies in the henselization of $k(B)$. `Singularity.T4Final.henselianRationalCompleteFirstLevel_holds` proves it for each prime $p$ (Theorem 8.10.4, tamnd/singularity-lean#777). In the closure form, with $t_1$ in a valued field over $F$, part 4 is `Singularity.T4ClosureForm.HenselianRationalCompleteFirstLevelClosure`, and `Singularity.T4ClosureForm.henselianRationalCompleteFirstLevelClosure_holds` proves it (tamnd/singularity-lean#768, box A4). The case of $\hat F$ is the form with $t_1 \in \hat F$. Section 8.10 gives the Lean names of the steps of the proof.

*Proof.* Step 1 (the value group). The set $\bar E_1$ is closed in $\hat F$ and contains $F$, and $F$ is dense in $\hat F$. So $\hat F = \bar E_1$. So $E_1$ is dense in $\hat F$, and $\hat F/E_1$ is immediate by Lemma 3.45.5 (2). The extension $E_1/K_0$ is immediate by hypothesis. We have $K_0 \subseteq F \subseteq \hat F$, so $\Gamma \subseteq \Gamma_F \subseteq \Gamma_{\hat F} = \Gamma$, and in the same way the residue field of $F$ is $k$.

Step 2 ($p$-independence). The values $\nu(x_1), \dots, \nu(x_m)$ are a basis of $\Gamma_F = \Gamma$. So their classes are a basis of $\Gamma_F/p\Gamma_F \cong (\mathbb{Z}/p\mathbb{Z})^m$. By Lemma 3.55.4 the family $x$ is $p$-independent in $F$, and by Lemma 3.55.5 (3) it is a part of a $p$-basis. This proves part 1.

Step 3 (the Krasner step). Let $y = (y_1, \dots, y_{m+s})$ be a $p$-basis of $F$ such that $k(y)$ is dense in $\hat F$. We show that $F^h = h(k(y))$. By Lemma 3.55.5 (2), $y$ is a separating transcendence basis of $F/k$, so $F/k(y)$ is finite and separable. Let $N = h(k(y))$. The field $F^h$ is henselian and contains $k(y)$, so $N \subseteq F^h$ by Lemma 3.52.1 (1). The compositum $F.N$ in $F^h$ is finite over $N$, so it is henselian by fact (b). It contains $F$, so $F^h \subseteq F.N$ by Lemma 3.52.1 (0) and (1). So $F^h = F.N$, and $F^h/N$ is finite and separable, because $F$ is generated over $k(y) \subseteq N$ by separable elements. The closure of $N$ in $\hat F$ contains the closure of $k(y)$, which is $\hat F$. So $N$ is dense in $F^h$. The field $N$ has rank one. Lemma 3.45.11 with $K = N$ gives an embedding $\tau$ of $F^h$ in $N^h$ over $N$. Since $N$ is henselian, $N^h = N$, so $\tau$ is an embedding of $F^h$ in $N$ over $N$. It is $N$-linear and injective, so $[F^h : N] \le [N : N] = 1$, and $F^h = N$.

Step 4 (the case $\lambda = \infty$). By Lemma 3.57.3 (1), $t_1 \in \bar K_0$. So $K_0 \subseteq E_1 \subseteq \bar K_0$, and Lemma 3.57.1 (2) gives $\bar E_1 = \bar K_0$. So $F \subseteq \bar K_0$, and $\bar K_0 = \hat F$. Let $(x, b)$ be a $p$-basis of $F$. Then $K_0 \subseteq k(x, b)$, so $k(x, b)$ is dense in $\hat F$, and Step 3 gives $F^h = h(k(x, b))$. This proves part 2.

Step 5 (the case $\lambda < \infty$). By Lemma 3.57.3 (3), $t_1$ is transcendental over $K_0$, and $((t_1, x), \nu)$ is analytically bounded on $E_1$ with the bound $C_0 = \lambda$ and $C_i = \nu(x_i) + \lambda - \nu(t_1)$. We use the Setting of Section 3.52 with $\zeta = (t_1, x_1, \dots, x_m)$, $n = m$, $E = E_1$ and $L = h(E_1)$. The closure of $L$ in $\hat F$ is $\bar E_1 = \hat F$ by Lemma 3.57.1 (1) and (2) and Step 1. So we can take $\hat L = \hat F$.

First, $z$ exists. The field $F$ is dense in $\hat F$, so there is $z_0 \in F$ with $\nu(z_0 - t_1) > \lambda$. If $z_0 \notin F^p(x)$, let $z = z_0$. Otherwise, Lemma 3.57.2 (1) with $j = m < m + s$ gives $b \in F$ with $b \notin F^p(x)$. The group $\Gamma$ is not bounded above, so there is $n \in \mathbb{Z}^m$ with $w(n) + \nu(b) > \lambda$. Let $z = z_0 + x^nb$. Then $\nu(z - t_1) \ge \min(\nu(z_0 - t_1), w(n) + \nu(b)) > \lambda$, and $z \notin F^p(x)$ by Lemma 3.57.2 (2) with $c = x^n \in F^p(x)$.

Next, let $z \in F$ with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$. By Lemma 3.57.2 (1) the family $(x, z)$ is $p$-independent, and by Lemma 3.55.5 (3) it is a part of a $p$-basis $y = (x, z, s_2, \dots, s_s)$. Let $\zeta' = (z, x_1, \dots, x_m) \in \hat L^{m+1}$. Then $\nu(\zeta'_0 - \zeta_0) = \nu(z - t_1) > \lambda = C_0$, and $\zeta'_i - \zeta_i = 0$ for $i \ge 1$. Lemma 3.57.4 shows that $k(x, z)$ is dense in $\hat F$. So $k(y)$ is dense in $\hat F$, and Step 3 gives $F^h = h(k(y))$. If $t_1 \in F \setminus F^p(x)$, then $\nu(t_1 - t_1) = \infty > \lambda$, so $z = t_1$ is allowed. This proves part 3.

Step 6 (part 4). In both cases we have a $p$-basis $y$ of $F$ with $F \subseteq F^h = h(k(y))$. The family $y$ is a transcendence basis of $F/k$ (Lemma 3.55.5 (2)), and $h(k(y))$ is a henselization of $k(y)$ (fact (a)). So $F$ lies in the henselization of $k(y)$, with $T = y$. $\square$

*Remark (relation to [KK09]).* If $\lambda = \infty$, then $F$ lies in the completion of $K_0$, and $K_0$ is a subfunction field on which $\nu$ is an Abhyankar valuation. So $(F, \nu)$ is in the complete case of Section 2.7, and [KK09, Theorem 1.5] (Theorem 2.7.7) gives local uniformization. If $\lambda < \infty$, then $F$ does not lie in the completion of $K_0$: otherwise $\hat F = \bar K_0$, and $t_1 \in \bar K_0$, so $\lambda = \infty$ by Lemma 3.57.3 (1). So Theorem 2.7.7 does not apply with $F_0 = K_0$. The field $E_1$ has transcendence degree $m + 1$ and a value group of rational rank $m$, so $\nu$ is not an Abhyankar valuation on $E_1$. We did not study other Abhyankar subfields of $F$, and we do not claim that $(F, \nu)$ is outside the complete case. Proposition 2.7.9 (2) shows that a field outside the complete case has an element with a finite distance to $K_0$. It does not show the converse. For $m = 2$ and $s = 2$ the fields of Theorem 3.57.5 have transcendence degree 4 and the value group $\Gamma \cong \mathbb{Z}^2$, so they are in the row $(2, 2)$ of the table of Section 2.7. If such a field is not in the complete case, then it is a field of kernel K3 (Conjecture 2.7.12), and Corollary 3.57.6 gives local uniformization for it. We do not know if such a field exists, so we do not claim a new case of a kernel.

**Corollary 3.57.6 (the property M).** In the situation of Theorem 3.57.5, M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project, with cited input Theorems 3.45.12 and 3.47.2. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean in this form. Its form with $t_1 \in F$ and $k(x, t_1)$ dense in $F$ is Corollary 8.1.3. Lean states it as `Singularity.PropertyMCompleteFirstLevel` and `Singularity.LocalUniformizationCompleteFirstLevel`. `Singularity.T4Final.propertyMCompleteFirstLevel_holds` and `Singularity.T4Final.localUniformizationCompleteFirstLevel_holds` prove them for each prime $p$, with no hypothesis other than the hypotheses of Corollary 8.1.3 (Theorem 8.10.4, tamnd/singularity-lean#777). The form with $t_1 \in \hat F$ is box A4 of tamnd/singularity-lean#676. Lean states it in a closure form, with $t_1$ in a valued field over $F$ (`Singularity.T4ClosureForm.PropertyMCompleteFirstLevelClosure` and `Singularity.T4ClosureForm.LocalUniformizationCompleteFirstLevelClosure`, tamnd/singularity-lean#768), and `Singularity.T4Final.propertyMCompleteFirstLevelClosure_holds` and `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds` prove it for each prime $p$ (tamnd/singularity-lean#777).

*Proof.* If $\lambda = \infty$, let $(x, b)$ be a $p$-basis of $F$ (Theorem 3.57.5 (1)), and let $z = b_1$ and $(s_2, \dots, s_s) = (b_2, \dots, b_s)$. If $\lambda < \infty$, let $z$ and $(s_2, \dots, s_s)$ be as in Theorem 3.57.5 (3). Let $E' = k(x, z)$. In both cases $k(x, z)$ is dense in $\hat F$: for $\lambda = \infty$ because $K_0 \subseteq E'$ and $\bar K_0 = \hat F$, and for $\lambda < \infty$ by Step 5 of the proof of Theorem 3.57.5.

The field $E'$ is in Setting RF (Definition 3.46.1), with $u = x$ and $y = z$. Indeed $z$ is a member of a separating transcendence basis of $F/k$, so it is transcendental over $K_0$. The valuation is trivial on $k$, and its value group is $\Gamma$, which is not $0$ and lies in $\mathbb{R}$, so it has rank one. The residue field of $E'$ lies between $k$ and the residue field $k$ of $F$, so it is $k$. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. Theorem 3.47.2 (3) gives M($E'$).

We apply Theorem 3.45.12 to $F$ and $E'$. The field $F$ is a valued function field over $k$ of rank one (Theorem 3.57.5 (1)). Hypothesis 1: $E'$ is dense in $F$, because its closure is $\hat F$. Hypothesis 2: the elements $s_2, \dots, s_s$ are algebraically independent over $E'$, and $F$ is a finite separable extension of $E'(s_2, \dots, s_s) = k(x, z, s_2, \dots, s_s)$, because $(x, z, s_2, \dots, s_s)$ is a separating transcendence basis of $F/k$ (Lemma 3.55.5 (2)). Hypothesis 3 is M($E'$). Theorem 3.45.12 gives M($F$) and local uniformization. $\square$

If $m + s \le 3$, then M($F$) is already Theorem 3.48.7. So the corollary adds fields to Theorem 3.48.7 only for $\operatorname{trdeg}_kF = m + s \ge 4$, and among these only in the case $\lambda < \infty$, which the remark after Theorem 3.57.5 does not cover.

### Two levels

The next step is a field $F$ whose elements of the second level lie in the closure of $E_1$, but which is only a finite separable extension of a field $E_1(t_2, \dots, t_s)$. We reduce it to Theorem 3.57.5. In the case $\lambda = \infty$ this works without a new hypothesis. In the case $\lambda < \infty$ we need a statement on the fields of transcendence degree $m + 1$. We state it as Hypothesis 3.57.7, and it holds by Theorem 4.1.2, part 1.

**Hypothesis 3.57.7 (H1).** Let $m \ge 2$. Let $(F', \nu)$ be a valued function field over $k$ with real values, with $x_1, \dots, x_m \in F'$ as in the Setting. Let $t \in F'$ be immediate over $K_0$ with $\Lambda(t) < \infty$. Assume that $F'$ is a finite separable extension of $k(x, t)$ and that $F'/K_0$ is immediate. Then there is $V \in F'^h$, immediate over $K_0$, such that $h_{F'^h}(k(x, V)) = F'^h$.

Status: holds by Theorem 4.1.2, part 1. So it has the reading status of that theorem: it rests on [Kuh10], Theorem 1.1, through Volume 5, Corollary 4.5.6, and its proof was read only inside the project. We keep the label of a hypothesis, so that the numbers of this section do not change. Section 9.65 records the proof.

This statement is not in Lean.

*Proof.* Let $\Omega$ be the completion of $F'$. By Lemma 3.57.3 (3), $t$ is transcendental over $K_0$, so it is transcendental over $K^h = k(x)^h$, which is algebraic over $K_0$. The extension $k(x, t)/K_0$ is immediate, because $F'/K_0$ is immediate. So $K^h(t)/K^h$ is immediate (the remark after Theorem 4.1.2). By Lemma 4.5.1, $\operatorname{dist}(t, K^h) = \operatorname{dist}(t, K_0) = \Lambda(t) < \infty$. The extension $F'/k(x, t)$ is finite, separable and immediate, because $F'/K_0$ is immediate. So the hypotheses of Theorem 4.1.2 hold, with $m \ge 2$. Part 1 of that theorem gives $V \in F'^h$ with $F'^h = k(x, V)^h$. So $F'^h$ is a henselization of $k(x, V)$, and $h_{F'^h}(k(x, V)) = F'^h$ by Lemma 3.52.1 (0). The field $K_0(V)$ lies in $F'^h$, which is immediate over $F'$ (Theorem 4.2.11, part 2) and so over $K_0$. So $V$ is immediate over $K_0$. Chapter 4 does not use this section, so the argument is not circular. $\square$

The fields $F'$ of Hypothesis 3.57.7 are in the Setting of Section 3.50, with $\Gamma_{F'} = \Gamma$. Corollary 3.57.11 (2) with $F = F_1 = F'$ gives M($F'$) and local uniformization, and Theorem 4.1.2, part 3, gives them directly. For $m = 3$ the fields $F'$ have transcendence degree 4, the value group $\Gamma \cong \mathbb{Z}^3$, and an element $t$ with a finite distance to $K_0$, as in the row $(3, 1)$ of the table of Section 2.7. Such fields were candidates for kernel K1 (Conjecture 2.7.10). Theorem 4.1.2 gives M for all of them, so they are no longer open cases. By Proposition 3.50.7, M($F'$) gives elements $x', t'$ of $F'$ with $F' \subseteq h(k(x', t'))$. Hypothesis 3.57.7 asks for more, because it keeps the elements $x$, and it asks for less, because $V$ need not lie in $F'$.

**Theorem 3.57.8 (two levels).** Let $(F, \nu)$ be a valued function field over $k$ with real values, let $x_1, \dots, x_m \in F$ be as in the Setting, let $K_0 = k(x)$, and let $\Omega = \hat F$. Assume that $F/K_0$ is immediate. Let $s \ge 2$, let $t_1 \in F$ be transcendental over $K_0$ and immediate over $K_0$, and let $E_1 = K_0(t_1)$ and $\lambda = \Lambda(t_1)$. Let $t_2, \dots, t_s \in F$ be algebraically independent over $E_1$, with $t_j \in \bar E_1$ for each $j$. Let $E = E_1(t_2, \dots, t_s)$, and assume that $F/E$ is finite and separable. Let $K_1 = h(E_1)$.

1. There is $\beta \in F^h$, separable algebraic over $K_1$, such that $F^h = h(E)(\beta)$. The field $F' = E_1(\beta)$ is a valued function field over $k$, it is a finite separable extension of $E_1$, $F'/K_0$ is immediate, and $h(F') = K_1(\beta)$.
2. Let $\lambda = \infty$. Then $F^h = h(E)$, $F \subseteq \bar K_0$, and $F$ lies in the henselization of $k(x, t_1, \dots, t_s)$. So $F$ is henselian rational, M($F$) holds, and $\nu$ has local uniformization.
3. Let $\lambda < \infty$. Then there is $V \in F^h$, algebraic over $E_1$ and immediate over $K_0$, with $\Lambda(V) < \infty$, $F \subseteq \overline{K_0(V)}$ and $F^h = h(k(x, V, t_2, \dots, t_s))$. Theorem 3.57.5 and Corollary 3.57.6 apply with $V$ in place of $t_1$. So $F$ is henselian rational, M($F$) holds, and $\nu$ has local uniformization.

Status: a result of this project, with cited input Sections 3.45, 3.52 and 3.55. Part 3 uses Hypothesis 3.57.7, which holds by Theorem 4.1.2, part 1. So part 3 rests on Theorem 4.1.2 and has its reading status. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal. Part 2 is known in substance, because $F$ lies in the completion of $K_0$ and [KK09, Theorem 1.5] applies.

This statement is not in Lean.

*Proof.* Step 1 (the field $N$). Let $N = h(E)$. We have $E_1 \subseteq E \subseteq \bar E_1$, so $\bar E = \bar E_1$ by Lemma 3.57.1 (2), and $N \subseteq \bar E_1$ by Lemma 3.57.1 (1). Also $E_1 \subseteq K_1 \subseteq \bar E_1$, so $\bar K_1 = \bar E_1$. As in Step 3 of the proof of Theorem 3.57.5, $N \subseteq F^h$, $F^h = F.N$, and $F^h/N$ is finite and separable.

Step 2 (the Krasner step). Let $\alpha$ be a primitive element of $F^h/N$, let $f = X^d + \sum_{i < d}f_iX^i \in N[X]$ be its minimal polynomial, and let $\bar\Omega$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$ (fact (b)). If $d = 1$, let $\beta = 0$. Let $d \ge 2$. The roots $\alpha' \ne \alpha$ of $f$ in $\bar\Omega$ are finite in number, so $\rho = \max_{\alpha'}\nu(\alpha - \alpha')$ is a real number. Let $\sigma$ be the number of Lemma 3.55.1 for $f$, $\alpha$ and $\rho$. The coefficients $f_i$ lie in $N \subseteq \bar K_1$, so there are $g_i \in K_1$ with $\nu(g_i - f_i) > \sigma$. Let $g = X^d + \sum_{i < d}g_iX^i \in K_1[X]$. By Lemma 3.55.1, $g$ has a root $\beta \in \bar\Omega$ with $\nu(\alpha - \beta) > \rho$. The element $\alpha$ is separable over $N$, and $\beta$ is algebraic over $N$, so fact (c) with $H = N$ gives $N(\alpha) \subseteq N(\beta)$. Since $[N(\beta) : N] \le d = [N(\alpha) : N]$, we get $N(\beta) = N(\alpha) = F^h$. So $\beta \in F^h$, $F^h = N(\beta)$, and $\beta$ is algebraic over $K_1$.

Step 3 ($\beta$ is separable over $K_1$). Let $e \ge 0$ be such that $\gamma = \beta^{p^e}$ is separable over $K_1$. The elements $t_2, \dots, t_s$ are algebraically independent over $E_1$, and $K_1(\gamma)$ is algebraic over $E_1$, so they are algebraically independent over $K_1(\gamma)$. The field $N$ is separable algebraic over $E$ (fact (a)), so $N(\gamma)$ is separable algebraic over $K_1(\gamma)(t_2, \dots, t_s)$, which contains $E$. So $N(\gamma)$ is separably generated over $K_1(\gamma)$, and the extension $N(\gamma)/K_1(\gamma)$ is separable. The element $\beta$ lies in $F^h$, so it is separable over $N$ and over $N(\gamma)$. It is also purely inseparable over $N(\gamma)$, because $\beta^{p^e} = \gamma$. So $\beta \in N(\gamma)$. In a separable extension $N(\gamma)/K_1(\gamma)$, an element whose $p^e$-th power lies in $K_1(\gamma)$ lies in $K_1(\gamma)$, because $N(\gamma)$ and $K_1(\gamma)^{1/p}$ are linearly disjoint over $K_1(\gamma)$, and we apply this $e$ times. So $\beta \in K_1(\gamma)$, and $\beta$ is separable over $K_1$.

Step 4 (the field $F'$). The field $K_1$ is separable algebraic over $E_1$, so $\beta$ is separable algebraic over $E_1$, and $F' = E_1(\beta)$ is a finite separable extension of $E_1$. It is finitely generated over $k$. It lies between $K_0$ and $F^h$, and $F^h/K_0$ is immediate (fact (a) and the hypothesis), so $F'/K_0$ is immediate. The field $K_1(\beta)$ is finite over the henselian field $K_1$, so it is henselian by fact (b), and it contains $F'$. So $h(F') \subseteq K_1(\beta)$ by Lemma 3.52.1 (1). Conversely $h(F')$ contains $h(E_1) = K_1$ and $\beta$. So $h(F') = K_1(\beta)$. This proves part 1.

Step 5 (the case $\lambda = \infty$). We apply Proposition 3.55.3 to $F'$, with $t = t_1$. Its hypotheses hold: $t_1$ is transcendental over $K_0$ with $\Lambda(t_1) = \infty$, $F'/E_1$ is finite and separable, and $F'/K_0$ is immediate. Part 2 of Proposition 3.55.3 gives $h_{F'^h}(E_1) = F'^h$ for a henselization $F'^h$ of $F'$. By fact (a) there is an embedding $\varphi \colon F'^h \to \hat F$ over $F'$ that respects the valuations, and its image is $h(F')$. Lemma 3.52.1 (3) gives $\varphi(h_{F'^h}(E_1)) = h(E_1) = K_1$. So $h(F') = \varphi(F'^h) = K_1$, and $\beta \in K_1 \subseteq N$. So $F^h = N(\beta) = N = h(E)$. The family $(x, t_1, \dots, t_s)$ is a transcendence basis of $F/k$, so $F$ is henselian rational. By Lemma 3.57.3 (1), $t_1 \in \bar K_0$, so $\bar E_1 = \bar K_0$ and $F \subseteq F^h = N \subseteq \bar K_0$. So $F \subseteq \bar E_1$, and Corollary 3.57.6 gives M($F$) and local uniformization. This proves part 2.

Step 6 (the case $\lambda < \infty$). By Lemma 3.57.3 (2), $m \ge 2$. The field $F'$ and $t = t_1$ satisfy the hypotheses of Hypothesis 3.57.7, which holds by Theorem 4.1.2, part 1. So there is $V_0 \in F'^h$ with $h_{F'^h}(k(x, V_0)) = F'^h$. Let $\varphi \colon F'^h \to \hat F$ be the embedding over $F'$ of fact (a), as in Step 5. Its image is $h(F') = K_1(\beta)$. Let $V = \varphi(V_0) \in K_1(\beta) \subseteq F^h$. By Lemma 3.52.1 (3), $h(k(x, V)) = \varphi(F'^h) = K_1(\beta)$. The element $V$ lies in $F^h$, which is immediate over $K_0$, so $V$ is immediate over $K_0$, and $V$ is algebraic over $E_1$. The field $\overline{k(x, V)}$ is henselian (Lemma 3.57.1 (1)), so it contains $h(k(x, V)) = K_1(\beta)$. It is closed, so it contains $\bar K_1 = \bar E_1$, which contains $N$. So it contains $N(\beta) = F^h$, and $F \subseteq \overline{K_0(V)}$. If $\Lambda(V) = \infty$, then $\overline{K_0(V)} = \bar K_0$ by Lemma 3.57.3 (1) and Lemma 3.57.1 (2), so $t_1 \in F \subseteq \bar K_0$ and $\lambda = \infty$, which is false. So $\Lambda(V) < \infty$. Let $N' = h(k(x, V, t_2, \dots, t_s)) \subseteq F^h$. It contains $h(k(x, V)) = K_1(\beta)$, so it contains $E_1$, $\beta$ and $t_2, \dots, t_s$. So it contains $E$, it contains $N = h(E)$ by Lemma 3.52.1 (1), and it contains $N(\beta) = F^h$. So $F^h = N'$. The hypotheses of Theorem 3.57.5 hold with $V$ in place of $t_1$: $V \in \hat F$ is immediate over $K_0$, and $F \subseteq \overline{K_0(V)}$. So Theorem 3.57.5 (4) and Corollary 3.57.6 give the last claims. $\square$

In part 3 the element $V$ need not lie in $F$, so $(x, V, t_2, \dots, t_s)$ is not a transcendence basis of $F/k$ in the sense of Definition 2.6.2. Theorem 3.57.5 (3) gives a transcendence basis $(x, z, s_2, \dots, s_s)$ in $F$. The next two propositions show why the proof goes through the closure and Theorem 3.57.5, and not through Theorem 3.52.6 with the system $(t_2, V, x)$.

**Proposition 3.57.9 (no bound for the second level).** Let $V, t_2 \in \Omega$ be such that $V, t_2, x_1, \dots, x_m$ are algebraically independent over $k$, and $t_2 \in \overline{k(x, V)}$. Then the system $((t_2, V, x_1, \dots, x_m), \nu)$ on $k(t_2, V, x)$ is not analytically bounded. This holds for $V$ and $t_2$ as in Theorem 3.57.8 (3).

Status: a result of this project, with cited input Remark 3.52.7. We do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Apply Remark 3.52.7 with $n = m + 1$, $\zeta_0 = t_2$ and $(\zeta_1, \dots, \zeta_n) = (V, x_1, \dots, x_m)$. Its hypothesis is that $\zeta_0$ lies in the closure of $k(\zeta_1, \dots, \zeta_n)$ in the completion of $k(\zeta)$. This completion is the closure of $k(\zeta)$ in $\Omega$, so the hypothesis holds. In Theorem 3.57.8 (3) we have $t_2 \in \bar E_1 \subseteq \overline{k(x, V)}$ by Step 6 of its proof. The element $V$ is transcendental over $K_0$ by Lemma 3.57.3 (3), because $\Lambda(V) < \infty$. The element $V$ is algebraic over $E_1$. If $t_2$ were algebraic over $k(x, V)$, then it would be algebraic over $E_1$, which is false. So $V, t_2, x_1, \dots, x_m$ are algebraically independent. $\square$

**Proposition 3.57.10 (the naive choice).** Let $t_1, t_2 \in \Omega$ be such that $x_1, \dots, x_m, t_1, t_2$ are algebraically independent over $k$, and $t_1 \in \overline{k(x, t_2)}$. Let $B \in \mathbb{R}$. Then there is $a \in k(x, t_2)$ such that $V' = t_1^p + a$ satisfies $\nu(V' - t_1) > B$, $k(x, V', t_2) = k(x, t_1^p, t_2)$, and $t_1 \notin h(k(x, V', t_2))$.

Status: a result of this project. We do not claim that it is new. The proof is new, and it is not yet in a journal. It is the argument of Remark 3.52.7.

This statement is not in Lean.

*Proof.* The closure $\overline{k(x, t_2)}$ is a field (Lemma 3.57.1 (1)), so it contains $t_1 - t_1^p$. So there is $a \in k(x, t_2)$ with $\nu(a - (t_1 - t_1^p)) > B$. Then $V' - t_1 = a - (t_1 - t_1^p)$, so $\nu(V' - t_1) > B$. Since $a \in k(x, t_2)$, we have $k(x, V', t_2) = k(x, t_1^p, t_2)$. The element $t_1$ is purely inseparable of degree $p$ over $k(x, t_1^p, t_2)$, because $x, t_1, t_2$ are algebraically independent. The field $h(k(x, V', t_2))$ is separable algebraic over $k(x, V', t_2)$ (fact (a)). So $t_1 \notin h(k(x, V', t_2))$. $\square$

Proposition 3.57.10 says only that these elements $V'$ do not give a henselization that contains $t_1$. It says nothing on the property M. In Theorem 3.57.5 (3) such an element $V'$ can still be the element $z$, with another completion of $(x, z)$ to a $p$-basis (Example 3.57.14).

### Finitely generated value groups

**Corollary 3.57.11 (a field in the completion of a field of the Setting).** Let $(F, \nu)$ be a valued function field over $k$ with real values and the residue field $k$. Let $F_1 \subseteq F$ be a subfield with $\operatorname{trdeg}_kF_1 = m + 1$ whose value group is finitely generated of rational rank $m$, and assume that $F \subseteq \overline{F_1}$ in $\Omega = \hat F$. Then $\Gamma_F = \Gamma_{F_1} \cong \mathbb{Z}^m$, and there are $x_1, \dots, x_m, t \in F_1$ as in Proposition 3.55.7 (2).

1. If $\Lambda(t) = \infty$, then Theorem 3.57.5 applies to $F$ with $t_1 = t$. So $F$ is henselian rational, M($F$) holds, and $\nu$ has local uniformization.
2. If $\Lambda(t) < \infty$, then Theorem 3.57.5 applies to $F$ with $t_1 = V$ for an element $V \in \hat F$, and the same conclusions hold.

Status: a result of this project, with cited input Sections 3.55 and 3.45. Part 2 uses Hypothesis 3.57.7 for $F' = F_1$, which holds by Theorem 4.1.2, part 1. So part 2 rests on Theorem 4.1.2 and has its reading status. We do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $s = \operatorname{trdeg}_kF - m$. Then $s \ge 1$, because $F_1 \subseteq F$. The field $F_1$ is finitely generated over $k$, because it is a subfield of a finitely generated extension. By Lemma 3.45.5 (2) for the dense subfield $F_1$ of $F$, we have $\Gamma_F = \Gamma_{F_1}$, and the residue field of $F_1$ is $k$. So $\nu$ has rank one on $F_1$, and $F_1$ is in the Setting of Section 3.50. By Lemma 3.55.6 (4), $\Gamma_{F_1} \cong \mathbb{Z}^m$. Proposition 3.55.7 (2) gives $x_1, \dots, x_m \in F_1$ whose values are a basis of $\Gamma_{F_1}$, and $t \in F_1$ such that $(x, t)$ is a $p$-basis of $F_1$, $F_1/k(x, t)$ is finite and separable, and $F_1/k(x)$ and $k(x, t)/k(x)$ are immediate. So $t$ is immediate over $K_0 = k(x)$, and $\Gamma = \Gamma_{F_1}$.

(1) Proposition 3.55.3 (3) shows that $K_0$ is dense in $F_1$. So $F \subseteq \overline{F_1} = \bar K_0 = \overline{K_0(t)}$, and Theorem 3.57.5 applies with $t_1 = t$. Corollary 3.57.6 gives M($F$) and local uniformization.

(2) By Lemma 3.57.3 (2), $m \ge 2$. Hypothesis 3.57.7 for $F' = F_1$ and $t$, which holds by Theorem 4.1.2, part 1, gives $V_0 \in F_1^h$ with $h_{F_1^h}(k(x, V_0)) = F_1^h$. Let $\varphi \colon F_1^h \to \hat F$ be the embedding over $F_1$ of fact (a), and let $V = \varphi(V_0)$. By Lemma 3.52.1 (3), $h(k(x, V)) = h(F_1)$, which contains $F_1$. So $F_1 \subseteq \overline{k(x, V)}$ by Lemma 3.57.1 (1), and $F \subseteq \overline{F_1} \subseteq \overline{K_0(V)}$. The element $V$ lies in $h(F_1)$, which is immediate over $K_0$. So Theorem 3.57.5 applies with $t_1 = V$, and Corollary 3.57.6 gives M($F$) and local uniformization. $\square$

### Examples

**Example 3.57.12 (elements of two levels).** Let $k = \bar{\mathbb{F}}_p$, let $\Gamma_H = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, and let $H = k((x^{\Gamma_H}))$ be the field of Hahn of Section 3.54, with the valuation $\nu$ given by the least exponent. It is complete and henselian (Lemma 3.54.1 (1)). Let $m = 2$, $x_1 = x^1$ and $x_2 = x^{\sqrt{2}}$. Then $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt{2}$ are linearly independent over $\mathbb{Q}$, $K_0 = k(x_1, x_2) \subseteq H$, and $\Gamma = \Gamma_H$. Let $n_s$ and $a_r$ be as in Example 3.52.16, so $w(n_s) = 1 - (\sqrt{2} - 1)^s$, and let
$$t_1 = \sum_{s \ge 1}x^{w(n_s)} \in H.$$

Its support is a strictly increasing sequence, so it is well ordered, and $t_1 \in H$. We have $\nu(t_1) = w(n_1) = 2 - \sqrt{2} \approx 0.585786$, and $\nu(t_1 - a_r) = w(n_{r+1}) = 1 - (\sqrt{2} - 1)^{r+1}$. For $r = 1, 2, 3, 4$ these values are about $0.828427$, $0.928932$, $0.970563$ and $0.987807$. They increase strictly, so $t_1$ is a limit of $(a_r)$. By Example 3.52.16 the sequence $(a_r)$ has no limit in $k(x)^h$, and $\lim_r\gamma_r = 1$. So Lemma 3.52.12 applies with $\Omega = H$: $t_1$ is transcendental over $K_0$, and $E_1 = K_0(t_1)$ is immediate over $K_0$ (part 5). We have $\Lambda(t_1) = 1$. Indeed $\Lambda(t_1) \ge \lim_r\nu(t_1 - a_r) = 1$. If $a \in K_0$ had $\nu(t_1 - a) \ge 1$, then $\nu(a - a_r) = \nu(t_1 - a_r)$ would increase strictly, and $a$ would be a limit of $(a_r)$ in $K_0$, which is false. By Lemma 3.57.3 (3) the system $((t_1, x_1, x_2), \nu)$ has the bound $C = (1, \sqrt{2}, 2\sqrt{2} - 1)$, as in Example 3.52.16.

Let $u = x_1t_1$, so $\nu(u) = 3 - \sqrt{2} \approx 1.585786 > 0$. Let $c = (c_j)_{j \ge 1}$ with $c_1 = 1$ and $c_j \in \{0, 1\}$, and let $\varphi_c(T) = \sum_{j \ge 1}c_jT^j \in \mathbb{F}_p[[T]]$. Let $\psi_c \in \mathbb{F}_p[[T]]$ be its inverse for the composition, which exists because $c_1 = 1$. For a series $g \in k[[T]]$ the sum $g(u) = \sum_jg_ju^j$ converges in $H$, because $\nu(u) > 0$, and the map $g \mapsto g(u)$ is a ring homomorphism that is continuous for the $T$-adic topology. Let $t_2 = \varphi_c(u)$. Then $\nu(t_2) = \nu(u) = 3 - \sqrt{2}$, and $\psi_c(t_2) = (\psi_c \circ \varphi_c)(u) = u$. So:

- $t_2$ is a limit of the partial sums of $\varphi_c(u)$, which lie in $E_1$. So $t_2 \in \bar E_1$.
- $t_1 = \psi_c(t_2)/x_1$ is a limit of elements of $k(x, t_2)$. So $t_1 \in \overline{k(x, t_2)}$.

The map $c \mapsto t_2$ is injective. Indeed, if $c \ne c'$ and $j$ is the least index with $c_j \ne c'_j$, then $\nu(\varphi_c(u) - \varphi_{c'}(u)) = j\nu(u) < \infty$. The set of the sequences $c$ is not countable. The field $E_1$ is countable, because $k$ is countable, so the algebraic closure of $E_1$ in $H$ is countable. So for all $c$ except a countable set, $t_2$ is transcendental over $E_1$. We fix such a $c$. Then $x_1, x_2, t_1, t_2$ are algebraically independent over $k$. Let $E_2 = k(x, t_1, t_2)$. By Theorem 3.57.5 with $\Omega = \hat E_2$, the closure of $E_2$ in $H$, and $s = 2$, the field $E_2$ is henselian rational. This is clear here, with $T = (x, t_1, t_2)$. The next example gives a field that is not $E_2$.

Status: computed by hand in this project.

This statement is not in Lean.

**Example 3.57.13 (an Artin-Schreier extension).** Let $E_2$ be as in Example 3.57.12, and let
$$g = x_1(t_1^{p+1} + t_2^{p+1}) \in E_2.$$

We have $\nu(t_1^{p+1}) = (p + 1)(2 - \sqrt{2})$ and $\nu(t_2^{p+1}) = (p + 1)(3 - \sqrt{2})$, so $\nu(g) = 1 + (p + 1)(2 - \sqrt{2})$. This is about $2.757359$ for $p = 2$ and $3.343146$ for $p = 3$, and it is positive for each $p$. Let $w = -\sum_{j \ge 0}g^{p^j} \in H$. Then $w^p - w = -\sum_{j \ge 1}g^{p^j} + \sum_{j \ge 0}g^{p^j} = g$, and $\nu(w) = \nu(g) > 0$.

The polynomial $X^p - X - g$ is irreducible over $E_2$. By the theory of Artin and Schreier it is enough to show that it has no root in $E_2$. The elements $x_1, x_2, t_1, t_2$ are algebraically independent, so $E_2 = K'(t_2)$ is a field of rational functions in $t_2$ over $K' = k(x, t_1)$. Let $f \in K'(t_2)$ with $f^p - f = g$. If $f$ has a pole of order $e > 0$ at an irreducible polynomial in $t_2$, then $f^p - f$ has a pole of order $pe$ there, but $g$ is a polynomial in $t_2$. So $f \in K'[t_2]$. If $\deg f \ge 1$, then $\deg(f^p - f) = p\deg f \ne p + 1 = \deg g$. If $\deg f \le 0$, then $f^p - f \in K'$, but $\deg g = p + 1 \ge 3$. So there is no root.

Let $F = E_2(w) \subseteq H$. Then $[F : E_2] = p$, and $F/E_2$ is separable. The field $h_H(E_2)$ is henselian, and the reduction of $X^p - X - g$ is $X^p - X$, with the simple root $0$. So $X^p - X - g$ has a root of positive value in $h_H(E_2)$. The roots in $H$ are $w + i$ with $i \in \mathbb{F}_p$, and only $w$ has a positive value. So $w \in h_H(E_2)$, and $F \subseteq h_H(E_2) \subseteq \bar E_2 = \bar E_1$, by Lemma 3.57.1 (1) and (2), with closures in $H$. So $F$ satisfies the hypotheses of Theorem 3.57.5 with $m = 2$, $s = 2$, $\Omega = \hat F$ (the closure of $F$ in $H$) and $\lambda = 1 < \infty$. By Lemma 3.57.2 (3), $(x_1, x_2, t_1, t_2)$ is a $p$-basis of $F$, because $E_2 = E_2^p(x, t_1, t_2)$. So $t_1 \notin F^p(x)$, and Theorem 3.57.5 (3) with $z = t_1$ gives $F^h = h(k(x, t_1, t_2))$. Corollary 3.57.6 gives M($F$) and local uniformization. Here $\operatorname{trdeg}_kF = 4$. In this example the equality $F^h = h(k(x, t_1, t_2))$ is also clear without the theorem, because $w \in h_H(E_2)$. The example shows only that the hypotheses of Theorem 3.57.5 hold for a field that is not a field of rational functions. Example 3.57.14 uses the theorem with a transcendence basis that is not evident.

Status: computed by hand in this project.

This statement is not in Lean.

**Example 3.57.14 (a choice of the $p$-basis).** Let $E_2$ and $F$ be as in Example 3.57.13. Let
$$a = \frac{t_2}{x_1} - \Big(\frac{t_2}{x_1}\Big)^p \in k(x, t_2), \qquad V' = t_1^p + a.$$

We use $t_1 = \psi_c(t_2)/x_1$ (Example 3.57.12). Let $q = t_1 - t_2/x_1 = (\psi_c(t_2) - t_2)/x_1$. The series $\psi_c(T) - T$ has no terms of degree less than $2$, so $\nu(q) \ge 2\nu(t_2) - 1 = 5 - 2\sqrt{2} \approx 2.171573$. We have $t_1 - V' = (t_1 - t_1^p) - a = q - q^p$. So $\nu(t_1 - V') \ge 5 - 2\sqrt{2} > 2 > \lambda = 1$.

1. The triple $(x, V', t_2)$ fails. We have $k(x, V', t_2) = k(x, t_1^p, t_2)$, and $t_1 \notin h(k(x, V', t_2))$, as in Proposition 3.57.10. Also $F^p(x, V', t_2) = F^p(x, t_2) \ne F$, because $V' \equiv t_2/x_1$ modulo $F^p(x)$. So $(x, V', t_2)$ is not a $p$-basis of $F$.
2. The element $V'$ is a good choice of $z$ in Theorem 3.57.5 (3). We have $V' - t_2/x_1 \in F^p(x)$, and $t_2/x_1 \notin F^p(x)$, because $(x, t_1, t_2)$ is a $p$-basis. So $V' \notin F^p(x)$. Also $F^p(x, V', t_1) = F^p(x, t_2, t_1) = F$, so $(x, V', t_1)$ is a $p$-basis of $F$. Theorem 3.57.5 (3) gives $F^h = h(k(x, V', t_1)) = h(k(x, t_1, a))$.
3. A direct check of part 2. Let $G(W) = W - W^p - a$. Its coefficients lie in $k(x, t_1, a)$, and $\nu(a) = \nu(t_2) - 1 = 2 - \sqrt{2} > 0$. The reduction of $G$ is $W - W^p$, with the simple root $0$. The field $h(k(x, t_1, a))$ is henselian, so $G$ has a root $W_0$ of positive value in it. The roots of $G$ in $H$ are $t_2/x_1 + i$ with $i \in \mathbb{F}_p$, and only $t_2/x_1$ has a positive value. So $W_0 = t_2/x_1$, and $t_2 = x_1W_0 \in h(k(x, t_1, a))$. So $E_2 \subseteq h(k(x, t_1, a))$, and $F \subseteq h_H(E_2) = h(k(x, t_1, a))$, in agreement with part 2.

So an element near $t_1$ can fail with one completion to a basis and succeed with another one. The truncation of $\psi_c$ at degree $1$ makes the check above direct. For a truncation at a higher degree the same check needs a change of variable $T = T_0 + x_1W$ near $t_2$ (Exercise 4).

Status: computed by hand in this project.

This statement is not in Lean.

### What this section does not prove

- The section does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. These problems stay open.
- The section does not prove Hypothesis 3.57.7 by its own methods. The proof after it cites Theorem 4.1.2, part 1, and Theorem 3.57.8 (3) and Corollary 3.57.11 (2) rest on that theorem.
- The section treats only fields $F$ that lie in the completion of a field $k(x, t_1)$ with $t_1$ immediate over $K_0$, and in Theorem 3.57.8 fields that reduce to this case. It does not treat a field $F$ that contains an element $t_2$ with a finite distance to the henselization of $k(x, t_1)$.
- In Theorem 3.57.8 the extension $F/E$ is separable. The section does not treat an inseparable extension $F/E$.
- The section does not treat towers of more than two levels.
- The section does not decide if the fields of Theorem 3.57.5 with $\lambda < \infty$ are in the complete case of Section 2.7 for some other Abhyankar subfield. So it does not prove a new case of kernel K1, K2 or K3 (Conjectures 2.7.10 to 2.7.12).
- Proposition 3.57.10 says nothing on the property M.

### Exercises

1. Let $A$ be a subfield of $\Omega$ on which $\nu$ is trivial. Show directly that $\bar A = A$ and that $h(A) = A$.
2. In Step 5 of the proof of Theorem 3.57.5, let $z_0 \in F^p(x)$. Show that for each $b \notin F^p(x)$ and each $n \in \mathbb{Z}^m$ the element $z_0 + x^nb$ is not in $F^p(x)$, and that it is near $t_1$ if $w(n)$ is large.
3. Show that Lemma 3.57.4 with $\zeta' = \zeta$ is the statement that $E$ is dense in $\hat L$, and that for $n = 0$ it says that $k(\zeta'_0)$ is dense in $\hat L$ for each $\zeta'_0$ with $\nu(\zeta'_0 - \zeta_0) > C_0$.
4. In Example 3.57.14, let $d \ge 2$, let $\psi_{\le d}$ be the sum of the terms of $\psi_c$ of degree at most $d$, let $P = \psi_{\le d}(t_2)$, let $a_d = P/x_1 - (P/x_1)^p$, and let $V'_d = t_1^p + a_d$. Show that $\nu(t_1 - V'_d) \ge (d + 1)(3 - \sqrt{2}) - 1$. Let $T_0$ be a partial sum of $\varphi_c(u)$ with $\nu(t_2 - T_0) > 3$, and let $G(W) = Q(T_0 + x_1W)$ for $Q(T) = R(T) - R(T)^p - a_d$ and $R(T) = \psi_{\le d}(T)/x_1$. Show that $G$ has coefficients of nonnegative value, that its constant term has a positive value, that its reduction is $W - W^p$, and that $t_2 \in h(k(x, t_1, a_d))$. Show also that the roots $T$ of $Q$ near $t_2$ are not unique in the disc $\nu(T - t_2) \ge 1$: for $d = 1$ the roots $t_2 + ix_1$ with $i \in \mathbb{F}_p$ all lie in it.
5. In Theorem 3.57.8 with $s = 1$ in place of $s \ge 2$, show that part 2 is Proposition 3.55.3 (2).

### Status

- Lemmas 3.57.1 and 3.57.2 are elementary. We give the proofs.
- Lemmas 3.57.3 and 3.57.4, Theorems 3.57.5 and 3.57.8, Corollaries 3.57.6 and 3.57.11, and Propositions 3.57.9 and 3.57.10 are results of this project. We did not search the literature for these statements, and we do not claim that they are new. The proofs are new, and they are not yet in a journal.
- Theorem 3.57.5 (4) and Theorem 3.57.8 (2) in the case $\lambda = \infty$ are known in substance: they are cases of the complete case [KK09, Theorem 1.5] (Theorem 2.7.7). The case that the section adds is $\lambda < \infty$.
- Hypothesis 3.57.7 holds by Theorem 4.1.2, part 1 (Section 9.65 records this). So Theorem 3.57.8 (3) and Corollary 3.57.11 (2) are unconditional. They rest on Theorem 4.1.2 and have its reading status: it rests on [Kuh10] and was read only inside the project. An earlier version of this section called Hypothesis 3.57.7 open.
- The proofs use Sections 3.45, 3.46, 3.47 and 3.52 as inputs: Lemma 3.45.11, Theorem 3.45.12, Setting RF (Definition 3.46.1), Theorem 3.47.2, Lemma 3.52.1, Lemma 3.52.5, Remark 3.52.7 and Lemma 3.52.12. These inputs are results of this project that no referee has read yet. The proof of Hypothesis 3.57.7 uses Theorem 4.1.2, part 1, and Lemma 4.5.1. The proofs also use Section 3.55, which is a result of this project too.
- An outside expert has not read the proof of this section. The proofs were read inside the project only.
- Examples 3.57.12 to 3.57.14 are computed by hand.
- Theorem 3.57.5, part 4, and Corollary 3.57.6 are proved in Lean in the form with $t_1 \in F$ (Corollary 8.1.3, tamnd/singularity-lean#777) and in the closure form, which contains the form with $t_1 \in \hat F$ (tamnd/singularity-lean#768 and tamnd/singularity-lean#777). Part 1 of Lemma 3.57.1 is in Lean for subfields of `HahnSeries ℝ k` (tamnd/singularity-lean#1051). The other statements of this section are not in Lean in the form of this section. Section 8.10 gives the Lean names of the steps of the proofs. Of the inputs, Lemma 3.55.4 is in Lean (the declarations named in Section 3.55), Lemma 3.45.6 is in Lean as `Singularity.hasLocalUniformization_of_hasPropertyM` (tamnd/singularity-lean#683), and Theorem 3.45.12 is in Lean for the conclusion M (tamnd/singularity-lean#700). The map has no nodes for the new statements yet.
- The Lean proof of Target T4 is the Lean milestone tamnd/singularity-lean#676. Corollary 3.57.6 is stated in Lean, for $t_1 \in F$ and a dense $k(x, t_1)$, as the propositions `Singularity.PropertyMCompleteFirstLevel` and `Singularity.LocalUniformizationCompleteFirstLevel`. The module `Singularity.T4Final` proves them for each prime $p$ with no hypothesis, and it proves the henselian rationality of $F$ too (tamnd/singularity-lean#777). So Target T4 is proved in Lean in the form with $t_1 \in F$. The form with $t_1 \in \hat F$ is box A4 of the milestone. The module `Singularity.T4ClosureForm` (tamnd/singularity-lean#768) proves it in a closure form, with $t_1$ in a valued field $\Omega$ over $F$: it passes to the closure of $F$ in $\Omega$, which has rank one, and the perturbation of Lemma 3.57.4 gives an element $a \in F$ with $k(x, a)$ dense in $F$ (Remark 8.1.4). With the module `Singularity.T4Final` this proves the closure form for each prime $p$ with no hypothesis. So Target T4 is proved in Lean in both forms. Section 8.10 describes the Lean proof.
- Volume 9, Part 8 writes Theorem 3.57.5 and Corollary 3.57.6 again as Theorem 8.1.2, with each step in full. A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) found no false step in this section. It found two places where this section leaves a step implicit: Step 2 of the proof of Theorem 3.57.5 uses that the map $w$ is injective, and part 1 does not say that the $p$-basis has $m + s$ elements. Theorem 8.5.3, parts 3 and 4, writes both out.

### Notes and references

The method is the Newton iteration of Section 3.52, carried out inside the completion in place of the henselization, together with $p$-bases and the Krasner step of Section 3.45.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5 (Theorem 2.7.7), for the relation of Theorems 3.57.5 and 3.57.8 to the literature in the case $\lambda = \infty$. The steps of Theorem 3.45.12 are in this paper.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences, through Lemma 3.52.12 and Volume 5, Corollary 4.5.6.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6 (the henselization of a monomial field is defectless and algebraically maximal), in (M1) of Section 3.55 and in Lemma 3.52.12, and through Theorem 4.1.2 in the proof of Hypothesis 3.57.7.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, Hensel's lemma and Krasner's lemma (facts (a), (b) and (c) of Section 3.45), and the field of Hahn.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases and separably generated extensions), through Lemma 3.55.5, and the linear disjointness criterion for separable extensions in Step 3 of the proof of Theorem 3.57.8.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A, through Lemma 3.55.5.
