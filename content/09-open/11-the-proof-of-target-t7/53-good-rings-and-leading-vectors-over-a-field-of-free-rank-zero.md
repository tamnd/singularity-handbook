---
title: Good rings and leading vectors over a field of free rank zero
nodes: []
sources: [Kuh10c, Abh56, Tem13, Ful93, Mat, KK05]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Good rings and leading vectors over a field of free rank zero

Problem 11.51.13, part 1, asks about the steps over one explicit field. Let $p \ge 3$, let $E = k(x_1, x_2, x_3, t)$ be the field of Theorem 11.51.5, part 2, with $m = 3$, let $a = (x_1^p + x_1)/(t^{p^2} - t)$, and let $E' = E(a^{1/p})$. The value group of $E'$ is $p$-divisible, so $E'$ is wild and its free rank is $0$. The field $E'$ is not rational (Theorem 11.46.5). Remark 11.51.12, part 3, gave $E'$ a good ring only through the claim of Lemma 11.42.11, which Section 11.57 removes (Corollary 11.57.4), and no theorem of this chapter decides if each step over $E'$ is unobstructed. So $E'$ is a natural place to look for an obstructed step, that is, for a negative answer to Problem 11.44.10, part 1, and for an instance of Problem 11.29.17. This section studies the steps over $E'$ with explicit good rings and with a leading vector on a toric chart.

The results are these.

1. Explicit good rings. With $U = a^{1/p}$, $V = t$ and $W = UV^p - x_1$, the field $E'$ has explicit good rings in each of the three cases $\nu(t) < \nu(x_1)$, $\nu(t) > \nu(x_1)$ and $\nu(t) = \nu(x_1)$ (Proposition 11.53.2). They use no claim. So an obstructed step over $E'$ with $d = 4$ would be an instance of Problem 11.29.17 with no claim.
2. A surface field of rational rank $2$. We have $E' = F'_1(x_2, x_3)$ with the Hermitian surface field $F'_1 = k(U, V, W)$. The value group of $F'_1$ has the rational rank $2$, not $1$ (Lemma 11.53.1). So $E'$ is not of the form of Theorem 11.49.4, and the values of $x_2, x_3$ have exactly one relation modulo $\mathbb{Q}\Gamma_{F'_1}$. This relation is a line $\ell = \mathbb{Q}n_0$ in $\mathbb{Q}^2$, the *tie line*.
3. No pair on the explicit rings. For $b_1 = x_2^pUW + x_3^pV$ no good ring of Proposition 11.53.2 carries a pair, and no good ring whose parameters generate one of the three fields $L$, $L''$, $L_W$ of these rings carries one (Proposition 11.53.3). So the toric processes of Sections 11.38 to 11.44 that start on these rings do not reach a pair for $b_1$.
4. The leading vector criterion. For a field $E = F(z)$ over a surface field $F$ of rational rank $2$, with one relation between the values, Theorem 11.53.5 extends Proposition 11.49.3. Two terms can have the same value only along the tie line. The terms of least value give a *leading vector* $\Lambda(f) \in k^{m+1}$. If $\Lambda(f) \ne 0$, the step is unobstructed, with no claim. Under a mild condition, $\Lambda(f) = 0$ if and only if a polynomial $P$ of one variable has a multiple root at the residue $c_\zeta$ of a monomial of value $0$, or a related polynomial has a root of its derivative there.
5. Unobstructed steps with no claim. Each step over $E'$ with a generator in $F'_1[x_2^{\pm 1}, x_3^{\pm 1}]$ whose support has no two points that differ by a vector of the tie line is unobstructed (Corollary 11.53.6). This covers each generator $gx_2^{e_2}x_3^{e_3}$ with $g \in F'_1$, so the generators $x_1$, $t$, $x_2$ and $U$, and it covers $b_1$ if $\gamma_2 - \gamma_3 \notin \mathbb{Q}\Gamma_{F'_1}$ (Example 11.53.7).

What stays open is the case where the leading vector is $0$ for each choice of the element and of the chart. There a cancellation along the tie line persists, and one needs a toric Newton process along the tie line with coefficients in $F'_1$. Problem 11.53.10 states this. We find no obstructed step.

We are honest about the value of these results. Theorem 7.14.1, part 1, a result of this project that no outside expert has read, gives HR, M and local uniformization for the wild fields of the Setting. So this section gives no new case of local uniformization or of the property M. Its results are about the method of Theorems 11.29.6 and 11.49.4, that is, about the steps on which that method shows that no obstruction occurs.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p \ge 3$. We use the Setting of Section 11.8, the good rings of Definition 3.50.1, Definition 11.29.2 for the types M and T and for unobstructed steps, and the notation of Section 11.49: a regular local ring of $E$ along $\nu$, the log vector $\varphi_D(f)$, whose components generate the log Jacobian ideal $J_D(f)$, and monomials in $D$. A good ring *carries a pair* for $a$ if the equivalent conditions of Theorem 11.44.4, part 2, hold.

*The field $E$.* Let $\gamma_1, \gamma_2, \gamma_3$ be positive real numbers that are linearly independent over $\mathbb{Q}$, and let $\Gamma = \bigoplus_i\mathbb{Z}[1/p]\gamma_i$. Let $E = k(x_1, x_2, x_3, t)$ with the valuation $\nu$ of Theorem 11.51.5, part 1. So $(E, \nu)$ is in the Setting with $m = 3$, $\Gamma_E = \Gamma$, $\nu(x_i) = \gamma_i$, $\tau = \nu(t) > 0$, and $S = k[x, t]_{(x, t)}$ is a good ring with the parameters $(x; t)$. The value $\tau$ is an element of $\Gamma$, and we know no more about it. We write $\tau = c_1\gamma_1 + c_2\gamma_2 + c_3\gamma_3$ with $c_i \in \mathbb{Z}[1/p]$. By Theorem 11.51.5, part 2, $E$ is wild, $h(E) = \rho(E) = 0$, and each step over $E$ is in case D.

*The step.* Put
$$a = \frac{x_1^p + x_1}{t^{p^2} - t}, \qquad U = a^{1/p}, \qquad V = t, \qquad W = UV^p - x_1, \qquad E' = E(U).$$
By Lemma 11.46.4 and Theorem 11.46.5, $a \notin E^p$, $[E' : E] = p$,
$$W^p + W = c, \qquad c = U^pV + UV^p, \qquad x_1 = W^p - U^pV,$$
and $E' = F'_1(x_2, x_3)$ with $F'_1 = k(U, V, W)$. The map $k[u, v, w] \to F'_1$ with $(u, v, w) \mapsto (U, V, W)$ has the kernel generated by $G = w^p + w - u^pv - uv^p$, and $x_2, x_3$ are algebraically independent over $F'_1$. By Lemma 11.8.1, part 4, $(E', \nu)$ is in the Setting with $m = 3$. We write $\nu$ for the extension to $E'$.

*The values.* Since $\gamma_1 > 0$, $\nu(x_1^p + x_1) = \gamma_1$. Since $\tau > 0$, $\nu(t^{p^2} - t) = \tau$. So $\nu(a) = \gamma_1 - \tau$ and
$$\delta = \nu(U) = \frac{\gamma_1 - \tau}{p}, \qquad \gamma_1 = p\delta + \tau.$$
We distinguish three cases.

- Case A: $\tau < \gamma_1$, so $\delta > 0$.
- Case B: $\tau > \gamma_1$, so $\delta < 0$. We put $y = U^{-1}$, $z = U^pV$ and $\chi = V/U$. Then $\nu(y) = -\delta > 0$, $\nu(z) = \gamma_1$ and $\nu(\chi) = \tau - \delta > 0$.
- Case C: $\tau = \gamma_1$, so $\delta = 0$. Then $U$ has a residue $c_U \in k^\times$, and we put $U_1 = U - c_U$, so $\nu(U_1) > 0$.

In all cases we put $s' = x_1U^{-p}$. Then $\nu(s') = \gamma_1 - p\delta = \tau$, and
$$V^{p^2} - V = \frac{x_1^p + x_1}{U^p} = s'^pU^{p^2 - p} + s'.$$

### The value group and the tie line

**Lemma 11.53.1 (Abhyankar subfields and the tie line).** In this notation:

1. Let $I \subsetneq \{1, 2, 3\}$, and let $x_I = (x_i)_{i \in I}$. Then the field $k(x_I, t)$ has the rational rank $|I| + 1$. So $\nu$ is an Abhyankar valuation on $k(x_I, t)$, and its value group is isomorphic to $\mathbb{Z}^{|I| + 1}$.
2. $F'_1$ is a finite extension of $k(x_1, t)$. The pair $(F'_1, \nu)$ is in $\mathcal{C}(2, k)$, its value group $\Gamma_{F'_1}$ has the rational rank $2$, and $x_2, x_3$ are algebraically independent over $F'_1$.
3. Put $Q_1 = \mathbb{Q}\Gamma_{F'_1}$. Then $\dim_{\mathbb{Q}}Q_1 = 2$, $\gamma_1 \in Q_1$, and $Q_1 + \mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3 = \mathbb{Q}\gamma_1 \oplus \mathbb{Q}\gamma_2 \oplus \mathbb{Q}\gamma_3$. The set $\ell = \{n \in \mathbb{Q}^2 : n_2\gamma_2 + n_3\gamma_3 \in Q_1\}$ is a line, $\ell = \mathbb{Q}n_0$ for a primitive vector $n_0 \in \mathbb{Z}^2$, unique up to sign. If $\tau \notin \mathbb{Q}\gamma_1$, then $n_0$ is proportional to $(c_2, c_3)$.
4. $\Gamma_{E'} = \Gamma_E$, so $h(E') = \rho(E') = 0$, $E'$ is wild, and each step over $E'$ is in case D.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.51.4, part 3, Theorem 11.51.5, the Abhyankar inequality (Volume 3, Theorem 2.1.5) and Volume 3, Corollary 2.2.4. It uses no claim.

*Proof.* Part 1. The field $k(x_I, t)$ has the transcendence degree $|I| + 1$ and the residue field $k$, so the Abhyankar inequality gives $\operatorname{rr} \le |I| + 1$. It contains the elements $x_i$ with $i \in I$, whose values are linearly independent, so $\operatorname{rr} \ge |I|$. For $I = \emptyset$ the rational rank of $k(t)$ is $1$. Let $|I| = m_1 \in \{1, 2\}$, and number the $x_i$ so that $I = \{1, \dots, m_1\}$. We have $h(E) = 0 < 3 - m_1$. Theorem 11.51.4, part 3, applied to the tower with $E_0 = E$ and to the good ring $S$ with the parameters $(x; t)$, says that $k(x_1, \dots, x_{m_1}, t)$ does not have the rational rank $m_1$. So the rational rank is $|I| + 1$, which is the transcendence degree. This is equality in the Abhyankar inequality, and Volume 3, Corollary 2.2.4, gives $\Gamma \cong \mathbb{Z}^{|I| + 1}$.

Part 2. We have $k(x_1, t) = k(x_1, V)$ and $U^p = a \in k(x_1, V)$, and $W = UV^p - x_1$. So $F'_1 = k(x_1, V)(U)$, a finite extension of degree at most $p$. Its valuation has rank one, as a restriction of $\nu$, and its residue field is $k$. It has the transcendence degree $2$, so $(F'_1, \nu) \in \mathcal{C}(2, k)$. A finite extension does not change the rational rank, so part 1 with $I = \{1\}$ gives $\operatorname{rr}\Gamma_{F'_1} = 2$. The last claim is part of Lemma 11.46.4, part 3.

Part 3. The first claim is part 2. We have $x_1 \in F'_1$, so $\gamma_1 \in Q_1$, and the sum $Q_1 + \mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$ contains $\gamma_1, \gamma_2, \gamma_3$ and lies in $\mathbb{Q}\Gamma_{E'} = \mathbb{Q}\Gamma$. So it is the whole space of dimension $3$. The map $n \mapsto n_2\gamma_2 + n_3\gamma_3$ is injective on $\mathbb{Q}^2$, so $\dim(Q_1 \cap (\mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3)) = 2 + 2 - 3 = 1$, and $\ell$ is a line. A line of $\mathbb{Q}^2$ meets $\mathbb{Z}^2$ in $\mathbb{Z}n_0$ for a primitive $n_0$, unique up to sign. If $\tau \notin \mathbb{Q}\gamma_1$, then $\gamma_1$ and $\tau$ are independent elements of $Q_1$, so $Q_1 = \mathbb{Q}\gamma_1 + \mathbb{Q}\tau$. An element $\alpha\gamma_1 + \beta\tau$ lies in $\mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$ if and only if $\alpha + \beta c_1 = 0$, and then it is $\beta(c_2\gamma_2 + c_3\gamma_3)$. So $\ell = \mathbb{Q}(c_2, c_3)$, and $(c_2, c_3) \ne 0$ because $\tau \notin \mathbb{Q}\gamma_1$.

Part 4. For $y \in E'$ we have $y^p \in E^p(a) \subseteq E$, so $p\Gamma_{E'} \subseteq \Gamma_E$. The group $\Gamma_E$ is $p$-divisible, so $\Gamma_{E'} \subseteq p^{-1}\Gamma_E = \Gamma_E \subseteq \Gamma_{E'}$. Theorem 11.51.5, part 2, gives the rest for $E$, and the proof there uses only $\Gamma_E$. $\square$

So $\Gamma_{F'_1} \cong \mathbb{Z}^2$ is finitely generated, while $\Gamma_{E'} = \Gamma$ is not. The case $\tau \in \mathbb{Q}\gamma_1$ is not excluded. Then $Q_1$ contains a value that is not a value of a monomial in $x_1, t$, and we do not know $n_0$ explicitly.

### Good rings of $E'$

**Proposition 11.53.2 (explicit good rings).** In this notation each local ring below is the localization of the given subring of $E'$ at the center of $\nu$. It is a good ring of $E'$ with the regular system of parameters and the good parameters $(x; t)$ that are listed.

1. Case A. The ring $S_A$ of $k[U, V, x_2, x_3, W]$, with the regular system of parameters $(U, V, x_2, x_3)$. The parameters $(V, x_2, x_3; U)$ are good if $\tau \notin \mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$, and the parameters $(U, x_2, x_3; V)$ are good otherwise. The ring $S''_A$ of $k[U, s', x_2, x_3, V]$, with the regular system of parameters $(U, s', x_2, x_3)$, and the good parameters $(s', x_2, x_3; U)$ or $(U, x_2, x_3; s')$ in the same way.
2. Case B. The ring $S_B$ of $k[y, z, x_2, x_3, W]$, with the regular systems of parameters $(y, z, x_2, x_3)$ and $(y, W, x_2, x_3)$, and the good parameters $(z, x_2, x_3; y)$ and $(W, x_2, x_3; y)$. The ring $S''_B$ of $k[x_1, y, x_2, x_3, V]$, with the good parameters $(x_1, x_2, x_3; y)$. It contains $S$. The ring $S^W_B$ of $k[y, W, x_2, x_3, \chi]$, with the good parameters $(W, x_2, x_3; y)$.
3. Case C. The ring $S_C$ of $k[U_1, V, x_2, x_3, W]$, with the good parameters $(V, x_2, x_3; U_1)$. The ring $S''_C$ of $k[U_1, s', x_2, x_3, V]$, with the good parameters $(s', x_2, x_3; U_1)$.
4. The fields of the parameters. Put $L = k(U, V, x_2, x_3)$, $L'' = k(U, x_1, x_2, x_3)$ and $L_W = k(U, W, x_2, x_3)$. The parameters of $S_A$, $S_C$ and of $S_B$ with $z$ generate $L$. The parameters of $S''_A$, $S''_B$ and $S''_C$ generate $L''$. The parameters of $S^W_B$ and of $S_B$ with $W$ generate $L_W$. Each of the three sets of generators is algebraically independent over $k$, and:
   - $E' = L(W)$, $[E' : L] = p$, and $dW = dc = V^p\,dU + U^p\,dV$;
   - $E' = L''(V)$ with $V^{p^2} - V = (x_1^p + x_1)U^{-p}$, $[E' : L''] = p^2$, $E'/L''$ is Galois with the group $\{V \mapsto V + \gamma : \gamma \in \mathbb{F}_{p^2}\}$, and $dV = -U^{-p}\,dx_1$;
   - $E' = L_W(\chi)$ with $\chi^p + \chi = U^{-p-1}(W^p + W)$, $[E' : L_W] = p$, and $d\chi = -U^{-p-2}(W^p + W)\,dU + U^{-p-1}\,dW$.

This statement is not in Lean. Good rings are `Singularity.IsGoodRing`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 3.50.3, Lemma 11.46.4, Theorem 11.48.3, part 3, and Theorem 11.51.5. It follows the method of the proof of Proposition 11.48.4, but it does not use that proposition, which rests on the claim Corollary 6.10.17. It uses no claim. It improves Remark 11.51.12, part 3, where the good ring of $E'$ came from Corollary 11.44.7 and needed the claim of Lemma 11.42.11.

*Proof.* We first check the relations. In case B, $U = y^{-1}$ and $V = zy^p$, so $U^pV = z$ and $UV^p = z^py^{p^2 - 1}$, and $c = z + z^py^{p^2 - 1}$. Also $\chi^p + \chi = V^pU^{-p} + VU^{-1} = U^{-p-1}(UV^p + U^pV) = y^{p+1}(W^p + W)$. In all cases $x_1 = s'U^p$, and the relation for $V$ is the definition of $a = U^p$.

The values of the generators. In case A, $\nu(U) = \delta > 0$, $\nu(V) = \tau > 0$, $\nu(s') = \tau$ and $\nu(W) > 0$, because $W = UV^p - x_1$. In case B, $\nu(y), \nu(z), \nu(\chi) > 0$ by the setting, $\nu(UV^p) - \nu(U^pV) = (p - 1)(\tau - \delta) > 0$, so $\nu(c) = \gamma_1$, and $W^p + W = c$ with $\nu(W) = \nu(UV^p - x_1) > 0$ gives $\nu(W) = \gamma_1$. In case C, $\nu(U_1) > 0$, $\nu(V) = \nu(s') = \tau > 0$, and $\nu(W) > 0$, because $\nu(UV^p) = p\tau$. So in each case all generators have positive values, and the center of $\nu$ on each ring is the ideal generated by the generators.

The fields. In case A, $L(W)$ contains $x_1 = UV^p - W$ and $t = V$, so it contains $E$ and $U$, and $L(W) = E'$. In the same way $L''(V) = E'$, because $W = UV^p - x_1$, and $L_W(\chi) = E'$, because $V = U\chi$. So $E'$ is algebraic over $L$, $L''$ and $L_W$. It has the transcendence degree $4$, so the four generators of each field are algebraically independent. The degrees are those of the proof of Proposition 11.48.4, parts 3, 4 and 5, with $s$ and $\tau$ replaced by $x_1$ and $t$, and the arguments are algebraic. Assume that $W \in L$. The element $W$ is algebraic over $k(U, V)$, and $k(U, V)$ is algebraically closed in the purely transcendental extension $L$, so $W \in k(U, V)$. The element $W$ is integral over the normal ring $k[U, V]$, so $W \in k[U, V]$, and $p\deg W = \deg c = p + 1$, which is impossible. So $X^p + X - c$ has no root in $L$, it is irreducible, and $[E' : L] = p$. Assume that $\chi \in L_W$. In the same way $\chi \in k[U^{\pm 1}, W]$, and the degrees in $W$ give $\chi = \alpha W + \alpha'$ with $\alpha, \alpha' \in k[U^{\pm 1}]$ and $\alpha^p = U^{-p-1}$. This is impossible, because $p$ does not divide $-p - 1$. So $[E' : L_W] = p$. For $L''$, the element $a$ is a quotient of coprime polynomials in $t$ of degrees $0$ and $p^2$ over $k(x_1)$, so $[k(x_1, t) : k(x_1, a)] = p^2$. We have $[k(x_1, t, U) : k(x_1, t)] = p$, because $a \notin E^p$ (Lemma 11.46.4, part 1), and $[k(x_1, U) : k(x_1, a)] = p$, because $a$ is transcendental over $k(x_1)$. So $[F'_1 : k(x_1, U)] = p^2 \cdot p/p = p^2$, and $[E' : L''] = p^2$, because $x_2, x_3$ are algebraically independent over $F'_1$. The roots of $X^{p^2} - X - (x_1^p + x_1)U^{-p}$ are the elements $V + \gamma$ with $\gamma \in \mathbb{F}_{p^2} \subseteq k$, so $E'/L''$ is Galois with the group of part 4. The forms follow from Theorem 11.48.3, part 3: $dW = dc$, $dV = -d((x_1^p + x_1)U^{-p}) = -U^{-p}\,dx_1$, because $d(U^{-p}) = d(x_1^p) = 0$, and $d\chi = d(U^{-p-1}(W^p + W))$, with $d(U^{-p-1}) = -U^{-p-2}\,dU$ and $d(W^p + W) = dW$.

The rings. We apply Lemma 3.50.3 to $E'$ with one element $\xi_1$ and one relation $h$, with the method of the proof of Proposition 11.48.4, parts 2 and 5. The table gives the regular local ring $R_0$ of dimension $4$, which is a localization of a polynomial ring in four algebraically independent elements of positive value, the element $\xi_1$, the relation $h$ and the parameters $g$.

- $S_A$: $R_0 = k[U, V, x_2, x_3]_{(U, V, x_2, x_3)}$, $\xi_1 = W$, $h = X^p + X - c$, $g = (U, V, x_2, x_3)$.
- $S''_A$: $R_0 = k[U, s', x_2, x_3]_{(U, s', x_2, x_3)}$, $\xi_1 = V$, $h = X^{p^2} - X - s'^pU^{p^2 - p} - s'$, $g = (U, s', x_2, x_3)$.
- $S_B$: $R_0 = k[y, z, x_2, x_3]_{(y, z, x_2, x_3)}$, $\xi_1 = W$, $h = X^p + X - z - z^py^{p^2 - 1}$, $g = (y, z, x_2, x_3)$.
- $S''_B$: $R_0 = k[x_1, y, x_2, x_3]_{(x_1, y, x_2, x_3)}$, $\xi_1 = V$, $h = X^{p^2} - X - (x_1^p + x_1)y^p$, $g = (x_1, y, x_2, x_3)$.
- $S^W_B$: $R_0 = k[y, W, x_2, x_3]_{(y, W, x_2, x_3)}$, $\xi_1 = \chi$, $h = X^p + X - y^{p+1}(W^p + W)$, $g = (y, W, x_2, x_3)$.
- $S_C$: as $S_A$ with $U_1$ in place of $U$ and $U = U_1 + c_U$ in $c$.
- $S''_C$: as $S''_A$ with $U_1$ in place of $U$ and $U = U_1 + c_U$ in $h$.

In each case the residue of $\xi_1$ is $0$, $h(\xi_1) = 0$, and $h = X\cdot\varepsilon - h_0$ with $h_0 \in \mathfrak{m}_{R_0}$ and $\varepsilon = 1 + X^{p-1}$ or $\varepsilon = X^{p^2 - 1} - 1$, a unit of $P = R_0[X]_{(\mathfrak{m}_{R_0}, X)}$. So $X \in (h, g)P$, and $(h, g)$ generates the maximal ideal of $P$. One relation and four parameters give $1 + 4 = d + e$ with $d = 4$ and $e = 1$. The fraction field of $R_0[\xi_1]$ is $E'$, by the paragraph on the fields. So Lemma 3.50.3 gives a regular local ring of $E'$ along $\nu$ with the regular system of parameters $g$. In $S_B$ we have $W(1 + W^{p-1}) = z + z^py^{p^2 - 1}$, so $W \equiv z$ modulo $\mathfrak{m}^2$, and $(y, W, x_2, x_3)$ is also a regular system of parameters.

The good parameters. The values of the regular systems are $(\delta, \tau, \gamma_2, \gamma_3)$ for $S_A$ and $S''_A$, $(\nu(y), \gamma_1, \gamma_2, \gamma_3)$ for $S_B$, $S''_B$ and $S^W_B$, and $(\nu(U_1), \gamma_1, \gamma_2, \gamma_3)$ for $S_C$ and $S''_C$, since $\tau = \gamma_1$ in case C. The values $\gamma_1, \gamma_2, \gamma_3$ are linearly independent. In case A, $\gamma_1 = p\delta + \tau$, so $\delta$ and $\tau$ do not both lie in $\mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$, and the triple with $\tau$, or else the triple with $\delta$, is independent. Finally $S''_B$ contains $x_1, x_2, x_3$ and $t = V$, and its maximal ideal contains them, so $S \subseteq S''_B$. $\square$

So each case has a good ring with no claim. The ring $S''_B$ even contains the good ring $S$ of $E$, as in Lemma 11.29.5 for the generators of type T. The proof shows that the regular systems of $S''_A$ also contain $V$: from $h$ we get $V \equiv -s'$ modulo $\mathfrak{m}^2$, so $(U, V, x_2, x_3)$ is a regular system of parameters of $S''_A$.

### Pairs on the explicit good rings

The element $b_1 = x_2^pUW + x_3^pV$ is the element $a_1$ of Problem 11.49.10, part 1, now over $E'$. By Theorem 11.44.4, part 4, the existence of a pair on a good ring depends only on the field $k(x, t)$ of its parameters.

**Proposition 11.53.3 (no pair for $b_1$ on the explicit rings).** Let $b_1 = x_2^pUW + x_3^pV$.

1. On $L$, with $\theta = W$, $g_1 = x_2^pU$ and $g_0 = x_3^pV$, Theorem 11.48.3, part 2, gives
$$dg_1 \wedge (dg_0 + g_1\,dW) = x_2^p(x_3^p + x_2^pU^{p+1})\,dU \wedge dV \ne 0.$$
2. On $L''$, with $\theta = V$ and $D = p^2$, we have $b_1 = x_2^pU^2V^p + x_3^pV - x_2^pUx_1$, and the forms of Theorem 11.48.3, part 1, are $\omega_0 = -x_2^px_1\,dU - (x_2^pU + x_3^pU^{-p})\,dx_1$, $\omega_p = 2x_2^pU\,dU$, and $\omega_i = 0$ for the other $i$. They span a space of dimension $2$.
3. On $L_W$, with $\theta = \chi$, $g_1 = x_3^pU$ and $g_0 = x_2^pUW$, we have $b_1 = x_2^pUW + x_3^pU\chi$ and
$$dg_1 \wedge (dg_0 + g_1\,d\chi) = x_3^p(x_2^pU + x_3^pU^{-p})\,dU \wedge dW \ne 0.$$
4. So $b_1 \notin E'^p$, and no good ring of $E'$ whose parameters generate $L$, $L''$ or $L_W$ carries a pair for $b_1$. In particular none of the rings of Proposition 11.53.2 carries a pair for $b_1$, and no Newton step, chain step or toric step that starts on one of them reaches a pair for $b_1$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is a computation with Theorem 11.48.3 and Theorem 11.44.4, and it uses no claim.

*Proof.* Part 1. We have $dg_1 = x_2^p\,dU$ and $dg_0 = x_3^p\,dV$, because $d(x_j^p) = 0$. With $dW = V^p\,dU + U^p\,dV$ we get $dg_0 + g_1\,dW = x_2^pUV^p\,dU + (x_3^p + x_2^pU^{p+1})\,dV$, and the exterior product is as stated. The forms $dU, dV, dx_2, dx_3$ are a basis of $\Omega_L$, and $x_3^p + x_2^pU^{p+1} \ne 0$.

Part 2. We insert $W = UV^p - x_1$. So $g_0 = -x_2^pUx_1$, $g_1 = x_3^p$, $g_p = x_2^pU^2$, and $g_i = 0$ otherwise. With $\omega_i = dg_i + (i + 1)g_{i+1}\,dV$ and $dV = -U^{-p}\,dx_1$ we get $\omega_0 = -x_2^p(x_1\,dU + U\,dx_1) - x_3^pU^{-p}\,dx_1$, $\omega_1 = dg_1 = 0$, $\omega_{p-1} = p\,g_p\,dV = 0$ and $\omega_p = dg_p = 2x_2^pU\,dU$. Since $p \ge 3$, $\omega_p \ne 0$, and $\omega_0$ has the coefficient $-(x_2^pU + x_3^pU^{-p}) \ne 0$ at $dx_1$. So $\omega_0$ and $\omega_p$ are linearly independent.

Part 3. We have $V = U\chi$. So $dg_1 = x_3^p\,dU$, $dg_0 = x_2^p(W\,dU + U\,dW)$, and with the form $d\chi$ of Proposition 11.53.2, part 4, the coefficient of $dW$ in $dg_0 + g_1\,d\chi$ is $x_2^pU + x_3^pU^{-p}$. The exterior product is as stated.

Part 4. In each case $db_1 \ne 0$, so $b_1 \notin E'^p$. By Theorem 11.48.3, part 1, a pair on a good ring with the field $L$, $L''$ or $L_W$ would give forms that span a space of dimension $1$. Theorem 11.44.4, part 4, says that the condition depends only on the field, and that Newton steps, chain steps and toric steps do not change the field. $\square$

The proposition does not say that the step $E'(b_1^{1/p})/E'$ is obstructed. If the step is unobstructed, Theorem 11.44.6, (i) implies (iii), with no claim, gives a pair on some good ring, so on a good ring whose parameters generate a fourth field. Example 11.53.7 shows that this happens if $\gamma_2 - \gamma_3 \notin Q_1$. The good ring with the pair is then not reached from the rings of Proposition 11.53.2 by the processes of Sections 11.38 to 11.44, and one needs another chart. Other elements have pairs on these rings, for example $x_2 - W^p$ on $L$ and $V$ on $L''$ (Exercise 3).

### The leading vector criterion

We now leave the explicit rings and work as in Section 11.49. The surface field $F'_1$ has the rational rank $2$, so Proposition 11.49.3 does not apply: two terms of an element of $F'_1[x_2, x_3]$ can have the same value. We first prepare the coefficients.

**Lemma 11.53.4 (monomial coefficients on a surface of rational rank 2).** Let $(F, \nu) \in \mathcal{C}(2, k)$ with $\operatorname{rr}\Gamma_F = 2$. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $F/k$ whose local ring $R_0$ at the center of $\nu$ is regular, and let $(R_i, D_i)$ be the sequence of Definition 11.11.2 with $D_0 = \emptyset$. Let $h_1, \dots, h_q \in A \setminus \{0\}$. Then there is $i_0 \ge 1$ such that for each $i \ge i_0$:

1. $D_i = \{x_i, y_i\}$ is the full regular system of parameters of $R_i$, and $\nu(x_i), \nu(y_i)$ are linearly independent over $\mathbb{Q}$;
2. for each $l$, $h_l = \varepsilon u^\alpha$ for a unit $\varepsilon$ of $R_i$ and a monomial $u^\alpha$ in $D_i$, and $J_{D_i}(h_l) \subseteq h_lR_i$;
3. for each $l$ with $h_l \notin F^p$, $J_{D_i}(h_l)$ is generated by a monomial in $D_i$;
4. $R_i$ is a regular local ring of $F$ along $\nu$.

This statement is not in Lean. The statement $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim`.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 3 is Theorem 11.11.9, a result of this project. The first claim of part 2 is Lemma 11.11.5, a standard consequence of the theorem of Abhyankar [Abh56]. It uses no claim.

*Proof.* The proof of Lemma 11.49.2 uses the hypothesis that $F$ is in the Setting for $m_1 = 1$ only to get $(F, \nu) \in \mathcal{C}(2, k)$, which we assume here. So it gives parts 2, 3 and 4 for the elements $h_1, \dots, h_q$. The field $F$ is the fraction field of $A$, so $\Gamma_F$ is generated by the values of the nonzero elements of $A$. Since $\operatorname{rr}\Gamma_F = 2$, there are $g_1, g_2 \in A \setminus \{0\}$ with linearly independent values. We add them to the list. For $i \ge i_0$ each $g_j$ is a unit times a monomial in $D_i$, so $\nu(g_1), \nu(g_2)$ lie in the group generated by the values of the elements of $D_i$. If $D_i$ had one element, these values would be proportional. So $D_i$ has two elements, and its values span a space of dimension $2$, so they are linearly independent. $\square$

In the rest of this subsection let $(E, \nu)$ be in the Setting with $m \ge 2$, let $F \subseteq E$ be a subfield with $(F, \nu) \in \mathcal{C}(2, k)$ and $\operatorname{rr}\Gamma_F = 2$, and let $A \subseteq \mathcal{O}_\nu$ be an affine model of $F/k$ whose local ring at the center of $\nu$ is regular. Let $z = (z_1, \dots, z_{m-1})$ be elements of $E$ with $\nu(z_j) > 0$ and $E = F(z)$, and assume that $\mathbb{Q}\Gamma_F + \sum_j\mathbb{Q}\nu(z_j)$ has the dimension $m$. Put
$$\ell_z = \Big\{n \in \mathbb{Q}^{m-1} : \sum_jn_j\nu(z_j) \in \mathbb{Q}\Gamma_F\Big\}.$$
For $E'$ we take $F = F'_1$, $z = (x_2, x_3)$ and $m = 3$. Then $\ell_z = \ell$ is the tie line of Lemma 11.53.1, and $A = k[U, V, W]$ in cases A and C, and $A = k[y, z, W]$ in case B, is an affine model with a regular local ring at the center, because $\partial G/\partial w = 1$.

*The preparation.* Let $b \in E \setminus E^p$. A *preparation* of $b$ is an element $f = \sum_ef_ez^e \in A[z]$ with $f \notin E^p$ and $E^p(f) = E^p(b)$, together with an index $i \ge i_0$ of Lemma 11.53.4 for the nonzero coefficients $f_e$. Preparations exist: write $b = P/Q$ with $P, Q \in A[z]$, put $f = PQ^{p-1} = bQ^p$, and take $i$ large. Given a preparation, put $R_F = R_i$, $u = (u_1, u_2) = (x_i, y_i)$, $D_F = \{u_1, u_2\}$, $D = \{u_1, u_2, z_1, \dots, z_{m-1}\}$, $Y = (u, z)$ and $R_0 = R_F[z]_{(\mathfrak{m}_{R_F}, z)}$. Let $w(c) = \sum_jc_j\nu(Y_j)$ for $c \in \mathbb{Z}^{m+1}$. Define $N^+$, the monomials $u^{\kappa_e}$ that generate the coefficient ideals $I_e(f_e)$, and the vectors $w_e \in R_F^{m+1}$ with $v_e = u^{\kappa_e}w_e$ as in Proposition 11.49.3 and its proof. Put $c_e = (\kappa_e, e) \in \mathbb{N}^{m+1}$ and $V(e) = w(c_e)$, let $T \subseteq N^+$ be the set of the $e$ with the least value $V(e)$, and fix $e^* \in T$. Let $\mathbb{Z}r_0$ be the kernel of $w$, let $\zeta = Y^{r_0}$, and let $c_\zeta \in k^\times$ be its residue. The *leading vector* of the preparation is
$$\Lambda(f) = \sum_{e \in T}c_\zeta^{n_e}\,\bar w_e \in k^{m+1}, \qquad \text{where } c_e - c_{e^*} = n_er_0,$$
and $\bar w_e$ is the residue of $w_e$. Another choice of $e^*$ multiplies $\Lambda(f)$ by a power of $c_\zeta$, so the condition $\Lambda(f) \ne 0$ does not depend on it.

**Theorem 11.53.5 (the leading vector criterion).** In this notation let $b \in E \setminus E^p$, and fix a preparation $f$ of $b$.

1. The elements $z$ are algebraically independent over $F$, and $\ell_z$ is a line. $R_0$ is a regular local ring of $E$ along $\nu$ with the regular system of parameters $Y$, and $D = Y$ is in case (a) of Lemma 11.49.1. Write $r_0 = (r_u, r_z)$ with $r_z \in \mathbb{Z}^{m-1}$. Then $r_z \ne 0$ and $r_z \in \ell_z$. For $e, e' \in N^+$ we have $V(e) = V(e')$ if and only if $c_e - c_{e'} \in \mathbb{Z}r_0$, and then $e - e' \in \mathbb{Z}r_z$. So the integers $n_e$ exist.
2. If $\Lambda(f) \ne 0$, there is a good ring $R' \supseteq R_0$ of $E$ with parameters $(x'; t')$, as in Lemma 11.49.1, case (a), such that $J_{D'}(f) = u^{\kappa_{e^*}}z^{e^*}R'$ for $D' = \{x'_1, \dots, x'_m\}$. Then the step $E(b^{1/p})/E$ is unobstructed, and $E(b^{1/p})$ has a good ring that contains $R'$.
3. If $T = \{e^*\}$, then $\Lambda(f) = \bar w_{e^*} \ne 0$. This holds if no two distinct elements of $N^+$ differ by a vector of $\ell_z$.
4. Write $f_e = \varepsilon_eu^{\alpha_e}$ as in Lemma 11.53.4, part 2. Assume that $\kappa_e = \alpha_e$ for each $e \in T$. This holds for each $e$ with $e \notin p\mathbb{N}^{m-1}$ or $\alpha_e \notin p\mathbb{N}^2$. Then $\bar w_e = \bar\varepsilon_ec_e$, with $c_e$ read in $k^{m+1}$, and
$$\Lambda(f) = P(c_\zeta)\,c_{e^*} + c_\zeta P'(c_\zeta)\,r_0, \qquad P(X) = \sum_{e \in T}\bar\varepsilon_eX^{n_e} \in k[X, X^{-1}],$$
with $c_{e^*}$ and $r_0$ read in $k^{m+1}$ and $P'$ the formal derivative.
5. In part 4, let $c_{e^*}$ and $r_0$ be linearly independent modulo $p$. Then $\Lambda(f) = 0$ if and only if $c_\zeta$ is a root of $P$ of multiplicity at least $2$. So a simple cancellation $P(c_\zeta) = 0$ with $P'(c_\zeta) \ne 0$ does no harm. Otherwise $c_{e^*} \equiv lr_0$ modulo $p$ for some $l \in \{0, \dots, p - 1\}$, and $\Lambda(f) = 0$ if and only if $(X^lP)'(c_\zeta) = 0$.

This statement is not in Lean. Good rings are `Singularity.IsGoodRing`, the log Jacobian ideal is `Singularity.derivationIdeal`, and unobstructed steps are `Singularity.T7UnobstructedStep.IsUnobstructedStep`.

Status: result of this project, not in a journal. No outside referee has read this proof. The inputs are Lemma 11.53.4, so Theorem 11.11.9 and Lemma 11.11.5 with [Abh56], Lemma 11.49.1, so Lemma 3.50.2 with [Ful93, Section 2.6] and Lemma 3.50.3, and Theorem 11.35.3, so Theorem 4.4.16 from [Tem13], Lemma 11.35.2 and Theorem 11.29.6. It uses no claim.

*Proof.* Part 1. The field $E$ has the transcendence degree $m + 1$ and $F$ has the transcendence degree $2$, so the $m - 1$ elements $z$ are algebraically independent over $F$. Let $Q = \mathbb{Q}\Gamma_F + \sum_j\mathbb{Q}\nu(z_j)$. The map $\mathbb{Q}^{m-1} \to Q/\mathbb{Q}\Gamma_F$ with $n \mapsto \sum_jn_j\nu(z_j)$ is onto a space of dimension $m - 2$, so its kernel $\ell_z$ has the dimension $1$. As in the proof of Proposition 11.49.3, part 1, $R_0$ is a regular local ring of $E$ along $\nu$ with the regular system of parameters $Y$. By Lemma 11.53.4, part 1, $\nu(u_1), \nu(u_2)$ span $\mathbb{Q}\Gamma_F$, so the values of $Y$ span $Q$, a space of dimension $m$, and $D = Y$ has $m + 1$ elements. This is case (a) of Lemma 11.49.1, and the kernel of $w$ is $\mathbb{Z}r_0$ for a primitive vector $r_0$ (Lemma 3.50.2). If $r_z = 0$, then $w(r_0) = r_{u,1}\nu(u_1) + r_{u,2}\nu(u_2) = 0$ forces $r_u = 0$, which is false. From $w(r_0) = 0$ we get $\sum_jr_{z,j}\nu(z_j) = -r_u \cdot \nu(u) \in \mathbb{Q}\Gamma_F$, so $r_z \in \ell_z$. Finally $V(e) = V(e')$ means $w(c_e - c_{e'}) = 0$, and the last coordinates of $c_e - c_{e'}$ are $e - e'$.

Part 2. As in the proof of Proposition 11.49.3, $\varphi_D(f) = \sum_{e \in N^+}Y^{c_e}w_e$, and the components of $w_e$ generate $R_F$. Let $S_1 = \{c_e - c_{e^*} : e \in N^+ \setminus T\}$. The values on $S_1$ are positive. Lemma 11.49.1, case (a), applied to $R_0$, $Y$ and $S_1$, gives a good ring $R' \supseteq R_0$ with parameters $(x'; \zeta - c_\zeta)$ such that $Y^c \in \mathfrak{m}_{R'}$ for each $c \in S_1$. The element $\zeta$ is a unit of $R'$ with the residue $c_\zeta$. For $e \in T$ we have $Y^{c_e} = Y^{c_{e^*}}\zeta^{n_e}$. So
$$\varphi_D(f) = Y^{c_{e^*}}\Big(\sum_{e \in T}\zeta^{n_e}w_e + \sum_{e \in N^+ \setminus T}Y^{c_e - c_{e^*}}w_e\Big),$$
and the vector in the bracket lies in $R'^{m+1}$ and has the residue $\Lambda(f)$. If $\Lambda(f)$ has a nonzero component, the same component of the bracket is a unit of $R'$. So $J_D(f)R' = Y^{c_{e^*}}R' = u^{\kappa_{e^*}}z^{e^*}R'$, and Lemma 11.49.1, part 2, gives $J_{D'}(f) = J_D(f)R'$. The rest is the proof of Proposition 11.49.3, part 4: $((x', t'), D')$ is a spread system, $f \in R'$ and $f \notin E^p$, and Theorem 11.35.3 gives a good ring of $E(f^{1/p}) = E(b^{1/p})$ that contains $R'$ and shows that the step is unobstructed.

Part 3. If $T = \{e^*\}$, then $\Lambda(f) = \bar w_{e^*}$, and some component of $w_{e^*}$ is a unit, so its residue is not $0$. If $e \ne e'$ lie in $T$, part 1 gives $e - e' \in \mathbb{Z}r_z \subseteq \ell_z$.

Part 4. Let $e \in T$ with $\kappa_e = \alpha_e$. For $u_j \in D_F$ we have $u_j\partial_jf_e = u^{\alpha_e}(\alpha_{e,j}\varepsilon_e + u_j\partial_j\varepsilon_e)$, and $e_jf_e = u^{\alpha_e}e_j\varepsilon_e$. So $w_e = (\alpha_{e,1}\varepsilon_e + u_1\partial_1\varepsilon_e, \alpha_{e,2}\varepsilon_e + u_2\partial_2\varepsilon_e, e_1\varepsilon_e, \dots, e_{m-1}\varepsilon_e)$, and its residue is $\bar\varepsilon_ec_e$. If $e \notin p\mathbb{N}^{m-1}$, then $I_e = J_{D_F}(f_e) + f_eR_F = f_eR_F = u^{\alpha_e}R_F$ by Lemma 11.53.4, part 2, so $\kappa_e = \alpha_e$. If $\alpha_e \notin p\mathbb{N}^2$, some $\alpha_{e,j}\varepsilon_e + u_j\partial_j\varepsilon_e$ is a unit, so $J_{D_F}(f_e) = u^{\alpha_e}R_F$, and again $\kappa_e = \alpha_e$. Now $c_e = c_{e^*} + n_er_0$ gives
$$\Lambda(f) = \sum_{e \in T}c_\zeta^{n_e}\bar\varepsilon_e(c_{e^*} + n_er_0) = P(c_\zeta)\,c_{e^*} + c_\zeta P'(c_\zeta)\,r_0.$$

Part 5. The vector $r_0$ is primitive, so it is not $0$ modulo $p$. If $c_{e^*}$ and $r_0$ are independent modulo $p$, then $\Lambda(f) = 0$ if and only if $P(c_\zeta) = 0$ and $c_\zeta P'(c_\zeta) = 0$. Since $c_\zeta \ne 0$, this means that $c_\zeta$ is a root of multiplicity at least $2$. Otherwise $c_{e^*} \equiv lr_0$, and $\Lambda(f) = (lP(c_\zeta) + c_\zeta P'(c_\zeta))r_0 = c_\zeta^{1-l}(X^lP)'(c_\zeta)\,r_0$. $\square$

The theorem replaces the absence of ties in Proposition 11.49.3 by a condition on the leading vector. In Section 11.49 the values of the monomials $z^e$ are independent of $\Gamma_F$, and no two terms can tie. Here they tie along one line, and the terms of least value give the polynomial $P$ along the monomial $\zeta$ of value $0$. A cancellation in $P$ at $c_\zeta$ is harmless if it is simple. Only a multiple root, or in the dependent case a root of $(X^lP)'$, makes $\Lambda(f)$ vanish.

### Steps with no ties

**Corollary 11.53.6 (generators with no ties).** In the notation of Theorem 11.53.5 let $b \in E \setminus E^p$ be a finite sum $b = \sum_{e \in N}g_ez^e$ with $g_e \in F \setminus \{0\}$ and $N \subseteq \mathbb{Z}^{m-1}$, such that no two distinct elements of $N$ differ by a vector of $\ell_z$.

1. The step $E(b^{1/p})/E$ is unobstructed, $E(b^{1/p})$ has a good ring, and some good ring of $E$ has parameters $(x, t)$ with $E \cdot db \cap \Omega_{k(x, t)} \ne 0$.
2. This holds for each $b = gz^e \notin E^p$ with $g \in F$ and $e \in \mathbb{Z}^{m-1}$, in particular for each $b \in F \setminus F^p$.
3. For $E'$, with $F = F'_1$ and $z = (x_2, x_3)$, it holds for each $b \in F'_1[x_2^{\pm 1}, x_3^{\pm 1}] \setminus E'^p$ whose support has no two points that differ by a multiple of $n_0$. In particular each step over $E'$ with one of the generators $x_1$, $t$, $x_2$, $x_3$, $U$, $W$ or $gx_2^{e_2}x_3^{e_3}$ with $g \in F'_1$ is unobstructed, if the generator is not in $E'^p$. The first six are not in $E'^p$.

This statement is not in Lean. Unobstructed steps are `Singularity.T7UnobstructedStep.IsUnobstructedStep`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.53.5 and Theorem 11.44.6, (i) implies (iv). It uses no claim.

*Proof.* Part 1. Choose $Q \in A \setminus \{0\}$ with $Qg_e \in A$ for each $e$, and $n \in \mathbb{N}^{m-1}$ with $N + pn \subseteq \mathbb{N}^{m-1}$. Put $f = Q^pz^{pn}b = \sum_{e \in N}(Q^pg_e)z^{e + pn}$. Then $f \in A[z]$, $f \notin E^p$ and $E^p(f) = E^p(b)$. Take a preparation with this $f$. The set $N^+$ lies in $N + pn$, whose differences are the differences of $N$. So no two elements of $N^+$ differ by a vector of $\ell_z$, and Theorem 11.53.5, parts 3 and 2, gives the first two claims. Theorem 11.44.6, (i) implies (iv), with no claim, gives the third. Part 2 is part 1 with $N = \{e\}$. If $b \in F \setminus F^p$, then $b \notin E^p$: the elements $z$ are algebraically independent over $F$ (Theorem 11.53.5, part 1), so $E^p = F^p(z^p)$, and an element of $F^p(z^p)$ that lies in $F$ is a constant in $z^p$, so it lies in $F^p$.

Part 3. For $E'$ we have $\ell_z = \mathbb{Q}n_0$ (Lemma 11.53.1, part 3), and $E'$, $F'_1$, $z$ satisfy the hypotheses by Lemma 11.53.1, parts 2 and 3. The listed generators have one term. It remains to see that the first six are not in $E'^p$. The field $E'$ is finitely generated over the perfect field $k$, so an element $g$ of $E'$ lies in $E'^p$ if and only if $dg = 0$ in $\Omega_{E'}$ ([Mat, Section 26]). By Proposition 11.53.2, part 4, $E' = L(W)$ with $W$ separable over $L$, so $dU, dV, dx_2, dx_3$ are a basis of $\Omega_{E'}$. In this basis $dW = V^p\,dU + U^p\,dV$, $dx_1 = d(UV^p - W) = -U^p\,dV$ and $dt = dV$. None of the six forms $dx_1, dt, dx_2, dx_3, dU, dW$ is $0$. $\square$

The elements in part 3 do not exhaust what the corollary gives. Each element of $F'_1[x_2^{\pm p}, x_3^{\pm p}] \setminus E'^p$ with two terms whose exponents do not differ by a multiple of $n_0$ is covered. For $b \in E' \setminus F'_1[x_2^{\pm 1}, x_3^{\pm 1}]$ the denominator $Q$ of the preparation has several terms in $z$, and the support of $f = bQ^p$ has many differences, so the corollary does not apply directly.

### Examples

**Example 11.53.7 (the element $b_1$).** Let $b_1 = x_2^pUW + x_3^pV$. Its support is $\{(p, 0), (0, p)\}$, with the difference $p(1, -1)$.

1. If $\gamma_2 - \gamma_3 \notin Q_1$, then $(1, -1) \notin \ell$, and Corollary 11.53.6 shows, with no claim, that the step $E'(b_1^{1/p})/E'$ is unobstructed, that $E'(b_1^{1/p})$ has a good ring, and that some good ring of $E'$ carries a pair for $b_1$. By Proposition 11.53.3, its parameters generate none of the fields $L$, $L''$, $L_W$.
2. Let $\tau \notin \mathbb{Q}\gamma_1$. By Lemma 11.53.1, part 3, $(1, -1) \in \ell$ if and only if $c_2 + c_3 = 0$. For example, if $\gamma_2 < \gamma_1$ and $\tau = \gamma_1/p + \gamma_2/p^2$, then $\tau$ lies in case A, $c_2 + c_3 = 1/p^2 \ne 0$, and the step for $b_1$ is unobstructed.
3. If $\gamma_2 - \gamma_3 \in Q_1$, the two terms can tie. Then $r_z = \pm(1, -1)$ and $n = \pm p$, or $r_z = \pm p(1, -1)$ and $n = \pm 1$, where $n$ is the integer with $c_{e_1} - c_{e_2} = nr_0$. Both exponents lie in $p\mathbb{N}^2$, so the parts of $\bar w_e$ in the directions $z$ are $0$, and $\Lambda(f) = c_\zeta^{n}\bar w_{e_1} + \bar w_{e_2}$ for the two exponents $e_1, e_2$ and the choice $e^* = e_2$. If this vector is $0$ for each preparation, Theorem 11.53.5 gives nothing. We do not decide this case. If part 4 of the theorem applies and $n = \pm p$, then $P$ is a $p$-th power up to a power of $X$, so each root of $P$ is a multiple root, and $\Lambda(f) = 0$ exactly when $P(c_\zeta) = 0$.

This statement is not in Lean.

*Verification.* Part 1 is Corollary 11.53.6 and Proposition 11.53.3. Part 2 is Lemma 11.53.1, part 3. In the example $c_1 = 1/p$, $c_2 = 1/p^2$ and $c_3 = 0$, and $\tau < \gamma_1/p + \gamma_1/p^2 < \gamma_1$ because $p \ge 3$. Part 3. Here $\ell = \mathbb{Q}(1, -1)$. If the two terms tie, Theorem 11.53.5, part 1, gives $e_1 - e_2 = p(1, -1) = n\,r_z$ with $r_z$ a nonzero integer vector of $\ell$, so $r_z = j(1, -1)$ with $nj = p$. For $e \in p\mathbb{N}^2$ the last coordinates of $w_e$ are $e_j\varepsilon_e = 0$ in $k$. With $e^* = e_2$ we have $c_{e_1} - c_{e^*} = nr_0$, so $n_{e_1} = n$ and $n_{e_2} = 0$, which gives the formula for $\Lambda(f)$. If $n = \pm p$ and part 4 applies, $P(X) = \bar\varepsilon_1X^{\pm p} + \bar\varepsilon_2$, and $X^pP$ or $P$ is a polynomial in $X^p$, so $P' = 0$ up to the factor, and $\Lambda(f) = P(c_\zeta)c_{e^*}$, with $c_{e^*} \not\equiv 0$ modulo $p$ because $\bar w_{e^*} = \bar\varepsilon_{e^*}c_{e^*}$ is not $0$. $\square$

**Example 11.53.8 (a multiple root that does no harm).** The condition $\Lambda(f) \ne 0$ is sufficient, not necessary. In the notation of Theorem 11.53.5, let $R'$ be a chart of Lemma 11.49.1, case (a), on $R_0$, with parameters $(x'; t')$ and $t' = \zeta - c_\zeta$. Let $n \ge 2$, let $c \in \mathbb{N}^{m+1}$ with $c + jr_0 \in \mathbb{N}^{m+1}$ for $0 \le j \le n$, and put
$$f = Y^c(\zeta - c_\zeta)^n = \sum_{j=0}^n\binom{n}{j}(-c_\zeta)^{n-j}\,Y^{c + jr_0} \in R_F[z].$$
Assume that $f \notin E^p$. By Lemma 11.49.1, part 1, $Y^c = x'^b\zeta^{c_0}$ with $b \in \mathbb{N}^m$ and $c_0 \in \mathbb{Z}$, so $f = x'^b\zeta^{c_0}t'^n$. All terms of $f$ tie along $r_0$. Each coefficient of $f$ in $z$ is a constant times a monomial in $u$. The definition of $\Lambda(f)$ and Theorem 11.53.5, parts 2 to 5, use only that the coefficients lie in $R_F$ and are a unit times a monomial in $D_F$, so we read $\Lambda(f)$ in this sense. Then $\Lambda(f) = 0$, because $c_\zeta$ is a root of multiplicity $n \ge 2$ of $(X - c_\zeta)^n$. But $J_{D'}(f)$ is principal:

1. If $p \nmid n$, then $J_{D'}(f) = x'^bt'^{n-1}R'$.
2. If $p \mid n$, then $J_{D'}(f) = x'^bt'^nR'$ if $(b, c_0) \not\equiv 0$ modulo $p$. If $(b, c_0) \equiv 0$ modulo $p$, then $f \in E^p$, which is excluded.

This statement is not in Lean.

*Verification.* The leading vector. A term of $f$ whose exponent $c + jr_0$ lies in $p\mathbb{N}^{m+1}$ has a coefficient in $F^p$ and an exponent in $p\mathbb{N}^{m-1}$, so it is not in $N^+$. For the other terms $\kappa_e = \alpha_e$ by Theorem 11.53.5, part 4, and $\bar w_e = \bar\varepsilon_ec_e$. A term with $c_e \in p\mathbb{Z}^{m+1}$ would add $\bar\varepsilon_ec_e = 0$, so we can add these terms back. With $\varepsilon_j = \binom{n}{j}(-c_\zeta)^{n-j}$, $P_0 = \sum_j\varepsilon_jX^j = (X - c_\zeta)^n$ and $e^*$ the term with the index $j^*$, the computation of part 4 gives $\Lambda(f) = c_\zeta^{-j^*}\big(P_0(c_\zeta)\,c + c_\zeta P_0'(c_\zeta)\,r_0\big) = 0$, since $P_0(c_\zeta) = P_0'(c_\zeta) = 0$. The ideal. The log vector for $D' = \{x'_1, \dots, x'_m\}$ is $(b_1f, \dots, b_mf, \partial_{t'}f)$, and $\partial_{t'}f = x'^b(c_0\zeta^{c_0 - 1}t'^n + n\zeta^{c_0}t'^{n-1})$, because $d\zeta = dt'$. If $p \nmid n$, the last component is $x'^bt'^{n-1}$ times the unit $n\zeta^{c_0} + c_0\zeta^{c_0 - 1}t'$, and the other components lie in $x'^bt'^nR'$. If $p \mid n$, all components are $x'^bt'^n$ times $b_j\zeta^{c_0}$ and $c_0\zeta^{c_0 - 1}$, and one of these is a unit if $(b, c_0) \not\equiv 0$. If $b, c_0$ and $n$ are all divisible by $p$, then $f$ is a $p$-th power. $\square$

So a vanishing leading vector says only that the first chart does not see the ideal at the first order. In the example the same chart is enough.

### Where the method stands

**Remark 11.53.9 (what the method gives over $E'$).**

1. The field $E'$ has good rings with no claim (Proposition 11.53.2). It is wild, it has a $p$-divisible value group, and each step over it is in case D (Lemma 11.53.1, part 4). So an obstructed step over $E'$ with $d = 4$ would be an instance of Problem 11.29.17 with no claim on the good ring of the base. This improves Problem 11.51.13, part 1, where the good ring of $E'$ needed the claim of Lemma 11.42.11.
2. The field $E'$ is close to the form of Theorem 11.49.4, but not of it. Its surface field $F'_1$ has the rational rank $2$, so ties occur along the tie line. Theorem 11.53.5 handles the ties whose leading vector is not $0$, and Corollary 11.53.6 gives many steps with no ties. All these results use no claim.
3. The explicit rings do not carry a pair for $b_1$ (Proposition 11.53.3). So for $b_1$ the toric processes of Sections 11.38 to 11.44, which start at a pair and do not change the field of the parameters, cannot start on these rings. If a pair for $b_1$ exists, it is on a good ring with another field of parameters. Corollary 11.44.3 starts at a pair, so it does not apply where no pair is known. Given the claim of Lemma 11.42.11, Problem 11.51.13, part 1, is the same as Problem 11.44.10, part 1, for the steps over $E'$ (Theorem 11.44.6). Corollary 11.44.7 does not apply, because $E'$ is not rational (Theorem 11.46.5).
4. The open case is a persistent cancellation. Let $\Lambda(f) = 0$ for each preparation of $b$. On the chart $R'$ the bracket of the proof of Theorem 11.53.5, part 2, then has all components in $\mathfrak{m}_{R'}$. To go on, one would expand in $t' = \zeta - c_\zeta$ and look at the next order, as in the toric processes of Sections 11.42 and 11.44. But here the coefficients lie in $F'_1$ and are not constants, the chart changes the field of the parameters, and we know no measure that must decrease. We do not claim that such a process stops.
5. The results are about the method. Theorem 7.14.1, part 1, gives local uniformization and the property M for the wild fields of the Setting, as a result of this project. The surface field $F'_1$ is an Abhyankar place, so [KK05] applies to it. The field $E'$ has the rational rank $3$, the transcendence degree $4$ and the residue field $k$, so it is not an Abhyankar place, and [KK05] does not apply to it.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1, 2 and 3 restate Proposition 11.53.2, Lemma 11.53.1, Theorem 11.53.5, Corollary 11.53.6 and Proposition 11.53.3, with no claim. The equivalence in part 3 uses Lemma 11.42.11 through Theorem 11.44.6, which holds with no claim by Corollary 11.57.4. It uses no claim.

### The open problem

**Problem 11.53.10 (persistent cancellation along the tie line).** Let $E'$, $F'_1$ and $n_0$ be as in Lemma 11.53.1.

1. Is each step over $E'$ unobstructed? This is Problem 11.51.13, part 1.
2. Let $b \in E' \setminus E'^p$. Is there an affine model $A$ of $F'_1$ with a regular local ring at the center and a preparation $f$ of $b$ with $\Lambda(f) \ne 0$? Or is there an element $b$ for which the leading vector is $0$ for each preparation?
3. Let $\gamma_2 - \gamma_3 \in Q_1$. Is the step $E'(b_1^{1/p})/E'$ with $b_1 = x_2^pUW + x_3^pV$ unobstructed?

Status: open. This statement is not in Lean. The obstructed step is the Prop `Singularity.PropertyMObstructedStep`, which Lean proves (`Singularity.T7OpenProblems.propertyMObstructedStep_holds`). A positive answer to part 2 for each $b$ gives a positive answer to part 1 with no claim (Theorem 11.53.5, part 2). An element $b$ with $\Lambda = 0$ for each preparation is not yet an obstructed step (Example 11.53.8). A step over $E'$ that is obstructed and has $d = 4$ would be an instance of Problem 11.29.17 with no claim on the good ring (Remark 11.53.9, part 1). Problem 11.44.10, part 1, stays open. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17). Part 3 has a positive answer, with no claim: the step for $b_1$ is unobstructed for all values (Corollary 11.54.5, part 3). Parts 1 and 2 stay open. Section 11.54 gives a second leading vector over Abhyankar subfields of codimension one (Theorem 11.54.3), and Problem 11.54.9 states what stays open. Section 11.56 shows with no claim that each step over $E'$ whose generator lies in $F'_1(\Phi)$, for a binary form $\Phi$ of degree $2$ or $3$ prime to $p$ as in Theorem 11.56.4, is unobstructed for all values, in particular the step for $b_3 = U + (x_2^3 + x_3^3)^pV$ (Theorem 11.56.4). Parts 1 and 2 stay open, and Problem 11.56.6 states what stays open. Section 11.58 shows with no claim that each step over $E'$ whose generator lies in $F'_1(\Phi)$, for a Laurent polynomial $\Phi$ with constant coefficients whose support lies on a line $s_0 + \mathbb{Z}v$ with $\det(s_0, v)$ nonzero and prime to $p$, is unobstructed for all values, in particular for each nonzero binary form $\Phi$ of degree prime to $p$ (Theorem 11.58.7 and Corollary 11.58.8). Parts 1 and 2 still stay open, and Problem 11.58.11 states what stays open.

### Exercises

1. Show that $(UV^p - x_1)^p + (UV^p - x_1) - U^pV - UV^p = U^p(V^{p^2} - V) - (x_1^p + x_1)$ in characteristic $p$, and deduce $W^p + W = c$. In case B, show that $c = z + z^py^{p^2 - 1}$ and $\chi^p + \chi = y^{p+1}(W^p + W)$.
2. In case A, show that $\delta$ and $\tau$ do not both lie in $\mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$. Deduce that $S_A$ has good parameters for each $\tau$. In case B, show that $\nu(W) = \gamma_1$.
3. Show that $b = x_2 - W^p$ satisfies $b = x_2 + W - c$, and that $S_A$ and $S_C$ carry a pair for $b$ (Theorem 11.48.3, part 2). Show that $S''_A$ carries a pair for $b = V$ (Theorem 11.48.3, part 1). Show that $V + x_1U^{-p}$ lies in $E'^p$.
4. Let $\tau = c_1\gamma_1 + c_2\gamma_2 + c_3\gamma_3 \notin \mathbb{Q}\gamma_1$. Show that $\ell = \mathbb{Q}(c_2, c_3)$, and that the support $\{(p, 0), (0, p)\}$ of $b_1$ has a difference in $\ell$ if and only if $c_2 + c_3 = 0$.
5. Let $P(X) = \sum_j\varepsilon_jX^{n_j} \in k[X, X^{-1}]$, $c \in k^\times$, and let $c^*, r_0 \in \mathbb{F}_p^{m+1}$. Show that $\sum_j\varepsilon_jc^{n_j}(c^* + n_jr_0) = P(c)c^* + cP'(c)r_0$. Deduce part 5 of Theorem 11.53.5, and give an example of a polynomial $P$ with two terms and $\Lambda = 0$ in the case where $c^*$ and $r_0$ are independent.

### What this section does not prove

- It does not answer Problem 11.51.13, part 1. It gives unobstructed steps over $E'$ for the generators with no ties and for the generators with a nonzero leading vector, and it leaves the generators whose leading vector is $0$ for each preparation (Problem 11.53.10).
- It does not find an obstructed step, and it does not solve Problem 11.29.17 or Problem 11.44.10, part 1. It does not show that a vanishing leading vector gives an obstructed step (Example 11.53.8).
- It does not show that a toric Newton process along the tie line stops, and it does not use Corollary 11.44.3 for the steps over $E'$.
- It gives no new case of local uniformization, of the property M or of Target T7. Theorem 7.14.1, part 1, gives them for the wild fields of the Setting, as a result of this project that no outside expert has read.
- It does not prove Theorem 11.11.9, Lemma 11.49.1, Theorem 11.35.3, Theorem 11.46.5 or Theorem 11.51.5, which it uses, or Theorem 4.4.16 from [Tem13].

### Status

- Lemmas 11.53.1 and 11.53.4, Propositions 11.53.2 and 11.53.3, Theorem 11.53.5, Corollary 11.53.6 and Examples 11.53.7 and 11.53.8 are results of this project and use no claim. They rest on Theorem 11.51.5, which has the cited input [Kuh10c, Theorem 1.6, Part A], on Theorem 11.11.9, a result of this project, and on Theorem 11.35.3, which uses Theorem 4.4.16 from [Tem13]. Remark 11.53.9, part 3, uses Lemma 11.42.11 for one equivalence, which holds with no claim by Corollary 11.57.4. Result of this project, not in a journal. No outside referee has read this proof.
- Problem 11.51.13, part 1, stays open, with the partial answers above. Problem 11.53.10 is open. Problem 11.44.10 stays open in general. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17).
- Novelty. The explicit good rings of $E'$ with no claim, the tie line of a surface field of rational rank $2$, the leading vector and its description by multiple roots, and the unobstructed steps over $E'$ with no claim are new in this handbook. They are about the method.
- The relations of Exercise 1 and of the three cases, the Jacobian condition of Lemma 3.50.3 for the seven rings of Proposition 11.53.2, the forms $dW$, $dV$ and $d\chi$, the values in the three cases on random data, the tie line of Lemma 11.53.1, part 3, the forms and exterior products of Proposition 11.53.3 and the pairs of Exercise 3, the leading vector on random toric charts with the formula of Theorem 11.53.5, part 4, the dichotomy of part 5 on random polynomials, and the ideals of Example 11.53.8, were checked by a computer with sympy, for $p = 3, 5, 7$, 8221 assertions in all, with no failure. The script is `free-rank-zero_check.py`. These checks are part of this project. They are not an outside referee.
- A second script, `free-rank-zero-referee_check.py`, was written by a referee of this project without the first script. It checks the relations of the field $E'$ and of the case B chart, the decomposition $h = X\varepsilon - h_0$ with $h_0$ in the maximal ideal, the unit $X$-derivative and $h(\xi_1) = 0$ for the seven rings of Proposition 11.53.2, the forms $dW$, $dV$ and $d\chi$ by implicit differentiation, the forms of $b_1$ over $L$, $L''$ and $L_W$ with the rank of their span (Theorem 11.48.1, part 2), the exterior products of Proposition 11.53.3 and the pairs of Exercise 3, and, on random toric data, the residues $\bar w_e = \bar\varepsilon_ec_e$, the formula of Theorem 11.53.5, part 4, the dichotomy of part 5, the vanishing leading vector of Example 11.53.8 and the two terms of Example 11.53.7, part 3, for $p = 3, 5, 7$, 8783 assertions in all, with no failure. It is not an outside referee.
- Nothing in this section is in Lean. Good rings are `Singularity.IsGoodRing`, types M and T and unobstructed steps are `Singularity.T7UnobstructedStep.IsTypeM`, `Singularity.T7UnobstructedStep.IsTypeT` and `Singularity.T7UnobstructedStep.IsUnobstructedStep`, the log Jacobian ideal is `Singularity.derivationIdeal`, and the obstructed step is the Prop `Singularity.PropertyMObstructedStep`, which Lean proves (`Singularity.T7OpenProblems.propertyMObstructedStep_holds`).

### Notes and references

- [Kuh10c] F.-V. Kuhlmann, Value groups, residue fields and bad places of rational function fields, Trans. Amer. Math. Soc. 356 (2004), arXiv 1003.5685. Used: Theorem 1.6, Part A, through Theorem 11.51.5, for the field $E$.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: the quadratic sequence along a valuation, through Lemma 11.11.5, in Lemma 11.53.4.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 4.4.16, through Theorem 11.35.3, in Theorem 11.53.5.
- [Ful93] W. Fulton, Introduction to Toric Varieties, Princeton University Press, 1993. Used: Section 2.6, through Lemma 3.50.2, in the chart of Lemma 11.49.1 that Theorem 11.53.5 uses.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26, differentials in characteristic $p$, in Propositions 11.53.2 and 11.53.3.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Mentioned: $F'_1$ is an Abhyankar place, and $E'$ is not.
- The leading vector is the toric form of the initial form of a log vector along a monomial of value $0$. The device of this section is to read a tie between terms as a polynomial in the residue of this monomial, and to see that only a multiple root of this polynomial can make the leading vector vanish.
