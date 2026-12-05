---
title: Henselian generators of an Artin-Schreier defect step in corank two
nodes: []
sources: [Kuh-book, Ful93, KK09, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Henselian generators of an Artin-Schreier defect step in corank two

Problem 11.34.10 asks for a full good ring of corank $2$ of $F = K(\theta)$, where $\wp(\theta) = f$ is an Artin-Schreier defect step over a T5 field $K$ with $m = 2$, and the step avoids the conditions (i) to (iv) of that problem. This section does not solve the problem. It gives one condition that contains the cases (i) and (ii) of Section 11.34, a test for this condition that we can compute, and a descent of the condition from the henselization $h(K)$ to $K$. With these results the problem becomes a question on the class $f + \wp(h(K))$, and we state its smallest open form.

The condition is this. A *henselian generator pair* of the step is an element $y \in K$ together with a representative $f'$ of the step such that $K \subseteq h(K_0(y, f'))$ (Definition 11.37.1). Then $K'' = K_0(y, \theta')$ is a T5 field of $F$ with $F \subseteq h(K'')$, and M($K''$) gives a full good ring of $F$ (Lemma 11.37.2). Corollary 11.34.4 is the case $K = K_0(y, f')$. Proposition 11.34.6 is the case $[K : K_0(y, f')] < p$. The proof of Proposition 11.34.7, part 1, also gives a henselian generator pair.

The test is a count of roots. Let $K = K_0(y, t)$ be a presentation, let $\lambda = \operatorname{dist}(t, K_0(y))$, and let $f' = P(t)/Q(t)$. Theorem 11.37.3 shows that the degree $[h(K) : h(K_0(y, f'))]$ is a power of $p$, and that it is at most the number of roots of $P - f'Q$ in the closed ball of radius $\lambda$ about $t$. Proposition 11.37.4 reads this number from the values of the Hasse derivatives of $P - f'Q$ at $t$. The number is less than $p$ if the representative has degree less than $p$ in $t$. The number is $1$ if $t$ is in the closure of $K_0(y)$ and $\partial f'/\partial t \ne 0$, or if an index one condition on the values of the Hasse derivatives holds. The first two cases give Propositions 11.34.6 and 11.34.7. For a representative that is a polynomial in $t$, the index one condition is the hypothesis of Proposition 9.6.10, part 2, for the data $(x, y, t)$, and that proposition already gives the conclusion. The new parts are the rational representatives and the bound of the degree by the count when the count is more than $1$. Example 11.37.5 is a family of degree $p$ in $t$. The test decides the members with $\nu(b) + \lambda < \nu(\kappa) + p\lambda$, a direct argument decides the members with $b = 0$, and for the other members the test gives no answer.

Two more results complete the picture. Proposition 11.37.6 gives M($K''$) with no hypothesis T5-M(2), if $\theta'$ or $y$ has a transcendental approximation type over the field of the other generator, or if $y$ is dense over it. Theorem 11.37.7 shows that the condition can be read over $h(K)$. If the class $f + \wp(h(K))$ contains an element $w$ with $h(K) = h(k(x, w, z))$, and two distances are finite, then the step has a henselian generator pair. This is condition (a) of Theorem 9.28.27. Corollary 11.37.8 states the two directions. Problem 11.37.9 is what stays open.

We are honest about the value. We do not know a step that satisfies the conditions (i) to (iv) of Problem 11.34.10. So we do not know if the new results reach a step that Section 11.34 does not reach. The results of this section are about the method. Local uniformization is not known in general for the pairs of $\mathcal{C}(4, k)$. It is known in the complete case [KK09, Theorem 1.5], and the defect steps of this section are not in the complete case over $k(x)$.

### The setting

We keep the setting of Section 11.34. So $K = k(x, t_1, t_2)$ is a T5 field with $m = 2$, $K_0 = k(x)$, and $F = K(\theta)$ with $\wp(\theta) = f \in K$ is in case 3 (defect) of Proposition 3.50.12. Thus $[F : K] = p$, $F/K$ is immediate, $\theta \notin K^h$, and $\nu(\theta - c) < 0$ for each $c \in K$. A *representative* of the step is $f' = f + \wp(a)$ with $a \in K$, and its *generator* is $\theta' = \theta + a$. A *presentation* of $K$ is a pair $y, t \in K$ with $K = K_0(y, t)$. We write $h(L)$ for the henselization of a subfield $L$ inside a fixed henselization $F^h$ of $F$. We identify $h(L)$ with $L^h$ (fact (a) of Section 3.45).

We fix an algebraic closure $\bar\Omega$ of $F^h$. The valuation of $F^h$ has exactly one extension to $\bar\Omega$ (fact (b) of Section 3.45), and we write $\nu$ for it. For a subfield $B \subseteq \bar\Omega$ and $\eta \in \bar\Omega$ we put $\operatorname{dist}(\eta, B) = \sup_{b \in B}\nu(\eta - b)$, as in Chapter 9, and $B^{ac}$ is the algebraic closure of $B$ in $\bar\Omega$. For a polynomial $G$ and $i \ge 0$, $G^{[i]}$ is the Hasse derivative of order $i$, so $G(X + Z) = \sum_{i \ge 0}G^{[i]}(X)Z^i$.

We use these facts often. By Lemma 3.52.1, part 1, each henselian subfield of $F^h$ that contains a field $E$ contains $h(E)$. By Lemma 3.52.1, part 2, if $E \subseteq E' \subseteq h(E)$, then $h(E') = h(E)$. A finite extension of a henselian field is henselian (fact (b)). Each field between $K_0$ and $F^h$ is immediate over $K_0$, and a subfield $K'' = k(x, y_1, y_2) \subseteq F$ with $y_1, y_2 \in F$ and $\operatorname{trdeg}_kK'' = 4$ is a T5 field of $F$ (the Setting of Section 11.34). The same holds with $K$ in the place of $F$: $K$ is in $\mathcal{P}_2$, and a subfield $k(x, y_1, y_2)$ of $K$ with $y_1, y_2 \in K$ and the transcendence degree $4$ is a T5 field of $K$. Each field of this section that we call a T5 field has this form, for example $K_0(y, \theta') = k(x, y, \theta')$.

### Henselian generator pairs

**Definition 11.37.1 (henselian generator pair).** A *henselian generator pair* of the step $F/K$ is a pair $(y, f')$ of an element $y \in K$ and a representative $f' = f + \wp(a)$ with $a \in K$, such that $K \subseteq h(K_0(y, f'))$. Its generator is $\theta' = \theta + a$, and its *field* is $K'' = K_0(y, \theta')$.

This statement is not in Lean.

**Lemma 11.37.2 (the field of a henselian generator pair).** Let $y \in K$, and let $f'$ be a representative with the generator $\theta'$. The following are equivalent:

- (a) $(y, f')$ is a henselian generator pair, that is, $K \subseteq h(K_0(y, f'))$;
- (b) $h(K) = h(K_0(y, f'))$;
- (c) $F \subseteq h(K_0(y, \theta'))$;
- (d) $h(F) = h(K_0(y, \theta'))$.

If they hold, then:

1. $x_1, x_2, y, f'$ are algebraically independent over $k$, and so are $x_1, x_2, y, \theta'$.
2. $K'' = K_0(y, \theta')$ is a T5 field of $F$, $[K'' : K_0(y, f')] = p$, and $[F : K''] = [K : K_0(y, f')]$.
3. $F \subseteq h(K'')$, that is, $F$ embeds in $K''^h$ over $K''$ and the embedding respects the valuations.
4. If M($K''$) holds, for example given T5-M(2), then M($F$) holds and $F$ has a full good ring of corank $2$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1 to 3 are elementary, given Lemma 3.52.1 and the facts (a) and (b) of Section 3.45. Part 4 is conditional on M($K''$). It uses Lemma 3.45.8 and Lemma 11.31.3, with the cited input [Ful93, Section 2.6].

*Proof.* We first note that $h(F) = h(K)(\theta)$ and $[h(F) : h(K)] = p$. The field $h(K)(\theta)$ is finite over the henselian field $h(K)$, so it is henselian, and it contains $F$. So $h(F) \subseteq h(K)(\theta) \subseteq h(F)$. The element $\theta$ is a root of $X^p - X - f$, and it is not in $h(K) = K^h$. The roots of this polynomial are $\theta + i$ with $i \in \mathbb{F}_p$, so it has no root in $h(K)$, and it is irreducible over $h(K)$ (Exercise 3). So $[h(F) : h(K)] = p$.

(a) gives (b). We have $K_0(y, f') \subseteq K \subseteq h(K_0(y, f'))$, so Lemma 3.52.1, part 2, gives (b). (b) gives (a), because $K \subseteq h(K)$.

(b) gives (d). The field $H = h(K_0(y, \theta'))$ is henselian and contains $K_0(y, f')$, because $f' = \wp(\theta')$. So it contains $h(K_0(y, f')) = h(K)$. It contains $\theta'$ and $a \in K$, so it contains $\theta$ and $F$. So $K_0(y, \theta') \subseteq F \subseteq H$, and Lemma 3.52.1, part 2, gives $h(F) = H$. (d) gives (c), because $F \subseteq h(F)$. (c) gives (d) by Lemma 3.52.1, part 2, because $K_0(y, \theta') \subseteq F$.

(d) gives (b). Put $N' = h(K_0(y, f'))$. Then $N' \subseteq h(K)$, because $K_0(y, f') \subseteq K$. The field $N'(\theta')$ is finite over $N'$, so it is henselian, and it contains $K_0(y, \theta')$. So it contains $h(K_0(y, \theta')) = h(F)$. The element $\theta'$ is a root of $X^p - X - f' \in N'[X]$, so $[N'(\theta') : N'] \le p$. So
$$p \ge [N'(\theta') : N'] \ge [h(F) : N'] = [h(F) : h(K)][h(K) : N'] = p\,[h(K) : N'].$$
So $h(K) = N'$, and this is (b).

(1) By (b), $h(K)$ is algebraic over $K_0(y, f')$. So $\operatorname{trdeg}_kK_0(y, f') = \operatorname{trdeg}_kK = 4$, and the four generators $x_1, x_2, y, f'$ are algebraically independent. The element $\theta'$ is algebraic over $K_0(y, f')$, so $K_0(y, \theta')$ also has the transcendence degree $4$, and $x_1, x_2, y, \theta'$ are algebraically independent.

(2) The field $K''$ lies in $F$ and has the transcendence degree $4$, so it is a T5 field of $F$ (the Setting). The element $f'$ is transcendental over $K_0(y)$ by part 1. So $X^p - X - f'$ has the degree $1$ in $f'$ and the content $1$, and the lemma of Gauss shows that it is irreducible over $K_0(y)(f')$ [Mat]. So $[K'' : K_0(y, f')] = p$. The field $K$ is finitely generated and algebraic over $K_0(y, f')$, so $[K : K_0(y, f')]$ is finite. Then $[F : K_0(y, f')] = p[K : K_0(y, f')]$, and $[F : K''] = [K : K_0(y, f')]$.

(3) This is (c). The field $h(K'')$ is a henselization of $K''$, so fact (a) of Section 3.45 identifies it with $K''^h$ over $K''$.

(4) The field $F$ is a finite extension of $K''$ inside $K''^h$ by parts 2 and 3. So M($K''$) and Lemma 3.45.8 give M($F$). The group $\Gamma_F \cong \mathbb{Z}^2$ is finitely generated, so Lemma 11.31.3 with $A = k$ and $Z = \emptyset$ gives a full good ring of corank $2$ of $F$. T5-M(2) gives M($K''$), because $(x, y, \theta')$ are data of Target T5 for $K''$ (the Setting of Section 11.34). $\square$

The results of Section 11.34 fit in this frame. If $K = K_0(y, f')$, then $(y, f')$ is a henselian generator pair, and $F = K''$ is rational. This is Corollary 11.34.4, and part 4 needs no hypothesis there, by Lemma 11.34.1. If $y$ and $f'$ are algebraically independent over $K_0$ and $[K : K_0(y, f')] < p$, then $K_0(y, f')$ is a T5 field of $K$, and Proposition 11.31.10, part 3, applied to $K$ and this T5 field, gives $K \subseteq h(K_0(y, f'))$. This is Proposition 11.34.6. The proof of Proposition 11.34.7, part 1, shows $F \subseteq h(K_0(y, \theta'))$, and this is condition (c). A representative $f' \in K_0(y)$, as in Proposition 11.34.5, never gives a henselian generator pair with this $y$, because $K_0(y, f') = K_0(y)$ has the transcendence degree $3$. Theorem 11.34.3 gives a good ring from a chart and not from a henselization, and it is not a case of Lemma 11.37.2.

### A test by a count of roots

**Theorem 11.37.3 (the root count).** Let $K = K_0(y, t)$ be a presentation, and let $\lambda = \operatorname{dist}(t, K_0(y)) \in \mathbb{R} \cup \{\infty\}$. Let $r \in K \setminus K_0(y)$, write $r = P(t)/Q(t)$ with coprime $P, Q \in K_0(y)[X]$, and put $G = P - rQ \in K_0(y, r)[X]$. Let $n_\lambda(G)$ be the number of the roots $W$ of $G$ in $\bar\Omega$, counted with multiplicity, such that $\nu(W - t) \ge \lambda$. For $\lambda = \infty$ this is the multiplicity of the root $t$.

1. The element $r$ is transcendental over $K_0(y)$, $G \ne 0$, $G(t) = 0$, and $\deg G = [K : K_0(y, r)] = \max(\deg P, \deg Q)$. So $1 \le n_\lambda(G) \le \deg G$.
2. $[h(K) : h(K_0(y, r))] = p^a$ with $a \ge 0$, and $p^a \le n_\lambda(G)$.
3. If $n_\lambda(G) < p$, then $K \subseteq h(K_0(y, r))$. In particular, if $r = f'$ is a representative of the step with $n_\lambda(G) < p$, then $(y, f')$ is a henselian generator pair.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Proposition 11.31.10, part 1, a result of this project, and the facts (a) and (b) of Section 3.45. Part 3 needs no property M. The count was checked on random examples by a computer with sympy (see the Status section).

*Proof.* (1) The field $K_0(y)$ is algebraically closed in the purely transcendental extension $K_0(y)(t)$, and $r \notin K_0(y)$. So $r$ is transcendental over $K_0(y)$. If $G = 0$, then $P = rQ$ as polynomials, and a nonzero coefficient of $Q$ gives $r \in K_0(y)$. This is false, so $G \ne 0$. Clearly $G(t) = P(t) - rQ(t) = 0$. The claim on the degree is Exercise 5 of Section 11.34. The root $t$ gives $n_\lambda(G) \ge 1$.

(2) Put $M' = h(K_0(y, r))$. Then $M' \subseteq h(K)$. The field $M'(t)$ is finite over $M'$, so it is henselian, and it contains $K_0(y, r, t) = K$. So $h(K) = M'(t)$. By part 1, $K_0(y, r)$ has the transcendence degree $4$, so it is a T5 field of $K$ (the Setting). Proposition 11.31.10, part 1, applied to $K$ and this T5 field, gives $[h(K) : M'] = p^a$. Let $\mu_t \in M'[X]$ be the minimal polynomial of $t$ over $M'$. Then $\deg\mu_t = p^a$, and $\mu_t$ divides $G$, because $G \in M'[X]$ and $G(t) = 0$. Let $W$ be a root of $\mu_t$ in $\bar\Omega$. There is an automorphism $\sigma$ of $\bar\Omega$ over $M'$ with $\sigma(t) = W$. The valuation $\nu \circ \sigma$ extends the valuation of the henselian field $M'$, so $\nu \circ \sigma = \nu$ (fact (b)). Let $b \in K_0(y) \subseteq M'$. Then $\nu(W - b) = \nu(\sigma(t - b)) = \nu(t - b)$, so
$$\nu(W - t) \ge \min(\nu(W - b), \nu(t - b)) = \nu(t - b).$$
The supremum over $b$ gives $\nu(W - t) \ge \lambda$, and for $\lambda = \infty$ it gives $W = t$. So each root of $\mu_t$ lies in the closed ball of radius $\lambda$ about $t$. The multiplicity of a root in $\mu_t$ is at most its multiplicity in $G$, because $\mu_t$ divides $G$. So $p^a = \deg\mu_t \le n_\lambda(G)$.

(3) If $n_\lambda(G) < p$, then part 2 gives $p^a < p$, so $a = 0$ and $h(K) = M'$. So $K \subseteq h(K_0(y, r))$. $\square$

The proof gives a little more. Put $\lambda' = \operatorname{dist}(t, M')$. Then $\lambda' \ge \lambda$, and the same argument with $b \in M'$ gives $p^a \le n_{\lambda'}(G)$. We use $\lambda$, because it depends only on $t$ and $K_0(y)$, and not on $r$. By fact (M2) of Section 3.55, $K_0(y)$ is dense in $h(K_0(y))$, so $\lambda = \operatorname{dist}(t, h(K_0(y)))$. The test is one way: $n_\lambda(G) \ge p$ does not show that $K \not\subseteq h(K_0(y, r))$.

**Proposition 11.37.4 (the root count from the Hasse derivatives).** In Theorem 11.37.3, put $d = \deg G$, $c_i = G^{[i]}(t) = P^{[i]}(t) - rQ^{[i]}(t)$ and $\gamma_i = \nu(c_i) \in \mathbb{R} \cup \{\infty\}$ for $0 \le i \le d$.

1. $c_0 = 0$, $c_d \ne 0$, and $c_1 = Q(t)\,\frac{dr}{dt}$, where $d/dt$ is the derivation of $K = K_0(y)(t)$ over $K_0(y)$.
2. If $\lambda < \infty$, then $n_\lambda(G)$ is the largest index $i \in \{1, \dots, d\}$ such that $\gamma_i + i\lambda$ is the least of the values $\gamma_j + j\lambda$.
3. If $\lambda = \infty$, then $n_\infty(G)$ is the least $i \ge 1$ with $c_i \ne 0$.
4. So $n_\lambda(G) = 1$, and $K \subseteq h(K_0(y, r))$, in each of these cases: (a) $\lambda < \infty$ and $\gamma_1 + \lambda < \gamma_i + i\lambda$ for each $i \ge 2$; (b) $\lambda = \infty$ and $dr/dt \ne 0$. If $d < p$, then $n_\lambda(G) < p$, and again $K \subseteq h(K_0(y, r))$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 2 is the usual reading of a Newton polygon. The proof is elementary. The identity of part 1 and the count of part 2 were checked by a computer with sympy (see the Status section).

*Proof.* (1) We have $c_0 = G(t) = 0$. The coefficient $G^{[d]}$ is the leading coefficient of $G$, so $c_d \ne 0$. The Hasse derivative of order $1$ is the usual derivative, so $c_1 = P'(t) - rQ'(t)$. The element $t$ is transcendental over $K_0(y)$, so $Q(t) \ne 0$, and
$$c_1 = P'(t) - \frac{P(t)Q'(t)}{Q(t)} = Q(t)\,\frac{P'(t)Q(t) - P(t)Q'(t)}{Q(t)^2} = Q(t)\,\frac{dr}{dt}.$$

(2) Put $H(Z) = G(t + Z) = \sum_{i = 0}^dc_iZ^i$, and write $H = c_d\prod_{k = 1}^d(Z - Z_k)$ in $\bar\Omega[Z]$. The roots of $G$ are the elements $t + Z_k$, so $n_\lambda(G) = n$ is the number of the indices $k$ with $\nu(Z_k) \ge \lambda$. Let $A$ be the set of the indices $k$ with $\nu(Z_k) < \lambda$, so $|A| = d - n$, and put $S = \nu(c_d) + \sum_k\min(\nu(Z_k), \lambda)$, a real number. By the formulas of Vieta, $c_i = (-1)^{d - i}c_de_{d - i}(Z_1, \dots, Z_d)$, where $e_j$ is the sum of the products $Z_T = \prod_{k \in T}Z_k$ over the sets $T$ of $j$ indices. For a set $T$ of $d - i$ indices,
$$\nu(c_d) + \nu(Z_T) + i\lambda = \nu(c_d) + \sum_{k \in T}\nu(Z_k) + \sum_{k \notin T}\lambda \ge S. \qquad (*)$$
If $T$ does not contain $A$, then an index $k' \in A \setminus T$ contributes $\lambda > \nu(Z_{k'}) = \min(\nu(Z_{k'}), \lambda)$, so the inequality $(*)$ is strict. So $\gamma_i + i\lambda \ge S$ for each $i$. Let $i = n$. The only set $T$ of $d - n$ indices that contains $A$ is $A$, and $(*)$ is an equality for $T = A$. So $Z_A$ has a strictly smaller value than each other product in $e_{d - n}$, and $\gamma_n + n\lambda = S$. Let $i > n$. Then a set $T$ of $d - i < |A|$ indices does not contain $A$, so each product in $e_{d - i}$ gives a value larger than $S$ in $(*)$, and $\gamma_i + i\lambda > S$. So the least value is $S$, it is attained at $i = n$, and it is not attained at an index $i > n$. The index $0$ never attains it, because $c_0 = 0$.

(3) If $\lambda = \infty$, then $n_\infty(G)$ is the multiplicity of the root $0$ of $H$. This is the least $i$ with $c_i \ne 0$, and $i \ge 1$ because $c_0 = 0$.

(4) In case (a), the index $1$ is the only index with the least value, so part 2 gives $n_\lambda(G) = 1$. In case (b), part 1 gives $c_1 \ne 0$, so part 3 gives $n_\infty(G) = 1$. If $d < p$, then $n_\lambda(G) \le d < p$. In each case Theorem 11.37.3, part 3, gives the conclusion. $\square$

Case (b) of part 4 is Proposition 11.34.7, part 1: there $\lambda = \infty$, and the choice of $a$ gives $\partial f'/\partial t \ne 0$. The case $d < p$ is Proposition 11.34.6. Case (a) is not new for a polynomial representative. If $r = f_1(t)$ with $f_1 \in K_0(y)[X]$, then $Q = 1$ and $c_i = f_1^{[i]}(t)$ for $i \ge 1$. So (a) says that the index $1$ is the only index $i \ge 1$ where $\gamma_i + i\lambda$ takes its least value. This is the hypothesis of Proposition 9.6.10, part 2, for the data $(x, y, t)$ in the place of $(x, t_1, t_2)$: the coefficients of $f_1$ lie in $K_0(y)$, which is a subfield of $N_1 = h(K_0(y))$, and $\lambda$ is also the distance of $t$ to $N_1$, by the remark after Theorem 11.37.3. If $f_1(t)$ is a representative, the conclusion of Proposition 9.6.10, part 2, is $h(F) = h(K_0(y, \theta'))$, and this is condition (d) of Lemma 11.37.2. So for a polynomial representative, case (a) is a special case of Proposition 9.6.10, part 2. Proposition 11.37.4 adds the rational representatives, and Theorem 11.37.3 adds the bound $p^a \le n_\lambda(G)$ when the count is more than $1$.

### A family of degree $p$

**Example 11.37.5 (the family $c + bt + \kappa t^p$).** Let $K = K_0(y, t)$ be a presentation with $\lambda = \operatorname{dist}(t, K_0(y)) < \infty$. Let $b, c, \kappa \in K_0(y)$ with $\kappa \ne 0$, and put $r = c + bt + \kappa t^p$.

1. $G = (X - t)\big(\kappa(X - t)^{p - 1} + b\big)$, and $[K : K_0(y, r)] = p$.
2. Let $b \ne 0$. The $p - 1$ roots $W \ne t$ of $G$ have $\nu(W - t) = (\nu(b) - \nu(\kappa))/(p - 1)$. So $n_\lambda(G) = 1$ if $\nu(b) + \lambda < \nu(\kappa) + p\lambda$, and then $K \subseteq h(K_0(y, r))$. Otherwise $n_\lambda(G) = p$, and the test gives no answer.
3. Let $b = 0$. Then $K/K_0(y, r)$ is purely inseparable of degree $p$, and $K \not\subseteq h(K_0(y, r))$.
4. Let $\kappa = \kappa_1^p$ with $\kappa_1 \in K_0(y)$. Then $r - \wp(\kappa_1t) = c + (b + \kappa_1)t$. So if $r$ is a representative of the step, then either $K = K_0(y, r')$ for the representative $r' = r - \wp(\kappa_1t)$, and Corollary 11.34.4 applies, or $r' = c \in K_0(y)$, and condition (iii) of Problem 11.34.10 fails. So the members of the family that are not decided by Section 11.34 have $\kappa \notin K_0(y)^p$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The computation is elementary. The factorization was checked by a computer with sympy for $p \in \{2, 3, 5, 7\}$.

*Proof.* (1) Here $P = c + bX + \kappa X^p$ and $Q = 1$. So $G = P - r = b(X - t) + \kappa(X^p - t^p) = b(X - t) + \kappa(X - t)^p$, because $X^p - t^p = (X - t)^p$ in characteristic $p$. This is the product of the claim. The degree of $G$ is $p$, so Theorem 11.37.3, part 1, gives $[K : K_0(y, r)] = p$.

(2) The roots $W \ne t$ are the elements $t + \varepsilon$ with $\varepsilon^{p - 1} = -b/\kappa$. So $(p - 1)\nu(\varepsilon) = \nu(b) - \nu(\kappa)$. Then $n_\lambda(G) = 1$ if $\nu(\varepsilon) < \lambda$, and $n_\lambda(G) = p$ otherwise. The condition $\nu(\varepsilon) < \lambda$ is $\nu(b) - \nu(\kappa) < (p - 1)\lambda$, that is, $\nu(b) + \lambda < \nu(\kappa) + p\lambda$. In the first case Theorem 11.37.3, part 3, gives $K \subseteq h(K_0(y, r))$. The same follows from Proposition 11.37.4, part 4 (a): here $H(Z) = bZ + \kappa Z^p$, so $c_1 = b$, $c_p = \kappa$, and the other $c_i$ are $0$.

(3) If $b = 0$, then $t^p = (r - c)/\kappa \in K_0(y, r)$, and $[K : K_0(y, r)] = p$ by part 1. So $K = K_0(y, r)(t)$ is purely inseparable of degree $p$ over $K_0(y, r)$. The extension $h(K_0(y, r))/K_0(y, r)$ is separable (fact (a)), so it does not contain $t$.

(4) We have $\kappa t^p = (\kappa_1t)^p = \wp(\kappa_1t) + \kappa_1t$. So $r - \wp(\kappa_1t) = c + (b + \kappa_1)t$, and $r'$ is a representative if $r$ is one. If $b + \kappa_1 \ne 0$, then $t \in K_0(y, r')$, so $K = K_0(y, r')$. If $b + \kappa_1 = 0$, then $r' = c \in K_0(y)$. $\square$

Here is a numerical case. Let $p = 3$, let $s \in K_0$ with $\nu(s) = \sigma > 0$, and take $\kappa = s^{-2}$ and $b = s$. Then the two roots $W \ne t$ have $\nu(W - t) = (\sigma + 2\sigma)/2 = 3\sigma/2$. So the test gives $K \subseteq h(K_0(y, r))$ if $\lambda > 3\sigma/2$, and it gives no answer if $\lambda \le 3\sigma/2$.

The data of Theorem 9.28.23 show that the choice of $y$ matters. There $g = t_1 + \kappa_0t_2^p$ with $\kappa_0 \in K_0$, and $\kappa_0 = x_1^{1 - p}$ for odd $p$ is not a $p$-th power in $K_0(t_1)$. With $y = t_1$ and $t = t_2$ this is part 3 of Example 11.37.5 with $b = 0$, so $(t_1, g)$ is not a henselian generator pair. With $y = t_2$, the element $g$ has the degree $1$ in $t_1$, so $K = K_0(t_2, g)$, and $(t_2, g)$ is a henselian generator pair by Corollary 11.34.4. Theorem 9.28.23, part 2, shows that this step is of neither kind of Proposition 9.6.10. So a henselian generator pair can exist when neither kind exists.

### The property M of the field of a pair

**Proposition 11.37.6 (M of the field of a pair from the approximation type).** Let $(y, f')$ be a henselian generator pair with the generator $\theta'$ and the field $K'' = K_0(y, \theta')$.

1. $\delta = \operatorname{dist}(\theta', K_0(y)) \le 0$. So $\theta'$ is not in the closure of $K_0(y)$.
2. If $\theta'$ is a t-element over $K_0(y)$ (Definition 9.26.2), then M($K''$) holds.
3. If $y$ is in the closure of $K_0(\theta')$, or if $y$ is a t-element over $K_0(\theta')$, then M($K''$) holds.
4. In each case of parts 2 and 3, M($F$) holds and $F$ has a full good ring of corank $2$, with no hypothesis T5-M(2).
5. Let $f'$ be a t-element over $K_0(y)$, and let $\mu = \operatorname{dist}(f', K_0(y))$. Then $\theta'$ is a t-element over $K_0(y)$ if and only if $p\delta = \mu$, and if and only if there is no $b \in K_0(y)$ with $\nu(f' - b) > p\delta$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It follows Steps 3 to 5 of the proof of Corollary 9.4.21. Through these steps it uses Theorem 3.47.2, Proposition 3.45.10 and Theorem 3.58.7, which are results of this project with their cited input, and Lemma 3.58.4, which is known in substance. Part 5 is Proposition 9.26.8, a result of this project. Part 4 uses Lemma 11.31.3, with the cited input [Ful93, Section 2.6].

*Proof.* (1) Let $b \in K_0(y)$. Then $b - a \in K$, so $\nu(\theta' - b) = \nu(\theta - (b - a)) < 0$, because the step is in case 3. So $\delta \le 0 < \infty$.

(2) By Lemma 11.37.2, part 1, $y$ is transcendental over $K_0$. The field $K_0(y)$ lies between $K_0$ and $F$, so it is immediate over $K_0$, and its value group $\Gamma \cong \mathbb{Z}^2$ is free of rank $m$. As in Step 3 of the proof of Corollary 9.4.21, $K_0(y)$ is in Setting RF in case (b), and Theorem 3.47.2, part 3, gives M($K_0(y)$). The approximation type of $\theta'$ over $K_0(y)$ is transcendental, so Lemma 3.58.4, part 2, gives a pseudo Cauchy sequence in $K_0(y)$ of transcendental type with the limit $\theta'$. The field $K''$ is a valued function field over $k$ of rank one. Theorem 3.58.7, with $K''$ in the place of $F$, $E = K_0(y)$ and $t = \theta'$, gives M($K_0(y)(\theta')$) = M($K''$).

(3) By Lemma 11.37.2, part 1, $\theta'$ is transcendental over $K_0$, and as in part 2 Theorem 3.47.2 gives M($K_0(\theta')$). If $y$ is in the closure of $K_0(\theta')$, then this closure is a field (Lemma 3.57.1, part 1), so it contains $K_0(\theta')(y) = K''$. So $K_0(\theta')$ is dense in $K''$, and Proposition 3.45.10 with $E = K_0(\theta')$ and $s = 1$ gives M($K''$). This is Step 4 of the proof of Corollary 9.4.21. If $y$ is a t-element over $K_0(\theta')$, then Lemma 3.58.4, part 2, and Theorem 3.58.7 give M($K''$), as in part 2. This is Step 5 of that proof.

(4) This is Lemma 11.37.2, part 4.

(5) Apply Proposition 9.26.8 with $B = K_0(y)$, $\theta_0 = \theta'$ and $w = f'$. Its parts 1 to 3 assume that $w$ is a t-element over $B$ and that $\delta \le 0$. The second assumption is part 1. Part 2 of Proposition 9.26.8 is the claim. $\square$

By part 1, Step 4 of the proof of Corollary 9.4.21 never applies with $g = y$ and $h = \theta'$. It can apply with $g = \theta'$ and $h = y$, and this is the first case of part 3.

### Descent from the henselization

**Theorem 11.37.7 (descent of generators from $h(K)$).** Put $N = h(K)$. Let $w \in f + \wp(N)$ and $z \in N$ with $N = h(k(x, w, z))$. Put $\Lambda_z = \operatorname{dist}(z, k(x, w)^{ac})$ and $\Lambda_w = \operatorname{dist}(w, k(x, z)^{ac})$, and assume that $\Lambda_z < \infty$ and $\Lambda_w < \infty$. Then there are $y, a \in K$ such that $(y, f + \wp(a))$ is a henselian generator pair. If $z \in K$, we can take $y = z$, and only $\Lambda_w < \infty$ is needed. If $w \in f + \wp(K)$, we can take $f + \wp(a) = w$, and only $\Lambda_z < \infty$ is needed.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemmas 9.4.3 and 9.4.4, results of this project, Lemma 3.52.1, and the facts (a), (b) and (M2) of Sections 3.45 and 3.55. It needs no property M.

*Proof.* Write $w = f + \wp(c)$ with $c \in N$. The field $N$ is algebraic over $k(x, w, z)$ and has the transcendence degree $4$, so $x_1, x_2, w, z$ are algebraically independent over $k$. The field $N$ is henselian, and the valuation is not trivial on $k(x)$. The field $K$ is dense in $N$ by (M2) of Section 3.55.

Step 1: a partner in $K$. Choose $z' \in K$ with $\nu(z' - z) > \Lambda_z$. Apply Lemma 9.4.4 with $H = N$, $B = k(x, w)$, $\eta = z$ and $\eta' = z'$. Here $\eta$ is transcendental over $B$, $\Lambda = \Lambda_z < \infty$, $L = h(B(z)) = N$, and $z' \in K \subseteq L$. So $h(k(x, w, z')) = N$. If $z \in K$, take $z' = z$, and Step 1 is not needed.

Step 2: the distance of $w$ does not change. By Lemma 9.4.3, part 2, the isomorphism $\varphi$ of $k(x, w, z)$ onto $k(x, w, z')$ over $k(x, w)$ with $\varphi(z) = z'$ keeps $\nu$. The field $N$ is a henselization of both fields by Step 1, so by fact (a) $\varphi$ extends to a valued embedding $\Phi \colon N \to N$. Its image is a henselian field that contains $k(x, w, z')$, so it contains $h(k(x, w, z')) = N$ (Lemma 3.52.1, part 1), and $\Phi$ is an automorphism of $N$. Extend $\Phi$ to an automorphism $\bar\Phi$ of $\bar\Omega$. Then $\nu \circ \bar\Phi$ extends the valuation of the henselian field $N$, so $\nu \circ \bar\Phi = \nu$ (fact (b)). The map $\bar\Phi$ fixes $w$, and it maps $k(x, z)^{ac}$ onto $k(x, z')^{ac}$. So
$$\operatorname{dist}(w, k(x, z')^{ac}) = \sup_{\alpha \in k(x, z)^{ac}}\nu(\bar\Phi(w - \alpha)) = \Lambda_w.$$

Step 3: a representative in $K$. Choose $a \in K$ with $\nu(a - c) > \max(0, \Lambda_w)$, and put $f' = f + \wp(a)$. Then $f' - w = \wp(a - c) = (a - c)^p - (a - c)$, and $\nu((a - c)^p) > \nu(a - c)$, because $\nu(a - c) > 0$. So $\nu(f' - w) = \nu(a - c) > \Lambda_w$. Apply Lemma 9.4.4 with $H = N$, $B = k(x, z')$, $\eta = w$ and $\eta' = f'$. Here $w$ is transcendental over $B$ by the transcendence degree of $N = h(k(x, z', w))$, $\Lambda = \Lambda_w < \infty$ by Step 2, $L = h(B(w)) = N$ by Step 1, and $f' \in K \subseteq L$. So $h(k(x, z', f')) = N$. With $y = z'$ this says $K \subseteq h(K_0(y, f'))$. If $w \in f + \wp(K)$, take $c \in K$ and $a = c$. Then $f' = w$, and Steps 2 and 3 are not needed. $\square$

**Corollary 11.37.8 (henselian generator pairs and the generators of $h(K)$).** Put $N = h(K)$, so that $N = N_2$ for the data $(x, t_1, t_2)$, and $\wp(\theta) = f$ is a defect step over $N_2$.

1. If $(y, f')$ is a henselian generator pair, then $f' \in \mathrm{Gen}(N_2)$ with the partner $y$ (Definition 9.28.26), so condition (a) of Theorem 9.28.27 holds for the step over $N_2$.
2. If condition (a) of Theorem 9.28.27 holds with an element $w \in f + \wp(N_2)$ and a partner $z$ such that $\Lambda_z < \infty$ and $\Lambda_w < \infty$, as in Theorem 11.37.7, then the step has a henselian generator pair.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It follows from Lemma 11.37.2 and Theorem 11.37.7.

*Proof.* The field $h(F) = N_2(\theta)$ has the degree $p$ over $N_2$ by the first paragraph of the proof of Lemma 11.37.2, and it is immediate over $N_2$. So the step is a defect step over $N_2$. (1) Lemma 11.37.2, (b), gives $N_2 = h(k(x, f', y))$, and $f' \in f + \wp(K) \subseteq f + \wp(N_2)$. (2) This is Theorem 11.37.7. $\square$

So, up to the finiteness of two distances, the step has a henselian generator pair if and only if its class over $h(K)$ meets $\mathrm{Gen}(h(K))$. By Theorem 9.28.27, item 1, the condition (Alt2') of Definition 9.28.26 gives an element of $\mathrm{Gen}(h(K))$ in the class. We do not know if the two distances are finite for this element. Lemma 9.4.1 gives a finite distance to $B^{ac}$ for an element of transcendental type over $B$ with a finite distance to $B$.

Section 9.60 gives more when $\tau_x(K) = 2$, with the invariant $\tau_x$ of Setting G of Section 9.60. The field $K$ is in $\mathcal{P}_2$, so it is in Setting G with the elements $x$. Let $w, z$ be as in Theorem 11.37.7. The field $K$ is algebraic over $K_0(w, z)$, because $K \subseteq N$. Setting G puts the henselization of $F$ in the completion $\hat F$, and a big field for $K$ need not contain $F^h$, because $\theta \notin \hat K$. So we use $F$. Setting G takes a henselization of $F$ inside $\hat F$, so by fact (a), $F^h$ has a valued embedding over $F$ into $\hat F$. We extend it to an embedding of $\bar\Omega$ into a big field $\mathbb{M}$ for $F$ of Section 9.60. The field $\mathbb{M}$ is also a big field for $K$, as in the proof of Lemma 9.60.1, part 2. The valuation of $\mathbb{M}$ restricted to the image of $\bar\Omega$ extends the valuation of the henselian field $F^h$, so by fact (b) the embedding keeps $\nu$. It maps the algebraic closures in $\bar\Omega$ onto the algebraic closures in $\mathbb{M}$, so the distances do not change. If $\tau_x(K) = 2$, then Lemma 9.60.2 with $a = w$ and $b = z$ gives $\Lambda_z < \infty$ and $\Lambda_w < \infty$. So, when $\tau_x(K) = 2$, Theorem 11.37.7 needs no hypothesis on the distances, the step has a henselian generator pair if and only if condition (a) of Theorem 9.28.27 holds, and condition (vi) of Problem 11.37.9 says that condition (a) fails. The proof of Theorem 11.37.7 uses the method of Theorem 9.60.4: two perturbations by Lemma 9.4.4, and the first one is over a base that need not lie in $K$. Theorem 9.60.4 also gives a T5 field directly. By Lemma 9.60.1, part 2, $\tau_x(F) = \tau_x(K)$. So, if $\tau_x(K) = 2$ and $F^h = h(K_0(t'_1, t'_2))$ for some $t'_1, t'_2 \in F^h$, then Theorem 9.60.4, part 2, gives a T5 field $K'$ of $F$ with $F \subseteq h(K')$. This is what Problem 11.37.9 asks for. Also, a step that fails condition (ii) of Problem 11.34.10 has a full good ring of corank $2$ with no hypothesis, by Corollary 9.60.11, part 1, because $F/K$ is separable, and by Lemma 11.31.3. The proofs of the statements of this section do not use Section 9.60.

### The smallest open statement

**Problem 11.37.9 (a defect step with no henselian generator pair).** Let $K$ be a T5 field with $m = 2$, and let $F = K(\theta)$ with $\wp(\theta) = f$ be in case 3 of Proposition 3.50.12. Assume the conditions (i) to (iv) of Problem 11.34.10, and these two conditions.

- (v) For each presentation $K = K_0(y, t)$ and each representative $f' \notin K_0(y)$, the polynomial $G$ of Theorem 11.37.3 for $r = f'$ has $n_\lambda(G) \ge p$, with $\lambda = \operatorname{dist}(t, K_0(y))$.
- (vi) For each $w \in f + \wp(h(K))$ and each $z \in h(K)$ with $h(K) = h(k(x, w, z))$, $\Lambda_z = \infty$ or $\Lambda_w = \infty$.

Find a T5 field $K''$ of $F$ with $F \subseteq h(K'')$, for example a henselian generator pair, or show that no step satisfies these conditions.

Status: open. This statement is not in Lean.

Each step that fails (v) or (vi) has a henselian generator pair, by Theorem 11.37.3 and Theorem 11.37.7. Given T5-M(2), it then has a full good ring of corank $2$ (Lemma 11.37.2, part 4). The same holds with no hypothesis if the pair satisfies a condition of Proposition 11.37.6. Condition (v) implies condition (ii): if $t$ is in the closure of $K_0(y)$, then the representative of Proposition 11.34.7, part 1, has $\partial f'/\partial t \ne 0$, and Proposition 11.37.4, part 4 (b), gives $n_\infty(G) = 1$. Given T5-M(2), Theorem 11.31.12, part 2, says that the solution asked for gives a full good ring of $F$, and that a full good ring of $F$ gives such a field $K''$. So, given T5-M(2) and a positive answer to Problem 3.50.20 in the form of the remark after Problem 11.34.10, part 2 of Problem 11.31.13 is Problem 11.37.9. A shorter form of the open question is this: does each Artin-Schreier defect step over a T5 field with $m = 2$ have a henselian generator pair? A positive answer, with T5-M(2), solves Problem 11.34.10. We do not know a step that satisfies (i) to (vi), and we do not know if such a step exists. A negative answer to the shorter question does not solve Problem 11.34.10, because the T5 field $K''$ of Theorem 11.31.12 need not have the form $K_0(y, \theta')$.

### Exercises

1. Let $d = 2$ and $\lambda < \infty$ in Proposition 11.37.4, so that $H(Z) = c_1Z + c_2Z^2$ with $c_2 \ne 0$. Show directly that $n_\lambda(G) = 2$ if and only if $\gamma_2 + 2\lambda \le \gamma_1 + \lambda$. Hint: the second root of $H$ is $-c_1/c_2$.
2. Let $p = 2$ in Example 11.37.5, with $b \ne 0$. Show that the second root of $G$ is $t + b/\kappa$, and that $n_\lambda(G) = 1$ if and only if $\nu(b) - \nu(\kappa) < \lambda$. Hint: $G = (X - t)(\kappa(X - t) + b)$.
3. Let $H$ be a field of characteristic $p$, and let $u \in H$. Show that $X^p - X - u$ is irreducible over $H$ if it has no root in $H$. Hint: if $\alpha$ is a root, then the roots are $\alpha + i$ with $i \in \mathbb{F}_p$, and the coefficient of $X^{e - 1}$ of a factor of degree $e$ is $-(e\alpha + j)$ with $j \in \mathbb{F}_p$.
4. In Proposition 11.37.4, part 1, let $P = X^2 + y$ and $Q = X + 1$. Compute $c_1 = P'(t) - rQ'(t)$ and $Q(t)\,dr/dt$, and check that they are equal. Hint: $dr/dt = (t^2 + 2t - y)/(t + 1)^2$.
5. In Example 11.37.5, part 3, let $p = 3$, $y = t_1$, $t = t_2$, $c = t_1$ and $\kappa = x_1^{-2}$. Show that $t_2^3 \in K_0(t_1, r)$ and that $K/K_0(t_1, r)$ is purely inseparable of degree $3$. Show also that $K = K_0(t_2, r)$. Hint: $t_2^3 = x_1^2(r - t_1)$.
6. Let $(y, f')$ be a henselian generator pair, and let $b \in K_0(y)$. Show that $(y, f' + \wp(b))$ is a henselian generator pair with the same field $K''$. Hint: $K_0(y, f' + \wp(b)) = K_0(y, f')$ and $K_0(y, \theta' + b) = K_0(y, \theta')$.

### What this section does not prove

- It does not solve Problem 11.34.10. It does not show that a step that satisfies (i) to (iv) has a henselian generator pair, and it does not show that it has none. Problem 11.37.9 is open.
- It does not show that each full good ring of $F$ comes from a henselian generator pair. Given T5-M(2), Theorem 11.31.12 needs only a T5 field $K''$ of $F$ with $F \subseteq h(K'')$, and $K''$ need not have the form $K_0(y, \theta')$.
- The test of Theorem 11.37.3 is one way. A count $n_\lambda(G) \ge p$ does not show that $K \not\subseteq h(K_0(y, r))$.
- It does not show that the distances $\Lambda_z$ and $\Lambda_w$ of Theorem 11.37.7 are finite for the elements of $\mathrm{Gen}(h(K))$, or for the element that (Alt2') gives, when $\tau_x(K) \le 1$. When $\tau_x(K) = 2$ they are finite by Lemma 9.60.2, but then it does not show that condition (a) of Theorem 9.28.27 holds.
- It does not prove T5-M(2). Lemma 11.37.2, part 4, uses M($K''$), and Proposition 11.37.6 gives M($K''$) only when an approximation type is transcendental or a generator is dense.
- It does not give an explicit defect step that satisfies a condition of Proposition 11.37.6 and none of the cases of Section 11.34.
- It does not treat the immediate purely inseparable steps over a T5 field, the other open step of degree $p$ of Section 11.31.

### Status

- Lemma 11.37.2, Theorem 11.37.3, Proposition 11.37.4, Example 11.37.5, Proposition 11.37.6, Theorem 11.37.7 and Corollary 11.37.8 are results of this project, not in a journal. No outside referee has read these proofs.
- Theorem 11.37.3, Proposition 11.37.4, Example 11.37.5, Theorem 11.37.7 and parts 1 to 3 of Lemma 11.37.2 need no property M and no Target T5. Theorem 11.37.3 uses Proposition 11.31.10, part 1. Theorem 11.37.7 uses Lemmas 9.4.3 and 9.4.4. These are results of this project, and they have had no outside reading.
- Lemma 11.37.2, part 4, is conditional on M($K''$), which follows from T5-M(2). It passes from M($F$) to a full good ring by Lemma 11.31.3, with the cited input [Ful93, Section 2.6]. Proposition 11.37.6 gives M($K''$) through Theorem 3.47.2, Proposition 3.45.10 and Theorem 3.58.7, as in Corollary 9.4.21. These are results of this project, with their cited input. T5-M(2) is open in the cell 4 of Chapter 9.
- The remark after Corollary 11.37.8 cites Lemmas 9.60.1 and 9.60.2, Theorem 9.60.4 and Corollary 9.60.11. These are results of this project from the a8 research notes, not in a journal. They were checked only by an internal referee report on those notes, and no outside expert has read them. Corollary 9.60.11 is relative to Theorem 4.1.2. The proofs of the statements of this section do not use Section 9.60.
- Problem 11.37.9 is open. Problems 11.34.10 and 11.31.13 stay open.
- These facts were checked by a computer with sympy: the count of Proposition 11.37.4, part 2, against the roots, for random polynomials with roots $s^e\cdot u$ over $\mathbb{F}_p(s)$ with the $s$-adic valuation, $p \in \{2, 3, 5\}$, 300 trials each, with random $\lambda$ and with $\lambda$ equal to the values of the roots; the factorization of Example 11.37.5, part 1, and its Taylor coefficients at $t$ for $p \in \{2, 3, 5, 7\}$; the identity $c_1 = Q(t)\,dr/dt$ of Proposition 11.37.4, part 1, for three pairs $P, Q$; the identity of Exercise 4; and the value $3\sigma/2$ of the numerical case after Example 11.37.5, for $\sigma = 1$. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. M is `Singularity.HasPropertyM`, the data of Target T5 are `Singularity.T5Data`, good rings of corank $1$ are `Singularity.IsGoodRing`, and the step from M to local uniformization is `Singularity.hasLocalUniformization_of_hasPropertyM`.

### Notes and references

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through the facts (a) and (b) of Section 3.45, the henselization, its universal property and the unique extension of the valuation of a henselian field, in Lemma 11.37.2, Theorem 11.37.3 and Theorem 11.37.7.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: the lemma of Gauss, in Lemma 11.37.2, part 2, and through Exercise 5 of Section 11.34 in Theorem 11.37.3, part 1.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Section 2.6, through Lemma 11.31.3, in Lemma 11.37.2, part 4, and Proposition 11.37.6, part 4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Advances in Mathematics 221 (2009). Mentioned: Theorem 1.5, the complete case, in the introduction.
- The count of Proposition 11.37.4, part 2, is the usual reading of the Newton polygon of $G(t + Z)$ at the slope $\lambda$. The idea to bound the degree of a henselization by the conjugates in a ball is the idea of Krasner's lemma, fact (c) of Section 3.45.
