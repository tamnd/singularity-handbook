---
title: The monomial Jacobian statement in rational rank one
nodes: []
sources: [Mat, KK09, CP08, CP09, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement in rational rank one

Section 11.14 proves $\mathrm{MJ}(F, \nu)$ for each pair with an arc chart, and Theorem 11.14.12 gives an arc chart to each pair with $\Gamma_F \cong \mathbb{Z}$. This section studies the next case: the pairs of rational rank one whose value group is not finitely generated. Such a group is a subgroup of $\mathbb{Q}$ up to a scale, for example $\mathbb{Z}[1/2]$ or $\mathbb{Z}[1/6]$. For such a pair $s = n - 1$. For $n = 2$ Theorem 11.11.9 gives $\mathrm{MJ}$. For $n = 3$ these pairs have $s = 2$, and they are a part of Problem 11.13.13. For $n \ge 4$ they lie in the cell 5. They have no arc chart (Lemma 11.17.2), so Section 11.14 does not apply to them.

A natural idea is to replace $\nu$ by a discrete valuation $\mu$ that agrees with $\nu$ on finitely many elements, to apply Section 11.14 to $\mu$, and to bring the result back to $\nu$. This section makes the idea exact, and it shows where it stops. Data for $\mathrm{MJ}$ are finite: Lemma 11.17.3 shows that they work for $\nu$ as soon as finitely many elements have a positive value. Proposition 11.17.4 builds, on a regular local ring $R_1$ with parameters $t, y_1, \dots, y_{n-1}$, discrete valuations $\mu$ that agree with $\nu$ on each element of $R_1$ up to the level $j\nu(t)$, for each integer $j$ below the *contact* $\theta = \min_l\nu(y_l)/\nu(t)$. The main result, Theorem 11.17.5, gives data for $\mathrm{MJ}$ from one such ring. It needs two orders $\beta_0$ and $\beta_1$ of the Jacobian of $f$ along the curve $y_1 = \dots = y_{n-1} = 0$, and it asks that $\lceil\beta_0/2\rceil$ or $\beta_1$ is smaller than the contact. It holds for each pair of $\mathcal{C}(n, k)$, and it contains Theorem 11.14.9 for $r = 1$. Proposition 11.17.6 shows the limit of the method: for the pairs of this section the contact is always finite, and a translation of the $y_l$ by polynomials in $t$ cannot raise it above a finite bound. The missing step is a model on which the contact is larger than $\min(\lceil\beta_0/2\rceil, \beta_1)$. Problem 11.17.7 states it. Section 11.18 shows that such a model need not exist (Corollary 11.18.8).

The section does not prove $\mathrm{MJ}(F, \nu)$ for any pair of rational rank one with a value group that is not finitely generated. So it gives no new case of local uniformization or of Target T7.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the transcendence defect $s$, the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2, arc charts (Definition 11.14.2) and standard transformations (Definition 11.14.5). A pair $(F, \nu)$ has rank one, so we take its values in $\mathbb{R}$. If $\operatorname{rr}\Gamma_F = 1$, then a scale of $\nu$ puts $\Gamma_F$ into $\mathbb{Q}$.

Let $R$ be the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$, and let $R$ be regular, with the maximal ideal $\mathfrak{m}$. By Proposition 11.2.5, part 4, $R$ has the residue field $k$ and the dimension $n$. A regular system of parameters $t, y_1, \dots, y_{n-1}$ of $R$ gives the completion $\hat R = k[[T, Y]] = k[[T, Y_1, \dots, Y_{n-1}]]$, with $t \mapsto T$ and $y_l \mapsto Y_l$, by the theorem of Cohen [Mat, Section 29]. The derivations $\partial_t$ and $\partial_{y_l}$ of $R$ for these coordinates extend to the formal partial derivatives $\partial_T$ and $\partial_{Y_l}$ of $k[[T, Y]]$. The proofs of Lemma 11.14.3, parts 3 and 5, show this. They use only that $R$ is regular with the residue field $k$, and not the map $\iota$ of an arc chart.

The ring $R/(y_1, \dots, y_{n-1})$ is a regular local ring of dimension one with the parameter $t$, so it is a discrete valuation ring. Its completion is $k[[T]] = \hat R/(Y)$. We call $C = V(y_1, \dots, y_{n-1})$ the *curve* of the parameters. For $g \in R$ we write $g|_C \in k[[T]]$ for the image of $g$ in $\hat R/(Y)$, and $\operatorname{ord}_C(g) = \operatorname{ord}_T(g|_C) \in \mathbb{N} \cup \{\infty\}$. For $f \in R$ we write $f = \sum_{J \in \mathbb{N}^{n-1}}f_J(T)Y^J$ in $\hat R$, and $e_l$ for the standard basis of $\mathbb{N}^{n-1}$. Then
$$f|_C = f_0, \qquad (t\partial_tf)|_C = Tf_0', \qquad (\partial_{y_l}f)|_C = f_{e_l},$$
where $f_0'$ is the derivative of $f_0$. Indeed $\partial_T$ acts on the coefficients $f_J$ and kills each $Y_l$, and $\partial_{Y_l}$ lowers $J_l$ by one. We put
$$\beta_0 = \operatorname{ord}_T(Tf_0') = \operatorname{ord}_C(t\partial_tf), \qquad \beta_1 = \min_l\operatorname{ord}_T(f_{e_l}) = \min_l\operatorname{ord}_C(\partial_{y_l}f),$$
in $\mathbb{N} \cup \{\infty\}$. Note that $\beta_0 \ge 1$ if it is finite. We put $\lceil\infty/2\rceil = \infty$. The *contact* of the parameters is $\theta = \min_l\nu(y_l)/\nu(t)$, a positive real number.

### Values, value groups and a finite test

**Lemma 11.17.1 (values below a bound).** Let $(M, \nu) \in \mathcal{C}(n, k)$, and let $R$ be the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$. Then for each real number $B$ the set $\nu(R \setminus \{0\}) \cap [0, B]$ is finite.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* The ring $R$ is noetherian. Let $g_1, \dots, g_m$ generate its maximal ideal $\mathfrak{m}$, and let $\nu_{\min} = \min_i\nu(g_i)$. Since $\nu$ dominates $R$, $\nu_{\min} > 0$. Choose $N$ with $N\nu_{\min} > B$. Each element of $\mathfrak{m}^N$ is a sum of products of $N$ generators, so its value is at least $N\nu_{\min} > B$. For a value $\lambda$ in the set $V = \nu(R \setminus \{0\}) \cap [0, B]$, let $I_\lambda = \{g \in R : \nu(g) \ge \lambda\}$. It is an ideal of $R$ that contains $\mathfrak{m}^N$. If $\lambda < \lambda'$ lie in $V$, then $I_{\lambda'} \subsetneq I_\lambda$, because an element of value $\lambda$ lies in $I_\lambda$ and not in $I_{\lambda'}$. So the ideals $I_\lambda$ form a chain of distinct ideals between $R$ and $\mathfrak{m}^N$. The ring $R/\mathfrak{m}^N$ has a finite length $\ell$, so $V$ has at most $\ell + 1$ elements. $\square$

**Lemma 11.17.2 (the pairs of this section).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $\operatorname{rr}\Gamma_F = 1$, and assume that $\Gamma_F$ is not finitely generated. Let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$.

1. $\operatorname{rr}\Gamma_M = 1$, $\Gamma_M$ is not finitely generated, $(M, \nu)$ has the transcendence defect $s = n - 1$, and $n \ge 2$.
2. $\Gamma_M$ has no least positive element. For each $\varepsilon > 0$ there is $\gamma \in \Gamma_M$ with $0 < \gamma < \varepsilon$.
3. $(M, \nu)$ has no arc chart.
4. Let $R$ be the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$, and let $\gamma > 0$. Then $\nu(R \setminus \{0\}) \not\subseteq \mathbb{Z}\gamma$.
5. $(F, \nu)$ and $(M, \nu)$ are not in the complete case of Theorem 2.7.7.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. By Proposition 11.2.5, parts 1 and 2, $\Gamma_M$ has the rational rank $1$, and it is not finitely generated. So $s = n - 1$. If $n = 1$, then $s = 0$, so $\nu$ is an Abhyankar valuation of $M$, and its value group is finitely generated (Volume 3, Corollary 2.2.4). So $n \ge 2$.

Part 2. Assume that $\Gamma_M$ has a least positive element $\gamma_0$. For $\gamma \in \Gamma_M$ the element $\gamma - \lfloor\gamma/\gamma_0\rfloor\gamma_0$ lies in $\Gamma_M \cap [0, \gamma_0)$, so it is $0$. So $\Gamma_M = \mathbb{Z}\gamma_0$, which is finitely generated. This contradicts part 1. Let $\delta$ be the infimum of the positive elements of $\Gamma_M$. If $\delta > 0$, then $\delta$ is not attained, so there are $\gamma < \gamma'$ in $\Gamma_M \cap (\delta, 2\delta)$, and $0 < \gamma' - \gamma < \delta$. This is a contradiction. So $\delta = 0$.

Part 3. By Lemma 11.14.3, part 2, a pair with an arc chart has $\Gamma_M \cong \mathbb{Z}^r$. This contradicts part 1.

Part 4. The field of fractions of $R$ is $M$, so the values $\nu(R \setminus \{0\})$ generate $\Gamma_M$. If they lie in $\mathbb{Z}\gamma$, then $\Gamma_M \subseteq \mathbb{Z}\gamma$ is finitely generated. This contradicts part 1.

Part 5. By Proposition 2.7.9, part 1, a pair in the complete case has $\Gamma \cong \mathbb{Z}^r$. This contradicts part 1 for $F$ and for $M$. $\square$

By Lemma 11.17.1 and Lemma 11.17.2, part 2, the small positive values of $\Gamma_M$ are not values of elements of a fixed ring $R$. They are values of fractions, and they appear on models that are larger and larger.

**Lemma 11.17.3 (a finite test for data of MJ).** Let $(M, \nu) \in \mathcal{C}(n, k)$, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$, and let $f \in A$. Let $A' = k[a_1, \dots, a_m]$ be an affine model of $M/k$ with $A \subseteq A'$, let $P$ be a maximal ideal of $A'$, let $R' = A'_P$ be regular, and let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R'$ and $\alpha \in \mathbb{N}^r$ with $J_D(f) = x^\alpha R'$. Let $c_j \in k$ be the class of $a_j$ in $A'/P = k$. If $\nu(a_j - c_j) > 0$ for each $j$, then $A' \subseteq \mathcal{O}_\nu$, the center of $\nu$ on $A'$ is $P$, and $A'$, $R'$, $D$ and $\alpha$ give the conclusion of Definition 11.6.1 for $M$, $A$ and $f$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* The field $k$ is algebraically closed and $A'$ is a finitely generated $k$-algebra, so $A'/P = k$ by the Nullstellensatz [Mat, Section 5]. If $c_j \ne 0$, then $\nu(c_j) = 0$. So $\nu(a_j) \ge \min(\nu(a_j - c_j), \nu(c_j)) \ge 0$ for each $j$, and $A' \subseteq \mathcal{O}_\nu$. Let $\mathfrak{q} = A' \cap \mathfrak{m}_\nu$ be the center of $\nu$ on $A'$. Each $a_j - c_j$ lies in $\mathfrak{q}$. The ideal $(a_1 - c_1, \dots, a_m - c_m)$ of $A'$ is maximal, because the quotient by it is a quotient of $k$, and it is not $A'$, because it lies in $P$. So it is $P$, and $P \subseteq \mathfrak{q}$. The ideal $\mathfrak{q}$ is not $A'$, and $P$ is maximal, so $\mathfrak{q} = P$. So the local ring of $A'$ at the center of $\nu$ is $R'$. The ideal $J_D(f)$ depends only on $R'$, $D$ and $f$ (Definition 11.4.2), so $J_D(f) = x^\alpha R'$ holds for $\nu$. $\square$

So the data of $\mathrm{MJ}$ for $M$, $A$ and $f$ are tested by $m$ strict inequalities. Data found for a valuation $\mu$ work for each valuation $\nu$ with $A \subseteq \mathcal{O}_\nu$ that satisfies the same $m$ inequalities. A sequence of discrete valuations $\mu_i$ that agree with $\nu$ on more and more elements does not give $\mathrm{MJ}$ for $\nu$ by itself: the data of Section 11.14 for $\mu_i$ change with $i$, and their inequalities can involve elements outside the set of agreement. We need data that work for $\nu$ itself. Theorem 11.17.5 gives such data when the contact is large enough.

### Discrete valuations that follow $\nu$

**Proposition 11.17.4 (discrete valuations that follow $\nu$).** Let $(M, \nu) \in \mathcal{C}(n, k)$ with $n \ge 2$. Let $R_1$ be the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$, let $R_1$ be regular, and let $t, y_1, \dots, y_{n-1}$ be a regular system of parameters of $R_1$. Let $j \in \mathbb{N}$ with $\nu(y_l) > j\nu(t)$ for each $l$.

1. Let $g \in R_1$, and let $e = \operatorname{ord}_C(g)$. If $e \le j$, then $\nu(g) = e\nu(t)$. If $e > j$, then $\nu(g) > j\nu(t)$.
2. Let $\psi_1, \dots, \psi_{n-1} \in k[[X]]$ be algebraically independent over $k(X)$. Let $\iota : R_1 \to k[[X]]$ be the restriction of the continuous homomorphism $k[[T, Y]] \to k[[X]]$ with $T \mapsto X$ and $Y_l \mapsto X^{j+1}\psi_l$. Then $\iota$ is injective, $\mu = \nu(t)\operatorname{ord}_X \circ \iota$ extends to a valuation of $M$ with $(M, \mu) \in \mathcal{C}(n, k)$ and $\Gamma_\mu = \mathbb{Z}\nu(t)$, and $(R_1, t, y, \iota)$ is an arc chart of $(M, \mu)$ with $r = 1$.
3. In part 2, $\mu(g) = \nu(g)$ for each $g \in R_1$ with $\min(\mu(g), \nu(g)) \le j\nu(t)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 1 is elementary, and we do not claim that it is new.

*Proof.* Part 1. Let $\nu_{\min} = \min(\nu(t), \nu(y_1), \dots, \nu(y_{n-1})) > 0$, and choose $N$ with $N\nu_{\min} > j\nu(t)$. Then $N > j$, because $\nu_{\min} \le \nu(t)$. The map $R_1/\mathfrak{m}^N \to k[[T, Y]]/(T, Y)^N$ is an isomorphism. So there is a polynomial $G \in k[T, Y]$ of degree less than $N$ with $g - G(t, y) \in \mathfrak{m}^N$. Write $G = G(T, 0) + \sum_lY_lH_l(T, Y)$. Then $G(T, 0)$ is the sum of the terms of $g|_C$ of degree less than $N$. Each element of $\mathfrak{m}^N$ has a value at least $N\nu_{\min} > j\nu(t)$, and $\nu(y_lH_l(t, y)) \ge \nu(y_l) > j\nu(t)$. So $g = G(t, 0) + h$ with $\nu(h) > j\nu(t)$. If $e \le j$, then $e < N$, and $G(t, 0) = \sum_{e \le i < N}a_it^i$ with $a_e \ne 0$. Its terms have the distinct values $i\nu(t)$, so $\nu(G(t, 0)) = e\nu(t) \le j\nu(t) < \nu(h)$, and $\nu(g) = e\nu(t)$. If $e > j$ and $e \ge N$, then $G(t, 0) = 0$. If $j < e < N$, then $G(t, 0)$ has the value $e\nu(t) > j\nu(t)$. In both cases $\nu(g) > j\nu(t)$.

Part 2. The elements $t, y_1, \dots, y_{n-1}$ are algebraically independent over $k$, because $k[T, Y] \subseteq k[[T, Y]] = \hat R_1$. The field $M$ has the transcendence degree $n$, so it is algebraic over $k(t, y)$. On $k[t, y]$ the map $\iota$ is the substitution $T \mapsto X$, $Y_l \mapsto X^{j+1}\psi_l$. The elements $X^{j+1}\psi_l$ are algebraically independent over $k(X)$, so $\iota$ is injective on $k[t, y]$. Let $g \in R_1$ be nonzero. It is algebraic over $k(t, y)$, so there are $a_0, \dots, a_d \in k[t, y]$ with $a_0 \ne 0$ and $\sum_ia_ig^i = 0$. If $\iota(g) = 0$, then $\iota(a_0) = 0$, which is false. So $\iota$ is injective. It extends to an injective homomorphism from $M$ into $k((X))$, and $\mu = \nu(t)\operatorname{ord}_X$ on its image is a valuation of $M$. Its residue field lies between $k$ and the residue field $k$ of $k((X))$, so it is $k$. Its value group lies in $\mathbb{Z}\nu(t)$ and contains $\mu(t) = \nu(t)$. So $(M, \mu) \in \mathcal{C}(n, k)$ with $\Gamma_\mu = \mathbb{Z}\nu(t)$. The map $\iota$ sends $t$ and each $y_l$ into $(X)$, so $\mu \ge 0$ on $R_1$ and $\mu > 0$ on $\mathfrak{m}$. So $\mu$ dominates $R_1$, and $R_1$ is the local ring of $A_1$ at the center of $\mu$. The conditions of Definition 11.14.2 hold with $r = 1$, $x_1 = t$ and $\gamma_1 = \nu(t)$.

Part 3. The substitutions $Y \mapsto X^{j+1}\psi$ and $Y \mapsto 0$ agree modulo $X^{j+1}$. So $\iota(g) \equiv g|_C$ modulo $X^{j+1}$, with $T = X$. So $\operatorname{ord}_X\iota(g) \le j$ if and only if $\operatorname{ord}_C(g) \le j$, and then the two orders are equal. If $\nu(g) \le j\nu(t)$, then $\operatorname{ord}_C(g) \le j$ by part 1, and part 1 gives $\nu(g) = \operatorname{ord}_C(g)\nu(t) = \mu(g)$. If $\mu(g) \le j\nu(t)$, then $e = \operatorname{ord}_C(g) = \operatorname{ord}_X\iota(g) \le j$, and part 1 gives $\nu(g) = e\nu(t) = \mu(g)$. $\square$

Series $\psi_l$ as in part 2 exist, because $k((X))$ has an infinite transcendence degree over $k(X)$ (Example 11.2.11). By Lemma 11.17.1, the values of $R_1$ up to $j\nu(t)$ form a finite set. So $\mu$ is a discrete valuation that agrees with $\nu$ on a finite part of the values of $R_1$, as the idea of the introduction asks. The integer $j$ must stay below the contact $\theta$. Proposition 11.17.6 shows that this is a real limit for the pairs of Lemma 11.17.2.

### The main theorem

**Theorem 11.17.5 (MJ along a curve of high contact).** Let $(M, \nu) \in \mathcal{C}(n, k)$ with $n \ge 2$. Let $R_1$ be the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$, let $R_1$ be regular, and let $t, y_1, \dots, y_{n-1}$ be a regular system of parameters of $R_1$, with the contact $\theta$. Let $f \in R_1$, with $\beta_0$ and $\beta_1$ as in the setting. Let $c \in \mathbb{N}$ with $c < \theta$, that is, $\nu(y_l) > c\nu(t)$ for each $l$, and let $m = \min(\beta_0, c + \beta_1)$.

1. Let $y'_l = y_l/t^c$ and $A'' = A_1[y'_1, \dots, y'_{n-1}]$. Then $A''$ is an affine model of $M/k$ with $A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$. Its local ring $R''$ at the center of $\nu$ contains $R_1$, and it is regular with the regular system of parameters $t, y'_1, \dots, y'_{n-1}$. The completion is $\hat R'' = k[[T, Y']]$, and the map $\hat R_1 \to \hat R''$ sends $T$ to $T$ and $Y_l$ to $T^cY'_l$.
2. Let $J_{\{t\}}(f)$ be the log Jacobian ideal of $f$ in $R''$ for the divisor $\{t\}$. Then $J_{\{t\}}(f) \subseteq t^{\min(m, 2c)}R''$. If $m \le 2c$, then $J_{\{t\}}(f) = t^mR''$.
3. Let $A \subseteq A_1$ be an affine model of $M/k$ whose local ring at the center of $\nu$ is regular, and let $f \in A \setminus M^p$. If $m \le 2c$, then $A''$, $R''$, $D = \{t\}$ and $\alpha = m$ give the conclusion of Definition 11.6.1 for $M$, $A$ and $f$.
4. If $\min(\lceil\beta_0/2\rceil, \beta_1) < \theta$, then $c = \min(\lceil\beta_0/2\rceil, \beta_1)$ satisfies $c < \theta$ and $m \le 2c$. So parts 2 and 3 apply. Conversely, if some $c \in \mathbb{N}$ with $c < \theta$ has $m \le 2c$, then $\min(\lceil\beta_0/2\rceil, \beta_1) \le c < \theta$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. We have $\nu(y'_l) = \nu(y_l) - c\nu(t) > 0$. So $A''$ lies in $\mathcal{O}_\nu$. It is generated over $k$ by finitely many elements, it contains $A_1$ and it lies in $M$, so it is an affine model of $M/k$. The center of $\nu$ on $A_1$ is the trace of the center on $A''$, so $R_1 \subseteq R''$. Let $I = (t, y'_1, \dots, y'_{n-1})R''$, and let $\mathfrak{m}''$ be the maximal ideal of $R''$. All the generators of $I$ have a positive value, so $I \subseteq \mathfrak{m}''$. Since $y_l = t^cy'_l$, the maximal ideal of $R_1$ generates an ideal of $R''$ inside $I$. Each element of $A''$ is a polynomial in the $y'_l$ with coefficients in $A_1$. Its constant term lies in $A_1 \subseteq k + \mathfrak{m}_{R_1}$, because the residue field of $R_1$ is $k$, and its other terms lie in $I$. So each element of $A''$ lies in $k + I$. Let $a/b \in \mathfrak{m}''$ with $a, b \in A''$ and $b$ outside the center. Write $a = a_0 + i$ with $a_0 \in k$ and $i \in I$. Then $a_0 = a - i$ has a positive value, so $a_0 = 0$. So $a \in I$, and $a/b \in I$ because $b$ is a unit of $R''$. So $\mathfrak{m}'' = I$. By Proposition 11.2.5, part 4, $\dim R'' = n$. The ideal $\mathfrak{m}''$ has $n$ generators, so $R''$ is regular, and $t, y'$ is a regular system of parameters [Mat, Section 14]. The residue field is $k$, so $\hat R'' = k[[T, Y']]$ by the theorem of Cohen. The inclusion $R_1 \subseteq R''$ is local, so it extends to a continuous homomorphism $\hat R_1 \to \hat R''$. It sends $T$ to $T$ and $Y_l$ to $T^cY'_l$, because $y_l = t^cy'_l$.

Part 2. By part 1 and the continuity, $f = \sum_JT^{c|J|}f_J(T)Y'^J$ in $\hat R''$. By Lemma 11.4.3, part 2, $J_{\{t\}}(f)$ is generated by $t\partial_tf$ and $\partial_{y'_l}f$, for the coordinates $t, y'$ of $R''$. In $\hat R''$ these are $\delta f$ with $\delta = T\partial_T$, where $Y'$ is fixed, and $\partial_{Y'_l}f$ (see the setting). So
$$\delta f = Tf_0' + \sum_lT^c\big(cf_{e_l} + Tf_{e_l}'\big)Y'_l + \sum_{|J| \ge 2}T^{c|J|}\big(c|J|f_J + Tf_J'\big)Y'^J,$$
$$\partial_{Y'_l}f = T^cf_{e_l} + \sum_{|J| \ge 2,\ J_l \ge 1}J_lT^{c|J|}f_JY'^{J - e_l}.$$
The derivation $\delta$ maps $T^ak[[T]]$ into itself. So $Tf_0' \in T^{\beta_0}k[[T]]$, the terms with $|J| = 1$ lie in $T^{c + \beta_1}k[[T, Y']]$, and the terms with $|J| \ge 2$ lie in $T^{2c}k[[T, Y']]$. So all the generators lie in $T^{\min(m, 2c)}\hat R''$. Faithful flatness of $\hat R''$ over $R''$ gives $J_{\{t\}}(f) \subseteq t^{\min(m, 2c)}\hat R'' \cap R'' = t^{\min(m, 2c)}R''$ [Mat, Sections 7 and 8].

Now let $m \le 2c$. Then all the generators lie in $T^m\hat R''$. Divide each generator by $T^m$. The terms with $|J| \ge 1$ in $\delta f$ give elements of $(Y')$. The terms with $|J| \ge 2$ in $\partial_{Y'_l}f$ give elements of $(Y')$ too, because $J - e_l \ne 0$. If $m = \beta_0$, then $Tf_0' = T^mv$ with a unit $v$ of $k[[T]]$, so $\delta f = T^m(v + g)$ with $g \in (Y')$. If $m = c + \beta_1$, choose $l_0$ with $\operatorname{ord}_Tf_{e_{l_0}} = \beta_1$. Then $T^cf_{e_{l_0}} = T^mv$ with a unit $v$, and $\partial_{Y'_{l_0}}f = T^m(v + g)$ with $g \in (Y')$. In both cases $v + g$ is a unit of $k[[T, Y']]$. So $J_{\{t\}}(f)\hat R'' = T^m\hat R''$. The ring $\hat R''$ is faithfully flat over $R''$, so $J_{\{t\}}(f) = J_{\{t\}}(f)\hat R'' \cap R'' = t^m\hat R'' \cap R'' = t^mR''$, as in the proof of Lemma 11.14.7, part 4.

Part 3. By part 1, $A \subseteq A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$, and $R''$ is regular. The set $\{t\}$ is a normal crossings divisor of $R''$, because $t$ is a member of a regular system of parameters. Part 2 gives $J_{\{t\}}(f) = t^mR''$.

Part 4. Let $c = \min(\lceil\beta_0/2\rceil, \beta_1)$, so $c < \theta$ and $c$ is finite. If $c = \beta_1$, then $m \le c + \beta_1 = 2c$. If $c = \lceil\beta_0/2\rceil$, then $m \le \beta_0 \le 2c$. Conversely, let $c < \theta$ and $m \le 2c$. Then $m$ is finite. If $m = \beta_0$, then $\beta_0 \le 2c$, so $\lceil\beta_0/2\rceil \le c$. If $m = c + \beta_1$, then $\beta_1 \le c$. In both cases $\min(\lceil\beta_0/2\rceil, \beta_1) \le c$. $\square$

For $c = 0$ the model is $A_1$ itself. Part 4 then needs $\beta_1 = 0$, so some $\partial_{y_l}f$ is a unit, and $J_{\{t\}}(f) = R_1$. If $\beta_0 = \beta_1 = \infty$, then $t\partial_tf$ and each $\partial_{y_l}f$ vanish on $C$, so $C$ lies in the zero set of $J_{\{t\}}(f)$, and another curve is needed. If $f \notin M^p$, then $J_{\{t\}}(f) \ne 0$ by Lemma 11.4.3, part 4, but this does not give a curve with finite orders and a large contact.

Theorem 11.17.5 contains Theorem 11.14.9 for $r = 1$. If $(R_1, t, y, \iota)$ is an arc chart with $r = 1$ and $c$ is the integer of Theorem 11.14.9, then the parameters $t$ and $y_l - \Phi_l(t)$ satisfy the hypotheses of part 2, with the same $c$ and the same $\alpha$ (Exercise 2). The theorem asks for less than an arc chart: only a finite contact, larger than the integer $c$. Proposition 11.17.4 explains this. For $j = c$ it gives a discrete valuation $\mu$ with the arc chart $(R_1, t, y, \iota)$, and the model $A''$ of part 1 is the standard transformation of this arc chart with $\Phi_l = 0$. Lemma 11.17.3 then shows that data for $\mu$ of this form are data for $\nu$, because $\nu(y'_l) > 0$. The computation of part 2 does not use $\mu$, so we do not need this detour in the proof.

Exercise 3 shows that the bound $m \le 2c$ of part 2 cannot be dropped in general. Part 4 shows that $\min(\lceil\beta_0/2\rceil, \beta_1) < \theta$ is exactly the condition for an allowed $c$ with $m \le 2c$. Under the transformation of part 1 the contact becomes $\theta - c$, the order $\beta_0$ stays the same, and $\beta_1$ becomes $\beta_1 + c$. So a second use of the theorem with the same $t$ does not help.

### The limit of the method

**Proposition 11.17.6 (finite reach).** Let $(M, \nu)$, $R_1$ and $t, y_1, \dots, y_{n-1}$ be as in Theorem 11.17.5. For each $l$ let $\rho_l \in \mathbb{N} \cup \{\infty\}$ be the supremum of the $j \in \mathbb{N}$ for which there is $P \in k[X]$ with $P(0) = 0$ and $\nu(y_l - P(t)) > j\nu(t)$. Let $\rho = \min_l\rho_l$.

1. If $\rho_l < \infty$, then there is $P_l \in k[X]$ with $P_l(0) = 0$ and $\deg P_l \le \rho_l$ such that $\rho_l\nu(t) < \nu(y_l - P_l(t)) < (\rho_l + 1)\nu(t)$. For each $P \in k[X]$ with $P(0) = 0$, $\nu(y_l - P(t)) \le \nu(y_l - P_l(t))$.
2. If $\rho = \infty$, then there is $\iota$ such that $(R_1, t, y, \iota)$ is an arc chart of $(M, \nu)$ with $r = 1$. In particular $\Gamma_M = \mathbb{Z}\nu(t)$.
3. If $\Gamma_M \ne \mathbb{Z}\nu(t)$, in particular for each pair of Lemma 11.17.2, then $\rho < \infty$. For each choice of $Q_1, \dots, Q_{n-1} \in k[X]$ with $Q_l(0) = 0$, the parameters $t, y_1 - Q_1(t), \dots, y_{n-1} - Q_{n-1}(t)$ of $R_1$ have a contact less than $\rho + 1$, and each integer $c$ that is allowed in Theorem 11.17.5 for these parameters satisfies $c \le \rho$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* For $P \in k[X]$ with $P(0) = 0$ the elements $t$, $y_l - P(t)$ and $y_{l'}$, $l' \ne l$, are again a regular system of parameters, because $y_l - P(t) \equiv y_l$ modulo $tR_1$. In particular $y_l - P(t) \ne 0$. A nonzero polynomial $Q(t) = \sum_{i \ge e}a_it^i$ with $a_e \ne 0$ has the value $e\nu(t)$, because its terms have distinct values.

Part 1. Choose $P$ with $\nu(y_l - P(t)) > \rho_l\nu(t)$. The terms of $P$ of degree more than $\rho_l$ have a value more than $\rho_l\nu(t)$, so we can remove them. Call the result $P_l$, and let $w = \nu(y_l - P_l(t)) > \rho_l\nu(t)$. If $w > (\rho_l + 1)\nu(t)$, then $j = \rho_l + 1$ is allowed, which is false. If $w = (\rho_l + 1)\nu(t)$, then $(y_l - P_l(t))/t^{\rho_l + 1}$ has the value $0$. The residue field of $\nu$ is $k$, so there is $a \in k^\times$ with $\nu(y_l - P_l(t) - at^{\rho_l + 1}) > (\rho_l + 1)\nu(t)$, which is false again. So $w < (\rho_l + 1)\nu(t)$. Now let $P(0) = 0$. If $P \equiv P_l$ modulo $X^{\rho_l + 1}$, then $(P - P_l)(t)$ is $0$ or has a value at least $(\rho_l + 1)\nu(t) > w$, so $\nu(y_l - P(t)) = w$. Otherwise let $i \le \rho_l$ be the least degree at which $P$ and $P_l$ differ. Then $\nu((P_l - P)(t)) = i\nu(t) < w$, so $\nu(y_l - P(t)) = i\nu(t) < w$.

Part 2. For each $l$ and $j$ choose $P_{l,j}$ with $P_{l,j}(0) = 0$, $\deg P_{l,j} \le j$ and $\nu(y_l - P_{l,j}(t)) > j\nu(t)$. If $j \le j'$, then $\nu(P_{l,j}(t) - P_{l,j'}(t)) > j\nu(t)$, so $P_{l,j} \equiv P_{l,j'}$ modulo $X^{j+1}$. So there is $\varphi_l \in (X)k[[X]]$ with $\varphi_l \equiv P_{l,j}$ modulo $X^{j+1}$ for each $j$. Let $\iota : R_1 \to k[[X]]$ be the restriction of the continuous homomorphism with $T \mapsto X$ and $Y_l \mapsto \varphi_l$. Let $g \in R_1$ and $j \in \mathbb{N}$. Apply Proposition 11.17.4, part 1, to the parameters $t$, $\tilde y_l = y_l - P_{l,j}(t)$, which satisfy $\nu(\tilde y_l) > j\nu(t)$. Their curve $\tilde C$ gives the map $\hat R_1 \to \hat R_1/(Y_l - P_{l,j}(T))_l = k[[T]]$, which is the substitution $Y_l \mapsto P_{l,j}(T)$. With $T = X$, the series $g|_{\tilde C}$ agrees with $\iota(g)$ modulo $X^{j+1}$, because $P_{l,j} \equiv \varphi_l$ modulo $X^{j+1}$. So if $\iota(g)$ has the order $e \le j$, then $\nu(g) = e\nu(t)$, and if $\iota(g) \in (X^{j+1})$, then $\nu(g) > j\nu(t)$. This holds for each $j$. So $\nu(g) = \nu(t)\operatorname{ord}_X\iota(g)$ if $\iota(g) \ne 0$. If $\iota(g) = 0$, then $\nu(g) > j\nu(t)$ for each $j$, so $g = 0$, because $\nu(g)$ is a real number if $g \ne 0$. Since $\iota(t) = X$, the family $(R_1, t, y, \iota)$ satisfies Definition 11.14.2 with $r = 1$ and $\gamma_1 = \nu(t)$. Lemma 11.14.3, part 2, gives $\Gamma_M = \mathbb{Z}\nu(t)$.

Part 3. By part 2, $\rho < \infty$. For the pairs of Lemma 11.17.2 the group $\Gamma_M$ is not cyclic, so it is not $\mathbb{Z}\nu(t)$. Let $l$ have $\rho_l = \rho$. By part 1, $\nu(y_l - Q_l(t)) \le \nu(y_l - P_l(t)) < (\rho + 1)\nu(t)$, so the contact of the new parameters is less than $\rho + 1$. An integer $c$ allowed in Theorem 11.17.5 for the new parameters satisfies $\nu(y_{l'} - Q_{l'}(t)) > c\nu(t)$ for each $l'$, so $c \le \rho_{l'}$ for each $l'$ by the definition of $\rho_{l'}$, and $c \le \rho$. $\square$

For a pair with $\Gamma_M \cong \mathbb{Z}$ and $t$ of the least positive value, part 1 never applies: each value is a multiple of $\nu(t)$, so the case $w < (\rho_l + 1)\nu(t)$ with $w > \rho_l\nu(t)$ is impossible, and $\rho = \infty$. This is the arc chart of Theorem 11.14.12. For the pairs of this section the best contact that a translation by polynomials in $t$ can reach lies strictly between $\rho$ and $\rho + 1$, and it is not a multiple of $\nu(t)$. The method needs Jacobian orders below this contact. A change of $t$ changes both the contact and the orders, and we do not control them together.

### The open questions

**Problem 11.17.7 (curves of high contact).** Let $(F, \nu)$ be a pair of Lemma 11.17.2, and let $M$, $A$ and $f$ be as in Definition 11.6.1. Find an affine model $A_1$ of $M/k$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$ and a regular local ring $R_1$ at the center of $\nu$, and a regular system of parameters $t, y_1, \dots, y_{n-1}$ of $R_1$, such that $\min(\lceil\beta_0/2\rceil, \beta_1) < \theta$ for $f$.

Status: false as stated, by Corollary 11.18.8. For the pair of Proposition 11.18.6, with $A = k[x, y]$ and $f = xy^4$, each regular chart above $A$ has $\min(\lceil\beta_0/2\rceil, \beta_1) \ge 3$ and a contact at most $5/2$. A solution for one $M$, one $A$ and one $f$ still gives the data of $\mathrm{MJ}$ for them, by Theorem 11.17.5, part 4. By Corollary 11.18.2, a solution for all $f$ above $A$ needs an unbounded contact above $A$, and Problem 11.18.9 asks when the contact is unbounded. Result of this project, not in a journal. No outside referee has read this proof. This statement is not in Lean.

Both sides of the inequality depend on the model and on the parameters. With the same $t$, Theorem 11.17.5 itself lowers the contact by $c$ and raises $\beta_1$ by $c$, and Proposition 11.17.6 bounds the gain from translations by polynomials in $t$: such translations keep the contact below $\rho + 1$. So, when $\min(\lceil\beta_0/2\rceil, \beta_1) \ge \rho + 1$ for all these translations, a solution must change $t$, or change the $y_l$ in another way. By Lemma 11.17.2, part 2, $M$ has elements of arbitrarily small positive value, but such an element must become a parameter of a regular model above $A$, and the new parameters $y_l$ must then have values that are large compared with the Jacobian orders of $f$ along the new curve. A solution may also need divisors with more than one component, which Theorem 11.17.5 does not use.

**Problem 11.17.8 (MJ in rational rank one).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $\operatorname{rr}\Gamma_F = 1$, and assume that $\Gamma_F$ is not finitely generated. Prove $\mathrm{MJ}(F, \nu)$.

Status: open in this handbook for $n \ge 3$. For $n = 2$ Theorem 11.11.9 gives it. For $n = 3$ it is the part of Problem 11.13.13 with $s = 2$ and a value group that is not finitely generated. This statement is not in Lean.

A solution gives local uniformization for these pairs by Proposition 11.6.2, and so Target T7 for them. For $n = 3$ local uniformization is known for all pairs [CP08], [CP09]. For $n \ge 4$ these pairs lie in the cell 5, and their local uniformization is open in this handbook (Problem 11.9.6). They are not in the complete case (Lemma 11.17.2, part 5), so Theorem 2.7.7 does not apply. The theorem of [KK09] gives local uniformization only after a finite extension of the function field. We do not know a source that proves local uniformization for these pairs when $n \ge 4$.

### Worked examples

**Example 11.17.9 (a pair with the value group $\mathbb{Z}[1/6]$).** Let $p \ge 5$, and let $H = k((\tau^{\mathbb{Z}[1/6]}))$ be the field of the series $\sum_qa_q\tau^q$ with $a_q \in k$ and a well-ordered support in $\mathbb{Z}[1/6]$, with the valuation $\operatorname{ord}_\tau$. Let
$$\phi = \sum_{i \ge 1}\tau^{1 - 2^{-i}} = \tau^{1/2} + \tau^{3/4} + \tau^{7/8} + \dots, \qquad \psi = \sum_{i \ge 1}\tau^{1 - 3^{-i}} = \tau^{2/3} + \tau^{8/9} + \dots.$$
Their supports increase to $1$, so they are well ordered, and $\phi, \psi \in H$. Let $F = k(x, y, z)$ and $\nu(g) = \operatorname{ord}_\tau g(\tau, \phi, \psi)$.

Independence. The group $\mathbb{Z}[1/6]/\mathbb{Z}$ is the sum of $\mathbb{Z}[1/2]/\mathbb{Z}$ and $\mathbb{Z}[1/3]/\mathbb{Z}$. Since $p \ge 5$, the field $k$ contains the roots of unity of each order $2^a3^b$. Let $\chi : \mathbb{Z}[1/6]/\mathbb{Z} \to k^\times$ be a homomorphism. Then $\sigma_\chi(\sum_qa_q\tau^q) = \sum_q\chi(q)a_q\tau^q$ is an automorphism of $H$, because $\chi(q_1 + q_2) = \chi(q_1)\chi(q_2)$. It keeps $\operatorname{ord}_\tau$ and fixes $k(\tau)$. Each homomorphism $2^{-a}\mathbb{Z}/\mathbb{Z} \to k^\times$ extends to $\mathbb{Z}[1/2]/\mathbb{Z}$, because the group of roots of unity of $2$-power order is divisible, and we extend it by $1$ on $\mathbb{Z}[1/3]/\mathbb{Z}$. The coefficients of $\sigma_\chi(\phi)$ are the numbers $\chi(1 - 2^{-i}) = \chi(2^{-i})^{-1}$, and these numbers determine $\chi$ on $\mathbb{Z}[1/2]/\mathbb{Z}$. There are infinitely many such restrictions of $\chi$, and distinct restrictions give distinct series $\sigma_\chi(\phi)$. So $\phi$ has infinitely many conjugates $\sigma_\chi(\phi)$ under automorphisms that fix $k(\tau)$, and so $\phi$ is transcendental over $k(\tau)$. The characters that are $1$ on $\mathbb{Z}[1/2]/\mathbb{Z}$ fix $k(\tau, \phi)$, and they move $\psi$ to infinitely many conjugates. So $\psi$ is transcendental over $k(\tau, \phi)$. So $\tau, \phi, \psi$ are algebraically independent, and $\nu$ is a valuation of $F$.

The value group. All supports lie in $\mathbb{Z}[1/6]$, so $\Gamma_F \subseteq \mathbb{Z}[1/6]$. For $a \ge 1$ let $\phi_a = \sum_{i \le a}\tau^{1 - 2^{-i}}$, let $G_a$ be the set of the $2^a$ homomorphisms $2^{-a}\mathbb{Z}/\mathbb{Z} \to k^\times$, extended as above, and let $Q_a(Y) = \prod_{\chi \in G_a}(Y - \sigma_\chi(\phi_a))$. The group $G_a$ permutes the factors, so the coefficients of $Q_a$ are fixed by $G_a$. They have their supports in $2^{-a}\mathbb{N}$, and an exponent outside $\mathbb{Z}$ is moved by some $\chi \in G_a$. So $Q_a \in k[\tau][Y]$, and $g_a = Q_a(x, y) \in k[x, y]$. If $\chi$ is $1$ exactly on $2^{-b}\mathbb{Z}/\mathbb{Z}$ with $b < a$, then $\phi - \sigma_\chi(\phi_a)$ has the order $1 - 2^{-(b+1)}$. There are $2^{a-b} - 2^{a-b-1} = 2^{a-b-1}$ such $\chi$. For $\chi = 1$ the order is $1 - 2^{-(a+1)}$. So
$$\nu(g_a) = \big(1 - 2^{-(a+1)}\big) + \sum_{b=0}^{a-1}2^{a-b-1}\big(1 - 2^{-(b+1)}\big).$$
The terms of the sum have denominators at most $2^a$, so $\nu(g_a)$ has the exact denominator $2^{a+1}$. Since $1 = \nu(x) \in \Gamma_F$, we get $2^{-(a+1)} \in \Gamma_F$. In the same way, with $\psi$, the $3^a$ homomorphisms of $3^{-a}\mathbb{Z}/\mathbb{Z}$, and $3^{a-b} - 3^{a-b-1} = 2 \cdot 3^{a-b-1}$ of them with the kernel $3^{-b}\mathbb{Z}/\mathbb{Z}$, there is $h_a \in k[x, z]$ with
$$\nu(h_a) = \big(1 - 3^{-(a+1)}\big) + \sum_{b=0}^{a-1}2 \cdot 3^{a-b-1}\big(1 - 3^{-(b+1)}\big),$$
of the exact denominator $3^{a+1}$. So $\Gamma_F = \mathbb{Z}[1/6]$. For $a = 1$ we get $g_1 = y^2 - x$ and $h_1 = z^3 - x^2$, with $\nu(g_1) = 5/4$ and $\nu(h_1) = 20/9$ (Exercise 1). The residue field of $\nu$ lies between $k$ and the residue field $k$ of $H$, so it is $k$. So $(F, \nu) \in \mathcal{C}(3, k)$ with $\operatorname{rr}\Gamma_F = 1$ and $s = 2$, and it is a pair of Lemma 11.17.2. We have $\nu(x) = 1$, $\nu(y) = 1/2$, $\nu(z) = 2/3$ and $\nu(x - y^2) = 5/4$, because $\tau - \phi^2 = -2\tau^{5/4} - \dots$.

The value group $\mathbb{Z}[1/2]$. Let $p \ge 3$, and keep $x \mapsto \tau$ and $y \mapsto \phi$. Choose $\psi_0 \in k[[\tau]]$ transcendental over $k(\tau, \phi)$. It exists, because $k((\tau))$ has an infinite transcendence degree over $k(\tau)$ (Example 11.2.11), and $k(\tau, \phi)$ has the transcendence degree $1$ over $k(\tau)$. Let $z \mapsto \tau\psi_0$. The same argument gives a pair of $\mathcal{C}(3, k)$ with $\Gamma_F = \mathbb{Z}[1/2]$, but the series $\psi_0$ is not explicit. The method does not give $\mathbb{Z}[1/p]$, because $k$ has no roots of unity of order $p$.

This statement is not in Lean.

**Example 11.17.10 (data of MJ for $f = yz + (x - y^2)^2$).** Let $(F, \nu)$ be the pair of Example 11.17.9, with $M = F$, $A = k[x, y, z]$ and $f = yz + (x - y^2)^2$. All of $x, y, z$ have a positive value, so the center of $\nu$ on $A$ is $(x, y, z)$, and $R_0 = k[x, y, z]_{(x, y, z)}$. We have $f \notin F^p$, because $\partial_zf = y \ne 0$.

The local ring $R_0$. Take the parameters $t = y$, $y_1 = u = x - y^2$ and $y_2 = z$. Then $f = tz + u^2$. For the coordinates $y, u, z$ we get $\partial_yf = z$, $\partial_uf = 2u$ and $\partial_zf = y$. So $J_\emptyset(f)$ is the maximal ideal, $J_{\{y\}}(f) = (y, u)$, $J_{\{y, u\}}(f) = (y, u^2)$ and $J_{\{y, u, z\}}(f) = (yz, u^2)$. The other subsets give $(u^2, y, z)$, $(u, z)$, $(u, yz)$ and $(u^2, z)$. None of these ideals is principal. So no subset of $\{y, u, z\}$ gives $\mathrm{MJ}$ on $R_0$.

The criterion. We have $\nu(t) = 1/2$, $\nu(u) = 5/4$ and $\nu(z) = 2/3$, so $\theta = \min(5/2, 4/3) = 4/3$. In $\hat R_0 = k[[T, Y_1, Y_2]]$ the expansion is $f = TY_2 + Y_1^2$. So $f_0 = 0$, $f_{e_1} = 0$ and $f_{e_2} = T$, and $\beta_0 = \infty$, $\beta_1 = 1$. Then $\min(\lceil\beta_0/2\rceil, \beta_1) = 1 < 4/3$, so Theorem 11.17.5, part 4, applies with $c = 1$ and $m = \min(\infty, 2) = 2$. The numbers $\rho_l$ of Proposition 11.17.6 are $\rho_1 = 2$, since $5/4 \in (1, 3/2)$, and $\rho_2 = 1$, since $2/3 \in (1/2, 1)$. So $c = 1 = \rho$ is the largest integer that the theorem allows here.

The new model. Let $u' = u/y$ and $z' = z/y$, with $\nu(u') = 3/4$ and $\nu(z') = 1/6$. Then $A'' = k[x, y, z][(x - y^2)/y, z/y]$, and $R''$ has the parameters $y, u', z'$. We have $f = y^2(z' + u'^2)$. For the coordinates $y, u', z'$,
$$y\partial_yf = 2y^2(z' + u'^2), \qquad \partial_{u'}f = 2y^2u', \qquad \partial_{z'}f = y^2.$$
So $J_{\{y\}}(f) = y^2R''$, as part 2 says. This is $\mathrm{MJ}$ for $M$, $A$ and $f$ with $D = \{y\}$ and $\alpha = 2$. The computation uses only $\nu(u) > \nu(y)$ and $\nu(z) > \nu(y)$, so these data work for each pair $(F, \nu') \in \mathcal{C}(3, k)$ such that $\nu'$ has these two inequalities and the center $(x, y, z)$ on $A$, as Lemma 11.17.3 says.

This statement is not in Lean.

### Exercises

1. In Example 11.17.9, compute $\nu(x - y^2)$ and $\nu(z^3 - x^2)$ from the series $\phi$ and $\psi$. Compare the results with the formulas for $\nu(g_1)$ and $\nu(h_1)$.
2. Let $(R_1, t, y, \iota)$ be an arc chart with $r = 1$, and let $f \in R_1 \setminus M^p$. Let $c$, $\alpha$ and $\Phi_l$ be the data of the proof of Theorem 11.14.9. Show that the parameters $t$ and $\tilde y_l = y_l - \Phi_l(t)$ satisfy the hypotheses of Theorem 11.17.5, part 2, with the same $c$, and that $m = \alpha$. Hint: compare $f$ modulo $(\tilde Y)$ with $\iota(f)$.
3. Let $p \ge 5$, and let $R_1$, $t, y_1, \dots, y_{n-1}$ be as in Theorem 11.17.5 with the contact $\theta > 2$. Let $f = y_1^2 + t^3$. Compute $\beta_0$ and $\beta_1$. Show that $J_{\{t\}}(f)$ is not principal in $R''$ for $c = 1$, and that it is $t^3R''$ for $c = 2$.
4. In Example 11.17.9 let $f = y^{p+1} + z^2$, and take the parameters $y$, $u = x - y^2$, $z$ of $R_0$. Compute $\beta_0$, $\beta_1$ and $\theta$. Show that Theorem 11.17.5 gives no data for these parameters, and that $J_D(f)$ is not principal for each subset $D$ of $\{y, u, z\}$.

### What this section does not prove

- It does not prove $\mathrm{MJ}(F, \nu)$ for any pair of rational rank one with a value group that is not finitely generated (Problem 11.17.8). Theorem 11.17.5 proves $\mathrm{MJ}$ for one $M$, one $A$ and one $f$ when a curve of high contact exists, and Problem 11.17.7 asks for this curve.
- It does not show that a curve of high contact exists above each model. Proposition 11.17.6 shows only that a translation by polynomials in $t$ keeps the contact below a finite bound. It does not show that no such translation gives a curve of high contact for a given $f$. Section 11.18 shows that in general no curve of high contact exists (Corollary 11.18.8).
- It does not show that $\mathrm{MJ}$ fails for any pair.
- It gives no new case of local uniformization or of Target T7. For $n = 3$ local uniformization is known for these pairs [CP08], [CP09]. For $n \ge 4$ it is open in this handbook.
- It does not use divisors with more than one component, and it does not treat the pairs with $\operatorname{rr}\Gamma \ge 2$ and $s \ge 1$.
- It does not build a pair with the value group $\mathbb{Z}[1/p]$.
- It does not prove the theorem of Cohen, the faithful flatness of the completion, or the facts on regular local rings of [Mat]. It does not prove the transcendence degree of $k((t))$ over $k(t)$ [Kuh-book]. It uses them.

### Status

- Lemma 11.17.1, Lemma 11.17.2 and Lemma 11.17.3 are proved here in full. They are elementary, and we do not claim that they are new.
- Proposition 11.17.4, Theorem 11.17.5 and Proposition 11.17.6 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof. Part 1 of Proposition 11.17.4 is elementary.
- Theorem 11.17.5 holds for each pair of $\mathcal{C}(n, k)$ with $n \ge 2$. It uses [Mat] for the theorem of Cohen, the faithful flatness of the completion and regular local rings. It does not use [KK09] or another theorem of local uniformization.
- Problem 11.17.8 is open in this handbook for $n \ge 3$. The statement of Problem 11.17.7 is false, by Corollary 11.18.8, and Problem 11.18.9 asks for the pairs and models where it can hold.
- A check of this section read each proof, both examples and the solutions of the exercises again. It checked that the generators of $J_{\{t\}}(f)$ in part 2 of Theorem 11.17.5 are the generators for the coordinates $t, y'$ of $R''$ and not of $R_1$, that the terms of $\delta f$ with $|J| \ge 1$ lie in $(Y')$ after the division by $T^m$, that the counts of characters in Example 11.17.9 give the exact denominators $2^{a+1}$ and $3^{a+1}$, and that Example 11.17.10 agrees with part 2. This check is part of this project. It is not an outside referee.
- Examples 11.17.9 and 11.17.10 are elementary computations, checked by hand.
- A referee check of Section 11.17 found no error in the numbered statements. It recomputed Examples 11.17.9 and 11.17.10 and the solutions by hand. It adds the converse in Theorem 11.17.5, part 4, and the convention $\lceil\infty/2\rceil = \infty$. It corrects the direction of the argument for the conjugates of $\phi$ in Example 11.17.9, renames the polynomials of Proposition 11.17.6, part 3, which clashed with those of part 1, and corrects the solution to Exercise 11.17.1, which wrote $g_1$ as a product evaluated at $y = \phi$. It also weakens several sentences of this section and of Sections 2.8, 11.9 and the introduction of Chapter 11: Proposition 11.17.6 bounds the contact under translations by polynomials, but it does not show that such translations never give a curve of high contact, and the hypothesis of Theorem 11.17.5 is $\min(\lceil\beta_0/2\rceil, \beta_1) < \theta$, not a contact larger than both Jacobian orders.
- Nothing in this section is in Lean. The log Jacobian ideal is in Lean as `Singularity.derivationIdeal` and, in the polynomial model, as `Singularity.logJacobian`. Proposition 2.7.9, part 1, which Lemma 11.17.2, part 5, uses, is in Lean as `Singularity.IsCompleteCase.finite_free`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 29, the theorem of Cohen, in the setting and in Theorem 11.17.5. Section 5, the Nullstellensatz, in Lemma 11.17.3. Sections 7 and 8, faithful flatness of the completion, and Section 14, regular local rings, in Theorem 11.17.5.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the transcendence degree of $k((t))$ over $k(t)$, through Example 11.2.11, in Proposition 11.17.4 and Example 11.17.9.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Mentioned: the complete case, through Theorem 2.7.7, and local uniformization after a finite extension, in Problem 11.17.8. The pairs of this section are not in the complete case.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization holds for the pairs of this section with $n = 3$.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned with [CP08].
- The characters $\sigma_\chi$ of Example 11.17.9 are the usual action of roots of unity on series with fractional exponents. We do not cite a source for the example, and we do not claim that it is new.
- The approximation of a valuation by discrete valuations through truncated arcs is a standard idea. Proposition 11.17.6 shows why it stops for these pairs: an arc of infinite contact would be an arc chart.
