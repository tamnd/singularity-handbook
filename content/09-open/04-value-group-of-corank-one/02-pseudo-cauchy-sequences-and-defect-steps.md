---
title: Pseudo Cauchy sequences and defect steps
nodes: []
sources: [Kap42, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Pseudo Cauchy sequences and defect steps

Sections 4.2 to 4.4 prove the dominant index theorem, Theorem 4.4.4. The theorem is about one Artin-Schreier defect step over the henselization $N = K(t)^h$, where $K = k(x_1, \dots, x_m)$ has a monomial valuation of rank one and $t$ is an element of the Hahn field at a finite distance from $K$. It says that a change of representative gives a representative $f_1(t)$ with the dominant index $1$. This section gives the setting, the results that we quote, and the lemmas on pseudo Cauchy sequences and defect steps that the proof uses. Section 4.3 gives the base changes and the Frobenius reduction. Section 4.4 gives the proof.

Each statement of this section is proved from the quoted results, Theorems 4.2.5 to 4.2.11, and from the statements before it. Lemmas 4.2.12 and 4.2.13 are elementary, and we prove them.

### Setting

Let $p$ be a prime, and let $k$ be an algebraically closed field of characteristic $p$. Let $m \ge 1$ and $x = (x_1, \dots, x_m)$. We give the variables real values $\nu(x_1), \dots, \nu(x_m) > 0$ that are linearly independent over $\mathbb{Q}$, and we put $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i) \subset \mathbb{R}$. For $\gamma = \sum_ia_i\nu(x_i)$ with $a_i \in \mathbb{Q}$ we write $x^\gamma = x_1^{a_1}\cdots x_m^{a_m}$. The exponents $a_i$ are unique, because the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. For $m = 1$ the group $\Gamma$ is discrete, so a well ordered subset of $\Gamma$ has finitely many points below each real number, and $\operatorname{acc}(w) = \infty$ for each $w \in H$. By Lemma 4.2.15 (2), no element of $H$ then has a finite distance to $K$. So the setting has content only for $m \ge 2$.

**Definition 4.2.1 (monomial bases and their Hahn fields).** A *monomial base* is a field $K_0 = k(z_1, \dots, z_m)$ with $z_i = x^{\gamma_i}$, where $\gamma_1, \dots, \gamma_m$ are positive real numbers that form a basis of a group $\Gamma_0 \subseteq \mathbb{Q}\Gamma$ with $\Gamma \subseteq \Gamma_0$. Its *Hahn field* $H_0 = k((x^{\Gamma_0}))$ is the field of the formal sums $w = \sum_\delta w_\delta x^\delta$ with $w_\delta \in k$ and a well ordered support $\operatorname{supp}(w) \subseteq \Gamma_0$, with the valuation $\nu(w) = \min\operatorname{supp}(w)$. The field $K_0$ is a subfield of $H_0$, and on $K_0$ the valuation $\nu$ is the monomial valuation: distinct monomials in $z$ have distinct values. We use three monomial bases. The first is $K = k(x)$ with $\Gamma_0 = \Gamma$ and $H = k((x^\Gamma))$. The second is $K' = k(x^{\Gamma'})$ for the group $\Gamma' = \Gamma + \mathbb{Z}\lambda$, where $\lambda$ is the distance of the coordinate $t$ below. We use $K'$ only when $\lambda \in \mathbb{Q}\Gamma$. Then $\Gamma'$ contains $\Gamma$ with a finite index, and Corollary 4.3.2 (2) shows that $K'$ is a monomial base. The third is $K_E = k(y)$ with $y_i = x_i^{1/p^E}$ and $\Gamma_E = p^{-E}\Gamma$.

This statement is not in Lean.

Let $\Omega$ be an algebraic closure of $H$. The field $H$ is henselian (Theorem 4.2.7), so $\nu$ has exactly one extension to $\Omega$ (Theorem 4.2.11 (4)), and we use this extension. The Hahn fields $H' = k((x^{\Gamma'})) = H(x^\lambda)$, for $\lambda \in \mathbb{Q}\Gamma$, and $H_E = k((x^{\Gamma_E})) = H(y)$ are finite extensions of $H$. So they embed into $\Omega$ over $H$. Their Hahn valuation is the unique extension of $\nu$ from the henselian field $H$, so each such embedding keeps $\nu$. We take them inside $\Omega$. Each field below lies in $\Omega$. For a subfield $L \subseteq \Omega$, $L^h$ is the henselization of $L$ inside $\Omega$ (Theorem 4.2.11). Each algebraic extension of a henselian field is taken inside $\Omega$, so the valuation on it is unique.

**Definition 4.2.2 (distance, accumulation point, odd elements).** For $w \in \Omega$ and a subfield $L \subseteq \Omega$, the *distance* of $w$ to $L$ is $\operatorname{dist}(w, L) = \sup\{\nu(w - b) : b \in L\} \in \mathbb{R} \cup \{\infty\}$. For $w \in H_0$, $\operatorname{acc}(w)$ is the least real number that is a limit of a strictly increasing sequence of points of $\operatorname{supp}(w)$, and $\operatorname{acc}(w) = \infty$ if there is no such number. The least number exists. A well ordered set has no strictly decreasing infinite sequence, so each accumulation point of $\operatorname{supp}(w)$ is such a limit. So these limits form the derived set of $\operatorname{supp}(w)$, which is closed and bounded below by $\nu(w)$. For $c \in \mathbb{R}$ we put $w_{<c} = \sum_{\delta < c}w_\delta x^\delta$. An element $w \in H_0$ is *odd* if $\operatorname{supp}(w) \cap p\Gamma_0 = \emptyset$.

This statement is not in Lean.

Let $\wp(X) = X^p - X$. For a polynomial $h$, the Hasse derivatives $h^{[j]}$ are defined by $h(S + Z) = \sum_{j \ge 0}h^{[j]}(S)Z^j$. They satisfy $(h^{[a]})^{[b]} = \binom{a + b}{a}h^{[a + b]}$. This follows if we expand $h(S + Z_1 + Z_2)$ in two ways and compare the coefficients of $Z_1^aZ_2^b$.

### The coordinate

We fix $t \in H$ with $\lambda = \operatorname{dist}(t, K) < \infty$. By Lemma 4.2.15 (2), $\lambda = \operatorname{acc}(t)$, and the supremum is not attained. We fix a sequence $(a_r)_{r \ge 0}$ in $K$ such that $\gamma_r = \nu(t - a_r)$ increases strictly to $\lambda$, and we put $u_r = t - a_r$. Let $N = K(t)^h$. Since $H$ is henselian, $N \subseteq H$. So $N$ has the value group $\Gamma$ and the residue field $k$.

The distance $\lambda$ need not lie in $\mathbb{Q}\Gamma$. For example, let $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, which is dense in $\mathbb{R}$. Take $\delta_j \in \Gamma$ that increase strictly to $\sqrt3$, and put $t = \sum_jx^{\delta_j}$. Then Lemma 4.2.15 (2) gives $\operatorname{dist}(t, K) = \operatorname{acc}(t) = \sqrt3$, and $\sqrt3 \notin \mathbb{Q}\Gamma = \mathbb{Q} + \mathbb{Q}\sqrt2$. This is why the results that use $K'$ first prove that $\lambda \in \mathbb{Q}\Gamma$.

**Definition 4.2.3 (admissible pairs and dominant indices).** An *admissible pair* is a pair $(K_0, s)$ of a monomial base $K_0$ and an element $s \in \Omega$ such that $\operatorname{dist}(s, K_0) < \infty$ and the supremum is not attained. For an admissible pair we fix a sequence $(a_r)$ in $K_0$ such that $\gamma_r = \nu(s - a_r)$ increases strictly to $\delta = \operatorname{dist}(s, K_0)$. For $h \in K_0^h[T]$ and $j \ge 1$ we put $\beta_j(h) = \nu(h^{[j]}(s))$, which is $\infty$ if $h^{[j]} = 0$, and $\lambda_{h(s)} = \operatorname{dist}(h(s), K_0)$. If $h$ is not constant, the *dominant set* is
$$M(h) = \{j \ge 1 : \beta_j(h) + j\delta = \min_{i \ge 1}(\beta_i(h) + i\delta)\},$$
and the *dominant index* is $J(h) = \max M(h)$. If the base or the element is not clear from the text, we say it. For $s = t$ and $K_0 \in \{K, K_E\}$, and also for $K_0 = K'$ when $\lambda \in \mathbb{Q}\Gamma$, the numbers $\delta = \lambda$, $\beta_j$, $\lambda_{h(t)}$ and the set $M(h)$ do not depend on the base (Corollary 4.3.2, parts 1 and 2). So we write $\beta_j$, $M(f)$, $J(f)$ and $\lambda_g$ with no base.

This statement is not in Lean.

**Definition 4.2.4 (defect steps and representatives).** Let $L \subseteq \Omega$ be a henselian field. A *defect step* over $L$ is a field $L(\theta)$ with $\wp(\theta) = g \in L$, $[L(\theta) : L] = p$, and $L(\theta)/L$ immediate. We also say that $\wp(\theta) = g$ is a defect step over $L$. A *representative* of the step is an element $g - \wp(c)$ with $c \in L$. Each representative defines the same field $L(\theta - c) = L(\theta)$. Over $N$ we write $F^h = N(\theta)$, and a *polynomial representative* is a polynomial $f \in K^h[T]$ with $f(t) = g - \wp(c)$ for some $c \in N$.

This statement is not in Lean.

### Quoted results

We use the following results without proof. We give them in the form that we use, and we say where we use them.

**Theorem 4.2.5 (algebraic maximality; Kuhlmann).** Let $K_0$ be a monomial base. Then $K_0^h$ is algebraically maximal: it has no proper immediate algebraic extension.

This is the form that we use of the generalized stability theorem of Kuhlmann [Kuh10, Theorem 1.1], which is also Theorem 5.1 of F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135. That theorem says: if $F/K$ is a valued function field without transcendence defect and $K$ is a defectless field, then $F$ is a defectless field. Theorem 2.3 of The defect says that a valued field is defectless if and only if its henselization is defectless. We apply this to $K_0$ over $k$. The field $K_0 = k(z_1, \dots, z_m)$ is a function field of transcendence degree $m$ over $k$. Its value group $\Gamma_0$ has the rational rank $m$, because $\gamma_1, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$, and its residue field is $k$. So $K_0/k$ has no transcendence defect. The field $k$ with the trivial valuation is defectless. So $K_0$ is defectless, and $K_0^h$ is defectless. If $L/K_0^h$ is finite and immediate, then $[L : K_0^h] = d\,e\,f$ with $e = f = 1$, and the defect $d$ is $1$. So $L = K_0^h$. An immediate algebraic extension is the union of its finite subextensions, and these are immediate, so it is $K_0^h$ too. We use the theorem in Lemmas 4.2.23 and 4.2.30 (1) and (3), in Lemma 4.2.28 through Lemma 4.2.23, in Corollary 4.3.11 (2), and in Proposition 4.4.5.

Status: known ([Kuh10, Theorem 1.1], and Theorems 2.3 and 5.1 of The defect). We do not reproduce the proofs.

This statement is not in Lean.

**Theorem 4.2.6 (Kaplansky).** Let $L$ be a valued field, and let $(a_r)_{r \ge 0}$ be a pseudo Cauchy sequence in $L$: $\nu(a_{r''} - a_{r'}) > \nu(a_{r'} - a_r)$ for $r < r' < r''$. Assume that there is $P \in L[X]$ such that $\nu(P(a_r))$ is not eventually constant, and that $(a_r)$ has no limit in $L$. Then $L$ has a proper immediate algebraic extension.

Here an element $b$ is a limit of $(a_r)$ if $\nu(b - a_r) = \nu(a_{r + 1} - a_r)$ for each large $r$. The form used is [Kap42, Theorem 3] together with the lemma of the same paper that $\nu(P(a_r))$ is eventually constant or eventually strictly increasing, for each pseudo Cauchy sequence and each polynomial $P$. Kaplansky calls the sequence of algebraic type if $\nu(P(a_r))$ is eventually increasing for some $P$. By the lemma, this is the same as our condition. The extension is proper. Kaplansky's Theorem 3 gives it as $L(a)$, where $a$ is a root of a polynomial $q$ of least degree such that $\nu(q(a_r))$ is not eventually constant. If $q$ had the degree 1, its root $b$ would lie in $L$, and $\nu(b - a_r)$ would not be eventually constant. Then $b$ would be a limit of $(a_r)$ in $L$, and the hypothesis excludes this. So $q$ has a degree at least 2, and $q$ is irreducible because its degree is least. So $a \notin L$. The sequences of [Kap42] are indexed by well ordered sets with no last element, so sequences indexed by $\mathbb{N}$ are included. We use the theorem in Lemma 4.2.23.

Status: known ([Kap42, Theorem 3]). We do not reproduce the proof.

This statement is not in Lean.

**Theorem 4.2.7 (the Hahn field is henselian).** For each monomial base $K_0$, the Hahn field $H_0 = k((x^{\Gamma_0}))$ is henselian.

Krull proved that the Hahn field is a maximal valued field (W. Krull, Allgemeine Bewertungstheorie, J. reine angew. Math. 167 (1932), 160-196), and a maximal valued field is henselian. We use only that $H_0$ is henselian, to put the henselizations inside the Hahn fields: in the setting and in Lemmas 4.2.23 and 4.2.28. We prove the existence of the limits that we need in Lemma 4.2.17, so we do not use the maximality itself.

Status: known (Krull, see above). We do not reproduce the proof.

This statement is not in Lean.

**Theorem 4.2.8 (Hensel's lemma).** Let $L$ be henselian with the valuation ring $\mathcal{O}$, and let $P \in \mathcal{O}[X]$ be monic. Each simple root of the reduction $\bar P$ in the residue field lifts to a root of $P$ in $\mathcal{O}$.

We use it in Lemma 4.2.19.

Status: known. It is one of the equivalent forms of the definition of a henselian field.

This statement is not in Lean.

**Theorem 4.2.9 (Krasner's lemma).** Let $L$ be henselian, and let $\alpha$ be separable algebraic over $L$, with the unique extension of $\nu$. If $b \in L$ and $\nu(b - \alpha) > \nu(\alpha' - \alpha)$ for each conjugate $\alpha' \ne \alpha$ of $\alpha$ over $L$, then $\alpha \in L$.

We use it in Lemma 4.2.32.

Status: known (A. J. Engler and A. Prestel, Valued Fields, Springer, 2005, Section 4.1). We do not reproduce the proof.

This statement is not in Lean.

**Theorem 4.2.10 (the fundamental inequality).** Let $L'/L$ be a finite extension of valued fields, with an extension of $\nu$. Then $e(L'/L)f(L'/L) \le [L' : L]$.

We use it in Lemma 4.3.4.

Status: known (Engler and Prestel, Section 3.3). We do not reproduce the proof.

This statement is not in Lean.

**Theorem 4.2.11 (henselization).**

1. Each valued field $L \subseteq \Omega$ has a henselization $L^h \subseteq \Omega$. It lies in each henselian subfield of $\Omega$ that contains $L$, and it is unique up to a unique valued isomorphism over $L$. So a valued isomorphism $L \to L_1$ extends uniquely to a valued isomorphism $L^h \to L_1^h$.
2. The extension $L^h/L$ is immediate.
3. If $\nu$ has rank one, then $L^h$ lies in the completion of $L$, so $L$ is dense in $L^h$.
4. An algebraic extension of a henselian field is henselian, and the valuation extends uniquely to it.

We use the theorem in many places. We use part 3 in Lemmas 4.2.15 (5), 4.2.20 (5), 4.2.23, 4.2.28 and 4.2.29.

Status: known (Engler and Prestel, Chapter 5 for the henselization and Section 2.4 for the completion). We do not reproduce the proofs.

This statement is not in Lean.

**Lemma 4.2.12 (radicals).** Let $L \subseteq \Omega$ be a field, let $\gamma \in \mathbb{Q}\Gamma$, and let $d \ge 1$ with $x^{d\gamma} \in L$. Then $[L(x^\gamma) : L] \le d$.

*Proof.* The element $x^\gamma$ is a root of $Z^d - x^{d\gamma} \in L[Z]$. $\square$

We use it in Lemma 4.3.4, together with Theorem 4.2.10.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.13 (Lucas).** For $a = \sum_ia_ip^i$ and $b = \sum_ib_ip^i$ with digits in $\{0, \dots, p - 1\}$, we have $\binom ab \equiv \prod_i\binom{a_i}{b_i} \pmod p$. So:

1. $\binom{p^n}{j} \equiv 0$ for $n \ge 0$ and $0 < j < p^n$.
2. $\binom{pi}{j} \equiv 0$ if $p \nmid j$, and $\binom{pi}{pl} \equiv \binom il$.
3. If $j = j'p^e$ with $p \nmid j'$, then $\binom j{p^e} \equiv j' \not\equiv 0$.

*Proof.* In $\mathbb{F}_p[Z]$ we have $(1 + Z)^{p^i} = 1 + Z^{p^i}$. So $(1 + Z)^a = \prod_i(1 + Z^{p^i})^{a_i}$. Each $c \le a$ has one expansion in base $p$, so the coefficient of $Z^b$ on the right is $\prod_i\binom{a_i}{b_i}$, with $\binom{a_i}{b_i} = 0$ if $b_i > a_i$. This gives the formula. For (1), $j$ has a nonzero digit at a place below $n$, where $p^n$ has the digit $0$. For (2), $pi$ has the digit $0$ at the place $0$, and $j$ does not if $p \nmid j$; the digits of $pi$ and $pl$ are those of $i$ and $l$, moved by one place. For (3), the digits of $j$ below $e$ are $0$, and the digit at $e$ is $j' \bmod p \ne 0$, while $p^e$ has the digit $1$ at $e$ only. So $\binom j{p^e} \equiv \binom{j' \bmod p}{1} \equiv j'$. $\square$

We use it in Lemmas 4.2.27 and 4.3.5 (3), in Theorem 4.4.4 and in Proposition 4.4.5.

Status: known (Lucas's theorem). We give the standard proof.

This statement is not in Lean.

### Basic lemmas

In this subsection $K_0$ is a monomial base with the group $\Gamma_0$ and the Hahn field $H_0$.

**Lemma 4.2.14 (supports of the elements of $K_0$).** Let $b \in K_0$. For each $c \in \mathbb{R}$ the set $\operatorname{supp}(b) \cap (-\infty, c)$ is finite.

*Proof.* A polynomial in $z$ has a finite support. Let $Q$ be a nonzero polynomial. Write $Q = \alpha x^\gamma(1 - q)$ with $\alpha \in k^\times$, $x^\gamma$ the monomial of least value, and $q$ a finite sum of monomials of positive values $\delta_1, \dots, \delta_n$. Then $1/Q = \alpha^{-1}x^{-\gamma}\sum_{l \ge 0}q^l$ in $H_0$. The support of $\sum_lq^l$ lies in the monoid generated by $\delta_1, \dots, \delta_n$. An element of this monoid with a value below $c$ is a sum of at most $c/\min_i\delta_i$ generators, so there are finitely many of them. So the sum converges in $H_0$. A point $\delta$ of the monoid lies in the support of $q^l$ only if $l \le \delta/\min_i\delta_i$, so the coefficient of $x^\delta$ in $\sum_lq^l$ is a finite sum. The support of $\sum_lq^l$ has finitely many points below each $c$, so it is well ordered. For each $\delta$ and each $L > \delta/\min_i\delta_i$, the coefficient of $x^\delta$ in $(1 - q)\sum_lq^l$ is the coefficient of $x^\delta$ in $(1 - q)\sum_{l \le L}q^l = 1 - q^{L + 1}$, and this is the coefficient of $x^\delta$ in $1$. So $(1 - q)\sum_lq^l = 1$. A product $P \cdot (1/Q)$ with a polynomial $P$ has the same property. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.15 (accumulation points and distance).** Let $w \in H_0$.

1. A well ordered set $S \subset \mathbb{R}$ such that $S \cap (-\infty, c]$ is infinite has an accumulation point at most $c$, and each accumulation point of $S$ is a limit of a strictly increasing sequence of points of $S$. So if $c < \operatorname{acc}(w)$, then $\operatorname{supp}(w) \cap (-\infty, c]$ is finite, and if $\operatorname{acc}(w) < \infty$, then $\operatorname{supp}(w) \cap (\operatorname{acc}(w) - \epsilon, \operatorname{acc}(w))$ is infinite for each $\epsilon > 0$.
2. $\operatorname{dist}(w, K_0) = \operatorname{acc}(w)$. If this number is finite, the supremum is not attained.
3. $\operatorname{acc}(w^p) = p\operatorname{acc}(w)$, and $\operatorname{acc}(x^\gamma w) = \gamma + \operatorname{acc}(w)$ for $\gamma \in \Gamma_0$.
4. $\operatorname{dist}(u + v, K_0) \ge \min(\operatorname{dist}(u, K_0), \operatorname{dist}(v, K_0))$, with equality if the two distances differ. This holds for $u, v \in \Omega$.
5. $K_0$ is dense in $K_0^h$. So $\operatorname{dist}(u, K_0) = \operatorname{dist}(u, K_0^h)$ for $u \in \Omega$, each element of $K_0^h \cap H_0$ has $\operatorname{acc} = \infty$, and $\operatorname{dist}(cu, K_0) = \nu(c) + \operatorname{dist}(u, K_0)$ for $c \in K_0^h \setminus \{0\}$.

*Proof.* (1) An infinite well ordered set contains a strictly increasing sequence. If the set lies in $[\min S, c]$, the sequence converges to a point at most $c$. A strictly decreasing sequence of points of $S$ is finite, so an accumulation point is approached from below. (2) Let $c < \operatorname{acc}(w)$. By (1), $w_{<c}$ is a finite sum of monomials, so $w_{<c} \in K_0$, and $\nu(w - w_{<c}) \ge c$. So $\operatorname{dist}(w, K_0) \ge \operatorname{acc}(w)$. Let $\alpha = \operatorname{acc}(w) < \infty$, and let $b \in K_0$ with $\nu(w - b) \ge \alpha$. Then $b$ and $w$ have the same terms below $\alpha$, so $\operatorname{supp}(b) \cap (-\infty, \alpha)$ is infinite by (1). This contradicts Lemma 4.2.14. So $\nu(w - b) < \alpha$ for each $b \in K_0$. (3) We have $\operatorname{supp}(w^p) = p\operatorname{supp}(w)$ and $\operatorname{supp}(x^\gamma w) = \gamma + \operatorname{supp}(w)$. (4) The ultrametric inequality gives the first claim. Let $\operatorname{dist}(u, K_0) < \operatorname{dist}(v, K_0)$, and take $b_v \in K_0$ with $\nu(v - b_v) > \operatorname{dist}(u, K_0)$. Then $\nu(u - (b - b_v)) \ge \min(\nu(u + v - b), \nu(v - b_v)) > \operatorname{dist}(u, K_0)$ for each $b \in K_0$ with $\nu(u + v - b) > \operatorname{dist}(u, K_0)$, which is impossible because $b - b_v \in K_0$. So there is no such $b$, and $\operatorname{dist}(u + v, K_0) \le \operatorname{dist}(u, K_0)$. (5) Theorem 4.2.11 (3) gives the density, and the density gives the equality of the two distances. For $w \in K_0^h \cap H_0$ the distance is $\infty$, so (2) gives $\operatorname{acc}(w) = \infty$. For $c \ne 0$ in $K_0^h$, $\nu(cu - b) = \nu(c) + \nu(u - b/c)$, and $b/c$ runs through $K_0^h$ when $b$ does. $\square$

This is Lemma 3.54.10 in another form.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.16 (small accumulation).** If $w \in H_0$ and $\operatorname{acc}(w) > 0$, then $\operatorname{supp}(w) \cap (-\infty, 0]$ is finite.

*Proof.* Lemma 4.2.15 (1) with $c = 0$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.17 (limits in a Hahn field).** Let $(b_s)_{s \ge 0}$ be a sequence in $H_0$ such that $\epsilon_s = \nu(b_{s + 1} - b_s)$ increases strictly. Then there is $b \in H_0$ with $\nu(b - b_s) \ge \epsilon_s$ for each $s$.

*Proof.* For $s' > s$ we have $\nu(b_{s'} - b_s) = \epsilon_s$, so $b_{s'}$ and $b_s$ have the same coefficients below $\epsilon_s$. Let $b_\delta$ be the common coefficient at $\delta$ of the $b_s$ with $\epsilon_s > \delta$, and let $b_\delta = 0$ if $\delta \ge \sup_s\epsilon_s$. A strictly decreasing sequence in $\operatorname{supp}(b)$ starts at some $\delta_1 < \epsilon_{s_1}$, and then it lies in the well ordered set $\operatorname{supp}(b_{s_1})$. So $\operatorname{supp}(b)$ is well ordered, $b \in H_0$, and $\nu(b - b_s) \ge \epsilon_s$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.18 (the $p$-basis).** Let $L$ be a separable algebraic extension of $K_0$ with the value group $\Gamma_0$, for example $L = K_0^h$. Then $L = \bigoplus_{a \in \{0, \dots, p - 1\}^m}z^aL^p$, and $\nu(\sum_az^aw_a^p) = \min_a\nu(z^aw_a^p)$. In particular each $C \in L$ is $C = \varphi^p + C'$ with $\varphi \in L$ and $C' = \sum_{a \ne 0}z^aw_a^p$, and $\nu(\varphi^p) \ge \nu(C)$, $\nu(C') \ge \nu(C)$. If $\nu(C) \notin p\Gamma_0$, then $\nu(C') = \nu(C)$. If $L \subseteq H_0$, then $C'$ is odd.

*Proof.* The field $k$ is perfect, so $K_0 = \bigoplus_az^aK_0^p$. The field $K_0L^p$ lies between $K_0$ and $L$. The field $L$ is purely inseparable over it, because $L^p \subseteq K_0L^p$, and separable over it, because $L/K_0$ is separable. So $L = K_0L^p = \sum_az^aL^p$. The value $\nu(z^aw^p)$ lies in $\sum_ia_i\gamma_i + p\Gamma_0$, and these classes are pairwise distinct, because $\gamma_1, \dots, \gamma_m$ is a basis of $\Gamma_0$. So the values of the nonzero terms are pairwise distinct, the value of the sum is the minimum, and the sum is direct. If $L \subseteq H_0$, the support of $z^aw_a^p$ lies in $\sum_ia_i\gamma_i + p\Gamma_0$, which does not meet $p\Gamma_0$ for $a \ne 0$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.19 (Artin-Schreier roots of integral elements).** Let $L$ be henselian with the residue field $k$. If $\nu(w) \ge 0$, then $w \in \wp(L)$.

*Proof.* The reduction of $X^p - X - w$ is $X^p - X - \bar w$. Its derivative is $-1$, so all its roots in $k$ are simple, and it has roots in $k$ because $k$ is algebraically closed. Theorem 4.2.8 lifts a root to a root in $L$. $\square$

We state this lemma here because Lemma 4.2.20 (5) uses it. It depends only on Theorem 4.2.8.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.20 (the reduction).** For $w \in H_0$ put
$$R(w) = \sum_{\delta \in \Gamma_0,\ \delta < 0,\ \delta \notin p\Gamma_0}\Big(\sum_{n \ge 0}w_{p^n\delta}^{1/p^n}\Big)x^\delta.$$
1. $R(w) \in H_0$ is well defined, and $R$ is additive.
2. $\nu(R(w)) \ge \nu(w)$, so $R(w) = 0$ if $\nu(w) \ge 0$. The support of $R(w)$ lies in $(-\infty, 0) \setminus p\Gamma_0$.
3. If $w$ is odd, then $R(w) = w_{<0}$.
4. If $\operatorname{supp}(w) \cap (-\infty, 0)$ is finite, then $R(w)$ has a finite support.
5. For $a \in K_0^h \cap H_0$, $R(a)$ has a finite support, and $a - R(a) \in \wp(K_0^h)$.

*Proof.* (1) For a fixed $\delta < 0$, $p^n\delta \to -\infty$, and $\operatorname{supp}(w)$ has a least element, so the inner sum is finite. A point of $\operatorname{supp}(R(w))$ lies in $p^{-n}(\operatorname{supp}(w) \cap (-\infty, 0))$ for some $n$, and this set lies in $[\nu(w)/p^n, 0)$. A strictly decreasing sequence in $\operatorname{supp}(R(w))$ lies below its first term $\delta_1 < 0$, so it meets only the finitely many sets with $\nu(w)/p^n \le \delta_1$, and each of them is well ordered. So the support is well ordered. The map is additive because $u \mapsto u^{1/p^n}$ is additive on $k$. (2) If $\delta < \nu(w)$ and $\delta < 0$, then $p^n\delta \le \delta < \nu(w)$, so all the coefficients vanish. (3) For odd $w$ and $n \ge 1$, the point $p^n\delta \in p\Gamma_0$ is not in the support. (4) Only the finitely many $\delta = \epsilon/p^n$ with $\epsilon$ in the finite negative support can occur. (5) By Theorem 4.2.11 (3) take $a' \in K_0$ with $\nu(a - a') > 0$. Then $R(a) = R(a') + R(a - a') = R(a')$ by (1) and (2), and $R(a')$ has a finite support by Lemma 4.2.14 and (4). Write $a'_{<0} = \sum_{\epsilon \in S}c_\epsilon x^\epsilon$ with $S$ finite. It lies in $K_0$. Each $\epsilon \in S$ is $\epsilon = p^n\delta$ with $n \ge 0$ and $\delta \in \Gamma_0 \setminus p\Gamma_0$ ($n$ and $\delta$ are unique because $\Gamma_0$ is free of finite rank). A telescoping sum gives $c_\epsilon x^\epsilon - c_\epsilon^{1/p^n}x^\delta = \sum_{i = 1}^n\wp(c_\epsilon^{1/p^i}x^{\epsilon/p^i})$, with $x^{\epsilon/p^i} \in K_0$. We add these equations over $\epsilon \in S$ and get $a'_{<0} - R(a') \in \wp(K_0)$. The element $a - a'_{<0}$ has a value at least $0$, so it lies in $\wp(K_0^h)$ by Lemma 4.2.19. $\square$

This is Lemma 3.54.7 in another form.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.21 (Artin-Schreier polynomials).**

1. Over a field $L$ of characteristic $p$, the polynomial $X^p - X - w$ is irreducible or it splits into linear factors. Its roots are $\vartheta + i$ with $i \in \mathbb{F}_p$.
2. If $\nu(z) < 0$, then $\nu(\wp(z)) = p\nu(z)$. If $\nu(z) \ge 0$, then $\nu(\wp(z)) \ge 0$.
3. If $L_1/L$ is immediate and $z \in L_1 \setminus L$, then the set $\{\nu(z - b) : b \in L\}$ has no largest element.

*Proof.* (1) If one root lies in $L$, all the roots lie in $L$. If $\vartheta \notin L$, a monic factor of degree $0 < n < p$ over $L$ has the coefficient $-(n\vartheta + i_0)$ at $X^{n - 1}$ for some $i_0 \in \mathbb{F}_p$, so $\vartheta \in L$. This is a contradiction. (2) This is clear from the values of $z^p$ and $z$. (3) If $\nu(z - b)$ were the largest, take $b' \in L$ with the same value and the same residue as $z - b$, which exists because $L_1/L$ is immediate. Then $\nu(z - b - b') > \nu(z - b)$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

### Sequences of transcendental type

**Lemma 4.2.22 (the core lemma of Kaplansky).** Let $L$ be a valued field, and let $(a_r)$ be a sequence in $L$. Let $z$ be an element of an extension such that $\gamma_r = \nu(z - a_r)$ increases strictly. Assume that for each nonzero $P \in L[X]$ the value $\nu(P(a_r))$ is eventually constant. Then for each nonzero $P \in L[X]$ we have $P(z) \ne 0$, and $\nu(P(z))$ is the eventual value of $\nu(P(a_r))$. Also, with $\beta_i(P) = \nu(P^{[i]}(z))$, we have $\nu(P(z) - P(a_r)) = \min_{i \ge 1}(\beta_i(P) + i\gamma_r)$ for large $r$, and this value increases strictly in $r$ if $P$ is not constant.

*Proof.* We use induction on $\deg P$. Constants are clear. For $i \ge 1$, $P^{[i]}$ has a smaller degree, so $\nu(P^{[i]}(a_r)) = \beta_i(P)$ for large $r$ if $P^{[i]} \ne 0$. The Taylor formula at $a_r$ is $P(z) - P(a_r) = \sum_{i \ge 1}P^{[i]}(a_r)(z - a_r)^i$. For large $r$ the terms have the values $\beta_i + i\gamma_r$. Affine functions of $\gamma$ with distinct slopes agree at one point at most, and $\gamma_r$ increases strictly, so for large $r$ these values are pairwise distinct and one index gives the minimum. So $\psi_r = \nu(P(z) - P(a_r)) = \min_i(\beta_i + i\gamma_r)$ increases strictly for large $r$. If $\psi_r < \nu(P(z))$ for infinitely many $r$, then $\nu(P(a_r)) = \psi_r$ for these $r$, and this is not eventually constant. So $\psi_r \ge \nu(P(z))$ for large $r$. Equality holds for one $r$ at most, because $\psi_r$ increases strictly. So $\psi_r > \nu(P(z))$ for large $r$, and $\nu(P(a_r)) = \nu(P(z))$. If $P(z) = 0$, then $\nu(P(a_r)) = \psi_r$ for large $r$, and again this is not eventually constant. $\square$

Status: elementary. It is the method of [Kap42]. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Lemma 4.2.23 (transcendental type).** Let $(K_0, s)$ be an admissible pair with $\delta = \operatorname{dist}(s, K_0)$, and let $(a_r)$ be any sequence in $K_0$ such that $\nu(s - a_r)$ increases strictly to $\delta$. Then $(a_r)$ is a pseudo Cauchy sequence in $K_0^h$ with no limit in $K_0^h$, and for each nonzero $P \in K_0^h[X]$ the value $\nu(P(a_r))$ is eventually constant.

*Proof.* Put $\gamma_r = \nu(s - a_r)$. Then $\nu(a_{r + 1} - a_r) = \gamma_r$, because $\gamma_{r + 1} > \gamma_r$, so the sequence is pseudo Cauchy. If $b \in K_0^h$ is a limit, then $\nu(b - a_r) = \gamma_r$ for large $r$, so $\nu(s - b) \ge \delta$. By the density (Lemma 4.2.15 (5)) there is $b' \in K_0$ with $\nu(b - b') > \delta$, so $\nu(s - b') \ge \delta$, and the supremum is attained. This contradicts the admissibility. So there is no limit in $K_0^h$. The field $K_0^h$ is algebraically maximal (Theorem 4.2.5). So Theorem 4.2.6 shows that $\nu(P(a_r))$ is eventually constant for each nonzero $P$. $\square$

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1] (Theorems 4.2.5 and 4.2.6). The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

**Corollary 4.2.24 (values at an admissible element).** Let $(K_0, s)$ be admissible, and let $P \in K_0^h[X]$ be nonzero. Then $\nu(P(s))$ is the eventual value of $\nu(P(a_r))$. In particular, $s$ is transcendental over $K_0^h$.

*Proof.* Lemma 4.2.23, and Lemma 4.2.22 with $L = K_0^h$ and $z = s$. $\square$

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]. The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

**Lemma 4.2.25 (Hasse derivatives along the sequence).** Let $(K_0, s)$ be admissible, and let $h \in K_0^h[X]$ be not constant. Then $\nu(h^{[j]}(a_r)) = \beta_j(h)$ for large $r$ and each $j$ with $h^{[j]} \ne 0$. For large $r$, $\nu(h(s) - h(a_r)) = \phi_h(\gamma_r)$ with $\phi_h(\gamma) = \min_{i \ge 1}(\beta_i(h) + i\gamma)$, and this value increases strictly. In particular, for each $j$, $\nu(h^{[j]}(s) - h^{[j]}(a_r))$ increases strictly in $r$ for large $r$, and it is larger than $\beta_j(h)$ for large $r$.

*Proof.* Lemma 4.2.23 shows that Lemma 4.2.22 applies with $L = K_0^h$ and $z = s$. Lemma 4.2.22 for $h^{[j]}$ and for $h$ gives the first two claims. For the last claim: if $h^{[j]}$ is constant, the difference is $0$. If it is not constant, $\phi_{h^{[j]}}(\gamma_r)$ increases to $\operatorname{dist}(h^{[j]}(s), K_0) > \beta_j$ by Lemma 4.2.26 below, applied to $h^{[j]}$. $\square$

The last sentence also follows from the proof of Lemma 4.2.22, which gives $\psi_r > \nu(P(z))$ for large $r$. So this lemma does not depend on Lemma 4.2.26, and the proof of Lemma 4.2.26 uses only the first two claims.

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]. The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

**Lemma 4.2.26 (the distance of a polynomial value).** Let $(K_0, s)$ be admissible, and let $h \in K_0^h[X]$ be not constant. Then $\operatorname{dist}(h(s), K_0) = \min_{j \ge 1}(\beta_j(h) + j\delta) =: \mu$, and the supremum is not attained. The minimum can be attained at several indices.

*Proof.* By Lemma 4.2.25, $\nu(h(s) - h(a_r)) = \phi(\gamma_r)$ increases to $\mu$, and $\phi(\gamma_r) < \mu$. Since $h(a_r) \in K_0^h$, Lemma 4.2.15 (5) gives $\operatorname{dist}(h(s), K_0) \ge \mu$. Let $c \in K_0^h$ with $\nu(h(s) - c) \ge \mu$. Then $\nu(h(a_r) - c) = \phi(\gamma_r)$ for large $r$, because $\phi(\gamma_r) < \mu \le \nu(h(s) - c)$. This value increases strictly. But $h - c$ is a nonzero polynomial over $K_0^h$, so by Lemma 4.2.23 the value $\nu((h - c)(a_r))$ is eventually constant. This is a contradiction. So $\nu(h(s) - c) < \mu$ for each $c$. $\square$

Lemmas 4.2.25 and 4.2.26 are Lemma 3.53.3 in another form.

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]. The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

**Lemma 4.2.27 (dominant indices are powers of $p$).** Let $(K_0, s)$ be admissible, and let $h \in K_0^h[X]$ be not constant. Then $M(h)$ contains only powers of $p$. More exactly, if $j = j'p^e$ with $p \nmid j'$, $j' > 1$ and $h^{[j]} \ne 0$, then $h^{[p^e]} \ne 0$ and $\beta_j + j\delta > \beta_{p^e} + p^e\delta$.

*Proof.* By the composition rule, $(h^{[p^e]})^{[j - p^e]} = \binom j{p^e}h^{[j]}$, and $\binom j{p^e} \not\equiv 0$ by Lemma 4.2.13 (3). Put $q = h^{[p^e]}$. If $q = 0$, then $h^{[j]} = 0$. If $q$ is a nonzero constant, then also $h^{[j]} = 0$, because $j - p^e \ge 1$. So $q$ is not constant. Also $\beta_{j - p^e}(q) = \nu(q^{[j - p^e]}(s)) = \nu(\binom j{p^e}h^{[j]}(s)) = \beta_j(h)$, because the binomial coefficient is a nonzero element of $\mathbb{F}_p \subseteq k$ and has the value $0$. Lemma 4.2.26 for $q$ gives $\beta_j + (j - p^e)\delta \ge \operatorname{dist}(q(s), K_0) > \nu(q(s)) = \beta_{p^e}$. The last inequality holds because $0 \in K_0$ and the supremum is not attained. If $h^{[j]} = 0$, then $\beta_j = \infty$, and $j \notin M(h)$ because $h$ is not constant. So $M(h)$ contains only powers of $p$. $\square$

This is Theorem 3.53.5 in another form.

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]. The proof is new in this form, and it is not yet in a journal. The statement is known in substance (Theorem 3.53.5 and its status).

This statement is not in Lean.

**Lemma 4.2.28 (the embedding).** Let $K_0$ be a monomial base, let $L_1 \subseteq \Omega$ be a henselian field that contains $K_0^h$, with the value group $\Gamma_0$ and the residue field $k$, and let $\vartheta \in L_1 \setminus K_0^h$ with $\operatorname{dist}(\vartheta, K_0) < \infty$. Then $(K_0, \vartheta)$ is admissible, and there are $y \in H_0$ and a valued isomorphism $\iota : K_0(\vartheta)^h \to K_0(y)^h \subseteq H_0$ over $K_0^h$ with $\iota(\vartheta) = y$. Also $\operatorname{dist}(y, K_0) = \operatorname{dist}(\vartheta, K_0) = \operatorname{acc}(y)$, and $\operatorname{dist}(\iota(u), K_0) = \operatorname{dist}(u, K_0)$ for each $u \in K_0(\vartheta)^h$.

*Proof.* The extension $L_1/K_0^h$ is immediate. By Lemma 4.2.21 (3) and the density, the supremum $\operatorname{dist}(\vartheta, K_0)$ is not attained, so the pair is admissible. Take $(d_s)$ in $K_0$ such that $\nu(\vartheta - d_s)$ increases strictly to $\operatorname{dist}(\vartheta, K_0)$. Then $\nu(d_{s + 1} - d_s) = \nu(\vartheta - d_s)$. By Lemma 4.2.17 there is $y \in H_0$ with $\nu(y - d_s) \ge \nu(\vartheta - d_s)$. Since these values increase strictly, $\nu(y - d_s) = \nu(\vartheta - d_s)$ for each $s$. By Lemma 4.2.23, the sequence $(d_s)$ satisfies the hypothesis of Lemma 4.2.22 over $L = K_0^h$. Lemma 4.2.22 for $z = \vartheta$ and for $z = y$ gives $\nu(P(\vartheta)) = \nu(P(y))$, both finite, for each nonzero $P \in K_0^h[X]$. So $P(\vartheta) \mapsto P(y)$ is a ring isomorphism $K_0^h[\vartheta] \to K_0^h[y]$ that keeps $\nu$. It extends to the fields of fractions, and by Theorem 4.2.11 (1) to the henselizations, which lie in $L_1$ and in $H_0$ (Theorem 4.2.7). The map keeps $\nu$ and fixes $K_0$, so it keeps the distances to $K_0$. Lemma 4.2.15 (2) gives $\operatorname{dist}(y, K_0) = \operatorname{acc}(y)$. $\square$

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]. The proof is new in this form, and it is not yet in a journal. The statement is a form of [Kap42, Theorem 2], but the proof does not use that theorem.

This statement is not in Lean.

**Lemma 4.2.29 (approximation by polynomials).** Let $(K_0, s)$ be admissible, and let $u \in K_0(s)^h$. For each $c \in \mathbb{R}$ there is $f \in K_0[X]$ with $\nu(u - f(s)) > c$.

*Proof.* By Theorem 4.2.11 (3), $u$ is a limit of elements $P(s)/Q(s)$ with $P, Q \in K_0[X]$ and $Q \ne 0$. If $Q$ is constant, there is nothing to do. Otherwise put $\epsilon_r = 1 - Q(s)/Q(a_r)$, a polynomial in $s$ over $K_0$. By Lemmas 4.2.25 and 4.2.26, $\nu(\epsilon_r) = \phi_Q(\gamma_r) - \nu(Q(s))$ for large $r$, and this tends to $\operatorname{dist}(Q(s), K_0) - \nu(Q(s)) > 0$. So for large $r$ we have $\nu(\epsilon_r) > 0$ and $1/Q(s) = Q(a_r)^{-1}\sum_{n \ge 0}\epsilon_r^n$. A finite part of this sum approximates $1/Q(s)$ to each precision. $\square$

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]. The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

### Defect steps

**Lemma 4.2.30 (representatives of a defect step).** Let $K_0$ be a monomial base, let $s \in H_0$ with $(K_0, s)$ admissible, let $N_0 = K_0(s)^h$, and let $N_0(\vartheta)$ be a defect step with $\wp(\vartheta) = w \in N_0$. Then:

1. No representative $w - \wp(c)$ with $c \in N_0$ lies in $K_0^h$.
2. $\operatorname{dist}(w - \wp(c), K_0) \le 0$ for each $c \in N_0$.
3. $\vartheta - c$ is transcendental over $K_0$ for each $c \in N_0$, and $\operatorname{dist}(\vartheta - c, K_0) < \infty$.

*Proof.* Since $N_0 \subseteq H_0$, the fields $N_0$ and $N_0(\vartheta)$ have the value group $\Gamma_0$ and the residue field $k$. (1) If $w - \wp(c) = a \in K_0^h$, then $K_0^h(\vartheta - c)$ is an immediate extension of $K_0^h$ of degree $1$ or $p$ (Lemma 4.2.21 (1)). By Theorem 4.2.5 it is $K_0^h$, so $\vartheta \in N_0$. This contradicts $[N_0(\vartheta) : N_0] = p$. (2) If the distance is positive, there is $a \in K_0$ with $\nu(w - \wp(c) - a) > 0$. By Lemma 4.2.19 in $N_0$, the element $a$ is then a representative. This contradicts (1). (3) If $\vartheta - c$ is algebraic over $K_0$, then $K_0^h(\vartheta - c) \subseteq N_0(\vartheta)$ is finite and immediate over $K_0^h$. So $\vartheta - c \in K_0^h$ by Theorem 4.2.5, and again this contradicts the degree. If the distance is infinite, take $d_n \in K_0$ with $\epsilon_n = \nu(\vartheta - c - d_n) \to \infty$. For large $n$, $\nu(\wp(\vartheta - c) - \wp(d_n)) \ge \min(p\epsilon_n, \epsilon_n) = \epsilon_n$, so $\operatorname{dist}(w - \wp(c), K_0) = \infty$. This contradicts (2). $\square$

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] (Theorem 4.2.5). The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

**Lemma 4.2.31 (a ramified root).** Let $K_0$ be a monomial base, and let $w \in H_0$ with $R(w) \ne 0$ and $\nu(R(w)) < \operatorname{dist}(w, K_0)$. Then for each root $\vartheta \in \Omega$ of $\wp(X) = w$ there is $e \in K_0^h$ with $\nu(\vartheta - e) = \nu(R(w))/p \notin \Gamma_0$.

*Proof.* Put $\delta = \nu(R(w))$. By Lemma 4.2.20 (2), $\delta < 0$ and $\delta \in \Gamma_0 \setminus p\Gamma_0$. Take $a \in K_0$ with $\nu(w - a) > \delta$. Then $\nu(R(w) - R(a)) = \nu(R(w - a)) \ge \nu(w - a) > \delta$, so $\nu(R(a)) = \delta$. By Lemma 4.2.20 (5), take $e \in K_0^h$ with $\wp(e) = a - R(a)$. Then $\wp(\vartheta - e) = (w - a) + R(a)$ has the value $\delta < 0$. By Lemma 4.2.21 (2), $\nu(\vartheta - e) = \delta/p$, and $\delta/p \notin \Gamma_0$ because $\delta \notin p\Gamma_0$. $\square$

The lemma needs no transcendence of $w$ and no coordinate. It holds for each element $w$ of the Hahn field.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

### The swap

**Lemma 4.2.32 (the swap).** Let $K_0$ be a monomial base and $(K_0, T)$ admissible, with $\lambda' = \operatorname{dist}(T, K_0)$. Let $q \in K_0^h[X]$ be not constant with $M(q) = \{1\}$, computed at $T$. Then $K_0(T)^h = K_0(q(T))^h$, the element $q(T)$ is transcendental over $K_0$, and $\operatorname{dist}(q(T), K_0) = \beta_1(q) + \lambda' < \infty$.

*Proof.* Put $L_1 = K_0(q(T))^h$ and $Q(X) = q(X) - q(T) \in L_1[X]$. Then $Q(T) = 0$, and $Q'(T) = q^{[1]}(T)$ has the finite value $\beta_1$ because $1 \in M(q)$. So $T$ is a simple root of $Q$, and $T$ is separable over $L_1$. Let $T'' \ne T$ be a root of $Q$ in $\Omega$, and put $Z = T'' - T$. Then $0 = Q(T'')/Z = \sum_{i \ge 1}q^{[i]}(T)Z^{i - 1}$. Assume $\nu(Z) \ge \lambda'$. For $i \ge 2$ the term of index $i$ has a value at least $\beta_i + (i - 1)\lambda'$, and $(\beta_i + i\lambda') - (\beta_1 + \lambda') > 0$ because $M(q) = \{1\}$. So the term of index $1$ has the strictly least value, and the sum is not $0$. This is a contradiction. So $\nu(T'' - T) < \lambda'$ for each such root. There are finitely many roots. Take $b \in K_0$ with $\nu(T - b) > \nu(T'' - T)$ for each of them. The conjugates of $T$ over $L_1$ are among these roots. By Theorem 4.2.9, $T \in L_1$. So $K_0(T)^h \subseteq L_1$. The other inclusion holds because $q(T) \in K_0^h(T)$. If $q(T)$ were algebraic over $K_0$, then $T \in L_1$ would be algebraic over $K_0$, against Corollary 4.2.24. The distance is given by Lemma 4.2.26. $\square$

Status: a result of this project, with cited input [Kap42, Theorem 3], [Kuh10, Theorem 1.1] and Krasner's lemma (Theorem 4.2.9). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

### What this section does not prove

This section proves the lemmas that Sections 4.3 and 4.4 use. It proves no statement about all defect steps. Lemmas 4.2.30 and 4.2.31 are about one Artin-Schreier step, and they say nothing about towers of steps or about steps of a degree other than $p$. The setting is one class of valuations: rank one, rational rank $m$, an algebraically closed residue field $k$, a finitely generated value group with a monomial base, and a coordinate $t$ at a finite distance. This section does not prove local uniformization in any dimension. Local uniformization in characteristic $p$ in dimension 4 or more is open, and it is not proved here.

### Status

- Theorems 4.2.5 to 4.2.11 are quoted. We compared Theorems 2.3 and 5.1 of Kuhlmann, The defect, and [Kuh10, Theorem 1.1] with the arXiv text. We checked [Kap42, Theorem 3] only through secondary sources. We did not compare the section numbers of Engler and Prestel with the book, and we did not check the reference to Krull.
- Lemmas 4.2.12 to 4.2.22 are known or elementary. We give the proofs.
- Lemmas 4.2.23, 4.2.25 to 4.2.32 and Corollary 4.2.24 are a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1] through Theorems 4.2.5 and 4.2.6, and Krasner's lemma in Lemma 4.2.32. The proofs are new in this form, and they are not yet in a journal.
- Each proof of this section was read line by line by two readers of the project who did not write it. They found no false step. The chapter as one whole then had a new line by line check by two readers of the project, each on one half. They found no false step. The repairs that came from this check are in this text. An outside expert has not read the proofs, and the new proofs are not in a journal.
- No statement of this section is in Lean. The map has no nodes for the statements of this section yet.

### Notes and references

The method is the Taylor method at the limit of a pseudo Cauchy sequence of transcendental type, as in Sections 3.53 and 3.54. Here the base is a monomial base, so that the same lemmas hold over $K$, over a tame extension $K'$ of $K$, and over the radical extension $K_E$. Lemma 4.2.28 gives the form of [Kap42, Theorem 2] that we need, and we prove it from Theorem 4.2.6.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, with the lemma of the same paper on the values $\nu(P(a_r))$, in Theorem 4.2.6. Theorem 2 is not used as a quoted result.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, in Theorem 4.2.5.
- F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135. Used: Theorem 2.3 and Theorem 5.1, and the definition of an algebraically maximal field, in Theorem 4.2.5.
- W. Krull, Allgemeine Bewertungstheorie, J. reine angew. Math. 167 (1932), 160-196. Used: the maximality of the Hahn field, in Theorem 4.2.7.
- A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Section 4.1 for Theorem 4.2.9, Section 3.3 for Theorem 4.2.10, Chapter 5 and Section 2.4 for Theorem 4.2.11.
