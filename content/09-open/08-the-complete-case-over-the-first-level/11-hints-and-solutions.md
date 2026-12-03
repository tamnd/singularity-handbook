---
title: Hints and solutions to the exercises of Part 8
nodes: []
sources: [Kap42, Kuh-book, Lan02, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Hints and solutions to the exercises of Part 8

This section gives solutions to the 51 exercises at the ends of Sections 8.1 to 8.9. Exercise 8.n.j is exercise j of Section 8.n. We state each exercise in a short form first. For the harder exercises a short hint comes before the solution, so that a reader can stop after the hint and try again. The solutions use only the statements of Part 8 and the statements that those sections cite, and we give each reference with its number. The section proves no new result. Section 8.10 has its own exercises, and this section does not treat them. The solutions are not in Lean.

### What this section uses

From this chapter: the definitions and statements of Sections 8.1 to 8.9, each with its number at the place of use. From Volume 9: Lemma 3.43.2 (D1), Lemma 4.6.10, Theorem 5.14.4, part 2 (through Theorem 8.8.2), Lemma 7.2.2, part 3, and the fact (F3) of Section 7.2, in the form that Section 8.5 quotes, and Example 3.57.14. From Volume 1: Proposition 6.2.5 (a separating transcendence basis is a $p$-basis). From Volume 3: Definition 4.1.1 and Proposition 4.1.6 (local uniformization and its affine form). We also use the lemma of Gauss on primitive polynomials [Lan02, Chapter IV, Section 2].

We use the notation of the chapter. In particular $K_0 = k(x)$, $\Gamma = w(\mathbb{Z}^m)$ with $w(n) = \sum_in_i\nu(x_i)$, $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$, and for a subfield $A$ of the complete field $\Omega$ we write $\bar A$ for the closure of $A$ and $h(A)$ for the henselization of $A$ in $\Omega$.

### Section 8.1 (the theorem and the plan)

**Exercise 8.1.1.** In the setting of Target T4, show that $\nu(x_1) \ne 0$, so that $\Gamma_F \ne 0$.

*Solution.* By Definition 8.1.1 the values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. If $\nu(x_1) = 0$, then $1 \cdot \nu(x_1) + 0 \cdot \nu(x_2) + \dots + 0 \cdot \nu(x_m) = 0$ is a linear relation with a nonzero coefficient. This is false. So $\nu(x_1) \ne 0$. The value $\nu(x_1)$ lies in $\Gamma_F$, because $x_1 \in F^\times$. So $\Gamma_F \ne 0$. $\square$

**Exercise 8.1.2.** Let $t \in \hat F$. Show that $\Lambda(t) = \infty$ if and only if $t \in \bar K_0$.

*Solution.* We work in $\Omega = \hat F$, which is complete with real values. Let $\Lambda(t) = \infty$. Then for each integer $r \ge 1$ the number $r$ is not an upper bound of the set $\{\nu(t - a) : a \in K_0\}$, so there is $a_r \in K_0$ with $\nu(t - a_r) > r$. So $a_r \to t$, and $t \in \bar K_0$. Conversely, let $t \in \bar K_0$. Then there is a sequence $(a_r)$ in $K_0$ with $a_r \to t$, that is, $\nu(t - a_r) \to \infty$. So the supremum $\Lambda(t)$ is $\infty$. This is Lemma 8.2.7, part 3. $\square$

**Exercise 8.1.3.** In Example 8.1.7, show that $(x_1, x_2, t_1^p + x_1, t_2)$ is not a $p$-basis of $E_2$.

*Solution.* Put $b = t_1^p + x_1$. Then $b \in E_2^p(x)$, because $t_1^p \in E_2^p$ and $x_1 \in E_2^p(x)$. So $E_2^p(x_1, x_2, b, t_2) = E_2^p(x_1, x_2, t_2)$. By Lemma 7.2.2, part 3, this field has the degree at most $p^3$ over $E_2^p$. The field $E_2$ is finitely generated over the perfect field $k$ with $\operatorname{trdeg}_kE_2 = 4$, so $[E_2 : E_2^p] = p^4$ by (F3), part 1. So $E_2^p(x_1, x_2, b, t_2) \ne E_2$, and the family is not a $p$-basis. By Lemma 7.2.2, part 3, it is not even $p$-independent, because the degree is less than $p^4$.

The family is still a transcendence basis of $E_2/k$. Indeed $t_1$ is a root of $X^p - (b - x_1)$, so $E_2$ is algebraic over $k(x_1, x_2, b, t_2)$, and four elements that generate a field of transcendence degree $4$ up to an algebraic extension are algebraically independent. By Volume 1, Proposition 6.2.5, each separating transcendence basis is a $p$-basis. So this transcendence basis is not separating. $\square$

**Exercise 8.1.4.** Let $m = 1$. Show that $\lambda = \infty$ for each triple in the setting of Target T4.

*Solution.* Take $\Omega = \hat F$ and $t = t_1$. By Definition 8.1.1, $t_1$ is immediate over $K_0$. If $\lambda < \infty$, then Lemma 8.6.3, part 2, gives $m \ge 2$. So $m = 1$ forces $\lambda = \infty$.

We also give the direct argument of the hint. Assume that $\lambda < \infty$. Lemma 8.6.3, part 3, gives $a_r \in K_0$ such that the values $\nu(t_1 - a_r)$ increase strictly with the limit $\lambda$. These values lie in the value group of $K_0(t_1)$, and this group is $\Gamma = \mathbb{Z}\nu(x_1)$, because $t_1$ is immediate over $K_0$. By Exercise 8.1.1, $\nu(x_1) \ne 0$, so $\Gamma$ is a discrete subgroup of $\mathbb{R}$. The interval $[\nu(t_1 - a_1), \lambda]$ contains only finitely many elements of $\Gamma$. A strictly increasing sequence in this finite set does not exist. This is a contradiction, so $\lambda = \infty$. $\square$

### Section 8.2 (dense subfields, closures and henselizations)

**Exercise 8.2.1.** Let $\Gamma_L \ne 0$. Show that $E$ is dense in $L$ if and only if for each $z \in L$ and each $\gamma \in \Gamma_L$ there is $c \in E$ with $\nu(z - c) \ge \gamma$.

*Solution.* If $E$ is dense in $L$, then Definition 8.2.1 gives $c$ with $\nu(z - c) > \gamma$, and so $\nu(z - c) \ge \gamma$. Conversely, assume the condition with $\ge$. Let $z \in L$ and $\gamma \in \Gamma_L$. The group $\Gamma_L$ is not $0$, so it contains an element $\delta \ne 0$, and then $|\delta| \in \Gamma_L$ is positive. Put $\gamma' = \gamma + |\delta| \in \Gamma_L$. The condition gives $c \in E$ with $\nu(z - c) \ge \gamma' > \gamma$. So $E$ is dense in $L$. $\square$

**Exercise 8.2.2.** Let $E \subseteq E' \subseteq L$, let $E$ be dense in $E'$, and let $E'$ be dense in $L$. Show that $E$ is dense in $L$.

*Solution.* Let $z \in L$ and $\gamma \in \Gamma_L$. Since $E'$ is dense in $L$, there is $c' \in E'$ with $\nu(z - c') > \gamma$. By Lemma 8.2.2, part 2, for the dense subfield $E'$ of $L$, we have $\Gamma_{E'} = \Gamma_L$, so $\gamma \in \Gamma_{E'}$. Since $E$ is dense in $E'$, there is $c \in E$ with $\nu(c' - c) > \gamma$. The ultrametric inequality gives $\nu(z - c) \ge \min(\nu(z - c'), \nu(c' - c)) > \gamma$. $\square$

**Exercise 8.2.3.** Show that a field with the trivial valuation is henselian.

*Hint.* Let $w$ extend the trivial valuation of $K$ to an algebraic extension. Show that $w(x) < 0$ is impossible for each $x \ne 0$, and apply this also to $1/x$.

*Solution.* Let $L/K$ be an algebraic extension, and let $w$ be a valuation of $L$ that extends the trivial valuation of $K$. Let $x \in L^\times$, with the equation $x^n + c_{n-1}x^{n-1} + \dots + c_0 = 0$ over $K$. Assume that $w(x) < 0$. For $i < n$ with $c_i \ne 0$ we have $w(c_i) = 0$, so $w(c_ix^i) = iw(x) > nw(x) = w(x^n)$. So the term $x^n$ has a value smaller than each other nonzero term, and the ultrametric rule gives $w(x^n + \dots + c_0) = nw(x) < \infty$. This contradicts the equation. So $w(x) \ge 0$. The element $1/x$ is also algebraic over $K$, so $w(1/x) \ge 0$. So $w(x) = 0$ for each $x \in L^\times$, and $w$ is trivial. So the trivial valuation is the only extension of the valuation of $K$ to $L$. This holds for each algebraic extension $L$, so $K$ is henselian.

The same fact in the form of Hensel's lemma: the valuation ring of $K$ is $K$, its maximal ideal is $0$, and the residue map is the identity. So a simple root of the reduction of a monic polynomial is a root of the polynomial itself, and Hensel's lemma holds with $a = a_0$. $\square$

**Exercise 8.2.4.** Let $(K, \nu)$ have rank one. Show that $K^h$ embeds in $\hat K$ over $K$, and that the closure of $K^h$ in $\hat K$ is $\hat K$.

*Solution.* The completion $\hat K$ is complete with real values, so it is henselian by Lemma 8.2.4, part 1. Lemma 8.2.3, applied to $H = \hat K$, gives an embedding $K^h \to \hat K$ over $K$ that respects the valuations. Its image is the henselization $h(K)$ of $K$ inside $\Omega = \hat K$. We have $K \subseteq h(K) \subseteq \hat K$, and $\bar K = \hat K$, because $K$ is dense in its completion. So $h(K) \subseteq \bar K$, and Lemma 8.2.5, part 2, gives $\overline{h(K)} = \bar K = \hat K$. Lemma 8.2.6, part 2, gives the same result. $\square$

**Exercise 8.2.5.** In Example 8.2.9, let $\operatorname{char}k = 2$. Show that $X^2 - (1 + u)$ has the root $1 + u^{1/2}$ only in an inseparable extension, and that $1 + u$ is not a square in $k((u))$.

*Solution.* Let $s = 1 + u^{1/2}$ in an algebraic closure of $k((u))$. In characteristic $2$ we have $s^2 = 1 + 2u^{1/2} + u = 1 + u$, and $X^2 - (1 + u) = X^2 - s^2 = (X - s)^2$. So $s$ is the only root, and it is a double root. Next, $1 + u$ is not a square in $k((u))$. Let $a = \sum_{n \ge n_0}a_nu^n \in k((u))$. In characteristic $2$ the cross terms $2a_ia_ju^{i+j}$ vanish, so $a^2 = \sum_na_n^2u^{2n}$ has only even exponents. The series $1 + u$ has the coefficient $1$ at the odd exponent $1$. So $s \notin k((u))$. So $k((u))(s)$ has the degree $2$ over $k((u))$, and it is purely inseparable, because $s^2 \in k((u))$. This is the only extension that contains a root.

The proof does not use that $k$ is perfect, so this hypothesis of the exercise is not needed. The example shows why Example 8.2.9 asks $\operatorname{char}k \ne 2$: in characteristic $2$ the reduction $X^2 - 1 = (X - 1)^2$ has no simple root, and Lemma 8.2.4, part 1, does not apply. $\square$

**Exercise 8.2.6.** Let $A \subseteq \Omega$ have rank one, and let $B$ be a finite separable extension of $A$ inside $h(A)$. Show that $h(B) = h(A)$ and $\bar B = \bar A$.

*Solution.* We have $A \subseteq B \subseteq h(A)$. Lemma 8.2.5, part 4, gives $h(B) = h(A)$. By Lemma 8.2.5, part 1, $h(A) \subseteq \bar A$, so $B \subseteq \bar A$, and Lemma 8.2.5, part 2, gives $\bar B = \bar A$. The proof uses only $A \subseteq B \subseteq h(A)$. So the conditions "finite" and "separable" are not needed. They hold in any case for a finitely generated $B$, because $h(A)$ is separable algebraic over $A$. $\square$

### Section 8.3 (states and the property M)

**Exercise 8.3.1.** Show that "later than" is transitive.

*Solution.* Let $(A_1, D_1)$ be later than $(A_0, D_0)$, and let $(A_2, D_2)$ be later than $(A_1, D_1)$. Then $A_0 \subseteq A_1 \subseteq A_2$. Each element of $D_0$ is a monomial of $(A_1, D_1)$. Each element of $D_1$ is a monomial of $(A_2, D_2)$, and $A_1 \subseteq A_2$. So Lemma 8.3.4, rule (D), applied to $(A, D) = (A_1, D_1)$ and $(A', D') = (A_2, D_2)$, shows that each monomial of $(A_1, D_1)$ is a monomial of $(A_2, D_2)$. So each element of $D_0$ is a monomial of $(A_2, D_2)$, and $(A_2, D_2)$ is later than $(A_0, D_0)$ (Definition 8.3.3, part 5). $\square$

**Exercise 8.3.2.** Let $\Sigma \subseteq F^\times$ be totally ordered by divisibility in a state $(A, D)$, and let $a, b \in \Sigma$. Show that $a \mid b$ in $A$ if and only if $\nu(a) \le \nu(b)$.

*Solution.* Let $\nu(a) \le \nu(b)$. The elements $a$ and $b$ are comparable for divisibility in $A$, because $\Sigma$ is totally ordered. Rule (C) of Lemma 8.3.4 gives $a \mid b$. Conversely, let $a \mid b$. Then $b/a \in A \subseteq \mathcal{O}_F$, so $\nu(b) - \nu(a) = \nu(b/a) \ge 0$. $\square$

**Exercise 8.3.3.** In Example 8.3.8, write down the state of the chart $u_1 = w\,w_1$. Show that it is later than $(A, D)$, and that $w \mid u_1$ in it.

*Solution.* Put $w_1 = u_1/w = u_1^2/u_2$. Then $\nu(w_1) = 1 - (\sqrt2 - 1) = 2 - \sqrt2 > 0$. We have $u_1 = ww_1$ and $u_2 = u_1w = w^2w_1$, so $F = k(u_1, u_2) = k(w, w_1)$. The field $F$ has transcendence degree $2$, so $w$ and $w_1$ are algebraically independent over $k$. Let
$$A' = k[w, w_1]_{(w, w_1)}, \qquad D' = \{w, w_1\}.$$
The monomial $w^iw_1^j$ has the value $i(\sqrt2 - 1) + j(2 - \sqrt2) = (2j - i) + (i - j)\sqrt2$. This value is $0$ only for $i = j = 0$, so distinct pairs $(i, j)$ give distinct values. By the ultrametric rule, a nonzero polynomial $P(w, w_1)$ has the least value of its terms. So $\nu(P) = 0$ if $P(0, 0) \ne 0$, and $\nu(P) > 0$ if $P \in (w, w_1)$. So $\nu$ dominates $A'$. The ring $A'$ is a regular local ring of dimension $2$, essentially of finite type over $k$, with the fraction field $F$ and the regular system of parameters $(w, w_1)$. So $(A', D')$ is a state.

It is later than $(A, D)$, where $A = k[u_1, w]_{(u_1, w)}$ and $D = \{u_1, w\}$. A polynomial $Q(u_1, w)$ becomes $Q(ww_1, w) \in k[w, w_1]$, and if $Q(0, 0) \ne 0$, then $Q(ww_1, w)$ has the same nonzero constant term, so it is a unit of $A'$. So $A \subseteq A'$. The element $w$ lies in $D'$, and $u_1 = ww_1$ is a monomial of $(A', D')$. So $(A', D')$ is later than $(A, D)$. Last, $u_1/w = w_1 \in A'$, so $w \mid u_1$ in $A'$. This agrees with Exercise 8.3.2, because $\nu(w) = \sqrt2 - 1 < 1 = \nu(u_1)$. $\square$

**Exercise 8.3.4.** Let $(A, D)$ be a state of $F$. Show that $\dim A + \operatorname{trdeg}_k\kappa_A = \operatorname{trdeg}_kF$, and that $\kappa_A$ is a subfield of $\kappa_F$.

*Solution.* The ring $A$ is a local domain, essentially of finite type over $k$, with the fraction field $F$ (Definition 8.3.3, part 2). So Lemma 3.43.2 (D1) applies and gives $\dim A + \operatorname{trdeg}_k\kappa_A = \operatorname{trdeg}_kF$. For the second claim, $\nu$ dominates $A$: $A \subseteq \mathcal{O}_F$ and $\mathfrak{m}_F \cap A = \mathfrak{m}_A$. So the composite map $A \to \mathcal{O}_F \to \kappa_F$ is a ring homomorphism over $k$ with the kernel $\mathfrak{m}_F \cap A = \mathfrak{m}_A$. It induces an injective homomorphism $\kappa_A = A/\mathfrak{m}_A \to \kappa_F$ over $k$. So $\kappa_A$ is a subfield of $\kappa_F$. In particular $\dim A \ge \operatorname{trdeg}_kF - \operatorname{trdeg}_k\kappa_F$. $\square$

**Exercise 8.3.5.** Let $\nu$ be the trivial valuation of $F$. Show that $(F, \varnothing)$ is a state and that M($F$) holds.

*Solution.* Here $\mathcal{O}_F = F$ and $\mathfrak{m}_F = 0$. Let $B$ be an affine model of $F/k$, for example the $k$-algebra generated by a finite set of generators of the field $F$. The ideal $(0)$ of the domain $B$ is prime, and $B_{(0)} = F$. So $F$ is a local ring essentially of finite type over $k$. It is a field, so it is a regular local ring of dimension $0$, with the empty regular system of parameters, and its fraction field is $F$. It is dominated by $\nu$, because $F \subseteq \mathcal{O}_F$ and $\mathfrak{m}_F \cap F = 0 = \mathfrak{m}_F$. So $(F, \varnothing)$ is a state.

Now let $(A_0, D_0)$ be a state, and let $\Sigma \subseteq F^\times$ be finite. By domination $\mathfrak{m}_{A_0} = \mathfrak{m}_F \cap A_0 = 0$. So $A_0$ is a field with the fraction field $F$, and $A_0 = F$. A regular system of parameters of a field is empty, so $D_0 = \varnothing$. The state $(F, \varnothing)$ is later than $(A_0, D_0)$. Each element of $\Sigma$ is a unit of $F$, so it is a monomial of $(F, \varnothing)$. For $a, b \in \Sigma$ we have $b/a \in F$, so $a \mid b$, and $\Sigma$ is totally ordered by divisibility. So M($F$) holds. $\square$

**Exercise 8.3.6.** Show that Lemma 8.3.6 gives Volume 3, Definition 4.1.1, for each model on which $\nu$ has a center.

*Solution.* Assume M($F$). Let $X$ be a model of $F/k$ on which $\nu$ has a center $x$. Let $\operatorname{Spec}A_0$ be an affine open subset of $X$ that contains $x$, and let $S$ be a finite set of generators of $A_0$ over $k$. Then $S \subseteq \mathcal{O}_{X, x} \subseteq \mathcal{O}_F$. Lemma 8.3.6 with $Z = S$ gives an affine model $B'$ with $S \subseteq B' \subseteq \mathcal{O}_F$ such that $B'_{\mathfrak{m}_F \cap B'}$ is regular. Now follow the second half of the proof of Volume 3, Proposition 4.1.6, with $A = B'$. Let $Y$ be a projective closure of $\operatorname{Spec}B'$, and let $X'$ be the closure of the image of $\operatorname{Spec}F$ in $X \times_kY$. The projection $X' \to X$ is proper and birational. The center $x'$ of $\nu$ on $X'$ exists by the valuative criterion of properness, as in the remark after Volume 3, Definition 4.1.1. Near $x'$ the scheme $X'$ is the closed subscheme of $\operatorname{Spec}A_0 \times_k\operatorname{Spec}B'$ defined by the image of $A_0 \otimes_kB' \to F$. This image is $B'$, because $A_0 = k[S] \subseteq B'$. So $\mathcal{O}_{X', x'} = B'_{\mathfrak{m}_F \cap B'}$, and it is regular. This is the condition of Volume 3, Definition 4.1.1, for $X$. In short: Lemma 8.3.6 gives the condition of Volume 3, Proposition 4.1.6, and the converse part of that proposition gives Definition 4.1.1. $\square$

### Section 8.4 (the completion principle)

**Exercise 8.4.1.** Let $s = 0$ in Theorem 8.4.9. Show directly that M($F$) follows from M($E$) by Lemmas 8.4.8 and 8.4.3.

*Solution.* For $s = 0$ we have $E(y) = E$, and $F$ is a finite separable extension of $E$ in which $E$ is dense. By Lemma 8.3.2, $E$ is a valued function field over $k$. By Lemma 8.2.2, part 2, $\Gamma_E = \Gamma_F$, so $E$ has rank one. Lemma 8.4.8 with $K = E$ gives an embedding $\sigma \colon F \to E^h$ over $E$ that respects the valuations. The field $\sigma(F)$ satisfies $E \subseteq \sigma(F) \subseteq E^h$ and $[\sigma(F) : E] = [F : E] < \infty$, and its valuation is the restriction of the valuation of $E^h$. Lemma 8.4.3 with $K = E$ gives M($\sigma(F)$). The map $\sigma \colon F \to \sigma(F)$ is an isomorphism of valued function fields over $k$, and M is invariant under such maps (the remark after Definition 8.3.5). So M($F$) holds. Proposition 8.4.7 is not used, because there are no variables $y$. $\square$

**Exercise 8.4.2.** Show that the condition $\nu(t_i) > 0$ in Lemma 8.4.4 cannot be omitted.

*Solution.* Let $R' = R_E[t]_{(\mathfrak{m}, t)}$ as in the lemma. The element $t_1$ lies in the maximal ideal $(\mathfrak{m}, t)R'$. If $\nu(t_1) = 0$, then $t_1 \in \mathfrak{m}_{R'}$ but $t_1 \notin \mathfrak{m}_F$, so $\mathfrak{m}_F \cap R' \ne \mathfrak{m}_{R'}$, and $\nu$ does not dominate $R'$. If $\nu(t_1) < 0$, then $t_1 \in R'$ but $t_1 \notin \mathcal{O}_F$, so $R' \not\subseteq \mathcal{O}_F$. In both cases part 1 of the lemma fails, and $(R', D_E)$ is not a state.

Such elements exist. Let $F = k(u, v)$ inside $k(v)((u))$, with $\nu = \operatorname{ord}_u$, let $E = k(u)$, and let $(R_E, D_E) = (k[u]_{(u)}, \{u\})$. The element $v$ is transcendental over $E$, and $\nu(v) = 0$. The element $v/u$ is also transcendental over $E$, and $\nu(v/u) = -1$. With $t_1 = v$ the ring $R' = k[u, v]_{(u, v)}$ is not dominated by $\nu$. With $t_1 = v/u$ the ring $R'$ is not contained in $\mathcal{O}_F$. $\square$

**Exercise 8.4.3.** Let $s = 1$ and $g = Y^n$. Show that $g^{[j]} = \binom{n}{j}Y^{n-j}$, and that $(Y^p)^{[1]} = 0$ and $(Y^p)^{[p]} = 1$ in characteristic $p$.

*Solution.* By the binomial theorem, $(Y + W)^n = \sum_{j = 0}^n\binom{n}{j}Y^{n-j}W^j$ in $E[Y, W]$. Definition 8.4.5 reads off the coefficient of $W^j$, so $g^{[j]} = \binom{n}{j}Y^{n-j}$, and $g^{[j]} = 0$ for $j > n$. In characteristic $p$ we have $(Y + W)^p = Y^p + W^p$, because $p$ divides $\binom{p}{j}$ for $0 < j < p$. So $(Y^p)^{[j]} = 0$ for $0 < j < p$, in particular $(Y^p)^{[1]} = 0$, and $(Y^p)^{[p]} = 1$.

The ordinary derivatives give $D^j(Y^p) = p(p - 1) \cdots (p - j + 1)Y^{p - j}$, which is $0$ in characteristic $p$ for each $j \ge 1$. In characteristic $0$ the Taylor formula reads $g(y) = \sum_j\frac{1}{j!}D^jg(c)(y - c)^j$. In characteristic $p$ the factor $1/p!$ does not exist, and the derivatives $D^jg$ alone lose the term $(y - c)^p$ of $y^p = c^p + (y - c)^p$. The Hasse derivatives satisfy $j!\,g^{[j]} = D^jg$ and give the Taylor identity $g(y) = \sum_jg^{[j]}(c)(y - c)^j$ in each characteristic. $\square$

**Exercise 8.4.4.** In Example 8.4.10, take $c = u$ in place of $c = u + u^2$. Show that $g(c) = 0$, so that part 3 of Lemma 8.4.6 fails for this $c$.

*Solution.* We have $g(u) = u^2 - u \cdot u = 0$. Part 3 of Lemma 8.4.6 asks $g(c) \ne 0$ and $\nu(g(c)) = \nu(g(w)) = 3$, so it fails. The proof of Lemma 8.4.6 does not produce this $c$. It chooses $c$ with $\nu(w - c) > \rho$, where $\rho$ is larger than $\nu(\mu) = 2$. For $c = u$ we have $\nu(w - u) = \nu(u^2 + u^6 + \cdots) = 2$, which is not larger than $\rho$. So $c = u$ is too far from $w$: it is the root $u$ of $g$, and not an approximation of $w$. $\square$

**Exercise 8.4.5.** Let $(K, \nu)$ be henselian of rank one, and let $F$ be a finite separable extension of $K$ in which $K$ is dense. Show that $F = K$.

*Solution.* This is the last claim of Lemma 8.4.8. In detail, Lemma 8.4.8 gives an embedding $\sigma$ of $F$ in $K^h$ over $K$. By Lemma 8.2.4, part 3, $K^h = K$, because $K$ is henselian. So $\sigma(F) = K$, and $[F : K] = [\sigma(F) : K] = 1$. So $F = K$. Lemma 8.9.1 uses this form, with $K = h(k(y))$ and $F = F^h$. $\square$

**Exercise 8.4.6.** In Example 8.4.11, show that $E$ is not algebraically maximal.

*Solution.* By Example 8.4.11, part 2, $F = E(w)$ is an algebraic extension of $E$ of degree $p > 1$. By part 1, $E$ is dense in $F$, so $F/E$ is immediate by Lemma 8.2.2, part 2. So $F$ is a proper immediate algebraic extension of $E$, and $E$ is not algebraically maximal. Part 6 of the example says the same thing in terms of the defect: the defect of $F/E$ is $p$. $\square$

### Section 8.5 (p-bases and the value group)

**Exercise 8.5.1.** Let $F$ be finitely generated over the perfect field $k$ of characteristic $p$, with $\operatorname{trdeg}_kF = n$, and let $\nu$ be a valuation of $F$. Show that $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F \le n$.

*Solution.* Let $[\gamma_1], \dots, [\gamma_r]$ be linearly independent classes in $\Gamma_F/p\Gamma_F$, and choose $x_i \in F^\times$ with $\nu(x_i) = \gamma_i$. Lemma 8.5.1 gives $[F^p(x) : F^p] = p^r$. We have $F^p(x) \subseteq F$, and $[F : F^p] = p^n$ by (F3), part 1. So $p^r \le p^n$, and $r \le n$. Each finite linearly independent family of the $\mathbb{F}_p$-vector space $\Gamma_F/p\Gamma_F$ has at most $n$ elements, so its dimension is at most $n$. $\square$

**Exercise 8.5.2.** Let $E = k(u^p) \subseteq F = k(u)$, with $k$ perfect. Show that $E = E^p(u^p)$ but $F \ne F^p(u^p)$.

*Solution.* The field $k$ is perfect, so $E^p = k(u^{p^2})$ and $F^p = k(u^p) = E$. So $E^p(u^p) = k(u^{p^2}, u^p) = k(u^p) = E$. On the other side, $F^p(u^p) = E(u^p) = E$. The element $u$ is a root of $X^p - u^p = (X - u)^p$ over $E$, and $u \notin E$, because each element of $k(u^p)$ is a quotient of polynomials in $u^p$ and $u$ is not (compare the exponents modulo $p$, as in Exercise 8.5.4). So $[F : E] = p$, and $F^p(u^p) = E \ne F$. In Lemma 8.5.2, part 3, with $y = (u^p)$ and $n = 1$, the hypothesis $E = E^p(y)$ holds, but $F/E$ is purely inseparable, and the conclusion $F = F^p(y)$ fails. So part 3 needs the separability of $F/E$. $\square$

**Exercise 8.5.3.** In Example 8.5.7, let $x_1 = u^p$. Show that no $t_1$ puts $(F, u^p, t_1)$ in the setting of Target T4.

*Solution.* Assume that $(F, u^p, t_1)$ is in the setting. Then $m = 1$ and $\Gamma = \mathbb{Z}\nu(u^p) = p\mathbb{Z}$. Theorem 8.5.3, part 2, gives $\Gamma_F = \Gamma = p\mathbb{Z}$. But $u \in F$ and $\nu(u) = 1 \notin p\mathbb{Z}$. This is a contradiction. So for each $t_1 \in \hat F$, either $t_1$ is not immediate over $k(u^p)$ or $F \not\subseteq \overline{k(u^p, t_1)}$. $\square$

**Exercise 8.5.4.** In Example 8.5.7, show that $F^p(u) = k(u, w^p)$, and show directly that $w \notin k(u, w^p)$.

*Solution.* The field $k$ is perfect, so $F^p = k(u^p, w^p)$, and $F^p(u) = k(u^p, w^p, u) = k(u, w^p)$. The element $w^p$ is transcendental over $k(u)$, because $w$ is. So each element of $k(u, w^p)$ is $P(w^p)/Q(w^p)$ with $P, Q \in k(u)[X]$ and $Q \ne 0$. Assume that $w = P(w^p)/Q(w^p)$. Then $w$ is a root of $R(X) = XQ(X^p) - P(X^p) \in k(u)[X]$. The exponents of the terms of $XQ(X^p)$ are $1$ modulo $p$, and the exponents of the terms of $P(X^p)$ are $0$ modulo $p$. So no cancellation occurs, and $R \ne 0$, because $Q \ne 0$. This contradicts the transcendence of $w$ over $k(u)$. So $w \notin k(u, w^p)$. The same argument shows that $[k(u, w) : k(u, w^p)] = p$, as in the hint. $\square$

**Exercise 8.5.5.** Let $(x, b_1, \dots, b_s)$ be a $p$-basis of $F$, and let $z \in F \setminus F^p(x)$. Show that $(x, z, b_j : j \ne i)$ is a $p$-basis of $F$ for some index $i$.

*Hint.* The family $(x, z, b)$ generates $F$ over $F^p$. A maximal $p$-independent subfamily that contains $(x, z)$ has $m + s$ elements.

*Solution.* By Proposition 8.5.4, part 2, the family $(x, z)$ is $p$-independent. The family $(x, z, b_1, \dots, b_s)$ generates $F$ over $F^p$, because its subfamily $(x, b)$ does. Start with $(x, z)$, and go through $b_1, \dots, b_s$ in order: add $b_j$ if the family stays $p$-independent. Call the result $S$. Then $S$ is a $p$-independent subfamily of $(x, z, b)$ that contains $(x, z)$, and no $b_j$ outside $S$ can be added to $S$ without the loss of $p$-independence. (If $b_j$ is skipped, then $b_j$ cannot be added to the smaller family of that moment, and so not to $S$, because a subfamily of a $p$-independent family is $p$-independent.) So $S$ is a maximal $p$-independent subfamily of $(x, z, b)$. By Lemma 7.2.2, part 3, $S$ is a $p$-basis of $F$. By (F3), part 1, $S$ has $m + s$ elements. It contains the $m + 1$ elements of $(x, z)$, so it contains exactly $s - 1$ of the $b_j$. So exactly one index $i$ is left out, and $S = (x, z, b_j : j \ne i)$. $\square$

**Exercise 8.5.6.** In Example 8.5.9, find the index $i$ of Exercise 8.5.5 for the $p$-basis $(x, t_1, t_2)$.

*Solution.* Here $b_1 = t_1$, $b_2 = t_2$, and $z = V'$. By Example 8.5.9, part 4, $(x, z, t_1)$ is a $p$-basis. This is the family with $b_2$ left out, so $i = 2$ works. By part 3, $(x, z, t_2)$ is not a $p$-basis, so $i = 1$ does not work. So $i = 2$, and it is the only choice. $\square$

### Section 8.6 (the first level and the Taylor bound)

**Exercise 8.6.1.** Let $a \in h(K_0)$ and $f = (X - a)^p$. Compute $f^{[i]}$, and check Theorem 8.6.7, part 1, for $f$.

*Solution.* In characteristic $p$, $f(X + Y) = (X + Y - a)^p = (X - a)^p + Y^p$. The Taylor formula of Section 8.6 reads off the coefficients of $Y^i$: $f^{[0]} = f$, $f^{[i]} = 0$ for $0 < i < p$ and for $i > p$, and $f^{[p]} = 1$. By Lemma 8.6.3, part 4, $\nu(t - a) < \lambda$, so $t \ne a$, $f(t) = (t - a)^p \ne 0$, and $\nu(f(t)) = p\nu(t - a)$ is finite. For $i \ne p$ with $i \ge 1$ the left side of the bound is $\infty$, and the bound holds. For $i = p$ the bound reads $0 + p\lambda > p\nu(t - a)$, that is, $\lambda > \nu(t - a)$. This is Lemma 8.6.3, part 4. $\square$

**Exercise 8.6.2.** Show that Lemma 8.6.4 fails without the hypothesis that $(\gamma_r)$ is strictly increasing.

*Solution.* Take $d = 1$, $\beta_0 = 0$, $\beta_1 = -1$, and $\gamma_r = 1$ for each $r$. Then $\beta_0 + 0 \cdot \gamma_r = 0$ and $\beta_1 + 1 \cdot \gamma_r = 0$ for each $r$. So the minimum is attained at both indices for each $r$, and no index $i_0$ and no $r_0$ satisfy the strict inequality of the lemma. $\square$

**Exercise 8.6.3.** Show that Theorem 8.6.7, part 1, fails for polynomials with coefficients in $\Omega$.

*Solution.* Let $f = X - t \in \Omega[X]$. Then $f(t) = 0$, which contradicts the claim $f(t) \ne 0$. With $f(t) = 0$ the bound for $i = 1$ reads $\lambda > \infty$, which is false. For an example with $f(t) \ne 0$, let $t' \in \Omega$ with $t' \ne t$ and $\nu(t - t') > \lambda$, for example $t' = t + x^n$ with $w(n) > \lambda$. Let $f = X - t'$. Then $f^{[1]} = 1$, and the bound for $i = 1$ reads $\lambda > \nu(t - t')$, which is false. $\square$

**Exercise 8.6.4.** In Lemma 8.6.2, part 3, let $\nu(c - a_r)$ be eventually constant with the value $\delta$. Show that $\nu(c - t) = \delta$ for each limit $t$ of $(a_r)$, and that $\delta < \lambda = \lim_r\gamma_r$.

*Hint.* For large $r$ the value $\delta$ is smaller than $\gamma_r = \nu(t - a_r)$. Write $c - t = (c - a_r) - (t - a_r)$.

*Solution.* By Lemma 8.6.2, part 3, there is $r_0$ such that $\nu(c - a_r) = \delta$ for $r \ge r_0$ and $\delta < \gamma_r$ for each $r > r_0$. In particular $\delta$ is a real number. Let $t$ be a limit of $(a_r)$. By Lemma 8.6.2, part 2, $\nu(t - a_r) = \gamma_r$ for each large $r$. Choose such an $r > r_0$. Then $c - t = (c - a_r) - (t - a_r)$, with $\nu(c - a_r) = \delta < \gamma_r = \nu(t - a_r)$. The ultrametric rule with two distinct values gives $\nu(c - t) = \delta$. Last, $(\gamma_r)$ increases strictly by Lemma 8.6.2, part 1, so $\delta < \gamma_{r_0 + 1} < \gamma_{r_0 + 2} \le \lim_r\gamma_r = \lambda$. $\square$

**Exercise 8.6.5.** In Example 8.6.13, let $p \ne 2$ and $f = X^2$. Check Theorem 8.6.7, part 1, for $i = 1$ and $i = 2$.

*Solution.* Here $\lambda = 1$, $\nu(t) = 2 - \sqrt2$, $f^{[1]} = 2X$ and $f^{[2]} = 1$. Since $p \ne 2$, $\nu(2) = 0$. We have $\nu(f(t)) = 2\nu(t) = 4 - 2\sqrt2 \approx 1.1716$. For $i = 1$: $\nu(2t) + \lambda = 3 - \sqrt2 \approx 1.5858$, and $(3 - \sqrt2) - (4 - 2\sqrt2) = \sqrt2 - 1 > 0$. For $i = 2$: $\nu(1) + 2\lambda = 2$, and $2 - (4 - 2\sqrt2) = 2\sqrt2 - 2 > 0$. So both bounds hold. For $i \ge 3$, $f^{[i]} = 0$, and the bound holds trivially. $\square$

**Exercise 8.6.6.** Let $y \in \Omega$ with $\nu(y - t) \ge \lambda$. Show that exactly one ring homomorphism $h(K_0)[t] \to h(K_0)[y]$ over $h(K_0)$ sends $t$ to $y$, and that it is injective and keeps the values.

*Solution.* By Theorem 8.6.7, part 1, $f(t) \ne 0$ for each nonzero $f \in h(K_0)[X]$, so $t$ is transcendental over $h(K_0)$, and $h(K_0)[t]$ is a polynomial ring in $t$. A homomorphism over $h(K_0)$ is fixed by the image of $t$, so there is at most one. The map $f(t) \mapsto f(y)$ is well defined, because $f$ is determined by $f(t)$, and it is a homomorphism over $h(K_0)$ that sends $t$ to $y$. Theorem 8.6.7, part 2, with $\varepsilon = 0$ gives $\nu(f(y)) = \nu(f(t))$ and $f(y) \ne 0$ for each nonzero $f$. So the map keeps the values, and its kernel is $0$. Its image is $h(K_0)[y]$, so it is an isomorphism of rings. $\square$

### Section 8.7 (perturbation inside the completion)

**Exercise 8.7.1.** Let $z$ be as in Theorem 8.7.3. Show that $\Lambda(z) = \lambda$ and that $z$ is immediate over $K_0$, without Corollary 8.7.5.

*Solution.* Let $a \in K_0$. Then $\nu(t - a) \le \lambda < \nu(z - t)$, so the ultrametric rule gives $\nu(z - a) = \nu((t - a) + (z - t)) = \nu(t - a)$. So the two sets $\{\nu(z - a)\}$ and $\{\nu(t - a)\}$ over $a \in K_0$ are equal, and $\Lambda(z) = \Lambda(t) = \lambda$.

By Theorem 8.7.3, $K_0(z)$ is dense in $\Omega$. By Lemma 8.2.2, part 2, $K_0(z)$ has the value group and the residue field of $\Omega$. By hypothesis $K_0(t)$ is also dense in $\Omega$, so the same holds for $K_0(t)$. The extension $K_0(t)/K_0$ is immediate. So $K_0(z)$ has the value group and the residue field of $K_0$, and $z$ is immediate over $K_0$. $\square$

**Exercise 8.7.2.** Find the places in the proof of Theorem 8.7.3 where the values must be real numbers.

*Solution.* There are five places.

1. The distance $\lambda = \Lambda(t)$ is a supremum. It exists because bounded sets of real numbers have a supremum. In a general ordered group it need not exist. The excess $\varepsilon = \nu(y - t) - \lambda$ is a real number, and $\lambda$ need not lie in $\Gamma_\Omega$.
2. Theorem 8.6.7, which Lemma 8.7.1 uses, needs a sequence $(a_r)$ with $\nu(t - a_r)$ increasing to $\lambda$ (Lemma 8.6.3, part 3, which uses the numbers $\lambda - 1/r$), and Lemma 8.6.4 compares real affine functions of $\gamma_r$.
3. In Lemma 8.7.2 the element $c \in K_0(t)$ must satisfy $\nu(c - d) > \lambda + 2\varepsilon$. The bound $\lambda + 2\varepsilon$ is a real number, and it need not lie in the value group. Definition 8.2.1 gives only bounds in $\Gamma_\Omega$. Lemma 8.2.2, part 4, gives real bounds, and it needs rank one.
4. The archimedean property: for each real $B$ there is an integer $N$ with $N\varepsilon_0 > B - \lambda$. So $\nu(y_j - t) \to \infty$. In a group of higher rank the values $\lambda + 2^j\varepsilon_0$ can stay below a fixed element.
5. The convergence $y_j \to t$, the closedness of $C$, and the completeness of $\Omega$ are taken in the metric topology that the real values define. $\square$

**Exercise 8.7.3.** Show that $\sigma_y$ of Lemma 8.7.1 is an isometry, that it extends to an isometric field homomorphism $\hat\sigma_y \colon \Omega \to \Omega$, and that $\hat\sigma_y$ is onto if $K_0(y)$ is dense in $\Omega$.

*Hint.* Apply $\nu(\sigma_y(c)) = \nu(c)$ to $c - c'$. Extend by limits of sequences, and use that a complete subfield of $\Omega$ is closed.

*Solution.* Let $c \ne c'$ in $K_0(t)$. Then $\sigma_y(c) - \sigma_y(c') = \sigma_y(c - c')$, and Lemma 8.7.1 gives $\nu(\sigma_y(c - c')) = \nu(c - c')$. So $\sigma_y$ is an isometry.

Let $\omega \in \Omega$. The field $K_0(t)$ is dense in $\Omega$, so by Lemma 8.2.2, part 4, there is a sequence $(c_r)$ in $K_0(t)$ with $c_r \to \omega$. It is a Cauchy sequence, so $(\sigma_y(c_r))$ is a Cauchy sequence, and it has a limit in the complete field $\Omega$. Put $\hat\sigma_y(\omega) = \lim_r\sigma_y(c_r)$. This does not depend on the sequence: for another sequence $c'_r \to \omega$ we have $\nu(\sigma_y(c_r) - \sigma_y(c'_r)) = \nu(c_r - c'_r) \to \infty$. Constant sequences show that $\hat\sigma_y$ extends $\sigma_y$. Sums and products of convergent sequences converge to the sums and products of the limits, so $\hat\sigma_y$ is a ring homomorphism. It sends $1$ to $1$, so it is a homomorphism of fields. Let $\omega \ne \omega'$ with sequences $c_r \to \omega$ and $c'_r \to \omega'$. For large $r$ the ultrametric rule gives $\nu(c_r - c'_r) = \nu(\omega - \omega')$, and also $\nu(\sigma_y(c_r) - \sigma_y(c'_r)) = \nu(\hat\sigma_y(\omega) - \hat\sigma_y(\omega'))$. These two values are equal, so $\hat\sigma_y$ is an isometry.

The image $\hat\sigma_y(\Omega)$ is isometric to the complete field $\Omega$, so it is complete, and a complete subset of $\Omega$ is closed. By Lemma 8.7.1, $\sigma_y(K_0(t)) = K_0(y)$, so the image contains $K_0(y)$. If $K_0(y)$ is dense in $\Omega$, then the image contains $\overline{K_0(y)} = \Omega$, and $\hat\sigma_y$ is onto. By Theorem 8.7.3 and Proposition 8.7.9 this is the case for each $y$ with $\nu(y - t) \ge \lambda$. So for such $y$ the map $\hat\sigma_y$ is an automorphism of the valued field $\Omega$ over $K_0$ that sends $t$ to $y$. $\square$

**Exercise 8.7.4.** In Example 8.7.7, carry out the first Newton step of Lemma 8.7.2 with $y = z$ and $c = d = x_1^2t^p$. Show that $y^+ = u_1$, and compute $\nu(y^+ - t)$.

*Solution.* Here $d = y - t = z - t = x_1^2t^p$, so $\nu(d) = 2 + p(2 - \sqrt2)$. Put $\varepsilon = \nu(d) - \lambda = 1 + p(2 - \sqrt2)$. The choice $c = d$ satisfies $\nu(c - d) = \infty > \lambda + 2\varepsilon$. We have $\sigma_z(x_1^2t^p) = x_1^2z^p$, because $\sigma_z$ fixes $K_0$ and sends $t$ to $z$. So
$$y^+ = z - \sigma_z(c) = z - x_1^2z^p = u_1.$$
By the computation of Example 8.7.7 with $j = 0$, $u_1 - t = -x_1^2(z - t)^p$, so
$$\nu(y^+ - t) = 2 + p\,\nu(z - t) = 2 + 2p + p^2(2 - \sqrt2).$$
Lemma 8.7.2 promises a value larger than $\lambda + 2\varepsilon = 3 + 2p(2 - \sqrt2)$. The difference is $2p - 1 + p(p - 2)(2 - \sqrt2)$, which is positive for each prime $p$. For $p = 2$ the two numbers are $10 - 4\sqrt2 \approx 4.34$ and $11 - 4\sqrt2 \approx 5.34$. $\square$

**Exercise 8.7.5.** In Example 8.7.7, show that $K_0(t)/K_0(z)$ is separable of degree $p$, that $K_0(t)/K_0(t^p)$ is purely inseparable of degree $p$, and that Theorem 8.7.3 does not apply to $t^p$.

*Hint.* The polynomial $x_1^2X^p + X - z$ is linear in $z$. For $K_0(t^p)$, a factor $(X - t)^d$ with $0 < d < p$ has the coefficient $-dt$.

*Solution.* The element $t$ is transcendental over $K_0$ (Example 8.6.13 and Theorem 8.6.7, part 1). It is a root of $P = x_1^2X^p + X - z \in K_0(z)[X]$, so $z$ is transcendental over $K_0$ too. We show that $P$ is irreducible over $K_0(z)$. As an element of $K_0[X][z]$, $P$ has the degree $1$ in $z$, and its coefficients $-1$ and $x_1^2X^p + X$ have no common factor. So $P$ is irreducible in the factorial ring $K_0[X, z]$. It has positive degree in $X$, and its content as a polynomial in $X$ over $K_0[z]$ divides the coefficient $1$ of $X$. So $P$ is primitive, and by the lemma of Gauss [Lan02, Chapter IV, Section 2] it is irreducible in $K_0(z)[X]$. So $[K_0(t) : K_0(z)] = p$. The derivative $P' = 1$ has no common root with $P$, so $t$ is separable over $K_0(z)$.

Next, $t$ is a root of $X^p - t^p = (X - t)^p$ over $K_0(t^p)$. So its minimal polynomial is $(X - t)^d$ for some $1 \le d \le p$. If $d < p$, the coefficient of $X^{d-1}$ is $-dt$, and $d \ne 0$ in $k$, so $t \in K_0(t^p)$. This is false: if $t = A(t^p)/B(t^p)$ with $A, B \in K_0[X]$ and $B \ne 0$, then $t$ is a root of the nonzero polynomial $XB(X^p) - A(X^p)$, as in Exercise 8.5.4, and $t$ is transcendental over $K_0$. So $d = p$, and $K_0(t)/K_0(t^p)$ is purely inseparable of degree $p$.

Last, $\nu(t^p) = p(2 - \sqrt2) > \nu(t)$, so $\nu(t^p - t) = \nu(t) = 2 - \sqrt2 \approx 0.59 < 1 = \lambda$. The hypothesis $\nu(z - t) > \lambda$ of Theorem 8.7.3 fails for $z = t^p$, and so does the hypothesis $\nu(z - t) \ge \lambda$ of Proposition 8.7.9. $\square$

**Exercise 8.7.6.** In the proof of Proposition 8.5.4, part 1, with $B = \lambda$, let $z_0 \in F^p(x)$, $b \notin F^p(x)$ and $n \in \mathbb{Z}^m$. Show that $z_0 + x^nb \notin F^p(x)$, that $\nu(z_0 + x^nb - t_1) > \lambda$ when $\nu(z_0 - t_1) > \lambda$ and $w(n)$ is large, and apply Corollary 8.7.5.

*Solution.* Apply Lemma 8.5.2, part 2, with the family $y = x$, $z = z_0$ and $c = x^n$. The element $x^n$ is a nonzero element of $F^p(x)$, and $b \notin F^p(x)$. So $z_0 + x^nb \notin F^p(x)$. The element $b$ is not $0$, because $0 \in F^p(x)$, so $\nu(b)$ is a real number. Let $n$ satisfy $w(n) > \lambda - \nu(b)$. Such $n$ exist: by Exercise 8.1.1, $\nu(x_1) \ne 0$, and $n = (N, 0, \dots, 0)$ with $N\nu(x_1)$ large works. Then $\nu(x^nb) = w(n) + \nu(b) > \lambda$, and
$$\nu(z_0 + x^nb - t_1) \ge \min(\nu(z_0 - t_1), \nu(x^nb)) > \lambda.$$
So $z = z_0 + x^nb$ satisfies $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$. Corollary 8.7.5, part 1, shows that $z$ is transcendental over $K_0$ and that $k(x, z)$ is dense in $\hat F$ and in $F$. Part 2 gives that $k(x, z)/K_0$ is immediate with $\Lambda(z) = \lambda$, and part 3 gives a $p$-basis $(x, z, s_2, \dots, s_s)$ of $F$. $\square$

### Section 8.8 (the property M for the rational field)

**Exercise 8.8.1.** In the setting of Target T4, show that $k(x, z)$ has M for each $z \in F$ that is transcendental over $K_0$.

*Solution.* Let $z \in F$ be transcendental over $K_0$, and put $E' = k(x, z)$. Then $z$ satisfies the only condition of the setting of Section 8.8. So Proposition 8.8.1 and Theorem 8.8.2 apply, and Theorem 8.8.2 gives M($E'$). We check that their proofs use nothing more on $z$. Proposition 8.8.1, part 1, uses the transcendence of $z$ and the $\mathbb{Q}$-independence of the values $\nu(x_i)$. Parts 2 and 3 use $\Gamma_F = \Gamma$ and the residue field $k$ of $F$, which hold by Theorem 8.5.3, part 2, for the field $F$ and not for $z$. Parts 4 and 5 follow from parts 1 to 3. The proof of Theorem 8.8.2 checks the hypotheses of Theorem 5.14.4, part 2, from Proposition 8.8.1 and the setting. So neither the density of $E'$ in $F$, nor $\nu(z - t_1) > \lambda$, nor $z \notin F^p(x)$ is used. $\square$

**Exercise 8.8.2.** Let $m = 1$ and let $E = k(x_1, y)$ be in Setting RF with $\Gamma = \Gamma_0 = \mathbb{Z}\nu(x_1)$. Show that $\Lambda(y) = \infty$.

*Solution.* Let $\Omega = \hat E$, a complete field with real values, because $E$ has rank one in Setting RF. The value group of $E$ is $\Gamma_0$, which is the value group of $K_0 = k(x_1)$, and both residue fields are $k$. So $E/K_0$ is immediate, and $y$ is immediate over $K_0$. If $\Lambda(y) < \infty$, then Lemma 8.6.3, part 2, for $t = y$, gives $m \ge 2$. This is false, so $\Lambda(y) = \infty$. By Lemma 8.6.3, part 1, $y \in \bar K_0$. $\square$

**Exercise 8.8.3.** Find the place in the proof of Proposition 8.8.4 where the finiteness of $\mathcal{P}$ is used.

*Solution.* It is the choice of $\gamma_0$. The set $\mathcal{Q}$ of the nonconstant $P^{[j]}$ is finite because $\mathcal{P}$ is finite and $P^{[j]} = 0$ for $j > \deg P$. So only finitely many pairs $(g, i)$ with $g^{[i]} \ne 0$ occur. Each strict inequality $(*)$ holds for each $\gamma_0 < \lambda$ above a threshold $\theta_{g, i} < \lambda$, namely $\theta_{g, i} = (\nu(g(z)) - \nu(g^{[i]}(z)))/i$. A finite set of thresholds has a maximum $\theta < \lambda$, and each $\gamma_0$ with $\theta < \gamma_0 < \lambda$ gives $(**)$. For an infinite set the supremum of the thresholds can be $\lambda$, and then no $\gamma_0 < \lambda$ works. Step 4 of the proof of Theorem 8.8.5 uses the finiteness again, because Lemma 4.6.10 treats a finite set of elements. $\square$

**Exercise 8.8.4.** In Example 8.8.6, compute $c_{X, 1}$ for $P = X$, and check that $\nu(c_{X, 1}) > 0$.

*Solution.* For $P = X$ we have $P(c) = c$ and $P^{[1]} = 1$. Step 3 of the proof of Theorem 8.8.5 gives $c_{P, j} = P^{[j]}(c)b^j/P(c)$, so $c_{X, 1} = b/c$. Here $c = x_1^2x_2^{-1}$ with the value $2 - \sqrt2$, and $b = x_1^{-2}x_2^2$ with the value $2\sqrt2 - 2$. So $c_{X, 1} = x_1^{-4}x_2^3$, and
$$\nu(c_{X, 1}) = (2\sqrt2 - 2) - (2 - \sqrt2) = 3\sqrt2 - 4 \approx 0.24.$$
It is positive, because $(3\sqrt2)^2 = 18 > 16 = 4^2$. $\square$

**Exercise 8.8.5.** Show that Theorem 8.4.9 cannot be applied with $E = K_0$ in place of $E'$ when $\lambda < \infty$.

*Solution.* Hypothesis 1 of Theorem 8.4.9 asks that $K_0$ is dense in $F$. Assume this. Take $\Omega = \hat F$. Then $F$ has rank one and $\bar F = \Omega$, so Lemma 8.2.5, part 5, gives $\bar K_0 = \hat F$. Then $t_1 \in \hat F = \bar K_0$, and Lemma 8.2.7, part 3, gives $\Lambda(t_1) = \infty$. This contradicts $\lambda < \infty$. So hypothesis 1 fails. Hypothesis 2 holds: by Theorem 8.5.3, part 4, a $p$-basis $(x, b_1, \dots, b_s)$ is a separating transcendence basis, so $F$ is a finite separable extension of $K_0(b_1, \dots, b_s)$, with $b$ algebraically independent over $K_0$. So the density is the obstacle. This is the reason for the field $E' = k(x, z)$ with one more generator. $\square$

### Section 8.9 (the main theorem and an example)

**Exercise 8.9.1.** In Example 8.9.5, show directly that $F^h = h(E_2)$, without Theorem 8.9.2.

*Solution.* Claim (f) of Example 8.9.5 shows that $w \in h(E_2)$. So $F = E_2(w) \subseteq h(E_2)$, and $E_2 \subseteq F \subseteq h(E_2)$. Lemma 8.2.5, part 4, with $A = E_2$ and $B = F$, gives $h(F) = h(E_2)$. Here $F^h = h(F)$ is the henselization of $F$ in $\hat F$. $\square$

**Exercise 8.9.2.** In Example 8.9.5, take $c = (1, 0, 0, \dots)$. Show that $t_2 = x_1t_1$, and find the hypothesis that fails.

*Solution.* With this $c$ we have $t_2 = c_1u = u = x_1t_1$. So $t_2 \in E_1 = k(x_1, x_2, t_1)$, and the condition of the example that $t_2$ is transcendental over $E_1$ fails (claim (b)). Then $E_2 = E_1$, and $\operatorname{trdeg}_kE_2 = 3$, not $4$. So the family $(x_1, x_2, t_1, t_2)$ is not algebraically independent. It is not $p$-independent either, because $t_2 = x_1t_1 \in F^p(x_1, t_1)$. If we still put $F = E_1(w)$, then $s = 1$ and not $s = 2$, and each $p$-basis of $F$ has $3$ elements by (F3), part 1. The argument of claim (d) still works with $t_1$ in place of $t_2$: $g = x_1(1 + x_1^{p+1})t_1^{p+1}$ is a polynomial of degree $p + 1$ in $t_1$ over $k(x_1, x_2)$. Claim (f) also holds with $E_2 = E_1$. So the field satisfies the setting of Target T4 with $s = 1$, but it is not the example of transcendence degree $4$ that the text wants. $\square$

**Exercise 8.9.3.** In Example 8.9.5, compute $\nu(g)$ and $\nu(w)$ for $p = 5$.

*Solution.* By claim (c), $\nu(g) = 1 + (p + 1)(2 - \sqrt2)$. For $p = 5$ this is $1 + 6(2 - \sqrt2) = 13 - 6\sqrt2 \approx 4.5147$. Also by claim (c), $\nu(w) = \nu(g) = 13 - 6\sqrt2$. $\square$

**Exercise 8.9.4.** Let $s = 1$ in Theorem 8.9.2. Show that $F$ is finite separable over $k(x, z)$, and that the proof of part 3 needs Theorem 8.4.9 only with no new variables.

*Solution.* For $s = 1$ the $p$-basis is $y = (x, z)$, with $m + 1$ elements. By Theorem 8.9.2, part 1, it is a separating transcendence basis, so $F$ is a finite separable extension of $k(y) = k(x, z) = E'$. In the proof of part 3, Theorem 8.4.9 is applied to $E = E'$ and to the family $(s_2, \dots, s_s)$, which is empty. So $E(y) = E'$, and Step 1 of the proof of Theorem 8.4.9 asks only for M($E'$), which is hypothesis 3. Proposition 8.4.7 is not used. The rest is Lemma 8.4.8 and Lemma 8.4.3, as in Exercise 8.4.1, and Lemma 8.3.6 for local uniformization. $\square$

**Exercise 8.9.5.** Find the place where the proof of Theorem 8.1.2 uses that $y$ is a $p$-basis. Show that Theorem 8.9.2 stays true if $y$ is a separating transcendence basis of $F/k$ that contains $(x, z)$.

*Hint.* Read Lemma 8.9.1 and the proof of Theorem 8.9.2, part 1, and find the sentences that use the $p$-basis.

*Solution.* The $p$-basis is used at three places. (a) In Proposition 8.5.4, part 2, and Corollary 8.7.5, part 3: the condition $z \notin F^p(x)$ makes $(x, z)$ $p$-independent, and (F3), part 3, completes it to a $p$-basis. (b) In the proof of Theorem 8.9.2, part 1: Theorem 8.5.3, part 4, that is (F3), part 2, says that the $p$-basis $y$ is a separating transcendence basis. (c) In the first sentence of the proof of Lemma 8.9.1, for the same fact. After these places, the proofs use only that $y$ is a separating transcendence basis.

Now let $y = (x, z, s_2, \dots, s_r)$ be a separating transcendence basis of $F/k$. Then $r = s$, because $\operatorname{trdeg}_kF = m + s$. Part 1 of Theorem 8.9.2 holds: the elements of $y$ are algebraically independent, $F/k(y)$ is finite and separable by the definition, and the argument of the proof shows that $s_2, \dots, s_s$ are algebraically independent over $E'$. In part 2, Lemma 8.9.1 holds for $y$, because its proof uses the $p$-basis only in its first sentence, and there only to get that $y$ is a separating transcendence basis. The rest of the proof of part 2 is unchanged. Part 3 uses only part 1 and Theorem 8.8.2. So Theorem 8.9.2 holds for $y$.

This generalization is formal. The field $k$ is perfect, so by Volume 1, Proposition 6.2.5, each separating transcendence basis of $F/k$ is a $p$-basis. So the two hypotheses on $y$ are equivalent. The condition that matters is "separating". Example 8.9.6, part 3, shows a transcendence basis $(x, V', t_2)$ that contains $(x, z)$ for $z = V'$ and is not separating: $t_1$ is purely inseparable over $k(x, V', t_2) = k(x, t_1^p, t_2)$. $\square$

**Exercise 8.9.6.** In Example 8.9.6, show that $k(x, V', t_1) = k(x, t_1, a)$, and find a root of $W - W^p - a$ in $h(k(x, t_1, a))$ with a positive value.

*Hint.* The element $q_0 = t_2/x_1$ satisfies $q_0 - q_0^p = a$. Use Hensel's lemma in $h(k(x, t_1, a))$, and compare the roots in $H$.

*Solution.* We have $V' = t_1^p + a$, so $a = V' - t_1^p \in k(x, V', t_1)$ and $V' \in k(x, t_1, a)$. So $k(x, V', t_1) = k(x, t_1, a)$. Call this field $L$. Put $q_0 = t_2/x_1$. By the definition of $a$, $q_0 - q_0^p = a$, so $q_0$ is a root of $W - W^p - a$. Its value is $\nu(q_0) = \nu(t_2) - \nu(x_1) = (3 - \sqrt2) - 1 = 2 - \sqrt2 > 0$. Also $\nu(q_0^p) = p\nu(q_0) > \nu(q_0)$, so $\nu(a) = \nu(q_0) = 2 - \sqrt2$.

We show that $q_0 \in h(L)$. The field $h(L) \subseteq \hat F$ is henselian. Since $\nu(a) > 0$, the reduction of $W - W^p - a$ is $W - W^p$. Its root $0$ is simple, because the derivative of $W - W^p$ is $1$. So $W - W^p - a$ has a root $q \in h(L)$ with $\nu(q) > 0$. In $H$ the roots of $W - W^p - a$ are $q_0 + i$ with $i \in \mathbb{F}_p$, because $(q_0 + i) - (q_0 + i)^p = q_0 - q_0^p$. For $i \ne 0$ the value of $q_0 + i$ is $0$. So $q = q_0$, and $q_0 \in h(L)$. This is the argument of claim (f) of Example 8.9.5, and of Example 3.57.14, part 3.

So $t_2 = x_1q_0 \in h(L)$, and $E_2 = k(x, t_1, t_2) \subseteq h(L)$. By claim (f), $F \subseteq h(E_2)$. Lemma 8.2.5, part 3, gives $h(E_2) \subseteq h(L)$, because $h(L)$ is henselian and contains $E_2$. So $L \subseteq F \subseteq h(L)$, and Lemma 8.2.5, part 4, gives $h(L) = h(F) = F^h$. This is the equality $F^h = h(k(x, V', t_1))$ of Example 8.9.6, part 2, without Theorem 8.9.2. $\square$

### What this section does not prove

- It proves no new statement. Each solution uses the statements of Part 8 and the statements that they cite.
- It does not treat the exercises of Section 8.10.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. These problems stay open.

### Status

- The solutions were written for this section, and no second person has checked them.
- No exercise of Sections 8.1 to 8.9 is false as stated. Two exercises have a hypothesis that the solution does not need. In Exercise 8.2.5 the field $k$ need not be perfect. In Exercise 8.2.6 the extension $B/A$ need not be finite or separable. In Exercise 8.9.5 the generalization is equivalent to the original statement, by Volume 1, Proposition 6.2.5. Exercise 8.3.6 is a reading exercise, and we read it as: M($F$) gives the condition of Volume 3, Definition 4.1.1, for each model on which $\nu$ has a center.
- The solutions are not in Lean.

### Notes and references

Exercises 8.6.2, 8.6.4 and 8.8.3 are about pseudo Cauchy sequences and the lemma of Kaplansky on the values of polynomials along them [Kap42]. Exercises 8.2.3, 8.2.4 and 8.2.6 use the facts on henselizations of Section 8.2 [Kuh-book].

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: through Lemmas 8.6.2 and 8.6.4 in Exercises 8.6.2 and 8.6.4.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and completions, through Section 8.2.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter IV, Section 2 (the lemma of Gauss) in Exercise 8.7.5.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter I, Theorem 1.8A, through Lemma 3.43.2 in Exercise 8.3.4, and Chapter II, Theorem 4.7 (the valuative criterion of properness), through Volume 3, Proposition 4.1.6, in Exercise 8.3.6.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through fact (F3).
