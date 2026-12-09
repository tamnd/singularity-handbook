---
title: Where the tame step fails
nodes: [SG0V101601, SG0V101602, SG0V101603]
sources: [Kuh10b, Kuh10, EP, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Where the tame step fails

The tame step of Section 15.5 adjoins to the base $l$ an element $a$, algebraic over $l$, with $\lvert U - a\rvert < \delta$, and it is this adjunction that makes the measure drop. Theorem 15.4.5 produces a Krasner pair $(a, j)$ whenever some algebraic element lies in the open disc $D^-(U, \delta)$, and the step is tame exactly when $j = 0$. Corollary 15.3.6 says why $j \ge 1$ can happen: a polynomial over $l$ all of whose roots lie in the open disc has degree divisible by $p$, so the roots near $U$ may come in packets of $p$ that no element of a smaller degree can separate. The model of such a packet is the Artin-Schreier polynomial $Y^p - Y - \beta$, whose roots $\vartheta + i$, $i \in \mathbb F_p$, are all at distance $1$ from each other. After a scaling that matches the packet with the disc of the state, the position of these $p$ roots relative to $B_l(U)$ decides which of the three cases of Definition 15.4.3 occurs. This section introduces the language of defect for these extensions, constructs the base field on which defect examples inside a function field live, and shows on three explicit states that the three positions occur and lead to three different cases.

The conventions are those of Chapters 14 and 15. The field $k$ is perfect of characteristic $p$, $\Omega$ is the algebraically closed complete field of Section 14.1, absolute values are written $\lvert\cdot\rvert$ and $\nu = -\log\lvert\cdot\rvert$ is the additive valuation. For a subfield $F \subseteq \Omega$, $F^h$ is its henselization in $\Omega$ and $\operatorname{dist}(z, F) = \inf_{c \in F}\lvert z - c\rvert$. A state $(l, U)$ is as in Definition 14.3.1, $\delta = \operatorname{dist}(U, l)$, the disc $B_l(U)$ is that of Definition 15.1.1, and $\operatorname{pot}$, $\operatorname{rds}$ and $\mu$ are as in Definition 15.1.2. We write $\wp(c) = c^p - c$.

### Artin-Schreier defect

Let $F \subseteq \Omega$ be a henselian field. An Artin-Schreier extension of $F$ is $F(\vartheta)$ with $\wp(\vartheta) = \beta \in F$ and $\vartheta \notin F$. It is cyclic of degree $p$, and its roots are $\vartheta + i$, $i \in \mathbb F_p$ (Section 3.6). Since $F$ is henselian, the valuation has a unique extension to $F(\vartheta)$, and the fundamental equality reads $p = d\,e\,f$ with $e$ the ramification index, $f$ the residue degree and $d$ the defect (Section 4.4). So $F(\vartheta)/F$ has defect if and only if it is immediate, and then $d = p$.

If $F(\vartheta)/F$ has defect, then $\nu(\vartheta - c) < 0$ for every $c \in F$. Indeed, let $c \in F$ and put $\vartheta' = \vartheta - c$, so that $\wp(\vartheta') = \beta - \wp(c) \in F$. If $\nu(\vartheta') > 0$, then $\nu(\wp(\vartheta')) > 0$, and the polynomial $Y^p - Y - \wp(\vartheta')$ reduces to $Y^p - Y$, which has the simple root $0$ in the residue field; by Hensel's lemma it has a root in $F$, so all its roots $\vartheta' + i$ lie in $F$, and $\vartheta \in F$, which is false. If $\nu(\vartheta') = 0$, the residue $\bar\vartheta'$ satisfies $\wp(\bar\vartheta') = \overline{\wp(\vartheta')}$. Since the extension is immediate, $\bar\vartheta' = \bar d$ for some $d \in F$ with $\nu(d) = 0$, so $\nu(\vartheta - (c + d)) > 0$, and the first case gives a contradiction. So $\nu(\vartheta - c) < 0$, and the supremum of the set $\nu(\vartheta - F) = \{\nu(\vartheta - c) : c \in F\}$ is at most $0$.

**Definition 16.1.1 (dependent and independent Artin-Schreier defect).** Let $F \subseteq \Omega$ be henselian and $F(\vartheta)/F$ an Artin-Schreier extension with defect, $\wp(\vartheta) \in F$. The extension is *independent* if $\sup\nu(\vartheta - F) = 0$, and *dependent* if $\sup\nu(\vartheta - F) < 0$.

Node: SG0V101601 · Lean: `Singularity.Monomialization.IsDependentDefect`

Lean: the independent case is `Singularity.Monomialization.IsIndependentDefect`. The link with Definition 4.7.2 in rank one is `Singularity.Monomialization.isArtinSchreierDefect_iff`, `Singularity.Monomialization.isIndependentDefect_iff` and `Singularity.Monomialization.isDependentDefect_iff`.

The definition does not depend on the choice of the generator. If $\vartheta_1$ is another element with $F(\vartheta_1) = F(\vartheta)$ and $\wp(\vartheta_1) \in F$, let $\sigma$ be the generator of the Galois group with $\sigma\vartheta = \vartheta + 1$. Then $\sigma\vartheta_1$ is a root of the same Artin-Schreier polynomial as $\vartheta_1$, so $\sigma\vartheta_1 = \vartheta_1 + j$ with $j \in \mathbb F_p^\times$, and $\vartheta_1 - j\vartheta$ is fixed by $\sigma$. So $\vartheta_1 = j\vartheta + c$ with $c \in F$, and $\nu(\vartheta_1 - F) = \nu(\vartheta - F)$ because $\nu(j) = 0$. In both cases the supremum is not attained, by the previous paragraph. Kuhlmann [Kuh10b] states the distinction through the distance of $\vartheta$ to $F$, a cut in the value group; for valuations of rank one, which are all we use, the two formulations agree (Exercise 16.8.2).

The example E3 of Section 4.7 is independent. There $F$ is the henselization of the perfect hull of $k(x)$ with the $x$-adic valuation, and $\vartheta = \sum_{n \ge 1}x^{-1/p^n}$ satisfies $\vartheta^p = x^{-1} + \vartheta$. The truncations $c_N = \sum_{n \le N}x^{-1/p^n}$ lie in $F$ and $\nu(\vartheta - c_N) = -1/p^{N+1}$, so $\sup\nu(\vartheta - F) = 0$. The ramified extension $\tau^p - \tau = x^{-1}$ of $k((x))$ is not an example of either kind: $\nu(\tau) = -1/p$ is not in $\mathbb Z$, so $e = p$ and the extension has no defect.

### A base field for defect

The field $F$ of E3 is not a function field, and no function field of transcendence degree $1$ can replace it. Let $F$ be a function field in $\Omega$ of transcendence degree $1$. Its value group is a nonzero subgroup of $\mathbb R$, so $\operatorname{rr}(F) \ge 1$, and Abhyankar's inequality gives $\operatorname{rr}(F) = 1$ and $s(F) = 0$. So $F/k$ has no transcendence defect, and Kuhlmann's generalized stability theorem [Kuh10, Theorem 1.1] says that $F$ is defectless: no finite extension of $F^h$ has defect. Theorem 13.4.3 is the case of a rational function field. The same argument applies to every function field of corank $0$. A one variable state $(l, U)$ whose base $l$ has an Artin-Schreier defect extension of $l^h$ therefore needs $\operatorname{cork}(l) \ge 1$, hence $\operatorname{trdeg}_kl \ge 2$. The following example, due to Kuhlmann and realized inside a function field in Volume 9, gives such a base with the smallest transcendence degree.

**Example 16.1.2 (Kuhlmann's base field).** In this example, and in Examples 16.1.5 and 16.6.5 which use it, the field $k$ is algebraically closed. Let $G = \mathbb Z[1/p]$ and let $H = k((u^G))$ be the Hahn field, with $\nu(u) = 1$. We regard $H$ as a subfield of $\Omega = \kappa((t^{\mathbb R}))$ through the map $u \mapsto t$, which preserves supports and is therefore an isometric embedding over $k$. For a series $z \in H$ with support in $\{-p^{-m} : m \ge i\}$ for some $i \ge 0$ put $\varsigma(z) = \sum_{j \ge 1}z^{1/p^j}$, where $z^{1/p^j}$ is the series obtained by taking $p^j$-th roots of coefficients and dividing exponents by $p^j$. Put $a_0 = -u^{-1}$, $a_i = \varsigma(-a_{i-1})$ for $i \ge 1$, and

$$w = \sum_{i \ge 1}u^ia_i, \qquad E_0 = k(u, w), \qquad \eta = u^{-1/p}.$$

Volume 9, Example 14.27.3, proves the following facts.

1. $a_i \in H$, $\nu(a_i) = -p^{-i}$ and $a_i^p - a_i = -a_{i-1}$ for $i \ge 1$; this is the tower of Artin-Schreier extensions of [Kuh10b, Example 4.19].
2. $w \in H$ is transcendental over $k(u)$, so $\operatorname{trdeg}_kE_0 = 2$; the value group of $E_0$ is $\mathbb Z[1/p]$ and its residue field is $k$. So $\operatorname{rr}(E_0) = 1$, $s(E_0) = 0$ and $\operatorname{cork}(E_0) = 1$.
3. The henselization $E_0^h$ lies in $H$. (Here this also follows from Proposition 13.3.2 (H2), since $H$ is complete of rank one, hence henselian.)
4. $\eta \notin E_0^h$, the extension $E_0^h(\eta)/E_0^h$ is purely inseparable, immediate and of degree $p$, every $c \in E_0^h$ has $\nu(\eta - c) < 0$, and $\sup\nu(\eta - E_0^h) = 0$.

Node: SG0V101602 · Lean: in parts, below

Lean: fact 1, for $k$ perfect, is `Singularity.Monomialization.KuhlmannBase.mapCoeff_kuhlmannA_mem`, `Singularity.Monomialization.KuhlmannBase.order_kuhlmannA` and `Singularity.Monomialization.KuhlmannBase.kuhlmannA_succ_pow_sub`, and $w \in H$ is `Singularity.Monomialization.KuhlmannBase.mapCoeff_kuhlmannW_mem`. For $\Omega$ algebraically closed, fact 2 is `Singularity.Monomialization.KuhlmannBase.kuhlmannBaseInvariants` and fact 3 is `Singularity.Monomialization.KuhlmannBase.kuhlmannBaseHenselization`. Fact 4 is stated, as `Singularity.Monomialization.KuhlmannBase.KuhlmannBaseDefect`, and not proved.

Two remarks on the example. First, since $H$ has the value group $\mathbb Z[1/p]$ and residue field $k$, every subfield of $H$ that contains $E_0$ has the value group $\mathbb Z[1/p]$ and the residue field $k$; we use this repeatedly to compute invariants. Second, fact 4 is the statement that $E_0^h$ is not defectless; the purely inseparable extension generated by $\eta$ is the source of all the defect below.

### The three positions of an Artin-Schreier packet

Let $(E, U)$ be a state and let $\vartheta$ generate an Artin-Schreier defect extension of $E^h$. If $U$ is close to a multiple $g\vartheta$ with $g \in E^\times$, the roots of the scaled polynomial lie near $U$, and the question is where. The first case is the independent one.

**Proposition 16.1.3 (independent defect is tame).** Let $(E, U)$ be a state, $\delta = \operatorname{dist}(U, E)$, and let $\vartheta \in \Omega$ with $\wp(\vartheta) = \beta \in E$ be such that $E^h(\vartheta)/E^h$ is an independent Artin-Schreier defect extension. Assume that some $g \in E^\times$ satisfies $\lvert U - g\vartheta\rvert < \lvert g\rvert$, and put $\psi = Y^p - g^{p-1}Y - g^p\beta \in E[Y]$. Then:

(a) $\delta = \lvert g\rvert$, the distance is not attained, $\lvert U\rvert < 1$, and $B_E(U) = D(U, \delta)$ is a closed disc;

(b) the roots of $\psi$ are $g(\vartheta + i)$, $i \in \mathbb F_p$; the root $g\vartheta$ lies in the open disc $D^-(U, \delta)$ and the other $p - 1$ roots lie on the sphere $\lvert z - U\rvert = \delta$, so $\operatorname{pot}(E, U, \psi) = p$;

(c) $\lvert U^{p^j} - b\rvert > \delta^{p^j}$ for every $j \ge 0$ and every $b \in E^h$, so neither $E$ nor $E^h$ has a power approximant at any level, and $E$ has no open disc witness of any degree;

(d) every Krasner pair $(a, j)$ of $(E, U)$ has $j = 0$ and $E^h(a) = E^h(\vartheta)$; in particular $(E, U)$ has a Krasner pair, and it is in case T.

Node: SG0V101603 · Lean: `Singularity.Monomialization.IsKrasnerPair.of_isIndependentDefect`

Lean: in the big field, part by part: (a) `Singularity.Monomialization.isIndependentDefect_disc`; (b) `Singularity.Monomialization.isIndependentDefect_roots`; (c) `Singularity.Monomialization.lt_absVal_pow_sub_of_isIndependentDefect`, `Singularity.Monomialization.not_isPowerApproximant_of_isIndependentDefect` and, for $\Omega$ algebraically closed, `Singularity.Monomialization.not_exists_isOpenDiscWitness_of_isIndependentDefect`; (d) `Singularity.Monomialization.IsKrasnerPair.of_isIndependentDefect` and, for $\Omega$ algebraically closed, `Singularity.Monomialization.exists_isKrasnerPair_of_isIndependentDefect`.

*Proof.* Since the extension is independent and has defect, $\lvert\vartheta - c\rvert > 1$ for every $c \in E^h$, and $\inf_{c \in E^h}\lvert\vartheta - c\rvert = 1$. Write $U = g\vartheta + w$ with $\lvert w\rvert < \lvert g\rvert$.

(a) For $c \in E$ we have $\lvert g\vartheta - c\rvert = \lvert g\rvert\,\lvert\vartheta - c/g\rvert > \lvert g\rvert > \lvert w\rvert$, so $\lvert U - c\rvert = \lvert g\vartheta - c\rvert > \lvert g\rvert$. Since $E$ is dense in $E^h$ (Proposition 13.3.2, (H1)), $\inf_{c \in E}\lvert\vartheta - c/g\rvert = \inf_{c \in E^h}\lvert\vartheta - c\rvert = 1$, so $\delta = \lvert g\rvert$, and it is not attained. With $c = 0$ we get $\lvert U\rvert > \delta$. By Lemma 15.1.3(a), $\lvert U\rvert \le 1$, and $\lvert U\rvert = 1$ would force $\delta = 1$; so $\lvert U\rvert < 1$. By Lemma 15.1.3(d), $B_E(U) = D(U, \delta)$.

(b) $\psi(gY) = g^p(Y^p - Y - \beta)$, so the roots of $\psi$ are $g(\vartheta + i)$. For $i \ne 0$, $\lvert gi\rvert = \lvert g\rvert > \lvert w\rvert$, so $\lvert U - g(\vartheta + i)\rvert = \lvert w - gi\rvert = \lvert g\rvert = \delta$, while $\lvert U - g\vartheta\rvert = \lvert w\rvert < \delta$. All $p$ roots are simple and lie in $D(U, \delta) = B_E(U)$.

(c) Put $c_0 = 0$ and $c_{j+1} = \beta + c_j^p$, so $c_j = \sum_{i < j}\beta^{p^i} \in E$. Induction on $j$ gives $\vartheta^{p^j} = \vartheta + c_j$, since $(\vartheta + c_j)^p = \vartheta + \beta + c_j^p$. Let $q = p^j$ and $b \in E^h$. In characteristic $p$, $U^q = g^q\vartheta^q + w^q$, so

$$U^q - b = g^q\Big(\vartheta - \big(b/g^q - c_j\big)\Big) + w^q.$$

The first term has absolute value $\lvert g\rvert^q\,\lvert\vartheta - (b/g^q - c_j)\rvert > \lvert g\rvert^q$ because $b/g^q - c_j \in E^h$, and the second has absolute value $\lvert w\rvert^q < \lvert g\rvert^q$. So $\lvert U^q - b\rvert > \delta^q$. Since $\operatorname{dist}(U, E^h) = \delta$ (Lemma 15.1.3(b)), a level $j$ approximant over $E$ or $E^h$ (Definition 15.3.2) would be an element $b$ with $\lvert U^q - b\rvert < \delta^q$, and there is none. An open disc witness of degree $m$ over $E$ would give a level $v_p(m)$ approximant by Theorem 15.3.5, so there is no witness either.

(d) Since $\lvert U - g\vartheta\rvert < \delta$ and $g\vartheta$ is algebraic over $E$, Theorem 15.4.5 gives a Krasner pair. Let $(a, j)$ be any Krasner pair and $q = p^j$. By the last condition of Definition 15.4.2, applied to $\tau' = g\vartheta$, we have $a \in E^h(g\vartheta) = E^h(\vartheta)$. By Definition 15.4.2 also $\lvert U^q - a\rvert < \delta^q$, so $a \notin E^h$ by (c). Since $[E^h(\vartheta) : E^h] = p$ is prime, $E^h(a) = E^h(\vartheta)$. Now $E(a)^h = E^h(a)$ (Proposition 13.3.2, (H5)) contains $g\vartheta$, so $\operatorname{dist}(U, E(a)) = \operatorname{dist}(U, E(a)^h) \le \lvert U - g\vartheta\rvert < \delta$, using (H1) once more. So some $c \in E(a)$ has $\lvert U - c\rvert < \delta$: this is a level $0$ approximant of $U$ over $E(a)$ at radius $\delta$. Since $(a, j)$ is a minimal power approximation over $E(a)$ at radius $\delta$, $j = 0$, and the state is in case T (Definition 15.4.3). $\square$

So independent defect, although it is defect, is handled by the tame step. The Krasner element $a$ generates the Artin-Schreier extension over $E^h$, so $a \notin E^h$, and Lemma 15.4.4(b) shows that the root degree sum drops when $a$ is adjoined to the base. The new base $E(a)$ is again a function field of transcendence degree $\operatorname{trdeg}_kE$ (Proposition 15.1.5), so Theorem 15.5.3 applies. The adjunction of $a$ moves the defect into the base; it does not remove it.

**Example 16.1.4 (the three regimes).** Figure 16.1.1 lists the three positions that an Artin-Schreier packet of $p$ roots can take relative to the disc of a state, with the examples of this chapter that realize them. In the ramified regime, Example 16.5.5, the distance $\delta$ is attained at $0$, its value is not in the value group of the base, all $p$ roots lie in the open disc, and the state is in case W-out. In the independent regime, Proposition 16.1.3, one root lies in the open disc $D^-(U, \delta)$ and the other $p - 1$ on the boundary sphere of the closed disc $B_E(U)$; the root inside is found by Krasner approximation, and the state is in case T. In the dependent regime, Example 16.6.5, the disc is closed, all $p$ roots lie in its interior, no root can be reached by an element of degree less than $p$, every value $\lvert U - c\rvert$ with $c$ in the base lies in the value group, and the state is in case W-in.

**Figure 16.1.1 (the three positions of an Artin-Schreier packet).**

| regime | $\delta$ | roots of $\psi$ relative to $B_l(U)$ | level of the Krasner pair | case | where |
|---|---|---|---|---|---|
| ramified | attained, not in $\lvert l^\times\rvert$ | all $p$ in $D^-(U, \delta)$ | $1$ | W-out | Example 16.5.5 |
| independent defect | not attained | $1$ in $D^-(U, \delta)$, $p - 1$ on the sphere | $0$ | T | Proposition 16.1.3 |
| dependent defect | not attained | all $p$ in $D^-(U, \delta)$ | $1$ | W-in | Example 16.6.5 |

Lean: one theorem per row of the figure. The ramified regime, for the data of Example 16.5.5, is `Singularity.Monomialization.ramifiedRegime_artinSchreierExample`; the independent regime, under the hypotheses of Proposition 16.1.3, is `Singularity.Monomialization.independentRegime`; the dependent regime, for the data of Example 16.6.5 with the facts on $s$ from Example 16.1.5 and fact 2 of Example 16.1.2 as hypotheses; fact 2 is `Singularity.Monomialization.KuhlmannBase.kuhlmannBaseInvariants` for $\Omega$ algebraically closed, and fact 3 is `Singularity.Monomialization.KuhlmannBase.kuhlmannBaseHenselization`, is `Singularity.Monomialization.dependentRegime_defectExample`. The remark after the figure that the ramified regime has no defect is `Singularity.Monomialization.not_isArtinSchreierDefect_artinSchreierRoot`: the extension $l^h(\tau)/l^h$ is not immediate, with `Singularity.Monomialization.absVal_artinSchreierRoot_not_mem_valueSet` and `Singularity.Monomialization.distance_henselizationIn_artinSchreierRoot`. The remark that $l(U)/l$ is immediate in the dependent regime is `Singularity.Monomialization.isImmediate_defectExample`, with fact 2 of Example 16.1.2 as a hypothesis. That $\psi$ is irreducible over $l^h$ and no root of $\psi$ is reached by an element of degree less than $p$ in the dependent regime is `Singularity.Monomialization.dependentRegime_irreducible_defectExample`, with the degree of $s$ from step 3 of Example 16.1.5 as a hypothesis.

The table should not be read as "defect means wild". The ramified regime is wild and has no defect; the independent regime has defect and is tame. Dependent defect is both wild and immediate, and by Proposition 15.4.7(c) a wild state with an immediate extension $l(a)(U)/l(a)$ is in case W-in. The next example constructs a dependent Artin-Schreier defect extension over a finite extension of Kuhlmann's base; Example 16.6.5 builds the state of the third row from it.

**Example 16.1.5 (a dependent Artin-Schreier defect extension).** Let $E_0$, $H$ and $\eta$ be as in Example 16.1.2. We construct an element $s$ that generates an immediate separable extension of $E_0^h$ of degree $p$, and an Artin-Schreier generator $\vartheta$ of it over a tame extension $F$ of $E_0^h$, and we show that $F(\vartheta)/F$ is a dependent defect extension.

*Step 1: the element $s$.* Put $\beta_0 = -1/p$ and $\beta_{j+1} = (1 + \beta_j)/p$, and let $s = \sum_{j \ge 0}u^{\beta_j}$. The $\beta_j$ lie in $\mathbb Z[1/p]$, increase strictly and converge to $1/(p - 1)$, the fixed point of $\beta \mapsto (1 + \beta)/p$, so the support of $s$ is well ordered and $s \in H$. In characteristic $p$, $s^p = \sum_j u^{p\beta_j} = u^{-1} + \sum_{j \ge 1}u^{1 + \beta_{j-1}} = u^{-1} + us$, so $s$ is a root of

$$\psi_s(X) = X^p - uX - u^{-1} \in E_0[X].$$

The first terms are $s = u^{-1/p} + u^{(p-1)/p^2} + u^{(p^2 + p - 1)/p^3} + \cdots$, so $\nu(s - \eta) = \beta_1 = (p - 1)/p^2 > 0$.

*Step 2: distance to the base.* For $c \in E_0^h$ fact 4 of Example 16.1.2 gives $\nu(\eta - c) < 0 < \nu(s - \eta)$, so $\nu(s - c) = \nu(\eta - c)$. Hence $\nu(s - c) < 0$ for every $c \in E_0^h$, and $\sup\nu(s - E_0^h) = \sup\nu(\eta - E_0^h) = 0$, not attained. In particular $s \notin E_0^h$.

*Step 3: degree and defect.* The roots of $\psi_s$ are $s + \epsilon$ with $\epsilon^p = u\epsilon$, that is, $\epsilon = 0$ or $\epsilon = \zeta\lambda$ with $\zeta \in \mathbb F_p^\times$, where $\lambda = u^{1/(p-1)}$ is a fixed root of $\lambda^{p-1} = u$; so $\nu(\epsilon) = 1/(p - 1)$ for $\epsilon \ne 0$. Suppose $\psi_s$ had a monic factor over $E_0^h$ of degree $m$ with $1 \le m < p$, with roots $s + \epsilon_1, \dots, s + \epsilon_m$. Its second coefficient lies in $E_0^h$ and $m$ is invertible in $k$, so $b = s + (\epsilon_1 + \cdots + \epsilon_m)/m \in E_0^h$, and $\nu(s - b) \ge 1/(p - 1) > 0$, against Step 2. So $\psi_s$ is irreducible over $E_0^h$. It is separable, since $\psi_s' = -u \ne 0$. The field $E_0^h(s)$ lies in $H$, because $E_0^h \subseteq H$ and $s \in H$; so its value group is $\mathbb Z[1/p]$ and its residue field is $k$, and $E_0^h(s)/E_0^h$ is immediate of degree $p$. By the fundamental equality its defect is $p$.

*Step 4: an Artin-Schreier generator.* Put $F = E_0^h(\lambda)$. For $1 \le i \le p - 2$ the number $i/(p - 1)$ is not in $\mathbb Z[1/p]$, because $p - 1$ is prime to $p$ and does not divide $i$; so the values $\nu(\lambda^i) = i/(p - 1)$, $0 \le i \le p - 2$, lie in distinct classes modulo $\mathbb Z[1/p]$. Hence $F/E_0^h$ has ramification index at least $p - 1 \ge [F : E_0^h]$, so it is totally and tamely ramified of degree $p - 1$, and defectless. Put $\vartheta = s/\lambda$. From $s^p = us + u^{-1}$ and $\lambda^p = u\lambda$ we get $u\lambda\vartheta^p = u\lambda\vartheta + u^{-1}$, that is,

$$\vartheta^p - \vartheta = u^{-2}\lambda^{-1} \in F, \qquad \nu(u^{-2}\lambda^{-1}) = -2 - \tfrac1{p - 1}.$$

The degree $[F(s) : E_0^h]$ is divisible by $p$ and by $p - 1$ and is at most $p(p - 1)$, so $[F(\vartheta) : F] = [F(s) : F] = p$. Defect is multiplicative in towers of finite extensions of henselian fields (Section 4.4); computing the defect of $F(s)/E_0^h$ along $E_0^h \subset F \subset F(s)$ and along $E_0^h \subset E_0^h(s) \subset F(s)$ gives that the defect of $F(\vartheta)/F$ is at least $p$, hence equal to $p$. So $F(\vartheta)/F$ is an Artin-Schreier defect extension.

*Step 5: dependence.* Let $f \in F$ and write $f = \sum_{i=0}^{p-2}f_i\lambda^i$ with $f_i \in E_0^h$. Then $s - f = (s - f_0) - \sum_{i \ge 1}f_i\lambda^i$. The value $\nu(s - f_0)$ lies in $\mathbb Z[1/p]$, and for $i \ge 1$ the nonzero terms $f_i\lambda^i$ have values in the distinct nonzero classes $i/(p - 1) + \mathbb Z[1/p]$. So all the terms have distinct values, and $\nu(s - f) \le \nu(s - f_0) < 0$ by Step 2. Hence $\sup\nu(s - F) = 0$, attained by no $f$, and since $\lambda F = F$,

$$\sup\nu(\vartheta - F) = \sup\nu(s - F) - \nu(\lambda) = -\frac1{p - 1} < 0.$$

So $F(\vartheta)/F$ is a dependent Artin-Schreier defect extension. For $p = 2$ we have $\lambda = u$, $F = E_0^h$ and $\sup\nu(\vartheta - F) = -1$.

Lean: steps 1 to 3 for $u = t$ in $\Omega$, with $H$ as `Singularity.Monomialization.kuhlmannH` and $E_0$ as `Singularity.Monomialization.kuhlmannBase`. The series $s$ of step 1 is `Singularity.Monomialization.kuhlmannS`, with $s^p = u^{-1} + us$ by `Singularity.Monomialization.kuhlmannS_pow`, $s \in H$ by `Singularity.Monomialization.kuhlmannS_mem_kuhlmannH` and $\nu(s) = -1/p$ by `Singularity.Monomialization.order_kuhlmannS`. Step 2, given fact 4 of Example 16.1.2 as the hypothesis `Singularity.Monomialization.KuhlmannBase.KuhlmannBaseDefect`, is `Singularity.Monomialization.one_lt_absVal_kuhlmannS_sub` and `Singularity.Monomialization.distance_kuhlmannS`. In step 3, for $\Omega$ algebraically closed and given fact 4, $\psi_s$ is the minimal polynomial of $s$ over $E_0^h$ by `Singularity.Monomialization.minpoly_kuhlmannS`, so $s$ has degree $p$ (`Singularity.Monomialization.natDegree_minpoly_kuhlmannS`). This is the degree of $s$ that Example 16.6.5 takes as a hypothesis, and the measure $(2p, p^2)$ of step 3 there is `Singularity.Monomialization.measure_defectExample_kuhlmannS` for this $s$. That $E_0^h(s)/E_0^h$ is immediate with defect $p$, and steps 4 and 5, are not in Lean.

The example shows the mechanism behind dependence. The defect of $E_0^h(s)$ comes from the purely inseparable defect of $E_0^h(\eta)$: $s$ is within $u^{\beta_1}$ of the $p$-th root $\eta$ of $u^{-1} \in E_0$. In the language of Section 16.2, the $p$-th power of $s$ is approximated by the base much better than $s$ itself. Example 16.6.5 turns this into the state $\mathrm D^\infty$ of case W-in.
