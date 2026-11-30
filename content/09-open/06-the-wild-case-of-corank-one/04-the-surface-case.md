---
title: The surface case and the group Z[1/p]
nodes: []
sources: [Abh56s, CP08, CP09, Kuh-book, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The surface case and the group Z[1/p]

This section takes $m = 1$ and $S = \{1\}$. Then the base is the completed perfect hull of $k((x))$, and its closed subfields that contain $k((x))$ have a simple form (Proposition 6.4.1). So for $m = 1$ no hypothesis of finite index is needed for density (Corollary 6.4.2). The section ends with checks by hand of Section 6.3 (Example 6.4.3) and with a field that is not rational (Example 6.4.4).

Local uniformization of surfaces is known: Volume 3, Theorem 4.1.4 (Abhyankar [Abh56s]). For $m = 2$, local uniformization of threefolds is also known: Volume 3, Theorem 4.1.5 (Cossart and Piltant [CP08, CP09]). So this section adds nothing to the known results on local uniformization. It is a test of the method of Section 6.3 in the case where the closed subfields can be listed.

### The fields

Let $m = 1$ and $\gamma_1 = 1$, and write $x = x_1$. For $n \ge 0$ let $K_n = k((x^{1/p^n}))$, the field of the Laurent series in $x^{1/p^n}$. Let $K_\infty = \bigcup_nK_n$, and let $\hat K_\infty = \Sigma_{\{1\}}$ be the field of Lemma 6.2.6 for $S = \{1\}$. By Lemma 6.2.6, $\hat K_\infty$ is the completion of $K_\infty$, it is perfect, its value group is $\mathbb{Z}[1/p]$, and its residue field is $k$. Its elements are the sums $\sum_{r \in \mathbb{Z}[1/p]}c_rx^r$ with finitely many terms below each bound, and $K_n$ is the closed subfield of the sums with exponents in $p^{-n}\mathbb{Z}$. The closure of $k(x)$ in $\hat K_\infty$ is $K_0 = k((x))$.

The *level* of $r \in \mathbb{Z}[1/p]$ is the least $n \ge 0$ with $p^nr \in \mathbb{Z}$. For $h \in \hat K_\infty$ and $n \ge 0$, let $A_n(h)$, $L_n(h)$ and $R_n(h)$ be the sums of the terms of $h$ whose exponents have the level at most $n$, exactly $n + 1$, and at least $n + 2$. They lie in $\hat K_\infty$, and $h = A_n(h) + L_n(h) + R_n(h)$. If $y, z \in \hat K_\infty$ have disjoint sets of exponents, then $\nu(y + z) = \min(\nu(y), \nu(z))$, because no term cancels.

**Proposition 6.4.1 (the closed subfields for $m = 1$).** The closed subfields of $\hat K_\infty$ that contain $K_0$ are exactly the fields $K_n$, $n \ge 0$, and $\hat K_\infty$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it. The project does not know a source for it, and this was not checked against the literature in full.

This statement is not in Lean.

*Proof.* Each $K_n$ is complete, so it is closed, and so is $\hat K_\infty$. Let $C$ be a closed subfield of $\hat K_\infty$ with $K_0 \subseteq C$.

Claim: if $C$ contains an element $h \notin K_\infty$, then $x^{1/p} \in C$.

Proof of the claim. Write $A_n, L_n, R_n$ for $A_n(h), L_n(h), R_n(h)$. If $R_n = 0$ for some $n$, then all exponents of $h$ have the level at most $n + 1$, and $h \in K_{n+1}$. So $R_n \ne 0$ for each $n$. Let $b \in \mathbb{R}$. The terms of $h$ below $b$ are finitely many, so their levels are bounded, and for large $n$ the sum $R_n$ has no term below $b$. So $\nu(R_n) \to \infty$. Also $R_{n-1} = L_n + R_n$, with disjoint sets of exponents, so $\nu(R_{n-1}) = \min(\nu(L_n), \nu(R_n))$, with $\nu(0) = \infty$.

Fix $M > 1$. Suppose that $p^n(\nu(R_n) - \nu(L_n)) \le M$ for each $n \ge n_0$. Then $\nu(R_n) - \nu(R_{n-1}) = \max(0, \nu(R_n) - \nu(L_n)) \le Mp^{-n}$ for $n > n_0$. So $\nu(R_n) \le \nu(R_{n_0}) + M\sum_{n > n_0}p^{-n}$ for each $n$, and $\nu(R_n)$ is bounded, a contradiction. So for each $n_0$ there is $n \ge n_0$ with $p^n(\nu(R_n) - \nu(L_n)) > M$, and then $L_n \ne 0$. Fix such an $n$.

The Frobenius formula of Lemma 6.2.6, part 3, gives $y^{p^n} = \sum c_r^{p^n}x^{p^nr}$. The exponents of $A_n^{p^n}$ are integers, so $A_n^{p^n} \in K_0 \subseteq C$. The exponents of $L_n^{p^n}$ have the level $1$, so $L_n^{p^n} \in K_1$, and $p^n\nu(L_n) = q + i/p$ with $q \in \mathbb{Z}$ and $0 < i < p$. Put

$$\ell = x^{-q}L_n^{p^n} \in K_1, \qquad c = x^{-q}(h^{p^n} - A_n^{p^n}) \in C.$$

Then $\nu(\ell) = i/p$, and $c - \ell = x^{-q}R_n^{p^n}$ has the value $p^n\nu(R_n) - q = p^n(\nu(R_n) - \nu(L_n)) + i/p > M$. Since $M > 1 > \nu(\ell)$, also $\nu(c) = \nu(\ell) > 0$.

The field $K_1 = K_0(x^{1/p})$ has the degree $p$ over $K_0$. The elements $1, \ell, \dots, \ell^{p-1}$ have the values $ji/p$, $0 \le j < p$, and these values are pairwise different modulo $\mathbb{Z} = \Gamma_{K_0}$, because $i$ is prime to $p$. So for $\alpha_j \in K_0$ the nonzero terms $\alpha_j\ell^j$ have pairwise different values, and $\nu(\sum_j\alpha_j\ell^j) = \min_j\nu(\alpha_j\ell^j)$. In particular $1, \ell, \dots, \ell^{p-1}$ are linearly independent over $K_0$, so they are a basis of $K_1$. Write $x^{1/p} = \sum_j\alpha_j\ell^j$ with $\alpha_j \in K_0$. For $\alpha_j \ne 0$ we get $\nu(\alpha_j) + ji/p \ge 1/p$, so $\nu(\alpha_j) \ge 1/p - (p-1)^2/p > -p$.

For $1 \le j < p$ we have $c^j - \ell^j = (c - \ell)\sum_{a + b = j - 1}c^a\ell^b$, and each $c^a\ell^b$ has a value at least $0$. So $\nu(c^j - \ell^j) > M$. Put $z = \sum_j\alpha_jc^j$. It lies in $C$, because $\alpha_j \in K_0 \subseteq C$ and $c \in C$. And $z - x^{1/p} = \sum_j\alpha_j(c^j - \ell^j)$ has a value greater than $M - p$. The number $M > 1$ is arbitrary and $C$ is closed, so $x^{1/p} \in C$. This proves the claim.

Now let $C_\infty = C \cap K_\infty$. Each field $D$ between $K_0$ and $K_n$ is some $K_e$ with $e \le n$. Indeed, $K_n | K_0$ is purely inseparable of degree $p^n$, so $[D : K_0] = p^e$ for some $e \le n$, and each element of $D$ has a $p^e$-th power in $K_0$. So $D \subseteq K_0^{1/p^e} = K_e$, and $[K_e : K_0] = p^e$ gives $D = K_e$. So each $C \cap K_n$ is some $K_e$, and $C_\infty$ is some $K_J$ or $K_\infty$. If $C_\infty = K_\infty$, then $C \supseteq K_\infty$ is closed, so $C = \hat K_\infty$. Let $C_\infty = K_J$, and assume $C \ne K_J$. Choose $h \in C \setminus K_J$. Then $h \notin K_\infty$. The claim, with $x^{1/p^J}$ in the place of $x$ (the fields $K_{J+n}$ are the fields $K_n$ for $x^{1/p^J}$, and $\hat K_\infty$ does not change), gives $x^{1/p^{J+1}} \in C \cap K_\infty = K_J$. This is false. So $C = K_J$. $\square$

**Corollary 6.4.2 (density for $m = 1$).** Let $h \in \hat K_\infty$. Then $k(x, h)$ is dense in $\hat K_\infty$ if and only if $h \notin K_\infty$. In this case $h$ is transcendental over $k(x)$, and $\Gamma_{k(x,h)} = \mathbb{Z}[1/p]$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

This statement is not in Lean.

*Proof.* If $h \in K_n$, then the closure of $k(x, h)$ lies in $K_n$. Let $h \notin K_\infty$. The closure $C$ of $k(x, h)$ is a closed subfield that contains $K_0$, the closure of $k(x)$. By Proposition 6.4.1 it is some $K_n$ or $\hat K_\infty$. It contains $h$, so it is not a $K_n$. So $C = \hat K_\infty$. By (F4), $\Gamma_{k(x,h)} = \mathbb{Z}[1/p]$. If $h$ were algebraic over $k(x)$, then $k(x, h)$ would be finite over $k(x)$, and by (F4) its value group would contain $\mathbb{Z}$ with a finite index. But $\mathbb{Z}[1/p]$ is not finitely generated. $\square$

So for $m = 1$ no hypothesis of finite index, as in Corollary 6.3.5, is needed. For $m \ge 2$ the chapter does not know the closed subfields of $P_{x,\{1, \dots, m\}}$. There are many fields between $k(x)$ and $k(x^{1/p})$ when $m \ge 2$, and the project expects closed subfields with the value group $\bigoplus_i\mathbb{Z}[1/p]\gamma_i$ that are not perfect. This is a heuristic, and it is not proved. Theorem 6.3.3 avoids the question by the hypothesis of finite index.

### Checks by hand

**Example 6.4.3 (three checks of Section 6.3).** Let $p = 2$ in check 1, and let $p$ be arbitrary in checks 2 and 3.

1. Let $p = 2$ and $t = \sum_{i \ge 1}x^{i + 2^{-i}}$. Its exponents have all levels, so $t \notin K_\infty$, and $E = k(x, t)$ is dense in $\hat K_\infty$ by Corollary 6.4.2. Let $s = t/x^2 = x^{-1/2} + x^{1/4} + x^{9/8} + \dots$ and $h = \wp(s) = s^2 + s$. Then $s$ is a root of $Y^2 + Y - h$, which is separable, so $t = x^2s$ is separable algebraic over $k(x, h)$, and $h$ is transcendental over $k(x)$. Corollary 6.3.5 gives that $k(x, h)$ is dense and $s \in h_{\hat K_\infty}(k(x, h))$. So the Artin-Schreier extension $k(x, s) | k(x, h)$ becomes trivial after henselization. A direct check of one step of the approximation of $x^{1/2}$ by elements of $k(x, h)$: we have $s^2 = x^{-1} + x^{1/2} + x^{9/4} + x^{33/8} + \dots$ and $h + x^{-1} = s + (s^2 + x^{-1})$. Put $u_1 = (h + x^{-1})^2 + x^{-1} + x$. Then $u_1 = x^{1/2} + x^{9/4} + x^{33/8} + x^{9/2} + \dots$, and the element $(u_1^2 + x)/x^4$ of $k(x, h)$ is $x^{1/2} + e$ with $\nu(e) = 17/4$. This is one step only. Squaring again is not a procedure: if $y = x^{1/2} + e$, then $y^2 + x = e^2$, and the term $x^{1/2}$ is lost. That $x^{1/2}$ lies in the closure of $k(x, h)$ follows from Corollary 6.4.2, because $h \notin K_\infty$, or from Corollary 6.3.5.
2. Let $t \in \hat K_\infty \setminus K_\infty$ and $h = t^{p+1}$. The field $k(x, t)$ is dense, so $\Gamma_{k(x,t)} = \mathbb{Z}[1/p]$. The degree $[k(x, t) : k(x, h)]$ is at most $p + 1$, so by (F4) the group $\Gamma_{k(x,h)}$ contains $\mathbb{Z}$ and has a finite index in $\mathbb{Z}[1/p]$. Each proper subgroup of $\mathbb{Z}[1/p]/\mathbb{Z}$ is finite, so it has an infinite index. So $\Gamma_{k(x,h)} = \mathbb{Z}[1/p]$. Choose $z \in k(x, h)$ with $\nu(z) = \nu(t)$, and put $a = h/z^{p+1}$, of value $0$ with residue $\bar a \ne 0$. Let $b$ be the residue of $t/z$. Then $b^{p+1} = \bar a$, and $b$ is a simple root of $Y^{p+1} - \bar a$, because $p + 1$ is prime to $p$. Hensel's lemma gives a root $y$ of $Y^{p+1} - a$ in $h_{\hat K_\infty}(k(x, h))$ with the residue $b$. The roots of $Y^{p+1} - a$ in $\hat K_\infty$ have the values $0$, and their residues are roots of $Y^{p+1} - \bar a$. Two different roots $y, y'$ give $\zeta = y'/y \ne 1$ with $\zeta^{p+1} = 1$, and $1$ is a simple root of $Y^{p+1} - 1$, so the residue of $\zeta$ is not $1$. So different roots have different residues. So $t/z = y$, and $t \in h_{\hat K_\infty}(k(x, h))$. This agrees with Corollary 6.3.5, which gives the same conclusion, because $t$ is separable over $k(x, h)$.
3. The dependence on $x$. Let $u = x + x^{1 + 1/p} \in K_1$ and $w = x^{1/p}$, so $u = w^p(1 + w)$ and $\nu(u) = 1$. The element $w$ is a simple root of $Y^p(1 + Y) - u$, because the derivative is $Y^p$, so $w$ is separable over $k((u))$. The field $k((w))$ has the degree $p$ over $k((u))$, and it is wildly ramified. Let $C_u$ be the closure of $k(u^{1/p^n} : n \ge 0)$ in $\hat K_\infty$. By Lemma 6.2.6, applied to $u$, it is perfect. Then $x \notin C_u$. Indeed, if $x \in C_u$, then $w = x^{1/p} \in C_u$, because $C_u$ is perfect. The perfect hull $Q = \bigcup_nk((u^{1/p^n}))$ of $k((u))$ is dense in $C_u$, and it is henselian, as a union of complete fields. The element $w$ is separable over $Q$, so (F2), applied to $Q(w) \subseteq C_u$, gives $w \in Q$. Then $w$ is separable and purely inseparable over $k((u))$, so $w \in k((u))$. But $\nu(w) = 1/p \notin \mathbb{Z}$. Still $\hat K_\infty = C_u(w)$: the field $C_u(w)$ is finite over $C_u$, so it is closed, and it is perfect by Lemma 6.2.1, so it contains all $x^{1/p^n}$. The extension $C_u(w) | C_u$ is finite and separable. So for each $F$ with $u \in F$ that satisfies (H$_{x,\{1\}}$), Hypothesis (H$_{u,\{1\}}$) holds as well. Hypothesis (H) is stable under this change of $x$. The stronger property "$\hat F$ is the completed perfect hull of $k(u)$" is not: $C_u \ne \hat K_\infty$.

This statement is not in Lean.

In part 3, the field $Q$ is henselian because a polynomial over $Q$ has its coefficients in one complete field $k((u^{1/p^n}))$, and Hensel's lemma there gives the root. In part 1 the series were computed by hand and by computer (Section 6.5).

**Example 6.4.4 (a field that is not rational).** Let $k$ be algebraically closed, let $p = 3$, and let $t = \sum_{i \ge 1}x^{2i - 2 + 3^{-i}} = x^{1/3} + x^{2 + 1/9} + \dots$. Let $\tau = t/x = x^{-2/3} + x^{1 + 1/9} + \dots$, so $\nu(\tau) = -2/3$. The exponents of $t$ have all levels, so $t \notin K_\infty$, and $E = k(x, t) = k(x, \tau)$ is dense in $\hat K_\infty$ by Corollary 6.4.2. Let $\theta$ be a root of $X^3 - X - \tau^2$, and let $F = E(\theta)$ with an extension of $\nu$. The element $\tau$ is transcendental over $k(x)$, so $x$ is transcendental over $k(\tau)$. The polynomial $X^3 - X - \tau^2$ is irreducible over $k(\tau)$, because $\tau^2$ has a pole of order $2$ at infinity, and $2$ is prime to $3$. By the lemma of Gauss it stays irreducible over $k(\tau)(x) = E$, so $[F : E] = 3$. Corollary 6.3.7 gives HR($F$) with the given $x$ and a general $t'$. Here $F = k(\tau, \theta)(x)$, where $\tau^2 = \theta^3 - \theta$. The cubic $\theta^3 - \theta$ has the simple roots $0, 1, -1$, and $p \ne 2$, so $\tau^2 = \theta^3 - \theta$ defines an elliptic curve $D$ over $k$, and $x$ is transcendental over $k(D)$. So $F$ is the function field of the surface $D \times \mathbb{P}^1$. This surface has the irregularity $1$, and the irregularity is a birational invariant, so $F$ is not rational over $k$. This last fact is standard [Har], and the chapter does not prove it. So Corollary 6.3.7 applies to a field that is not rational. Such a field is not in Setting RF, and the proof applies Theorem 3.47.2 only to the rational subfield $k(x, t')$.

This statement is not in Lean.

### What this section does not prove

- Local uniformization of surfaces and of threefolds is known. This section adds nothing to the known results. It tests the method.
- The section does not describe the closed subfields of $P_{x,S}$ for $m \ge 2$.
- It does not give a procedure that computes the approximations of $x^{1/2}$ in Example 6.4.3, part 1. It gives one step, and the density follows from Corollary 6.4.2.
- It does not prove that the surface $D \times \mathbb{P}^1$ is not rational. It quotes this fact.

### Status

- Proposition 6.4.1 and Corollary 6.4.2 are claims with a written proof. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. No outside expert has read them.
- Example 6.4.3 had a check by the same reader, and the series of part 1 were checked by computer (Section 6.5). The wording of part 1 was repaired after that check: it gives one step only. The details of the Hensel argument in part 2 had no check by a second person.
- Example 6.4.4 is elementary, given Corollaries 6.3.7 and 6.4.2 and the quoted fact on the irregularity.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

Proposition 6.4.1 says that the completed perfect hull of $k((x))$ has few closed subfields over $k((x))$. The project does not know a source for this statement, and this was not checked against the literature in full.

- [Abh56s] S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956), 491-526. Used only in remarks: local uniformization of surfaces is known.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Used only in remarks.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Used only in remarks.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hensel's lemma and the fundamental inequality.
- [Har] R. Hartshorne, Algebraic Geometry. Used: the birational invariance of the irregularity, in Example 6.4.4.
