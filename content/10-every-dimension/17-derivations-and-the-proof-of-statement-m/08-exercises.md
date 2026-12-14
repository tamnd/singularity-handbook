---
title: Exercises
nodes: []
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. Except in Exercises 17.8.14 to 17.8.16, 17.8.19, 17.8.23 and 17.8.24, $k$ is a perfect field and fields lie in $\Omega$ as in Section 17.1; "$y \mapsto g$" is the convention of Remark 14.1.7.

**Exercise 17.8.1 (check).** Prove Lemma 17.1.2 directly for $L = k(t_1, \dots, t_n)$, and for $L = k(t_1, \dots, t_n)(\sqrt{t_1})$ with $p \ne 2$: write down $\partial_i$ on $\sqrt{t_1}$ and check that every $k$-derivation of $L$ is $\sum_iD(t_i)\partial_i$.

*Hint.* In the second case $\partial_1\sqrt{t_1} = 1/(2\sqrt{t_1})$ and $\partial_i\sqrt{t_1} = 0$ for $i \ge 2$, by (D1).

**Exercise 17.8.2 (computation).** Let $L = k(x, y)$ with the monomial valuation of weights $(1, \sqrt3)$, that is, $|x| = e^{-1}$, $|y| = e^{-\sqrt3}$ and $|\sum c_{ij}x^iy^j| = \max|x^iy^j|$ over $c_{ij} \ne 0$, as in E4. Find the smallest constants $B_x$ and $B_y$ with $|\partial_xg| \le B_x|g|$ and $|\partial_yg| \le B_y|g|$ for all $g \in L$.

*Hint.* On a monomial, $\partial_x$ multiplies the absolute value by $|x|^{-1}$ or kills it. Prove the bound for polynomials, then for quotients by the quotient rule, and use $g = x$ and $g = y$ for optimality: $B_x = e$ and $B_y = e^{\sqrt3}$.

**Exercise 17.8.3 (check).** Show that Lemma 17.1.4 is sharp: if $c \in C$ has $|T - c| = \rho$, then $g = T - c$ gives $\rho\,|Dg| = |g|$. If the distance $\rho$ is not attained, show that no constant smaller than $\rho^{-1}$ bounds $D$ on $C(T)$.

*Hint.* For the second part take $c_m \in C$ with $|T - c_m| \to \rho$.

**Exercise 17.8.4 (extension).** Let $p \ne 2$, $F = k((x)) \subseteq \Omega$, which is complete and hence henselian, and $g_N = 1 + x^{N + 1/2}$ for $N \ge 0$. Show that the constant $K_{g_N}$ of Lemma 17.1.5 satisfies $K_{g_N} \ge |x|^{-N - 1/2}$. More generally, show that $K_g \ge \operatorname{dist}(g, F)^{-1}$ whenever $g$ has degree at least $2$ over $F$.

*Hint.* Apply the inequality of Lemma 17.1.5 to $P = X - c$ with $c \in F$. For $g_N$ the two conjugates $1 \pm x^{N + 1/2}$ are close, and $c = 1$ is close to both.

**Exercise 17.8.5 (check).** For the arc valuation $L = k(x, y)$, $y \mapsto f(x)$ with $f \in xk[[x]]$ transcendental over $k(x)$, show that both coordinate distances for the basis $(x, y)$ vanish: $\varrho_y = 0$ and $\varrho_x = 0$.

*Hint.* For $\varrho_y$ use the truncations of $f$. For $\varrho_x$, if $f$ has order $1$, invert the series: $x$ is a power series in $y$, and its truncations lie in $k[y]$. In general $k((x))$ is finite over the closure $k((y))$ of $k(y)$, so $x$ is algebraic over the closure of the algebraic closure of $k(y)$, which is algebraically closed by Theorem 5.3.5(b).

**Exercise 17.8.6 (computation).** Let $p \ne 2$ and let $L = k(x, y)$ with $y \mapsto x^{1/2}\varphi(x)$ be the field of Example 14.2.5. For the basis $(x, y)$ show that $\varrho_y = 0$, and that $l = k(x)$ satisfies the conclusion of Proposition 17.2.2. Then show that $l' = k(x^{1/2})$ also satisfies $k(x) \subseteq l' \subseteq k(x)^s \cap L^h$, that $(l', y)$ is a terminal pair for $L$, and that $l' \not\subseteq L$. So the field $l$ of Proposition 17.2.2 is not unique, and it need not lie in $L$.

*Hint.* The elements $x^{1/2}\varphi_M$, with $\varphi_M$ the truncations of $\varphi$, are algebraic over $k(x)$ and converge to $y$. For $l = k(x)$ check Definition 14.2.1 with $l(y) = L$, using Step 1 of Example 14.2.5 for the invariants. Step 2 of Example 14.2.5 gives $x^{1/2} \in L^h$, and $k(x)$ is algebraically closed in the purely transcendental extension $L = k(x)(y)$.

**Exercise 17.8.7 (check).** Prove Corollary 17.2.4 directly for the Gauss valuation on $k(x, y)$, with $|x| = e^{-1}$ and $|\sum c_{ij}x^iy^j| = \max_{c_{ij} \ne 0}|x|^i$: show that $|\partial_xg| \le e|g|$ and $|\partial_yg| \le |g|$ for all $g$.

*Hint.* Polynomials first, then the quotient rule, as in Exercise 17.8.2.

**Exercise 17.8.8 (computation).** In Example 17.2.6, show that $|y - z| > |x|$ for every $z \in k(x^{1/M})$ and every $M \ge 1$ prime to $p$.

*Hint.* The field $k(x^{1/M})$ lies in $k((t^{1/M}))$. Only finitely many $q_m$ lie in $\frac1M\mathbb Z$, so some $t^{q_m}$ with $q_m < 1$ survives in $y - z$.

**Exercise 17.8.9 (extension).** Let $C \subseteq \Omega$ be algebraically closed and $T \in \Omega$ with $\rho = \operatorname{dist}(T, C) > 0$. Let $D^{(m)}$ be the Hasse derivatives of $C(T)$ along $T$ over $C$, so that $g(T + X) = \sum_mD^{(m)}(g)X^m$. Show that $|D^{(m)}g| \le \rho^{-m}|g|$ for all $g \in C(T)$ and $m \ge 0$. Deduce, for the field $L = k(x, y)$ of Example 17.2.6, that the $m$-th coefficient of the translation $g(x, y + X)$ is bounded by $\varrho_y^{-m}|g| = e^m|g|$, and that the translation series converges for $|X| < \varrho_y$.

*Hint.* For $g = a\prod_i(T - c_i)$ one has $g(T + X) = g(T)\prod_i(1 + X/(T - c_i))$, and each factor has $m$-th coefficient of absolute value at most $\rho^{-m}$. The same holds for the inverses $(1 + X/(T - c_i))^{-1}$, and the property is preserved by products. For Example 17.2.6 take $C$ the algebraic closure of $k(x)$ and $T = y$.

**Exercise 17.8.10 (check).** Verify Lemma 17.3.1(a) for $p = 2$ and $\pi = 1$ and all possible $d''$.

*Hint.* The condition $2d'' \le 1$ forces $d'' = 0$, so $n'' \le 1 < 2 = n$.

**Exercise 17.8.11 (check).** Show that the lexicographic order on $\mathbb N^2$ is a well order, and that the measure induction of Theorem 17.3.2 needs no bound on the second entry: a step from $(n, m)$ to $(n'', m'')$ with $n'' < n$ is a descent for every $m''$.

*Hint.* A strictly descending sequence has eventually constant first entry, and then its second entries descend in $\mathbb N$.

**Exercise 17.8.12 (computation).** Let $h \in x^4k[[x]]$ be transcendental over $k(x)$, and let $K = k(x, y)$ with the arc valuation $y \mapsto x + x^2 + h(x)$. Run the proof of Theorem 17.4.1 for $\Psi = \{y^2 - x^3\}$ and $A = k[x]$: find the state, the polynomial $P$, its potential, and a resolving chart in which $y^2 - x^3$ is a unit times a power of $x$.

*Hint.* $P = Y^2 - x^3$ has no zeros in $k(x)$, and the state $(k(x), y)$ has distance $0$, so the potential is $0$. Put $\eta = (y - x)/x^2 = 1 + h/x^2$, as in Example 15.2.5; then $y = x(1 + x\eta)$ and $y^2 - x^3 = x^2\big((1 + x\eta)^2 - x\big)$, with a unit of residue $1$ in $k[x, \eta]_{(x, \eta - 1)}$.

**Exercise 17.8.13 (extension).** Fix $N \ge 1$ and a perfect field $k$. Show that $\mathrm M_N(k)$ follows from Statements O and X in transcendence degree $d$ for $1 \le d \le N - 1$ and Statement $\mathrm T_N$, and that no other instance of the Statements is used. Which instances does $\mathrm M_2(k)$ use?

*Hint.* Follow the proof of Theorem 17.5.1 through Corollary 17.4.2 with $n = N$. For $N = 2$: Statements O and X in transcendence degree $1$, and Statement $\mathrm T_2$, that is, Question 17.2.11, [which Corollary 17.2.14(a) answers, citing the resolution of surfaces]{.unproved latex-cmd="hbwarn"}.

**Exercise 17.8.14 (check).** In Theorem 17.6.3 let $S = F[c_1, \dots, c_s] \setminus \{0\}$. Show that $B = k[B_0]$ equals the ring of fractions $S^{-1}B_0$, that $Q = S^{-1}P_0$, and deduce again that $B_Q = (B_0)_{P_0}$.

*Hint.* $k = S^{-1}F[c]$, and $S \cap P_0 = \emptyset$ because the elements of $S$ are units of $V$. Localizing $S^{-1}B_0$ at $S^{-1}P_0$ is localizing $B_0$ at $P_0$.

**Exercise 17.8.15 (check).** Show that $\mathbb F_p((t))$ is not finitely generated over any perfect subfield.

*Hint.* A perfect subfield is contained in $\bigcap_m\mathbb F_p((t))^{p^m} = \mathbb F_p$. A field finitely generated over $\mathbb F_p$ is countable, and $\mathbb F_p((t))$ is not.

**Exercise 17.8.16 (extension).** Let $k = \mathbb F_p(\lambda)$, $K = k(x)$, and let $v$ be the valuation of $K$ given by the irreducible polynomial $x^p - \lambda \in k[x]$. Show that the residue field of $v$ is $k(\lambda^{1/p})$, which is purely inseparable of degree $p$ over $k$, and that $v$ is absolutely thick, by computing $[\hat K : \hat K^p]$ directly.

*Hint.* The residue field is $k[x]/(x^p - \lambda)$. By Cohen's theorem $\hat K \cong \kappa((\pi))$ with $\kappa = k(\lambda^{1/p})$ and $\pi = x^p - \lambda$, and $\operatorname{pdeg}\kappa = 1$ by Theorem 3.2.4(b). So $[\hat K : \hat K^p] = p^2 = [K : K^p]$.

**Exercise 17.8.17 (check).** Let $L$ be as in Question 17.2.11. (a) Suppose that $L = l(T)$ for a function field $l$ in $\Omega$ with $\operatorname{rr}(l) = 1$ and $s(l) = 0$, and with $T$ transcendental over $l$. Show that $(l, T)$ is a terminal pair for $L$. (b) Suppose that for some separating transcendence basis $t_1, t_2$ of $L/k$ one of the coordinate distances is $0$. Show that $L$ has a terminal pair. So Question 17.2.11 is about fields of neither kind.

*Hint.* (a) Check Definition 14.2.1 with $l(T) = L$; $T$ is transcendental over $l$ by transcendence degree. (b) Proposition 17.2.2.

**Exercise 17.8.18 (check).** Let $h \in x^3k[[x]]$ be transcendental over $k(x)$, $L = k(x, y)$ with the arc valuation $y \mapsto x + x^2 + h(x)$, and $D = \partial_y$. Show that $|Dg| \le |x|^{-1}|g|$ holds for $g = x$ and $g = y$ but fails for $g = y - x$. Conclude that the bound of Definition 17.1.1 must be checked on all of $L$, and that the set of $g \in L^\times$ satisfying it is closed under products and inverses but not under sums.

*Hint.* $|y| = |x|$ and $|y - x| = |x|^2$, while $D(y - x) = 1$. For products, $|D(gh)| \le \max(|g||Dh|, |h||Dg|)$; for inverses, $D(g^{-1}) = -Dg/g^2$.

**Exercise 17.8.19 (check).** Let $k = \mathbb F_p(\lambda)$ and $L = k(x)$ with the $x$-adic valuation. Show that the absolute derivation $\partial_\lambda$, with $\partial_\lambda\lambda = 1$ and $\partial_\lambda x = 0$, satisfies $|\partial_\lambda g| \le |g|$ for all $g \in L$. Compare with Proposition 17.6.2(b).

*Hint.* For $g = \sum_ic_i(\lambda)x^i \in k[x]$, $\partial_\lambda g = \sum_ic_i'(\lambda)x^i$ has order at least that of $g$. Then use the quotient rule.

**Exercise 17.8.20 (check).** Let $L/k$ be a function field of transcendence degree $n$. Show that $\operatorname{Der}_k(L)$ has dimension $n$ over $L$, and that a $k$-derivation is determined by its values on a separating transcendence basis. Use this to reduce Lemma 17.1.2 to the partial derivatives.

*Hint.* Proposition 3.2.5 says that a separating transcendence basis is a $p$-basis of $L$, and Theorem 3.3.4(a) describes $\operatorname{Der}(L) = \operatorname{Der}_k(L)$.

**Exercise 17.8.21 (computation).** Let $F$ be a henselian valued field of rank one, $g \in \mathcal O_F[X]$ monic, $\alpha$ a root of $g$ with $|\alpha| = 1$ and $|g'(\alpha)| = 1$, and $D$ a derivation of $F$ with $|Dc| \le B|c|$ for all $c \in F$. Show that the unique extension of $D$ to $F(\alpha)$ satisfies $|D\alpha| \le B|\alpha|$. Compare with the constant $K_g$ of Lemma 17.1.5.

*Hint.* By (D1), $D\alpha = -g^D(\alpha)/g'(\alpha)$, and the coefficients of $g^D$ have absolute value at most $B$.

**Exercise 17.8.22 (check).** (a) Let $(a, 0)$ be a Krasner pair for a state $(l, U)$ with $|U| < 1$ whose first measure entry $n$ is positive, as in Lemma 17.3.1, and suppose that the first measure entry does not change in the step to $(l(a), U - a)$. Show that the root degree sum drops. (b) Suppose that a step in case W-in, given by Statement X, leads from a state with measure $(n, m)$, where $n > 0$, to a state $(l', U')$ with polynomial $\psi'$ and $\mathrm{rds}(l', \psi') > m$. Show that the measure still drops. Which parts of Lemma 17.3.1 are used? Show by an example that both parts fail without the hypothesis $n > 0$.

*Hint.* (a) is the second half of the proof of Lemma 17.3.1(c). (b) Lemma 17.3.1(b), since $|U'| < 1$ and $p\,\mathrm{pot}(l', U', \psi') \le \mathrm{pot}(l, U, \psi)$; then Exercise 17.8.11.

**Exercise 17.8.23 (check).** Let $k = \mathbb F_p(\lambda)$. Show: (a) the absolute derivation $\partial_\lambda$ of $k(x)$ is a derivation that does not vanish on $k$, so $\operatorname{Der}(k(x)) \ne \operatorname{Der}_k(k(x))$; (b) the function field $k(\lambda^{1/p}, x)$ has no separating transcendence basis over $k$, so Lemma 17.1.2 has no analogue for it; (c) the $p$-th power criterion fails with derivations over $k$ (Example 16.4.7). Name the place in Sections 17.1 to 17.5 where each of these properties of a perfect field is used.

*Hint.* (b) If $t$ were a separating transcendence basis, $\lambda^{1/p}$ would be separable over $k(t)$; it is purely inseparable over $k(t)$ and not in $k(t)$, since $\{\lambda, t\}$ is a $p$-basis of $k(t)$. For the places: (a) in the conventions of Section 17.1 and in Proposition 17.1.7; (b) in Lemma 17.1.2 and Definition 17.1.3; (c) in the exchange of Section 16.6, which Statement X uses.

**Exercise 17.8.24 (extension).** In Theorem 17.6.3 suppose that $e = 0$. Show that $k$ is perfect, so that Theorem 17.5.1 applies to $k$ itself, and that Theorem 17.6.3 then passes Statement M from $F$ to the finite extension $k$ of $F$ with no change of transcendence degree. Show also that for $n = 0$ both $\mathrm M_0(F)$ and $\mathrm M_0(k)$ hold for trivial reasons.

*Hint.* A field finitely generated and algebraic over $F$ is finite over $F$, and an algebraic extension of a perfect field is perfect. For $n = 0$: a valuation ring containing $k$ of a field algebraic over $k$ is the whole field, as in the proof of Theorem 17.5.1, so there is no rank one valuation ring to consider.
