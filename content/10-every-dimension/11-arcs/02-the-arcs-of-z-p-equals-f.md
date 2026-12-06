---
title: "The arcs of z^p = f"
nodes: []
sources: [IR15]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The arcs of z^p = f

This section proves the integral arc dictionary for the hypersurfaces $z^p = f$ over a perfect field of characteristic $p$, part (a) of target G11.3 in the hypersurface form (Theorem 11.2.6). An arc of $\{z^p = f\}$ is the same as an arc $x(t)$ of $\mathbb{A}^n$ with $\frac{d}{dt} f(x(t)) = 0$, and the lift to $z$ is unique. The proof is complete and elementary, and the statement and its proof are in Lean (Release 0.10.31 of tamnd/singularity-lean). From the dictionary we get the jet fibres at a point (Proposition 11.2.7, part (b) of G11.3 for hypersurfaces) and, with a theorem of Ishii and Reguera, a formula for the Mather-Jacobian minimal log discrepancy (Corollary 11.2.8). Remark 11.2.13 has [U] claims: the form of G11.3(a) for a general purely inseparable cover of degree $p$, and part (c) of G11.3. All other statements are proved here or cited.

### Setting

In this section $p$ is a prime and $k$ is a perfect field of characteristic $p$. Let $n \ge 1$ and let $f \in k[x_1, \dots, x_n]$ be a polynomial that is not a $p$-th power in $k[x_1, \dots, x_n]$. Put
$$X = V(z^p - f) \subseteq \mathbb{A}^{n + 1}_k,$$
with coordinates $x_1, \dots, x_n, z$. For a field $K$ we write $g' = \frac{d}{dt} g$ for the formal derivative of $g \in K[[t]]$, and $g_j$ for the coefficient of $t^j$ in $g$.

The ring $k[x]$ is a factorial domain, so $f$ is not a $p$-th power in $k(x)$ either. The polynomial $T^p - f$ is irreducible over $k(x)$, because in characteristic $p$ a polynomial $T^p - a$ is irreducible over a field $L$ if and only if $a \notin L^p$. By the lemma of Gauss, $z^p - f$ is irreducible in $k[x][z]$. So $X$ is an integral hypersurface of dimension $n$, a variety in the sense of Section 11.1.

### p-th powers in a power series ring

**Lemma 11.2.1 (the coefficients of a p-th power).** Let $K$ be a field of characteristic $p$ and let $h \in K[[t]]$. Then $(h^p)_j = (h_{j / p})^p$ if $p \mid j$, and $(h^p)_j = 0$ if $p \nmid j$. In particular $(h^p)' = 0$.

Status: proved, elementary.

Lean: `Singularity.General.G11Arcs.coeff_pow_char` and `Singularity.General.G11Arcs.coeff_pow_char_mul` for the coefficients, and `Singularity.General.G11Arcs.derivative_pow_char` for $(h^p)' = 0$ (tamnd/singularity-lean#1257, Release 0.10.31).

*Proof.* Modulo $t^{N}$, the series $h$ is a polynomial $\sum_{i < N} h_i t^i$, and the Frobenius map $u \mapsto u^p$ is a ring endomorphism of $K[t]$. So $h^p \equiv \sum_{i < N} h_i^p t^{ip} \pmod{t^N}$ for each $N$. This gives the coefficients. The derivative of $\sum_i h_i^p t^{ip}$ is $\sum_i i p\, h_i^p t^{ip - 1} = 0$. $\square$

**Lemma 11.2.2 (p-th powers in K[[t]]).** Let $K$ be a perfect field of characteristic $p$ and let $g \in K[[t]]$.

1. If $g' = 0$, then $g_j = 0$ for each $j$ with $p \nmid j$.
2. The map $h \mapsto h^p$ of $K[[t]]$ is injective.
3. The series $g$ is a $p$-th power in $K[[t]]$ if and only if $g' = 0$. In that case there is exactly one $h \in K[[t]]$ with $h^p = g$, namely $h = \sum_i g_{ip}^{1/p}\, t^i$.

Status: proved, elementary. Part 1 and part 2 hold for each field of characteristic $p$. Part 3 needs $K$ perfect.

Lean: part 1 is `Singularity.General.G11Arcs.coeff_eq_zero_of_derivative_eq_zero`, part 2 is `Singularity.General.G11Arcs.pow_char_injective`, and part 3 is `Singularity.General.G11Arcs.mem_range_frobenius_iff_derivative_eq_zero` with the uniqueness in `Singularity.General.G11Arcs.existsUnique_pow_eq_iff_derivative_eq_zero` (tamnd/singularity-lean#1257, Release 0.10.31).

*Proof.* 1. We have $(g')_{j - 1} = j\, g_j$ for $j \ge 1$. If $p \nmid j$ then $j$ is a unit in $K$, so $g' = 0$ gives $g_j = 0$.

2. The ring $K[[t]]$ has characteristic $p$, so $h_1^p - h_2^p = (h_1 - h_2)^p$. The ring $K[[t]]$ is a domain, so $(h_1 - h_2)^p = 0$ gives $h_1 = h_2$.

3. If $g = h^p$, then $g' = 0$ by Lemma 11.2.1. Conversely, let $g' = 0$. Since $K$ is perfect, each $g_{ip}$ has a unique $p$-th root in $K$. Put $h = \sum_i g_{ip}^{1/p} t^i$. By Lemma 11.2.1, $(h^p)_j = g_j$ if $p \mid j$, and $(h^p)_j = 0 = g_j$ if $p \nmid j$, by part 1. So $h^p = g$. Uniqueness is part 2. $\square$

**Example 11.2.3 (perfectness is needed).** Let $K = \mathbb{F}_p(s)$ with $s$ transcendental. The constant series $g = s$ has $g' = 0$. If $h^p = s$ with $h \in K[[t]]$, then $h_0^p = s$ in $K$, and $s$ has no $p$-th root in $K$. So part 3 of Lemma 11.2.2 fails for this $K$. This is why Theorem 11.2.6 is stated for perfect fields $K$.

Status: proved, elementary.

**Lemma 11.2.4 (the chain rule).** Let $K$ be a field, let $f \in K[x_1, \dots, x_n]$ and let $x(t) = (x_1(t), \dots, x_n(t)) \in K[[t]]^n$. Then
$$\frac{d}{dt} f(x(t)) = \sum_{i = 1}^n \frac{\partial f}{\partial x_i}(x(t))\, x_i'(t).$$

Status: proved, elementary.

Lean: `Singularity.General.G11Arcs.derivative_aeval` (tamnd/singularity-lean#1257, Release 0.10.31).

*Proof.* Both sides are $K$-linear in $f$, so it is enough to take a monomial. The derivative $\frac{d}{dt}$ is a derivation of $K[[t]]$, and for a product the Leibniz rule gives the claim by induction on the degree. $\square$

### The integral arc dictionary

**Definition 11.2.5 (integral arcs).** Let $K \supseteq k$ be a field. An arc $x(t) \in K[[t]]^n$ of $\mathbb{A}^n$ is *integral for $df$* if $\frac{d}{dt} f(x(t)) = 0$, that is, by Lemma 11.2.4, if $\langle df(x(t)), x'(t) \rangle = \sum_i \frac{\partial f}{\partial x_i}(x(t))\, x_i'(t) = 0$.

Status: a definition. The name says that $x(t)$ is an integral curve of the $1$-form $df$: its tangent vector lies in the kernel of $df$ at each point of the arc.

**Theorem 11.2.6 (G11.3(a) for hypersurfaces, the integral arc dictionary).** Let $k$ be a perfect field of characteristic $p$, let $f \in k[x_1, \dots, x_n]$, and let $K \supseteq k$ be a perfect field. Let $x(t) \in K[[t]]^n$.

1. There is a $z(t) \in K[[t]]$ with $z(t)^p = f(x(t))$ if and only if $\frac{d}{dt} f(x(t)) = 0$. In that case $z(t)$ is unique.
2. If $f$ is not a $p$-th power and $X = V(z^p - f)$, then the projection $(x(t), z(t)) \mapsto x(t)$ is a bijection from the set of the arcs of $X$ over $K$ onto the set of the arcs of $\mathbb{A}^n$ over $K$ that are integral for $df$. An arc of $X$ has its center at the origin if and only if $x(0) = 0$ and $f(0) = 0$.

Status: proved, elementary. Part 1 needs no hypothesis on $f$.

Lean: part 1 is `Singularity.General.G11Arcs.arc_lift_iff`, and the form with the partial derivatives is `Singularity.General.G11Arcs.arc_lift_iff_sum_pderiv`. The statement for $n$ variables is the target statement `Singularity.General.G11`, proved as `Singularity.General.G11Arcs.g11` (tamnd/singularity-lean#1257, in Release 0.10.31 of singularity-lean). In Lean the arcs are power series over the base field itself, with no condition at $t = 0$. The statement over $K$ is the Lean statement for the perfect field $K$ and the image of $f$ in $K[x_1, \dots, x_n]$.

*Proof.* 1. Apply Lemma 11.2.2, part 3, to $g = f(x(t)) \in K[[t]]$.

2. An arc of $X$ over $K$ is a $k$-algebra map $k[x, z]/(z^p - f) \to K[[t]]$, that is, a pair $(x(t), z(t))$ with $z(t)^p = f(x(t))$. By part 1, $x(t)$ is integral for $df$ if and only if it has a lift $z(t)$, and the lift is unique. So the projection is a bijection. The center is $(x(0), z(0))$, and $z(0)^p = f(x(0))$, so the center is the origin if and only if $x(0) = 0$ and $f(0) = 0$. $\square$

So the arcs of $X$ are the arcs of the regular variety $\mathbb{A}^n$ that are integral for the $1$-form $df$. The singularities of $X$ become a property of the integral curves of $df$ near the zeros of $df$. This is how the plan wants arcs to feed the degree $p$ step of Chapter 5: the arcs of $X$ are a closed condition on the arcs of a regular variety, at each jet level.

### The jet fibres

The dictionary has a form at each finite level. The jets of $X$ at a point are the jets of $\mathbb{A}^n$ that are integral up to the level, times an affine space, up to a purely inseparable map.

Let $m \ge 1$. Let $R_m = k[x_i^{(j)} : 1 \le i \le n,\ 1 \le j \le m]$ be the coordinate ring of the $m$-jets of $\mathbb{A}^n$ at the origin, with the universal jet $x_i(t) = \sum_{j = 1}^m x_i^{(j)} t^j$. Assume $f(0) = 0$, and write $f(x(t)) \equiv \sum_{j = 1}^m f_j t^j \pmod{t^{m + 1}}$ with $f_j \in R_m$. Put
$$W_m(f) = \operatorname{Spec} R_m / (f_j : 1 \le j \le m,\ p \nmid j), \qquad \delta(m) = m - \lfloor m/p \rfloor,$$
$$e_m(f) = \dim W_m(f) - (n - 1) m - \lfloor m/p \rfloor.$$
So $W_m(f)$ is the scheme of the $m$-jets $x(t)$ at the origin with $\frac{d}{dt} f(x(t)) \equiv 0 \pmod{t^m}$. We put $e_0(f) = 0$.

**Proposition 11.2.7 (G11.3(b) for hypersurfaces, the jet fibres).** In the setting, assume $f(0) = 0$, and let $0 \in X$ be the origin. Let $m \ge 1$ and $q = \lfloor m/p \rfloor$. Then the fibre $\pi_m^{-1}(0) \subseteq X_m$ is isomorphic to
$$\operatorname{Spec} \Big( R_m[z_1, \dots, z_q] / \big(f_j\ (p \nmid j),\ z_i^p - f_{ip}\ (1 \le i \le q)\big) \Big) \times \mathbb{A}^{\delta(m)}.$$
The projection to $W_m(f) \times \mathbb{A}^{\delta(m)}$ that forgets $z_1, \dots, z_q$ is finite, surjective and radicial, so it is a universal homeomorphism. In particular $\dim \pi_m^{-1}(0) = \dim W_m(f) + \delta(m)$.

Status: proved, elementary. It holds over each perfect field $k$.

Lean: not in Lean.

*Proof.* By Example 11.1.2, $\pi_m^{-1}(0)$ is the scheme of the pairs $x(t) = \sum_{j = 1}^m x^{(j)} t^j$ and $z(t) = \sum_{i = 1}^m z_i t^i$ with $z(t)^p \equiv f(x(t)) \pmod{t^{m + 1}}$. Over each $k$-algebra $A$ the Frobenius map is a ring endomorphism of $A[t]$, so $z(t)^p = \sum_i z_i^p t^{ip}$. Compare the coefficients of $t^j$ for $1 \le j \le m$. If $p \nmid j$ the equation is $f_j = 0$. If $j = ip$ the equation is $z_i^p = f_{ip}$, for $1 \le i \le q$. The variables $z_i$ with $q < i \le m$ do not occur, and there are $m - q = \delta(m)$ of them. This gives the isomorphism. The ring map $B \to B[z_1, \dots, z_q]/(z_i^p - b_i)$ is finite. It is surjective on spectra, and the residue field extensions are purely inseparable, so it is radicial. A finite, surjective and radicial morphism is a universal homeomorphism (EGA IV, 18.12.11). A universal homeomorphism keeps the dimension. $\square$

**Corollary 11.2.8 (the Mather-Jacobian minimal log discrepancy).** In the setting, let $k$ be algebraically closed and $f(0) = 0$. Then
$$\mathrm{mld}_{MJ}(0; X) = n - \sup_{m \ge 0} e_m(f).$$
In particular $\sup_m e_m(f) \ge 0$, and $\sup_m e_m(f) = 0$ if and only if $X$ is smooth at $0$.

Status: proved here, given [IR15, Corollaries 3.26 and 3.27] (Corollaries 11.3.7 and 11.3.8 below).

Lean: not in Lean.

*Proof.* By Corollary 11.3.7, $\mathrm{mld}_{MJ}(0; X) = \inf_{m \ge 0} \big( (m + 1) n - \dim \pi_m^{-1}(0) \big)$, since $\dim X = n$. For $m = 0$ the term is $n = n - e_0(f)$. For $m \ge 1$, Proposition 11.2.7 gives
$$(m + 1) n - \dim W_m(f) - m + \lfloor m/p \rfloor = n - e_m(f).$$
So the infimum is $n - \sup_m e_m(f)$. The term $m = 0$ gives $\sup_m e_m(f) \ge 0$. By Corollary 11.3.8, part 1, $\mathrm{mld}_{MJ}(0; X) = n$ if and only if $X$ is smooth at $0$. $\square$

The plan calls the sequence $E(f) = (e_m(f))_{m \ge 1}$ the *jet profile* of $f$. Target G11.2 asks whether it drops under a blowup (Problem 11.4.6).

### Examples

**Example 11.2.9 (smooth points and the first jet level).** Let $f = x_1$. Then $f_j = x_1^{(j)}$, so $W_m(f)$ is a linear space of dimension $nm - (m - \lfloor m/p \rfloor)$ and $e_m(f) = 0$ for each $m$. So $\mathrm{mld}_{MJ}(0; X) = n$, as it must be for the smooth $X = \{z^p = x_1\}$. Now let $f \in (x_1, \dots, x_n)^2$ be any polynomial that is not a $p$-th power. Then $f_1 = 0$, so $W_1(f) = \mathbb{A}^n$ and $e_1(f) = n - (n - 1) - 0 = 1$. So $\mathrm{mld}_{MJ}(0; X) \le n - 1$, and $X$ is singular at $0$, as the Jacobian criterion says.

Status: proved, elementary, given Corollary 11.2.8.

**Example 11.2.10 (the surface z^p = xy).** Let $n = 2$ and $f = xy$, so $X = \{z^p = xy\}$. We show $\dim W_m(f) = m + 1 + \lfloor m/p \rfloor$ for each $m \ge 1$, so $e_m(f) = 1$ for each $m \ge 1$ and $\mathrm{mld}_{MJ}(0; X) = 1$.

Stratify the jets $(x(t), y(t))$ at the origin by $a = \operatorname{ord} x$ and $b = \operatorname{ord} y$. The strata with $x \equiv 0$ have dimension at most $m$. Let $1 \le a \le m$ and write $x = t^a u$ with $u$ a unit. Put $w = u y \bmod t^{m - a + 1}$. Given $x$, the coefficients $w_1, \dots, w_{m - a}$ are a triangular linear change of $y_1, \dots, y_{m - a}$, and $(xy)_j = w_{j - a}$. The coordinates $y_{m - a + 1}, \dots, y_m$ are free.

1. If $a + b > m$, then $xy \equiv 0$ and the stratum has dimension at most $(m - a + 1) + a = m + 1$.
2. If $a + b \le m$, then $w$ has order $b$, and the conditions are $w_i = 0$ for $i \le m - a$ with $p \nmid i + a$. Since $w_b \ne 0$, the stratum is empty unless $p \mid a + b$. Then the free coordinates $w_i$ are those with $b \le i \le m - a$ and $p \mid i + a$, and the stratum has dimension $(m - a + 1) + a + \#\{j : a + b \le j \le m,\ p \mid j\}$. This is at most $m + 1 + \lfloor m/p \rfloor$, with equality for $a + b = p$.

If $m < p$ the strata of case 2 are empty and $\lfloor m/p \rfloor = 0$. In both cases $\dim W_m(f) = m + 1 + \lfloor m/p \rfloor$. The surface $z^p = xy$ is the toric surface singularity of type $A_{p - 1}$. It is normal and a complete intersection, so the Mather-Jacobian log discrepancies are the usual ones [IR15, Remark 2.5], and the value $1$ is the minimal log discrepancy of a canonical surface singularity at a closed point.

Status: proved, elementary, given Corollary 11.2.8.

**Example 11.2.11 (the pinch point in characteristic 2).** Let $p = 2$, $n = 2$ and $f = x^2 y$, so $X = \{z^2 = x^2 y\}$, the pinch point. Its singular locus is the line $\{x = z = 0\}$, of codimension $1$. We show $\dim W_m(f) = m + 1 + \lfloor m/2 \rfloor$ for $m \ge 1$, so again $e_m(f) = 1$ for each $m \ge 1$, $\mathrm{mld}_{MJ}(0; X) = 1$, and $\dim \pi_m^{-1}(0) = 2m + 1$.

Let $a = \operatorname{ord} x$. If $2a > m$ (or $x \equiv 0$) then $x^2 \equiv 0$, all conditions hold, and the stratum has dimension at most $\lceil m/2 \rceil + m \le m + 1 + \lfloor m/2 \rfloor$. Let $2a \le m$. In characteristic $2$ we have $x^2 = \sum_i x_i^2 t^{2i} = t^{2a} v$ with $v \in K[[t^2]]$ a unit. Write $y = y_{\mathrm{ev}} + y_{\mathrm{odd}}$ for the parts of even and of odd degree. Multiplication by $v$ keeps the parity of each degree, so the odd part of $x^2 y$ is $t^{2a} v\, y_{\mathrm{odd}}$. The conditions $(x^2 y)_j = 0$ for odd $j \le m$ are $y_l = 0$ for odd $l \le m - 2a$, and there are $\lceil m/2 \rceil - a$ of them. So the stratum has dimension $(m - a + 1) + m - (\lceil m/2 \rceil - a) = m + 1 + \lfloor m/2 \rfloor$, for each $a$.

Status: proved, elementary, given Corollary 11.2.8. Section 11.3, Remark 11.3.14, uses this example.

**Example 11.2.12 (the other closed points).** The dictionary has no condition at $t = 0$, and the jet fibre in Proposition 11.2.7 is over the origin. At a point $c = (c_1, \dots, c_n)$ with $f(c) = \gamma^p$, the change $z \mapsto z - \gamma$ and $x \mapsto x - c$ gives $z^p = f(x + c) - f(c)$, because $(z + \gamma)^p = z^p + \gamma^p$ in characteristic $p$. So each closed point of $X$ over a perfect field is the origin of a hypersurface of the same form, and Corollary 11.2.8 applies at each closed point.

Status: proved, elementary.

**Remark 11.2.13 (the general form of G11.3, [U]).** The plan states G11.3 for a finite purely inseparable morphism $X \to Y$ of degree $p$ over a perfect field, with $Y$ regular of dimension $n$, $X$ reduced, and $\mathcal{O}_X^p = \mathcal{O}_Y^{\mathcal{F}}$ for a $p$-closed foliation $\mathcal{F}$ of rank $n - 1$ on $Y$. Its part (a) says that the arcs of $X$ over a perfect field are the arcs of $Y$ tangent to $\mathcal{F}$. Its part (b) says that the jet fibre of $X$ at $x$ is universally homeomorphic to the integral jets of $\mathcal{F}$ at $y$ times $\mathbb{A}^{\delta(m)}$. Its part (c) says that the value $n - \sup_m e_m(\mathcal{F}, y)$ is fixed by the type of the singularity of $\mathcal{F}$ at $y$. For $X = \{z^p = f\}$ the morphism is the projection $X \to \mathbb{A}^n$, $(x, z) \mapsto x$, which is finite and purely inseparable of degree $p$, and the plan takes for $\mathcal{F}$ the derivations $D$ of $k[x]$ with $D(f) = 0$, the kernel of $df$. Theorem 11.2.6 and Proposition 11.2.7 are parts (a) and (b) in this case. The general parts (a) and (b) have a sketch in the project notes [U], and they are not in Lean. Part (c) is open.

### Exercises

1. (L) Prove Lemma 11.2.2 from Lemma 11.2.1 with no use of perfectness in parts 1 and 2. Then prove Theorem 11.2.6, part 1. Compare your proof with `Singularity.General.G11Arcs.mem_range_frobenius_iff_derivative_eq_zero` and `Singularity.General.G11Arcs.arc_lift_iff`.
2. (L) Let $p = 2$ and $f = xy$. List the irreducible components of $W_m(f)$ for $1 \le m \le 4$, and check that $\dim W_m(f) = m + 1 + \lfloor m/2 \rfloor$. Count the points of $W_m(f)$ over $\mathbb{F}_2$ for $m \le 4$.
3. Let $n = 1$ and $f = x^a$ with $a \ge 2$ and $p \nmid a$, so $X$ is the plane curve $z^p = x^a$. Show that $e_m(f) \ge m - \lfloor m/a \rfloor - \lfloor m/p \rfloor$, from the jets with $\operatorname{ord} x > m/a$. For $p = 2$ and $a = 3$ deduce $e_5(f) \ge 2$, so $\mathrm{mld}_{MJ}(0; X) = -\infty$ by Corollary 11.2.8 and [IR15, Definition 2.6].
4. Let $\tilde f$ be $f$ seen as a polynomial in $x_1, \dots, x_{n + 1}$, and let $\tilde X = \{z^p = \tilde f\} = X \times \mathbb{A}^1$. Show that $W_m(\tilde f) = W_m(f) \times \mathbb{A}^m$, that $e_m(\tilde f) = e_m(f)$, and that $\mathrm{mld}_{MJ}(0; \tilde X) = \mathrm{mld}_{MJ}(0; X) + 1$.
5. Show that the arcs of $X = \{z^p = f\}$ over a perfect field $K$ with $x(t) \in K[[t^p]]^n$ always lift. Describe the lift.
6. Show that Theorem 11.2.6, part 1, fails for some $f$ when $K = \mathbb{F}_p(s)$. Hint: Example 11.2.3 with $f = x_1$ and $x_1(t) = s$.
7. Let $X = \{z^p = f\}$ and $Y = \mathbb{A}^n$. Show that the map $X_\infty(K) \to Y_\infty(K)$, $(x(t), z(t)) \mapsto x(t)$, is injective for each field $K \supseteq k$, and that for a perfect $K$ its image is the set of the arcs with $\frac{d}{dt} f(x(t)) = 0$. Which part needs $K$ perfect?

### Status

- Lemmas 11.2.1, 11.2.2 and 11.2.4 and Theorem 11.2.6 are proved here and in Lean (tamnd/singularity-lean#1257, Release 0.10.31).
- Definition 11.2.5 is a definition. Example 11.2.3 and Example 11.2.12 are proved here, elementary.
- Proposition 11.2.7 is proved here, elementary. It is not in Lean.
- Corollary 11.2.8 is proved here, given [IR15, Corollaries 3.26 and 3.27]. Examples 11.2.9 to 11.2.11 are proved here given Corollary 11.2.8.
- Remark 11.2.13 is [U] for the general forms of G11.3(a) and (b), and G11.3(c) is open.

### Notes and references

- [IR15] S. Ishii and A. J. Reguera, Singularities in arbitrary characteristic via jet schemes, arXiv:1510.05210 (version 2). Used: Definition 2.6, Remark 2.5 and Corollaries 3.26 and 3.27, in Corollary 11.2.8 and the examples.
- The Lean file is `Singularity/General/G11Arcs/PthPower.lean` (tamnd/singularity-lean#1257). It is the same in Release 0.10.31 and on the main branch.
- The plan states G11.3 in the target tree (Section 0.3). The dictionary for $z^p = f$ and the formula of Corollary 11.2.8 are in the project notes on arcs. There they are marked as unchecked, with point counts on small cases. This section gives the proofs.
- The fact that a finite, surjective and radicial morphism is a universal homeomorphism is EGA IV, Corollaire 18.12.11 (also The Stacks Project, Tag 04DF). We use it only to say that $\pi_m^{-1}(0)$ and $W_m(f) \times \mathbb{A}^{\delta(m)}$ have the same points and the same dimension.
