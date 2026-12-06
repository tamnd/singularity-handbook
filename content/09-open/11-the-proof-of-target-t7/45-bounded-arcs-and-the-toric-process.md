---
title: Bounded arcs and the toric process
nodes: []
sources: [Mat, Kap42, Kuh10, Abh56s]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Bounded arcs and the toric process

Problem 11.42.14, part 1, asks for $m = 2$ if there are an injective $w \colon \mathbb{Z}^2 \to \mathbb{R}$ with $w(e_i) > 0$, a bounded arc $\psi$ and an element $F_0 \in k[x, t] \setminus k[x^p, t^p]$ whose formal toric process is infinite. A negative answer says that each toric Newton process with $m = 2$ stops (the remark after Problem 11.42.14). This section does not answer the question. It proves that an infinite formal toric process along a bounded arc must have a rigid shape, and it reduces the question to this shape. The main results hold for each $m \ge 1$.

We tested three ideas, and we say here what each of them gives. First, the vectors $n_j$. If all $n_j$ lie in a closed cone $C$ with $w > 0$ on $C \setminus \{0\}$, then $w(v) \ge \epsilon|v|$ on $C$ for some $\epsilon > 0$, by compactness, so $w(n_j) \ge \epsilon$ for each $j$ and $\Lambda = \infty$. So the vectors $n_j$ of a bounded arc are in no such cone. We have $w(n_j) \to 0$ and $|n_j| \ge 1$, so the directions of the $n_j$ approach the hyperplane $w = 0$, which has no lattice point other than $0$. So Theorem 11.40.10, for $m = 1$, and Exercise 11.42.5, for vectors on one line, do not apply. Second, the transcendence of bounded arcs (Lemma 11.42.11, a claim when this section was written, and proved with no claim in Section 11.57) with the rigidity lemma (Lemma 11.42.6). This idea gives the results of the section. Third, a search by computer for $p = 2$ and $p = 3$ over a finitely branching tree (Lemma 11.45.9). It found no long path of the shape that the results force.

The results are these. In the normal form of Lemma 11.45.1, the leading lines of the process are those of the Taylor polynomials $\Psi_j(T) = F_0(x, \psi_{<j} + x^{M_j}T)$, with no reference to the choices $N_j$. In case A of Theorem 11.42.7 the process stops at an explicit pair if the value of the non-$p$-th power part of $\hat f$ is less than the bound $\Lambda$ (Theorem 11.45.2). This uses no claim and holds for any arc. If the height of an infinite process along a bounded arc is $1$ from some pair on, then an element algebraic over $k(x)$ lies at distance at least $\Lambda$ from the arc (Theorem 11.45.4). This also uses no claim, and it covers case A, which Theorem 11.42.7 does not. With the claim of Lemma 11.42.11 this is a contradiction (Corollary 11.45.5). The claim also gives a dominance of the first Hasse derivative along the arc (Lemma 11.45.6). Together these results show that the height of an infinite process along a bounded arc is eventually a constant $h^*$ divisible by $p$, and that each later leading line is of the first kind with the polynomial $u_j(\zeta - c_j)^{h^*}$ (Theorem 11.45.7). So each toric Newton process that starts at a pair of height less than $p$ stops, for each $m$, given the claim (Corollary 11.45.8). For $p = 2$ this covers each pair of height $1$. What stays open is Problem 11.45.11: an infinite process along a bounded arc with this rigid shape, already for $p = 2$ and $h^* = 2$.

The value of the section is limited, and we say so plainly. For $m \le 2$ local uniformization is known ([Abh56s] for $m = 1$, Volume 3, Theorem 4.1.5 for $m = 2$). So all results here are about the method of Sections 11.38, 11.40 and 11.42. None of them gives a new case of local uniformization, of the property M or of Target T7.

### The setting

We use the Setting and the notation of Sections 11.40 and 11.42. So $k$ is algebraically closed of characteristic $p > 0$, $w \colon \mathbb{Z}^m \to \mathbb{R}$ is injective with $w(e_i) > 0$, $\psi = \sum_{i\ge0}c_ix^{M_{i+1}}$ is an arc with $n_j = M_{j+1} - M_j$ and bound $\Lambda$, and $(F_j)$ is a formal toric process of $(\psi, F_0)$ with the choices $N_j$ (Definition 11.42.1). We write $\gamma_j = w(M_{j+1}) = w(\psi - \psi_{<j})$, so $\gamma_j$ increases strictly to $\Lambda$. For the pair $j$ we use $g_j$, $h_j$, $E_j$, $\hat f = F_0(x, \psi)$ and $\tau_j$ as in Lemma 11.42.5. The leading line of the pair $j$ is $\{(E_j - ln_j, l) : l \in S_j\}$ for a finite set $S_j \subseteq \mathbb{N}$, its lowest point has $l_0 = \min S_j$, and its height is $h_j = \max S_j$. The line is of the first kind if and only if $E_j \notin p\mathbb{Z}^m$ (Definition 11.38.7 with $r_0 = (-n_j, 1)$). We call $\{(A, l) : A \in \mathbb{Z}^m\}$ the *row* $l$.

We use two maps named $\pi$. On $k[x^{\pm1}, T]$, $\pi$ removes the terms whose exponents lie in $p\mathbb{Z}^{m+1}$, so $F_j' = \pi(F_j)$. On $\mathcal{H}$, $\pi$ removes the terms whose exponents lie in $p\mathbb{Z}^m$, so $\pi(\mathcal{H}) = \bigoplus_{\rho\ne0}x^\rho\mathcal{H}_p$ by Lemma 11.42.3, part 3. Both maps are additive. The first is linear over $k[x^{\pm p}, T^p]$, and the second is linear over $\mathcal{H}_p$, because a product with a monomial whose exponent is in the lattice keeps the class of each exponent modulo the lattice. For $\phi \in \mathcal{H}$ we have $\pi(\phi) = 0$ if and only if $\phi \in \mathcal{H}_p$, and $w(\pi(\phi)) = \min_iw(\delta_i\phi)$, because a term $ax^A$ with $A \notin p\mathbb{Z}^m$ appears in $\delta_i\phi$ for each $i$ with $p \nmid A_i$.

For $g \in k(x)[t]$ and $l \ge 0$ the Hasse derivative $g^{[l]}$ is the coefficient of $S^l$ in $g(t + S)$, so that $g(t + S) = \sum_lg^{[l]}(t)S^l$. It satisfies $(g^{[a]})^{[b]} = \binom{a + b}{a}g^{[a+b]}$, and $g^{[1]} = \partial g/\partial t$.

### The normal form

**Lemma 11.45.1 (the normal form).** Let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm p}, t^p]$, let $\psi$ be an arc, and let $N_j \in \mathbb{N}$. Define $F_j$ by the formula of Definition 11.42.1 for each $j$, also after a pair that stops. Put
$$\Psi_j(T) = F_0(x, \psi_{<j} + x^{M_j}T) = \sum_{l\ge0}F_0^{[l]}(x, \psi_{<j})\,x^{lM_j}T^l \in k[x^{\pm1}, T].$$

1. $F_j' = U_j^p\,\pi(\Psi_j)$ in $k[x^{\pm1}, t_j]$ with $T = t_j$, where $U_0 = 1$ and $U_{j+1} = (c_j + t_{j+1})^{N_j}U_j(x, x^{n_j}(c_j + t_{j+1}))$.
2. The constant term of $U_j$ is $u_j = \prod_{i<j}c_i^{N_i} \ne 0$, and each other term $x^At_j^l$ of $U_j$ has $w(A) + lw(n_j) > 0$.
3. For the weight $w_{1,j}$, the polynomials $F_j'$ and $\pi(\Psi_j)$ have the same smallest value, the same leading line, the same kind, the same height, and polynomials $q$ that differ by the factor $u_j^p$. So the pair $j$ is nondegenerate if and only if the leading line of $\pi(\Psi_j)$ is nondegenerate for the residue $c_j$. These data do not depend on the $N_i$.
4. $h_j \le \deg_tF_0$, and $F_j \in k[x^{\pm p}, t_j^p]$ if and only if $\pi(\Psi_j) = 0$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Definition 11.42.1 and Definition 11.38.7.

*Proof.* Let $\sigma_j$ be the substitution $t_j = x^{n_j}(c_j + t_{j+1})$. Then $\Psi_j \circ \sigma_j = \Psi_{j+1}$, because $\psi_{<j} + x^{M_j}x^{n_j}(c_j + t_{j+1}) = \psi_{<j+1} + x^{M_{j+1}}t_{j+1}$. The map $\sigma_j$ sends $k[x^{\pm p}, t_j^p]$ into $k[x^{\pm p}, t_{j+1}^p]$, because $x^{pA}t_j^{pl}$ goes to $x^{p(A + ln_j)}(c_j^p + t_{j+1}^p)^l$. So $\sigma_j(P) - \sigma_j(\pi(P))$ lies in $k[x^{\pm p}, t_{j+1}^p]$, and $\pi(\sigma_j(\pi(P))) = \pi(\sigma_j(P))$ for each $P$.

Part 1, by induction on $j$. For $j = 0$ we have $F_0' = \pi(F_0) = \pi(\Psi_0)$. Assume part 1 for $j$. The elements $(c_j + t_{j+1})^{pN_j}$ and $\sigma_j(U_j)^p$ lie in $k[x^{\pm p}, t_{j+1}^p]$, because $k$ is perfect. So
$$F_{j+1}' = \pi\big((c_j + t_{j+1})^{pN_j}\sigma_j(U_j)^p\sigma_j(\pi(\Psi_j))\big) = (c_j + t_{j+1})^{pN_j}\sigma_j(U_j)^p\,\pi(\sigma_j(\Psi_j)) = U_{j+1}^p\,\pi(\Psi_{j+1}).$$

Part 2, by induction on $j$. A term $x^At_j^l$ of $U_j$ goes under $\sigma_j$ to terms $x^{A + ln_j}t_{j+1}^r$ with the value $w(A) + lw(n_j) + rw(n_{j+1})$ for $w_{1,j+1}$. If $(A, l) \ne 0$, this value is at least $w(A) + lw(n_j) > 0$, and no such term is constant. The constant $u_j$ goes to $u_j$. The factor $(c_j + t_{j+1})^{N_j}$ has the constant term $c_j^{N_j}$, and its other terms have positive values. So $U_{j+1}$ has the constant term $u_jc_j^{N_j} = u_{j+1}$, and its other terms have positive values.

Part 3. By part 2, $U_j^p = u_j^p + R$, where each term of $R$ has a positive value. So the terms of the smallest value of $F_j' = U_j^p\pi(\Psi_j)$ are the terms of the smallest value of $\pi(\Psi_j)$, multiplied by $u_j^p$. The leading line, its kind, its height and its polynomial $q$ up to the factor $u_j^p$ depend only on these terms. The nondegeneracy depends only on $q$, the kind and $c_j$. The $N_i$ enter only through $U_j$.

Part 4. The polynomial $\Psi_j$ has degree $\deg_tF_0$ in $T$, so each point of $\pi(\Psi_j)$ has its last coordinate at most $\deg_tF_0$, and part 3 gives $h_j \le \deg_tF_0$. The element $U_j^p$ is not $0$, so $F_j' = 0$ if and only if $\pi(\Psi_j) = 0$. $\square$

So the only datum of a pair that can depend on the $N_i$ is the condition that $w_{1,j}$ is constant on $F_j'$ (Exercise 11.40.1). The row $l$ of $\Psi_j$ is $F_0^{[l]}(x, \psi_{<j})x^{lM_j}T^l$, and its terms have the values $w(B) + lw(M_j) + lw(n_j) = w(B) + l\gamma_j$ for the terms $x^B$ of $F_0^{[l]}(x, \psi_{<j})$. So the smallest value on the row $l$ is $w(F_0^{[l]}(x, \psi_{<j})) + l\gamma_j$. The map $\pi$ removes no term of the row $l$ if $p \nmid l$.

### Case A below the bound

**Theorem 11.45.2 (case A below the bound).** Let $F_0 \in k[x, t] \setminus k[x^p, t^p]$, let $\psi$ be an arc, bounded or not, and assume $\pi(\hat f) \ne 0$. Let $\kappa = w(\pi(\hat f)) = \min_iw(\delta_i\hat f)$, and let $\hat E$ be the initial exponent of $\pi(\hat f)$. Assume $\kappa < \Lambda$, and let $j_0$ be the smallest $j$ with $\gamma_j > \kappa$. Then for each $j \ge j_0$ the leading line of $F_j'$ is the one point $(\hat E, 0)$, which is nondegenerate. So each formal toric process of $(\psi, F_0)$, with any choices $N_j$, stops at a pair $j \le j_0$ or ends before. In particular, an infinite formal toric process has $\hat f \in \mathcal{H}_p$ or $w(\pi(\hat f)) \ge \Lambda$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.45.1 and Lemma 11.42.3.

*Proof.* Let $j \ge j_0$, so $\gamma_j > \kappa$. The exponents of $F_0$ lie in $\mathbb{N}^{m+1}$, and the terms of $\psi_{<j}$ have positive values. So each term of $F_0^{[l]}(x, \psi_{<j})$ has a value at least $0$. The row $l \ge 1$ of $\Psi_j$ has values at least $l\gamma_j \ge \gamma_j > \kappa$. The row $0$ of $\Psi_j$ is $F_0(x, \psi_{<j})$, and
$$\hat f - F_0(x, \psi_{<j}) = \sum_{l\ge1}F_0^{[l]}(x, \psi_{<j})(\psi - \psi_{<j})^l$$
has only terms of values at least $\gamma_j$, because $w(\psi - \psi_{<j}) = \gamma_j$. The map $\pi$ acts term by term, and a point $(B, 0)$ is in $p\mathbb{Z}^{m+1}$ if and only if $B \in p\mathbb{Z}^m$. So the terms of $\pi(\Psi_j)$ with values less than $\gamma_j$ are the terms of $\pi(\hat f)$ with values less than $\gamma_j$. The smallest of them is the term at $\hat E$, with the value $\kappa$, and it is the only term of this value, because $w$ is injective. So the leading line of $\pi(\Psi_j)$ is the point $(\hat E, 0)$, and by Lemma 11.45.1, part 3, the same holds for $F_j'$. This point is not in $p\mathbb{Z}^{m+1}$, because $\hat E \notin p\mathbb{Z}^m$, so the line is nondegenerate by the remark after Definition 11.38.7, and the pair $j$ stops. The index $j_0$ exists because $\gamma_j \to \Lambda > \kappa$. $\square$

For an unbounded arc the hypothesis $\kappa < \Lambda = \infty$ is the hypothesis of case A. So the theorem gives the end of case A of Theorem 11.42.7 for each arc with $\Lambda = \infty$, transcendental or not, at the explicit pair $j_0$. Example 11.42.10 is an infinite process along an algebraic arc with $\Lambda = \infty$, so it is in case B.

### Constant height

**Lemma 11.45.3 (constant height on a line of the first kind).** Let the pair $j$ of a formal toric process not stop, let its leading line be of the first kind, and let the pair $j + 1$ exist with $h_{j+1} = h_j = h$.

1. $l_0 = 0$, and $q = u(\zeta - c_j)^h$ for some $u \in k^\times$.
2. The point $(E_j, h)$ is the point of the leading line of $F_{j+1}'$ with the largest last coordinate, $E_{j+1} = E_j + hn_{j+1}$ and $g_{j+1} = g_j + hw(n_{j+1})$.

Also, a leading line of the second kind has no point $(A, l)$ with $p \mid l$ in $F'$. So a leading line of the second kind and of height $1$ is one point, and the pair stops.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.40.3 and Lemma 11.42.5.

*Proof.* Part 1. The polynomial $q$ has degree $h - l_0$, and $q(0) \ne 0$. By Lemma 11.40.3, part 2, with $\mu = \operatorname{ord}_{c_j}q$ in the first kind, $h = h_{j+1} \le \mu \le \deg q = h - l_0$. So $l_0 = 0$ and $\operatorname{ord}_{c_j}q = \deg q = h$, that is, $q = u(\zeta - c_j)^h$.

Part 2. By Lemma 11.40.3, part 2, the point $(e_0, \mu) = (E_j, h)$ is a point of $F_{j+1}'$, and $h_{j+1} \le \mu = h$. The proof of Lemma 11.40.3 shows that each point $(B, l)$ of $F_{j+1}'$ has $w(B) \ge w(E_j)$, and that the points with $B = E_j$ have $l \ge h$. A point with $l > h$ is not on the leading line. Now $h_{j+1} = h$, so the leading line has a point $(B, h)$. Its value $w(B) + hw(n_{j+1})$ is at most the value $w(E_j) + hw(n_{j+1})$ of the point $(E_j, h)$. So $w(B) \le w(E_j)$, so $B = E_j$, because $w$ is injective and $w(B) \ge w(E_j)$. So $(E_j, h)$ is on the leading line, with the largest last coordinate. Then $E_{j+1} = E_j + hn_{j+1}$ and $g_{j+1} = w(E_{j+1})$.

The last claim. In the second kind $E_j \in p\mathbb{Z}^m$, so the point $(E_j - ln_j, l)$ lies in $p\mathbb{Z}^{m+1}$ if and only if $p \mid l$. These points are not in $F'$. A line of height $1$ has points only with $l \in \{0, 1\}$, so it is the point with $l = 1$, which is not in $p\mathbb{Z}^{m+1}$. It is nondegenerate by the remark after Definition 11.38.7. $\square$

### Height one

**Theorem 11.45.4 (height one gives an algebraic approximation).** Let $m \ge 1$, let $\psi$ be a bounded arc, let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm p}, t^p]$, and let $(F_j)$ be an infinite formal toric process of $(\psi, F_0)$ with $h_j = 1$ for each $j \ge J$. Then there is $\varphi' \in \mathcal{H}$, algebraic over $k(x)$, with $w(\varphi' - \tau_J) \ge \Lambda - w(M_J)$. So $\psi' = \psi_{<J} + x^{M_J}\varphi'$ is algebraic over $k(x)$, $w(\psi' - \psi) \ge \Lambda$, and $w(\psi' - \psi_{<j}) = w(M_{j+1})$ for each $j$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemmas 11.42.3, 11.42.5 and 11.42.6, Lemma 11.40.3, Lemma 11.45.3 and the completeness of $\mathcal{H}$ (Lemma 6.10.1).

*Proof.* Step 1: the lines. Let $j \ge J$. The pair $j$ does not stop and has height $1$. By Lemma 11.45.3, its line is of the first kind, and by Lemma 11.40.3, part 1, it has at least two points. So it is $\{(E_j, 0), (E_j - n_j, 1)\}$ with $E_j \notin p\mathbb{Z}^m$. Lemma 11.45.3, part 2, gives $E_{j+1} = E_j + n_{j+1}$. So $E_i = E_J + M_{i+1} - M_{J+1}$ and $g_i = g_J + \gamma_i - \gamma_J$ for $i \ge J$, and $g_i$ increases to $g_\infty = g_J + \Lambda - \gamma_J$.

Step 2: the Taylor data at $\tau = \tau_J$. Let $F = F_J'$, $\nu_0 = w(n_J)$, $\hat\eta = E_J - n_J$ and $\eta = w(\hat\eta) = g_J - \nu_0$. Each point $(A, l)$ of $F$ has $w(A) + l\nu_0 \ge g_J$, and each term of $\tau^s$ has a value at least $s\nu_0$. So $F^{[l]}(x, \tau) = \sum_{(A, l')}\binom{l'}{l}u_{A,l'}x^A\tau^{l'-l}$ has
$$w(F^{[l]}(x, \tau)) \ge g_J - l\nu_0 \quad \text{for each } l \ge 0.$$
For $l = 1$, equality can only come from a point of the leading line with $l' \ge 1$, and the only such point is $(\hat\eta, 1)$, with $\tau^0 = 1$. So $F^{[1]}(x, \tau) = u_1x^{\hat\eta}(1 + \rho)$ with $u_1 \in k^\times$ and $w(\rho) > 0$. Next, Lemma 11.42.5, part 1, gives $F_J(x, \tau) = U_J^p\hat f + W_J^p$ with $w(U_J) = 0$, and $F_J - F = V^p$ for a $V \in k[x^{\pm1}, t_J]$. So $\pi(F(x, \tau)) = U_J^p\pi(\hat f)$, because $\pi$ is $\mathcal{H}_p$-linear, and $w(\pi(F(x, \tau))) = w(\pi(\hat f))$. If $\pi(\hat f) \ne 0$, Lemma 11.42.5, part 3, gives $g_i \le w(\delta_i\hat f)$ for each $i$ with $\delta_i\hat f \ne 0$, so $g_\infty \le w(\pi(\hat f))$. In both cases
$$w(\pi(F(x, \tau))) \ge g_\infty = g_J + \Lambda - \gamma_J.$$

Step 3: the linear map. Let $V_\eta = x^{-\hat\eta}\pi(\mathcal{H})$, the set of the series whose exponents $A$ all have $A + \hat\eta \notin p\mathbb{Z}^m$. It is closed in $\mathcal{H}$, because the coefficient at each exponent of a limit is the coefficient of the terms of the sequence from some index on. For $\varepsilon \in V_\eta$ put $L(\varepsilon) = \pi(F^{[1]}(x, \tau)\varepsilon)$. Here $u_1x^{\hat\eta}\varepsilon \in \pi(\mathcal{H})$, so $L(\varepsilon) = u_1x^{\hat\eta}(\varepsilon + K(\varepsilon))$ with $K(\varepsilon) = x^{-\hat\eta}\pi(x^{\hat\eta}\rho\varepsilon) \in V_\eta$ and $w(K(\varepsilon)) \ge w(\rho) + w(\varepsilon)$. So the series $\sum_{s\ge0}(-K)^s$ converges on $V_\eta$, it inverts $1 + K$, and $L \colon V_\eta \to \pi(\mathcal{H})$ is an additive bijection with $w(L^{-1}(y)) = w(y) - \eta$.

Step 4: the fixed point. Let $r = \Lambda - w(M_J)$ and $\delta = r - \nu_0 = \Lambda - \gamma_J > 0$. Let $B = \{\varepsilon \in V_\eta : w(\varepsilon) \ge r\}$, a closed subset of the complete field $\mathcal{H}$. For $\varepsilon \in B$ put $N(\varepsilon) = \sum_{l\ge2}F^{[l]}(x, \tau)\varepsilon^l$ and $\Theta(\varepsilon) = -L^{-1}\big(\pi(F(x, \tau)) + \pi(N(\varepsilon))\big)$. By Step 2, $w(L^{-1}(\pi(F(x, \tau)))) \ge g_J + \Lambda - \gamma_J - \eta = r$. For $l \ge 2$ and $\varepsilon \in B$,
$$w(F^{[l]}(x, \tau)\varepsilon^l) \ge g_J - l\nu_0 + lr = \eta + r + (l - 1)\delta \ge \eta + r + \delta.$$
So $\Theta(B) \subseteq B$. For $\varepsilon, \varepsilon' \in B$, $\varepsilon^l - \varepsilon'^l$ is $\varepsilon - \varepsilon'$ times a sum of products of $l - 1$ factors from $B$, so $w(F^{[l]}(x, \tau)(\varepsilon^l - \varepsilon'^l)) \ge \eta + w(\varepsilon - \varepsilon') + (l - 1)\delta$, and $w(\Theta(\varepsilon) - \Theta(\varepsilon')) \ge w(\varepsilon - \varepsilon') + \delta$. The sequence $\varepsilon_0 = 0$, $\varepsilon_{s+1} = \Theta(\varepsilon_s)$ has $w(\varepsilon_{s+1} - \varepsilon_s) \ge r + s\delta$, so it converges to some $\varepsilon^* \in B$ with $\Theta(\varepsilon^*) = \varepsilon^*$. Put $\varphi' = \tau + \varepsilon^*$. Taylor's formula gives
$$\pi(F(x, \varphi')) = \pi(F(x, \tau)) + L(\varepsilon^*) + \pi(N(\varepsilon^*)) = 0.$$

Step 5: rigidity. We check the conditions of Lemma 11.42.6 for $F$, $\varphi'$ and $\hat\eta$. Condition 1: $F(x, \varphi') \in \mathcal{H}_p$ by Step 4. Condition 2: $F^{[1]}(x, \varphi') = F^{[1]}(x, \tau) + \sum_{l\ge2}lF^{[l]}(x, \tau)(\varepsilon^*)^{l-1}$, and the sum has the value at least $\eta + \delta > \eta$ by the estimate of Step 4. So $F^{[1]}(x, \varphi') = \partial F/\partial t(x, \varphi')$ has the initial exponent $\hat\eta$. Condition 3: an exponent of $\varphi'$ is an exponent of $\tau$ or of $\varepsilon^*$. The exponents of $\tau$ are $M_{i+1} - M_J$ for $i \ge J$, and $M_{i+1} - M_J + \hat\eta = E_J + M_{i+1} - M_{J+1} = E_i \notin p\mathbb{Z}^m$ by Step 1. The exponents $A$ of $\varepsilon^* \in V_\eta$ have $A + \hat\eta \notin p\mathbb{Z}^m$. So $\varphi'$ is algebraic over $k(x)$ by Lemma 11.42.6, and so is $\psi'$. Finally $w(\psi' - \psi) = w(M_J) + w(\varepsilon^*) \ge \Lambda > \gamma_j = w(\psi - \psi_{<j})$, so $w(\psi' - \psi_{<j}) = \gamma_j$. $\square$

If $\pi(\hat f) = 0$ (case B), then $\pi(F(x, \tau)) = 0$ by Step 2, so $\Theta(0) = 0$, $\varepsilon^* = 0$, and $\tau_J$ itself is algebraic, as in the proof of Theorem 11.42.7, case B. The new part is case A, where $\tau_J$ is not a solution, and the fixed point moves it by a series of value at least $\Lambda - w(M_J)$. The proof uses no claim.

**Corollary 11.45.5 (no height one along a bounded arc).** Assume the claim of Lemma 11.42.11. Let $m \ge 1$, let $\psi$ be a bounded arc, and let $(F_j)$ be an infinite formal toric process of $(\psi, F_0)$. Then $h_j \ge 2$ for each $j$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.42.11, which holds with no claim by Corollary 11.57.4, Lemma 11.42.5 and Theorem 11.45.4. It uses no claim.

*Proof.* By Lemma 11.42.5, part 2, the heights do not grow and are at least $1$, so $h_j = h^*$ for all $j \ge J$. If $h^* = 1$, Theorem 11.45.4 gives $\psi' \in \mathcal{H}$ algebraic over $k(x)$ with $w(\psi' - \psi_{<j}) = w(M_{j+1})$ for each $j$. Lemma 11.42.11, part 3, applied to the valued field $k(x, \psi') \subseteq \mathcal{H}$ and $t = \psi'$, says that $\psi'$ is transcendental over $k(x)$. This is a contradiction. So $h^* \ge 2$, and $h_j \ge h^* \ge 2$ for each $j$. $\square$

### The rigid shape of an infinite process

**Lemma 11.45.6 (the first derivative dominates along a bounded arc).** Assume the claim of Lemma 11.42.11. Let $\psi$ be a bounded arc, and let $g \in k[x^{\pm1}, t]$, $g \ne 0$.

1. For each $l$ with $g^{[l]} \ne 0$ we have $g^{[l]}(x, \psi) \ne 0$, and $w(g^{[l]}(x, \psi_{<j})) = w(g^{[l]}(x, \psi))$ for all large $j$.
2. For each $i \ge 1$ with $g^{[i]} \ne 0$, $w(g(x, \psi)) < w(g^{[i]}(x, \psi)) + i\Lambda$.
3. Let $\beta_l = w(g^{[l]}(x, \psi))$. If $p \nmid l$, $l \ge 2$ and $g^{[l]} \ne 0$, then $g^{[1]} \ne 0$ and $\beta_1 < \beta_l + (l - 1)\Lambda$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.42.11, which holds with no claim by Corollary 11.57.4. It uses no claim.

*Proof.* Part 1. The proof of Lemma 11.42.11, parts 2 and 3, applied to $h = g^{[l]}(x, X) \in k(x)[X]$ and $z = \psi$, shows that $h(\psi) \ne 0$ and that $w(h(\psi_{<j})) = w(h(\psi))$ for all large $j$. It uses only part 1 of that lemma, which says that the sequence $(\psi_{<j})$ is of transcendental type.

Part 2. Let $I$ be the set of the $i \ge 1$ with $g^{[i]} \ne 0$, and let $\beta_i$ be as in part 3. Taylor's formula gives
$$g(x, \psi) - g(x, \psi_{<j}) = \sum_{i\in I}g^{[i]}(x, \psi_{<j})(\psi - \psi_{<j})^i.$$
For large $j$ the term $i$ has the value $\beta_i + i\gamma_j$, by part 1. For $i \ne i'$ in $I$ the values $\beta_i + i\gamma_j$ and $\beta_{i'} + i'\gamma_j$ are equal for at most one $j$, because $\gamma_j$ increases strictly. So for large $j$ one $i$ gives the smallest value, and the right side has the value $m_j = \min_{i\in I}(\beta_i + i\gamma_j)$, which increases strictly with $j$. By part 1, $g(x, \psi) \ne 0$, and $w(g(x, \psi_{<j})) = \beta_0 = w(g(x, \psi))$ for large $j$. If $m_j < \beta_0$ for a large $j$, then $g(x, \psi_{<j}) = g(x, \psi) - (g(x, \psi) - g(x, \psi_{<j}))$ has the value $m_j \ne \beta_0$, which is false. The strict increase gives $m_j = \beta_0$ for at most one $j$. So $m_j > \beta_0$ for all large $j$, and $\beta_0 < \beta_i + i\gamma_j < \beta_i + i\Lambda$ for each $i \in I$.

Part 3. We have $(g^{[1]})^{[l-1]} = \binom{l}{1}g^{[l]} = lg^{[l]}$, and $l \ne 0$ in $k$. So $(g^{[1]})^{[l-1]} \ne 0$, hence $g^{[1]} \ne 0$, and part 2 for $g^{[1]}$ and $i = l - 1$ gives $\beta_1 < \beta_l + (l - 1)\Lambda$. $\square$

In the same way Lucas' theorem gives $\beta_{p^e} < \beta_l + (l - p^e)\Lambda$ when $p^e$ is the exact power of $p$ that divides $l$ and $l > p^e$, because $\binom{l}{p^e} \ne 0$ in $k$. So the dominant Hasse derivative in the sense of Kaplansky [Kap42] has an index that is a power of $p$. We use only part 3.

**Theorem 11.45.7 (the rigid shape of an infinite process).** Assume the claim of Lemma 11.42.11. Let $m \ge 1$, let $\psi$ be a bounded arc, let $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm p}, t^p]$, and let $(F_j)$ be an infinite formal toric process of $(\psi, F_0)$. Then there are $J$ and $h^*$ with these properties.

1. $h_j = h^*$ for each $j \ge J$, $p \mid h^*$, and $p \le h^* \le \deg_tF_0$.
2. For each $j \ge J$ the leading line of $F_j'$ is of the first kind, $l_0 = 0$, its polynomial is $q_j = u_j(\zeta - c_j)^{h^*}$ with $u_j \in k^\times$, and each of its points has its last coordinate in $p\mathbb{N}$. So $q_j = u_j(\zeta^p - c_j^p)^{h^*/p}$.
3. $E_{j+1} = E_j + h^*n_{j+1}$ and $g_{j+1} = g_j + h^*w(n_{j+1})$ for each $j \ge J$. So $g_j$ increases to $g_\infty = g_J + h^*(\Lambda - \gamma_J)$.
4. If $\partial F_0/\partial t \ne 0$, then $g_\infty \le w(\partial F_0/\partial t(x, \psi)) + \Lambda$. If $\pi(\hat f) \ne 0$, then $g_\infty \le w(\pi(\hat f))$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.42.11, which holds with no claim by Corollary 11.57.4, Lemmas 11.40.3 and 11.42.5, Lemma 11.45.1, Lemma 11.45.3, Corollary 11.45.5 and Lemma 11.45.6. It uses no claim.

*Proof.* Let $\beta_l = w(F_0^{[l]}(x, \psi))$ for the $l$ with $F_0^{[l]} \ne 0$. By the remark after Lemma 11.45.1 and by Lemma 11.45.6, part 1, for large $j$ the smallest value on the row $l$ of $\pi(\Psi_j)$ is $\beta_l + l\gamma_j$ if $p \nmid l$, and at least $\beta_l + l\gamma_j$ if $p \mid l$.

Step 1: no point in a row $l \ge 2$ with $p \nmid l$. If $\partial F_0/\partial t = 0$, then $F_0 \in k[x^{\pm1}, t^p]$, and $F_0^{[l]} = 0$ for each $l$ with $p \nmid l$, because $\binom{pa}{l} = 0$ in $k$ by Lucas' theorem. So these rows are empty. If $\partial F_0/\partial t \ne 0$, then by Lemma 11.45.6, part 3, $\beta_1 - \beta_l < (l - 1)\Lambda$ for each such $l$ with $F_0^{[l]} \ne 0$. There are finitely many such $l$, and $(l - 1)\gamma_j \to (l - 1)\Lambda$. So for large $j$ we have $\beta_1 + \gamma_j < \beta_l + l\gamma_j$. Then each point of the row $l$ has a larger value than a point of the row $1$, so it is not on the leading line. By Lemma 11.45.1, part 3, the same holds for the leading line of $F_j'$.

Step 2: no line of the second kind. By Lemma 11.45.3, a line of the second kind has no point with $p \mid l$. For large $j$ it has no point in a row $l \ge 2$ with $p \nmid l$ by Step 1. So it lies in the row $1$, it is one point, and the pair stops. This is false, so for large $j$ each line is of the first kind.

Step 3. Choose $J$ such that Steps 1 and 2 hold for $j \ge J$ and $h_j = h^*$ for $j \ge J$ (Lemma 11.42.5, part 2). For $j \ge J$, Lemma 11.45.3 gives $l_0 = 0$, $q_j = u_j(\zeta - c_j)^{h^*}$ and part 3. By Corollary 11.45.5, $h^* \ge 2$. Assume that the line $j$ has a point in the row $1$. By Step 1 the other points are in the rows $l \in p\mathbb{N}$, so $q_j'(\zeta) = u_{j,1} + \sum_{l\in p\mathbb{N}}lu_{j,l}\zeta^{l-1} = u_{j,1} \ne 0$, where $u_{j,l}$ is the coefficient of $\zeta^l$. Then $\operatorname{ord}_{c_j}q_j \le 1$, and Lemma 11.40.3, part 2, gives $h_{j+1} \le 1$, which is false. So all points of the line are in the rows $l \in p\mathbb{N}$, the largest one $h^*$ too, and $p \mid h^*$, $h^* \ge p$. Lemma 11.45.1, part 4, gives $h^* \le \deg_tF_0$. In characteristic $p$, $(\zeta - c_j)^{h^*} = (\zeta^p - c_j^p)^{h^*/p}$. This proves parts 1 and 2.

Part 4. Let $\partial F_0/\partial t \ne 0$, so $F_0^{[1]} \ne 0$. For large $j$ the row $1$ of $\pi(\Psi_j)$ has a point of the value $\beta_1 + \gamma_j$, and by Step 3 it is not on the leading line. So $g_j < \beta_1 + \gamma_j$. With part 3 this is $g_J + h^*(\gamma_j - \gamma_J) < \beta_1 + \gamma_j$, and the limit gives $g_\infty \le \beta_1 + \Lambda$. If $\pi(\hat f) \ne 0$, Lemma 11.42.5, part 3, gives $g_j \le w(\pi(\hat f))$ for each $j$. $\square$

**Corollary 11.45.8 (pairs of height less than $p$).** Assume the claim of Lemma 11.42.11, and let $m \ge 1$.

1. Let $\psi$ be a bounded arc, and let $(F_j)$ be a formal toric process of $(\psi, F_0)$ in which some pair has a height less than $p$. This holds if $\deg_tF_0 < p$. Then the process is finite.
2. Let $(E, \nu)$ be in the Setting, let $a \in E \setminus E^p$, and let $((x, t), f)$ be a pair on a good ring of $E$ that stops or has a height less than $p$. This holds if $\deg_tf < p$. Then each toric process and each toric Newton process that starts at $((x, t), f)$ stops.

For $p = 2$ the condition is that some pair has height $1$. For $m = 2$ and given the claim, part 2 answers Problem 11.40.16, part 2, for these pairs. It also answers part 1 for these pairs and the processes that use a toric step at each pair with $\nu(t_j) \in w_j(\mathbb{Z}^2) \setminus w_j(\mathbb{N}^2)$. Such a process is a toric Newton process, because a chain step is a toric step, and the pairs with $\nu(t_j) \in w_j(\mathbb{Z}^2)$ are the pairs with $a(r_0) = 1$. At the pairs with $\nu(t_j) \notin w_j(\mathbb{Z}^2)$ there is no toric step, and the process can use any Newton step.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.42.11, which holds with no claim by Corollary 11.57.4, Theorem 11.45.7, Lemma 11.40.3, Corollary 11.40.4, Lemma 11.42.4 and Corollary 11.42.8. It uses no claim.

*Proof.* Part 1. If the process is infinite, the heights do not grow (Lemma 11.42.5, part 2), so $h^* < p$, and this contradicts Theorem 11.45.7, part 1. If $\deg_tF_0 < p$, then $h_0 < p$ by Lemma 11.45.1, part 4.

Part 2. Let a toric Newton process that starts at the pair not stop. By Corollary 11.40.4, $a(r_{0,j}) = 1$ for all $j \ge J'$, so the pairs $j \ge J'$ form an infinite toric process that starts at the pair $J'$. By Lemma 11.40.3, part 3, its first pair has height $h_{J'} \le h_0 < p$. By Corollary 11.42.8, part 1, its arc is bounded, and by Lemma 11.42.4, part 2, it is the formal toric process of $(\psi, f_{J'})$ with the same data, so it is infinite and has a pair of height less than $p$. This contradicts part 1. A toric process is a toric Newton process with $J' = 0$. The height of a pair is at most $\deg_tf$, the largest last coordinate of a point of $f$. $\square$

Toric Newton processes exist from each pair (the remark after Problem 11.42.14). So, given the claim, part 2 gives an extended Newton process that stops from each pair of height less than $p$.

### The tree of degenerate paths

**Lemma 11.45.9 (the tree of degenerate paths).** Fix $w$ and $F_0 \in k[x^{\pm1}, t] \setminus k[x^{\pm p}, t^p]$. Let $\mathcal{T}$ be the set of the finite sequences $((n_0, c_0), \dots, (n_{j-1}, c_{j-1}))$ with $n_i \in \mathbb{Z}^m$, $w(n_i) > 0$ and $c_i \in k^\times$ such that for each $i < j$, with $\psi_{<i} = \sum_{s<i}c_sx^{M_{s+1}}$ and $M_{s+1} = n_0 + \dots + n_s$, the polynomial $\pi(\Psi_i)$ is not $0$ and its leading line for the weight $w_{1,i}$ is degenerate for the residue $c_i$.

1. $\mathcal{T}$ is a tree under the order of prefixes, and each node has finitely many children. A child $(n, c)$ has $n = (A - A')/(l' - l)$ for two points $(A, l)$, $(A', l')$ of $\pi(\Psi_j)$ with $l < l'$, and $c$ is a root of $q$ in the first kind or of $Q'$ in the second kind.
2. For each arc $\psi$, each choice of the $N_i$ and each $j$ such that the pairs $0, \dots, j - 1$ of the formal toric process of $(\psi, F_0)$ exist and do not stop, the sequence $((n_i, c_i))_{i<j}$ lies in $\mathcal{T}$.
3. If $\mathcal{T}$ has no node of length $d$, then each formal toric process of $F_0$ for the weight $w$, along each arc and with each choice of the $N_i$, ends or stops at a pair $j < d$. If $\mathcal{T}$ is infinite, it has an infinite branch, and the arc of this branch has no nondegenerate pair.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.45.1, Lemma 11.40.3 and König's lemma on finitely branching trees.

*Proof.* Part 1. A prefix of a node is a node, because the condition for $i$ uses only $(n_s, c_s)_{s\le i}$. Let $(n, c)$ be a child of a node of length $j$. The leading line for $n$ is degenerate, so it has two points $(A, l) \ne (A', l')$ (Lemma 11.40.3, part 1, and the remark after Definition 11.38.7). Both have the value $w(A + ln) = w(A' + l'n)$, so $A + ln = A' + l'n$ because $w$ is injective, $l \ne l'$, and $n = (A - A')/(l' - l)$. There are finitely many pairs of points. The residue $c$ is a root of $q$, or of $Q' \ne 0$ (Lemma 11.40.3, part 2), so there are finitely many choices.

Part 2. A pair that exists and does not stop has $F_i' \ne 0$ and a degenerate leading line. By Lemma 11.45.1, parts 3 and 4, $\pi(\Psi_i) \ne 0$ and its leading line is degenerate for $c_i$.

Part 3. The first claim follows from part 2. The second is König's lemma, with part 1, and Lemma 11.45.1, part 3, for the pairs of the branch. $\square$

The tree does not see the condition that $w_{1,j}$ is constant on $F_j'$, which can depend on the $N_i$ (Exercise 5). So an infinite branch gives an infinite formal toric process with $N_i = 0$ unless some pair of the branch stops for this reason.

The script of the notes searches the tree with the residues in $\mathbb{F}_4$ for $p = 2$ and in $\mathbb{F}_9$ for $p = 3$, with $w(e_1) = 1$, $w(e_2) = \sqrt2$, exact arithmetic in $\mathbb{Z}[\sqrt2]$, $N_i = 0$, and at most $1500$ nodes for each $F_0$. It ignores the condition that $w_{1,j}$ is constant on $F_j'$. The polynomials $F_0$ have at most $5$ terms, with $\deg_{x_i}F_0 \le 3$. For $562$ random $F_0 \in \mathbb{F}_2[x_1, x_2, t]$ with $\deg_tF_0 \le 4$ it reached the depth $8$ for $102$ of them, and for $290$ random $F_0 \in \mathbb{F}_3[x_1, x_2, t]$ with $\deg_tF_0 \le 6$ it reached the depth $6$ for $42$ of them. Among the $169$ paths of full depth that it found, none ends at a pair of height at least $p$. All of them end with height $1$, and by Theorem 11.45.7 and Corollary 11.45.8 such paths cannot continue forever along a bounded arc, given the claim. Long finite paths of height $1$ exist (Example 11.45.10). The search is not complete: it misses the residues outside these finite fields, the paths beyond the node limit, and all $F_0$ of larger degree. So it is evidence and not a proof.

### Examples

**Example 11.45.10 (a long finite process along the Pell arc).** Let $m = 2$, $w(e_1) = 1$, $w(e_2) = \sqrt2$, and let $\psi$ be the arc of Example 11.44.9, with $n_j$ given by $(\sqrt2 - 1)^{j+1}$ and $\Lambda = 1/\sqrt2$. Let $J \ge 2$, and let $D \in \mathbb{N}^2$ be such that $x^D\psi_{<J} \in k[x]$ and $D + M_{i+1} \notin p\mathbb{Z}^2$ for each $i < J$. Let $F_0 = x^D(t - \psi_{<J}) \in k[x, t]$, and let $N_j = 0$. Then $\Psi_j = x^D(x^{M_j}T - \sum_{j\le i<J}c_ix^{M_{i+1}})$ for $j \le J$. For $j < J$ the leading line is $\{(D + M_{j+1}, 0), (D + M_j, 1)\}$, of the first kind and of height $1$, with $q = \zeta - c_j$ up to a factor in $k^\times$, so it is degenerate for the residue $c_j$. The polynomial $F_j' = \pi(\Psi_j)$ has more than two points for $j < J - 1$, and exactly the two points of the line for $j = J - 1$. So the pairs $0, \dots, J - 2$ do not stop, and the pair $J - 1$ stops because $w_{1,J-1}$ is constant on $F_{J-1}'$. Here $\hat f = x^D(\psi - \psi_{<J})$, and $w(\pi(\hat f)) > w(D) \ge 1 > \Lambda$, so Theorem 11.45.2 says nothing, as it must.

For $p = 3$, $c_j = 1$ for each $j$ and $J = 3$ we have $M_1 = (-1, 1)$, $M_2 = (2, -1)$, $M_3 = (-5, 4)$, and $D = (5, 1)$ works, with $F_0 = x_1^5x_2t - x_1^4x_2^2 - x_1^7 - x_2^5$. Then $F_1 = x_1^4x_2^2t_1 - x_1^7 - x_2^5$ and $F_2 = x_1^7t_2 - x_2^5$, and the pair $2$ stops because $w_{1,2}$ is constant on $F_2'$ (Exercise 5).

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.45.1, Theorem 11.45.2 and Example 11.44.9.

For $p = 3$ and $J \le 7$ the condition on $D$ can be met with $D \in 3\mathbb{N}^2$, because none of $M_1, \dots, M_7$ lies in $3\mathbb{Z}^2$. For $p = 2$ the classes of $M_1, \dots, M_4$ modulo $2$ are all four classes, so $J \le 3$. The heights of the example are $1$. So the example agrees with Corollary 11.45.8, which says that each process with $\deg_tF_0 = 1 < p$ along a bounded arc is finite, given the claim. It shows that such a process can have several steps that do not stop.

### The open problem

**Problem 11.45.11 (an infinite process of height divisible by $p$).** Let $m = 2$. Are there an injective homomorphism $w \colon \mathbb{Z}^2 \to \mathbb{R}$ with $w(e_1), w(e_2) > 0$, a bounded arc $\psi$, an element $F_0 \in k[x_1, x_2, t] \setminus k[x_1^p, x_2^p, t^p]$, an infinite formal toric process of $(\psi, F_0)$, an index $J$ and an integer $h^* \in p\mathbb{N}$ with $h^* \ge p$, such that for each $j \ge J$ the pair $j$ has height $h^*$, its leading line is of the first kind with the polynomial $q_j = u_j(\zeta^p - c_j^p)^{h^*/p}$, and each point of the line has its last coordinate in $p\mathbb{N}$? The smallest case is $p = 2$ and $h^* = 2$, with the lines $\{(E_j, 0), (E_j - 2n_j, 2)\}$, $q_j = u_j(\zeta^2 + c_j^2)$ and $E_{j+1} = E_j + 2n_{j+1}$.

Status: answered in Section 11.55, with no claim, for each prime $p$: the answer is no (Theorem 11.55.5 and Corollary 11.55.7, part 1). This statement is not in Lean. The earlier partial answers were these. Given the claim of Lemma 11.42.11, Section 11.47 gives a negative answer for $F_0$ with $\partial F_0/\partial t = 0$ (Theorem 11.47.4), for the arcs with $n_j \in p\mathbb{Z}^m$ for large $j$ (Theorem 11.47.5), and for $p = 2$ and $\deg_t\pi(F_0) \le 2$ (Corollary 11.47.9). Section 11.50 shows with no claim that for $p = 2$ and $\deg_t\pi(F_0) \le 4$ a process as in the problem has $h^* = 4$ (Theorem 11.50.3). So for $p = 2$ and $\deg_t\pi(F_0) \le 3$ the answer is no. Given the claim, this answers Problem 11.47.11 (Corollary 11.50.5). For $p = 2$ and $\deg_t\pi(F_0) = 4$ the answer is no if $w(a_3) \ne w(\pi(a_4)) + \Lambda$, with no claim (Theorem 11.50.7), and the boundary case is Problem 11.50.8. Section 11.52 shows with no claim that the answer is no in the boundary case (Theorem 11.52.2), and that for $p = 2$ and $\deg_t\pi(F_0) \le 8$ a process as in the problem has $h^* = 8$ (Theorems 11.52.3 and 11.52.4 and Theorem 11.52.5). So for $p = 2$ and $\deg_t\pi(F_0) \le 7$ the answer is no, with no claim, and for $\deg_t\pi(F_0) = 8$ the question is Problem 11.52.10. The other cases that these results and Corollary 11.45.8 did not cover, for example $p = 2$ with $\deg_t\pi(F_0) \ge 9$, stayed open. Section 11.55 settles all cases with no claim: no infinite formal toric process along a bounded arc has a constant height $h \ge 2$ (Theorem 11.55.5), and none is infinite (Corollary 11.55.7, part 1). Section 11.57 proves Lemma 11.42.11 with no claim (Corollary 11.57.4), so the partial answers above that were given the claim now use no claim.

Given the claim of Lemma 11.42.11, Theorem 11.45.7 shows that Problem 11.42.14, part 1, has a positive answer if and only if Problem 11.45.11 has one, and that a process as in Problem 11.45.11 also satisfies $\pi(\hat f) = 0$ or $w(\pi(\hat f)) \ge \Lambda$ (Theorem 11.45.2) and the inequalities of Theorem 11.45.7, part 4. For $p = 2$ and $\deg_tF_0 \le 3$ the case $h^* = 2$ is the only case (Exercise 4). In the case $h^* = p$ the line has the two points in the rows $0$ and $p$. The row $p$ of $\Psi_j$ is $F_0^{[p]}(x, \psi_{<j})x^{pM_j}T^p$, and the map $\pi$ removes its terms $x^{B + pM_j}T^p$ with $B \in p\mathbb{Z}^m$, so its smallest value after $\pi$ is $w(\pi(F_0^{[p]}(x, \psi_{<j}))) + p\gamma_j$. Lemma 11.45.6 controls the values of polynomials in $\psi_{<j}$, but not the values of their parts outside $\mathcal{H}_p$. This is the point where the method stops. Section 11.47 writes these parts as $p$-th powers of polynomials in the components of $\psi_{<j}$ (Lemma 11.47.1), and it controls them when these polynomials depend on one component only, or when $p = 2$ and $\deg_t\pi(F_0) \le 2$.

### Exercises

1. Let $\sigma$ be the substitution $T = x^n(c + T')$, with $n \in \mathbb{Z}^m$ and $c \in k^\times$. Show that $\pi(RP) = R\pi(P)$ for $R \in k[x^{\pm p}, T^p]$ and $P \in k[x^{\pm1}, T]$, that $\sigma$ maps $k[x^{\pm p}, T^p]$ into $k[x^{\pm p}, T'^p]$, and that $\pi(\sigma(\pi(P))) = \pi(\sigma(P))$.
2. Let the leading line of a pair be of the second kind. Show that a point $(E - ln, l)$ of the line is in $p\mathbb{Z}^{m+1}$ if and only if $p \mid l$. Deduce that the line has no point in the row $0$, and that a line of the second kind of height $h < p$ has at most $h$ points.
3. Let $g \in k[x^{\pm1}, t]$. Show that $(g^{[1]})^{[l-1]} = lg^{[l]}$, and that $g^{[l]} = 0$ for each $l$ with $p \nmid l$ if $\partial g/\partial t = 0$. Show that $\binom{l}{p^e} \ne 0$ in $k$ if $p^e$ is the exact power of $p$ that divides $l$.
4. Let $p = 2$ and $\deg_tF_0 \le 3$. Assume the claim of Lemma 11.42.11. Show that an infinite formal toric process of $(\psi, F_0)$ along a bounded arc has, for large $j$, the height $2$, the lines $\{(E_j, 0), (E_j - 2n_j, 2)\}$ with $q_j = u_j(\zeta^2 + c_j^2)$, and $E_{j+1} = E_j + 2n_{j+1}$.
5. In Example 11.45.10 with $p = 3$, $J = 3$ and $D = (5, 1)$, compute $F_1$ and $F_2$, and show that the pair $2$ stops when $N_1 = 0$. Show that with $N_0 = 0$ and $N_1 = 1$ the pair $2$ does not stop, that $F_3 = x_2^5t_3 + x_1^{-21}x_2^{20}(t_3 + t_3^4)$ with $N_2 = 0$, and that the pair $3$ stops. Show that $w(\pi(\hat f)) = 17 - 7\sqrt2 > \Lambda$.

### What this section does not prove

- It does not answer Problem 11.42.14, part 1. It reduces it, given the claim of Lemma 11.42.11, to Problem 11.45.11, an infinite process of a rigid shape with a height divisible by $p$. We know no such process, and we know no proof that none exists, not even for $p = 2$ and $h^* = 2$.
- Corollary 11.45.5, Lemma 11.45.6, Theorem 11.45.7 and Corollary 11.45.8 use Lemma 11.42.11. In this section it was a claim through Volume 5, Corollary 4.5.6, with [Kuh10, Theorem 1.1] and [Kap42], or the second proof of Volume 5, Theorem 4.5.24. Section 11.57 proves it with no claim (Corollary 11.57.4), so these statements now use no claim. Lemma 11.45.1, Theorem 11.45.2, Lemma 11.45.3, Theorem 11.45.4, Lemma 11.45.9 and Example 11.45.10 use no claim.
- It does not show that each toric Newton process with $m = 2$ stops. Corollary 11.45.8 covers the pairs of height less than $p$ only, given the claim.
- It does not treat the charts that change the field $k(x)$ (Problem 11.42.14, part 2).
- The computer search of Lemma 11.45.9 is not complete. It uses residues in $\mathbb{F}_4$ and $\mathbb{F}_9$, one weight, small $F_0$, a limit on the nodes, and $N_i = 0$.
- It gives no new case of local uniformization, of the property M or of Target T7. For $m \le 2$ local uniformization is known ([Abh56s] for $m = 1$, Volume 3, Theorem 4.1.5 for $m = 2$). The results are about the method of Sections 11.38, 11.40 and 11.42.

### Status

Lemma 11.45.1, Theorem 11.45.2, Lemma 11.45.3, Theorem 11.45.4, Lemma 11.45.9 and Example 11.45.10 are results of this project and use no claim. Corollary 11.45.5, Lemma 11.45.6, Theorem 11.45.7 and Corollary 11.45.8 were claims through Lemma 11.42.11, and now use no claim, by Corollary 11.57.4. Result of this project, not in a journal. No outside referee has read this proof. Theorem 11.45.4 uses the rigidity lemma, Lemma 11.42.6, which uses the theory of derivations of field extensions [Mat, Section 26]. Problem 11.45.11 is answered in the negative with no claim in Section 11.55 (Theorem 11.55.5 and Corollary 11.55.7, part 1). Given the claim, it is equivalent to Problem 11.42.14, part 1. None of these statements is in Lean. Good rings are in Lean as `Singularity.IsGoodRing`, and types M and T and unobstructed steps as `Singularity.T7UnobstructedStep.IsTypeM`, `Singularity.T7UnobstructedStep.IsTypeT` and `Singularity.T7UnobstructedStep.IsUnobstructedStep`. The chart of a full monomial (Lemma 11.35.2), which Theorem 11.38.8 uses at a pair that stops, is the related Lean statement `Singularity.T7ObstructedCharts.exists_chart_of_isFullMonomial`. The script of the notes passes $6940$ checks of $41$ kinds with sympy and exact arithmetic in $\mathbb{Z}[\sqrt2]$ and in finite fields, with no failure. A referee check inside the project recomputed the normal form, Theorem 11.45.2 along the Pell arc, the bounds of Lemmas 11.40.3 and 11.45.3, the candidate vectors of Lemma 11.45.9, Example 11.45.10 and the exercises with a second script, `bounded-arcs-referee_check.py`, that does not use the script of this section. The same check corrected the remark after Corollary 11.45.8: a process of Problem 11.40.16, part 1, is a toric Newton process if it uses a toric step at each pair with $\nu(t_j) \in w_j(\mathbb{Z}^2) \setminus w_j(\mathbb{N}^2)$, not at each pair with $\nu(t_j) \notin w_j(\mathbb{N}^2)$, where no toric step exists if $a(r_0) \ge 2$. It also added the term $p\gamma_j$ in the remark after Problem 11.45.11, removed the words on algebraic arcs from the remark on the search, and corrected two references. It found no false statement.

### Notes and references

The normal form of Lemma 11.45.1 removes the choices $N_j$ from the data of the leading lines. It is the toric form of Exercise 11.40.1. Theorem 11.45.4 is a Newton iteration in the Hahn field of Lemma 6.10.1 (H. Hahn, see [Kap42]), followed by the rigidity lemma of Section 11.42. Lemma 11.42.11 uses that the henselization of $k(x)$ with a monomial valuation is algebraically maximal, which is a consequence of Kuhlmann's generalized stability theorem [Kuh10] and of Kaplansky's theory of pseudo Cauchy sequences [Kap42]. The comparison of the values of the Hasse derivatives in Lemma 11.45.6 is the computation of Kaplansky [Kap42] for pseudo Cauchy sequences of transcendental type. The facts on derivations are in [Mat, Section 26]. Local uniformization for $m = 1$ is Abhyankar's theorem [Abh56s]. The reduction to the rigid shape of Theorem 11.45.7 and the end of the processes at pairs of height less than $p$ are new in this project.

The script `scratch/bounded-arcs-and-the-toric-process_check.py` of the project checks: the signs in $\mathbb{Z}[\sqrt2]$ against sympy; the fields $\mathbb{F}_4$, $\mathbb{F}_8$ and $\mathbb{F}_9$ from their tables; the normal form of Lemma 11.45.1 on $122$ random processes for $p \in \{2, 3, 5\}$ with residues in these fields, with the same leading lines, kinds, heights and nondegeneracy for $F_j'$ and $\pi(\Psi_j)$; the toric substitution against sympy modulo $p$ on $24$ cases; the composition of Hasse derivatives, Taylor's formula with sympy, and the binomial facts of Exercise 3; the Pell arc of Example 11.44.9; Theorem 11.45.2 on $209$ random $F_0$ along the Pell arc with $w(\pi(\hat f)) < \Lambda$, with the stop at a pair $j \le j_0$ and the one point $(\hat E, 0)$ on $627$ later lines; the inequality of Lemma 11.45.6, part 2, in $182$ cases and the constancy of part 1 in $430$ cases along the Pell arc, as a test of the claim; Lemma 11.45.3 on $829$ edges of the tree with constant height, and the second kind of height $1$ on $261$ lines; the inequality $h_{j+1} \le \mu \le h_j$ of Lemma 11.40.3; the completeness of the candidate vectors of Lemma 11.45.9; the search described after Lemma 11.45.9; and Example 11.45.10 for $p \in \{2, 3\}$ and $2 \le J \le 6$, with Exercise 5.
