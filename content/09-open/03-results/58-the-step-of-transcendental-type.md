---
title: The step of transcendental type
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The step of transcendental type

This section gives the fifty-eighth research result. Let $E \subseteq F$ be valued fields, and let $t \in F$ be transcendental over $E$. The extension $E(t)|E$ is *immediate* if it adds no new values and no new residues. Then elements of $E$ come near to $t$, but in general not as near as we like. A pseudo Cauchy sequence (pCs) $(c_\rho)$ in $E$ with the limit $t$ records such an approach. The pCs is of *transcendental type* if the value of each polynomial over $E$ is constant along the sequence from some index on. Otherwise it is of *algebraic type* (Definition 3.58.1). The main result is Theorem 3.58.7. If the property M of Definition 3.45.3 holds for $E$, and $t$ is a limit of a pCs in $E$ of transcendental type, then M holds for $E(t)$. So M, and with it local uniformization (Lemma 3.45.6), goes up along a step of transcendental type.

Why this step matters. The transcendence defect of a valued function field $F/k$ is $\operatorname{trdeg}_k F - \operatorname{rr}\Gamma_F - \operatorname{trdeg}_k \kappa_F$. A finite step does not change it. An immediate transcendental step raises it by one. So an induction on the transcendence defect has to cross immediate transcendental steps, and each such step is of transcendental type or of algebraic type. This section crosses the steps of the first kind. It does not cross the steps of the second kind. Test 2 (Proposition 3.58.12) is a step of algebraic type over a base with M, and it shows the line where the method stops. The step of transcendental type is known in another language ([KK09, Lemma 3.9]). The section does not prove local uniformization in characteristic $p$ in dimension 4 or more. That problem stays open.

Chapter 10 writes Theorem 3.58.7 and its proof again for students, as Theorem 10.1.1. It proves Lemmas 3.58.3 and 3.58.6 and the regularity of the ring $R_E[t']_{(\mathfrak{m}, t')}$ in full, and it checks the steps on Tests 1 and 2. This section stays as the research record.

### The idea

Proposition 3.45.10 lifts M from $E$ to $E(y)$ when $E$ is dense in $E(y)$. Density is used at one place only. In the Taylor bound, Lemma 3.45.9, it gives a center $c \in E$ so near to $y$ that $\nu(g(c)) = \nu(g(y))$ for the finitely many polynomials $g$ of the proof. The lemma of Kaplansky gives such a center when $y$ is a limit of a pCs of transcendental type (Lemma 3.58.3). Far out in the sequence, the constant term of the Taylor expansion at the center has the strictly smallest value. Then the rest of the proof of Proposition 3.45.10 works with no change. The new parameter is $t' = (t - c_\sigma)/\mu$, where $\nu(\mu) = \nu(t - c_\rho)$ for two indices $\rho < \sigma$ far out in the sequence.

The method stops at a limit of algebraic type. Then one polynomial $g$ has a value at $t$ that is larger than its value at each center in $E$, and $g(t)$ is not the constant term times a unit.

### Setting and definitions

In this section $k$ is a field. Valued function fields over $k$, rank one, states, monomials, later states, the rules (U), (C) and (D), and the property M($F$) are those of Definitions 3.45.1 to 3.45.3. The valuation is $\nu$, and $\nu(0) = \infty$. For a valued field $E$ and an element $t$ of a valued field extension we write $\nu(t - E) = \{\nu(t - c) : c \in E\}$, and for $\gamma \in \nu(t - E)$ we call $\{c \in E : \nu(t - c) \ge \gamma\}$ the *ball* of $\gamma$.

**Definition 3.58.1 (pseudo Cauchy sequences and Hasse derivatives).** Let $(E, \nu)$ be a valued field.

1. Let $\Lambda$ be a totally ordered set without a largest element. A *pseudo Cauchy sequence* (pCs) in $E$ is a family $(c_\rho)_{\rho \in \Lambda}$ in $E$ with $\nu(c_\sigma - c_\rho) < \nu(c_\tau - c_\sigma)$ for all $\rho < \sigma < \tau$ in $\Lambda$. A statement holds *eventually* if there is $\rho_0 \in \Lambda$ such that it holds for all $\rho \ge \rho_0$.
2. For $\rho < \sigma$ put $\gamma_\rho = \nu(c_\sigma - c_\rho)$. An element $t$ of a valued field extension of $E$ is a *limit* of $(c_\rho)$ if $\nu(t - c_\rho) = \gamma_\rho$ for all $\rho \in \Lambda$.
3. The pCs is of *transcendental type* if for each $f \in E[X]$ the value $\nu(f(c_\rho))$ is eventually constant. Otherwise it is of *algebraic type*.
4. For $f \in E[X]$ the *Hasse derivatives* $f^{[i]} \in E[X]$ are defined by the identity $f(X + Y) = \sum_{i \ge 0} f^{[i]}(X)\, Y^i$ in $E[X, Y]$.

Status: standard definitions. Part 3 is the definition of Kaplansky [Kap42], in the form of [KV, Sections 4 and 5].

This statement is not in Lean.

The number $\gamma_\rho$ does not depend on $\sigma$. Indeed, for $\rho < \sigma < \tau$ we have $c_\tau - c_\rho = (c_\tau - c_\sigma) + (c_\sigma - c_\rho)$, and the first summand has the larger value, so $\nu(c_\tau - c_\rho) = \nu(c_\sigma - c_\rho)$. The family $(\gamma_\rho)$ is strictly increasing, because $\gamma_\sigma = \nu(c_\tau - c_\sigma) > \nu(c_\sigma - c_\rho) = \gamma_\rho$. Each $\gamma_\rho$ is finite, because it is smaller than $\gamma_\sigma$. So the $c_\rho$ are pairwise distinct. For the Hasse derivatives, $f^{[0]} = f$, $f^{[n]}$ is the coefficient of $X^n$ if $\deg f = n$, and $f^{[i]} = 0$ for $i > n$. In characteristic $p$ some $f^{[i]}$ with $0 < i < n$ can be $0$. For elements $a, b$ of an extension field the identity gives the Taylor formula $f(b) = \sum_{i \ge 0} f^{[i]}(a)(b - a)^i$.

**Definition 3.58.2 (approximation type).** Let $t$ be an element of a valued field extension of $E$. The approximation type of $t$ over $E$ *fixes the value* of $f \in E[X]$ if there is $\gamma \in \nu(t - E)$ such that $\nu(f(c))$ is the same for all $c$ in the ball of $\gamma$. The approximation type is *transcendental* if $\nu(t - E)$ has no largest element and the approximation type fixes the value of each $f \in E[X]$. It is *algebraic* if $\nu(t - E)$ has no largest element and the approximation type does not fix the value of some $f \in E[X]$.

Status: the definition of [KV, Section 5], in our words.

This statement is not in Lean.

The balls are nested. So if the approximation type fixes the values of finitely many polynomials, it fixes them on one common ball.

### Kaplansky's lemma

**Lemma 3.58.3 (Kaplansky's lemma, Hasse form).** Let $(c_\rho)$ be a pCs in $E$ of transcendental type with a limit $t$, and let $f \in E[X]$ be nonzero of degree $n$. For $0 \le i \le n$ with $f^{[i]} \ne 0$ let $\beta_i$ be the eventual value of $\nu(f^{[i]}(c_\rho))$, and put $\beta_i = \infty$ if $f^{[i]} = 0$. Then:

1. Each $\beta_i$ with $f^{[i]} \ne 0$ is finite.
2. If $n \ge 1$, there are $h \in \{1, \dots, n\}$ and $\rho_1 \in \Lambda$ such that $\nu(f(t) - f(c_\rho)) = \beta_h + h\gamma_\rho$ for all $\rho \ge \rho_1$. This value is strictly increasing in $\rho$.
3. $f(t) \ne 0$ and $\nu(f(t)) = \beta_0$. In particular $t$ is transcendental over $E$.
4. There is $\rho_2 \in \Lambda$ such that for all $\rho \ge \rho_2$ we have $\nu(f^{[i]}(c_\rho)) = \beta_i$ for each $i \ge 0$, and
$$\nu(f(c_\rho)) < \nu(f^{[i]}(c_\rho)) + i\gamma_\rho \quad \text{for each } i \ge 1.$$

Status: known ([Kap42]). [KV, Lemmas 5.1 and 5.2] state it for approximation types, and [KV] calls Lemma 5.1 a reformulation of Lemma 4 of Kaplansky. We give a complete proof in the form that we need.

This statement is not in Lean.

*Proof.* (1) If $f^{[i]} \ne 0$ had the eventual value $\infty$, then $f^{[i]}(c_\rho) = 0$ for all $\rho \ge \rho'$, for some $\rho'$. The set $\{\rho : \rho \ge \rho'\}$ is infinite, because $\Lambda$ has no largest element, and the $c_\rho$ are pairwise distinct. A nonzero polynomial has only finitely many roots. This is a contradiction.

(2) Let $I$ be the set of the $i \in \{1, \dots, n\}$ with $f^{[i]} \ne 0$. It contains $n$, because $f^{[n]}$ is the coefficient of $X^n$, which is not $0$. The Taylor formula at $c_\rho$ gives
$$f(t) - f(c_\rho) = \sum_{i \in I} f^{[i]}(c_\rho)\,(t - c_\rho)^i.$$
Eventually $\nu(f^{[i]}(c_\rho)) = \beta_i$ for all $i \in I$, and then the term of index $i$ has the value $\beta_i + i\gamma_\rho$. Let $i \ne j$ in $I$. The function $\gamma \mapsto (\beta_i + i\gamma) - (\beta_j + j\gamma) = (\beta_i - \beta_j) + (i - j)\gamma$ is strictly monotone. So along the strictly increasing family $(\gamma_\rho)$ it is $0$ for at most one $\rho$, and its sign changes at most once. So eventually it is nonzero with a constant sign. There are finitely many pairs $(i, j)$. So eventually the order of the numbers $\beta_i + i\gamma_\rho$, $i \in I$, does not depend on $\rho$, and they are pairwise distinct. Let $h \in I$ be the index of the smallest one, and let $\rho_1$ be an index from which all this holds. By the strict triangle inequality, $\nu(f(t) - f(c_\rho)) = \beta_h + h\gamma_\rho$ for $\rho \ge \rho_1$. It is strictly increasing in $\rho$, because $h \ge 1$.

(3) If $n = 0$, then $f$ is a nonzero constant and the claim is clear. Let $n \ge 1$, and assume that $\nu(f(t)) \ne \beta_0$. Eventually $\nu(f(c_\rho)) = \beta_0$, and then the strict triangle inequality gives $\nu(f(t) - f(c_\rho)) = \min(\nu(f(t)), \beta_0)$. This is a constant, which contradicts part 2. So $\nu(f(t)) = \beta_0$, which is finite by part 1, and $f(t) \ne 0$. This holds for each nonzero $f$, so $t$ is transcendental over $E$.

(4) If $n = 0$, there is no $i \ge 1$ with $f^{[i]} \ne 0$, and the claim is clear. Let $n \ge 1$. For $\rho \ge \rho_1$ with $\nu(f(c_\rho)) = \beta_0$, part 3 gives $\nu(f(t) - f(c_\rho)) \ge \min(\nu(f(t)), \nu(f(c_\rho))) = \beta_0$. The left side is strictly increasing in $\rho$ by part 2. So it equals $\beta_0$ for at most one $\rho$, and eventually $\beta_h + h\gamma_\rho > \beta_0$. Let $\rho_2$ be an index from which this holds, together with $\nu(f^{[i]}(c_\rho)) = \beta_i$ for all $i$ and the minimality of $h$. For $\rho \ge \rho_2$ and $i \in I$ we get $\nu(f^{[i]}(c_\rho)) + i\gamma_\rho = \beta_i + i\gamma_\rho \ge \beta_h + h\gamma_\rho > \beta_0 = \nu(f(c_\rho))$. For $i \ge 1$ with $f^{[i]} = 0$ the right side is $\infty$. $\square$

Part 4 is the strict inequality that the proof of Proposition 3.47.8 does not have. Its Claim 1 gives only the weak inequality, and Example 3.47.11 shows that equality occurs there. Part 4 says that the inequality becomes strict when the index goes far enough out. Test 1 below shows the equality at one index and the strict inequality after it. Lemma 3.23.13, part 2, and Lemma 3.23.14 are earlier forms of parts 3 and 4, for an element of an immediate extension.

### The approximation type and the henselization

**Lemma 3.58.4 (pseudo Cauchy sequences and approximation types).** Let $t$ be an element of a valued field extension of $E$.

1. Let $t$ be a limit of a pCs $(c_\rho)$ in $E$ of transcendental type. Then $(\gamma_\rho)$ is cofinal in $\nu(t - E)$, the set $\nu(t - E)$ has no largest element, and no $b \in E$ is a limit of $(c_\rho)$. Let $f \in E[X]$ be nonzero, and let $\rho_2 = \rho_2(f)$ be as in Lemma 3.58.3, part 4. Then for each $\rho \ge \rho_2$ and each $c \in E$ with $\nu(t - c) \ge \gamma_\rho$ we have $\nu(f(t) - f(c)) > \nu(f(t)) = \nu(f(c))$. In particular the approximation type of $t$ over $E$ is transcendental.
2. Conversely, let the approximation type of $t$ over $E$ be transcendental. Then there is a pCs in $E$ with the limit $t$ whose family $(\gamma_\rho)$ is cofinal in $\nu(t - E)$, and each such pCs is of transcendental type.
3. In the situation of part 1 or part 2, $t$ is transcendental over $E$, and $E(t)|E$ is immediate.

Status: known in substance. Part 3 is Theorem 2 of Kaplansky [Kap42], in the form of [KV, Theorem 6.1 and Corollary 6.2]. We give a complete proof.

This statement is not in Lean.

*Proof.* (1) Let $b \in E$, and assume that $\nu(t - b) \ge \gamma_\rho$ for all $\rho$. Let $\rho \in \Lambda$, and take $\rho' > \rho$. Then $\nu(t - c_\rho) = \gamma_\rho < \gamma_{\rho'} \le \nu(t - b)$, so $\nu(c_\rho - b) = \gamma_\rho$. So for $f = X - b$ the value $\nu(f(c_\rho)) = \gamma_\rho$ is strictly increasing, and not eventually constant. This contradicts the transcendental type. So for each $b \in E$ there is $\rho$ with $\nu(t - b) < \gamma_\rho$. Since $\gamma_\rho = \nu(t - c_\rho) \in \nu(t - E)$, the family $(\gamma_\rho)$ is cofinal in $\nu(t - E)$, and $\nu(t - E)$ has no largest element. A limit $b \in E$ of $(c_\rho)$ would have $\nu(b - c_\rho) = \gamma_\rho$, so $\nu(t - b) \ge \min(\nu(t - c_\rho), \nu(c_\rho - b)) = \gamma_\rho$ for all $\rho$, which we have just excluded.

Now let $f \ne 0$, $\rho \ge \rho_2(f)$, and $c \in E$ with $\nu(t - c) \ge \gamma_\rho$. Let $\beta_i$ be as in Lemma 3.58.3. Lemma 3.58.3, part 3, for the nonzero polynomials $f^{[i]}$ gives $\nu(f^{[i]}(t)) = \beta_i$. The Taylor formula at $t$ gives
$$f(c) - f(t) = \sum_{i \ge 1} f^{[i]}(t)\,(c - t)^i, \qquad \nu(f(c) - f(t)) \ge \min_{i \ge 1}\big(\beta_i + i\,\nu(c - t)\big) \ge \min_{i \ge 1}\big(\beta_i + i\gamma_\rho\big).$$
By Lemma 3.58.3, part 4, at the index $\rho$, the right side is larger than $\beta_0 = \nu(f(t))$. So $\nu(f(c) - f(t)) > \nu(f(t))$, and $\nu(f(c)) = \nu(f(t))$. Thus the approximation type fixes the value of $f$ on the ball of $\gamma_\rho$. With the first paragraph, it is transcendental.

(2) The set $S = \nu(t - E)$ has no largest element. So $t \notin E$, and $S$ consists of finite values. Take a cofinal subset of $S$ that is well ordered, with no largest element. In rank one, a strictly increasing sequence $\gamma_1 < \gamma_2 < \dots$ in $S$ with $\sup_n \gamma_n = \sup S$ suffices, and no choice principle beyond this is needed. In general the existence of a cofinal well ordered subset uses the axiom of choice. For each element $\gamma$ of this subset choose $c_\gamma \in E$ with $\nu(t - c_\gamma) = \gamma$. For $\gamma < \gamma'$ we get $\nu(c_{\gamma'} - c_\gamma) = \nu((t - c_\gamma) - (t - c_{\gamma'})) = \gamma$. So $(c_\gamma)$ is a pCs with the limit $t$, and its family of distances is the cofinal subset. Let $(c_\rho)$ be any pCs in $E$ with the limit $t$ and with $(\gamma_\rho)$ cofinal in $S$. Let $f \in E[X]$. Its value is fixed on the ball of some $\gamma \in S$. Eventually $\gamma_\rho \ge \gamma$, and then $c_\rho$ lies in this ball, because $\nu(t - c_\rho) = \gamma_\rho$. So $\nu(f(c_\rho))$ is eventually constant.

(3) By part 2, the situation of part 2 gives a pCs of transcendental type with the limit $t$. So we may assume the situation of part 1. Lemma 3.58.3, part 3, gives that $t$ is transcendental over $E$. Let $f \in E[X]$ be nonzero. Part 1 gives $c \in E$ with $\nu(f(t) - f(c)) > \nu(f(t)) = \nu(f(c))$. So $\nu(f(t)) \in \nu(E^\times)$, and the value group of $E(t)$ is that of $E$. Let $f, g \in E[X]$ be nonzero with $\nu(f(t)) = \nu(g(t))$. Take one $c \in E$ that works in part 1 for $f$ and for $g$ (take $\rho \ge \rho_2(f), \rho_2(g)$). Then $f(t) = f(c)(1 + \varepsilon_1)$ and $g(t) = g(c)(1 + \varepsilon_2)$ with $\nu(\varepsilon_1), \nu(\varepsilon_2) > 0$. So the residue of $f(t)/g(t)$ is the residue of $f(c)/g(c) \in E$. The residue field of $E(t)$ is that of $E$. $\square$

So in Theorem 3.58.7 below, the hypothesis "$E(t)|E$ is immediate" is not needed: it follows.

**Lemma 3.58.5 (over $E$ and over $E^h$).** Let $(L, \nu)$ be a valued field of rank one, let $E \subseteq L$ be a subfield, let $t \in L$, and let $E^h$ be the henselization of $E$ inside a henselization $L^h$ of $L$. Then:

1. If $t \notin E^h$, then $\nu(t - E) = \nu(t - E^h)$.
2. The approximation type of $t$ over $E$ is transcendental if and only if the approximation type of $t$ over $E^h$ is transcendental.
3. A pCs in $E$ with the limit $t$ is of transcendental type over $E$ if and only if it is of transcendental type as a pCs in $E^h$, that is, for all $f \in E^h[X]$.

Status: a result of this project. We did not search the literature for it, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* A valued field of rank one is dense in its henselization, because the henselization lies in the completion ([Kuh-book]; see also [KV, proof of Lemma 10.1]). We use this density for $E \subseteq E^h$.

(1) The inclusion $\nu(t - E) \subseteq \nu(t - E^h)$ is clear. Let $b \in E^h$. Since $t \ne b$, the value $\nu(t - b)$ is finite. By density take $c \in E$ with $\nu(b - c) > \nu(t - b)$. Then $\nu(t - c) = \nu(t - b)$.

(2) "If". By Lemma 3.58.4, part 3, over the base $E^h$, the element $t$ is transcendental over $E^h$. So $t \notin E^h$, and part 1 gives $\nu(t - E) = \nu(t - E^h)$. This set has no largest element. Let $f \in E[X]$. Its value is fixed on a ball $\{c \in E^h : \nu(t - c) \ge \gamma\}$ with $\gamma \in \nu(t - E^h) = \nu(t - E)$. The ball of $\gamma$ over $E$ is a subset, so the value is fixed over $E$ too.

"Only if". By Lemma 3.58.4, parts 2 and 3, $t$ is transcendental over $E$, so also over the algebraic extension $E^h$. So $t \notin E^h$, and by part 1 the set $S = \nu(t - E^h) = \nu(t - E)$ has no largest element. Assume that the value of some $g \in E^h[X]$ is not fixed over $E^h$, and take such a $g$ of least degree $n$. Then $n \ge 1$, because constants have fixed values. The nonzero Hasse derivatives $g^{[i]}$ with $i \ge 1$ have smaller degree. So their values are fixed on one ball $\{c \in E^h : \nu(t - c) \ge \gamma_0\}$, with values $\beta_i$. These are finite: the ball is infinite, because $S$ has no largest element, and a nonzero polynomial has finitely many roots. For $c$ in this ball put $\gamma = \nu(t - c)$. The Taylor formula $g(t) - g(c) = \sum_{i \ge 1} g^{[i]}(c)(t - c)^i$ has terms of the values $\beta_i + i\gamma$. As in the proof of Lemma 3.58.3, part 2, two of the lines $\gamma \mapsto \beta_i + i\gamma$ meet in at most one point. Since $S$ has no largest element, there is $\gamma_1 \in S$ with $\gamma_1 \ge \gamma_0$ that is larger than each meeting point which lies below some element of $S$. Then there is $h \ge 1$ such that $\beta_h + h\gamma$ is the strict minimum for all $\gamma \in S$ with $\gamma \ge \gamma_1$, and
$$\nu(g(t) - g(c)) = \beta_h + h\,\nu(t - c) \quad \text{for each } c \in E^h \text{ with } \nu(t - c) \ge \gamma_1.$$
The value $\nu(g(t))$ is finite, because $t$ is transcendental over $E^h$. If $\beta_h + h\gamma' > \nu(g(t))$ for one $\gamma' \ge \gamma_1$ in $S$, then $\nu(g(c)) = \nu(g(t))$ on the ball of $\gamma'$, and the value of $g$ is fixed. This is false. So $\beta_h + h\gamma \le \nu(g(t))$ for all $\gamma \ge \gamma_1$ in $S$. The left side is strictly increasing in $\gamma$ and $S$ has no largest element, so the inequality is strict. Hence
$$\nu(g(c)) = \beta_h + h\,\nu(t - c) < \nu(g(t)) \quad \text{for each } c \in E^h \text{ with } \nu(t - c) \ge \gamma_1.$$
For such $c$ we have $\nu(c) \ge \min(\nu(t), \gamma_1) =: \kappa$. Write $g = \sum_{j \le n} a_jX^j$. By density choose $a'_j \in E$ with $\nu(a_j - a'_j) > \nu(g(t)) + j\max(0, -\kappa)$, and put $g' = \sum_j a'_jX^j \in E[X]$. Then $\nu((g - g')(c)) \ge \min_j(\nu(a_j - a'_j) + j\nu(c)) > \nu(g(t))$ for each $c$ as above. So for each $c \in E$ with $\nu(t - c) \ge \gamma_1$ we get $\nu(g'(c)) = \nu(g(c)) = \beta_h + h\,\nu(t - c)$. In particular $g' \ne 0$. Let $\gamma \in \nu(t - E)$. The ball of $\max(\gamma, \gamma_1)$ over $E$ contains elements $c$ with at least two distinct values $\nu(t - c)$, because $\nu(t - E) = S$ has no largest element. Since $h \ge 1$, the value of $g'$ is not constant on the ball of $\gamma$. So the approximation type of $t$ over $E$ does not fix the value of $g' \in E[X]$. This is a contradiction.

(3) The direction "if" is clear, because $E[X] \subseteq E^h[X]$. Let $(c_\rho)$ be of transcendental type over $E$. By Lemma 3.58.3, part 3, $t$ is transcendental over $E$, so $t \notin E^h$, and part 1 gives $\nu(t - E^h) = \nu(t - E)$. By Lemma 3.58.4, part 1, the approximation type of $t$ over $E$ is transcendental, and $(\gamma_\rho)$ is cofinal in $\nu(t - E)$. By part 2 the approximation type over $E^h$ is transcendental. Let $f \in E^h[X]$. Its value is fixed on the ball over $E^h$ of some $\gamma \in \nu(t - E^h) = \nu(t - E)$. Eventually $\gamma_\rho \ge \gamma$, and then $c_\rho$ lies in this ball. So $\nu(f(c_\rho))$ is eventually constant. $\square$

So in rank one, "transcendental type over $E$" and "transcendental type over $E^h$" are the same condition. When the base grows by a transcendental element, the condition can fail. Test 2 gives an element $t_2$ of transcendental type over $K_0$ and of algebraic type over $K_0(t_1)$.

### The Taylor bound

**Lemma 3.58.6 (the Taylor bound of transcendental type).** Let $(L, \nu)$ be a valued field, let $E \subseteq L$ be a subfield, and let $t \in L$ be a limit of a pCs $(c_\rho)$ in $E$ of transcendental type. Let $Z \subseteq E[X] \setminus \{0\}$ be finite. Then there is $\rho_0 \in \Lambda$ with the following property. Let $\rho_0 \le \rho < \sigma$, put $c = c_\sigma$, take any $\mu \in E^\times$ with $\nu(\mu) = \gamma_\rho$ (for example $\mu = c_\sigma - c_\rho$), and put $t' = (t - c)/\mu$. Then:

1. $\nu(t') = \gamma_\sigma - \gamma_\rho > 0$;
2. $g(t) = \sum_{i \ge 0} g^{[i]}(c)\, \mu^i\, t'^i$ for each $g \in Z$;
3. for each $g \in Z$: $g(c) \ne 0$, $\nu(g(c)) = \nu(g(t))$, and $\nu(g^{[i]}(c)\mu^i) > \nu(g(c))$ for each $i \ge 1$ with $g^{[i]} \ne 0$.

The element $t'$ is transcendental over $E$, and $E(t') = E(t)$.

Status: a result of this project. It is a form of [KK09, Lemma 2.18], with the normalization $\nu(t') > 0$ and the least value at the constant term. The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* For each $g \in Z$, Lemma 3.58.3 applied to $g$ gives an index $\rho_2(g)$ as in its part 4, and applied to each nonzero $g^{[i]}$ it gives an index after which $\nu(g^{[i]}(c_\rho))$ is constant. Let $\rho_0$ be the largest of these finitely many indices. Let $\rho_0 \le \rho < \sigma$.

(1) $\nu(t - c_\sigma) = \gamma_\sigma$ and $\nu(\mu) = \gamma_\rho < \gamma_\sigma$.

(2) This is the Taylor formula at $c$, with $t - c = \mu t'$.

(3) Let $\beta_i = \beta_i(g)$ be as in Lemma 3.58.3. Since $\sigma \ge \rho_0$, we have $\nu(g(c_\sigma)) = \beta_0 = \nu(g(t)) < \infty$ (Lemma 3.58.3, part 3), so $g(c) \ne 0$. Also $\nu(g^{[i]}(c_\sigma)) = \beta_i$. Since $\rho \ge \rho_0 \ge \rho_2(g)$, Lemma 3.58.3, part 4, at the index $\rho$ gives $\beta_0 < \beta_i + i\gamma_\rho$. So $\nu(g^{[i]}(c)\mu^i) = \beta_i + i\gamma_\rho > \beta_0 = \nu(g(c))$.

The last sentence: $t$ is transcendental over $E$ by Lemma 3.58.3, part 3, and $t \mapsto t'$ is an affine change of the variable over $E$. $\square$

Two remarks on the choice of $\mu$. First, $\nu(\mu)$ need not be positive. In Test 2 the values $\gamma_\rho$ are negative. Lemma 3.45.9 asks $\nu(\mu) > 0$, but Steps 2 to 5 of the proof of Proposition 3.45.10 use only $\nu(t') > 0$. Second, the center is $c_\sigma$, and the scale is the distance at the earlier index $\rho$. With the center $c_\rho$ and the scale $\gamma_\rho$ we would get $\nu(t') = 0$, and $t'$ would not lie in the maximal ideal. In Proposition 3.47.8 this is the shift from $\psi$ to $\psi''$.

### The theorem

**Theorem 3.58.7 (M goes up along a step of transcendental type).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, let $E$ be a field with $k \subseteq E \subseteq F$, and let $t \in F$ be a limit of a pCs in $E$ of transcendental type. If M($E$) holds, then M($E(t)$) holds. In addition, $t$ is transcendental over $E$, the extension $E(t)|E$ is immediate, and a pCs in $E$ with the limit $t$ is of transcendental type over $E$ if and only if it is of transcendental type over the henselization $E^h$ inside $F^h$.

Status: a result of this project. It is the form, for the property M, of a known step: [KK09, Lemma 3.9] treats immediate transcendental steps of transcendental approximation type in the language of smooth uniformization. The proof is new in this form, and it is not yet in a journal. Its proof does not use [KK09, Lemma 3.9]. It uses Lemma 3.45.17, which states Steps 2 and 4 of the proof of Proposition 3.45.10 as a lemma. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line, Steps 1 to 5, with Lemmas 3.58.3 to 3.58.6, and found no false step. An outside expert has not read it.

This statement is not in Lean.

*Proof.* By Lemma 3.58.3, part 3, $t$ is transcendental over $E$. By Lemma 3.58.4, part 3, $E(t)|E$ is immediate. Lemma 3.58.5, part 3, with $L = F$, gives the last claim. The valuation is not trivial on $E$, because the values $\gamma_\rho = \nu(c_\sigma - c_\rho)$ form a strictly increasing family in $\nu(E^\times)$. By Definition 3.45.1, part 3, $E$ and $E(t)$ are valued function fields over $k$, and they have rank one. We follow the proof of Proposition 3.45.10 for $s = 1$ and $y = t$, with Lemma 3.58.6 in place of Lemma 3.45.9. Steps 1, 3 and 5 change, and we write them in full.

Step 1: the ring $R'$. Let $Z \subseteq E[X] \setminus \{0\}$ be finite. Take $\rho_0$ for $Z$ as in Lemma 3.58.6, indices $\rho_0 \le \rho < \sigma$, $c = c_\sigma$, $\mu = c_\sigma - c_\rho$ and $t' = (t - c)/\mu$. Let $\Sigma_E$ be the set of $\mu$ and of the nonzero elements $g^{[i]}(c)\mu^i$ with $g \in Z$ and $i \ge 0$. By M($E$) there is a state of $E$, and there is a later state $(R_E, D_E)$ in which the elements of $\Sigma_E$ are monomials and $\Sigma_E$ is totally ordered by divisibility. Let $\mathfrak{m}$ be the maximal ideal of $R_E$, and put
$$R' = R_E[t']_{(\mathfrak{m}, t')}, \qquad D' = D_E.$$

Step 2: $(R', D')$ is a state of $E(t)$. This is Lemma 3.45.17 for $s = 1$ and $t_1 = t'$, that is, Step 2 of the proof of Proposition 3.45.10. The hypotheses of the lemma hold: $t' \in E(t) \subseteq F$, $t'$ is transcendental over $E$ (Lemma 3.58.6), and $\nu(t') > 0$ (Lemma 3.58.6, part 1). Also $E(t') = E(t)$ (Lemma 3.58.6). The lemma does not use $\nu(\mu) > 0$ or density. So $R'$ is a regular local ring of dimension $\dim R_E + 1$, with a regular system of parameters formed by one of $R_E$ that contains $D_E$ and by $t'$. It is essentially of finite type over $k$, its fraction field is $E(t)$, and $\nu$ dominates it. The set $D'$ is a part of a regular system of parameters.

Step 3: each $g(t)$ is a monomial. Let $g \in Z$, and put $a = g(c)$ and $b_i = g^{[i]}(c)\mu^i$ for $i \ge 1$ with $g^{[i]} \ne 0$. By Lemma 3.58.6, part 3, $a \ne 0$ and $\nu(b_i) > \nu(a)$. Both $a$ and $b_i$ lie in $\Sigma_E$, so they are comparable for divisibility in $R_E$, and rule (C) gives $b_i/a \in R_E$. By Lemma 3.58.6, part 2,
$$g(t) = a\Big(1 + \sum_{i \ge 1} \frac{b_i}{a}\, t'^i\Big),$$
and the factor in the brackets lies in $1 + t'R' \subseteq R'^\times$. The element $a$ is a monomial of $(R_E, D_E)$, and $R_E^\times \subseteq R'^\times$ by rule (D). So $g(t)$ is a monomial of $(R', D')$, and $g(t)/g(c) \in R'^\times$.

Step 4: comparison. This is the last sentence of Lemma 3.45.17, that is, Step 4 of the proof of Proposition 3.45.10. For $g, g' \in Z$ the elements $g(c)$ and $g'(c)$ lie in $\Sigma_E$, so one divides the other in $R_E \subseteq R'$. By Step 3, $g(t)$ and $g'(t)$ are comparable for divisibility in $R'$.

Step 5: M($E(t)$). Let $(A_0, D_0)$ be a state of $E(t)$, and let $\Sigma \subseteq E(t)^\times$ be finite. Write $A_0 = B_\mathfrak{q}$ with $B = k[g_1, \dots, g_r] \subseteq A_0$, and omit the $g_i$ that are $0$. Since $\nu$ dominates $A_0$, we have $\mathfrak{q} = \mathfrak{m}_\nu \cap B$, where $\mathfrak{m}_\nu$ is the maximal ideal of the valuation ring. Write each element of $\{g_i\} \cup D_0 \cup \Sigma$ as $a(t)/b(t)$ with $a, b \in E[X] \setminus \{0\}$. This is possible because $t$ is transcendental over $E$. Let $Z$ be the set of these polynomials $a$ and $b$ and of the products $ab'$ and $a'b$ for each two elements $a/b$ and $a'/b'$ of $\Sigma$. Take the state $(R', D')$ of Steps 1 and 2 for this $Z$. By Step 3 each element $a(t)/b(t)$ is $a(c)/b(c)$ times a unit of $R'$, and $a(c)/b(c)$ is a quotient of two monomials of $(R_E, D_E)$. So each element of $D_0$ and of $\Sigma$ is a monomial of $(R', D')$. Let $g_i = a(t)/b(t)$. Then $\nu(g_i) \ge 0$, because $g_i \in A_0$ and $\nu$ dominates $A_0$. By Lemma 3.58.6, part 3, $\nu(a(c)) - \nu(b(c)) = \nu(a(t)) - \nu(b(t)) = \nu(g_i) \ge 0$. The elements $a(c)$ and $b(c)$ lie in $\Sigma_E$, so they are comparable, and rule (C) gives $a(c)/b(c) \in R_E$. So $g_i \in R'$, and $B \subseteq R'$. The elements of $B \setminus \mathfrak{q}$ have the value $0$, so they are units of $R'$ by rule (U), and $A_0 \subseteq R'$. So $(R', D')$ is later than $(A_0, D_0)$. Let $\sigma_1 = a(t)/b(t)$ and $\sigma_2 = a'(t)/b'(t)$ be in $\Sigma$ with $\nu(\sigma_1) \ge \nu(\sigma_2)$. The polynomials $ab'$ and $a'b$ lie in $Z$. By Lemma 3.58.6, part 3,
$$\nu(a(c)b'(c)) = \nu(a(t)b'(t)) \ge \nu(a'(t)b(t)) = \nu(a'(c)b(c)).$$
Both products lie in $\Sigma_E$, so rule (C) gives $a(c)b'(c)/(a'(c)b(c)) \in R_E$. By Step 3, $\sigma_1/\sigma_2$ is this element times a unit of $R'$. So $\sigma_2$ divides $\sigma_1$ in $R'$, and $\Sigma$ is totally ordered by divisibility. The existence of a state of $E(t)$ is the case $Z = \{1\}$ of Steps 1 and 2. $\square$

Where the hypotheses are used. M($E$) is used once, in Step 1. The transcendental type is used only through Lemma 3.58.6, that is, through Lemma 3.58.3. Rank one is used to say that $E$ and $E(t)$ are valued function fields of rank one, as in Section 3.45, and in Lemma 3.58.5. The proof does not use that $k$ is algebraically closed or of characteristic $p$. It has no condition of separability and no $p$-basis: the extension $E(t)|E$ is purely transcendental, hence separable. Separability enters only when one goes from $E(t)$ to a finite extension, through Lemma 3.45.8 (which needs the extension inside $E(t)^h$) or through Lemma 3.45.11. Example 3.45.14 is not of the form of Theorem 3.58.7, because there $F|E$ is algebraic.

Step 3 needs less than Lemma 3.58.6 gives. The weak inequality $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$ for $i \ge 1$, together with $g(c) \ne 0$ and $\nu(t') > 0$, already makes the bracket a unit and gives $\nu(g(t)) = \nu(g(c))$. Example 3.58.11 shows a case of equality.

**Remark 3.58.8 (the dense case is a special case).** Let $(E(y), \nu)$ be a valued field of rank one, with $y$ transcendental over $E$ and $E$ dense in $E(y)$. Choose $c_n \in E$ with $\nu(y - c_n)$ strictly increasing and unbounded. This is possible: $y \notin E$, and density gives, for each $n$, an element $c_{n+1}$ with $\nu(y - c_{n+1}) > \max(\nu(y - c_n), n)$. For $m > n$ we get $\nu(c_m - c_n) = \nu(y - c_n)$, so $(c_n)$ is a pCs with the limit $y$. Let $f \in E[X]$ be nonzero. Then $f(y) \ne 0$. The Taylor formula at $y$ gives $f(c_n) - f(y) = \sum_{i \ge 1} f^{[i]}(y)(c_n - y)^i$. Its coefficients do not depend on $n$, so its value tends to $\infty$, and $\nu(f(c_n)) = \nu(f(y))$ for large $n$. So $(c_n)$ is of transcendental type, and Theorem 3.58.7 contains Proposition 3.45.10 for $s = 1$. A dense step in several variables at once is a tower of dense steps in one variable, so Corollary 3.58.14 covers it too.

Status: elementary. The fact that a dense element has a transcendental approximation type is the second case of [KK09, Lemma 2.17].

This statement is not in Lean.

### Test 1: a monomial base

Data. Let $p = 2$, $k = \overline{\mathbb{F}}_2$, and $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2 \subset \mathbb{R}$. Let $H = k((u^{\Gamma_0}))$ be the field of Hahn series $\sum_\gamma a_\gamma u^\gamma$ with $a_\gamma \in k$ and well ordered support in $\Gamma_0$. Its valuation $\nu$ is the least exponent. The value group of $H$ is $\Gamma_0$, its residue field is $k$, and $H$ is henselian [Kuh-book]. For $a = (a_1, a_2) \in \mathbb{Z}^2$ write $u^a = u_1^{a_1}u_2^{a_2}$ with $u_1 = u^1$ and $u_2 = u^{\sqrt2}$, so $u^a = u^{a_1 + a_2\sqrt2}$ and $\nu(u^a) = a_1 + a_2\sqrt2$. Distinct $a$ give distinct values, because $\sqrt2$ is irrational. So a nonzero polynomial in $u_1, u_2$ has a finite value, $u_1$ and $u_2$ are algebraically independent over $k$, and $K_0 = k(u_1, u_2) \subseteq H$ carries the monomial valuation with the values $1$ and $\sqrt2$. Each field between $K_0$ and $H$ is immediate over $K_0$, because all three have the value group $\Gamma_0$ and the residue field $k$.

Let $\lambda = \sqrt2 - 1$, so $0 < \lambda < 1$. Write $\lambda^n = A_n + B_n\sqrt2$ with $v_n = (A_n, B_n) \in \mathbb{Z}^2$. Then $v_1 = (-1, 1)$, $v_2 = (3, -2)$, $v_3 = (-7, 5)$, $v_4 = (17, -12)$, $v_5 = (-41, 29)$, $v_6 = (99, -70)$, and $v_{n+2} = v_n - 2v_{n+1}$, because $\lambda^2 = 1 - 2\lambda$. Put $\tau_n = u_1u^{-v_n}$. Then $\nu(\tau_n) = s_n$ with $s_n = 1 - \lambda^n$, and $(s_n)$ is strictly increasing with limit $1$.

| $n$ | $\tau_n$ | $s_n$ | numerical |
|---|---|---|---|
| 1 | $u_1^{2}u_2^{-1}$ | $2 - \sqrt2$ | 0.5858 |
| 2 | $u_1^{-2}u_2^{2}$ | $2\sqrt2 - 2$ | 0.8284 |
| 3 | $u_1^{8}u_2^{-5}$ | $8 - 5\sqrt2$ | 0.9289 |
| 4 | $u_1^{-16}u_2^{12}$ | $12\sqrt2 - 16$ | 0.9706 |
| 5 | $u_1^{42}u_2^{-29}$ | $42 - 29\sqrt2$ | 0.9878 |
| 6 | $u_1^{-98}u_2^{70}$ | $70\sqrt2 - 98$ | 0.9949 |

Let $w = \sum_{n \ge 1}\tau_n \in H$, a series with the support $\{s_n : n \ge 1\}$, and let $c_N = \sum_{n \le N}\tau_n \in k[u_1^{\pm1}, u_2^{\pm1}]$. Let
$$f = X^2 + \tau_1X + \tau_1\tau_2 \in K_0[X].$$
In characteristic 2 its Hasse derivatives are $f^{[1]} = 2X + \tau_1 = \tau_1$ and $f^{[2]} = 1$.

**Proposition 3.58.9 (Test 1).** In this situation:

1. $\nu(w - c) < 1$ for every $c \in K_0$, and $\nu(w - c_N) = s_{N+1}$. So $(c_N)$ is a pCs in $K_0$ with the limit $w$ and with $\gamma_N = s_{N+1}$. The family $(\gamma_N)$ is cofinal in $\nu(w - K_0)$, and $w$ does not lie in the closure of $K_0$ in $H$.
2. The pCs $(c_N)$ is of transcendental type over $K_0$, and also over the henselization $K_0^h \subseteq H$.
3. $w$ is transcendental over $K_0$, and $K_0(w)|K_0$ is immediate.
4. The field $K_0(w)$, with $y = w$, is in Setting RF (Definition 3.46.1) with $m = 2$, in case (b) at level $0$. M($K_0(w)$) follows from Theorem 3.58.7 with $E = K_0$, and it also follows from Theorem 3.47.2, part 3.
5. $\nu(f(c_1)) = \sqrt2$, $\nu(f(c_2)) = 4\sqrt2 - 4 \approx 1.6569$, and $\nu(f(c_N)) = 10 - 6\sqrt2 \approx 1.5147 = \nu(f(w))$ for $N \ge 3$. With $\beta_0 = 10 - 6\sqrt2$, $\beta_1 = s_1$ and $\beta_2 = 0$, the inequality $\beta_1 + \gamma_N > \beta_0$ holds if and only if $N \ge 3$, with equality at $N = 2$, and $\beta_2 + 2\gamma_N > \beta_0$ holds for all $N \ge 1$. So $\rho_0 = 3$ is the least index that works in Lemma 3.58.6 for $Z = \{f\}$.
6. Take $\rho = 3$, $\sigma = 4$, $c = c_4$, $\mu = \tau_4 = c_4 - c_3$ and $t' = (w - c_4)/\tau_4$, with $\nu(t') = s_5 - s_4 = 58 - 41\sqrt2 \approx 0.01724$. Put $x_1 = u^{v_4} = u_1^{17}u_2^{-12}$ and $x_2 = u^{v_5} = u_1^{-41}u_2^{29}$. Then $u_1 = x_1^{29}x_2^{12}$ and $u_2 = x_1^{41}x_2^{17}$. The pair $R_E = k[x_1, x_2]_{(x_1, x_2)}$, $D_E = \{x_1, x_2\}$ is a state of $K_0$ later than $(k[u_1, u_2]_{(u_1, u_2)}, \{u_1, u_2\})$. The set $\Sigma_E$ of Step 1 consists of monomials of this state and is totally ordered by divisibility. In $R' = k[x_1, x_2, t']_{(x_1, x_2, t')}$,
$$f(w) = x_1^{44}x_2^{18}\Big(1 + x_1x_2(1 + t') + x_1^4x_2^2 + x_1^{10}x_2^4 + x_1^{12}x_2^6(1 + t'^2)\Big),$$
and the bracket is a unit of $R'$.
7. (Comparison with Proposition 3.47.8 for $l = 0$.) The ring of Proposition 3.47.8 for $l = 0$ is $R = k[x, \tilde t]_{(x, \tilde t)}$ with $\tilde t = \psi''/N$. This is the ring $R_E[t']_{(\mathfrak{m}, t')}$ of Theorem 3.58.7 with $R_E = k[x]_{(x)}$, the center $c$ with $\psi'' = y - c$, and $\mu = N$. For the choice $\psi = y - c_3$ and $\psi'' = y - c_4$ we get $N = \tau_4$ and $\tilde t = t'$. The weak inequality of Claim 1 there is Lemma 3.58.6, part 3, in the weak form, and at the index $\rho = 2$ it is an equality for $j = 1$.

Status: a result of this project, with cited input (Volume 5, Corollary 4.5.6, which rests on [Kap42] and [Kuh10, Theorem 1.1]; Theorem 3.47.2 for the second proof in part 4). The numbers of parts 5 and 6 are a direct computation, given in the proof. Part 7 is a comparison of two constructions, under the proviso stated after the proof. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Let $c \in K_0^\times$, and write $c = P/Q$ with Laurent polynomials $P, Q$ in $u_1, u_2$. Let $\kappa u^a$ be the term of $Q$ of least value, so $Q = \kappa u^a(1 - q)$, where $\kappa \in k^\times$ and $q$ is a Laurent polynomial whose monomials have positive values $\delta_1, \dots, \delta_r$. In $H$ we have $c = \kappa^{-1}u^{-a}P\sum_{j \ge 0}q^j$. So the support of $c$ lies in a finite set plus the set of the sums $\sum_j n_j\delta_j$ with $n_j \in \mathbb{N}$. Below any bound $B$ there are only finitely many such sums, because $\sum_j n_j \le B/\min_j\delta_j$. So the support of $c$ meets $(-\infty, 1)$ in a finite set. The support of $w$ is the infinite set $\{s_n\} \subset (0, 1)$, with all coefficients $1$. So some $s_n$ is not in the support of $c$. Then the coefficient of $u^{s_n}$ in $w - c$ is $1$, and $\nu(w - c) \le s_n < 1$. For $c = 0$ this is clear too. Next, $w - c_N = \sum_{n > N}\tau_n$ has the value $s_{N+1}$, and for $M > N$ also $\nu(c_M - c_N) = s_{N+1}$. So $(c_N)$ is a pCs with the limit $w$ and $\gamma_N = s_{N+1}$. Since $s_N \to 1$ and every element of $\nu(w - K_0)$ is smaller than $1$, the family is cofinal. An element of the closure of $K_0$ would have unbounded distances to $K_0$.

(2) The field $H$ is henselian, so it contains a henselization $K_0^h$ of $K_0$, and $K_0^h|K_0$ is immediate [Kuh-book]. A valued field of rank one is dense in its henselization (see the proof of Lemma 3.58.5). We show that $(c_N)$ has no limit in $K_0^h$. Let $b \in K_0^h$ be a limit. Then $\nu(w - b) \ge \min(\nu(w - c_N), \nu(c_N - b)) = s_{N+1}$ for all $N$, so $\nu(w - b) \ge 1$. By density take $c \in K_0$ with $\nu(b - c) \ge 1$. Then $\nu(w - c) \ge 1$, which contradicts part 1. The valuation of $K_0$ is the monomial valuation with the values $1$ and $\sqrt2$, which are linearly independent over $\mathbb{Q}$. This is the situation of Volume 5, Section 4.5, with $m = 2$. By Volume 5, Corollary 4.5.6, each pCs in $K_0^h$ with no limit in $K_0^h$ is of transcendental type. So $(c_N)$ is of transcendental type over $K_0^h$, and in particular over $K_0$.

(3) Lemma 3.58.3, part 3, and Lemma 3.58.4, part 3, with part 2. The extension is also immediate because $K_0(w) \subseteq H$.

(4) The field $k$ is algebraically closed of characteristic 2, $w$ is transcendental over $K_0$ (part 3), the valuation has rank one, the residue field is $k$, and the values of $u_1, u_2$ are linearly independent over $\mathbb{Q}$. So $K_0(w)$ is in Setting RF. Its value group is $\Gamma_0$, which is free of rank $m = 2$. By Theorem 3.46.15, part 3, this is case (b). The set $S(1) = \nu(w - K_0)$ has no maximum by part 1, so the empty admissible sequence already gives (P) of Proposition 3.46.11, at level $0$. The base $K_0$ has M: apply Theorem 3.47.2, part 3, to Setting RF with $m = 1$, the base $k(u_1)$ and $y = u_2$, which is case V, because the value group $\mathbb{Z} + \mathbb{Z}\sqrt2$ has rational rank $2$. By part 2, Theorem 3.58.7 applies with $E = K_0$ and $t = w$, and gives M($K_0(w)$). Theorem 3.47.2, part 3, for $y = w$ gives M($K_0(w)$) directly.

(5) In characteristic 2, $c_N^2 = \sum_{n \le N}\tau_n^2$. So for $N \ge 3$
$$f(c_N) = \sum_{n \le N}\tau_n^2 + \sum_{n \le N}\tau_1\tau_n + \tau_1\tau_2 = \sum_{2 \le n \le N}\tau_n^2 + \sum_{3 \le n \le N}\tau_1\tau_n,$$
because $\tau_1^2$ and $\tau_1\tau_2$ occur twice. A direct computation gives the values: $\nu(\tau_n^2) = 2 - 2\lambda^n$ and $\nu(\tau_1\tau_n) = 2 - \lambda - \lambda^n$. For $n \ge 2$ we have $2\lambda^n \le 2\lambda^2 = 6 - 4\sqrt2 \approx 0.343 < \lambda + \lambda^m$ for all $m$. So no value of the form $2s_n$, $n \ge 2$, equals a value $s_1 + s_m$, the monomials are distinct and do not cancel, and the least value is $\min(2s_2, s_1 + s_3) = s_1 + s_3 = 10 - 6\sqrt2$. It is taken only by $\tau_1\tau_3 = u^{(10, -6)}$. Also $f(c_1) = \tau_1^2 + \tau_1^2 + \tau_1\tau_2 = \tau_1\tau_2$, with the value $s_1 + s_2 = \sqrt2$, and $f(c_2) = \tau_2^2$, with the value $2s_2 = 4\sqrt2 - 4$. So $\beta_0 = 10 - 6\sqrt2$, and $\nu(f(w)) = \beta_0$ by Lemma 3.58.3, part 3. The values of $f^{[1]} = \tau_1$ and $f^{[2]} = 1$ are $\beta_1 = s_1$ and $\beta_2 = 0$. Now $\beta_1 + \gamma_N = s_1 + s_{N+1}$, and this is larger than $s_1 + s_3$ if and only if $N \ge 3$, and equal to it for $N = 2$. Also $2\gamma_N = 2s_{N+1} \ge 2s_2 \approx 1.6569 > \beta_0$. The value $\nu(f(c_N))$ is constant from $N = 3$ on. So $\rho_0 = 3$ works, and $\rho_0 = 2$ does not.

(6) A direct computation gives $\det(v_4, v_5) = 17 \cdot 29 - 12 \cdot 41 = 493 - 492 = 1$, $29v_4 + 12v_5 = (1, 0)$ and $41v_4 + 17v_5 = (0, 1)$. So $u_1 = x_1^{29}x_2^{12}$, $u_2 = x_1^{41}x_2^{17}$, the groups of Laurent monomials in $u$ and in $x$ are the same, $k[u^{\pm1}] = k[x^{\pm1}]$ and $k(x_1, x_2) = K_0$. The values of $x_1$ and $x_2$ are $\lambda^4 \approx 0.0294$ and $\lambda^5 \approx 0.0122$, which are positive. So $\nu \ge 0$ on $k[x]$ and $\nu > 0$ on $(x_1, x_2)$, and $\nu$ dominates the regular local ring $R_E = k[x_1, x_2]_{(x_1, x_2)}$, whose fraction field is $K_0$. Since $u_1, u_2$ are monomials in $x$ with exponents in $\mathbb{N}^2$, we have $k[u] \subseteq k[x]$. An element of $k[u]$ outside $(u_1, u_2)$ has a nonzero constant term, so it is a unit of $R_E$. Thus $k[u]_{(u)} \subseteq R_E$, and $u_1, u_2$ are monomials of $(R_E, D_E)$, so the state is later than $(k[u]_{(u)}, \{u_1, u_2\})$. In the exponents of $x$, a direct computation gives $\tau_1 = x^{(17, 7)}$, $\tau_2 = x^{(24, 10)}$, $\tau_3 = x^{(27, 11)}$, $\tau_4 = x^{(28, 12)}$ and $\tau_5 = x^{(29, 11)}$. By the Taylor formula at $c_4$,
$$f(w) = f(c_4) + \tau_1\tau_4\,t' + \tau_4^2\,t'^2, \qquad f(c_4) = \tau_1\tau_3 + \tau_1\tau_4 + \tau_2^2 + \tau_3^2 + \tau_4^2.$$
Here $\tau_1\tau_3 = x^{(44, 18)}$, and the other four terms of $f(c_4)$ are $x^{(44, 18)}$ times $x^{(1, 1)}$, $x^{(4, 2)}$, $x^{(10, 4)}$ and $x^{(12, 6)}$. So $f(c_4)$ is $x^{(44, 18)}$ times a unit of $R_E$, and
$$\Sigma_E = \{\mu, f(c_4), \tau_1\mu, \mu^2\} = \{x^{(28, 12)},\ x^{(44, 18)} \cdot \text{unit},\ x^{(45, 19)},\ x^{(56, 24)}\}.$$
The exponents increase in each coordinate, so $\Sigma_E$ is totally ordered by divisibility. The displayed formula follows, since $\tau_1\tau_4 = x^{(44, 18)}x_1x_2$ and $\tau_4^2 = x^{(44, 18)}x_1^{12}x_2^6$. The bracket lies in $1 + (x_1, x_2, t')$, so it is a unit of $R'$. The value of $t'$ is $s_5 - s_4 = \lambda^4 - \lambda^5 = (17 - 12\sqrt2) - (-41 + 29\sqrt2) = 58 - 41\sqrt2$. The element $t' = \sum_{n \ge 5}\tau_n/\tau_4$ is not a series in $x_1, x_2$ with exponents in $\mathbb{N}^2$: its first term is $\tau_5/\tau_4 = x_1x_2^{-1}$. This does not matter, because $t'$ is a new variable.

(7) In the proof of Proposition 3.47.8 for $l = 0$ we have $R_0 = k[x, t_0]_{(x, t_0)}$ with $t_0 = \psi/u^{a_*}$, then $T = t_0/x^\delta = \psi/N$ and $R = R_0[T]_\mathfrak{n}$, with $\mathfrak{n} = (x, T - c')$ and $c'$ the residue of $T$. Since $t_0 = x^\delta T$, we get $k[x, t_0, T] = k[x, T]$, so $R = k[x, T]_{(x, T - c')}$. In the example $a = \psi'' - \psi = c_3 - c_4 = \tau_4$ in characteristic 2. So $N = \tau_4$, the coefficient is $1$, and $a' = 0$. Then $T = (y - c_3)/\tau_4 = 1 + \sum_{n \ge 5}\tau_n/\tau_4$, so $c' = 1$, and $T - c' = (y - c_3 - \tau_4)/\tau_4 = (y - c_4)/\tau_4 = t'$. So $R = k[x, t']_{(x, t')}$. The $\psi''$-expansion of $f$ has the coefficients $b_{f,j} = f^{[j]}(c_4)$, and $\beta = \nu(\psi) = s_4 = \gamma_3 = \nu(\mu)$. So the inequality $\nu(b_{f,j}) + j\beta \ge \nu(f)$ of Claim 1 is the weak form of Lemma 3.58.6, part 3. For $\psi = y - c_2$ and $\psi'' = y - c_3$, that is, at the index $\rho = 2$, the case $j = 1$ reads $s_1 + s_3 \ge s_1 + s_3$, an equality. $\square$

Proviso for part 7. Proposition 3.47.8 chooses $\beta = \nu(\psi)$ larger than the numbers $\alpha_f$ of Proposition 3.46.16, which are not explicit. It chooses the basis $x_j = u^{\beta_j}$ by Lemma 3.47.4 for its own set of vectors. We cannot check that $\alpha_f < s_4$, or that $(v_4, v_5)$ is a basis that Lemma 3.47.4 can return. So part 7 says only this: the two constructions have the same form, and they agree for the choice $\psi = y - c_3$, $\psi'' = y - c_4$ when that choice is allowed. Lemma 3.58.3 gives the explicit index $\rho_0 = 3$ where Proposition 3.47.8 has the numbers $\alpha_f$.

**Remark 3.58.10 (which fields of Setting RF the theorem reaches).** Let $E = K_0(y)$ be in Setting RF. Then the following are equivalent: (i) $E|K_0$ is immediate; (ii) $S(1) = \nu(y - K_0)$ has no maximum, that is, (P) at level $0$; (iii) $y$ is a limit of a pCs in $K_0$ of transcendental type. So Theorem 3.58.7 with the base $K_0$ gives a second proof of Theorem 3.47.2, part 3, exactly in case (b) at level $0$, and in no other case. Here M($K_0$) is an input. For $m \ge 2$ it comes from Theorem 3.47.2, part 3, in case V (Proposition 3.47.9), with the base $k(u_1, \dots, u_{m-1})$ and $y = u_m$, as in the proof of Proposition 3.58.9, part 4. For $m = 1$ the field $K_0 = k(u_1)$ has the discrete valuation ring $k[u_1]_{(u_1)}$, or $k[u_1^{-1}]_{(u_1^{-1})}$ if $\nu(u_1) < 0$, as a state in which each element of $K_0^\times$ is a unit times a power of the parameter. This gives M($K_0$) directly, as in Example 3.45.13, part 3. So the second proof does not use case (b) of Theorem 3.47.2.

Status: a result of this project, with cited input (Volume 5, Corollary 4.5.6; Theorem 3.46.15; for M($K_0$) with $m \ge 2$, Theorem 3.47.2 in case V). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (i) gives (ii). Assume that $\gamma = \nu(y - c)$, $c \in K_0$, is the largest element. Since $E|K_0$ is immediate, there is $d \in K_0$ with $\nu(d) = \gamma$, and $(y - c)/d$ has a residue $\kappa \in k \subseteq K_0$. Then $\nu(y - c - \kappa d) > \gamma$, a contradiction. (ii) gives (i). By Theorem 3.46.15, part 3, at level $0$ we have $\Gamma = \Gamma_0$, and the residue field is $k$ in Setting RF. (i) gives (iii). Work in a henselization $E^h$, which contains a henselization $K_0^h$. Since $y$ is transcendental, $y \notin K_0^h$, and Lemma 3.58.5, part 1, gives $\nu(y - K_0^h) = \nu(y - K_0)$, a set with no largest element by (ii). Choose $b_n \in K_0$ with $\nu(y - b_n)$ strictly increasing and cofinal in it. As in the proof of Lemma 3.58.4, part 2, $(b_n)$ is a pCs with the limit $y$. It has no limit $b \in K_0^h$: such a $b$ would have $\nu(y - b) \ge \nu(y - b_n)$ for all $n$, so $\nu(y - b)$ would be the largest element of $\nu(y - K_0^h)$. By Volume 5, Corollary 4.5.6, $(b_n)$ is of transcendental type over $K_0^h$, so over $K_0$. (iii) gives (i) by Lemma 3.58.4, part 3. For the last sentence: by Theorem 3.46.15, (P) is case (b), and case V and case (a) do not occur at level $0$ of (P). $\square$

### Three polynomials

**Example 3.58.11 (three polynomials at once).** Keep the data of Test 1, and let $Z = \{f, g, h\}$ with
$$f = X^2 + \tau_1X + \tau_1\tau_2, \qquad g = X^2 + \tau_1X + \tau_1\tau_2 + \tau_1\tau_3, \qquad h = X + \tau_1 + \tau_2.$$
A direct computation gives the following.

1. The values at $w$ are $\nu(f(w)) = 10 - 6\sqrt2 \approx 1.5147$, $\nu(g(w)) = s_1 + s_4 = 11\sqrt2 - 14 \approx 1.5563$ and $\nu(h(w)) = s_3 \approx 0.9289$.
2. Along the pCs, $g(c_N) = f(c_N) + \tau_1\tau_3$, so $g(c_1) = \tau_1\tau_2 + \tau_1\tau_3$, $g(c_2) = \tau_2^2 + \tau_1\tau_3$, $g(c_3) = \tau_2^2 + \tau_3^2$, and $g(c_N) = \sum_{2 \le n \le N}\tau_n^2 + \sum_{4 \le n \le N}\tau_1\tau_n$ for $N \ge 4$. The values are $1.4142$, $1.5147$, $1.6569$ for $N = 1, 2, 3$, and $s_1 + s_4 \approx 1.5563$ for $N \ge 4$. Next $h(c_1) = \tau_2$, $h(c_2) = 0$, and $h(c_N) = \sum_{3 \le n \le N}\tau_n$ with the value $s_3$ for $N \ge 3$.
3. For $g$ we have $\beta_1 = s_1$ and $\beta_1 + \gamma_N - \beta_0 = s_{N+1} - s_4$. Its sign is $-, -, 0, +$ for $N = 1, 2, 3, 4$, and $+$ after. Also $2\gamma_N \ge 2s_2 > s_1 + s_4$. For $h$ we have $h^{[1]} = 1$, $\beta_1 = 0$, and $\beta_1 + \gamma_N - \beta_0 = s_{N+1} - s_3$, with the signs $-, 0, +$ for $N = 1, 2, 3$. So the least indices that work in Lemma 3.58.6 are $\rho_0(f) = 3$, $\rho_0(g) = 4$, $\rho_0(h) = 3$, and $\rho_0 = 4$ for $Z$.
4. Take $\rho = 4$, $\sigma = 5$, $c = c_5$, $\mu = \tau_5$ and $t' = (w - c_5)/\tau_5$, with $\nu(t') = s_6 - s_5 = \lambda^5 - \lambda^6 \approx 0.00714$. Put $x_1 = u^{v_5}$ and $x_2 = u^{v_6}$. Then $\det(v_5, v_6) = (-41)(-70) - 29 \cdot 99 = -1$, $70v_5 + 29v_6 = (1, 0)$ and $99v_5 + 41v_6 = (0, 1)$, so $u_1 = x_1^{70}x_2^{29}$ and $u_2 = x_1^{99}x_2^{41}$. The values of $x_1, x_2$ are $\lambda^5 \approx 0.01219$ and $\lambda^6 \approx 0.00505$. As in Proposition 3.58.9, part 6, $R_E = k[x_1, x_2]_{(x_1, x_2)}$ with $D_E = \{x_1, x_2\}$ is a state of $K_0$ later than $(k[u_1, u_2]_{(u_1, u_2)}, \{u_1, u_2\})$. In the exponents of $x$, $\tau_1, \dots, \tau_7$ are $(41, 17)$, $(58, 24)$, $(65, 27)$, $(68, 28)$, $(69, 29)$, $(70, 28)$, $(69, 31)$.
5. The set $\Sigma_E$ consists of $h(c_5) = \tau_3 + \tau_4 + \tau_5$, $\mu = \tau_5$, $f(c_5)$, $g(c_5)$, $\tau_1\mu = f^{[1]}(c_5)\mu = g^{[1]}(c_5)\mu$ and $\mu^2$. Their exponents in $x$ (of the term of least value) are $(65, 27)$, $(69, 29)$, $(106, 44)$, $(109, 45)$, $(110, 46)$, $(138, 58)$. Each element is this monomial times a unit of $R_E$, and the exponents increase in each coordinate, so $\Sigma_E$ is totally ordered by divisibility.
6. In $R' = k[x_1, x_2, t']_{(x_1, x_2, t')}$:
$$f(w) = x_1^{106}x_2^{44}\big(1 + x_1^3x_2 + x_1^4x_2^2(1 + t') + x_1^{10}x_2^4 + x_1^{24}x_2^{10} + x_1^{30}x_2^{12} + x_1^{32}x_2^{14}(1 + t'^2)\big),$$
$$g(w) = x_1^{109}x_2^{45}\big(1 + x_1x_2(1 + t') + x_1^7x_2^3 + x_1^{21}x_2^9 + x_1^{27}x_2^{11} + x_1^{29}x_2^{13}(1 + t'^2)\big),$$
$$h(w) = x_1^{65}x_2^{27}\big(1 + x_1^3x_2 + x_1^4x_2^2(1 + t')\big).$$
Each bracket is a unit of $R'$.
7. Below $\rho_0$ the construction fails, as Lemma 3.58.6 predicts. For $g$ at $\rho = 2$ (center $c_3$, $\mu = \tau_3$) we get $\nu(g(c_3)) \approx 1.6569 \ne \nu(g(w)) \approx 1.5563$, and the coefficient $g^{[1]}(c_3)\mu = \tau_1\tau_3$ of $t'$ has the value $1.5147 < \nu(g(c_3))$. So Step 3 fails. For $h$ at $\rho = 1$ the center $c_2$ is a root of $h$. At $\rho = 3$ (center $c_4$, $\mu = \tau_4$) the inequality for $g$ is an equality, $\nu(\tau_1\tau_4) = s_1 + s_4 = \nu(g(c_4))$, and Step 3 still works with the weak inequality.

Status: computed by hand. Each number is a direct computation, as given in the text that follows.

This statement is not in Lean.

The computation. The values in part 1 come from part 2 and Lemma 3.58.3, part 3. In part 2 the expressions follow as in the proof of Proposition 3.58.9, part 5, and $s_1 + s_4 = (2 - \sqrt2) + (12\sqrt2 - 16) = 11\sqrt2 - 14$. The exponents in part 4 solve $e = p\,v_5 + q\,v_6$ for the exponent $e = (1 - A_n, -B_n)$ of $\tau_n$. For example $\tau_1 = u_1^2u_2^{-1} = x^{2(70, 29) - (99, 41)} = x^{(41, 17)}$. In characteristic 2,
$$f(c_5) = \tau_1\tau_3 + \tau_1\tau_4 + \tau_1\tau_5 + \tau_2^2 + \tau_3^2 + \tau_4^2 + \tau_5^2, \qquad g(c_5) = f(c_5) + \tau_1\tau_3.$$
In $x$ the terms of $f(c_5)$ are $(106, 44)$, $(109, 45)$, $(110, 46)$, $(116, 48)$, $(130, 54)$, $(136, 56)$, $(138, 58)$. Their differences to $(106, 44)$ are $(0, 0)$, $(3, 1)$, $(4, 2)$, $(10, 4)$, $(24, 10)$, $(30, 12)$, $(32, 14)$. The Taylor formula at $c_5$ gives $f(w) = f(c_5) + \tau_1\tau_5t' + \tau_5^2t'^2$, $g(w) = g(c_5) + \tau_1\tau_5t' + \tau_5^2t'^2$ and $h(w) = h(c_5) + \tau_5t'$, where $\tau_1\tau_5 = x^{(110, 46)}$ and $\tau_5^2 = x^{(138, 58)}$. This gives the three formulas of part 6. In part 7, $\nu(g(c_3)) = 2s_2 = 4\sqrt2 - 4$ and $\nu(\tau_1\tau_3) = 10 - 6\sqrt2$.

### Test 2: a step of algebraic type over a base with M

Data. Keep $p = 2$, $k$, $H$, $K_0$, $\tau_n$, $s_n$, $w$ and $c_N$ of Test 1. Put
$$\vartheta = u_1^{-2}w, \qquad t_1 = \vartheta^2 + \vartheta, \qquad E = K_0(t_1), \qquad g = X^2 + X + t_1 \in E[X].$$
The field $K_0(\vartheta) = K_0(w)$ is countable, because $k$ is countable. So the algebraic closure of $K_0(\vartheta)$ in $H$ is countable. The field $H$ contains $k((u_1))$, which is uncountable. Choose $z \in H$ transcendental over $K_0(\vartheta)$, and multiply it by a power of $u_1$ so that $\nu(z) > 0$. Put
$$t_2 = \vartheta + z, \qquad c'_N = u_1^{-2}c_N \in K_0 \subseteq E.$$

**Proposition 3.58.12 (Test 2).** In this situation:

1. $\vartheta$ is a limit of the pCs $(c'_N)$ in $K_0$, with $\nu(\vartheta - c'_N) = s_{N+1} - 2$, and this pCs is of transcendental type over $K_0$. The element $t_1$ is a limit of the pCs $(c_N'^2 + c'_N)$ in $K_0$ of transcendental type. M($E$) holds.
2. $t_2$ is transcendental over $E$, $E(t_2)|E$ is immediate, and $t_2$ is a limit of the pCs $(c'_N)$ in $E$, with $\nu(t_2 - c'_N) = s_{N+1} - 2 \in [s_2 - 2, -1) \approx [-1.1716, -1)$.
3. $\nu(\vartheta - c) < -1$ for every $c \in E$, $\vartheta \notin E^h$, and $\nu(\vartheta - b) < -1$ for every $b \in E^h \subseteq H$. The extension $E^h(\vartheta)|E^h$ is immediate of degree 2, with defect 2.
4. For every $c \in E$: $\nu(g(c)) = 2\nu(t_2 - c) < -2 < 0 < \nu(z) = \nu(g(t_2))$. Along $(c'_N)$ the values $\nu(g(c'_N)) = 2s_{N+1} - 4$ are $-2.3431$, $-2.1421$, $-2.0589$, $-2.0244$ for $N = 1, 2, 3, 4$, strictly increasing. So $(c'_N)$ is of algebraic type over $E$, the approximation type of $t_2$ over $E$ is algebraic, and no pCs in $E$ of transcendental type has the limit $t_2$. The hypothesis of Theorem 3.58.7 fails, although $E(t_2)|E$ is immediate, $t_2$ is transcendental and M($E$) holds.
5. Over $K_0$ the same $t_2$ is a limit of the pCs $(c'_N)$ in $K_0$ of transcendental type. So M($K_0(t_2)$) holds.

Status: a result of this project, with cited input (Proposition 3.23.20; Proposition 3.58.9, with its cited input; Theorem 3.58.7). The numbers of part 4 are a direct computation. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) $\nu(\vartheta - c'_N) = -2 + \nu(w - c_N) = s_{N+1} - 2$, and $\nu(c'_M - c'_N) = s_{N+1} - 2$ for $M > N$. For $F \in K_0[X]$ put $\tilde F(X) = F(u_1^{-2}X) \in K_0[X]$. Then $F(c'_N) = \tilde F(c_N)$, and its value is eventually constant by Proposition 3.58.9, part 2. So $(c'_N)$ is of transcendental type over $K_0$. Put $\varphi = X^2 + X$ and $d_N = \varphi(c'_N)$. In characteristic 2, $\varphi(a) - \varphi(b) = (a - b)^2 + (a - b)$. So $t_1 - d_N = (\vartheta - c'_N)^2 + (\vartheta - c'_N)$ and $d_M - d_N = (c'_M - c'_N)^2 + (c'_M - c'_N)$ for $M > N$. Both have the value $2(s_{N+1} - 2)$, because $s_{N+1} - 2 < 0$. So $(d_N)$ is a pCs with the limit $t_1$. For $F \in K_0[X]$ we have $F(d_N) = (F \circ \varphi)(c'_N)$ with $F \circ \varphi \in K_0[X]$, so its value is eventually constant. M($K_0$) holds (proof of Proposition 3.58.9, part 4). Theorem 3.58.7 for $K_0 \subseteq K_0(t_1) \subseteq H$ gives M($E$). A second proof: $E$ is in Setting RF with $y = t_1$, and Theorem 3.47.2, part 3, applies.

(2) $\vartheta$ is transcendental over $K_0$ by Proposition 3.58.9, part 3. So $t_1$ is transcendental over $K_0$, and $E(\vartheta) = K_0(\vartheta)$, because $t_1 \in K_0(\vartheta)$. If $t_2$ were algebraic over $E$, then $z = t_2 - \vartheta$ would be algebraic over $E(\vartheta) = K_0(\vartheta)$. So $t_2$ is transcendental over $E$. The field $E(t_2)$ lies in $H$, so it is immediate over $K_0$ and over $E$. Since $\nu(z) > 0 > s_{N+1} - 2 = \nu(\vartheta - c'_N)$, we get $\nu(t_2 - c'_N) = s_{N+1} - 2$. These values increase from $s_2 - 2$ to the limit $-1$.

(3) Apply Proposition 3.23.20 with the base $K_0$, the element $\vartheta$ and $\varphi = X^2 - X = X^2 + X$. Its hypotheses hold: $K_0$ has rank one and characteristic 2; $\vartheta$ lies in the immediate extension $H$; $\vartheta$ is transcendental over $K_0$; and $(c'_N)$ is a cofinal pCs in $K_0$ of transcendental type by part 1, since $\nu(\vartheta - K_0) = -2 + \nu(w - K_0)$ has the supremum $\delta = -1$ by Proposition 3.58.9, part 1. Since $\delta \le 0$, Proposition 3.23.20 and its proof give $\nu(\vartheta - c) < -1$ for each $c \in K_0(\varphi(\vartheta)) = E$, and $\vartheta \notin E^h$. The henselization $E^h$ lies in the henselian field $H$. By Lemma 3.58.5, part 1, with $L = H$, we get $\nu(\vartheta - E^h) = \nu(\vartheta - E) \subseteq (-\infty, -1)$. The element $\vartheta$ is a root of $X^2 + X - t_1 \in E^h[X]$ and is not in $E^h$, so $[E^h(\vartheta) : E^h] = 2$. The extension lies in $H$, so it is immediate, and the defect is 2. By Proposition 3.23.20 it is a dependent Artin-Schreier extension, because $\delta < 0$. A second route to $\vartheta \notin E^h$ is [KV, Corollary 10.8] for $K = K_0$, $x = \vartheta$ and $y = t_1$, with $h_{K_0}(\vartheta : X^2 + X) = 2$.

(4) Let $c \in E$. By part 3, $\nu(\vartheta - c) < -1 < 0 < \nu(z)$, so $\nu(t_2 - c) = \nu(\vartheta - c)$. In characteristic 2, $g(c) = c^2 + c + \vartheta^2 + \vartheta = (c + \vartheta)^2 + (c + \vartheta)$, and its value is $2\nu(\vartheta - c)$, because $\nu(\vartheta - c) < 0$. Next, $g(t_2) = (\vartheta + z)^2 + (\vartheta + z) + \vartheta^2 + \vartheta = z^2 + z$, with the value $\nu(z)$, because $\nu(z) > 0$. The numbers: a direct computation gives $2(s_{N+1} - 2) = -2\lambda^{N+1} - 2$, which is $-2.3431$, $-2.1421$, $-2.0589$, $-2.0244$ for $N = 1, 2, 3, 4$. The set $\nu(t_2 - E) = \nu(\vartheta - E)$ has no largest element: $E(t_2)|E$ is immediate with residue field $k \subseteq E$, and the argument of Remark 3.58.10, (i) gives (ii), applies. So on each ball of $\nu(t_2 - E)$ the value $\nu(g(c)) = 2\nu(t_2 - c)$ takes at least two values. The approximation type does not fix the value of $g$. By Lemma 3.58.4, part 1, no pCs in $E$ of transcendental type has the limit $t_2$. In particular $(c'_N)$ is of algebraic type over $E$.

(5) By part 2, $\nu(t_2 - c'_N) = s_{N+1} - 2$, so $t_2$ is a limit of $(c'_N)$, which is of transcendental type over $K_0$ by part 1. M($K_0$) holds, so Theorem 3.58.7 gives M($K_0(t_2)$). $\square$

The line where the proof stops. Take any center $c \in E$, any $\mu \in E^\times$, and $t' = (t_2 - c)/\mu$ with $\nu(t') > 0$, as Step 2 of Theorem 3.58.7 needs. Let $\gamma = \nu(t_2 - c) < 0$. Then $\nu(\mu) = \gamma - \nu(t') < \gamma$. The Hasse derivatives of $g$ are $g^{[1]} = 2X + 1 = 1$ and $g^{[2]} = 1$. So
$$g(t_2) = g(c) + \mu\, t' + \mu^2\, t'^2, \qquad \nu(g(c)) = 2\gamma, \qquad \nu(\mu^2) = 2\nu(\mu).$$
Since $\nu(\mu) < \gamma < 0$, we have $2\nu(\mu) < \nu(\mu)$ and $2\nu(\mu) < 2\gamma$. So the coefficient $\mu^2$ of $t'^2$ has the least value, smaller than the value $\nu(\mu)$ of the coefficient of $t'$ and than $\nu(g(c))$. The conclusion of Lemma 3.58.6, part 3, fails for $g$ in both of its parts. First, $\nu(g(c)) = 2\gamma \ne \nu(z) = \nu(g(t_2))$ for every $c \in E$. Second, the coefficient of least value is the one of $t'^2$, not the constant term. The quotients $g(t_2)/g(c)$ and $g(t_2)/\mu^2$ have the values $\nu(z) - 2\gamma > 0$ and $\nu(z) - 2\nu(\mu) > 0$. A unit of a local ring dominated by $\nu$ has the value $0$. So in every state of $E(t_2)$, the element $g(t_2)$ is neither $g(c)$ times a unit nor $\mu^2$ times a unit. One can write $g(t_2) = \mu^2(t'^2 + \mu^{-1}t' + g(c)\mu^{-2})$, and the bracket has a positive value, but it lies in $R' = R_E[t']_{(\mathfrak{m}, t')}$ only if $\mu^{-1}$ and $g(c)\mu^{-2}$ lie in $R_E$. So Step 3 of Theorem 3.58.7 fails, and the line that fails is Lemma 3.58.3, part 3: $\nu(g(t_2)) > \nu(g(c))$ for every center $c \in E$.

What the next case needs. This is not solved here. Linear polynomials have fixed values: for $X - b$ with $b \in E$, each $c$ with $\nu(t_2 - c) > \nu(t_2 - b)$ has $\nu(c - b) = \nu(t_2 - b)$, and such $c$ exist because $\nu(t_2 - E)$ has no largest element. So $g$ is a polynomial of least degree whose value is not fixed, and the degree of the approximation type is $2 = p$. Over a henselian base this degree is always a power of $p$ [KV, Proposition 6.5]. For a general $G \in E[X]$ one has the $g$-adic expansion $G = \sum_j G_jg^j$ with $\deg G_j < 2$, and [KV, Lemma 5.4] controls $\nu(G(c))$ along the approximation type. The next case needs three things. (i) A value for $\nu(G(t_2))$ in terms of the $G_j$ and of the new value $\nu(g(t_2))$, which is not a limit of the values $\nu(g(c))$. (ii) A new parameter of the form $g(t_2)$ divided by a monomial, with positive value. It is a polynomial of degree $p$ in $t_2$ over $E$, so the relation between $t_2$ and the new parameter is the defect extension $E^h(\vartheta)|E^h$ of degree 2 of part 3. (iii) A statement of type M for the pair formed by $E$ and $g$. This is the defect case. The model of Test 2 is [KV, Example 5.6], an Artin-Schreier defect extension and an element $\vartheta + y$ with $\nu(y)$ above the distance. There the base is a perfect hull, which is not a function field. Test 2 replaces it by $K_0(t_1)$, a function field with M.

### The other order of the tower

The field $F = K_0(t_1, t_2)$ of Test 2 is reached from $K_0$ in two orders. Over $K_0(t_1)$ the element $t_2$ has algebraic type. The next proposition shows that, for a suitable $z$, the other order has only steps of transcendental type. So the obstruction of Test 2 is to the method, not to the property M.

**Proposition 3.58.13 (the other order).** In Test 2, choose $z \in u_1k[[u_1]] \subseteq H$ transcendental over $K_0(\vartheta)$. Put $\zeta = z^2 + z$ and $F = K_0(t_1, t_2) = E(t_2)$. Then:

1. Such a $z$ exists, $\nu(z) > 0$, and $z$ lies in the closure of $K_0$ in $H$. All statements of Proposition 3.58.12 hold for this $z$. In particular $t_2$ has algebraic type over $E$, and $E^h(\vartheta)|E^h$ is a defect extension of degree 2.
2. $t_1 = t_2^2 + t_2 + \zeta$, $F = K_0(t_2, \zeta)$, $F$ has transcendence degree 2 over $K_0$, and $t_1$ is transcendental over $K_0(t_2)$.
3. Let $\zeta_n \in k[u_1]$ be the truncation of $\zeta$ below degree $n$, and $d_n = t_2^2 + t_2 + \zeta_n \in K_0(t_2)$. Then $\nu(t_1 - d_n) = \nu(\zeta - \zeta_n) \to \infty$. A subsequence of $(d_n)$ is a pCs in $K_0(t_2)$ of transcendental type with the limit $t_1$.
4. M($K_0(t_2)$) and M($F$) hold, and the valuation of $F/k$ has local uniformization.

Status: a result of this project, with the same cited input as Proposition 3.58.12. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) The set $u_1k[[u_1]]$ is uncountable, and the algebraic closure of $K_0(\vartheta)$ in $H$ is countable. So $z$ exists. Its value is at least $1$. Its truncations are polynomials in $u_1$, so $z$ lies in the closure of $K_0$. The proof of Proposition 3.58.12 uses only $\nu(z) > 0$ and the transcendence of $z$ over $K_0(\vartheta)$.

(2) In characteristic 2, $t_2 + z = \vartheta + 2z = \vartheta$, so $t_1 = \vartheta^2 + \vartheta = (t_2 + z)^2 + (t_2 + z) = t_2^2 + t_2 + \zeta$. So $F = K_0(t_2, \zeta)$. The field $K_0(\vartheta, z)$ has transcendence degree 2 over $K_0$, because $\vartheta$ is transcendental over $K_0$ and $z$ is transcendental over $K_0(\vartheta)$. It contains $F$. Conversely $z$ is a root of $X^2 + X - \zeta$ with $\zeta \in F$, and $\vartheta = t_2 + z$, so $K_0(\vartheta, z)$ is algebraic over $F$. So $F$ has transcendence degree 2 over $K_0$. Since $t_2$ is transcendental over $K_0$ and $F = K_0(t_2)(t_1)$, the element $t_1$ is transcendental over $K_0(t_2)$.

(3) $t_1 - d_n = \zeta - \zeta_n$, and $\zeta \in u_1k[[u_1]]$ has $\nu(\zeta - \zeta_n) \ge n$. Also $\zeta \ne \zeta_n$, because $\zeta$ is transcendental over $K_0$. So the values are finite and tend to $\infty$, and there is a subsequence along which they are strictly increasing. As in Remark 3.58.8, this subsequence is a pCs with the limit $t_1$. Let $G \in K_0(t_2)[X]$ be nonzero. Then $G(t_1) \ne 0$ by part 2. The Taylor formula at $t_1$ has coefficients that do not depend on $n$, so $\nu(G(d_n) - G(t_1)) \to \infty$, and $\nu(G(d_n)) = \nu(G(t_1))$ for large $n$. So the pCs is of transcendental type.

(4) M($K_0(t_2)$) holds by Proposition 3.58.12, part 5. The field $F \subseteq H$ is a valued function field over $k$ of rank one. Theorem 3.58.7 for $K_0(t_2) \subseteq F$ and $t = t_1$ gives M($F$). Proposition 3.45.10 for $s = 1$ gives the same, because $K_0(t_2)$ is dense in $F$ by part 3 and Remark 3.58.8. Lemma 3.45.6 gives local uniformization. $\square$

So for this $z$ the step $E \subseteq E(t_2)$ has algebraic type, the defect extension $E^h(\vartheta)|E^h$ is present, and yet M($E(t_2)$) holds. For $z$ outside the closure of $K_0$ in $H$ we know nothing: we do not know whether M($E(t_2)$) holds, and we do not know an order of the tower with only steps of transcendental type.

### Towers

**Corollary 3.58.14 (towers of transcendental type).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, let $E$ be a field with $k \subseteq E \subseteq F$ and M($E$), and let $t_1, t_2 \in F$. Assume that $t_1$ is a limit of a pCs in $E$ of transcendental type, and that $t_2$ is a limit of a pCs in $E(t_1)$ of transcendental type. Then:

1. M($E(t_1)$) and M($E(t_1, t_2)$) hold, and $E(t_1, t_2)|E$ is immediate and purely transcendental of transcendence degree 2.
2. Let $K = E(t_1, t_2)$, and let $F'$ be a valued function field over $k$ with $K \subseteq F' \subseteq K^h$ and the restriction of the valuation of $K^h$. Then M($F'$) holds, and the valuation of $F'$ has local uniformization: for each finite $Z \subseteq \mathcal{O}_{F'}$ there is an affine model $B'$ of $F'/k$ with $Z \subseteq B' \subseteq \mathcal{O}_{F'}$ such that $B'_{\mathfrak{m} \cap B'}$ is regular.
3. By Lemma 3.58.5, part 3, the hypothesis on $t_2$ can be checked over $E(t_1)^h$ instead of $E(t_1)$. It does not follow from the same condition over $E$. In Test 2, with $E = K_0$, both $t_1$ and $t_2$ are limits of pCs in $K_0$ of transcendental type, but $t_2$ has algebraic type over $K_0(t_1)$. This concerns the hypothesis only: for a suitable $z$ the conclusion M($K_0(t_1, t_2)$) still holds (Proposition 3.58.13).

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Theorem 3.58.7 twice, and Lemma 3.58.4, part 3, twice. Each $t_i$ is transcendental over the field before it, by Lemma 3.58.3, part 3. (2) $F'$ is finitely generated over $k$ and algebraic over $K$, so $F'|K$ is finite. Lemma 3.45.8 for $K$ and $F'$ gives M($F'$), and Lemma 3.45.6 gives local uniformization. (3) Proposition 3.58.12, parts 1, 4 and 5. $\square$

What Corollary 3.58.14 gives and what it does not give. It gives local uniformization of $F'$ when $F'$ is reached from a base with M by steps of transcendental type, each over the field already built, followed by one finite step inside the henselization. Such an $F'$ is separable over $K$. The corollary says nothing when a step has algebraic type, and Test 2 shows that this happens over a base with M, even when each new element is of transcendental type over the first base. If $E(t_1)^h$ is separably algebraically maximal, then each immediate transcendental $t_2$ has a transcendental approximation type over $E(t_1)^h$ ([KK09, Lemma 2.17]; Lemma 4.6 of F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, arXiv 1701.05508). By Lemma 3.58.5, part 2, and Lemma 3.58.4, part 2, it is then a limit of a pCs in $E(t_1)$ of transcendental type, and the corollary applies. We quote these two lemmas for this remark only. No proof of this section uses them, and we did not compare the second one with the journal text. So a step of algebraic type can occur only over a field whose henselization has a proper immediate separable algebraic extension. The converse is not proved. Proposition 3.58.13 shows that the obstruction is to the method, not to M.

### What this section does not prove

- It does not solve the step of algebraic type. For a base $E$ with M and an immediate transcendental $t$ whose approximation type over $E$ is algebraic, we do not know whether M($E(t)$) holds. Test 2 is an explicit instance over a base with M. For $z$ in the closure of $K_0$ the answer is yes by another order of the tower (Proposition 3.58.13). For $z$ outside the closure of $K_0$ nothing is known.
- It does not treat valuations of rank more than one.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. That problem is open.
- It gives no new case of local uniformization. Theorem 3.58.7 removes only the steps of transcendental type, and these steps are handled in another language in [KK09].
- No statement of this section is in Lean.

### Status

- Definitions 3.58.1 and 3.58.2 are standard ([Kap42], [KV, Section 5]).
- Lemma 3.58.3 is known ([Kap42]; [KV, Lemmas 5.1 and 5.2] for approximation types). Lemma 3.58.4 is known in substance ([Kap42], [KV, Theorem 6.1 and Corollary 6.2]). We give complete proofs.
- Lemma 3.58.5 is a result of this project. We did not search the literature for it, and we do not claim that it is new.
- Lemma 3.58.6 is a form of [KK09, Lemma 2.18]. Theorem 3.58.7 is the form, for the property M, of a known step: [KK09, Lemma 3.9] treats steps of transcendental type in another language. The proofs are new in this form, and they are not yet in a journal. The proof of Theorem 3.58.7 does not use [KK09, Lemma 3.9]. It uses Lemma 3.45.17, which states Steps 2 and 4 of the proof of Proposition 3.45.10 as a lemma.
- Remark 3.58.8 is elementary. Proposition 3.58.9, Remark 3.58.10, Propositions 3.58.12 and 3.58.13 and Corollary 3.58.14 are results of this project, with cited input Volume 5, Corollary 4.5.6 (through [Kap42] and [Kuh10, Theorem 1.1]), Proposition 3.23.20, and Theorems 3.46.15 and 3.47.2. The proofs are new, and they are not yet in a journal.
- Example 3.58.11 and the numbers of Propositions 3.58.9 and 3.58.12 are computed by hand. Part 7 of Proposition 3.58.9 holds under the proviso stated after its proof.
- A reading inside the project (research notes, full-reading-2-chapter3) checked Lemmas 3.58.3 to 3.58.6, Theorem 3.58.7, Remark 3.58.8, part 4 of Proposition 3.58.9 and Remark 3.58.10 line by line. It found no false step. It found that Remark 3.58.10 did not say where M($K_0$) comes from, and that Theorem 3.58.7 cited steps of another proof. These repairs are in this text.
- Chapter 10 writes Theorem 3.58.7 again as Theorem 10.1.1. A full reading of that chapter (research notes, full-reading-1-chapter10) found no mathematical gap. Its corrections are in Chapter 10. This section is not changed by them.
- The proofs were read inside the project only. An outside expert has not yet read them. No statement is in Lean, and the map has no nodes for the new statements yet.

### Notes and references

The method is the method of Knaf and Kuhlmann [KK09], with the lemma of Kaplansky in place of density. [KK09, Lemma 2.17] gives the transcendental approximation type for an immediate transcendental $K(z)|K$ when $K$ is separably algebraically maximal or $K(z)$ lies in the completion of $K$. [KK09, Lemma 2.18] gives, under this condition, a center $a$ and a scale $b$ with $\nu((z - a)/b) = 0$ such that the values $\nu(f^{[i]}(a)b^i)$ are pairwise distinct and $\nu(f(z))$ is their minimum, for finitely many $f$ at once. That normalization does not give a monomial in a state, because a state needs the new variable in the maximal ideal. Lemma 3.58.6 uses $\nu(t') > 0$ and puts the least value at the constant term. [KK09, Lemma 3.9] says that an immediate transcendental extension with the property (3) of Lemma 2.17 is strongly smoothly uniformizable over the valuation ring of the base. Theorem 3.58.7 is its form with the property M over a general base. We did not find the statement with M($E$) for a general base in [KK09]. This agrees with the remark after Theorem 3.45.12 for the dense case.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Used: the notions of pseudo Cauchy sequences and of their type, the lemma on the values of a polynomial (Lemma 3.58.3), and Theorem 2 (Lemma 3.58.4, part 3), and through Volume 5, Corollary 4.5.6, Theorem 3. We did not read [Kap42]. The numbers of its lemmas and theorems are those quoted in [KV].
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Lemmas 2.17, 2.18 and 3.9, in the numbering of the arXiv version, for the comparison and for the discussion after Corollary 3.58.14. No proof of this section uses them.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Sections 4 and 5 for the definitions, Lemmas 5.1, 5.2 and 5.4, Theorem 6.1, Corollary 6.2, Proposition 6.5, Example 5.6 and Corollary 10.8 for comparison and for the second route in Proposition 3.58.12, part 3, and the proof of Lemma 10.1 for the density of a field of rank one in its henselization. We used the numbering of version 1 of the arXiv text and did not check it against the journal.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697 to 5727, arXiv 1003.5678. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6 (the henselization of a monomial field is algebraically maximal), in Propositions 3.58.9 and 3.58.12 and in Remark 3.58.10.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the field of Hahn series and its henselian property, the henselization and its universal property, and the density of a field of rank one in its henselization.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Lemma 4.6 (a separably algebraically maximal base gives a transcendental approximation type), in the discussion after Corollary 3.58.14 only.
- F.-V. Kuhlmann, The defect, arXiv 1004.2135. Theorem 2.3 there (a field is defectless if and only if its henselization is) gives a second proof of Proposition 3.58.9, part 3, with Lemma 3.46.6, part 1. No proof of this section uses it.
