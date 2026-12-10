---
title: The step of algebraic type
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book, Abh56s, Vaq07]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The step of algebraic type

This section stays a research report. Volume 9, Part 9, Sections 9.5 to 9.7 (The proof of Target T5) write the step of algebraic type again for students and list the cases that stay open.

This section gives the fifty-ninth research result. Section 3.58 lifts the property M of Definition 3.45.3 along an immediate transcendental step $E \subseteq E(t)$ when $t$ is a limit of a pseudo Cauchy sequence (pCs) in $E$ of transcendental type. This section studies the other kind of step, where the pCs is of algebraic type. It does not solve this step. It proves three things. First, the structure of the step (Propositions 3.59.4 and 3.59.5). A monic polynomial $g$ of least degree $d$ whose value along the pCs is not eventually constant is irreducible over the henselization $E^h$, each root $\eta$ of $g$ is a limit of the same pCs, $d$ is a power of $p$, and $E^h(\eta)|E^h$ is an immediate extension with defect $d$. Second, two sufficient conditions for M($E(t)$). The first one (H1, Theorem 3.59.13) uses another order of the tower. The second one (H2, Theorem 3.59.14) gives M only for a finite extension of $E(t)$ inside its henselization, and the step down from there is open (Question 3.59.15). Third, examples in characteristic 2. Proposition 3.59.20 gives an explicit element $z$, not in the closure of the base field $K_0$, for which the step of Test 2 of Section 3.58 has algebraic type and M still holds. The section does not prove local uniformization in characteristic $p$ in dimension 4 or more. That problem stays open.

Why this step matters. An induction on the transcendence defect has to cross immediate transcendental steps (Section 3.58). Theorem 3.58.7 crosses the steps of transcendental type. A step of algebraic type is the next obstruction, and Test 2 (Proposition 3.58.12) shows that it occurs over a base with M. The results below show where the method of Theorem 3.58.7 stops in such a step: the multiplicity $d$ of the polynomial $g$ stays $d$ under every move of that method, and it drops only at a center $\eta$ that lies outside $E(t)$.

### Setting and definitions

In this section $k$ is an algebraically closed field of characteristic $p > 0$. Valued function fields over $k$, rank one, states, monomials, later states and the property M($F$) are those of Definitions 3.45.1 to 3.45.3, and we use the facts (a) to (f) on henselizations of Section 3.45. Pseudo Cauchy sequences, limits, the numbers $\gamma_\rho$, the transcendental and the algebraic type, the Hasse derivatives $f^{[i]}$ and the approximation type are those of Definitions 3.58.1 and 3.58.2. The index set $\Lambda$ of a pCs is totally ordered and has no largest element. The *breadth* of a pCs $(c_\rho)$ is $\delta = \sup_\rho \gamma_\rho \in \mathbb{R} \cup \{\infty\}$. We write $\nu(t - E) = \{\nu(t - c) : c \in E\}$.

Closure. Let $\Omega$ be a valued field of rank one and let $M \subseteq \Omega$ be a subfield. The *closure* of $M$ in $\Omega$ is the set of the $y \in \Omega$ such that for each real number $\Lambda_0$ there is $c \in M$ with $\nu(y - c) > \Lambda_0$. It is a field. Indeed, sums are clear. For $y, y'$ in the closure and $c, c' \in M$ near to them, $yy' - cc' = y(y' - c') + c'(y - c)$, and for $y \ne 0$ and $\nu(y - c) > \nu(y)$ we have $\nu(c) = \nu(y)$ and $1/y - 1/c = (c - y)/(yc)$. So $M$ is dense in a field $M' \subseteq \Omega$ (in the sense of Section 3.45) if $M'$ lies in the closure of $M$, and by Lemma 3.45.5, part 4, the converse holds too. If $y$ lies in the closure of $M$, then $M$ is dense in $M(y)$.

**Definition 3.59.1 (Setting S).** We say that we are in *Setting S* if the following hold.

1. $(E, \nu)$ is a valued function field over $k$ of rank one with residue field $k$, and M($E$) holds.
2. $F = E(t)$ is a valued function field over $k$ that extends $E$, the element $t$ is transcendental over $E$, and $F|E$ is immediate.
3. $(c_\rho)_{\rho \in \Lambda}$ is a pCs in $E$ with the limit $t$. It is of algebraic type, and it has no limit in $E$.
4. $d \ge 1$ is the least degree of a monic polynomial $f \in E[X]$ such that $\nu(f(c_\rho))$ is not eventually constant, and $g \in E[X]$ is a monic polynomial of degree $d$ with this property.
5. $F^h$ is a henselization of $F$, $E^h \subseteq F^h$ is the henselization of $E$ inside it, and $\Omega$ is an algebraic closure of $F^h$ with the unique extension of $\nu$ (fact (b) of Section 3.45). The roots of $g$ in $\Omega$, with multiplicity, are $\eta_1, \dots, \eta_d$. We write $\eta = \eta_1$ and $z = t - \eta$.

The *main case* is the case $E = k(x_1, \dots, x_m, t_1)$ with $m \ge 1$, where $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ and $t_1$ is transcendental over $k(x) = k(x_1, \dots, x_m)$. Then $E$ is in Setting RF (Definition 3.46.1), so M($E$) holds by Theorem 3.47.2, part 3, and $\operatorname{trdeg}_k F = m + 2$.

Status: a definition of this project.

Lean: `Singularity.T5SettingS.SettingS` (tamnd/singularity-lean#886, box G1 of the Lean plan of Target T5). The structure `Singularity.T5SettingS.FullSettingS` adds the residue field, the property M of $E$ and the function fields. In Lean a pCs is indexed by $\mathbb{N}$, as in `Singularity.IsPseudoCauchySeq`.

We do not assume that $\delta$ is finite. Lemma 3.59.2 proves it.

### The structure of the step

**Lemma 3.59.2 (the breadth).** In Setting S:

1. $\nu(t - c) < \delta$ for each $c \in E$, and for each $c \in E$ there is $\rho$ with $\nu(t - c) < \gamma_\rho$. So $(\gamma_\rho)$ is cofinal in $\nu(t - E)$, and $\delta = \sup \nu(t - E)$.
2. $\delta < \infty$.
3. Let $(c_\rho)$ be any pCs in a valued field $L$, let $b$ be an element of a valued field extension of $L$, and let $\rho_1 \in \Lambda$ with $\nu(b - c_\rho) = \gamma_\rho$ for all $\rho \ge \rho_1$. Then $b$ is a limit of $(c_\rho)$.

Status: a result of this project. The proof is elementary.

Lean: parts 1 and 2 are `Singularity.T5SettingS.SettingS.exists_lt`, `Singularity.T5SettingS.SettingS.exists_bound`, `Singularity.T5SettingS.SettingS.hasFiniteDistance` and `Singularity.T5SettingS.SettingS.bound_iff`, and part 3 is `Singularity.T5SettingS.isPseudoLimit_of_le`, `Singularity.T5SettingS.isPseudoLimit_of_eventually_eq` and `Singularity.T5SettingS.eventually_valuation_sub_eq_of_not_isPseudoLimit` (tamnd/singularity-lean#886, box G1). Lean states the breadth with bounds and does not define the supremum.

*Proof.* (1) Let $c \in E$, and assume that $\nu(t - c) \ge \gamma_\rho$ for all $\rho$. The family $(\gamma_\rho)$ is strictly increasing and $\Lambda$ has no largest element, so $\nu(t - c) > \gamma_\rho$ for all $\rho$. Then $\nu(c - c_\rho) = \nu((c - t) + (t - c_\rho)) = \gamma_\rho$ for all $\rho$, and $c \in E$ is a limit. This contradicts Setting S. So some $\gamma_\rho$ is larger than $\nu(t - c)$, and $\nu(t - c) < \delta$. Since $\gamma_\rho = \nu(t - c_\rho) \in \nu(t - E)$, the family is cofinal.

(2) Assume $\delta = \infty$. Let $f \in E[X]$ be nonzero. Then $f(t) \ne 0$, because $t$ is transcendental over $E$. The Taylor formula at $t$ gives $f(c_\rho) - f(t) = \sum_{i \ge 1} f^{[i]}(t)(c_\rho - t)^i$. The coefficients do not depend on $\rho$, and $\nu(c_\rho - t) = \gamma_\rho$ is larger than each real number from some index on. So $\nu(f(c_\rho) - f(t)) > \nu(f(t))$ eventually, and $\nu(f(c_\rho)) = \nu(f(t))$ eventually. Then the pCs is of transcendental type, which is false.

(3) Let $\rho < \rho_1$, and take $\sigma \ge \rho_1$ with $\sigma > \rho$. Then $b - c_\rho = (b - c_\sigma) + (c_\sigma - c_\rho)$, with the values $\gamma_\sigma > \gamma_\rho$. So $\nu(b - c_\rho) = \gamma_\rho$. $\square$

**Lemma 3.59.3 (dichotomy).** Let $L$ be a valued field, let $(c_\rho)$ be a pCs in $L$, and let $f \in L[X]$ have degree $n \ge 1$. Assume that each nonzero $f^{[i]}$ with $i \ge 1$ has an eventually constant value $\beta_i$ along $(c_\rho)$. Then there are $h \in \{1, \dots, n\}$ and $\rho_1 \in \Lambda$ such that for each $\rho \ge \rho_1$ and each limit $y$ of $(c_\rho)$ in a valued field extension of $L$
$$\nu(f(y) - f(c_\rho)) = \beta_h + h\gamma_\rho =: D_\rho,$$
and $D_\rho$ is strictly increasing in $\rho$. Exactly one of the following holds.

- (A) $\nu(f(c_\rho))$ is eventually a constant $A$, and eventually $D_\rho > A$. For each limit $y$ and each large $\rho$ we have $f(y) = f(c_\rho)(1 + \varepsilon_\rho)$ with $\nu(\varepsilon_\rho) > 0$, so $\nu(f(y)) = A$.
- (B) $\nu(f(c_\rho)) = D_\rho$ eventually, and $\nu(f(y)) \ge \sup_\rho D_\rho > \nu(f(c_\rho))$ for each limit $y$ and each large $\rho$.

Status: a result of this project. It is the lemma of Kaplansky in the form of Lemma 3.58.3, with no assumption on the type ([Kap42]; [KV, Lemmas 5.1 and 5.2]). We give a complete proof.

This statement is not in Lean.

*Proof.* The values $\beta_i$ are finite, because the $c_\rho$ are pairwise distinct and a nonzero polynomial has finitely many roots. Let $y$ be a limit. The Taylor formula gives $f(y) - f(c_\rho) = \sum_{i \ge 1} f^{[i]}(c_\rho)(y - c_\rho)^i$, and the same formula with $y$ replaced by $c_\sigma$ for $\sigma > \rho$, since $\nu(c_\sigma - c_\rho) = \gamma_\rho = \nu(y - c_\rho)$. For $i \ne j$ the numbers $\beta_i + i\gamma_\rho$ and $\beta_j + j\gamma_\rho$ are equal for at most one $\rho$, because $\gamma_\rho$ is strictly increasing. So the order of these numbers is eventually fixed, and they are eventually pairwise distinct. Let $h$ be the index of the eventual strict minimum. Then $\nu(f(y) - f(c_\rho)) = \nu(f(c_\sigma) - f(c_\rho)) = D_\rho$ for $\sigma > \rho \ge \rho_1$, and $D_\rho$ is strictly increasing because $h \ge 1$. Put $A_\rho = \nu(f(c_\rho))$.

Case 1: $A_\rho < D_\rho$ for some $\rho \ge \rho_1$. For $\sigma > \rho$, the identity $f(c_\sigma) = f(c_\rho) + (f(c_\sigma) - f(c_\rho))$ gives $A_\sigma = A_\rho$, and $D_\sigma > D_\rho > A_\sigma$. So the inequality holds for all $\sigma \ge \rho$. This is (A), and $f(y) = f(c_\rho) + (f(y) - f(c_\rho))$ gives $\varepsilon_\rho = (f(y) - f(c_\rho))/f(c_\rho)$ with the value $D_\rho - A > 0$.

Case 2: $A_\rho \ge D_\rho$ for all $\rho \ge \rho_1$. For $\sigma > \rho \ge \rho_1$ we get $A_\sigma \ge D_\sigma > D_\rho$, so $f(c_\rho) = f(c_\sigma) - (f(c_\sigma) - f(c_\rho))$ has the value $D_\rho$. So $A_\rho = D_\rho$ for $\rho \ge \rho_1$. For a limit $y$, the two terms of $f(y) = f(c_\rho) + (f(y) - f(c_\rho))$ have the value $D_\rho$, so $\nu(f(y)) \ge D_\rho$ for all $\rho \ge \rho_1$. This is (B). In (A) the value is eventually constant, and in (B) it is strictly increasing, so the two cases exclude each other. $\square$

**Proposition 3.59.4 (the root of $g$ and the defect).** In Setting S:

1. The pCs $(c_\rho)$ has no limit in $E^h$.
2. Each nonzero $f \in E^h[X]$ of degree $< d$ has an eventually constant value along $(c_\rho)$. So $d$ is also the least degree over $E^h$ of a monic polynomial whose value is not eventually constant.
3. $g$ is irreducible over $E^h$, and $d \ge 2$.
4. For each $c \in E^h$ and each $j$ we have $\nu(c - \eta_j) = \nu(t - c) < \delta$. Each root $\eta_j$ is a limit of $(c_\rho)$, and $\nu(g(c_\rho)) = d\gamma_\rho$ for all $\rho$. Also $\nu(t - \eta_j) \ge \delta$ for all $j$, and
$$\nu(g(c)) = d\,\nu(t - c) < d\delta \le \nu(g(t)) \quad \text{for each } c \in E^h.$$
5. $E^h(\eta)|E^h$ is immediate of degree $d$. For each nonzero $f \in E^h[X]$ of degree $< d$ we have $f(\eta) = f(c_\rho)(1 + \varepsilon_\rho)$ with $\nu(\varepsilon_\rho) > 0$ for large $\rho$.
6. $d = p^e$ with $e \ge 1$, and $E^h(\eta)|E^h$ is a defect extension with the defect $d$.

Status: a result of this project, with cited input: the density of a field of rank one in its henselization (Theorem 4.2.11, part 3, of this volume, quoted from Engler and Prestel; see also Lemma 3.58.5), the unique extension of the valuation of a henselian field (fact (b) of Section 3.45, from [Kuh-book]), and the theorem of Ostrowski (Volume 3, Theorem 3.1.4, from [Kuh-book]) for part 6. The proof is new in this form, and it is not yet in a journal. Parts 3, 5 and 6 are known facts on limit key polynomials in another language (Remark 3.59.6).

Lean: box G2 of the Lean plan of Target T5 (tamnd/singularity-lean#886). Parts 1 to 5 are proved: `Singularity.T5SettingS.SettingS.not_isPseudoLimit_of_mem_henselization`, `Singularity.T5SettingS.SettingS.isEventuallyConstValue_of_natDegree_lt`, `Singularity.T5SettingS.SettingS.irreducible_mapHenselization`, `Singularity.T5SettingS.SettingS.isPseudoLimit_of_aeval_eq_zero`, `Singularity.T5SettingS.SettingS.finrank_adjoin` and `Singularity.T5SettingS.SettingS.isImmediateOver_adjoin`. The proofs use the roots of the polynomials in place of Lemma 3.59.3. Part 6 is `Singularity.T5SettingS.SettingS.exists_eq_prime_pow`, and it takes the theorem of Ostrowski as the hypothesis `Singularity.T5SettingS.OstrowskiImmediate`. Lean proves this hypothesis when $\Omega$ is algebraically closed, as in Setting S, and $p$ is the characteristic exponent of the residue field, `Singularity.T5SettingS.ostrowskiImmediate_holds`, from Theorem 3.1.4 of Volume 3 (tamnd/singularity-lean#3026), so it is no longer open.

*Proof.* The field $E$ has rank one, so it is dense in $E^h$ by Theorem 4.2.11, part 3. By Lemma 3.45.5, part 4, for each $b \in E^h$ and each real number $\Lambda_0$ there is $c \in E$ with $\nu(b - c) > \Lambda_0$. By Lemma 3.59.2, part 2, $\delta$ is finite.

(1) Let $b \in E^h$ be a limit. Take $c \in E$ with $\nu(b - c) > \delta$. Then $\nu(c - c_\rho) = \nu((c - b) + (b - c_\rho)) = \gamma_\rho$ for all $\rho$, because $\gamma_\rho < \delta$. So $c \in E$ is a limit, which contradicts Setting S.

(2) Assume the contrary, and let $f \in E^h[X]$ be a polynomial of least degree $n$, with $1 \le n < d$, whose value is not eventually constant. Its nonzero Hasse derivatives $f^{[i]}$ with $i \ge 1$ have smaller degree, so their values are eventually constant. By Lemma 3.59.3 we are in case (B), and $\nu(f(c_\rho)) = D_\rho$ is eventually strictly increasing. The element $t$ is transcendental over the algebraic extension $E^h$ of $E$, so $B = \nu(f(t))$ is finite, and $D_\rho < B$ for all large $\rho$ by (B). Fix $\rho_0$. For $\rho > \rho_0$ we have $c_\rho = c_{\rho_0} + (c_\rho - c_{\rho_0})$, so $\nu(c_\rho) \ge \kappa := \min(\nu(c_{\rho_0}), \gamma_{\rho_0})$. Write $f = \sum_j a_jX^j$, choose $a'_j \in E$ with $\nu(a_j - a'_j) > B + j\max(0, -\kappa)$, and put $f' = \sum_j a'_jX^j \in E[X]$. Then for $\rho > \rho_0$
$$\nu((f - f')(c_\rho)) \ge \min_j\big(\nu(a_j - a'_j) + j\kappa\big) > B,$$
so $\nu(f'(c_\rho)) = D_\rho$ for all large $\rho$. So $f' \ne 0$, $\deg f' < d$, and the value of $f'$ is not eventually constant. A constant multiple of $f'$ is monic, and this contradicts the choice of $d$.

(3) If $g = g_1g_2$ with monic $g_1, g_2 \in E^h[X]$ of degree $< d$, then by part 2 the values of $g_1$ and $g_2$ are eventually constant, and so is the value of $g$. This is false. If $d = 1$, then $g = X - b$ with $b \in E$, and $g^{[1]} = 1$ has the value $0$. Case (B) of Lemma 3.59.3 holds with $h = 1$, so $\nu(c_\rho - b) = \gamma_\rho$ for all large $\rho$, and $b$ is a limit by Lemma 3.59.2, part 3. This contradicts Setting S. So $d \ge 2$.

(4) Let $\Omega_0$ be the algebraic closure of $E^h$ in $\Omega$. It is an algebraic closure of $E^h$, and it contains the roots $\eta_j$. Step a. Let $c \in E^h$. Since $g$ is irreducible over $E^h$ (part 3), for each $i, j$ there is an automorphism $\sigma$ of $\Omega_0$ over $E^h$ with $\sigma(\eta_i) = \eta_j$. The valuation $\nu \circ \sigma$ of $\Omega_0$ extends $\nu$ on $E^h$, and $E^h$ is henselian, so $\nu \circ \sigma = \nu$ by fact (b). So $\nu(c - \eta_j) = \nu(\sigma(c - \eta_i)) = \nu(c - \eta_i)$, and $\nu(g(c)) = \sum_j \nu(c - \eta_j) = d\,\nu(c - \eta)$. Step b. The nonzero derivatives $g^{[i]}$ with $i \ge 1$ have degree $< d$, so their values are eventually constant, and the value of $g$ is not. So $g$ is in case (B) of Lemma 3.59.3, and $a_\rho = \nu(c_\rho - \eta) = \nu(g(c_\rho))/d$ is strictly increasing for $\rho \ge \rho_1$. For $\rho_1 \le \rho < \sigma$, the identity $c_\sigma - c_\rho = (c_\sigma - \eta) - (c_\rho - \eta)$ with $a_\sigma > a_\rho$ gives $\gamma_\rho = a_\rho$. So $\nu(t - \eta) \ge \min(\nu(t - c_\rho), \nu(c_\rho - \eta)) = \gamma_\rho$ for all $\rho \ge \rho_1$, and $\nu(t - \eta) \ge \delta$. By Step a the same holds for each $\eta_j$. Step c. Let $c \in E^h$. Since $t \notin E^h$, Lemma 3.58.5, part 1, with $L = F$, gives $\nu(t - c) \in \nu(t - E^h) = \nu(t - E)$, so $\nu(t - c) < \delta$ by Lemma 3.59.2, part 1. Then $c - \eta_j = (c - t) + (t - \eta_j)$ with $\nu(t - \eta_j) \ge \delta > \nu(t - c)$, so $\nu(c - \eta_j) = \nu(t - c)$. For $c = c_\rho$ this gives $\nu(c_\rho - \eta_j) = \gamma_\rho$ for all $\rho$, so each $\eta_j$ is a limit, and $\nu(g(c_\rho)) = d\gamma_\rho$. Finally $\nu(g(c)) = d\,\nu(t - c) < d\delta \le \sum_j \nu(t - \eta_j) = \nu(g(t))$.

(5) By part 3, $[E^h(\eta) : E^h] = d$, and each element of $E^h(\eta)$ is $f(\eta)$ with $f \in E^h[X]$ of degree $< d$. Let $f \ne 0$ have degree $< d$. If $\deg f = 0$ the claim is clear. If $\deg f \ge 1$, then by part 2 the values of $f$ and of its derivatives are eventually constant, and Lemma 3.59.3 with the limit $y = \eta$ (part 4) is in case (A). So $f(\eta) = f(c_\rho)(1 + \varepsilon_\rho)$ with $\nu(\varepsilon_\rho) > 0$, and $\nu(f(\eta)) \in \nu(E^h)$. If $\nu(f_1(\eta)) = \nu(f_2(\eta))$, then the residue of $f_1(\eta)/f_2(\eta)$ is the residue of $f_1(c_\rho)/f_2(c_\rho) \in E^h$ for one large $\rho$. So the extension adds no values and no residues.

(6) The field $E^h$ is henselian, its residue field $k$ has the characteristic $p$, and $E^h(\eta)|E^h$ has degree $d$ with $e = f = 1$ by part 5. Volume 3, Theorem 3.1.4, gives $d = p^e$ for some $e \ge 0$, and $e \ge 1$ since $d \ge 2$. The defect is $d/(1 \cdot 1) = d$ (Volume 3, Definition 3.2.1). $\square$

So the root $\eta$ is a limit of the same pCs as $t$, and it generates a defect extension of $E^h$ of degree $d$. In particular $E^h$ is not algebraically maximal.

**Proposition 3.59.5 (values on $E[t]$).** In Setting S:

1. For each nonzero $a \in E^h[X]$ of degree $< d$ we have $a(t) = a(c_\rho)(1 + \varepsilon_\rho)$ with $\nu(\varepsilon_\rho) > 0$ for large $\rho$. In particular $\nu(a(t)) = \nu(a(c_\rho))$ for large $\rho$.
2. Let $1 \le i < d$ with $g^{[i]} \ne 0$, and let $\beta_i$ be the eventual value of $\nu(g^{[i]}(c_\rho))$. Then $\beta_i \ge (d - i)\delta$. For large $\rho$, the term of index $d$ is the strict minimum in $g(t) - g(c_\rho) = \sum_{i=1}^d g^{[i]}(c_\rho)(t - c_\rho)^i$, with the value $d\gamma_\rho$.
3. $\nu(g(t)) > \nu(g(c))$ for each $c \in E^h$.
4. For each $n \ge 1$ the set $S(n) = \{\nu(f(t)) : f \in E[X] \text{ monic}, \deg f = n\}$ has no largest element.
5. For $G \in E[X]$ with the $g$-adic expansion $G = \sum_j G_jg^j$, $\deg G_j < d$, put $\nu_1(G) = \min_j(\nu(G_j(t)) + j\,\nu(g(t)))$. Then $\nu(G(t)) \ge \nu_1(G)$, and the inequality is strict for some $G$ of degree $d$.
6. Let $(g_\sigma)_{\sigma \in \mathbb{N}}$ be monic polynomials of degree $d$ in $E[X]$ such that $\nu(g_\sigma(t))$ is strictly increasing and cofinal in $S(d)$, and let $\nu_\sigma$ be the $g_\sigma$-truncation, defined as $\nu_1$ in part 5 with $g_\sigma$ in place of $g$. Such a family exists. Each $G \in E[X]$ with $\deg G \le d$ is stabilized: $\nu_\sigma(G) = \nu(G(t))$ for large $\sigma$. So if some $G \in E[X]$ is not stabilized, the least degree $d_2$ of such a $G$ satisfies $d_2 > d$.

Status: a result of this project, with the cited input of Proposition 3.59.4 (density, the unique extension of the valuation). The proof is new in this form, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) If $\deg a = 0$ the claim is clear. Otherwise $a(t) \ne 0$, the values of $a$ and of its derivatives are eventually constant by Proposition 3.59.4, part 2, and Lemma 3.59.3 with $y = t$ is in case (A).

(2) Over $\Omega$ we have $g(c + Y) = \prod_j (Y + (c - \eta_j))$, so $g^{[i]}(c) = e_{d-i}(c - \eta_1, \dots, c - \eta_d)$, the elementary symmetric function of degree $d - i$. By Proposition 3.59.4, part 4, each $c_\rho - \eta_j$ has the value $\gamma_\rho$, so $\nu(g^{[i]}(c_\rho)) \ge (d - i)\gamma_\rho$. The value of $g^{[i]} \ne 0$ is eventually $\beta_i$ by the choice of $d$, and $\gamma_\rho$ tends to $\delta$ from below, so $\beta_i \ge (d - i)\delta$. For large $\rho$ the term of index $i < d$ has the value $\beta_i + i\gamma_\rho \ge (d - i)\delta + i\gamma_\rho > d\gamma_\rho$, because $\delta > \gamma_\rho$. The term of index $d$ has the value $d\gamma_\rho$, because $g^{[d]} = 1$.

(3) This is Proposition 3.59.4, part 4.

(4) Let $f$ be monic of degree $n$. Then $f(t) \ne 0$. Since $F|E$ is immediate, there is $\kappa \in E$ with $\nu(\kappa) = \nu(f(t))$, and the residue of $f(t)/\kappa$ is the residue of some $r \in E$ with $\nu(r) = 0$. Then $f - r\kappa$ is monic of degree $n$, and $\nu(f(t) - r\kappa) > \nu(f(t))$.

(5) The inequality holds term by term. Take $f = g$ in part 4, with $\kappa$ and $r$ as there, and put $G = g - r\kappa$. Then $G_0 = -r\kappa$ and $G_1 = 1$, so $\nu_1(G) = \min(\nu(r\kappa), \nu(g(t))) = \nu(g(t)) < \nu(G(t))$.

(6) The set $S(d) \subseteq \mathbb{R}$ has no largest element by part 4, so it contains a strictly increasing sequence that is cofinal in it, and each value is the value of a monic polynomial of degree $d$. If $\deg G < d$, then $\nu_\sigma(G) = \nu(G(t))$ by definition. Let $\deg G = d$, and let $a$ be the coefficient of $X^d$ in $G$. Then $\nu(G(t)) - \nu(a) \in S(d)$. Since $S(d)$ has no largest element and the family is cofinal, there is $\sigma_0$ with $\nu(a\,g_\sigma(t)) > \nu(G(t))$ for $\sigma \ge \sigma_0$. The $g_\sigma$-expansion is $G = a\,g_\sigma + R_\sigma$ with $\deg R_\sigma < d$, and $R_\sigma(t) = G(t) - a\,g_\sigma(t)$ has the value $\nu(G(t))$. So $\nu_\sigma(G) = \min(\nu(a\,g_\sigma(t)), \nu(G(t))) = \nu(G(t))$. $\square$

The second plateau. Every monic polynomial of degree $d$ is $g + a$ with $\deg a < d$. So $S(d) = \nu(g(t) - E[t]_{<d})$, where $E[t]_{<d}$ is the set of the polynomials in $t$ over $E$ of degree $< d$, and $\delta_2 = \sup S(d)$ is the distance of $g(t)$ from $E[t]_{<d}$. The first plateau is $S(1) = \nu(t - E)$, with the supremum $\delta$. What is proved is $\nu(g(t)) \ge d\delta$ (Proposition 3.59.4, part 4). The set $S(d)$ also contains values below $d\delta$, for example $\nu((t - c)^d) = d\,\nu(t - c)$ for $c \in E$. Both $\nu(g(t)) > d\delta$ (Example 3.59.18) and $\nu(g(t)) = d\delta$ (Example 3.59.19) occur.

**Remark 3.59.6 (the language of key polynomials; heuristic in part).** The truncations $\nu_\rho(G) = \min_i(\nu(G^{[i]}(c_\rho)) + i\gamma_\rho)$ form a family of valuations on $E[X]$ of degree 1. Each $G$ of degree $< d$ is stabilized: $\nu_\rho(G) = \nu(G(t))$ for large $\rho$. The polynomial $g$ is not stabilized, since $\nu_\rho(g) = d\gamma_\rho < d\delta \le \nu(g(t))$ for large $\rho$. So $g$ is a monic polynomial of least degree that the family does not stabilize. This part is proved: the claim on $G$ follows from case (A) of Lemma 3.59.3 with the limit $t$ (Proposition 3.59.5, part 1), because there all the terms of index $i \ge 1$ of the Taylor formula at $c_\rho$ have values larger than $\nu(G(c_\rho)) = \nu(G(t))$, and the claim on $g$ is Proposition 3.59.5, parts 2 and 3. The rest of this remark is quoted and not checked. In the language of Vaquié [Vaq07], $g$ is then a limit key polynomial, and the next valuation is the limit augmentation $\nu_1$ of Proposition 3.59.5, part 5. The relation between limit key polynomials and pCs of algebraic type is the subject of J. Novacoski and M. Spivakovsky, Key polynomials and pseudo-convergent sequences, arXiv 1611.05679. If some polynomial is not stabilized by the family $(g_\sigma)$ of Proposition 3.59.5, part 6, the next limit key polynomial has a degree $d_2 > d$ (proved there), and $d_2$ is a multiple of $d$ (quoted from this theory, not checked). Nothing in this section assumes that the chain of key polynomials is finite.

Status: heuristic in the quoted part. The proved part is stated with its proof above.

This statement is not in Lean.

### The residue picture

**Proposition 3.59.7 (reduction at a center of $E^h$).** In Setting S let $c \in E^h$, $\gamma = \nu(t - c)$ and $\mu \in E^h$, $\mu \ne 0$.

1. If $\nu(\mu) = \gamma$, then $g(c + \mu T)/g(c) \in \mathcal{O}_\Omega[T]$, and its reduction is $(1 + \alpha T)^d = 1 + \alpha^dT^d$, where $\alpha \ne 0$ is the residue of $\mu/(c - t)$. The residue of $(t - c)/\mu$ is $-1/\alpha$, the only root of the reduction, with the multiplicity $d$.
2. If $\nu(\mu) < \gamma$, the reduction of $g(c + \mu T)/\mu^d$ is $T^d$, and the residue of $(t - c)/\mu$ is its root $0$, with the multiplicity $d$.
3. If $\nu(\mu) > \gamma$, the reduction of $g(c + \mu T)/g(c)$ is $1$.
4. Parts 1 to 3 hold for each pair $(c', \mu')$ with $c', \mu' \in E^h$ and $\mu' \ne 0$. So for every recentering and rescaling over $E^h$, a root of the reduction at the residue of $(t - c')/\mu'$ has the multiplicity $d$.

Status: a result of this project, with the cited input of Proposition 3.59.4 (density, the unique extension of the valuation, and the theorem of Ostrowski for $d = p^e$). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* We have $g(c + \mu T) = \prod_j (c - \eta_j + \mu T)$, and $\nu(c - \eta_j) = \gamma$ for each $j$ by Proposition 3.59.4, part 4. (1) Divide by $g(c) = \prod_j (c - \eta_j)$. The quotient is $\prod_j (1 + \mu T/(c - \eta_j))$, and each $\mu/(c - \eta_j)$ has the value $0$. Also $\nu(t - \eta_j) \ge \delta > \gamma$, so $(c - \eta_j) - (c - t)$ has a value larger than $\gamma$, and $\mu/(c - \eta_j)$ has the same residue $\alpha$ as $\mu/(c - t)$ for each $j$. So the reduction is $(1 + \alpha T)^d$, and $(1 + \alpha T)^{p^e} = 1 + \alpha^{p^e}T^{p^e}$ in characteristic $p$, by Proposition 3.59.4, part 6. The residue of $(t - c)/\mu$ is the inverse of the residue of $\mu/(t - c)$, which is $-\alpha$. (2) $g(c + \mu T)/\mu^d = \prod_j (T + (c - \eta_j)/\mu)$, and each $(c - \eta_j)/\mu$ has a positive value. (3) Each $\mu T/(c - \eta_j)$ has a positive value. (4) The proofs of parts 1 to 3 use only $c, \mu \in E^h$. $\square$

The method of Theorem 3.58.7 moves from $t$ to $t' = (t - c)/\mu$ with $c, \mu \in E$, and Proposition 3.59.7, part 4, says that the multiplicity $d$ stays the same under each such move, even with $c, \mu \in E^h$. In Test 2 the reduction is $1 + T^2$ with $\alpha = 1$ (Example 3.59.18). The following reading is heuristic. After the recentering $c' = c - \mu/\alpha$, with $\alpha$ lifted to $k$, the quotient $g(t)/g(c)$ is congruent to $(\alpha t')^d$ modulo elements of positive value, so the hypersurface $g(t) = 0$ looks like a hypersurface of order $d$ in the last variable, and it keeps this order after each move. The coefficients of the lower powers of $t'$ have positive values, but they need not lie in the maximal ideal of the ring of a state, so this is not a statement about a regular local ring.

**Proposition 3.59.8 (the order drops at the center $\eta$).** In Setting S put $Y = t - \eta = z$.

1. If $g = X^p - X - b$ with $b \in E$ and $\nu(z) > 0$, then $g(t) = z^p - z = -z(1 - z^{p-1})$, and $1 - z^{p-1}$ has the value $0$. So $g(t)$ has the order $1$ in $z$.
2. If $g = X^q - b$ with $q = p^e$ and $b \in E$, then $g(t) = z^q$, and the order stays $q$.

Status: a result of this project. The proof is elementary.

This statement is not in Lean.

*Proof.* The polynomials $X^p - X$ and $X^q$ are additive in characteristic $p$. So $g(\eta + Y) - g(\eta)$ is $Y^p - Y$ in case 1 and $Y^q$ in case 2, and $g(\eta) = 0$. In case 1, $\nu(z^{p-1}) > 0$. $\square$

So for a separable $g$ of Artin-Schreier form, the multiplicity drops at once when the center may lie in $E^h(\eta)$. The center $\eta$ is not in $F$ (Theorem 3.59.14, part 3). This is the whole difficulty: the coordinate $z$ in which the order drops is defined over $E(\eta)$, not over $E$.

### Two sufficient conditions

**Theorem 3.59.9 (the other order).** In Setting S, let $E = E_0(b)$ with $k \subseteq E_0$ and $b \in E$. Then $F = E_0(t)(b)$. Assume that M($E_0(t)$) holds, and that $b$ is a limit of a pCs in $E_0(t)$ of transcendental type, or that $b$ is transcendental over $E_0(t)$ and lies in the closure of $E_0(t)$ in $F$. Then M($F$) holds.

Status: a result of this project, with the cited input of Theorem 3.58.7. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* $F = E(t) = E_0(b, t) = E_0(t)(b)$ is a valued function field over $k$ of rank one, and $k \subseteq E_0(t) \subseteq F$. In the second case $E_0(t)$ is dense in $E_0(t)(b)$, and Remark 3.58.8 gives a pCs in $E_0(t)$ of transcendental type with the limit $b$. Theorem 3.58.7 with the base $E_0(t)$ and the element $b$ gives M($E_0(t)(b)$). $\square$

**Proposition 3.59.10 (a criterion on $g$).** In Setting S, let $E = E_0(b)$ with $k \subseteq E_0$ and $b$ transcendental over $E_0$, and put $s = g(t) \in F$. Closures are taken in $\Omega$.

1. Let $g = A(X) - b\,B(X)$ with $A, B \in E_0[X]$ and $B \ne 0$. Then $E_0(t, b) = E_0(t, s)$. The element $b$ lies in the closure of $E_0(t)$ if and only if $s$ does. The element $b$ is a limit of a pCs in $E_0(t)$ of transcendental type if and only if $s$ is.
2. Let $g = P(X) - b$ with an additive polynomial $P \in E_0[X]$, for example $X^q$ or $X^p - X$. Then $s = P(z)$.
3. In the situation of part 2, if $z$ lies in the closure of $E_0(t)$, then so does $s$.
4. If $P = X^p - X$ and $\nu(z) > 0$, then $s$ lies in the closure of $E_0(t)$ if and only if $z$ does.
5. If $\eta$ is a limit of a pCs $(e_r)$ in $E_0$, then $t$ is a limit of $(e_r)$. If in addition $(e_r)$ is of transcendental type over $E_0$ and M($E_0$) holds, then M($E_0(t)$) holds.

Status: a result of this project. Part 5 uses Proposition 3.59.4, part 4, and Theorem 3.58.7. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) The element $t$ is transcendental over $E_0$, so $B(t) \ne 0$, and $b = (A(t) - s)/B(t)$. So $E_0(t, b) = E_0(t, s)$. The map $\varphi(x) = (A(t) - x)/B(t)$ is a bijection of $\Omega$ onto itself and of $E_0(t)$ onto itself, with $\varphi(s) = b$ and $\nu(\varphi(x) - \varphi(x')) = \nu(x - x') - \nu(B(t))$. So $\varphi$ and its inverse map the closure of $E_0(t)$ onto itself, map pCs in $E_0(t)$ to pCs in $E_0(t)$, and map limits to limits. For a nonzero $f \in E_0(t)[X]$, the polynomial $f(\varphi(X))$ is nonzero, of the same degree, with coefficients in $E_0(t)$. So the transcendental type is kept in both directions.

(2) $P(t) - b = P(t) - P(\eta) = P(t - \eta)$, because $P$ is additive and $g(\eta) = 0$.

(3) $P$ has coefficients in $E_0$, and $P(y) - P(c) = P(y - c)$ has a large value when $\nu(y - c)$ is large.

(4) The direction "if" is part 3. Let $s$ lie in the closure of $L = E_0(t)$. We have $\nu(z^p) > \nu(z)$, so $\nu(s) = \nu(z) > 0$. Let $\Lambda_0 \ge \nu(s)$ be real. Choose $c \in L$ with $\nu(s - c) > \Lambda_0$. Then $\nu(c) = \nu(s) > 0$. For $N \ge 0$ put $w_N = -\sum_{i=0}^{N} c^{p^i} \in L$. Then $w_N^p - w_N = c - c^{p^{N+1}}$, so $y = z - w_N$ satisfies
$$y^p - y = s - c + c^{p^{N+1}}.$$
For large $N$ the right side has a value larger than $\Lambda_0$. Also $\nu(y) > 0$, because $\nu(z) > 0$ and $\nu(w_N) \ge \nu(c) > 0$. So $\nu(y^p - y) = \nu(y)$, and $\nu(z - w_N) > \Lambda_0$. So $z$ lies in the closure of $L$.

(5) $e_r \in E_0 \subseteq E^h$. By Proposition 3.59.4, part 4, $\nu(t - e_r) = \nu(e_r - \eta)$, and this is the distance of the pCs at $r$. So $t$ is a limit of $(e_r)$. If the pCs is of transcendental type over $E_0$ and M($E_0$) holds, then Theorem 3.58.7 with the base $E_0$ gives M($E_0(t)$). $\square$

**Corollary 3.59.11 (the main case).** Let $F = k(x_1, \dots, x_m, y_1, y_2)$ be a valued function field over $k$ of rank one with residue field $k$, with $m \ge 1$, with $\nu(x_1), \dots, \nu(x_m)$ linearly independent over $\mathbb{Q}$, and with $x_1, \dots, x_m, y_1, y_2$ algebraically independent over $k$. If $y_2$ lies in the closure of $k(x, y_1)$ in $F$, or $y_2$ is a limit of a pCs in $k(x, y_1)$ of transcendental type, then M($F$) holds.

Status: a result of this project, with the cited input of Theorems 3.47.2 and 3.58.7. The proof is new, and it is not yet in a journal.

Lean: the case where $(y_1, y_2) = (t_1, t_2)$ are the data of Target T5-R (Definition 9.1.4) and $y_2$ is of transcendental type over $k(x, y_1)$ is the statement `Singularity.PropertyMSecondLevelTranscendental`. It is proved for each $p$ by `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds` (tamnd/singularity-lean#678, box A2 of the plan of Target T5). In these data $k(x, y_1)$ is immediate over $k(x)$, so the Lean proof takes M($k(x, y_1)$) from `Singularity.T4Final.rationalFieldM_holds` and the step from Target T9 (`Singularity.T9Assembly.propertyMPseudoLimitStep_holds`). The general form of the corollary is not in Lean.

*Proof.* The field $k(x, y_1)$ has rank one, and its residue field lies between $k$ and the residue field $k$ of $F$. So it is in Setting RF with $u_i = x_i$ and $y = y_1$, and Theorem 3.47.2, part 3, gives M($k(x, y_1)$). The element $y_2$ is transcendental over $k(x, y_1)$. Theorem 3.58.7, with Remark 3.58.8 in the dense case, gives M($k(x, y_1)(y_2)$) = M($F$). $\square$

In the main case $E = k(x, t_1)$, Corollary 3.59.11 gives M($F$) as soon as one pair $(y_1, y_2)$ of generators of $F$ over $k(x)$ has $y_2$ dense or of transcendental type over $k(x, y_1)$. With $(y_1, y_2) = (t, t_1)$ and $g = A - t_1B$, Proposition 3.59.10, part 1, turns this into a condition on $s = g(t)$ over $k(x, t)$.

**Lemma 3.59.12 (contraction).** Let $\Omega$ be a valued field of rank one, let $M \subseteq \Omega$ be a subfield, let $\eta, t \in \Omega$, and put $z = t - \eta$, with $z \ne 0$. Let $B = \{y \in \Omega : \nu(y - \eta) \ge \nu(z)\}$. Assume that there are $\Phi_n \in M[Y]$ for $n \ge 1$ and a real number $\kappa > 0$ such that:

- (i) $e_n = \nu(z - \Phi_n(\eta))$ tends to $\infty$;
- (ii) $\nu(\Phi_n(y) - \Phi_n(y')) \ge \nu(y - y') + \kappa$ for all $n$ and all $y, y' \in B$.

Then $\eta$ and $z$ lie in the closure of $M[t]$ in $\Omega$.

Status: a result of this project. The proof is elementary. We do not assume that $\Omega$ is complete.

This statement is not in Lean.

*Proof.* Fix $n$ with $e_n \ge \nu(z)$. Put $y_0 = t$ and $y_{j+1} = t - \Phi_n(y_j) \in M[t]$. We show $\nu(y_j - \eta) \ge \min(e_n, \nu(z) + j\kappa)$ by induction on $j$. For $j = 0$ we have $y_0 - \eta = z$. Assume the claim for $j$. Then $y_j \in B$, and $\eta \in B$. Now
$$y_{j+1} - \eta = (z - \Phi_n(\eta)) + (\Phi_n(\eta) - \Phi_n(y_j)),$$
and by (ii) its value is at least $\min(e_n, \nu(y_j - \eta) + \kappa) \ge \min(e_n, \nu(z) + (j + 1)\kappa)$. Let $\Lambda_0$ be real. Take $n$ with $e_n > \Lambda_0$ and then $j$ with $\nu(z) + j\kappa > \Lambda_0$. Then $y_j \in M[t]$ and $\nu(y_j - \eta) > \Lambda_0$. So $\eta$ lies in the closure of $M[t]$, and so does $z = t - \eta$. $\square$

**Theorem 3.59.13 (condition H1).** In Setting S, let $E = E_0(b)$ with $k \subseteq E_0$ and $b$ transcendental over $E_0$. Assume:

- (H1a) M($E_0(t)$) holds;
- (H1b) $b$ lies in the closure of $E_0(t)$, or $b$ is a limit of a pCs in $E_0(t)$ of transcendental type.

Then M($F$) holds. Condition (H1a) holds if M($E_0$) holds and $\eta$ is a limit of a pCs in $E_0$ of transcendental type (Proposition 3.59.10, part 5). It holds in the main case with $E_0 = k(x)$, because $k(x, t)$ is in Setting RF and Theorem 3.47.2, part 3, applies. If $g = A - bB$ as in Proposition 3.59.10, part 1, then (H1b) is equivalent to the same condition for $s = g(t)$. If $g = P - b$ with $P$ additive, then (H1b) holds as soon as $z$ lies in the closure of $E_0(t)$, and for $P = X^p - X$ and $\nu(z) > 0$ the case of the closure in (H1b) is equivalent to this. Lemma 3.59.12 gives a sufficient condition for $z$ to lie in the closure of $E_0(t)$.

Status: a result of this project, with the cited input of Theorems 3.47.2 and 3.58.7 and of Proposition 3.59.4. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The field $F = E_0(b, t)$ has transcendence degree 2 over $E_0$, so $b$ is transcendental over $E_0(t)$. In the main case $t$ is transcendental over $k(x)$ and $k(x, t) \subseteq F$ has rank one and residue field $k$, so it is in Setting RF. The rest is Theorem 3.59.9 and Proposition 3.59.10. $\square$

The line where H1 stops. If $b$ (equivalently $s$, when $g = A - bB$) has algebraic type over $E_0(t)$, then $F = E_0(t)(b)$ is again a step of algebraic type over a base with M, and Theorem 3.58.7 does not apply. When $F|E_0(t)$ is immediate, this is the only way in which (H1b) can fail for an element $b$ outside the closure of $E_0(t)$. For $g = X^q - b$ the criterion is one sided: $z$ in the closure gives $s = z^q$ in the closure, but $s$ in the closure gives only that $z$ lies in the closure of $E_0(t)^{1/q}$.

**Theorem 3.59.14 (condition H2).** In Setting S, assume that $g$ is separable and that the Krasner condition holds:

- (K) $\nu(z) > \nu(\eta - \eta_j)$ for each root $\eta_j \ne \eta$ of $g$.

Put $F' = F(\eta) = E(\eta)(t)$. Then:

1. $\eta \in F^h$. So $F \subseteq F' \subseteq F^h$ and $[F' : F] \le d$.
2. If M($E(\eta)$) holds, and $t$ (equivalently $z$) is a limit of a pCs in $E(\eta)$ of transcendental type, or is transcendental over $E(\eta)$ and lies in its closure, then M($F'$) holds.
3. $\eta \notin F$. So $F'|F$ is a proper finite extension inside $F^h$.
4. In the main case, let $g = P(X) - t_1$ with a monic $P \in k(x)[X]$. Then $E(\eta) = k(x, \eta)$, and M($E(\eta)$) holds.

Status: a result of this project, with the cited input of Krasner's lemma (fact (c) of Section 3.45, Volume 5, Lemma 4.10.1) and of Theorems 3.47.2 and 3.58.7. The proof is new, and it is not yet in a journal.

Lean: part 4 is box G4 of the Lean plan of Target T5 (tamnd/singularity-lean#921), and it is proved. In Setting S it is `Singularity.T5SettingSMain.SettingS.hasPropertyM_adjoin_root`, which uses box G3 under (K) with $g$ separable, and `Singularity.T5SettingSMain.SettingS.hasPropertyM_adjoin_root_of_mem_henselization`, which asks only that $\eta$ is in $F^h$. In the data of Part T5-R it is `Singularity.T5SettingSMain.hasPropertyM_adjoin_root_secondLevel`, with no extra hypothesis. The equality $E(\eta) = k(x, \eta)$ is `Singularity.T5SettingSMain.adjoin_insert_eq_of_aeval_eq`. The Lean statements do not ask that $P$ is monic. Part 1 is box G3 (`Singularity.T5SettingS.SettingS.mem_henselization_adjoin`, tamnd/singularity-lean#886), and parts 1 and 2 together are box G5 (`Singularity.T5SettingS.SettingS.hasPropertyM_adjoin_root`, tamnd/singularity-lean#898).

*Proof.* (1) The field $F^h$ is henselian, $t \in F^h$, and $\eta \in \Omega$ is separable algebraic over $F^h$, because $g \in F^h[X]$ is separable. The conjugates of $\eta$ over $F^h$ are roots of $g$, and by (K) we have $\nu(t - \eta) > \nu(\eta - \eta')$ for each conjugate $\eta' \ne \eta$. Krasner's lemma with $H = F^h$, $\alpha = \eta$ and $\beta = t$ gives $F^h(\eta) \subseteq F^h(t) = F^h$.

(2) The field $F'$ is a valued function field over $k$ of rank one, and $k \subseteq E(\eta) \subseteq F'$. If $z$ is a limit of a pCs $(e_r)$ in $E(\eta)$ of transcendental type, then $t = z + \eta$ is a limit of $(e_r + \eta)$, and $f(e_r + \eta) = f_1(e_r)$ with $f_1(X) = f(X + \eta) \in E(\eta)[X]$. So the shift by $\eta$ does not change the type. Theorem 3.58.7, with Remark 3.58.8 in the dense case, gives M($E(\eta)(t)$).

(3) The field $E$ is algebraically closed in $E(t)$. Indeed, let $\beta = a(t)/b(t) \in E(t)$ be algebraic over $E$, with $a, b \in E[X]$ and $b \ne 0$. Then $t$ is a root of $a(X) - \beta\,b(X) \in E(\beta)[X]$. If this polynomial is $0$, then $\beta$ is a quotient of two coefficients of $a$ and $b$, so $\beta \in E$. Otherwise $t$ is algebraic over $E(\beta)$, so over $E$, which is false. Now $\eta$ is algebraic over $E$, and $\eta \notin E$ by Proposition 3.59.4, part 3. So $\eta \notin F$.

(4) $t_1 = P(\eta)$, so $E(\eta) = k(x, t_1, \eta) = k(x, \eta)$. It has the transcendence degree $m + 1$ over $k$, so $\eta$ is transcendental over $k(x)$. As a subfield of $F' \subseteq F^h$ it has rank one, and its residue field is $k$, because $F^h|F$ and $F|E$ are immediate. So $E(\eta)$ is in Setting RF, and Theorem 3.47.2, part 3, gives M($E(\eta)$). $\square$

The Lean proof of part 4 also gets M($k(x, \eta)$) from Theorem 3.47.2, part 3 (`Singularity.T4Final.rationalFieldM_holds`, which rests on Target T1). The Lean form of that theorem asks that $k(x, \eta)/k(x)$ is immediate. So in Setting S the Lean statements ask that $E/k(x)$ is immediate. In the data of Part T5-R, `Singularity.IsRationalSecondLevel` gives this, so there the Lean statement has no extra hypothesis.

The line where H2 stops. Theorem 3.59.14 ends at M($F'$). The step from M($F'$) to M($F$) is Question 3.59.15. Lemma 3.45.8 goes the other way, from $F$ up to $F'$. For a purely inseparable $g = X^q - b$, the root $\eta$ is not in $F^h$, because $F^h|F$ is separable and $\eta \notin F$. Then H2 needs another descent, from the purely inseparable extension $F(\eta)$ to $F$.

**Question 3.59.15 (descent inside the henselization).** Let $F$ be a valued function field over $k$ of rank one with residue field $k$, and let $F \subseteq F' \subseteq F^h$ with $F'|F$ finite. If M($F'$) holds, does M($F$) hold?

Status: open. What is known is this.

- Lemma 3.45.8 is the other direction: M($F$) gives M($F'$).
- If $\operatorname{trdeg}_k F = 2$, the answer is yes, because M($F$) holds for each such $F$ (Proposition 3.59.16).
- For the fields of Propositions 3.50.5, 3.58.13, 3.59.20 and 3.59.22 the answer is yes, because M($F$) holds there.
- If the value group of $F$ is discrete and $\operatorname{trdeg}_k F \ge 3$, then Setting S does not occur over a subfield $E$ with $F = E(t)$ (Proposition 3.59.24). The question is not settled in this case.

A positive answer would give M($F$) in Setting S under the hypotheses of Theorem 3.59.14, parts 1 and 2. A non-uniform form is Question 9.85.25; a positive answer to it gives a positive answer here for every $F$ that has a state (Remark 9.85.26). A field $F$ with a state for which this question has the answer no for some $F'$ is a counterexample of Type I to Question 9.85.25 (Proposition 9.86.18).

Let $\tau$ be the invariant of Section 9.60. When $\tau = 2$ and $F'$ is generated by two elements over $K_0$, the answer is yes (Corollary 9.60.9). When $\tau = 1$, the question carries (N1) and (N2). If a field of (O1) whose data are not bi-closed has a henselian presentation $t'$ with M, the answer for $F \subseteq F(t'_1, t'_2)$ is no. A positive answer on $\tau = 1$, with (TERM) on (O1), gives M on the part of (O) with $\tau = 1$ (Corollary 9.66.15). The cases with $\tau = 1$ that are not henselian rational inside $F$ over $x$ are configuration (R\*), which is kind (K2), and bi-closed presentations that are not good, which is kind (K3) (Sections 9.66 and 9.74). On kinds (K2) and (K3) the answer is no at each instance (Corollary 9.77.3). If such a field has a state with parameters $y$, the negative instance moves to the purely transcendental base $k(y)$ (Corollary 9.88.11). So a positive answer on $\tau = 1$ makes them empty, and Question 9.77.12 asks whether kind (K2) is empty. (TERM) on all data of T5-R with $\tau = 1$ empties kind (K3) (Theorem 9.74.8). On (O1-bi, cont) with (TERM), the needed instance is the configuration (R) step of full $p$-degree (Remark 9.73.12).

This statement is not in Lean.

**Proposition 3.59.16 (transcendence degree 2).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with residue field $k$ and $\operatorname{trdeg}_k F = 2$. Then there are $y_1, y_2 \in F$, algebraically independent over $k$, with $F \subseteq k(y_1, y_2)^h$, and M($F$) holds. Setting S does not occur with such a field $F$.

Status: a result of this project, with cited input: the theorem of Abhyankar on local uniformization of surfaces (Volume 3, Theorem 4.1.4, from [Abh56s]), Steps 1 to 4 and 6 of the proof of Proposition 3.50.5 with their cited input, Theorem 3.47.2, and the Abhyankar inequality (Volume 3, Theorem 2.1.5, and Corollary 2.2.4). The proof is new, and it is not yet in a journal. The claim M($F$) alone is also the case of transcendence degree 2 of Theorem 3.48.7, which has a different proof with the cited input [CP19] and [CJS20]. The inclusion $F \subseteq k(y_1, y_2)^h$ and the last sentence are not part of that theorem.

This statement is not in Lean.

*Proof.* By Volume 3, Theorem 4.1.4, the valuation $\nu$ has local uniformization. By Volume 3, Proposition 4.1.6, applied to the empty set, there is an affine model $A$ of $F/k$ with $A \subseteq \mathcal{O}_F$ such that $S = A_{\mathfrak{m}_F \cap A}$ is regular. The ring $S$ is essentially of finite type over $k$, its fraction field is $F$, and $\nu$ dominates it. Its residue field lies between $k$ and the residue field $k$ of $F$, so it is $k$, and Lemma 3.43.2, (D1), gives $\dim S = 2$. Let $(y_1, y_2)$ be a regular system of parameters of $S$. Steps 1 to 4 and 6 of the proof of Proposition 3.50.5 use only these properties of $S$: a regular local ring, essentially of finite type over $k$, with residue field $k$, dominated by $\nu$, with the parameters $(y_1, y_2)$. They do not use the linear independence of values, which enters only in Step 5. They give that $y_1, y_2$ are algebraically independent over $k$ and that $S$, so also $F$, lies in $E'^h$ for $E' = k(y_1, y_2)$. Now $y_1 \in \mathfrak{m}_S$, so $\nu(y_1) > 0$, and $E'$ has rank one and residue field $k$. So $E' = k(y_1)(y_2)$ is in Setting RF with $m = 1$, and Theorem 3.47.2, part 3, gives M($E'$). The field $F$ is finitely generated and algebraic over $E'$, so finite over it, and it lies in $E'^h$. Lemma 3.45.8 gives M($F$).

Assume Setting S with $F = E(t)$. Then $\operatorname{trdeg}_k E = 1$, and the valuation is not trivial on $E$, because the values $\gamma_\rho$ lie in $\nu(E^\times)$. By the Abhyankar inequality (Volume 3, Theorem 2.1.5), $\operatorname{rr}\Gamma_E + \operatorname{trdeg}_k k \le 1$, and $\operatorname{rr}\Gamma_E \ge 1$. So equality holds, $\nu|_E$ is an Abhyankar valuation (Volume 3, Definition 2.2.3), and $\Gamma_E \cong \mathbb{Z}$ by Volume 3, Corollary 2.2.4. A subgroup of $\mathbb{R}$ isomorphic to $\mathbb{Z}$ is discrete, and Proposition 3.59.24 gives a contradiction. $\square$

**Remark 3.59.17 (the three conditions).** H1 (another order of the tower) is sufficient (Theorem 3.59.13). When $F|E_0(t)$ is immediate, it fails for $b$ outside the closure of $E_0(t)$ exactly when $b$ has algebraic type over $E_0(t)$. H2 (transcendental type over $E(\eta)$ and M($E(\eta)$), for a separable $g$ with (K)) gives M($F'$) for a finite extension $F'$ of $F$ inside $F^h$ (Theorem 3.59.14). It stops at the descent, Question 3.59.15. H0 (henselian rationality inside $F$) is sufficient (Proposition 3.59.25), but it needs the generator inside $F$, not inside $F^h$.

Status: a summary of the statements named in it. It adds no new claim.

This statement is not in Lean.

### Examples in characteristic 2

We use the data of Test 1 and Test 2 of Section 3.58: $p = 2$, $k = \overline{\mathbb{F}}_2$, $H = k((u^{\Gamma_0}))$ with $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $K_0 = k(u_1, u_2)$ with $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt2$, $\lambda = \sqrt2 - 1$, $s_n = 1 - \lambda^n$, $\tau_n = u_1u^{-v_n}$ with $\nu(\tau_n) = s_n$, $w = \sum_n \tau_n$, $c_N = \sum_{n \le N}\tau_n$, $\vartheta = u_1^{-2}w$, $t_1 = \vartheta^2 + \vartheta$, $E = K_0(t_1)$, $g = X^2 + X + t_1$, $c'_N = u_1^{-2}c_N$, and $t_2 = \vartheta + z$ with $z \in H$ transcendental over $K_0(\vartheta)$ and $\nu(z) > 0$. We put $F = E(t_2)$ and $\zeta = z^2 + z$. The field $H$ is henselian ([Kuh-book]; see also Theorem 4.2.7, a theorem of Krull), so it contains the henselizations of its subfields, and every field between $K_0$ and $H$ is immediate over $K_0$. The numbers below were computed by hand and checked again by a short computer program in exact arithmetic in $\mathbb{Z} + \mathbb{Z}\sqrt2$.

**Example 3.59.18 (Test 2).** Setting S holds for $E$, $t = t_2$, the pCs $(c'_N)$ and $g = X^2 + X + t_1$, with $d = 2$, $\delta = -1$, $\eta = \vartheta$, and $z = t_2 - \vartheta$.

1. The distances are $\gamma_N = \nu(t_2 - c'_N) = s_{N+1} - 2 = -1 - \lambda^{N+1}$. For $N = 1, \dots, 6$ they are $-4 + 2\sqrt2$, $6 - 5\sqrt2$, $-18 + 12\sqrt2$, $40 - 29\sqrt2$, $-100 + 70\sqrt2$, $238 - 169\sqrt2$, that is about $-1.1716$, $-1.0711$, $-1.0294$, $-1.0122$, $-1.0051$, $-1.0021$.
2. $\nu(g(c'_N)) = 2\gamma_N$, about $-2.3431$, $-2.1421$, $-2.0589$, $-2.0244$, $-2.0101$, $-2.0042$, all smaller than $d\delta = -2$. Also $\nu(g(t_2)) = \nu(z) > 0 > d\delta$: the strict case.
3. $g^{[1]} = 1$, so $\beta_1 = 0 \ge (d - 1)\delta = -1$, and $\beta_1 + \gamma_N > 2\gamma_N$.
4. With $\mu = c'_{N+1} - c'_N = u_1^{-2}\tau_{N+1}$ we have $\nu(\mu) = \gamma_N$, the reduction of Proposition 3.59.7, part 1, is $1 + T^2 = (1 + T)^2$ with $\alpha = 1$, and the residue of $(t_2 - c'_N)/\mu$ is $1$.

Status: a result of this project, with the cited input of Proposition 3.58.12. The numbers are a direct computation.

This statement is not in Lean.

*Proof.* The field $E$ has rank one, residue field $k$ and M($E$) by Proposition 3.58.12, part 1. By its part 2, $t_2$ is transcendental over $E$, $E(t_2)|E$ is immediate, and $t_2$ is a limit of $(c'_N)$ with $\gamma_N = s_{N+1} - 2 = -1 - \lambda^{N+1}$. By its part 4 the pCs is of algebraic type, and $\nu(g(c'_N)) = 2\gamma_N$ is strictly increasing. A limit $c \in E$ would have $\nu(t_2 - c) \ge \gamma_N$ for all $N$, so $\nu(t_2 - c) \ge -1$. But $\nu(\vartheta - c) < -1$ by Proposition 3.58.12, part 3, and $\nu(z) > 0$, so $\nu(t_2 - c) = \nu(\vartheta - c) < -1$. So there is no limit in $E$. By Proposition 3.59.4, part 3, $d \ge 2$, and $g$ has degree 2, so $d = 2$. The breadth is $\sup_N(-1 - \lambda^{N+1}) = -1$. The roots of $g$ are $\vartheta$ and $\vartheta + 1$, and $g(t_2) = z^2 + z$ (Proposition 3.59.8, part 1). The numbers: $\lambda^2 = 3 - 2\sqrt2$, $\lambda^3 = 5\sqrt2 - 7$, and so on, by $\lambda^{n+2} = \lambda^n - 2\lambda^{n+1}$. For part 4, $c'_N - t_2 = u_1^{-2}\sum_{n > N}\tau_n + z$ in characteristic 2, and its term of least value is $u_1^{-2}\tau_{N+1} = \mu$. So $\mu/(c'_N - t_2)$ has the residue $\alpha = 1$, and $-1/\alpha = 1$. $\square$

**Example 3.59.19 (the equality case).** Keep the data of Test 1. Let $(p_i, q_i)$ be the solutions of $p_i^2 - 2q_i^2 = -1$ in positive integers, $(1, 1)$, $(7, 5)$, $(41, 29)$, $(239, 169)$, and so on. Put
$$u = \sum_{i \ge 1}\tau_{2i-1} \in H, \qquad u_N = \sum_{i \le N}\tau_{2i-1} \in K_0.$$
Choose $\varepsilon = \sum_{n \ge 1} a_nu_1^{n!}$ with $a_n \in \{0, 1\}$, $a_n = 1$ for $n \le 5$, and $\varepsilon$ transcendental over $K_0(u)$. Put $t_1 = u_1 + u^2$, $E = K_0(t_1)$, $t_2 = u + \varepsilon$, $F = E(t_2)$ and $g = X^2 + t_1 + u_1 \in E[X]$. Then:

1. $\tau_{2i-1} = u_1^{1+p_i}u_2^{-q_i}$, and $\nu(\tau_{2i-1}) = s_{2i-1} = 1 - 1/(p_i + q_i\sqrt2)$. For $i = 1, \dots, 4$ these values are about $0.5858$, $0.9289$, $0.9878$, $0.9979$.
2. $u$ is transcendental over $K_0$, $\nu(u - c) < 1$ for each $c \in K_0$, and $(u_N)$ is a pCs in $K_0$ of transcendental type with the limit $u$ and $\gamma_N = s_{2N+1}$.
3. Such an $\varepsilon$ exists, and $\nu(\varepsilon) = 1$.
4. $\nu(u - c) < 1$ for each $c \in E$.
5. Setting S holds for $E$, $t = t_2$, the pCs $(u_N)$ and $g = (X + u)^2$, with $d = 2$, $\delta = 1$, $\eta = u$ (a double root) and $z = \varepsilon$. Here $g$ is inseparable.
6. $\nu(g(u_N)) = 2s_{2N+1}$, about $1.8579$, $1.9756$, $1.9958$, $1.9993$ for $N = 1, \dots, 4$, all smaller than $d\delta = 2$, and $\nu(g(t_2)) = \nu(\varepsilon^2) = 2 = d\delta$: the equality case. With $\varepsilon_n = \sum_{m \le n} a_mu_1^{m!} \in K_0$, the monic polynomials $g - \varepsilon_n^2$ have $\nu(g(t_2) - \varepsilon_n^2) \ge 2(n + 1)!$, with equality $4$, $12$, $48$, $240$ for $n = 1, \dots, 4$. So $\sup S(2) = \infty$.
7. $\operatorname{trdeg}_k F = 4$, and M($F$) holds. This is condition H1 with $E_0 = K_0$, $b = t_1 + u_1$ and $P = X^2$.

Status: a result of this project, with cited input: Proposition 3.58.9 and its cited input (Volume 5, Corollary 4.5.6, through [Kap42] and [Kuh10, Theorem 1.1]), and Theorems 3.47.2 and 3.58.7. The numbers are a direct computation. The proofs are new, and they are not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Write $\lambda^n = A_n + B_n\sqrt2$, so $v_n = (A_n, B_n)$ and $\tau_n = u_1^{1 - A_n}u_2^{-B_n}$. We have $\lambda = 1/(1 + \sqrt2)$, and $(1 + \sqrt2)^{2i-1} = p_i + q_i\sqrt2$ with $p_i^2 - 2q_i^2 = (-1)^{2i-1} = -1$. So $\lambda^{2i-1} = 1/(p_i + q_i\sqrt2) = -p_i + q_i\sqrt2$, that is $A_{2i-1} = -p_i$ and $B_{2i-1} = q_i$. This gives the formula for $\tau_{2i-1}$ and its value. The table of Test 1 agrees: $\tau_1 = u_1^2u_2^{-1}$, $\tau_3 = u_1^8u_2^{-5}$, $\tau_5 = u_1^{42}u_2^{-29}$.

(2) The proof of Proposition 3.58.9, parts 1 to 3, uses only these facts on $w$: its support is an infinite subset of $(0, 1)$ that is the set of values of its terms, all its coefficients are $1$, and the tail after $N$ terms has the value of its first term. The series $u$ has the same properties, with the support $\{s_{2i-1}\}$. So the same proof gives: $\nu(u - c) < 1$ for $c \in K_0$; $\nu(u - u_N) = s_{2N+1}$, so $(u_N)$ is a pCs with the limit $u$ and $\gamma_N = s_{2N+1}$; it has no limit in $K_0^h$, and it is of transcendental type over $K_0^h$ by Volume 5, Corollary 4.5.6; and $u$ is transcendental over $K_0$.

(3) The choices of $(a_n)_{n \ge 6}$ form an uncountable set. Two choices that first differ at $n_0$ give series whose difference has the value $n_0!$, so they give distinct elements of $H$. The field $K_0(u)$ is countable, so its algebraic closure in $H$ is countable. So some choice gives $\varepsilon$ transcendental over $K_0(u)$. Since $a_1 = 1$, $\nu(\varepsilon) = 1$.

(4) We have $E = K_0(u^2)$, since $t_1 = u_1 + u^2$. The element $u$ is transcendental over $K_0$, so there is a derivation $D$ of $K_0(u)$ over $K_0$ with $D(u) = 1$. It vanishes on $K_0(u^2)$, because $D(u^2) = 2u = 0$. Let $c \in E$, and write $c = a(u^2)/b(u^2)$ with $a, b \in K_0[X]$ and $b \ne 0$. Put $h(X) = X\,b(X^2) - a(X^2) \in K_0[X]$. Then $h \ne 0$, $h(u) = b(u^2)(u - c)$, and the derivative is $h' = b(X^2)$ in characteristic 2. So $u - c = h(u)/h'(u)$, and $\nu(u - c) = \nu(h(u)) - \nu(h'(u))$. The first Hasse derivative $h^{[1]}$ is $h'$. Apply Lemma 3.58.3 to $h$ and the pCs $(u_N)$ of part 2: by its part 3 for $h$ and for $h^{[1]}$, $\nu(h(u)) = \beta_0$ and $\nu(h'(u)) = \beta_1$, and by its part 4, $\beta_0 < \beta_1 + \gamma_N$ for large $N$. So $\nu(u - c) = \beta_0 - \beta_1 < \gamma_N < 1$.

(5) The element $t_1$ is transcendental over $K_0$, because $u$ is algebraic over $K_0(t_1)$. So $E$ is in Setting RF with $m = 2$ and $y = t_1$, inside $H$, and M($E$) holds by Theorem 3.47.2, part 3. The fields $E$ and $F$ lie in $H$, so they have rank one, the value group $\Gamma_0$ and the residue field $k$, and $F|E$ is immediate. We have $E(u) = K_0(u)$. If $t_2$ were algebraic over $E$, then $\varepsilon = t_2 - u$ would be algebraic over $K_0(u)$. So $t_2$ is transcendental over $E$. Since $\nu(u - u_N) = s_{2N+1} < 1 = \nu(\varepsilon)$, we get $\nu(t_2 - u_N) = s_{2N+1}$, so $t_2$ is a limit of $(u_N)$. In characteristic 2, $g = X^2 + u^2 = (X + u)^2$, and $\nu(g(u_N)) = 2s_{2N+1}$ is strictly increasing, so the pCs is of algebraic type. A limit $c \in E$ would have $\nu(t_2 - c) \ge 1$. But $\nu(u - c) < 1 = \nu(\varepsilon)$ by part 4, so $\nu(t_2 - c) = \nu(u - c) < 1$. So there is no limit in $E$. By Proposition 3.59.4, part 3, $d \ge 2$, so $d = 2$, and $\delta = \sup_N s_{2N+1} = 1$.

(6) $\nu(g(u_N)) = 2\nu(u - u_N) = 2s_{2N+1}$, and $2s_3 = 16 - 10\sqrt2 \approx 1.8579$. Next $g(t_2) = (t_2 + u)^2 = \varepsilon^2$, and $g(t_2) - \varepsilon_n^2 = (\varepsilon - \varepsilon_n)^2$. The value of $\varepsilon - \varepsilon_n = \sum_{m > n} a_mu_1^{m!}$ is at least $(n + 1)!$, with equality if $a_{n+1} = 1$, in particular for $n \le 4$. The polynomials $g - \varepsilon_n^2$ are monic of degree 2 over $E$.

(7) $t_1$ is transcendental over $K_0$ and $t_2$ over $E$, so $\operatorname{trdeg}_k F = 4$, and $u_1, u_2, t_2, t_1$ are algebraically independent. In characteristic 2, $t_1 = u_1 + (t_2 + \varepsilon)^2 = u_1 + t_2^2 + \varepsilon^2$. The element $\varepsilon^2$ lies in the closure of $K_0$, because $\nu(\varepsilon^2 - \varepsilon_n^2) \ge 2(n + 1)!$. So $t_1$ lies in the closure of $K_0(t_2)$. Corollary 3.59.11 with $x = (u_1, u_2)$ and $(y_1, y_2) = (t_2, t_1)$ gives M($F$). In the language of Theorem 3.59.13, $E = K_0(b)$ with $b = t_1 + u_1 = u^2$, and $g = X^2 - b$. $\square$

**Proposition 3.59.20 (an element at a finite distance from $K_0$).** In the Test 2 data put $y = u_1^3\vartheta = u_1w \in K_0(\vartheta)$, and for $\varepsilon_i \in \{0, 1\}$ with $\varepsilon_1 = 1$ put $z = \sum_{i \ge 1}\varepsilon_iy^i$.

1. The series defines an element of $H$, and $\nu(z - \sum_{i \le n}\varepsilon_iy^i) \ge (n + 1)\nu(y)$. For all but countably many choices of $(\varepsilon_i)$, the element $z$ is transcendental over $K_0(\vartheta)$. Fix such a choice.
2. $\nu(z) = \nu(y) = 3 - \sqrt2 \approx 1.5858$. For each $c \in K_0$ we have $\nu(z - c) < 2$, and $\sup \nu(z - K_0) = 2$. So $z$ does not lie in the closure of $K_0$, and Proposition 3.58.13 does not apply. The element $z$ lies in the closure of $K_0(\vartheta)$.
3. All statements of Proposition 3.58.12 and of Example 3.59.18 hold for this $z$. In particular $t_2 = \vartheta + z$ has algebraic type over $E$.
4. $\vartheta$ and $z$ lie in the closure of $K_0[t_2]$ in $H$.
5. M($F$) holds, and the valuation of $F$ has local uniformization.

Status: a result of this project, with the cited input of Propositions 3.58.9, 3.58.12 and 3.45.10 and of Lemma 3.45.6. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) We have $\nu(y) = 1 + \nu(w) = 1 + s_1 = 3 - \sqrt2 > 0$, and $\nu(y^i) = i\nu(y)$. For each $\gamma \in \Gamma_0$, only the finitely many $y^i$ with $i\nu(y) \le \gamma$ can have $\gamma$ in their support, so the coefficient of $u^\gamma$ in the sum is a finite sum. The support of the sum lies in the union of the supports of the $y^i$. Let $T$ be a nonempty subset of it, and $b \in T$. Then $T \cap (-\infty, b]$ lies in the union of finitely many well ordered sets, so it has a least element, which is the least element of $T$. So the support is well ordered, and $z \in H$. The bound on the tail is clear. The choices of $(\varepsilon_i)_{i \ge 2}$ form an uncountable set. Two choices that first differ at $i_0$ give elements whose difference has the value $i_0\nu(y)$, so they are distinct. The algebraic closure of the countable field $K_0(\vartheta)$ in $H$ is countable.

(2) The terms with $i \ge 2$ have values at least $2\nu(y) = 6 - 2\sqrt2 \approx 3.1716 > 2$. So $z = y + z_2$ with $\nu(z_2) > 2$, and $\nu(z) = \nu(y)$. For $c \in K_0$ we have $y - c = u_1(w - c/u_1)$, and $\nu(w - c/u_1) < 1$ by Proposition 3.58.9, part 1. So $\nu(y - c) < 2$, and $\nu(z - c) = \nu(y - c) < 2$. For $c = u_1c_N$ we get $\nu(z - c) = 1 + s_{N+1}$, which tends to $2$. For $N = 1, \dots, 4$ these values are about $1.8284$, $1.9289$, $1.9706$, $1.9878$. The partial sums $\sum_{i \le n}\varepsilon_iy^i$ lie in $K_0(\vartheta)$, and by part 1 they tend to $z$.

(3) The proof of Proposition 3.58.12 uses only $z \in H$, $\nu(z) > 0$, and the transcendence of $z$ over $K_0(\vartheta)$. Example 3.59.18 uses only Proposition 3.58.12.

(4) Apply Lemma 3.59.12 with $\Omega = H$, $M = K_0$, $\eta = \vartheta$, $t = t_2$, $\Phi_n(Y) = \sum_{i \le n}\varepsilon_i(u_1^3Y)^i \in K_0[Y]$ and $\kappa = 3$. (i) $z - \Phi_n(\vartheta) = \sum_{i > n}\varepsilon_iy^i$ has a value at least $(n + 1)(3 - \sqrt2)$, which tends to $\infty$. (ii) $\nu(\vartheta) = -2 + s_1 = -\sqrt2$. For $Y$ in the ball $\nu(Y - \vartheta) \ge \nu(z) > 0$ we get $\nu(Y) = -\sqrt2$. For $Y, Y'$ in the ball,
$$(u_1^3Y)^i - (u_1^3Y')^i = u_1^{3i}(Y - Y')\sum_{a + b = i - 1}Y^aY'^b$$
has a value at least $\nu(Y - Y') + 3i - (i - 1)\sqrt2 = \nu(Y - Y') + 3 + (i - 1)(3 - \sqrt2) \ge \nu(Y - Y') + 3$. So (ii) holds with $\kappa = 3$, and the lemma gives the claim.

(5) By part 4, $z$ lies in the closure of $K_0(t_2)$, and so does $\zeta = z^2 + z$, because the closure is a field. As in the proof of Proposition 3.58.13, part 2, which uses only the characteristic 2 and the transcendence of $z$ over $K_0(\vartheta)$, we have $t_1 = t_2^2 + t_2 + \zeta$, $F = K_0(t_2, \zeta)$, and $\zeta$ is transcendental over $K_0(t_2)$. M($K_0(t_2)$) holds by Proposition 3.58.12, part 5. The field $K_0(t_2)$ is dense in $K_0(t_2, \zeta)$, so Proposition 3.45.10 with $s = 1$ gives M($F$), and Lemma 3.45.6 gives local uniformization. $\square$

So Proposition 3.59.20 extends Proposition 3.58.13, where $z$ lies in the closure of $K_0$, to an element $z$ at the distance $2$ from $K_0$. In the language of Theorem 3.59.13 it is H1 with $E_0 = K_0$, $b = t_1$ and $P = X^2 + X$, and (H1b) holds by Proposition 3.59.10, part 3, and Lemma 3.59.12.

**Example 3.59.21 (the case that stays open).** Keep the Test 2 data, and let $z \in H$ be transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$, and not in the closure of $K_0(\vartheta)$.

- (a) For H1 one needs $\zeta$ in the closure of $K_0(t_2)$, or $\zeta$ of transcendental type over $K_0(t_2)$ (Proposition 3.59.10, part 1, with $A = X^2 + X$ and $B = 1$). By Proposition 3.59.10, part 4, the first case is equivalent to $z$ in the closure of $K_0(t_2)$, and so to $\vartheta$ in the closure of $K_0(t_2)$. Lemma 3.59.12 needs $z$ to be a contracting function of $\vartheta$ over $K_0$, and this fails when $z$ is not in the closure of $K_0(\vartheta)$. We cannot prove, for any explicit $z$, that $\vartheta$ is not in the closure of $K_0(t_2)$, and we do not know whether such a $z$ exists.
- (b) For H2: $g$ is separable, and (K) holds, because $\nu(\vartheta - (\vartheta + 1)) = 0 < \nu(z)$. The field $E(\vartheta) = K_0(\vartheta) = K_0(w)$ has M by Proposition 3.58.9, part 4. If $z$ is a limit of a pCs in $K_0(\vartheta)$ of transcendental type, then Theorem 3.59.14 gives M($F'$) for $F' = F(\vartheta) = K_0(\vartheta, z)$. The step from M($F'$) to M($F$) is Question 3.59.15.
- (c) If $z$ has algebraic type over $K_0(\vartheta)$, then H2 does not apply, and H1 is not known to apply. The problem repeats one level up.

Status: the claims in (a) and (b) are proved by the results named in them. The question whether M($F$) holds for such $z$ is open (Question 3.59.23). Section 9.20 adds the following. In (a), the lower bound $\operatorname{dist}(z, K_0(t_2)) \ge \operatorname{dist}(z, K_0(\vartheta))$ holds without the closure hypothesis (Proposition 9.20.12). Case (b) is settled directly, without Question 3.59.15: M($F$) holds, and $F$ lies in cell 3 (Theorem 9.20.17 and Corollary 9.20.19, part 3). Example 9.20.22 is an analogue of (b) over $k_*$. So the open part of Question 3.59.23 is contained in case (c) (Corollary 9.20.19).

This statement is not in Lean.

**Proposition 3.59.22 (the order $(\zeta, t_2)$).** Keep the Test 2 data, with any $z \in H$ transcendental over $K_0(\vartheta)$ and $\nu(z) > 0$. Assume that $\vartheta$ lies in the closure of $K_0(z)$ in $H$, or that the approximation type of $\vartheta$ over $K_0(z)$ is transcendental. Then M($F$) holds, and the valuation of $F$ has local uniformization.

Status: a result of this project, with the cited input of Krasner's lemma (fact (c) of Section 3.45), the henselization in Theorem 4.2.11, part 1 (quoted from Engler and Prestel), Lemmas 3.58.4 and 3.58.5, Theorems 3.47.2 and 3.58.7, and Proposition 3.45.10. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Step 1. As in the proof of Proposition 3.58.13, part 2, $\zeta = z^2 + z$ is transcendental over $K_0$, $t_1 = t_2^2 + t_2 + \zeta$, $F = K_0(\zeta)(t_2)$, and $t_2$ is transcendental over $K_0(\zeta)$, because $\operatorname{trdeg}_{K_0}F = 2$. The field $K_0(\zeta) \subseteq H$ has rank one and residue field $k$, so it is in Setting RF with $m = 2$ and $y = \zeta$, and M($K_0(\zeta)$) holds by Theorem 3.47.2, part 3.

Step 2. Let $L^h$ denote the henselization of a subfield $L$ of $H$ inside $H$, which is henselian. The element $z$ is a root of the separable polynomial $X^2 + X + \zeta$, whose other root is $z + 1$. Krasner's lemma with the henselian field $K_0(\zeta)^h$, $\alpha = z$ and $\beta = 0$ applies, because $\nu(0 - z) = \nu(z) > 0 = \nu(z - (z + 1))$. So $z \in K_0(\zeta)^h$. Then $K_0(\zeta) \subseteq K_0(z) \subseteq K_0(\zeta)^h$, and by Theorem 4.2.11, part 1, $K_0(z)^h = K_0(\zeta)^h$.

Step 3. Case 1: $\vartheta$ lies in the closure of $K_0(z)$. The field $K_0(\zeta)$ is dense in $K_0(\zeta)^h$, which contains $K_0(z)$ and $z$. So $\vartheta$ and $z$ lie in the closure of $K_0(\zeta)$, and so does $t_2 = \vartheta + z$. So $K_0(\zeta)$ is dense in $F = K_0(\zeta)(t_2)$, and Proposition 3.45.10 with $s = 1$ gives M($F$). Case 2: the approximation type of $\vartheta$ over $K_0(z)$ is transcendental. By Lemma 3.58.5, part 2, with $L = H$, it is transcendental over $K_0(z)^h = K_0(\zeta)^h$. The element $z$ lies in $K_0(\zeta)^h$, and the shift $c \mapsto c - z$ maps the balls of $t_2$ over $K_0(\zeta)^h$ onto the balls of $\vartheta$, with $f(c) = f_1(c - z)$ for $f_1(X) = f(X + z)$. So the approximation type of $t_2$ over $K_0(\zeta)^h$ is transcendental. By Lemma 3.58.5, part 2, again, it is transcendental over $K_0(\zeta)$. By Lemma 3.58.4, part 2, $t_2$ is a limit of a pCs in $K_0(\zeta)$ of transcendental type, and Theorem 3.58.7 gives M($K_0(\zeta)(t_2)$) = M($F$). In both cases Lemma 3.45.6 gives local uniformization. $\square$

This does not settle Question 3.59.23. We do not know an explicit $z$ outside the closure of $K_0(\vartheta)$ for which one of the two conditions of Proposition 3.59.22 holds, and we do not know an explicit $z$ for which both fail.

### The obstruction in one place

**Question 3.59.23 (the smallest open case).** Let $p = 2$, $k = \overline{\mathbb{F}}_2$, $K_0 = k(u_1, u_2) \subseteq H$ with $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt2$, $\vartheta = u_1^{-2}\sum_n u_1u^{-v_n}$, $t_1 = \vartheta^2 + \vartheta$, $E = k(u_1, u_2, t_1)$ and $g = X^2 + X + t_1$. Let $z \in H$ with $\nu(z) > 0$, transcendental over $K_0(\vartheta)$, and not in the closure of $K_0(\vartheta)$. Does M($E(\vartheta + z)$) hold?

Here $F = E(\vartheta + z) = k(u_1, u_2, t_2, \zeta)$ is a rational function field of transcendence degree 4 over $k$. The valuation has rank one, rational rank 2 and residue field $k$, and $F$ is immediate over $K_0$. M($E$) holds, and $t_2$ has algebraic type over $E$, with $d = 2$ and $\delta = -1$ (Example 3.59.18).

Status: answered. Corollary 9.31.8, part 3, answers this question: the answer is yes for every such $z$, since $h(K_0(\vartheta))$ is algebraically maximal (Corollary 9.31.7). Before Section 9.31 the question was open. The answer is yes when $\vartheta$ lies in the closure of $K_0(z)$ or has a transcendental approximation type over $K_0(z)$ (Proposition 3.59.22). Section 9.20 shows that the answer is yes whenever $z$ is of transcendental type over $K_0(\vartheta)$ (Corollary 9.20.19). So the question is open only in a part of case (c) of Example 3.59.21. The answer is yes for all $z$ if $h(K_0(\vartheta))$ has no immediate algebraic extension outside its completion (Proposition 9.20.24 and Question 9.20.33). A positive answer for all such $z$ would not prove local uniformization in dimension 4. It would remove one explicit family of obstructions.

This statement is not in Lean.

**Proposition 3.59.24 (a discrete value group).** If the value group of $E$ is discrete, Setting S cannot occur.

Status: a result of this project. The proof is elementary.

This statement is not in Lean.

*Proof.* The numbers $\gamma_\rho$ lie in $\nu(E^\times)$, and they are strictly increasing over an index set with no largest element. In a discrete subgroup of $\mathbb{R}$ such a family is unbounded, so $\delta = \infty$. This contradicts Lemma 3.59.2, part 2. $\square$

So in the main case with a discrete value group, the step of algebraic type does not occur in dimension 3, that is for $m = 1$. Dimension 3 with a value group of rational rank 1 that is not discrete, such as $\mathbb{Z}[1/\ell]$, is not treated here.

**Proposition 3.59.25 (condition H0).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, and let $L \subseteq F$ be a subfield with $k \subseteq L$ and M($L$). Let $y \in F$ be a limit of a pCs in $L$ of transcendental type, or let $y$ be transcendental over $L$ and lie in the closure of $L$. Assume $F \subseteq L(y)^h$. Then M($F$) holds.

Status: a result of this project, with the cited input of Theorem 3.58.7 and Lemma 3.45.8. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Theorem 3.58.7, with Remark 3.58.8 in the dense case, gives M($L(y)$). The field $L(y)$ is a valued function field over $k$ by Definition 3.45.1, part 3. The field $F$ is finitely generated over $k$ and algebraic over $L(y)$, because it lies in $L(y)^h$. So $F|L(y)$ is finite, and Lemma 3.45.8 gives M($F$). $\square$

In Test 2, $F^h = F'^h$ with $F' = K_0(\vartheta, z) = K_0(\vartheta)(z)$, so $F'$ has the form $L(y)$ with $L = K_0(\vartheta)$ and $y = z$. But $L$ and $y$ are not in $F$. Proposition 3.59.25 needs a subfield $L$ with M and a generator $y$ inside $F$, and for the fields of Question 3.59.23 we do not know one.

Relation with embedded local uniformization (heuristic). Take a state $(R_E, D_E)$ of $E$. In Test 2 it is a regular local ring of dimension 3. The method of Theorem 3.58.7 works in $R' = R_E[t']_{(\mathfrak{m}, t')}$, of dimension 4, with $t' = (t - c)/\mu$. M($F$) for $\Sigma = \{g(t)\}$ asks for a later state in which $g(t)$ is a monomial. This is a principalization of the hypersurface $g(t) = 0$ of a regular local ring of dimension 4, along $\nu$. By Proposition 3.59.7, part 4, the moves of Theorem 3.58.7 do not lower the multiplicity $d$ of the reduction. By Proposition 3.59.8, the order drops at once in the coordinate $z = t - \eta$, but $z$ is not in $F$. So the obstruction has the classical form in characteristic $p$: a hypersurface of maximal contact is not defined over the field, and here it is defined over the defect extension $E(\eta)$.

Relation of H2 with the second plateau (heuristic). For $g = X^p - X - b$ and $\nu(z) > 0$, a monic polynomial of degree $p$ is $g + a$ with $\deg a < p$, and $(g + a)(t) = (z^p - z) + a(\eta) + \sum_{i \ge 1}a^{[i]}(\eta)z^i$. When the terms with $i \ge 1$ are small, $\nu((g + a)(t))$ is near to $\nu(z - a(\eta))$. So the set $S(d)$ over $E$ looks like $\nu(z - E(\eta))$. We have no proof of a relation in either direction.

### Three routes that do not work

This part is heuristic. It records three attempts and the point where each one stops. It proves nothing.

1. A new parameter $s' = g(t)/m$ with a monomial $m$, next to $t'$, in a ring $R_E[t', s']$. But $s'$ is a polynomial of degree $d$ in $t'$ over $E$, so $R_E[t', s'] = R_E[t']$, and $s'$ is again a polynomial of order $d$. The construction is circular.
2. Descent by norms. From a state of $F'$ in which $\Sigma$ consists of monomials, one can take norms $N_{F'|F}$ of the parameters. A conjugate of $F'$ over $F$ does not keep the valuation, because $F' \subseteq F^h$ and the decomposition group is trivial. So the conjugate of a parameter is not centered at the center of $\nu$, and the norm of a monomial is not a monomial of a state of $F$.
3. An invariant that shows that $\vartheta$ is not in the closure of $K_0(t_2)$. Coefficients of Hahn series do not work, because $k \subseteq K_0$ and the coefficients of $z$ lie in $k$. Supports do not work, because the supports of the powers of $t_2$ overlap with the shifted support of $\vartheta$, and rational functions in $t_2$ spread their supports over $\Gamma_0$.

### Three open statements

- (a) The descent inside the henselization, Question 3.59.15. It is answered in transcendence degree 2 by Proposition 3.59.16: there $F \subseteq k(y_1, y_2)^h$ for the parameters $y_1, y_2$ of a regular local ring given by the theorem of Abhyankar, and M goes up from $k(y_1, y_2)$ by Lemma 3.45.8. In transcendence degree 3 or more it is open. A non-uniform form is Question 9.85.25; a positive answer to it gives a positive answer here for every $F$ that has a state (Remark 9.85.26).
- (b) The smallest open case, Question 3.59.23, in dimension 4 with $p = 2$. Corollary 9.31.8, part 3, answers it with yes.
- (c) Henselian rationality for the purely inseparable step at the second level. For $g = X^q - b$, the root $\eta$ is not in $F^h$, so Theorem 3.59.14 does not apply, and Proposition 3.59.25 needs a generator inside $F$. Section 3.60 takes up this question.

### What this section does not prove

- It does not solve the step of algebraic type. For a base $E$ with M and an immediate transcendental $t$ of algebraic type over $E$, we do not know in general whether M($E(t)$) holds.
- It does not answer Question 3.59.15 in transcendence degree 3 or more, and it does not answer Question 3.59.23. Corollary 9.31.8, part 3, answers it.
- It does not prove that the chain of key polynomials of Remark 3.59.6 is finite, and it does not use finiteness.
- It does not treat valuations of rank more than one, and it does not treat dimension 3 with a value group of rational rank 1 that is not discrete.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. That problem is open.
- In Lean Definition 3.59.1 and Lemma 3.59.2 are stated and proved (box G1), Proposition 3.59.4 is proved in parts 1 to 5 and in part 6 from the theorem of Ostrowski as a hypothesis (box G2), one case of Corollary 3.59.11 is proved, and parts 1, 2 and 4 of Theorem 3.59.14 are proved (see the Lean lines after them).

### Status

- Definition 3.59.1 is a definition of this project. Lemmas 3.59.2, 3.59.3 and 3.59.12 and Proposition 3.59.24 are elementary. Lemma 3.59.3 is the lemma of Kaplansky with no assumption on the type ([Kap42], [KV, Lemmas 5.1 and 5.2]).
- Propositions 3.59.4, 3.59.5, 3.59.7, 3.59.8 and 3.59.10, Theorems 3.59.9, 3.59.13 and 3.59.14, Corollary 3.59.11, and Propositions 3.59.16, 3.59.20, 3.59.22 and 3.59.25 are results of this project, with the cited input named in their status lines. The proofs are new in this form, and they are not yet in a journal. Parts of Propositions 3.59.4 and 3.59.5 are known in the language of key polynomials. We did not search the literature for the other statements, and we do not claim that they are new.
- Remark 3.59.6 is heuristic in its quoted part. The three routes that do not work are heuristic. The sentences on the order $d$ in the last variable, after Proposition 3.59.7 and in the relation with embedded local uniformization, are heuristic. The relation of H2 with the second plateau is heuristic.
- Question 3.59.15 is open. Corollary 9.31.8, part 3, answers Question 3.59.23 with yes.
- Examples 3.59.18 and 3.59.19 are proved. Their numbers were computed by hand and checked again by a computer program in exact arithmetic.
- Quoted input, with its source. The density of a field of rank one in its henselization (Theorem 4.2.11, part 3, from Engler and Prestel, Section 2.4; also [Kuh-book] and [KV, proof of Lemma 10.1]): quoted, not checked in the primary source. The unique extension of the valuation of a henselian field (fact (b) of Section 3.45, from [Kuh-book]): quoted, not checked. The theorem of Ostrowski (Volume 3, Theorem 3.1.4, from [Kuh-book]): quoted, not checked. Krasner's lemma (Volume 5, Lemma 4.10.1): proved there. The henselian property of $H$ ([Kuh-book]; Theorem 4.2.7, a theorem of Krull): quoted, not checked. The theory of limit key polynomials ([Vaq07] and the paper of Novacoski and Spivakovsky): quoted, not checked, and used only in Remark 3.59.6. The theorem of Abhyankar for surfaces (Volume 3, Theorem 4.1.4, [Abh56s]): quoted, not checked, and used only in Proposition 3.59.16.
- The proofs were read inside the project only, by two readers of the project and in a line by line check. An outside expert has not yet read them. In Lean one case of Corollary 3.59.11 is proved (`Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds`). Definition 3.59.1, Lemma 3.59.2 and Proposition 3.59.4 are in Lean as boxes G1 and G2, with the theorem of Ostrowski as a hypothesis in part 6 of Proposition 3.59.4. Parts 1, 2 and 4 of Theorem 3.59.14 are proved in Lean too, as boxes G3, G5 and G4 of the Lean plan of Target T5 (tamnd/singularity-lean#886, #898 and #921). The map has no nodes for the new statements yet.

### Notes and references

The step of algebraic type is the defect case of the method of Knaf and Kuhlmann [KK09], which gives local uniformization only after a finite extension of the function field. Theorem 3.59.14 is an instance of this: it gives M for a finite extension $F'$ of $F$ inside $F^h$. The converse direction, from $F'$ down to $F$, is Question 3.59.15. Examples of defect extensions of the form $\vartheta + y$ over a perfect hull are in [KV, Example 5.6]. Test 2 and Question 3.59.23 replace the perfect hull by a function field with M.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), pages 303 to 321. Used: the notions of pseudo Cauchy sequences and of their type, and the lemma on the values of a polynomial, in the form of Lemmas 3.58.3 and 3.59.3, and through Volume 5, Corollary 4.5.6. We did not read [Kap42]. The numbers of its lemmas are those quoted in [KV].
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: for the comparison in the notes. No proof of this section uses it.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: Lemmas 5.1 and 5.2 and Example 5.6 for comparison, and the proof of Lemma 10.1 for the density of a field of rank one in its henselization.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697 to 5727, arXiv 1003.5678. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6, in Example 3.59.19.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the henselization and the unique extension of the valuation of a henselian field, the theorem of Ostrowski, the density of a field of rank one in its henselization, and the henselian property of the field of Hahn series.
- [Abh56s] S. S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956). Used: through Volume 3, Theorem 4.1.4, in Proposition 3.59.16.
- [Vaq07] M. Vaquié, Extension d'une valuation, Trans. Amer. Math. Soc. 359 (2007). Used: the language of limit key polynomials in Remark 3.59.6 only.
- J. Novacoski and M. Spivakovsky, Key polynomials and pseudo-convergent sequences, arXiv 1611.05679. Used: in Remark 3.59.6 only, for the relation between limit key polynomials and pCs of algebraic type. We did not check its statements.
- A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: through Theorem 4.2.11, for the henselization and the density in rank one.
