---
title: The purely inseparable step at the second level
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The purely inseparable step at the second level

This section stays a research report. Volume 9, Part 9, Sections 9.6 and 9.7 (The proof of Target T5) place it in the proof of T5-HR, the henselian rationality at the second level, and list the cases that stay open.

This section gives the sixtieth research result. Let $k$ be an algebraically closed field of characteristic $p > 0$, let $K_0 = k(x_1, \dots, x_m)$ carry a monomial valuation with real values, and let $H$ be the field of Hahn series over $k$ with the value group of $K_0$. Take $t_1, t_2 \in H$ such that $x, t_1, t_2$ are algebraically independent over $k$. The first level is the henselization $N_1$ of $k(x, t_1)$ inside $H$, and the second level is the henselization $N_2$ of $k(x, t_1, t_2)$. The step is a purely inseparable extension $F' = N_2(\theta)$ of degree $p$, with $\theta^p = a \in N_2$. The question is henselian rationality (HR): is $F'$ the henselization of $k(y)$ for some $m + 2$ elements $y$ of $F'$? A positive answer gives, in many cases, the property M and local uniformization for the function fields with the henselization $F'$. This question is the third of the three open statements at the end of Section 3.59. There the root of $X^p - b$ does not lie in the henselization, so the methods of that section do not apply, and the question was left for this section.

The section does not answer the question in general. It proves the answer for several classes of steps, it builds a class of immediate steps in which the known tools fail, and it reduces the first open case to one explicit membership question. The main results are these. If one of the two distances of the tower is infinite, then each dense step is HR (Proposition 3.60.17). Under a condition (T) of transcendental type, a step in "case (i)" is HR (Proposition 3.60.24), and no coordinate of the evident form exists in "case (ii)" (Proposition 3.60.28). Under a countability condition, immediate steps of case (ii) exist (Theorem 3.60.26), their closures are separable, and no step over them is dense (Proposition 3.60.29). Some of them are HR by another coordinate (Proposition 3.60.27, Example 3.60.38). For the algebraic type with the polynomial $X^p - b$, an exchange of generators reduces the question in one case to the cell with an infinite second distance (Proposition 3.60.32). The $p$-degree of the closure $\hat N_2$ is bounded by a field invariant, with equality in all cases that we can compute (Proposition 3.60.20). Section 9.32 later decides both halves of the first open case, Question 3.60.42: the element $B$ is not in $L$ (Theorem 9.32.12), and the step is HR with another coordinate (Theorem 9.32.13).

Why this step matters. An induction on the transcendence defect has to cross immediate steps. At the second level these steps are finite extensions of a henselian field of transcendence degree $m + 2$, and the purely inseparable steps of degree $p$ are the first ones that the separable methods of Sections 3.55 to 3.57 do not reach. The section does not prove local uniformization in characteristic $p$ in dimension 4 or more. That problem stays open.

### The idea

At the first level, Sections 3.54 and 3.55 describe the closure $\hat K_0$ by supports, and a Krasner argument kills the separable immediate steps over a dense base. At the second level the supports no longer describe the closure of $N_1$, and the step is purely inseparable, so Krasner's lemma does not act on it directly. Two tools replace them. The first is the criterion of Lemma 3.60.5: the step $N(\theta)$ is immediate, ramified or dense according to the even and odd parts of $\theta^p$ in $H = \bigoplus_e x^eH^p$. The second is the approximation type of $t_2$ over $N_1$. When it is transcendental, the lemma of Kaplansky and a result of Kuhlmann and Vlahu decide when $h(N_1(g(t_2))) = N_2$ for a polynomial $g$, and this gives coordinates in case (i) and forbids them in case (ii). When it is algebraic with the polynomial $X^p - b$, the root $\vartheta$ of $X^p - b$ has the same distances as $t_2$, and the exchange $s = t_2^p - b$ gives new generators.

### Setting and notation

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $m \ge 2$. We keep the Setting of Section 3.54: $x = (x_1, \dots, x_m)$, the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, $\Gamma = \bigoplus_i \mathbb{Z}\nu(x_i)$, $K_0 = k(x)$ with the monomial valuation, and $H = k((x^\Gamma))$. We write $x^\gamma$ for the monomial of exponent $\gamma \in \mathbb{Z}^m$, and we identify $\gamma$ with its value $\nu(x^\gamma) \in \Gamma$. Since $m \ge 2$, the group $\Gamma$ is dense in $\mathbb{R}$. The field $H$ is complete and henselian (Lemma 3.54.1). Let $\bar H$ be an algebraic closure of $H$, with the unique extension of $\nu$ (fact (b) of Section 3.45). The field $\bar H$ is henselian.

For a subfield $A \subseteq \bar H$ let $h(A) = h_{\bar H}(A)$. By Lemma 3.52.1 (1), it is the least henselian subfield of $\bar H$ that contains $A$. If $A \subseteq H$, then $h(A) = h_H(A)$. Indeed, $h_H(A)$ is a henselian subfield of $\bar H$ that contains $A$, so $h(A) \subseteq h_H(A) \subseteq H$. Then $h(A)$ is a henselian subfield of $H$ that contains $A$, so $h_H(A) \subseteq h(A)$.

For $y \in \bar H$ and a subfield $N$ let $\operatorname{dist}(y, N) = \sup_{c \in N}\nu(y - c)$. For $N \subseteq H$ let $\hat N$ be the closure of $N$ in $H$. It is a complete field of rank one, so it is henselian (fact (b) of Section 3.45). We say that $N$ is *dense* in $N(y)$ if $\operatorname{dist}(y, N) = \infty$. We use three simple facts.

- (H1) Let $A \subseteq \bar H$ be a field, and let $\beta \in \bar H$ be algebraic over $A$. Then $h(A)(\beta) = h(A(\beta))$. Indeed, $h(A)(\beta)$ is a finite extension of a henselian field, so it is henselian (fact (b)), and it contains $A(\beta)$. So it contains $h(A(\beta))$. Conversely $h(A(\beta))$ is henselian and contains $A$ and $\beta$.
- (H2) Let $N \subseteq H$ be a field, and let $\beta \in \bar H$ with $\operatorname{dist}(\beta, N) = \infty$. Then $\beta \in \hat N$. Indeed, take $c_n \in N$ with $\nu(\beta - c_n) \to \infty$. Then $(c_n)$ is a Cauchy sequence in the complete field $H$, with a limit $c \in \hat N$, and $\nu(\beta - c) \ge \min(\nu(\beta - c_n), \nu(c_n - c)) \to \infty$. So $\beta = c$.
- (F3) Each $y \in H$ has a unique decomposition $y = \sum_e x^ey_e$ over $e \in \{0, \dots, p - 1\}^m$ with $y_e \in H^p$. Indeed, $H^p$ is the set of the series with support in $p\Gamma$ (Lemma 3.54.1 (2)), and $x^ey_e$ collects the terms of $y$ with exponents in the coset $e + p\Gamma$. The values of the nonzero terms $x^ey_e$ lie in distinct cosets of $p\Gamma$. So $\nu(\sum_ex^ey_e) = \min_e\nu(x^ey_e)$, and the monomials $x^e$ are linearly independent over $H^p$.

We write $y = y_{ev} + y_{od}$, where $y_{ev} = y_0$ has support in $p\Gamma$ and $y_{od} = \sum_{e \ne 0}x^ey_e$ has support in $\Gamma \setminus p\Gamma$. If $y_{od} \ne 0$, then $\nu(y_{od})$ is the least point of its support, so $\nu(y_{od}) \notin p\Gamma$.

*Setting H.* Let $t_1, t_2 \in H$, let $t_1$ be transcendental over $K_0$, and let $t_2$ be transcendental over $k(x, t_1)$. Put
$$N_1 = h(k(x, t_1)), \quad N_2 = h(k(x, t_1, t_2)), \quad M_2 = h(k(x, t_1, t_2^p)), \quad \lambda_1 = \operatorname{dist}(t_1, K_0), \quad \lambda_2 = \operatorname{dist}(t_2, k(x, t_1)).$$
Every subfield of $H$ that contains $K_0$ has the value group $\Gamma$ and the residue field $k$. So all extensions inside $H$ of fields that contain $K_0$ are immediate. A field of rank one is dense in its henselization ((M2) of Section 3.55), so $\lambda_2 = \operatorname{dist}(t_2, N_1)$ and $\lambda_1 = \operatorname{dist}(t_1, h(K_0))$. By Lemma 3.54.10 (2), $\lambda_1 = \operatorname{acc}(t_1)$, and $\lambda_1 = \infty$ if and only if $t_1 \in \hat K_0$. A pair $(t'_1, t'_2)$ of elements of $N_2$ is a pair of *generators* of $N_2$ if $x, t'_1, t'_2$ are algebraically independent and $N_2 = h(k(x, t'_1, t'_2))$. Then Setting H holds for $(t'_1, t'_2)$, with the same $N_2$.

*The step.* Let $a \in N_2 \setminus N_2^p$, let $\theta \in \bar H$ with $\theta^p = a$, and let $F' = N_2(\theta)$. Then $[F' : N_2] = p$, because $X^p - a = (X - \theta)^p$ and $\theta \notin N_2$.

### Quoted results

The proofs of this section use the handbook statements that they name, and these published results.

- MacLane's criterion [Mat, Section 26]. Let $L/K$ be an extension of fields of characteristic $p$. Then $L/K$ is separable if and only if each $p$-independent family of $K$ stays $p$-independent in $L$, if and only if $L$ and $K^{1/p}$ are linearly disjoint over $K$. We use it only to match Definition 3.60.1 with the usual notion of a separable extension. No proof uses it. We did not check it in the source, and we did not check the theorem number.
- Krasner's lemma, in the form of fact (c) of Section 3.45. It is Volume 5, Lemma 4.10.1, and the handbook proves it there.
- Kaplansky's lemma on the values of a polynomial along a pseudo Cauchy sequence of transcendental type, and his Theorem 2 [Kap42]. They are Lemma 3.58.3 and Lemma 3.58.4, and Section 3.58 proves them. We did not read [Kap42].
- [KV, Lemma 4.1], in our words: if $K(x)/K$ is immediate and $x \notin K$, then the set $\nu(x - K)$ has no largest element. We give the short proof in our setting (Lemma 3.60.7, part 0).
- [KV, Theorem 6.4]: "For every immediate algebraic approximation type A over (K, v) of degree d with associated minimal polynomial f(X) and y a root of f, there exists an extension of v from K to K(y) such that (K(y)|K, v) is an immediate extension and appr(y, K) = A". We use it only for comparison: Lemma 3.60.31 (2) gives the case that we need with a direct proof.
- [KV, Corollary 10.8]. Assume (10.1): "(K, v) a valued field of rank 1", "(K(x)|K, v) an immediate extension such that x ∉ K^c", "appr(x, K) is transcendental", "y ∈ K(x)^h transcendental over K". Here $K^c$ is the completion of $K$. Then $K(x)^h = K(y)^h$ if and only if $h_K(x : y) = 1$. For $y = f(x)$ with $f \in K[X]$, the number $h_K(x : y) = h_K(x : f)$ is the index $h$ of Lemma 3.58.3 (2) for $f$ along a pseudo Cauchy sequence in $K$ of transcendental type with the limit $x$ and values cofinal in $\nu(x - K)$. [KV, Section 5] also says: "an associated minimal polynomial f for A is always irreducible over K". We checked the wording of these statements against version 1 of the arXiv text. We did not check their proofs.

### Definitions

**Definition 3.60.1 (the notions of this section).** Let $E$ be a field of characteristic $p$.

1. Elements $y_1, \dots, y_r$ of $E$ are *$p$-independent* if $[E^p(y_1, \dots, y_r) : E^p] = p^r$, that is, if the $p^r$ monomials $y^e$ with $0 \le e_i < p$ are linearly independent over $E^p$. They form a *$p$-basis* if also $E = E^p(y)$. If $[E : E^p]$ is finite, then $\operatorname{pdeg}(E) = \log_p[E : E^p]$.
2. Let $N \subseteq H$ be a field. The extension $\hat N/N$ is *separable* if $\hat N$ and $N^{1/p}$ are linearly disjoint over $N$ inside $\bar H$: each family of $N^{1/p}$ that is linearly independent over $N$ stays linearly independent over $\hat N$.
3. In Setting H, the step $F'$ is *dense* if $\operatorname{dist}(\theta, N_2) = \infty$, and *descended* if $F' = N_2(b^{1/p})$ for some $b \in N_1 \setminus N_1^p$. It is *HR* if $F' = h(k(y))$ for some $y \in F'^{m+2}$. It has an *evident coordinate* if $F' = h(k(z, V))$ for some $V \in F'$ and some $m + 1$ elements $z$ of $N_2$ such that $N_2 = h(k(z, V^p))$ is visible from the data.
4. Let $N' \subseteq H$ be a field with $K_0 \subseteq N'$, and let $t \in H$. The pair $(t, N')$ satisfies *condition (C)* if $\lambda = \operatorname{dist}(t, N') < \infty$ and $\nu(t - z) < \lambda$ for each $z \in \bar H$ that is algebraic over $N'$. Condition *(T)* is condition (C) for $(t_2, N_1)$.
5. Condition *(S)* is $N_1 \cap H^p \ne N_1^p$. Condition *(K)* is that $k$ is countable.
6. Let $\lambda_2 < \infty$, and let $a = A + Ct_2 + Bt_2^p$ with $A, B, C \in N_1$ and $C \ne 0$. Then $a$ is in *case (i)* if some $B_0 \in N_1$ with $B' = B - B_0^p$ satisfies $B' = 0$ or $\nu(C) + \lambda_2 < \nu(B') + p\lambda_2$. Otherwise $a$ is in *case (ii)*. Let $\beta \in \bar H$ with $\beta^p = B$ and $\delta = \operatorname{dist}(\beta, N_1)$. Then $a$ is in *strict case (ii)* if $\beta \notin N_1$ and $p\delta + (p - 1)\lambda_2 < \nu(C)$.
7. In Setting H let $\operatorname{Inv}(N_2)$ be the least transcendence degree over $k$ of a field $E$ with $K_0 \subseteq E \subseteq N_2$ and $N_2 \subseteq \hat E$.

Status: standard definitions in parts 1 and 2 (by MacLane's criterion, part 2 agrees with the usual notion). Parts 3 to 7 are definitions of this project.

This statement is not in Lean.

The field $E = k(x, t_1, t_2)$ shows that $m \le \operatorname{Inv}(N_2) \le m + 2$. The word "evident" in part 3 is not a mathematical condition. We use it only in the discussion of the cells (Remark 3.60.18).

### $p$-bases and closures

**Lemma 3.60.2 (Frobenius and closures).** Let $A \subseteq H$ be a field.

1. $h(A)^p = h(A^p)$.
2. $H^p$ is closed in $H$, and the closure of $A^p$ is $(\hat A)^p$.
3. Let $W \subseteq H$ be a closed subfield, and let $v_1, \dots, v_n \in H$. Then the $W$-span of $v_1, \dots, v_n$ is closed in $H$.
4. Let $N \subseteq H$ be a field with $N = N^p[y_1, \dots, y_r]$. Then $\hat N = \hat N^p[y_1, \dots, y_r]$, and $\operatorname{pdeg}(\hat N) \le r$.

Status: elementary.

This statement is not in Lean.

*Proof.* (1) The map $\varphi(c) = c^p$ is an automorphism of $\bar H$, because $\bar H$ is perfect, and $\nu(\varphi(c)) = p\nu(c)$. So $\varphi$ maps henselian subfields to henselian subfields, and so does $\varphi^{-1}$. The field $\varphi(h(A))$ is henselian and contains $A^p$, so it contains $h(A^p)$. The field $\varphi^{-1}(h(A^p))$ is henselian and contains $A$, so it contains $h(A)$. (2) Let $c_n \in H$ with $c_n^p \to y$. Then $\nu(c_n - c_l) = \nu(c_n^p - c_l^p)/p$, so $(c_n)$ is a Cauchy sequence with a limit $c$, and $c^p = y$. So $H^p$ is closed, and $\varphi$ is a homeomorphism of $H$ onto $H^p$. It maps $\hat A$ onto the closure of $A^p$. (3) Induction on $n$. Let $W'$ be the span of $v_1, \dots, v_{n-1}$. It is closed. If $v_n \in W'$ there is nothing to prove. Otherwise $\delta' = \operatorname{dist}(v_n, W') < \infty$, because $W'$ is closed. For $w \in W'$ and $d \in W$ with $d \ne 0$ we get $\nu(w + dv_n) = \nu(d) + \nu(v_n + w/d) \le \nu(d) + \delta'$. Let $y_l = w_l + d_lv_n$ be a Cauchy sequence in the span. Then $\nu(d_l - d_j) \ge \nu(y_l - y_j) - \delta'$, so $(d_l)$ converges to some $d \in W$. Then $w_l = y_l - d_lv_n$ converges in $W'$, and the limit of $(y_l)$ lies in the span. (4) By (2), $\hat N^p$ is the closure of $N^p$, so it is a closed field. The ring $R = \hat N^p[y]$ is the $\hat N^p$-span of the $p^r$ monomials $y^e$ with $0 \le e_i < p$. It is a domain of finite dimension over a field, so it is a field. It is closed by (3), it contains $N^p[y] = N$, and it lies in $\hat N$. So $R = \hat N$, and $[\hat N : \hat N^p] \le p^r$. $\square$

**Lemma 3.60.3 ($p$-bases).** Let $E$ be a field of characteristic $p$.

0. Elements $y_1, \dots, y_r$ of $E$ are $p$-independent if and only if $y_i \notin E^p(y_1, \dots, y_{i-1})$ for each $i$.
1. If $[K : K^p]$ is finite and $L/K$ is finite, then $[L : L^p] = [K : K^p]$.
2. Let $E \supseteq k$ have finite transcendence degree $d$ over $k$. Then each $p$-independent family of $E$ is algebraically independent over $k$, and $\operatorname{pdeg}(E) \le d$.
3. Let $y$ be a finite $p$-basis of $K$, and let $K'/K$ be separable algebraic. Then $y$ is a $p$-basis of $K'$.
4. Let $N \subseteq H$ be a field with a finite $p$-basis $y$. Then $\hat N/N$ is separable if and only if $y$ is $p$-independent in $\hat N$.
5. In part 4, if some $\theta \in \hat N \setminus N$ has $\theta^p \in N$, then $y$ is $p$-dependent in $\hat N$, and $\hat N/N$ is not separable.

Status: parts 0 to 3 are standard. Parts 4 and 5 are elementary. We give the proofs.

This statement is not in Lean.

*Proof.* (0) Each $y_i$ has degree $1$ or $p$ over $E^p(y_1, \dots, y_{i-1})$, because $y_i^p \in E^p$. Degrees multiply. (1) Count $[L : K^p]$ in two ways: $[L : L^p][L^p : K^p] = [L : K][K : K^p]$. Frobenius maps $L$ onto $L^p$ and $K$ onto $K^p$, so $[L^p : K^p] = [L : K]$. (2) Let $y_1, \dots, y_r$ be $p$-independent in $E$. They are $p$-independent in $E' = k(y)$, because $E'^p \subseteq E^p$. If they were algebraically dependent, then $E'$ would have a transcendence degree $s < r$, and $[E' : E'^p] = p^s < p^r$ by Lemma 3.55.5 (1). So $r \le d$. A maximal $p$-independent family $y$ satisfies $E = E^p(y)$ by part 0, so it is a $p$-basis with at most $d$ elements. (3) Let $\alpha \in K'$. It is separable and purely inseparable over $K(\alpha^p)$, so $\alpha \in K(\alpha^p) \subseteq K'^p(K) = K'^p(K^p(y)) = K'^p(y)$. So $K' = K'^p(y)$. A linear relation over $K'^p$ among the monomials $y^e$ lies in some finite extension $L$ of $K$ inside $K'$. For $L$ the same argument gives $L = L^p(y)$, and $[L : L^p] = [K : K^p] = p^r$ by part 1. So the $p^r$ monomials are a basis of $L$ over $L^p$, and the relation is trivial. (4) The monomials $y^e$ form a basis of $N$ over $N^p$. Applying $\varphi^{-1}$, the monomials $y^{e/p}$ form a basis of $N^{1/p}$ over $N$. Linear disjointness holds if and only if this basis stays linearly independent over $\hat N$. Applying $\varphi$, this holds if and only if the $y^e$ are linearly independent over $\hat N^p$. (5) $\theta^p \notin N^p$, because $\theta \notin N$. Write $\theta^p = \sum_ec_e^py^e$ with $c_e \in N$. Some $c_e$ with $e \ne 0$ is not $0$. Then $(c_0^p - \theta^p)\cdot 1 + \sum_{e \ne 0}c_e^py^e = 0$ is a nontrivial linear relation over $\hat N^p$. $\square$

**Lemma 3.60.4 ($p$-bases at the two levels).** In Setting H:

1. Let $y = (y_1, \dots, y_n)$ in $H$ be algebraically independent over $k$. Then $y$ is a $p$-basis of $h(k(y))$, and $[h(k(y)) : h(k(y))^p] = p^n$.
2. $M_2 = N_2^p(x, t_1) = h(N_1(t_2^p))$, $t_2 \notin M_2$, and $N_2 = M_2(t_2) = \bigoplus_{l < p}t_2^lM_2$.
3. $(x, t_1)$ is a $p$-basis of $N_1$, and $(x, t_1, t_2)$ is a $p$-basis of $N_2$.

Status: elementary.

This statement is not in Lean.

*Proof.* (1) By Lemma 3.55.5 (1), $[k(y) : k(y)^p] = p^n$, and $k(y) = k(y)^p(y)$. So $y$ is a $p$-basis of $k(y)$. The extension $h(k(y))/k(y)$ is separable algebraic (fact (a) of Section 3.45). Lemma 3.60.3 (3) gives the claim. (2) Let $E' = k(x, t_1, t_2^p)$. By (H1), $h(E')(t_2) = h(E'(t_2)) = N_2$. The element $t_2$ is purely inseparable of degree $p$ over $E'$, and $h(E')/E'$ is separable. So $t_2 \notin h(E')$, and $[N_2 : h(E')] = p$. By Lemma 3.60.2 (1), $N_2^p = h(k(x^p, t_1^p, t_2^p)) \subseteq h(E')$, so $N_2^p(x, t_1) \subseteq h(E')$. By (1), $[N_2 : N_2^p(x, t_1)] = p$. So $N_2^p(x, t_1) = h(E') = M_2$. The field $h(N_1(t_2^p))$ contains $E'$, and $h(E')$ is henselian and contains $N_1(t_2^p)$, so they are equal. (3) is (1). $\square$

### The criterion for an immediate step

**Lemma 3.60.5 (the criterion).** Let $N \subseteq H$ be a field with $K_0 \subseteq N$, let $y \in N \setminus N^p$, let $\theta \in \bar H$ with $\theta^p = y$, write $y = y_{ev} + y_{od}$, and put $w = y_{ev}^{1/p} \in H$.

1. For $c \in N$ we have $\nu(\theta - c) = \min(\nu(w - c), \nu(y_{od})/p)$, and the two numbers are never equal.
2. The extension $N(\theta)/N$ has the residue degree $1$ and a ramification index $e \in \{1, p\}$. We have $e = p$ if and only if $\nu(\theta - c) \notin \Gamma$ for some $c \in N$, if and only if $p\nu(w - c) > \nu(y_{od})$ for some $c \in N$.
3. $N(\theta)/N$ is immediate if and only if $p\operatorname{dist}(w, N) \le \nu(y_{od})$. Each $y \in (N \cap H^p) \setminus N^p$ gives an immediate step.
4. $N$ is dense in $N(\theta)$ if and only if $y_{od} = 0$ and $w \in \hat N$.

Status: a result of this project. It is the form, over a general base inside $H$, of a standard computation. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) $(\theta - c)^p = (w - c)^p + y_{od}$. The value of $(w - c)^p$ lies in $p\Gamma \cup \{\infty\}$, and $\nu(y_{od}) \notin p\Gamma$ or $y_{od} = 0$. If $y_{od} \ne 0$, the two values differ. If $y_{od} = 0$, then $\theta = w \notin N$, so $\nu(w - c) < \infty = \nu(y_{od})/p$. The strict triangle inequality gives the claim. (2) The residue field is $k$, which is algebraically closed, so the residue degree is $1$. The value group $\Gamma'$ of $N(\theta)$ satisfies $p\Gamma' \subseteq \Gamma$, because $N(\theta)^p \subseteq N$, and $[\Gamma' : \Gamma] \le [N(\theta) : N] = p$. So $e \in \{1, p\}$. If some $\nu(\theta - c) \notin \Gamma$, then $e = p$. Conversely let $e = p$, and let $b \in N(\theta)$ with $\nu(b) \notin \Gamma$. Then $1, b, \dots, b^{p-1}$ have values in distinct cosets of $\Gamma$, so they form a basis of $N(\theta)$ over $N$, and $\nu(\sum_jc_jb^j) = \min_j\nu(c_jb^j)$. Write $\theta = \sum_jc_jb^j$. Some $c_j$ with $j \ge 1$ is not $0$, so $\nu(\theta - c_0) \notin \Gamma$. By (1), $\nu(w - c_0) \in \Gamma$, so the minimum is $\nu(y_{od})/p$, and $p\nu(w - c_0) > \nu(y_{od})$. The last equivalence is (1). (3) By (2), the step is immediate if and only if $p\nu(w - c) < \nu(y_{od})$ for all $c \in N$. This holds if $p\operatorname{dist}(w, N) < \nu(y_{od})$. It also holds if $p\operatorname{dist}(w, N) = \nu(y_{od}) < \infty$, because $\nu(y_{od})/p \notin \Gamma$ is not a value $\nu(w - c)$. It fails if $p\operatorname{dist}(w, N) > \nu(y_{od})$. For $y \in H^p$ we have $y_{od} = 0$. (4) By (1), $\operatorname{dist}(\theta, N) = \min(\operatorname{dist}(w, N), \nu(y_{od})/p)$. If this is $\infty$, then $y_{od} = 0$, and $w \in \hat N$ by (H2). $\square$

**Lemma 3.60.6 (the step and the first level).** In Setting H:

1. $N_1 \cap N_2^p = N_1^p$.
2. Let $b \in N_1 \setminus N_1^p$. Then $b \notin N_2^p$. If $N_2(b^{1/p})/N_2$ is immediate, then $N_1(b^{1/p})/N_1$ is immediate.
3. If $N_1(b^{1/p}) = h(k(y'))$ with $y' \in N_1(b^{1/p})^{m+1}$, then $N_2(b^{1/p}) = h(k(y', t_2))$.
4. Let $z$ be $m + 1$ elements of $N_2$, and let $V \in F'$. Then $F' = h(k(z, V))$ if and only if $V \notin N_2$ and $N_2 = h(k(z, V^p))$.

Status: a result of this project. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Write $f \in N_1$ as $\sum_{e,j}c_{e,j}^px^et_1^j$ with $c_{e,j} \in N_1$ (Lemma 3.60.4 (3)). The monomials $x^et_1^j$ are part of the monomial basis of $N_2$ over $N_2^p$. If $f \in N_2^p$, the uniqueness of the coordinates gives $c_{e,j} = 0$ for $(e, j) \ne 0$, so $f = c_{0,0}^p \in N_1^p$. (2) The first claim is (1). The field $N_1(b^{1/p})$ lies in $N_2(b^{1/p})$, so it has the value group $\Gamma$ and the residue field $k$. (3) By (H1), $N_2(b^{1/p}) = h(k(x, t_1, t_2, b^{1/p}))$. The field $k(x, t_1, b^{1/p})$ lies in $h(k(y'))$, so $k(x, t_1, t_2, b^{1/p}) \subseteq h(k(y', t_2))$. Conversely $y'$ and $t_2$ lie in the henselian field $N_2(b^{1/p})$. (4) $F'^p = N_2^p(a) \subseteq N_2$, so $V^p \in N_2$. Let $F' = h(k(z, V))$. Then $V \notin N_2$, since otherwise $F' \subseteq N_2$. By (H1), $F' = h(k(z, V^p))(V)$, so $[F' : h(k(z, V^p))] \le p$. Since $h(k(z, V^p)) \subseteq N_2$ and $[F' : N_2] = p$, we get $N_2 = h(k(z, V^p))$. Conversely, $h(k(z, V)) = N_2(V)$ by (H1). It has degree $p$ over $N_2$ and lies in $F'$, so it is $F'$. $\square$

### Condition (C) and the transcendental type

**Lemma 3.60.7 (condition (C)).** Let $N' \subseteq H$ be a field with $K_0 \subseteq N'$, let $t \in H$, and let $\lambda = \operatorname{dist}(t, N')$.

0. If $t \notin N'$, then $\nu(t - N')$ has no largest element.
1. Assume (C) for $(t, N')$. Then $\lambda$ is not attained, there are $c_n \in N'$ such that $\gamma_n = \nu(t - c_n)$ increases strictly to $\lambda$, and $t$ is transcendental over $N'$.
2. Assume (C) for $(t, N')$. Let $L \subseteq \bar H$ be a field that is algebraic over $N'$, and let $(c_n)$ be a sequence in $L$ such that $\gamma_n = \nu(t - c_n)$ increases strictly to $\lambda$. Then for each nonzero $f \in L[X]$ we have $\nu(f(c_n)) = \nu(f(t))$ for all large $n$. So $(c_n)$ is a pCs in $L$ of transcendental type with the limit $t$.
3. Let $N'$ be henselian. Then (C) holds for $(t, N')$ if and only if $\lambda < \infty$ and the approximation type of $t$ over $N'$ is transcendental (Definition 3.58.2).
4. Let $t \in H \setminus \hat K_0$. Then (C) holds for $(t, K_0)$ and for $(t, h(K_0))$, with $\lambda = \operatorname{acc}(t)$.

Status: part 0 is [KV, Lemma 4.1] in our setting. The rest is a result of this project, with cited input Lemmas 3.58.3, 3.58.4 and 3.53.2. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (0) Let $c \in N'$ and $\gamma = \nu(t - c)$. Then $\gamma \in \Gamma$, so there is a monomial $d \in K_0$ with $\nu(d) = \gamma$. The element $(t - c)/d$ has the value $0$, and its residue is some $\kappa \in k^\times$. Then $\nu(t - (c + \kappa d)) > \gamma$, and $c + \kappa d \in N'$. (1) Each $c \in N'$ is algebraic over $N'$, so $\nu(t - c) < \lambda$. Choose $c_n$ with $\nu(t - c_n)$ strictly increasing to $\lambda$. If $t$ were algebraic over $N'$, then $z = t$ would give $\nu(t - z) = \infty \ge \lambda$. (2) Write $f = \alpha\prod_i(X - z_i)$ over $\bar H$. Each $z_i$ is algebraic over $N'$, so $\nu(t - z_i) < \lambda$. For $n$ so large that $\gamma_n > \nu(t - z_i)$ for each $i$, we get $\nu(c_n - z_i) = \nu(t - z_i)$, so $\nu(f(c_n)) = \nu(f(t))$. Since $\nu(c_{n+1} - c_n) = \gamma_n$, the sequence is a pCs with the limit $t$, and its type is transcendental by Definition 3.58.1 (3). (3) Let (C) hold. By (1) and (2) with $L = N'$, the element $t$ is a limit of a pCs in $N'$ of transcendental type, so its approximation type is transcendental by Lemma 3.58.4 (1). Conversely, let $\lambda < \infty$ and let the type be transcendental. By Lemma 3.58.4 (2) there is a pCs $(c_\rho)$ in $N'$ of transcendental type with the limit $t$ and values $\gamma_\rho$ cofinal in $\nu(t - N')$. Each $\gamma_\rho$ is smaller than $\lambda$, because $\nu(t - N')$ has no largest element. Let $z \in \bar H$ be algebraic over $N'$ with $\nu(t - z) \ge \lambda$. Then $\nu(z - c_\rho) = \gamma_\rho$ for each $\rho$, so $z$ is a limit of $(c_\rho)$ in $N'(z)$. By Lemma 3.58.3 (3), $z$ is transcendental over $N'$, a contradiction. (4) By Lemma 3.54.10 (2), $\operatorname{dist}(t, K_0) = \operatorname{acc}(t) < \infty$. By (M2) of Section 3.55, $K_0$ is dense in $h(K_0)$, so the distance to $h(K_0)$ is the same. The field $E = k(x, t) \subseteq H$ is immediate over $K_0$, and Lemma 3.53.2 (1), applied with $N = h(E)$ and the algebraic closure of $N$ inside $\bar H$, gives $\nu(t - z) < \lambda$ for each $z \in \bar H$ algebraic over $K_0$. These are the $z$ algebraic over $h(K_0)$. $\square$

**Lemma 3.60.8 (the bound below the distance).** Let $N' \subseteq H$ be a field with $K_0 \subseteq N'$, and let $t \in H$ with (C) for $(t, N')$ and the distance $\lambda$. Then $\nu(t - c) < \lambda$ for each $c \in h(N'(t^p))$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* First let $c \in N'(t^p)$, and write $c = P(t^p)/Q(t^p)$ with $P, Q \in N'[T]$ and $Q(t^p) \ne 0$. Put $G(T) = TQ(T^p) - P(T^p)$. Then $G' = Q(T^p) \ne 0$, so $G \ne 0$, and $G(t) = Q(t^p)(t - c)$. The element $t$ is transcendental over $N'$ (Lemma 3.60.7 (1)), so $G(t) \ne 0$. Let $z_1, \dots, z_d$ be the roots of $G$ in $\bar H$, with multiplicities. They are algebraic over $N'$, so $\nu(t - z_i) < \lambda$. From $G'(t)/G(t) = \sum_i(t - z_i)^{-1}$ we get $\nu(G'(t)/G(t)) \ge -\max_i\nu(t - z_i)$. So $\nu(t - c) = \nu(G(t)/G'(t)) \le \max_i\nu(t - z_i) < \lambda$. Now let $c \in h(N'(t^p))$ with $\nu(t - c) \ge \lambda$. By (M2) of Section 3.55 there is $c' \in N'(t^p)$ with $\nu(c - c') > \lambda$. Then $\nu(t - c') \ge \lambda$, a contradiction. $\square$

**Lemma 3.60.9 (the first level).** Let $t \in H$ be transcendental over $K_0$, and let $N = h(k(x, t))$.

1. If $t \notin \hat K_0$, then $(x, t)$ is $p$-independent in $\hat N$, $\operatorname{pdeg}(\hat N) = m + 1$, and $\hat N/N$ is separable.
2. If $t \notin \hat K_0$, then no $\theta \in \hat N \setminus N$ has $\theta^p \in N$.
3. If $t \in \hat K_0$, then $\hat N = \hat K_0$, $\operatorname{pdeg}(\hat N) = m$, and $\hat N/N$ is not separable.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Let $M = h(k(x, t^p))$. By Lemma 3.60.2 (1), $N^p = h(k(x^p, t^p)) \subseteq M$, so the closure $\hat N^p$ of $N^p$ lies in $\hat M$, and $\hat N^p[x] \subseteq \hat M$. By Lemma 3.60.7 (4), (C) holds for $(t, h(K_0))$ with $\lambda = \operatorname{acc}(t) < \infty$. The field $h(h(K_0)(t^p))$ is $M$. By Lemma 3.60.8, $\nu(t - c) < \lambda$ for $c \in M$. So $t \notin \hat M$, and $t \notin \hat N^p(x)$. By (F3), the monomials $x^e$ are linearly independent over $H^p \supseteq \hat N^p$. Lemma 3.60.3 (0) shows that $(x, t)$ is $p$-independent in $\hat N$. By Lemma 3.60.4 (1) and Lemma 3.60.2 (4), $\operatorname{pdeg}(\hat N) \le m + 1$. So equality holds, and Lemma 3.60.3 (4) gives separability. (2) is (1) and Lemma 3.60.3 (5). (3) The field $\hat K_0$ is henselian and contains $k(x, t)$, so it contains $N$, and $\hat N = \hat K_0$. Lemma 3.60.2 (4) for $K_0 = K_0^p[x]$ gives $\operatorname{pdeg}(\hat K_0) \le m$, and (F3) gives equality. So $(x, t)$ is $p$-dependent in $\hat N$, and Lemma 3.60.3 (4) gives the last claim. $\square$

**Lemma 3.60.10 (distances of polynomial values).** Let $N' \subseteq H$ be henselian with $K_0 \subseteq N'$, and let $t \in H$ with (C) for $(t, N')$ and the distance $\lambda$.

1. Let $g \in N'[X]$ be nonconstant, and $\beta_j = \nu(g^{[j]}(t))$. Then $\operatorname{dist}(g(t), N') = \min\{\beta_j + j\lambda : j \ge 1, g^{[j]} \ne 0\}$, and the supremum is not attained.
2. For $r \ge 0$, (C) holds for $(t^{p^r}, N')$, with the distance $p^r\lambda$.

Status: a result of this project, with cited input Lemma 3.58.3. At the first level, part 1 is Lemma 3.53.3 (2). The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Take $(c_n)$ as in Lemma 3.60.7 (1). By Lemma 3.60.7 (2) it is a pCs in $N'$ of transcendental type with the limit $t$. By Lemma 3.58.3 (3) applied to $g^{[j]}$, the eventual value of $\nu(g^{[j]}(c_n))$ is $\beta_j$. The numbers $\beta_j + j\gamma_n$ for distinct $j$ are values of affine functions of $\gamma_n$ with distinct slopes, so for large $n$ their minimum is attained once. The Taylor formula then gives $\nu(g(t) - g(c_n)) = \min_{j \ge 1}(\beta_j + j\gamma_n)$, which tends to the minimum $\mu$ of the statement. So $\operatorname{dist}(g(t), N') \ge \mu$. Let $d \in N'$ and $G = g - d$. It has the same derivatives of positive order. By Lemma 3.58.3 (3) and (4), for large $n$, $\nu(G(t)) = \nu(G(c_n)) < \beta_j + j\gamma_n < \beta_j + j\lambda$ for each $j \ge 1$ with $g^{[j]} \ne 0$. So $\nu(g(t) - d) < \mu$. (2) For $c \in N'$ let $z = c^{1/p^r} \in \bar H$. It is algebraic over $N'$, so $\nu(t^{p^r} - c) = p^r\nu(t - z) < p^r\lambda$. The same holds for each $z'$ algebraic over $N'$ in place of $c$. The values $\nu(t^{p^r} - c_n^{p^r}) = p^r\gamma_n$ tend to $p^r\lambda$. $\square$

**Lemma 3.60.11 (values at the two levels).** Assume (T). Let $\vartheta \in \bar H$ be algebraic over $N_1$ with $\vartheta \notin N_2$. Then $\{\nu(\vartheta - c) : c \in N_2\} = \{\nu(\vartheta - c) : c \in N_1\}$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The inclusion $\supseteq$ is clear. Let $c \in N_2$ and $\gamma = \nu(\vartheta - c) < \infty$. By (M2) of Section 3.55 there is $c' \in N_1(t_2)$ with $\nu(c - c') > \gamma$, so $\nu(\vartheta - c') = \gamma$. Write $c' = P(t_2)/Q(t_2)$ with $P, Q \in N_1[X]$. Take $(c_n)$ in $N_1$ as in Lemma 3.60.7 (1) for $(t_2, N_1)$. Let $L = N_1(\vartheta)$ and $f = \vartheta Q - P \in L[X]$. Then $f(t_2) = Q(t_2)(\vartheta - c') \ne 0$. By Lemma 3.60.7 (2), for large $n$ we get $\nu(f(c_n)) = \nu(f(t_2))$ and $\nu(Q(c_n)) = \nu(Q(t_2))$. So $\nu(\vartheta - P(c_n)/Q(c_n)) = \gamma$, and $P(c_n)/Q(c_n) \in N_1$. $\square$

**Corollary 3.60.12 (descended steps under (T)).** Assume (T), let $b \in N_1 \setminus N_1^p$, and let $\vartheta = b^{1/p}$. Then $N_2(\vartheta)/N_2$ is immediate if and only if $N_1(\vartheta)/N_1$ is immediate, and $N_2$ is dense in $N_2(\vartheta)$ if and only if $N_1$ is dense in $N_1(\vartheta)$. If $\lambda_1 < \infty$, then neither is dense.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* By Lemma 3.60.6 (2), $\vartheta \notin N_2$. By Lemma 3.60.5 (2), ramification over $N$ means that some $\nu(\vartheta - c)$ with $c \in N$ lies outside $\Gamma$, and density means that these values are unbounded. Lemma 3.60.11 says that both conditions are the same for $N_1$ and $N_2$. Let $\lambda_1 < \infty$, and let $N_1$ be dense in $N_1(\vartheta)$. By (H2), $\vartheta \in \hat N_1$. But $\vartheta \notin N_1$ and $\vartheta^p \in N_1$, against Lemma 3.60.9 (2). $\square$

### Two examples

*Data for the examples.* Let $p = 2$, $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Let $(p_i, q_i)_{i \ge 1}$ be the positive solutions of $p_i^2 - 2q_i^2 = -1$, that is $(1, 1), (7, 5), (41, 29), (239, 169), \dots$, with $(p_{i+1}, q_{i+1}) = (3p_i + 4q_i, 2p_i + 3q_i)$. Each $p_i$ and each $q_i$ is odd. Put
$$\gamma_i = (1 + p_i, -q_i), \quad \eta_i = (p_i, -q_i), \quad \delta_i = \big(\tfrac{1 + p_i}{2}, -\tfrac{1 + q_i}{2}\big),$$
$$u = \sum_{i \ge 1}x^{\gamma_i}, \quad v = \sum_{i \ge 1}x^{\delta_i}, \quad \varepsilon = \sum_{n \ge 1}x_1^{n!}, \quad \varepsilon_2 = \sum_{n \ge 2}x_1^{n!/2}.$$
Since $(p_i - q_i\sqrt2)(p_i + q_i\sqrt2) = -1$, we get $\nu(x^{\gamma_i}) = 1 - 1/(p_i + q_i\sqrt2)$, with the values $2 - \sqrt2$, $8 - 5\sqrt2$, $42 - 29\sqrt2, \dots$, which increase strictly to $1$. Also $\nu(x^{\delta_i}) = (1 - \sqrt2)/2 - 1/(2(p_i + q_i\sqrt2))$, which increase strictly to $(1 - \sqrt2)/2$. In characteristic $2$ we have $u = x_2v^2$, because $2\delta_i + (0, 1) = \gamma_i$, and $\varepsilon = x_1 + \varepsilon_2^2$. By Definition 3.54.9 and Lemma 3.54.10 (1), $\operatorname{acc}(u) = 1$, $\operatorname{acc}(v) = (1 - \sqrt2)/2$, and $u, v \notin \hat K_0$. The supports of $\varepsilon$ and $\varepsilon_2$ are finite below each bound, so $\varepsilon, \varepsilon_2 \in \hat K_0$, with $\nu(\varepsilon) = \nu(\varepsilon_2) = 1$. A script with the standard library of Python checked the identities and the numbers of the examples of this section exactly, in $\mathbb{Q} + \mathbb{Q}\sqrt2$, for the first eight Pell pairs. The proofs do not depend on the script.

**Lemma 3.60.13 (transcendence in the examples).** With the data above:

1. $\varepsilon$ is transcendental over $k(x_1)$.
2. $x_2$ is transcendental over $k((x_1))$. So $x_1, x_2, \varepsilon$ are algebraically independent over $k$.
3. $x_1, x_2, u, \varepsilon$ are algebraically independent over $k$.

Status: a result of this project, with cited input Lemma 3.55.2 and (M1) of Section 3.55. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Let $L = k(x_1)$. If $\varepsilon$ were algebraic over $L$, the elements $\varepsilon^{2^j}$ would lie in the finite dimensional $L$-space $L(\varepsilon)$. So there would be a relation $\sum_{j=0}^Jc_j\varepsilon^{2^j} = 0$ with $c_j \in k[x_1]$ and $c_J \ne 0$. Let $D$ be the largest degree of the $c_j$, and let $\kappa x_1^d$ be the lowest term of $c_J$. In characteristic $2$, $\varepsilon^{2^j} = \sum_nx_1^{2^jn!}$. Take $N \ge 2^J + D + 2$ and $E = 2^JN! + d$. A term $x_1^e$ of $c_j$, with $0 \le e \le D$, times $x_1^{2^jn!}$ has the exponent $E$ only if $e + 2^jn! = E$. For $n \ge N + 1$ we get $2^jn! \ge (N + 1)! > 2^JN! + D \ge E$. For $n \le N - 1$ we get $2^jn! + e \le 2^J(N - 1)! + D < 2^JN!$. For $n = N$ and $j < J$ we get $e = (2^J - 2^j)N! + d \ge N! > D$. So only $n = N$, $j = J$ and $e = d$ contribute, with the coefficient $\kappa \ne 0$. This contradicts the relation. (2) Let $\sum_{i \le d}f_ix_2^i = 0$ with $f_i \in k((x_1))$ not all $0$. The values $\nu(f_i) + i\sqrt2$ of the nonzero terms are pairwise distinct, because $\nu(f_i) \in \mathbb{Z}$. So the sum has the value of its least term, and it is not $0$. (3) By (2), it is enough that $u$ is transcendental over $E = k(x, \varepsilon)$. Suppose that it is not. Since $E \subseteq \hat K_0$ and $\hat K_0$ is henselian, $N = h(E) \subseteq \hat K_0$. Let $M$ be the separable closure of $N$ in $N(u) \subseteq H$. It is finite over $N$, so it is henselian. Apply Lemma 3.55.2 with $\Omega_1 = H$, $B = K_0$, this $N$ and this $M$: $K_0$ is dense in $N$, $h(K_0)$ is algebraically maximal by (M1) of Section 3.55, and $M/h(K_0)$ is immediate, because $M \subseteq H$. So $M = N$, and $u$ is purely inseparable over $N$. Then $u^{2^r} \in N \subseteq \hat K_0$ for some $r$. But $\operatorname{acc}(u^{2^r}) = 2^r$ by Lemma 3.54.10 (4), so $u^{2^r} \notin \hat K_0$ by Lemma 3.54.10 (1). $\square$

**Example 3.60.14 (a dense step, with both distances finite).** Put $t_1 = x_1 + u^2$ and $t_2 = u + \varepsilon$.

1. $x, t_1, t_2$ are algebraically independent, and Setting H holds.
2. $\lambda_1 = 2$.
3. $\lambda_2 = 1$, and $\nu(u - c) < 1$ and $\nu(t_2 - c) < 1$ for each $c \in N_1$. So $\operatorname{dist}(u, N_1) = 1$, and $t_2 \notin \hat N_1$.
4. The approximation type of $t_2$ over $N_1$ is algebraic, and it does not fix the value of $X^2 - (t_1 - x_1)$.
5. Let $a = t_1 - x_1 = u^2$. Then $a \notin N_2^2$, $\theta = u$, and $F' = N_2(u) \subseteq H$ is immediate over $N_2$.
6. $F'$ is dense over $N_2$.
7. Let $b' = u^2 + x_1^3 \in N_1 \setminus N_1^2$. Then $N_1(b'^{1/2})/N_1$ is immediate, and $N_2(b'^{1/2})/N_2$ is ramified. So the converse of Lemma 3.60.6 (2) fails.
8. $\varepsilon \in \hat N_2 \setminus N_2$ and $\varepsilon^2 = t_2^2 + t_1 + x_1 \in N_2$. So $\hat N_2/N_2$ is not separable. The statement of Lemma 3.60.9 (1) does not go up to the second level.
9. $F' = h(k(x, u, \varepsilon))$, so $F'$ is HR. For the generators $(t_2, \varepsilon^2)$ of $N_2$ the two distances are $1$ and $\infty$. The function field $k(x, u, \varepsilon)$ has the property M, and its valuation has local uniformization.

Status: a result of this project, with cited input Theorem 3.57.5 and Corollary 3.57.6 in part 9. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) $u^2 = t_1 - x_1$ and $\varepsilon = t_2 - u$, so $k(x, u, \varepsilon)$ is algebraic over $k(x, t_1, t_2)$. Lemma 3.60.13 (3) gives the transcendence degree $4$. (2) $\lambda_1 = \operatorname{acc}(x_1 + u^2) = \operatorname{acc}(u^2) = 2$, by Lemma 3.54.10 (2), (6) and (4). (3) By Lemma 3.54.10 (2) and (6), $\operatorname{dist}(t_2, K_0) = \operatorname{acc}(u + \varepsilon) = 1$ and $\operatorname{dist}(u, K_0) = 1$. Let $c \in N_1$ with $\nu(u - c) \ge 1$. Then $\nu(t_1 - (x_1 + c^2)) = 2\nu(u - c) \ge 2$. But $c^2 \in N_1^2 = h(k(x^2, t_1^2))$ by Lemma 3.60.2 (1), so $x_1 + c^2 \in h(k(x, t_1^2))$. By Lemma 3.60.7 (4), (C) holds for $(t_1, h(K_0))$ with the distance $2$, and Lemma 3.60.8 gives $\nu(t_1 - (x_1 + c^2)) < 2$, a contradiction. So $\nu(u - c) < 1$, and $\nu(t_2 - c) = \nu((u - c) + \varepsilon) < 1$, because $\nu(\varepsilon) = 1$. With the values over $K_0 \subseteq N_1$, this gives $\operatorname{dist}(u, N_1) = \lambda_2 = 1$, by density. (4) The element $u$ is algebraic over $N_1$, and $\nu(t_2 - u) = \nu(\varepsilon) = 1 = \lambda_2$. So (C) fails for $(t_2, N_1)$, and by Lemma 3.60.7 (3) the type is not transcendental. Since $\nu(t_2 - N_1)$ has no largest element (Lemma 3.60.7, part 0), it is algebraic. For $c \in N_1$ with $\nu(t_2 - c) = \gamma < 1$ we get $\nu(u - c) = \gamma$ and $\nu(c^2 - u^2) = 2\gamma$. Each ball contains elements $c$ with larger $\gamma$, so this value is not constant on any ball. (5) In the monomial basis of $N_2$ over $N_2^2$ given by the $p$-basis $(x, t_1, t_2)$ (Lemma 3.60.4 (3)), the coordinate of $t_1 - x_1$ at the monomial $t_1$ is $1$. So $a \notin N_2^2$. Each subfield of $H$ that contains $K_0$ is immediate over $K_0$. (6) $u = t_2 - \varepsilon$ and $\varepsilon \in \hat K_0 \subseteq \hat N_2$. (7) The coordinate of $b' = t_1 - x_1 + x_1^3$ at $t_1$ is $1$, so $b' \notin N_1^2$. Here $b'_{ev} = u^2$, $b'_{od} = x_1^3$ and $w = u$. Over $N_1$: $2\operatorname{dist}(u, N_1) = 2 \le 3$, so the step is immediate by Lemma 3.60.5 (3). Over $N_2$: $\operatorname{dist}(u, N_2) = \infty > 3/2$, so the step is ramified. (8) In characteristic $2$, $t_2^2 = u^2 + \varepsilon^2 = t_1 + x_1 + \varepsilon^2$. The coordinate of $\varepsilon^2$ at $t_1$ is $1$, so $\varepsilon^2 \notin N_2^2$ and $\varepsilon \notin N_2$. Lemma 3.60.3 (5) gives the claim. (9) By (H1), $F' = h(k(x, t_1, t_2, u)) = h(k(x, u, \varepsilon))$. Also $k(x, t_1, t_2) = k(x, t_2, \varepsilon^2)$, and $\operatorname{dist}(t_2, K_0) = 1$ by (3), and $\varepsilon^2 \in \hat K_0$, so $\operatorname{dist}(\varepsilon^2, k(x, t_2)) = \infty$. Let $F = k(x, u, \varepsilon)$. The element $u$ is transcendental over $K_0$, $K_0(u)/K_0$ is immediate, $\operatorname{dist}(u, K_0) = 1$, and $\varepsilon$ lies in the closure of $K_0$. So Theorem 3.57.5, with $u$ in the role of $t_1$, and Corollary 3.57.6 apply to $F$. $\square$

**Example 3.60.15 (a step that is not dense and not descended).** Put $t_1 = u$ and $t_2 = \varepsilon$. Then $N_2$ is the field $F'$ of Example 3.60.14. Put $B_1 = u/x_2 = v^2$, $B_2 = \varepsilon - x_1 = \varepsilon_2^2$, $a = B_1B_2$ and $\theta = v\varepsilon_2 \in H$.

1. Setting H holds, $\lambda_1 = 1$ and $\lambda_2 = \infty$.
2. $(x, B_1, B_2)$ is a $p$-basis of $N_2$, and $N_1 \subseteq N_2^2(x, B_1)$.
3. $a \notin N_2^2(x, B_1)$. In particular $a \notin N_2^2$.
4. $\theta^2 = a$, and $F' = N_2(\theta) \subseteq H$ is immediate over $N_2$.
5. $F'$ is not dense over $N_2$.
6. $F'$ is not descended.
7. $F' = h(k(x, \theta, \varepsilon))$, so $F'$ is HR.
8. The function field $k(x, \theta, \varepsilon)$ has the property M, and its valuation has local uniformization.
9. For the generators $(a, \varepsilon)$ of $N_2$, the step $F'$ is descended, and the two distances are $3 - \sqrt2$ and $\infty$.

Status: a result of this project, with cited input Theorem 3.57.5 and Corollary 3.57.6 in part 8. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Lemma 3.60.13 (3), $\operatorname{acc}(u) = 1$ and $\varepsilon \in \hat K_0$. (2) $k(x, u, \varepsilon) = k(x, B_1, B_2)$, so Lemma 3.60.4 (1) gives the $p$-basis. Also $N_1 = h(k(x, B_1))$, and Lemma 3.60.4 (1) gives $N_1 = N_1^2(x, B_1) \subseteq N_2^2(x, B_1)$. (3) $N_2^2(x, B_1)$ is the $N_2^2$-span of the basis monomials $x^eB_1^iB_2^j$ with $j = 0$, and $a$ is the basis monomial with $e = 0$ and $i = j = 1$. (4) Clear, since $F' \subseteq H$. (5) Since $\varepsilon \in \hat K_0 \subseteq \hat N_1$ and $\hat N_1$ is henselian, $N_2 \subseteq \hat N_1$, so $\hat N_2 = \hat N_1$. If $\theta \in \hat N_1$, then $v = \theta/\varepsilon_2 \in \hat N_1$. But $v \notin N_1$, because $v^2 = B_1 \notin N_1^2$, and $v^2 \in N_1$. This contradicts Lemma 3.60.9 (2), since $u \notin \hat K_0$. (6) Let $F' = N_2(b^{1/2})$ with $b \in N_1 \setminus N_1^2$. Then $b \in F'^2 = N_2^2(a)$, and $b \notin N_2^2$ by Lemma 3.60.6 (1). So $N_2^2(b) = N_2^2(a)$, and $a \in N_2^2(b) \subseteq N_2^2(x, B_1)$, against (3). (7) $\theta \notin N_2$, and $k(x, \theta^2, \varepsilon) = k(x, B_1B_2, \varepsilon) = k(x, B_1, \varepsilon) = k(x, u, \varepsilon)$, because $B_2 \in k(x, \varepsilon)^\times$. Lemma 3.60.6 (4) with $z = (x, \varepsilon)$ and $V = \theta$ gives the claim. (8) By (7), $x, \theta, \varepsilon$ are algebraically independent. By Lemma 3.54.10 (3), $\operatorname{acc}(\theta) = \nu(\varepsilon_2) + \operatorname{acc}(v) = (3 - \sqrt2)/2 < \infty$, and $\varepsilon$ lies in the closure of $K_0$. Theorem 3.57.5, with $\theta$ in the role of $t_1$, and Corollary 3.57.6 apply. (9) $k(x, a, \varepsilon) = k(x, u, \varepsilon)$ as in (7). So $(a, \varepsilon)$ is a pair of generators, $a \in h(k(x, a)) \setminus h(k(x, a))^2$ by Lemma 3.60.4 (1), and $F' = N_2(a^{1/2})$. By Lemma 3.54.10 (3) and (4), $\operatorname{acc}(a) = \nu(\varepsilon_2^2) + 2\operatorname{acc}(v) = 3 - \sqrt2$. $\square$

So the properties "both distances finite", "dense" and "descended" depend on the choice of the generators of $N_2$.

### The cells of the table

**Lemma 3.60.16 (the swap).** In Setting H let $\lambda_1 = \infty > \lambda_2$. Then $\operatorname{dist}(t_2, K_0) = \lambda_2$ and $\operatorname{dist}(t_1, k(x, t_2)) = \infty$. So for the generators $(t_2, t_1)$ of $N_2$ the two distances are $\lambda_2$ and $\infty$.

Status: elementary.

This statement is not in Lean.

*Proof.* $t_1 \in \hat K_0$, and $\hat K_0$ is henselian, so $N_1 \subseteq \hat K_0$, and $K_0$ is dense in $N_1$. So $\operatorname{dist}(t_2, K_0) = \operatorname{dist}(t_2, N_1) = \lambda_2$. And $t_1 \in \hat K_0$ lies in the closure of $k(x, t_2)$. $\square$

**Proposition 3.60.17 (the dense steps).** Assume Setting H.

1. Let $\lambda_2 = \infty$, and let the step be dense. Then $F'$ is HR. Each valued function field $F$ over $k$ with $k(x, t_1, t_2, \theta) \subseteq F \subseteq F'$ has the property M, and its valuation has local uniformization.
2. Let $\lambda_1 = \lambda_2 = \infty$. Then the step is immediate if and only if $a_{od} = 0$, if and only if $\theta \in \hat K_0$, if and only if the step is dense. Then $F' = h(k(x, b))$ for each $p$-basis $(x, b)$ of $k(x, t_1, t_2, \theta)$ that extends $x$.

Status: a result of this project, with cited input Theorem 3.57.5 and Corollary 3.57.6. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) By (H2), $t_2 \in \hat N_1$, so $N_2 \subseteq \hat N_1$ and $\hat N_2 = \hat N_1$. By (H2) again, $\theta \in \hat N_2$. So $F \subseteq \hat N_1$, which is the closure of $k(x, t_1)$, and $\hat F = \hat N_1$. Apply Theorem 3.57.5 to $F$ with $t_1$ and $\Omega = \hat F$: the element $t_1$ is transcendental over $K_0$, $K_0(t_1)/K_0$ is immediate, and $F$ lies in the closure of $K_0(t_1)$. By part 4 of that theorem, there is a transcendence basis $T$ of $F$ with $F \subseteq h(k(T))$. Then $h(F) = h(k(T))$. By (H1), $h(F) = h(k(x, t_1, t_2))(\theta) = F'$. So $F'$ is HR. Corollary 3.57.6 gives M($F$) and local uniformization. (2) As in the proof of Lemma 3.60.16, $N_1 \subseteq \hat K_0$. By (H2), $t_2 \in \hat N_1 = \hat K_0$, so $N_2 \subseteq \hat K_0$ and $\hat N_2 = \hat K_0$, and $a \in \hat K_0$. By Lemma 3.54.6 (1), the support of $a$ is finite below each bound. So are the supports of $a_{ev}$ and of $w = a_{ev}^{1/p}$, and $w \in \hat K_0 = \hat N_2$. So $\operatorname{dist}(w, N_2) = \infty$. By Lemma 3.60.5 (3), the step is immediate if and only if $a_{od} = 0$. Then $\theta = w \in \hat K_0$, and the step is dense. A dense step is immediate. The last claim is part 2 of Theorem 3.57.5 for $F = k(x, t_1, t_2, \theta)$, with (H1). $\square$

**Remark 3.60.18 (the table of cells).** This remark collects what the section proves for each pair $(\lambda_1, \lambda_2)$. The pair depends on the generators (Examples 3.60.14 and 3.60.15).

- $(\infty, \infty)$: each immediate step is dense and HR, and M holds (Proposition 3.60.17 (2)). Here $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2) = m$. Theorem 9.99.13 extends this to every finite immediate extension of $N_2$, separable or not, of any degree: it lies in $\hat K_0$ and is HR with $x$ kept.
- $(\infty, < \infty)$: the swap of Lemma 3.60.16 gives the cell $(< \infty, \infty)$.
- $(< \infty, \infty)$: the dense steps are HR (Proposition 3.60.17 (1)). A descended step is HR if the step below it is HR (Lemma 3.60.6 (3)). A step with an evident coordinate is HR (Lemma 3.60.6 (4)). Here $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2) = m + 1$. Not covered: the steps that are not dense, not descended, and have no evident coordinate. Example 3.60.15 is not dense and not descended, and it is HR. Corollary 9.51.3 covers them: every finite immediate step is HR with $x$ kept, and M holds.
- $(< \infty, < \infty)$: under (T), the steps of case (i) are HR (Proposition 3.60.24). Steps of strict case (ii) exist under (K) (Theorem 3.60.26), and some of them are HR (Proposition 3.60.27, Example 3.60.38). In the algebraic type with the polynomial $X^p - b$, the exchange of Proposition 3.60.32 may move the field to the cell $(< \infty, \infty)$. Here $\operatorname{pdeg}(\hat N_2)$ is $m + 1$ in Example 3.60.14 and $m + 2$ in Proposition 3.60.29.

Status: a summary. Each entry cites a statement of this section.

This statement is not in Lean.

Section 9.48 gives two necessary conditions for a dense step for any data of Target T5: $\hat N_2/N_2$ is not separable, and some derivation of the $p$-basis $(x, t_1, t_2)$ of $N_2$ is not continuous (Proposition 9.48.6). For Example 3.60.14 this is the derivation $\partial_{t_1}$ (Example 9.48.7).

### The $p$-degree of the closure

**Proposition 3.60.19 ($p$-degree of a closure).** Let $y_1, \dots, y_r \in H$, let $x, y$ be algebraically independent over $k$, and let $N = h(k(x, y))$. Then $\hat N = \hat N^p[x, y]$, $m \le \operatorname{pdeg}(\hat N) \le m + r$, and $\hat N/N$ is separable if and only if $\operatorname{pdeg}(\hat N) = m + r$.

Status: elementary.

This statement is not in Lean.

*Proof.* By Lemma 3.60.4 (1), $N = N^p[x, y]$. Lemma 3.60.2 (4) gives $\hat N = \hat N^p[x, y]$ and the upper bound. By (F3), the monomials $x^e$ are linearly independent over $H^p \supseteq \hat N^p$, so $[\hat N : \hat N^p] \ge p^m$. The $p^{m+r}$ monomials in $(x, y)$ with exponents below $p$ span $\hat N$ over $\hat N^p$. They are linearly independent if and only if $[\hat N : \hat N^p] = p^{m+r}$. Lemma 3.60.3 (4) gives the last claim. $\square$

**Proposition 3.60.20 ($p$-degree and the invariant).** Assume Setting H.

1. $\operatorname{pdeg}(\hat N_2) \le \operatorname{Inv}(N_2)$.
2. The following are equivalent: $\operatorname{Inv}(N_2) = m$; $N_2 \subseteq \hat K_0$; $\lambda_1 = \lambda_2 = \infty$ for some pair of generators; $\lambda_1 = \lambda_2 = \infty$ for each pair of generators. Then $\operatorname{pdeg}(\hat N_2) = m$.
3. If exactly one of $\lambda_1, \lambda_2$ is $\infty$, then $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2) = m + 1$.
4. If some pair of generators of $N_2$ has an infinite second distance, then $\operatorname{Inv}(N_2) \le m + 1$. If $\operatorname{Inv}(N_2) \le m + 1$, then $\operatorname{pdeg}(\hat N_2) \le m + 1$. And $\operatorname{pdeg}(\hat N_2) \le m + 1$ holds if and only if $\hat N_2/N_2$ is not separable.

Status: a result of this project. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Let $E$ realize the minimum $d$. From $E \subseteq N_2 \subseteq \hat E$ we get $\hat E = \hat N_2$. By Lemma 3.60.3 (2), $E$ has a $p$-basis $y$ with at most $d$ elements, so $E = E^p[y]$. Lemma 3.60.2 (4) gives $\operatorname{pdeg}(\hat E) \le d$. (2) Let $\operatorname{Inv}(N_2) = m$, realized by $E$. Then $E$ is algebraic over $K_0$, so $E \subseteq \hat K_0$ by Lemma 3.54.6 (4), and $N_2 \subseteq \hat E = \hat K_0$. If $N_2 \subseteq \hat K_0$, then $E = K_0$ shows $\operatorname{Inv}(N_2) = m$, and each pair of generators lies in $\hat K_0$, so both of its distances are $\infty$. If $\lambda_1 = \lambda_2 = \infty$ for one pair, then $N_1 \subseteq \hat K_0$ as in Lemma 3.60.16, $t_2 \in \hat N_1 = \hat K_0$ by (H2), and $N_2 \subseteq \hat K_0$. Then (1) and Proposition 3.60.19 give $\operatorname{pdeg}(\hat N_2) = m$. (3) By Lemma 3.60.16, we may assume $\lambda_1 < \infty = \lambda_2$. Then $t_2 \in \hat N_1$, so $N_2 \subseteq \hat N_1$ and $\hat N_2 = \hat N_1$. The field $E = k(x, t_1)$ gives $\operatorname{Inv}(N_2) \le m + 1$. Since $t_1 \notin \hat K_0$, Lemma 3.60.9 (1) gives $\operatorname{pdeg}(\hat N_1) = m + 1$. With (1), $m + 1 \le \operatorname{pdeg}(\hat N_2) \le \operatorname{Inv}(N_2) \le m + 1$. (4) The first claim follows from (2) and (3) for these generators. The second is (1). The equivalence is Proposition 3.60.19. $\square$

**Corollary 3.60.21.** In Setting H, if $t_2^{p^r} \in \hat N_1$ for some $r \ge 0$, then $\operatorname{pdeg}(\hat N_2) \le m + 1$, and $\hat N_2/N_2$ is not separable.

Status: elementary.

This statement is not in Lean.

*Proof.* Take $r$ least. By Proposition 3.60.19, $\hat N_1 = \hat N_1^p[x, t_1] \subseteq \hat N_2^p[x, t_1]$. If $r = 0$, then $t_2 \in \hat N_2^p[x, t_1]$, and $(x, t_1, t_2)$ is $p$-dependent in $\hat N_2$. If $r \ge 1$, let $y = t_2^{p^{r-1}} \notin \hat N_1$. Then $y^p = \sum_\mu c_\mu^p\mu$ with $c_\mu \in \hat N_1$, over the monomials $\mu$ in $(x, t_1)$ with exponents below $p$. Some $c_\mu$ with $\mu \ne 1$ is not $0$, since otherwise $y = c_1 \in \hat N_1$. So $(c_1^p - y^p)\cdot 1 + \sum_{\mu \ne 1}c_\mu^p\mu = 0$ is a nontrivial relation over $\hat N_2^p$, and $(x, t_1)$ is $p$-dependent in $\hat N_2$. In both cases Proposition 3.60.19 gives the claim. $\square$

**Proposition 3.60.22 (the descent).** In Setting H let $r \ge 1$ and $M^{(r)} = h(k(x, t_1, t_2^{p^r}))$, so $M^{(1)} = M_2$.

1. $N_2 = M^{(r)}(t_2)$, $\hat N_2 = \hat M^{(r)}[t_2]$, and $[\hat N_2 : \hat M^{(r)}] \le p^r$.
2. $\operatorname{pdeg}(\hat N_2) = \operatorname{pdeg}(\hat M^{(r)})$.
3. $\hat N_2/N_2$ is separable if and only if $\hat M^{(r)}/M^{(r)}$ is separable. Both mean that the $p$-degree is $m + 2$.
4. Under (T), condition (C) holds for $(t_2^{p^r}, N_1)$ with the distance $p^r\lambda_2$, and $\hat N_2 = \bigoplus_{l < p}t_2^l\hat M_2$.
5. For each integer $n$, the element $x_1^nt_2$ gives the same field $N_2$ and the same fields $M^{(r)}$. It satisfies (T) if and only if $t_2$ does, and its distance to $N_1$ is $\lambda_2 + n\nu(x_1)$.

Status: a result of this project. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) By (H1), $M^{(r)}(t_2) = h(k(x, t_1, t_2))$. The ring $\hat M^{(r)}[t_2]$ is the span of $1, t_2, \dots, t_2^{p^r - 1}$ over the closed field $\hat M^{(r)}$. It is closed by Lemma 3.60.2 (3), and it is a domain of finite dimension, so it is a field. It contains $N_2$ and lies in $\hat N_2$. (2) Lemma 3.60.3 (1). (3) $x, t_1, t_2^{p^r}$ are algebraically independent, so Proposition 3.60.19 applies to $M^{(r)}$ and to $N_2$, and (2) gives the claim. (4) The first claim is Lemma 3.60.10 (2). By Lemma 3.60.8 with $N' = N_1$, $\nu(t_2 - c) < \lambda_2$ for $c \in M_2$, so $t_2 \notin \hat M_2$. With (1) for $r = 1$, $[\hat N_2 : \hat M_2] = p$. (5) $x_1^n \in K_0 \subseteq N_1$, so $k(x, t_1, x_1^nt_2) = k(x, t_1, t_2)$ and $k(x, t_1, x_1^{np^r}t_2^{p^r}) = k(x, t_1, t_2^{p^r})$. Multiplication by $x_1^n$ maps $N_1$ onto $N_1$ and the elements algebraic over $N_1$ onto themselves, and it adds $n\nu(x_1)$ to all values. $\square$

**Remark 3.60.23 (what the descent does not give).** By Proposition 3.60.22 (3), the question of separability is the same at every level of the descent. The numbers $p^r\lambda_2$ are not invariants of the fields $M^{(r)}$: Example 3.60.37 below satisfies (T) with $\lambda_2 = 0$, and by Proposition 3.60.22 (5) each $N_2$ with (T) has generators with $\lambda_2 < 0$, for which $p^r\lambda_2 \to -\infty$. So the descent does not end the question. In the algebraic type, part 4 fails: in Example 3.60.14, $t_2^2 = t_1 + x_1 + \varepsilon^2$ with $\varepsilon^2 \in \hat K_0$, so $\operatorname{dist}(t_2^2, N_1) = \infty \ne 2 = p\lambda_2$, and Lemma 3.60.10 (1) fails for $g = X^2 - (t_1 - x_1)$.

Status: a result of this project, with full proofs in the cited statements.

This statement is not in Lean.

### The transcendental type: case (i) and case (ii)

**Proposition 3.60.24 (case (i)).** Assume (T). Let $a = A + Ct_2 + Bt_2^p$ with $A, B, C \in N_1$ and $C \ne 0$, in case (i) with $B_0$ and $B' = B - B_0^p$. Put $y_1 = A + Ct_2 + B't_2^p$ and $\theta_1 = \theta - B_0t_2$. Then $a \notin N_2^p$, $N_2 = h(k(x, t_1, y_1))$, and $F' = h(k(x, t_1, \theta_1))$. So $F'$ is HR.

Status: a result of this project, with cited input [KV, Corollary 10.8]. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* By Lemma 3.60.4 (2), $N_2 = \bigoplus_{l < p}t_2^lM_2$, and $A, B t_2^p \in M_2$, $C \in N_1 \subseteq M_2$. So the coordinate of $a$ at $t_2$ is $C \ne 0$, and $a \notin M_2 \supseteq N_2^p$. Then $\theta \notin N_2$, $\theta_1 \notin N_2$ and $\theta_1^p = y_1 = g(t_2)$ with $g = A + CX + B'X^p \in N_1[X]$. By Lemma 3.60.7 (1), $t_2$ is transcendental over $N_1$, so $y_1$ is transcendental over $N_1$. We apply [KV, Corollary 10.8] with $K = N_1$, $x = t_2$ and $y = y_1$. The field $N_1$ has rank one, $N_1(t_2)/N_1$ is immediate, $t_2$ is not in the completion of $N_1$ because $\lambda_2 < \infty$, the approximation type is transcendental by Lemma 3.60.7 (3), and $y_1 \in N_1(t_2)^h = N_2$. Take $(c_n)$ in $N_1$ as in Lemma 3.60.7 (1) and (2). The Hasse derivatives of $g$ of positive order are $g^{[1]} = C$, $g^{[p]} = B'$, and $0$ otherwise. If $B' = 0$, the index of $g$ is $1$. Otherwise $\nu(C) - \nu(B') < (p - 1)\lambda_2$, so $\nu(C) + \gamma_n < \nu(B') + p\gamma_n$ for large $n$, and the index is $1$. So $h(N_1(y_1)) = N_2$. The field $h(k(x, t_1, y_1))$ contains $N_1$ and $y_1$, so it is $h(N_1(y_1))$. Lemma 3.60.6 (4) with $z = (x, t_1)$ and $V = \theta_1$ gives the last claim. $\square$

**Lemma 3.60.25 (the criterion for case (ii)).** Let $\lambda_2 < \infty$, and let $a = A + Ct_2 + Bt_2^p$ with $A, B, C \in N_1$ and $C \ne 0$. Let $\beta^p = B$ and $\delta = \operatorname{dist}(\beta, N_1)$. Then $a$ is in case (ii) if and only if $\beta \notin N_1$ and $p\delta + (p - 1)\lambda_2 \le \nu(C)$. If $\lambda_1 = \infty$ and $B \in H^p$, then $a$ is in case (i).

Status: elementary.

This statement is not in Lean.

*Proof.* For $B_0 \in N_1$, $B - B_0^p = (\beta - B_0)^p$, so $\nu(B') = p\nu(\beta - B_0)$, and $B' = 0$ if and only if $B_0 = \beta$. If $\beta \in N_1$, take $B_0 = \beta$. If $\beta \notin N_1$, case (ii) says that $p\nu(\beta - B_0) \le \nu(C) - (p - 1)\lambda_2$ for all $B_0 \in N_1$, and the supremum of the left side is $p\delta$. If $\lambda_1 = \infty$ and $B \in H^p$, then $B \in N_1 \subseteq \hat K_0$, the support of $\beta$ is finite below each bound, and $\beta \in \hat K_0 = \hat N_1$. So $\beta \in N_1$ or $\delta = \infty$. $\square$

**Theorem 3.60.26 (immediate steps in case (ii)).** Assume (K), $\lambda_1 < \infty$ and (S). Let $B \in (N_1 \cap H^p) \setminus N_1^p$, let $\beta = B^{1/p} \in H$, and let $\delta = \operatorname{dist}(\beta, N_1)$.

1. $\delta < \infty$.

Choose $A \in N_1 \cap H^p$, $C \in (N_1 \cap H^p) \setminus \{0\}$, and a real number $\lambda_2$ with $(p - 1)\lambda_2 < \nu(C) - p\delta$. Choose $\zeta_1, \zeta_2, \dots \in \Gamma$ such that the numbers $p\zeta_i$ increase strictly to $\lambda_2$. This is possible because $\Gamma$ is dense. For $\kappa \in k^{\mathbb{N}}$ with infinitely many $\kappa_i \ne 0$ put
$$t_\kappa = \sum_{i \ge 1}\kappa_ix^{p\zeta_i} \in H^p.$$

2. There is a countable set $X$ such that for $\kappa \notin X$ and $t_2 = t_\kappa$: $t_2$ is transcendental over $k(x, t_1)$, so Setting H holds, $\operatorname{dist}(t_2, N_1) = \lambda_2$, and (T) holds.
3. For $\kappa \notin X$, $a = A + Ct_2 + Bt_2^p$ is in strict case (ii), and $a \notin N_2^p$. The element $\theta = A^{1/p} + C^{1/p}t_2^{1/p} + \beta t_2$ lies in $H$, and $\theta^p = a$. So $F' = N_2(\theta) \subseteq H$, and $F'/N_2$ is immediate of degree $p$.
4. $F'$ is not descended.

The set of the $\kappa$ with infinitely many nonzero entries is uncountable, so some $\kappa \notin X$ exists.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) $\beta \notin N_1$, because $B \notin N_1^p$. If $\delta = \infty$, then $\beta \in \hat N_1$ by (H2), and $\beta^p \in N_1$. Since $\lambda_1 < \infty$, $t_1 \notin \hat K_0$, and this contradicts Lemma 3.60.9 (2). (2) By (K), $N_1$ is countable, since it is algebraic over the countable field $k(x, t_1)$. So the set $Z$ of the $z \in \bar H$ algebraic over $N_1$ is countable. Let $\kappa \ne \kappa'$, and let $j$ be the first index with $\kappa_j \ne \kappa'_j$. Then $\nu(t_\kappa - t_{\kappa'}) = p\zeta_j < \lambda_2$. So for each $z \in Z$ at most one $\kappa$ has $\nu(t_\kappa - z) \ge \lambda_2$. Let $X$ be the set of these $\kappa$. It is countable. Let $\kappa \notin X$ and $t_2 = t_\kappa$. Then $t_2 \notin Z$, so $t_2$ is transcendental over $N_1$. The partial sums of $t_2$ lie in $K_0$, and their distances to $t_2$ are the numbers $p\zeta_j$ of the next nonzero terms, which increase to $\lambda_2$. Each $c \in N_1$ lies in $Z$, so $\nu(t_2 - c) < \lambda_2$. So $\operatorname{dist}(t_2, N_1) = \lambda_2$, and (T) is the statement $\nu(t_2 - z) < \lambda_2$ for $z \in Z$. (3) Lemma 3.60.25 and the choice of $\lambda_2$ give strict case (ii). As in the proof of Proposition 3.60.24, the coordinate of $a$ at $t_2$ in $N_2 = \bigoplus_{l < p}t_2^lM_2$ is $C \ne 0$, so $a \notin M_2 \supseteq N_2^p$. The elements $A$, $C$ and $t_2$ lie in $H^p$, so $\theta \in H$. Each subfield of $H$ that contains $K_0$ is immediate over $K_0$. (4) Let $F' = N_2(b^{1/p})$ with $b \in N_1 \setminus N_1^p$. Then $b \in F'^p = N_2^p(a)$, and $b \notin N_2^p$ by Lemma 3.60.6 (1). So $N_2^p(b) = N_2^p(a)$, and $a \in N_2^p(b) \subseteq M_2$. This contradicts (3). $\square$

**Proposition 3.60.27 (HR for a subfamily).** Assume (K). Let $N_1 = h(k(x, B))$ for some $B \in H^p \setminus \hat K_0$, and let $A, C \in K_0 \cap H^p$ with $C \ne 0$.

1. $\lambda_1 < \infty$, (S) holds, $B \in (N_1 \cap H^p) \setminus N_1^p$, and $\delta = \operatorname{acc}(B)/p$.
2. For $\kappa \notin X$ as in Theorem 3.60.26 and $t_2 = t_\kappa$: $N_2 = h(k(x, t_2, a))$ and $F' = h(k(x, \theta, t_2))$. So $F'$ is HR.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) If $\lambda_1 = \infty$, then $N_1 \subseteq \hat K_0$ and $B \in \hat K_0$, which is false. The elements $x, B$ are algebraically independent, so $(x, B)$ is a $p$-basis of $N_1$ (Lemma 3.60.4 (1)), and $B \notin N_1^p$. Since $B \in N_1 \cap H^p$, (S) holds. Also $\beta \notin \hat K_0$, so $\operatorname{dist}(\beta, K_0) = \operatorname{acc}(\beta) = \operatorname{acc}(B)/p$ by Lemma 3.54.10 (2) and (4). By Lemma 3.60.7 (4), (C) holds for $(\beta, h(K_0))$, and $N_1 = h(h(K_0)(\beta^p))$. Lemma 3.60.8 gives $\nu(\beta - c) < \operatorname{acc}(\beta)$ for $c \in N_1$. Since $K_0 \subseteq N_1$, $\delta = \operatorname{acc}(\beta)$. (2) $B = (a - A - Ct_2)/t_2^p$, so $k(x, t_2, a) = k(x, t_2, B)$. The field $h(k(x, t_2, B))$ contains $h(k(x, B)) = N_1$, so it is $N_2$. Lemma 3.60.6 (4) with $z = (x, t_2)$ and $V = \theta$ gives the claim. $\square$

**Proposition 3.60.28 (no evident coordinate with $(x, t_1)$ kept).** Assume (T), and let $a = A + Ct_2 + Bt_2^p$ be in case (ii). Then for all $B_0, D \in N_1$ the element $V = \theta - B_0t_2 - D$ satisfies $F' \ne h(k(x, t_1, V))$.

Status: a result of this project, with cited input [KV, Corollary 10.8]. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* $V \notin N_2$. By Lemma 3.60.6 (4), $F' = h(k(x, t_1, V))$ if and only if $N_2 = h(k(x, t_1, V^p)) = h(N_1(V^p))$. Here $V^p = g(t_2)$ with $g = (A - D^p) + CX + B'X^p$ and $B' = B - B_0^p \ne 0$ (Lemma 3.60.25). As in the proof of Proposition 3.60.24, [KV, Corollary 10.8] applies. Case (ii) gives $\nu(B') + (p - 1)\lambda_2 \le \nu(C)$, so $\nu(B') + p\gamma_n < \nu(C) + \gamma_n$ for all $n$, because $\gamma_n < \lambda_2$. So the index of $g$ is $p \ne 1$, and $h(N_1(g(t_2))) \ne N_2$. $\square$

Proposition 3.60.28 covers only the elements $V$ of the form $\theta - B_0t_2 - D$. A general $V = v_0 + v_1\theta + \dots + v_{p-1}\theta^{p-1}$ with $v_j \in N_2$ is not covered.

**Proposition 3.60.29 (the steps of Theorem 3.60.26 are separable and not dense).** Assume the hypotheses of Theorem 3.60.26, and let $\kappa \notin X$.

1. $\hat N_2/N_2$ is separable, and $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2) = m + 2$.
2. No $\theta' \in \hat N_2 \setminus N_2$ has $\theta'^p \in N_2$. So no purely inseparable step of degree $p$ over $N_2$ is dense. In particular, $F'$ of Theorem 3.60.26 (3) is not dense over $N_2$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (T) holds by Theorem 3.60.26 (2). Step a. By Lemma 3.60.4 (2), $N_2^p \subseteq M_2$. By Lemma 3.60.2 (2), $\hat N_2^p$ is the closure of $N_2^p$, so $\hat N_2^p[x, t_1] \subseteq \hat M_2$. Step b. By Lemma 3.60.8 with $N' = N_1$ and $t = t_2$, $\nu(t_2 - c) < \lambda_2$ for each $c \in M_2$. So $t_2 \notin \hat M_2$, and $t_2 \notin \hat N_2^p[x, t_1]$. Step c. If $B = \sum_ex^ec_e^p$ with $c_e \in N_1$, then $B \in H^p$ and the uniqueness in (F3) give $B = c_0^p \in N_1^p$, which is false. So $(x, B)$ is $p$-independent in $N_1$, and it is a $p$-basis by Lemma 3.60.4 (3). So $N_1 = N_1^p[x, B] = N_1^p[x, t_1]$, and $t_1 \in \hat N_2^p[x]$ if and only if $B \in \hat N_2^p[x]$. Step d. If $B = \sum_ex^ec_e^p$ with $c_e \in \hat N_2$, then (F3) gives $\beta = c_0 \in \hat N_2$. But $\beta$ is algebraic over $N_1$, and $\beta \notin N_2$ by Lemma 3.60.6 (1). Lemma 3.60.11 gives $\operatorname{dist}(\beta, N_2) = \delta < \infty$ (Theorem 3.60.26 (1)), so $\beta \notin \hat N_2$. So $t_1 \notin \hat N_2^p[x]$. Step e. The family $x$ is $p$-independent in $\hat N_2$ by (F3). With Steps b and d, Lemma 3.60.3 (0) shows that $(x, t_1, t_2)$ is $p$-independent in $\hat N_2$. Proposition 3.60.19 gives $\operatorname{pdeg}(\hat N_2) = m + 2$ and separability, and Proposition 3.60.20 (1) gives $\operatorname{Inv}(N_2) = m + 2$. (2) Lemma 3.60.3 (5). $\square$

**Remark 3.60.30 (the role of the hypotheses).** Condition (K) is used only to count $Z$ in Theorem 3.60.26 (2). For an uncountable $k$, the set $Z$ can have as many elements as the set of the $\kappa$, and the argument fails. The density of $\Gamma$ is used only to choose the $\zeta_i$. The proof gives no explicit $\kappa \notin X$. Supports do not help here, because $N_1$ is not described by supports of its elements in the way $\hat K_0$ is.

Status: elementary, except the last sentence, which is heuristic.

This statement is not in Lean.

### The algebraic type and the exchange

*Setting B.* Assume Setting H, $\lambda_2 < \infty$, and let $b \in N_1$ be such that the approximation type of $t_2$ over $N_1$ does not fix the value of $g = X^p - b$ (Definition 3.58.2). Since $\nu(t_2 - N_1)$ has no largest element, the type is algebraic. Let $\vartheta \in \bar H$ with $\vartheta^p = b$, $e = t_2 - \vartheta$, $\mu = \nu(e)$, $s = t_2^p - b$, and $N'_1 = h(k(x, t_2))$.

**Lemma 3.60.31 (Setting B).** In Setting B:

1. $b \notin N_1^p$, so $\vartheta \notin N_1$.
2. $\nu(\vartheta - c) = \nu(t_2 - c)$ for each $c \in N_1$. So $\operatorname{dist}(\vartheta, N_1) = \lambda_2$, the supremum is not attained, and $N_1(\vartheta)/N_1$ is immediate.
3. $\lambda_2 \le \mu < \infty$, $s = e^p$, and $\nu(s) = p\mu$.
4. $b \notin \hat K_0$. So $b$ is transcendental over $K_0$, and $\operatorname{acc}(b) < \infty$.
5. $\operatorname{dist}(t_2^p, N_1) \ge p\mu \ge p\lambda_2$.

Status: a result of this project. It is the case that we need of [KV, Theorem 6.4], with a direct proof. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) If $b = c_0^p$ with $c_0 \in N_1$, then $\nu(g(c)) = p\nu(c - c_0)$. Take $\gamma \in \nu(t_2 - N_1)$ with $\gamma > \nu(t_2 - c_0)$. On the ball of $\gamma$, $\nu(c - c_0) = \nu(t_2 - c_0)$ is constant, so the value of $g$ is fixed. (2) For $c \in N_1$, $g(c) = (c - \vartheta)^p$. Let $c_0 \in N_1$ with $\gamma_0 = \nu(t_2 - c_0)$. If $\nu(\vartheta - c_0) < \gamma_0$, then for $c$ in the ball of $\gamma_0$ we get $\nu(\vartheta - c) = \nu(\vartheta - c_0)$, so the value of $g$ is fixed, which is false. If $\nu(\vartheta - c_0) > \gamma_0$, take $c_1 \in N_1$ with $\nu(t_2 - c_1) > \gamma_0$ (Lemma 3.60.7, part 0). Then $\nu(c_1 - c_0) = \gamma_0$, so $\nu(\vartheta - c_1) = \gamma_0 < \nu(t_2 - c_1)$, and the first case applies to $c_1$. So the values are equal. The values lie in $\Gamma$, so Lemma 3.60.5 (2) shows that $N_1(\vartheta)/N_1$ is not ramified, and its residue degree is $1$. (3) For $c \in N_1$, $\nu(e) \ge \min(\nu(t_2 - c), \nu(\vartheta - c)) = \nu(t_2 - c)$. Take the supremum. $\mu < \infty$, because $t_2$ is transcendental and $\vartheta$ is algebraic over $N_1$. In characteristic $p$, $s = t_2^p - \vartheta^p = e^p$. (4) Let $b \in \hat K_0$. Then the supports of $b_{ev}$ and of $w = b_{ev}^{1/p}$ are finite below each bound, so $w \in \hat K_0 \subseteq \hat N_1$. By Lemma 3.60.5 (3) and (2) above, $b_{od} = 0$. Then $\vartheta = w$ and $\operatorname{dist}(\vartheta, N_1) = \infty \ne \lambda_2$. The rest is Lemma 3.54.6 (4) and Lemma 3.54.10 (1). (5) $\nu(t_2^p - b) = \nu(s) = p\mu$. $\square$

**Proposition 3.60.32 (when the exchange is possible).** In Setting B the following are equivalent.

- (i) $N_2 = h(k(x, t_2, s))$.
- (ii) $t_1 \in h(k(x, b, t_2))$.
- (iii) $N_2(\vartheta) = h(k(x, \vartheta, t_2))$, which is the field $h(k(x, \vartheta, e))$.

The condition $N_1 = h(k(x, b))$ is sufficient. If (i) holds, then $(t_2, s)$ is a pair of generators of $N_2$. In any case $b \notin N_1^p(x)$, $(x, b)$ is a $p$-basis of $N_1$, and $t_1$ is separable algebraic over $k(x, b)$.

Status: a result of this project, with cited input Lemma 3.55.5. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* $k(x, t_2, s) = k(x, t_2, b)$, and $h(k(x, t_2, b)) \subseteq N_2$ since $b \in N_1$. It equals $N_2$ if and only if it contains $t_1$. So (i) and (ii) are equivalent. By Lemma 3.60.6 (1), $b \notin N_2^p$, so $\vartheta \notin N_2$. Lemma 3.60.6 (4), applied to the step $N_2(\vartheta)$ with $z = (x, t_2)$ and $V = \vartheta$, says that (iii) holds if and only if $N_2 = h(k(x, t_2, b))$, which is (i). Also $k(x, \vartheta, t_2) = k(x, \vartheta, e)$. If $N_1 = h(k(x, b))$, then $t_1 \in h(k(x, b, t_2))$. Under (i), $N_2$ is algebraic over $k(x, t_2, s)$, so $x, t_2, s$ are algebraically independent. For the last claims write $b = \sum_ex^eb_e^p$ with $b_e \in H$, by (F3). If $b \in N_1^p(x)$, then all $b_e \in N_1$ by the uniqueness in (F3). If $b_e = 0$ for $e \ne 0$, then $b \in N_1^p$, against Lemma 3.60.31 (1). Otherwise $b_{od} \ne 0$ and $w = b_0 \in N_1$, so $\nu(\vartheta - b_0) = \nu(b_{od})/p \notin \Gamma$ by Lemma 3.60.5 (1), against Lemma 3.60.31 (2). So $(x, b)$ is $p$-independent in $N_1$, and it is a $p$-basis by Lemma 3.60.4 (3). Let $L_0 = k(x, b, t_1) \subseteq N_1$. Since $L_0^p \subseteq N_1^p$, the family $(x, b)$ is $p$-independent in $L_0$, and $L_0$ has the transcendence degree $m + 1$. By Lemma 3.55.5 (1), $(x, b)$ is a $p$-basis of $L_0$, and by Lemma 3.55.5 (2), $L_0/k(x, b)$ is finite and separable. $\square$

**Remark 3.60.33 (what the exchange gives).** Assume Setting B.

0. Let $L = h(k(x, b, t_2))$. If some $c \in L$ has $\nu(t_1 - c) > \nu(t_1 - t'_1)$ for each conjugate $t'_1 \ne t_1$ of $t_1$ over $L$, then (ii) holds. Indeed, $t_1$ is separable algebraic over $L$, and fact (c) of Section 3.45 gives $L(t_1) \subseteq L(c) = L$.
1. The step $N_2(\vartheta)$ has the coordinates $(x, \vartheta, e)$ if and only if the conditions of Proposition 3.60.32 hold. This is (iii).
2. Let (i) hold, and let $\lambda'_2 = \operatorname{dist}(s, k(x, t_2)) = \infty$. Then each step over $N_2$ is a step over the cell $(\lambda'_1, \infty)$ for the generators $(t_2, s)$, with $\lambda'_1 = \operatorname{dist}(t_2, K_0) < \infty$. The dense steps are HR by Proposition 3.60.17 (1). A positive answer to Question 3.60.46 would give HR and M for all immediate steps. Corollary 9.51.3 gives this.

Status: parts 0, 1 and 2 are proved above or in the cited statements.

This statement is not in Lean.

**Proposition 3.60.34 (the new distances).** In Setting B assume (i). Put $\lambda'_1 = \operatorname{dist}(t_2, K_0)$ and $\lambda'_2 = \operatorname{dist}(s, k(x, t_2)) = \operatorname{dist}(s, N'_1)$. Then:

1. $\lambda'_1 = \operatorname{acc}(t_2) \le \lambda_2$.
2. $\lambda'_2 = \operatorname{dist}(b, N'_1) \ge \max(p\mu, \operatorname{acc}(b)) \ge p\lambda_2 \ge p\lambda'_1$.
3. $\lambda'_2 = \infty$ if and only if $s \in \hat N'_1$. A sufficient condition is $e \in \hat K_0$.

Status: elementary.

This statement is not in Lean.

*Proof.* (1) $\lambda'_1 \le \lambda_2 < \infty$ since $K_0 \subseteq N_1$, and Lemma 3.54.10 (2) gives $\lambda'_1 = \operatorname{acc}(t_2)$. (2) $t_2^p \in N'_1$, so $c \mapsto t_2^p - c$ maps $N'_1$ onto itself, and $\operatorname{dist}(s, N'_1) = \operatorname{dist}(b, N'_1)$. The element $c = 0$ gives $\lambda'_2 \ge \nu(s) = p\mu$, and $K_0 \subseteq N'_1$ gives $\lambda'_2 \ge \operatorname{acc}(b)$. Then use Lemma 3.60.31 (3) and part 1. (3) (H2). If $e \in \hat K_0$, then $s = e^p \in \hat K_0 \subseteq \hat N'_1$. $\square$

**Remark 3.60.35 (scaling).** In Setting B with (i), replace $t_2$ by $x_1^nt_2$ for an integer $n$. Then $N_2$ stays the same, Setting B holds with $x_1^{pn}b$ in place of $b$, (i) holds, and $s$ becomes $x_1^{pn}s$. The numbers $\lambda_2$, $\lambda'_1$ and $\mu$ increase by $n\nu(x_1)$, and $\lambda'_2$ increases by $pn\nu(x_1)$. So the bound $\lambda'_2 \ge p\lambda_2$ gives no growth when $\lambda_2 \le 0$. The three differences $\lambda'_2 - p\lambda'_1$, $\lambda'_2 - p\lambda_2$ and $\lambda_2 - \lambda'_1$ do not change, and they are $\ge 0$ by Proposition 3.60.34.

Status: elementary. The proof is the computation of Proposition 3.60.22 (5), with $g(x_1^nc) = x_1^{pn}(c^p - b)$.

This statement is not in Lean.

**Remark 3.60.36 (Test 2 of Section 3.58).** Take the data of Test 2 in Section 3.58, with $x = (u_1, u_2)$, $p = m = 2$, $N_1 = h(K_0(t_1))$, $t_1 = \vartheta^2 + \vartheta$ and $t_2 = \vartheta + z$. There, the value of the polynomial $X^2 + X + t_1$ is not fixed (Proposition 3.58.12 (4)). It is of Artin-Schreier form, its root $\vartheta$ is separable over $K_0(t_1)$, and it is not of the form $X^p - b$. So Setting B does not cover Test 2. The analogue of the exchange uses $\zeta = t_2^2 + t_2 + t_1 = z^2 + z$. It is always possible, because $t_1 = t_2^2 + t_2 + \zeta$, so $k(x, t_1, t_2) = k(x, t_2, \zeta)$. The new first distance is $\lambda'_1 = \operatorname{dist}(t_2, K_0) = -1$. Indeed, $\nu(\vartheta - c) < -1$ for $c \in K_0$ (Proposition 3.58.12 (3)) and $\nu(z) > 0$, so $\nu(t_2 - c) = \nu(\vartheta - c)$, and the values $\nu(t_2 - c'_N)$ increase to $-1$ (Proposition 3.58.12 (2)). For $z \in u_1k[[u_1]]$ as in Proposition 3.58.13, $\zeta \in \hat K_0$, so the generators $(t_2, \zeta)$ have the distances $-1$ and $\infty$, and Proposition 3.60.20 (3) gives $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2) = 3$. So $\hat N_2/N_2$ is not separable. For other $z$ nothing is known.

Status: a result of this project, with cited input Propositions 3.58.12 and 3.58.13. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

### Worked examples A, A', B and C

In Examples 3.60.37 and 3.60.38 we use the data of the examples above, and $k$ is countable, for example $k = \overline{\mathbb{F}}_2$.

**Example 3.60.37 (Example A).** Let $t_1 = u$, $B = u/x_2 = v^2$, $A = 0$, $C = 1$ and $\lambda_2 = 0$.

1. $N_1 = h(k(x, B))$ and $B \in H^2$. The values $\nu(x^{2\delta_i})$ are $2 - 2\sqrt2$, $8 - 6\sqrt2$, $42 - 30\sqrt2, \dots$, and they increase to $1 - \sqrt2$. So $\nu(B) = 2 - 2\sqrt2$, $\operatorname{acc}(B) = 1 - \sqrt2$, $B \notin \hat K_0$, and $\lambda_1 = 1$.
2. By Proposition 3.60.27 (1), $\delta = (1 - \sqrt2)/2$, and (S) holds.
3. $p\delta + (p - 1)\lambda_2 = 1 - \sqrt2 < 0 = \nu(C)$. The margin is $\sqrt2 - 1$, so the case is strict.
4. Take $\zeta_i = \eta_i$. Then $t_2 = t_\kappa = \sum_i\kappa_ix^{2\eta_i}$, and the values $\nu(x^{2\eta_i}) = -2/(p_i + q_i\sqrt2)$ are $2 - 2\sqrt2$, $14 - 10\sqrt2$, $82 - 58\sqrt2$, $478 - 338\sqrt2, \dots$, which increase to $0 = \lambda_2$.
5. The choice $\kappa = (1, 1, 1, \dots)$ lies in $X$, because then $t_\kappa = (u/x_1)^2 \in N_1$.
6. For $\kappa \notin X$ let $\tau = \sum_i\kappa_i^{1/2}x^{\eta_i}$, so $\tau^2 = t_2$, and $\theta = \tau + vt_2$. Then $\theta^2 = t_2 + Bt_2^2 = a$. The step $F'$ is immediate, in strict case (ii), under (T), not descended, and $F' = h(k(x, \theta, t_2))$ by Proposition 3.60.27 (2).
7. For every $B_0 \in N_1$, $\nu(B') < 1 - \sqrt2 < 0$, so the index in the proof of Proposition 3.60.28 is $2$.
8. $\operatorname{pdeg}(\hat N_2) = 4$, $\hat N_2/N_2$ is separable, and $F'$ is not dense over $N_2$ (Proposition 3.60.29).

Status: a result of this project, with full proofs in the cited statements. The numbers are a direct computation.

This statement is not in Lean.

*Proof.* (1) $u = x_2B$, and the values follow from $\nu(x^{2\delta_i}) = 1 - \sqrt2 - 1/(p_i + q_i\sqrt2)$. Lemma 3.54.10 (1) and (2) give the rest, with $\lambda_1 = \operatorname{acc}(u)$. (5) $u/x_1 = \sum_ix^{\eta_i}$. (7) $\nu(B') = 2\nu(v - B_0) < 2\delta$, and $\gamma_n < 0$. The other parts are the cited statements. $\square$

**Example 3.60.38 (Example A').** Keep the data of Example 3.60.37, with $\kappa \notin X$ and $\kappa_1 \ne 1$, and take $A = B^3 = v^6 \in N_1 \cap H^2$. Put $a_3 = B^3 + t_2 + Bt_2^2$, $\theta_3 = v^3 + \tau + vt_2$ and $L = h(k(x, t_2, a_3))$. Then $B \in L$, $N_2 = L$, and $F' = N_2(\theta_3) = h(k(x, \theta_3, t_2))$. So $F'$ is HR.

Status: a result of this project, with cited input fact (c) of Section 3.45 (Krasner). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* In characteristic $2$, $B$ is a root of $P(Y) = Y^3 + t_2^2Y + (t_2 + a_3) \in L[Y]$, and
$$P(Y) = (Y + B)(Y^2 + BY + B^2 + t_2^2).$$
Put $Y = BW$. If $\kappa_1 \ne 0$, then $t_2$ and $B$ have the same lowest exponent $(2, -2)$, and the residue of $t_2/B$ is $\kappa_1$. If $\kappa_1 = 0$, the residue is $0$. So the residue polynomial of $P(BW)/B^3$ is $W^3 + \kappa_1^2W + 1 + \kappa_1^2 = (W + 1)(W^2 + W + 1 + \kappa_1^2)$. The quadratic factor takes the value $(1 + \kappa_1)^2 \ne 0$ at $W = 1$. So the root $B$ is simple, $B$ is separable over $L$, and $\nu(B - B') = \nu(B) = 2 - 2\sqrt2$ for each other root $B'$ of $P$. The element $c = x^{(2, -2)} \in K_0 \subseteq L$ has $\nu(B - c) = \nu(x^{2\delta_2}) = 8 - 6\sqrt2 > 2 - 2\sqrt2$. Fact (c) of Section 3.45 gives $B \in L$. Then $L \supseteq h(k(x, B, t_2)) = N_2 \supseteq L$. Also $\theta_3^2 = a_3$, and $a_3 \notin N_2^2$ by Theorem 3.60.26 (3). Lemma 3.60.6 (4) with $z = (x, t_2)$ and $V = \theta_3$ gives the claim. $\square$

**Example 3.60.39 (Example B).** In Example 3.60.14, Setting B holds with $b = t_1 - x_1 = u^2$, $\vartheta = u$, $e = \varepsilon$, $\mu = 1 = \lambda_2$ and $s = \varepsilon^2$, with $\nu(s) = 2 = p\lambda_2$. Since $k(x, t_1) = k(x, b)$, the exchange is possible (Proposition 3.60.32). The new distances are $\lambda'_1 = \operatorname{acc}(t_2) = 1$ and $\lambda'_2 = \infty$, because $e \in \hat K_0$. So one exchange reaches the cell $(1, \infty)$, as in Example 3.60.14 (9).

Status: elementary, given Example 3.60.14 and Propositions 3.60.32 and 3.60.34.

This statement is not in Lean.

**Example 3.60.40 (Example C: $p$-degrees).** In all the examples, $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2)$.

- Example 3.60.14: the generators $(t_2, \varepsilon^2)$ have the distances $1$ and $\infty$, so $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2) = 3$ by Proposition 3.60.20 (3), although both distances are finite for $(t_1, t_2)$. Corollary 3.60.21 with $r = 1$, and Lemma 3.60.3 (5) with $u$, give the inseparability again.
- Example 3.60.15: $\lambda_1 = 1$ and $\lambda_2 = \infty$, so both numbers are $3$.
- Test 2 with $z \in u_1k[[u_1]]$: both numbers are $3$ (Remark 3.60.36).
- Examples 3.60.37 and 3.60.38: both numbers are $4$ (Proposition 3.60.29).

Status: elementary, given the cited statements.

This statement is not in Lean.

### What is open

The first open case is the following. It has $\kappa_1 = 1$, so the Krasner argument of Example 3.60.38 does not apply. Section 9.32 decides it (Theorems 9.32.12 and 9.32.13).

**Proposition 3.60.41 (the reduction of the first open case).** Keep the data of Example 3.60.37 with $\kappa \notin X$ and $\kappa_1 = 1$. Let $a_3$, $\theta_3$, $L$ and $P$ be as in Example 3.60.38, and $F' = N_2(\theta_3)$.

1. $a_3$ is in strict case (ii), (T) holds, $F' \subseteq H$ is immediate and not descended, $\hat N_2/N_2$ is separable, and $F'$ is not dense over $N_2$.
2. $\nu(B + t_2) = 8 - 6\sqrt2$. The other two roots of $P$ are $R_s$ and $R_b = B + R_s$, with $R_sR_b = (B + t_2)^2$, $\nu(R_s) = 14 - 10\sqrt2$ and $\nu(R_b) = 2 - 2\sqrt2$. So $\nu(B - R_b) = 14 - 10\sqrt2$ and $\nu(B - R_s) = 2 - 2\sqrt2$.
3. $R_s \in L$, $N_2 = L(B)$, and $[N_2 : L] \in \{1, 2\}$.
4. $B \in L$ if and only if $F' = h(k(x, \theta_3, t_2))$, if and only if $\operatorname{dist}(B, L) > 14 - 10\sqrt2$.
5. For $c \in K_0 \cup (t_2 + K_0)$, $\nu(B - c) < 1 - \sqrt2 < 14 - 10\sqrt2$. So these elements do not decide part 4.

Status: a result of this project, with cited input fact (c) of Section 3.45. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Theorem 3.60.26 and Proposition 3.60.29. (2) With $\kappa_1 = 1$, the terms with the exponent $(2, -2)$ cancel in $B + t_2 = \sum_{i \ge 2}x^{2\delta_i} + \sum_{i \ge 2}\kappa_ix^{2\eta_i}$, and the least value is $\nu(x^{2\delta_2}) = 8 - 6\sqrt2$. The other roots solve $Y^2 + BY + (B + t_2)^2 = 0$. The values $\nu(B) = 2 - 2\sqrt2$ and $\nu((B + t_2)^2) = 16 - 12\sqrt2$ satisfy $2\nu(B) < 16 - 12\sqrt2$, so the two roots have the values $2 - 2\sqrt2$ and $(16 - 12\sqrt2) - (2 - 2\sqrt2) = 14 - 10\sqrt2$. In characteristic $2$, $B - R_b = R_s$. (3) The three roots of $P$ are distinct. $R_s$ is the only root of $P$ with the value $14 - 10\sqrt2$. Since $L$ is henselian, the conjugates of $R_s$ over $L$ are roots of $P$ with the same value. So $R_s$ is separable over $L$ with no other conjugate, and $R_s \in L$. Then $B$ is a root of $P(Y)/(Y - R_s) \in L[Y]$. The field $L(B)$ is henselian and contains $k(x, B, t_2)$, so it contains $N_2$, and $L(B) \subseteq N_2$. (4) The first equivalence is Lemma 3.60.6 (4) with $z = (x, t_2)$ and $V = \theta_3$. If $\operatorname{dist}(B, L) > 14 - 10\sqrt2$, take $c \in L$ with $\nu(B - c) > \nu(B - R_b)$. The only possible conjugate of $B$ over $L$ other than $B$ is $R_b$, so fact (c) of Section 3.45 gives $B \in L$. (5) By Lemma 3.54.10 (2), $\nu(B - c) < \operatorname{acc}(B) = 1 - \sqrt2$ for $c \in K_0$. The terms of $t_2$ accumulate at $0$, so $\operatorname{acc}(B - t_2) = 1 - \sqrt2$ by Lemma 3.54.10 (5), and the same bound holds for $c \in t_2 + K_0$. Finally $1 - \sqrt2 \approx -0.4142 < 14 - 10\sqrt2 \approx -0.1421$. $\square$

**Question 3.60.42 (the first open case).** In Proposition 3.60.41, is $\operatorname{dist}(B, L) > 14 - 10\sqrt2$, that is, is $B \in h(k(x, t_2, a_3))$? Is $F'$ HR? More generally, let (T) hold, let $a$ be in strict case (ii), and let $F' \subseteq H$ be immediate and not descended, with no evident coordinate that keeps $(x, t_1)$ (Proposition 3.60.28) or $(x, t_2)$. Is $F'$ HR?

Status: open in general. The first case is decided in Section 9.32. There $B \notin L$ and $\operatorname{dist}(B, L) \le 14 - 10\sqrt2$ (Theorem 9.32.12), and $F'$ is HR with the coordinate $\theta_3 + x_1x_2^{-1}B$, of the form (a) of Proposition 9.24.28 (Theorem 9.32.13). The general part stays open. Proposition 9.32.16, part 3, gives its exact form for the untwisted candidates, and Proposition 9.32.15 excludes the untwisted candidates that keep $(x, t_1)$.

**Question 3.60.43 (the exchange).** In Setting B: can condition (ii) of Proposition 3.60.32 fail? If $\lambda'_2 < \infty$, what is the approximation type of $s$ over $N'_1$? If the new tower is again in Setting B, can the exchange repeat forever? Is one of the three differences $\lambda'_2 - p\lambda'_1$, $\lambda'_2 - p\lambda_2$ and $\lambda_2 - \lambda'_1$ of Remark 3.60.35 monotone along the exchanges? If (ii) fails, we have no candidate coordinate.

Status: open.

**Question 3.60.44 ($p$-degree and the invariant).** Does $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2)$ hold for every $N_2$ in Setting H? Equality is proved when $\operatorname{Inv}(N_2) = m$ (Proposition 3.60.20 (2)), when one distance is infinite for some generators (Proposition 3.60.20 (3)), for the fields of Theorem 3.60.26 (Proposition 3.60.29), and in Examples 3.60.14 and 3.60.15. Can the first two implications of Proposition 3.60.20 (4) be reversed? Does $\operatorname{pdeg}(\hat N_2) = m$ imply $N_2 \subseteq \hat K_0$?

Status: open.

**Question 3.60.45 (uncountable $k$).** Does Theorem 3.60.26 (2) hold for an uncountable algebraically closed field $k$? Is there an explicit $\kappa \notin X$ in Example 3.60.37, for example $\kappa = (0, 1, 1, \dots)$?

Status: open.

**Question 3.60.46 (the cell with an infinite second distance).** Let $\lambda_1 < \infty = \lambda_2$, and let $F'$ be a finite immediate extension of $N_2$. Is there $V \in F'$ with $F' \subseteq \widehat{k(x, V)}$? If so, the proof of Proposition 3.60.17 (1), with $V$ in place of $t_1$, gives HR($F'$) and M. Example 3.60.15 has such an element, $V = \theta$.

Status: answered: yes (Corollary 9.51.3).

### What this section does not prove

- It does not answer the HR question for the purely inseparable step at the second level in general. Its first open case, Question 3.60.42, is decided in Section 9.32 (Theorems 9.32.12 and 9.32.13). The general part of Question 3.60.42 stays open.
- It does not show that the exchange of Proposition 3.60.32 ends.
- It does not prove $\operatorname{pdeg}(\hat N_2) = \operatorname{Inv}(N_2)$ in general.
- It does not prove Theorem 3.60.26 for an uncountable $k$.
- It does not treat valuations of rank more than one, or residue fields that are not algebraically closed.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more. That problem is open.
- No statement of this section is in Lean.

### Status

- The proofs of all the statements are in this section, with the cited handbook statements and the quoted published results.
- A reader of the project who did not write this text checked the statements and the proofs in a line by line check, and found no false step. The research behind the section had its own line by line check, and the corrections of that check are in this text.
- No outside reader has read this section, and it is not published.
- Nothing in this section proves local uniformization in dimension 4 or more. The problem is open.
- The map has no nodes for the new statements yet.

### Notes and references

Henselian rationality is Definition 2.6.2. The question comes from the work of Knaf and Kuhlmann [KK09]. The tools of this section are the criterion of Lemma 3.60.5 for the even and odd parts, the lemma of Kaplansky (Lemma 3.58.3), and the index of [KV, Corollary 10.8]. The Pell pairs of the examples give supports with an accumulation point at an irrational value.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Used through Lemmas 3.58.3 and 3.58.4. We did not read [Kap42]. The numbers of its lemmas and theorems are those quoted in [KV].
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used for the notion of a henselian generated field. No proof of this section uses it.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Lemma 4.1 (with a proof in Lemma 3.60.7), Corollary 10.8 with its hypothesis (10.1) in Propositions 3.60.24 and 3.60.28, and Section 5 and Theorem 6.4 for comparison. We checked the wording against version 1 of the arXiv text. We did not check the proofs, and we did not check the numbering against the journal.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697 to 5727, arXiv 1003.5678. Used through (M1) of Section 3.55 in Lemma 3.60.13.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the field of Hahn series and its henselian property, and the density of a field of rank one in its henselization.
- [Mat] H. Matsumura, Commutative ring theory, Section 26. Used: MacLane's criterion, only to match Definition 3.60.1 (2) with the usual notion of a separable extension. We did not check the statement or its number in the source.
