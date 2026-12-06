---
title: "The log-Jacobian ideal"
nodes: [SG0000003F, SG0000003M, SG0000003N, SG0000004Q, SG0000004S]
sources: [Cos87, CP08, Pos24, Hau10, HP19a, Moh87, Wlo22, AS22]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The log-Jacobian ideal

For $q = p$ there is an invariant that answers Breaks B2 and B3 at point centres. It is the order $\rho$ of the log-Jacobian ideal. This section proves four facts about it in every dimension: it does not depend on the choices (invariance and the dichotomy), it has an exact transformation law under a point blowup, it does not increase at point centres, and its end case $\rho = 0$ is binomial. These are the results of project note 03, Section 3 (Theorems 3.7, 3.11 and 3.12, Proposition 3.19). Volume 7, Chapter 3 proves them with the same arguments. We repeat the proofs, state them without a bound on $n$, and give the Lean name of each step. This section is part of target G10.2.

### Setting

Let $k$ be a field of characteristic $p > 0$. Let $R = k[x]$ or $R = k[[x]]$, with $x = (x_1, \dots, x_n)$, and let $\Delta \subseteq \{1, \dots, n\}$ define the divisor $E = V(\prod_{i \in \Delta} x_i)$. The equation is $f = z^p + g$ with $g \in R$. The change $z \mapsto z + h$ replaces $g$ by $g + h^p$. A $k$-derivation $D$ of $R$ is *logarithmic* for $E$ if $D(x_i) \in (x_i)$ for each $i \in \Delta$. The logarithmic derivations form a free $R$-module $\operatorname{Der}_k(-\log E)$ with the basis $x_i \partial_i$ for $i \in \Delta$ and $\partial_j$ for $j \notin \Delta$.

**Definition 10.3.1 (log-Jacobian ideal, residual order $\rho$).** The *log-Jacobian ideal* of $g$ is
$$\Theta_E(g) = \{ D(g) : D \in \operatorname{Der}_k(-\log E) \} = \bigl( x_i \partial_i g \ (i \in \Delta),\ \partial_j g \ (j \notin \Delta) \bigr).$$
Let $g \ne 0$ be $p$-clean (Definition 10.2.1 with $q = p$), and write $g = x^r G$, where $x^r$ is the monomial factor along $\Delta$ and $d = \operatorname{ord} G$. Put
$$\widetilde\Theta(G) = \bigl( r_i G + x_i \partial_i G \ (i \in \Delta),\ \partial_j G \ (j \notin \Delta) \bigr), \qquad \rho(g) = \operatorname{ord} \widetilde\Theta(G),$$
where the order of an ideal is the least order of its elements.

Status: a definition. Node: SG0000003E, SG0000003F · Lean: `Singularity.logJacobian`, `Singularity.residualLogJacobian`, `Singularity.logJacobianOrder` (Release 0.10.32).

The order of an ideal is the least order of its generators, because $\operatorname{ord}(\sum u_l h_l) \ge \min_l \operatorname{ord} h_l$. The Leibniz rule gives $x_i \partial_i (x^r G) = x^r (r_i G + x_i \partial_i G)$ and $\partial_j (x^r G) = x^r \partial_j G$ for $j \notin \Delta$, since $r_j = 0$. So
$$\Theta_E(g) = x^r\, \widetilde\Theta(G). \tag{1}$$
Lean: `Singularity.logJacobian_monomial_mul`, `Singularity.logJacobian_eq_mul` (Release 0.10.32).

### Invariance

**Lemma 10.3.2 (invariance).** Let $g, h \in R$.

1. $\Theta_E(g + h^p) = \Theta_E(g)$. More generally, $\Theta_E(g) = \Theta_E(g_c)$, where $g_c$ is the clean part of $g$.
2. If $u \in R$ is a unit, then $\Theta_E(u^p g) = \Theta_E(g)$.
3. Let $\varphi$ be a $k$-automorphism of $R$ with $\varphi((x_i)) = (x_i)$ for each $i \in \Delta$. Then $\varphi(\Theta_E(g)) = \Theta_E(\varphi(g))$.

Status: proved here; Volume 7, Lemma 3.1.2.

Lean: `Singularity.logJacobian_add_pow`, `Singularity.logJacobian_pow_mul`, `Singularity.logJacobianSeries_pow_mul_of_isUnit`, `Singularity.map_logJacobian_eq_of_adapted` (Release 0.10.32), the last one for the polynomial changes with $\varphi(x_l) = c_l x_l$, $c_l \in k$, for $l \in \Delta$. Volume 7, Section 3.1, lists the Lean names for the changes with $\varphi(x_l) = u_l x_l$.

*Proof.* (1) A derivation kills a $p$-th power: $D(h^p) = p h^{p-1} D(h) = 0$. A term $c x^{p\beta}$ with $c \in k$ has $D(c x^{p \beta}) = c\, D((x^\beta)^p) = 0$, since $D$ is $k$-linear. So $D$ kills $g - g_c$. (2) $D(u^p g) = u^p D(g)$, and $u^p$ is a unit. (3) Let $D$ be logarithmic and $D^\varphi = \varphi \circ D \circ \varphi^{-1}$. This is a $k$-derivation. For $i \in \Delta$, $\varphi^{-1}(x_i) = v_i x_i$ with $v_i \in R$, so $D(\varphi^{-1}(x_i)) \in (x_i)$, and $D^\varphi(x_i) \in \varphi((x_i)) = (x_i)$. So $D^\varphi$ is logarithmic, and the same holds for $\varphi^{-1}$ in place of $\varphi$. Hence $D \mapsto D^\varphi$ is a bijection of $\operatorname{Der}_k(-\log E)$, and $\Theta_E(\varphi(g)) = \{ D^\varphi(\varphi(g)) \} = \{ \varphi(D(g)) \} = \varphi(\Theta_E(g))$. $\square$

### The dichotomy

**Theorem 10.3.3 (dichotomy).** Let $g \ne 0$ be clean, $g = x^r G$, $d = \operatorname{ord} G$ and $\rho = \rho(g)$.

1. For each $i \in \Delta$, $\widetilde\Theta(G) \not\subseteq (x_i)$. So $x^r$ is the largest monomial in the variables of $\Delta$ that divides each element of $\Theta_E(g)$.
2. $d - 1 \le \rho \le d$.
3. $\rho = d - 1$ if and only if $\partial_j \operatorname{in}(G) \ne 0$ for some $j \notin \Delta$, where $\operatorname{in}(G)$ is the form of degree $d$ of $G$.

Status: proved here, for each $n$, for $R = k[x]$ and $R = k[[x]]$; project note 03, Theorem 3.7; Volume 7, Theorem 3.1.4.

Node: SG0000003F · Lean: `Singularity.logJacobianOrder_eq_or` (Release 0.10.32)

Lean, for $R = k[x]$: `Singularity.residualLogJacobian_not_le_span_X` and `Singularity.le_divisorExponent_of_logJacobian_le` (part 1), `Singularity.logJacobianOrder_eq_or` (part 2), `Singularity.logJacobianOrder_add_one_eq_iff` (part 3) (Release 0.10.32).

*Proof.* Write $G = \sum_\alpha c_\alpha x^\alpha$. The coefficient of $x^\alpha$ in $r_i G + x_i \partial_i G$ is $(r_i + \alpha_i) c_\alpha$, and the coefficient of $x^{\alpha - e_j}$ in $\partial_j G$ is $\alpha_j c_\alpha$. The term $c_\alpha x^{r + \alpha}$ is a term of $g$.

Part 1. Fix $i \in \Delta$. By the choice of $r$, $x_i \nmid G$, so there is $\alpha$ with $c_\alpha \ne 0$ and $\alpha_i = 0$. Suppose that each generator is in $(x_i)$. The monomials $x^\alpha$ and $x^{\alpha - e_j}$ are not divisible by $x_i$, so their coefficients in the generators are $0$: $p \mid r_l + \alpha_l$ for $l \in \Delta$ and $p \mid \alpha_j = r_j + \alpha_j$ for $j \notin \Delta$. Then $x^{r + \alpha}$ is a term of $g$ with all exponents divisible by $p$, which contradicts cleanness. For the second sentence: if $\Theta_E(g) = x^r \widetilde\Theta(G) \subseteq (x^{r + e_i})$, then $\widetilde\Theta(G) \subseteq (x_i)$, since $R$ is a domain.

Part 2. Each generator has order at least $d - 1$. Take $\alpha$ with $c_\alpha \ne 0$ and $|\alpha| = d$. Some exponent $r_l + \alpha_l$ is prime to $p$. If $l \in \Delta$, the generator $r_l G + x_l \partial_l G$ has the term $(r_l + \alpha_l) c_\alpha x^\alpha$ of degree $d$. If $l \notin \Delta$, then $\partial_l G$ has the term $\alpha_l c_\alpha x^{\alpha - e_l}$ of degree $d - 1$. So $\rho \le d$.

Part 3. The generators $r_i G + x_i \partial_i G$ have order at least $d$. So $\rho = d - 1$ if and only if some $\partial_j G$ with $j \notin \Delta$ has order $d - 1$, and its form of degree $d - 1$ is $\partial_j \operatorname{in}(G)$. $\square$

**Definition 10.3.4 (type).** The *type* of a clean $g \ne 0$ is $\tau = d - \rho \in \{0, 1\}$.

Status: a definition. Lean: `Singularity.logJacobianType`, `Singularity.logJacobianType_eq_zero_or_eq_one` (Release 0.10.32).

**Example 10.3.5.** Let $p = 2$, $n = 2$ and $g = x^3 y + x y^3 = x y (x + y)^2$. For $\Delta = \{1, 2\}$: $r = (1, 1)$, $G = x^2 + y^2$ and $d = 2$. Both generators $G + x \partial_x G$ and $G + y \partial_y G$ equal $G$, so $\widetilde\Theta(G) = (x^2 + y^2)$, $\rho = 2$ and $\tau = 0$. For $\Delta = \emptyset$: $G = g$, $d = 4$, $\partial_x g = x^2 y + y^3$ and $\partial_y g = x^3 + x y^2$, so $\rho = 3$ and $\tau = 1$. The type depends on the boundary.

Status: proved by the computation; Volume 7, Example 3.2.6, for $\Delta = \{1, 2\}$.

The dichotomy gives the answer to Break B3 for $q = p$. A change of coordinates and of the clean representative can change $d$, but only inside $\{\rho, \rho + 1\}$.

**Corollary 10.3.6 ($\rho \le d^{\max} \le \rho + 1$).** Let $R = k[[x]]$ and let $g \ne 0$ be clean. Let $y$ be a regular system of parameters of $R$ adapted to $E$, that is, $y_i = u_i x_i$ with $u_i$ a unit for $i \in \Delta$. Let $h \in R$, let $g_1$ be the series in $y$ with $g_1(y) = g + h^p$, and let $d_1$ be the residual order of the clean part of $g_1$ in the variables $y$. Then $\rho \le d_1 \le \rho + 1$, and the value $\rho$ is the same in the coordinates $y$. So the largest residual order $d^{\max}$ over all such choices is $\rho$ or $\rho + 1$.

Status: proved here; project note 03, Corollary 3.8.

Lean: `Singularity.residualOrderMaxParamsSeries_eq_or`, `Singularity.residualOrderMax_eq_or` (Release 0.10.32), for a polynomial $g$, over the adapted parameters of $k[[x]]$ and the adapted polynomial changes respectively.

*Proof.* The module $\operatorname{Der}_k(-\log E)$ does not depend on the coordinates: it is the set of derivations that map the ideal of each component of $E$ into itself. So $\Theta_E(g + h^p)$ computed in $x$ and $\Theta_E(g_1)$ computed in $y$ are the same ideal $I$, and $I = \Theta_E(g)$ by Lemma 10.3.2(1). By Theorem 10.3.3(1), the largest monomial in the variables of $\Delta$ that divides $I$ is $x^r$, and $(x^r) = (y^r)$. Let $\rho_1$ be the value of $\rho$ for the clean part of $g_1$ in the coordinates $y$. Then (1) gives $|r| + \rho = \operatorname{ord} I = |r| + \rho_1$, so $\rho_1 = \rho$. Theorem 10.3.3(2) in the coordinates $y$ gives $\rho \le d_1 \le \rho + 1$. $\square$

### The transformation law at a point

We use the chart $\pi = \pi_{1, t}$ of Section 10.2 with $j = 1$: $\pi(x_1) = x_1$, $\pi(x_i) = x_1 (x_i + t_i)$ for $i \ne 1$, with $t \in k^n$. The new divisor is $\Delta' = \{1\} \cup \{ i \in \Delta : i \ne 1,\ t_i = 0 \}$. We compare ideals in $k[[x]]$ at the new origin, where $x_i + t_i$ is a unit if $t_i \ne 0$. Let $\operatorname{ord} g \ge p$ and $g' = x_1^{-p} \pi(g)$. We write $\Theta'$ for $\Theta_{E'}$, with $E'$ given by $\Delta'$, and $\mathfrak{m} = (x_1, \dots, x_n)$.

**Definition 10.3.7 (the ideal tangent to a centre).** Let $C = V(x_1, \dots, x_c)$, so that $C$ and $E$ have normal crossings. The *log-Jacobian ideal tangent to $C$* is
$$\Theta_{E, C}(g) = \bigl( x_i \partial_i g \ (i \in \Delta),\ \partial_j g \ (j \notin \Delta,\ j > c) \bigr) + I_C \bigl( \partial_j g \ (j \notin \Delta,\ j \le c) \bigr),$$
the image of $g$ under the logarithmic derivations that map $I_C$ into $I_C$. For $C$ the origin we write $\Theta_0(g)$. Then $I_C \Theta_E(g) \subseteq \Theta_{E, C}(g) \subseteq \Theta_E(g)$, and $\Theta_{E, C}(g) = x^r \widetilde\Theta_C(G)$ with $I_C \widetilde\Theta(G) \subseteq \widetilde\Theta_C(G) \subseteq \widetilde\Theta(G)$.

Status: a definition. Lean: `Singularity.logJacobianTangent`, `Singularity.logJacobianCenter` (Release 0.10.32).

**Lemma 10.3.8 (chart identities).** For each $h \in k[x]$, $\partial_i \pi(h) = x_1\, \pi(\partial_i h)$ for $i \ne 1$, and $x_1 \partial_1 \pi(h) = \pi\bigl(\sum_{i=1}^n x_i \partial_i h\bigr)$.

Status: proved here; Volume 7, Lemma 3.2.2.

Lean: `Singularity.pderiv_pointChart_of_ne`, `Singularity.X_mul_pderiv_pointChart` (Release 0.10.32).

*Proof.* For $i \ne 1$, the variable $x_i$ appears in $\pi(h) = h(x_1, x_1(x_2 + t_2), \dots)$ only in the place $i$, with the factor $x_1$. For $x_1$, the chain rule gives $\partial_1 \pi(h) = \pi(\partial_1 h) + \sum_{i \ne 1} (x_i + t_i)\, \pi(\partial_i h)$. Multiply by $x_1$ and use $x_1 (x_i + t_i) = \pi(x_i)$. $\square$

**Theorem 10.3.9 (transformation law at a point).** In $k[[x]]$ at the origin of the chart,
$$\Theta'(g') = x_1^{-p}\, \pi\bigl(\Theta_0(g)\bigr)\, k[[x]].$$

Status: proved here, for each $n$ and each $k$-rational point of the exceptional divisor, translated or not; project note 03, Theorem 3.11; Volume 7, Theorem 3.2.3.

Node: SG0000003M · Lean: `Singularity.map_logJacobian_eq_map_pointChart` (Release 0.10.32)

Lean: `Singularity.map_pointChart_logJacobianTangent_le_span_mul` (the two inclusions in $k[x]$), `Singularity.map_logJacobian_eq_map_pointChart` (the equality in the local ring of the chart at its origin), `Singularity.map_logJacobian_eq_map_pointChart_prime` (at each point of the exceptional divisor of the chart with no translation, rational or not), `Singularity.span_X_pow_mul_logJacobianSeries_eq_map` (for power series) (Release 0.10.32).

*Proof.* For each logarithmic derivation $D$ for $\Delta'$, $D(x_1^{-p} v) = x_1^{-p} D(v)$, because $x_1^{-p}$ is a $p$-th power in the fraction field. So $\Theta'(g') = x_1^{-p} J$, where $J$ is generated by the elements $D \pi(g)$ for the basis elements $D$ of $\operatorname{Der}_k(-\log E')$. By Lemma 10.3.8, $J$ is generated by:

(a) $\pi\bigl(\sum_i x_i \partial_i g\bigr)$, from $x_1 \partial_1$;

(b) $\pi(x_i \partial_i g)$ for $i \in \Delta$, $i \ne 1$, $t_i = 0$, from $x_i \partial_i$, since $x_i \cdot x_1 \pi(\partial_i g) = \pi(x_i)\, \pi(\partial_i g)$ when $t_i = 0$;

(c) $x_1 \pi(\partial_j g)$ for $j \ne 1$, $j \notin \Delta'$, from $\partial_j$.

The ideal $\pi(\Theta_0(g))\, k[[x]]$ is generated by $\pi(x_i \partial_i g)$ for $i \in \Delta$ and $x_1 \pi(\partial_j g)$ for $j \notin \Delta$, because $\pi(\mathfrak{m})\, k[[x]] = (x_1)$.

$J$ contains these generators. For $i \in \Delta$, $i \ne 1$, $t_i = 0$: this is (b). For $i \in \Delta$, $i \ne 1$, $t_i \ne 0$: then $i \notin \Delta'$, and $\pi(x_i \partial_i g) = (x_i + t_i)\, x_1 \pi(\partial_i g)$ is a multiple of (c). For $j \notin \Delta$, $j \ne 1$: this is (c). For the index $1$, in both cases $1 \in \Delta$ and $1 \notin \Delta$, the generator is $x_1 \pi(\partial_1 g) = \pi(x_1 \partial_1 g)$, which is (a) minus the elements $\pi(x_i \partial_i g)$ for $i \ne 1$. These are in $J$: for $i \in \Delta$ by what we showed, and for $i \notin \Delta$ because $\pi(x_i \partial_i g) = (x_i + t_i)\, x_1 \pi(\partial_i g)$ is a multiple of (c).

Conversely, (a) is the image of $\sum_i x_i \partial_i g$, and each term of this sum is in $\Theta_0(g)$. Each element of (b) is the image of a generator. In (c), if $j \notin \Delta$, the element is a generator. If $j \in \Delta$, then $t_j \ne 0$ and $x_1 \pi(\partial_j g) = (x_j + t_j)^{-1} \pi(x_j \partial_j g)$, where $x_j + t_j$ is a unit. $\square$

The unit $x_j + t_j$ is the only place where the translation enters. In $k[x]$ it is not a unit, so the Lean statement proves the two inclusions $\pi(\Theta_0(g)) \subseteq x_1^p\, \Theta'(g')$ and $x_1^p u\, \Theta'(g') \subseteq \pi(\Theta_0(g))$, with $u = \prod (x_i + t_i)$ over the $i \in \Delta \setminus \{1\}$ with $t_i \ne 0$ (`Singularity.blowupUnit`, Release 0.10.32). Section 10.4 states the law for every permissible centre, without coordinates.

### Non-increase at point centres

**Theorem 10.3.10 (non-increase).** Let $g \ne 0$ be clean with $\operatorname{ord} g \ge p$, and let $\rho = \rho(g)$. Let $g'_c$ be the clean part of $g'$. Then $g'_c \ne 0$ and $\rho(g'_c) \le \rho$, where $\rho(g'_c)$ is computed for $\Delta'$.

Status: proved here, for each $n$ and each $k$-rational point of the exceptional divisor; project note 03, Theorem 3.12; Volume 7, Theorem 3.2.4.

Node: SG0000003N · Lean: `Singularity.logJacobianOrder_cleanPart_le` (Release 0.10.32)

The Lean statement is for polynomials over a field of characteristic $p$.

*Proof.* By Theorem 10.3.3(2), $\Theta_E(g) \ne 0$. Since $\mathfrak{m} \Theta_E(g) \subseteq \Theta_0(g)$, also $\Theta_0(g) \ne 0$. The map $\pi$ is injective, so $\Theta'(g') \ne 0$ by Theorem 10.3.9. If $g'_c = 0$, then $\Theta'(g') = \Theta'(g'_c) = 0$ by Lemma 10.3.2(1). So $g'_c \ne 0$.

Let $\sigma = \operatorname{ord} \widetilde\Theta_0(G)$. From $\mathfrak{m} \widetilde\Theta(G) \subseteq \widetilde\Theta_0(G) \subseteq \widetilde\Theta(G)$, $\sigma \in \{\rho, \rho + 1\}$. Each generator of $\widetilde\Theta_0(G)$ has order at least $d$, so $\sigma \ge d$. For $h \in \widetilde\Theta_0(G)$, $\pi(h)$ is divisible by $x_1^\sigma$. Let $W$ be the ideal generated by the $x_1^{-\sigma} \pi(h)$ with $h \in \widetilde\Theta_0(G)$.

$W \not\subseteq (x_1)$. Take $h \in \widetilde\Theta_0(G)$ of order $\sigma$. By the proof of Lemma 10.2.6, $x_1^{-\sigma} \pi(h)$ restricted to $x_1 = 0$ is $\operatorname{in}(h)(1, x_2 + t_2, \dots, x_n + t_n) \ne 0$.

$\operatorname{ord} W \le \rho$. If $\sigma = \rho$, take $h$ as above: $x_1^{-\rho} \pi(h)$ has order at most $\rho$ by Lemma 10.2.6. If $\sigma = \rho + 1$, take $h \in \widetilde\Theta(G)$ of order $\rho$. Then $x_1 h \in \widetilde\Theta_0(G)$, and $x_1^{-\rho - 1} \pi(x_1 h) = x_1^{-\rho} \pi(h) \in W$ has order at most $\rho$.

By Theorem 10.3.9 and $\pi(x^r) = x_1^{|r|} \prod_{i \ne 1} (x_i + t_i)^{r_i}$,
$$\Theta'(g') = x_1^{-p}\, \pi(x^r)\, x_1^{\sigma}\, W = u \cdot x_1^{|r| + \sigma - p} \prod_{i \in \Delta' \setminus \{1\}} x_i^{r_i} \cdot W,$$
where $u$ is the product of the units $(x_i + t_i)^{r_i}$ with $t_i \ne 0$. The exponent of $x_1$ is at least $|r| + d - p = \operatorname{ord} g - p \ge 0$. So $\Theta'(g') = x^b W$ for a monomial $x^b$ in the variables of $\Delta'$. Let $x^s$ be the largest monomial in the variables of $\Delta'$ that divides $W$, and write $W = x^s W_0$. Then $s_1 = 0$, and $W_0 \not\subseteq (x_i)$ for each $i \in \Delta'$.

By Lemma 10.3.2(1), $\Theta'(g'_c) = x^{b + s} W_0$. Theorem 10.3.3(1) for $g'_c$ and $\Delta'$ writes the same ideal as $x^{r'} \widetilde\Theta(G')$ with $\widetilde\Theta(G') \not\subseteq (x_i)$ for each $i \in \Delta'$. In the domain $k[[x]]$ the largest monomial factor of each side is unique, so $r' = b + s$, and cancelling it gives $\widetilde\Theta(G') = W_0$. Hence
$$\rho(g'_c) = \operatorname{ord} W_0 = \operatorname{ord} W - |s| \le \rho. \qquad \square$$

The Lean proof works in $k[x]$ with the two inclusions of Theorem 10.3.9, and it uses divisibility by monomials in place of the ideal $W$ (Volume 7, Section 3.2).

**Corollary 10.3.11.** In the situation of Theorem 10.3.10, let $d'$ be the residual order of $g'_c$ for $\Delta'$. Then $d' \le \rho(g'_c) + 1 \le \rho + 1 \le d + 1$.

Status: proved; it is Theorem 10.3.3(2) at both points and Theorem 10.3.10.

Lean: `Singularity.residualOrderAlong_pointChart_le_logJacobianOrder` (Release 0.10.32).

**Corollary 10.3.12 (Moh's bound for $q = p$).** In the situation of Theorem 10.3.10, $d' \le d + 1$.

Status: proved; project note 03, Corollary 3.13. It is the case $e = 1$ of Theorem 10.2.2, by a different route.

Lean: `Singularity.residualOrderAlong_pointChart_le_add_one` (Release 0.10.32), `Singularity.General.G10Invariants.residualOrderAlong_pointChart_le_add_one_of_logJacobian` (on main, not yet in a release).

**Corollary 10.3.13 (a kangaroo point is a type switch).** In the situation of Theorem 10.3.10, if $d' = d + 1$, then $\rho(g'_c) = \rho = d$, $g$ has type $0$ and $g'_c$ has type $1$.

Status: proved; project note 03, Corollary 3.14.

Lean: `Singularity.kangaroo_type_switch` (Release 0.10.32), in the coordinates of the chart.

*Proof.* If $d' = d + 1$, each inequality of Corollary 10.3.11 is an equality. So $\rho(g'_c) = \rho$, $\rho = d$ and $d' = \rho(g'_c) + 1$. $\square$

**Example 10.3.14 (a kangaroo point with constant $\rho$).** Let $p = 2$, $\Delta = \{1, 2\}$ and $g = x^3 y + x y^3$, so $\rho = d = 2$ and $\tau = 0$ (Example 10.3.5). Take the chart $\pi(x) = x$, $\pi(y) = x y'$ and the point $y' = 1$. Put $y' = y'' + 1$. Then $\Delta' = \{1\}$. In characteristic $2$, $(y'' + 1) + (y'' + 1)^3 = (y'' + 1)\, y''^2$, so
$$\pi(g) = x^4 (y'' + 1)\, y''^2, \qquad g' = x^2 y''^3 + x^2 y''^2.$$
Cleaning removes $x^2 y''^2$, and $g'_c = x^2 y''^3$. So $r' = (2, 0)$, $G' = y''^3$ and $d' = 3$. The generators of $\widetilde\Theta(G')$ are $2 G' + x \partial_x G' = 0$ and $\partial_{y''} G' = y''^2$, so $\rho(g'_c) = 2$ and the type is $1$.

Status: proved by the computation; Volume 7, Example 3.2.6. Node: SG00000016.

The residual order goes from $2$ to $3$ while $\rho$ stays $2$. The component $y = 0$ leaves the boundary, so the factor $y$ of $g$ leaves the monomial part, and the double factor $(x + y)^2$ becomes $x^2 y''^2$. The direction $y' = 1$ is the line where $\operatorname{in}(G) = (x + y)^2$ has its double factor.

### Centres of positive dimension

Let $C = V(x_1, \dots, x_c)$ with $2 \le c \le n$ and $g \in I_C^p$. After a change of the numbering of $x_1, \dots, x_c$, a point over the origin is the origin of the chart $\pi(x_1) = x_1$, $\pi(x_i) = x_1(x_i + t_i)$ for $2 \le i \le c$, $\pi(x_i) = x_i$ for $i > c$. The new divisor is $\Delta' = \{1\} \cup \{ i \in \Delta : i \ne 1,\ i > c \text{ or } t_i = 0 \}$. The law becomes $\Theta'(g') = x_1^{-p}\, \pi(\Theta_{E, C}(g))$, with the same proof (Volume 7, Theorem 3.4.3; Lean: `Singularity.map_centerChart_logJacobianCenter`, Release 0.10.32). We write $\operatorname{ord}_C I = \max \{ s : I \subseteq I_C^s \}$, the order at the generic point of $C$. For non-increase one needs two conditions on $C$:

- (H1) $\operatorname{ord}_C \widetilde\Theta(G) = \rho$;
- (H2) $\operatorname{ord}_C \widetilde\Theta_C(G) = \rho + 1$, or $\operatorname{ord}_0 \widetilde\Theta_C(G) = \rho$.

**Theorem 10.3.15 (non-increase at regular centres).** Let $g \ne 0$ be clean with $g \in I_C^p$, and assume (H1) and (H2). Then $g'_c \ne 0$ and $\rho(g'_c) \le \rho$.

Status: proved in Volume 7, Theorem 3.4.5, for each $n$; project note 03, Theorem 3.16.

Node: SG0000004Q · Lean: `Singularity.logJacobianOrder_cleanPart_le_center` (Release 0.10.32)

We do not repeat the proof. Section 10.4 proves the exact law $\Theta_{E'}(\pi^* f) = \pi^* \Theta_{E, C}(f)$ for each smooth centre with normal crossings, with no hypothesis (H1) or (H2) (Theorem 10.4.5); the hypotheses are needed only for the order. The proof of Theorem 10.3.15 is the proof of Theorem 10.3.10 with $\operatorname{ord}_C$ in place of the order at the origin, and (H1) and (H2) replace the two cases $\sigma = \rho$ and $\sigma = \rho + 1$.

**Example 10.3.16 ((H2) is needed).** Let $p = 2$, $n = 3$ with the coordinates $(x, y, w)$, $\Delta = \{3\}$, $g = y^2 w + y^3$ and $C = V(x, y)$. Then $r = 0$, $\partial_x g = 0$, $\partial_y g = y^2$ and $w \partial_w g = y^2 w$, so $\widetilde\Theta(G) = (y^2)$ and $\rho = 2$. (H1) holds. The ideal $\widetilde\Theta_C(G) = (y^2 w, x y^2, y^3)$ has order $2$ along $C$ and order $3$ at the origin, so (H2) fails. In the $x$-chart with no translation, $g' = y^2 w + x y^3$, $\Delta' = \{1, 3\}$ and $\Theta'(g') = (x y^3, y^2 w, x y^2) = (y^2 w, x y^2)$. No variable of $\Delta'$ divides both generators, so $\rho(g'_c) = 3$.

Status: proved by the computation; project note 03, Example 3.17; Volume 7, Example 3.4.6. Node: SG0000004R · Lean: `Singularity.centerExample_logJacobianOrder_cleanPart`, `Singularity.centerExample_not_H2` (Release 0.10.32), over $\mathbb{F}_2$.

### The end case

**Proposition 10.3.17 (the end case).** Let $g \ne 0$ be clean.

1. $\rho(g) = 0$ if and only if either $G(0) \ne 0$ and $p \nmid r_i$ for some $i \in \Delta$ (type $0$, $d = 0$), or $G(0) = 0$ and $\partial_j G(0) \ne 0$ for some $j \notin \Delta$ (type $1$, $d = 1$).
2. Let $R = k[[x]]$ with $k$ algebraically closed, and let $\rho(g) = 0$. Then there is a change of coordinates adapted to $E$ after which $g = x^r$ with $p \nmid r_i$ for some $i \in \Delta$ (type $0$), or $g = x^r x_j$ with $j \notin \Delta$ (type $1$).

Status: proved here, for each $n$; project note 03, Proposition 3.19; Volume 7, Proposition 3.5.1 and Theorem 3.5.3.

Node: SG0000004S · Lean: `Singularity.logJacobianOrder_eq_zero_iff` (Release 0.10.32)

Lean, for part 1 only: `Singularity.logJacobianOrder_eq_zero_iff_exists`, `Singularity.logJacobianOrder_eq_zero_iff`, `Singularity.logJacobianOrder_eq_zero_of_type_zero`, `Singularity.logJacobianOrder_eq_zero_of_type_one` (Release 0.10.32). Part 2 is not in Lean.

*Proof.* (1) $\rho = 0$ if and only if some generator of $\widetilde\Theta(G)$ has a nonzero constant term. These constant terms are $r_i G(0)$ for $i \in \Delta$ and $\partial_j G(0)$ for $j \notin \Delta$. If $G(0) \ne 0$, then the term $G(0) x^r$ of $g$ has an exponent prime to $p$, by cleanness, and this exponent has an index in $\Delta$ since $r_j = 0$ for $j \notin \Delta$. So $r_i G(0) \ne 0$ for this $i$. If $G(0) = 0$, the first constant terms vanish, and $\rho = 0$ if and only if some $\partial_j G(0) \ne 0$ with $j \notin \Delta$. Then $G$ has a linear term and $d = 1$.

(2) Type $0$. Fix $i \in \Delta$ with $p \nmid r_i$. Write $G = G(0)(1 + m)$ with $m \in \mathfrak{m}$. Since $k$ is algebraically closed, $G(0) = a^{r_i}$ for some $a \in k$. The polynomial $T^{r_i} - (1 + m)$ has the simple root $T = 1$ modulo $\mathfrak{m}$, because $r_i \ne 0$ in $k$. By Hensel's lemma in the complete ring $k[[x]]$ there is $w \in 1 + \mathfrak{m}$ with $w^{r_i} = 1 + m$. Put $v = a w$ and $x_i' = v x_i$. This change is adapted to $E$, and $g = x^r v^{r_i} = x_1^{r_1} \cdots (x_i')^{r_i} \cdots x_n^{r_n}$. Type $1$. Fix $j \notin \Delta$ with $\partial_j G(0) \ne 0$ and put $x_j' = G$. The linear part of the new system has a nonzero coefficient at $x_j$, so it is a regular system of parameters, and it keeps the $x_i$ with $i \in \Delta$. Since $r_j = 0$, $g = x^r x_j'$. $\square$

The equations $z^p + x^r$ and $z^p + x^r x_j$ are binomial. Binomial varieties have a resolution in each characteristic by combinatorial methods [Wlo22, AS22]. So the local end case is not the hard part. Two problems remain. The local normal forms must glue, with the extra divisor $V(x_j')$ of type $1$ (target G10.4, open). And a sequence of blowups must make $\rho$ drop to $0$ (target G10.1 in the form of Section 10.5, open for $n \ge 4$).

### Exercises

1. Let $h \in k[x_1, \dots, x_n]$ be a form of degree $s$, and let $t \in k^n$ with $t_1 = 0$. Show that $h(1, t_2 + y_2, \dots, t_n + y_n)$ has order $s$ at $y = 0$ if and only if $h$ is a polynomial in the linear forms $x_i - t_i x_1$ for $i \ge 2$. (Hint: substitute $x_i = x_1 (t_i + y_i)$.)
2. In the proof of Theorem 10.3.10, show that $\rho(g'_c) = \rho$ forces $\operatorname{ord} W = \rho$ and $s = 0$. Let $H$ be the set of the $h \in \widetilde\Theta_0(G)$ of order $\rho$ if $\sigma = \rho$, and of the $h \in \widetilde\Theta(G)$ of order $\rho$ if $\sigma = \rho + 1$. With Exercise 1, deduce that if $\rho(g'_c) = \rho$, then $\operatorname{in}(h)$ is a polynomial in the forms $x_i - t_i x_1$ for each $h \in H$. Check this in Example 10.3.14, where $\operatorname{in}(G) = (x + y)^2$ and $t_2 = 1$. (Project note 03, Corollary 3.15, states the result with the directrix.)
3. Check Theorem 10.3.9 directly in Example 10.3.14: compute $\Theta_0(g)$, $x^{-2} \pi(\Theta_0(g))$ and $\Theta'(g')$.
4. Let $p = 2$, $\Delta = \{1\}$ and $F = x_1^2 + x_1^2 x_2$. Show that $\widetilde\Theta(G)$, computed with $r = (2, 0)$ and $G = 1 + x_2$, has order $0$, although $F$ is not of type $0$. Which hypothesis of Proposition 10.3.17 fails?
5. Let $p = 2$ and $q = 4$. Show that $\Theta_\emptyset(x^2 y^2) = 0$ although $x^2 y^2$ is $4$-clean. Conclude that $\rho$ cannot replace the residual order for $e \ge 2$ (Volume 7, Remark 3.1.8).
6. Show that the condition (H2) holds for $C$ the origin, and that Theorem 10.3.15 then gives Theorem 10.3.10.

### Status

- Lemma 10.3.2, Theorem 10.3.3, Corollary 10.3.6: proved, each $n$. Lean in the polynomial model, Release 0.10.32.
- Theorem 10.3.9 and Theorem 10.3.10 (part of G10.2): proved, each $n$, at the $k$-rational points of the exceptional divisor. Lean in the polynomial model and for power series, Release 0.10.32.
- Corollaries 10.3.11 to 10.3.13: proved, each $n$. Lean, Release 0.10.32.
- Theorem 10.3.15: proved in Volume 7 under (H1) and (H2); Example 10.3.16 shows that (H2) is needed.
- Proposition 10.3.17: proved; part 1 in Lean, part 2 not. The gluing of the end case (G10.4): open.
- A rule of centres that makes $\rho$ drop for $n \ge 4$: open.

### Notes and references

For a base of dimension $3$, the ideal and its transformation law are in the thesis of Cossart [Cos87], and Cossart and Piltant use them [CP08]. Posva gives a modern account in [Pos24, Appendix A]. The proofs above are those of project note 03, Section 3, and of Volume 7, Chapter 3; they do not use the number of variables. Kangaroo points are from [Hau10]; for the bound see [Moh87] and [HP19a].
