---
title: Perturbation inside the completion
nodes: []
sources: [Kuh-book, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Perturbation inside the completion

Let $t$ be immediate over $K_0 = k(x)$ with a finite distance $\lambda$ to $K_0$, and assume that $K_0(t)$ is dense in a complete field $\Omega$. This section proves that each element $z \in \Omega$ with $\nu(z - t) > \lambda$ is transcendental over $K_0$ and that $K_0(z)$ is dense in $\Omega$ (Theorem 8.7.3). This is Lemma 3.57.4 for the system $\zeta' = (z, x_1, \dots, x_m)$. The proof is a Newton iteration inside the closure of $K_0(z)$. Each step doubles the excess of the distance over $\lambda$, and the archimedean property of $\mathbb{R}$ ends the proof. The only estimate that it uses is the Taylor bound of Section 8.6. Remark 8.7.4 explains the proof of Section 3.57 through the maps $\sigma_w$ of Section 3.52, and why the Lean proof does not take that route.

In the second part of the section we choose the element $z$ for the main theorem of Section 8.1. It must be near $t_1$, and it must lie outside $F^p(x)$, so that $(x, z)$ is a part of a $p$-basis of $F$ (Proposition 8.7.5). If the distance is infinite, each $p$-basis that contains $x$ works (Proposition 8.7.6).

### Setting and notation

We keep the setting of Section 8.6: $k$ is algebraically closed of characteristic $p > 0$, $(\Omega, \nu)$ is a complete valued field with real values, $\nu$ is trivial on $k$, $x_1, \dots, x_m \in \Omega^\times$ have values that are linearly independent over $\mathbb{Q}$, $K_0 = k(x)$, $\Gamma = w(\mathbb{Z}^m)$, and $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$. For a subfield $A \subseteq \Omega$, $\bar A$ is its closure and $h(A)$ its henselization in $\Omega$.

In this section $t \in \Omega$ is immediate over $K_0$, $\lambda = \Lambda(t) < \infty$, and we assume that $K_0(t)$ is dense in $\Omega$: $\overline{K_0(t)} = \Omega$. By Theorem 8.6.7, part 2, $t$ is transcendental over $K_0$. By fact (F5) of Section 7.2 (Lemma 3.45.5, part 4), for each $y \in \Omega$ and each real number $B$ there is $c \in K_0(t)$ with $\nu(y - c) > B$.

The closure $\bar A$ of a subfield $A$ is a subfield. Indeed, let $c_n \to c$ and $c'_n \to c'$ with $c_n, c'_n \in A$. Then $c_n \pm c'_n \to c \pm c'$, and $c_nc'_n - cc' = c_n(c'_n - c') + c'(c_n - c)$ tends to $0$, because $\nu(c_n) = \nu(c)$ for large $n$ if $c \ne 0$, and $\nu(c_n) \to \infty$ if $c = 0$. If $c \ne 0$, then $\nu(c_n) = \nu(c)$ for large $n$, and $\nu(c_n^{-1} - c^{-1}) = \nu(c - c_n) - 2\nu(c) \to \infty$. The closure is closed in $\Omega$, so it is complete. This is Lemma 3.57.1, part 1, which Section 8.2 proves again.

### The substitution map

**Lemma 8.7.1 (the substitution).** Let $\varepsilon \ge 0$ be a real number, and let $y \in \Omega$ with $\nu(y - t) \ge \lambda + \varepsilon$. Then $y$ is transcendental over $K_0$, and there is exactly one homomorphism of fields $\sigma_y \colon K_0(t) \to K_0(y)$ over $K_0$ with $\sigma_y(t) = y$. It is an isomorphism, it is given by $\sigma_y(f(t)/g(t)) = f(y)/g(y)$ for $f, g \in K_0[X]$ with $g \ne 0$, and
$$\nu(\sigma_y(c) - c) > \nu(c) + \varepsilon \quad \text{and} \quad \nu(\sigma_y(c)) = \nu(c) \quad \text{for each } c \in K_0(t)^\times.$$

Status: a result of this project, from Theorem 8.6.7. The proof is new in this text. We do not claim that it is new.

This statement is not in Lean.

*Proof.* By Theorem 8.6.7, part 2, $y$ is transcendental over $K_0$, and so is $t$. So $K_0(t)$ and $K_0(y)$ are fields of rational functions in one variable over $K_0$, and $\sigma_y$ exists, is unique, and is an isomorphism. Let $c = f(t)/g(t)$ with $f, g \in K_0[X]$, $f \ne 0$ and $g \ne 0$. Theorem 8.6.7, part 2, gives
$$\nu(f(y) - f(t)) > \nu(f(t)) + \varepsilon, \qquad \nu(g(y) - g(t)) > \nu(g(t)) + \varepsilon, \qquad \nu(g(y)) = \nu(g(t)).$$
We have
$$\sigma_y(c) - c = \frac{f(y)g(t) - f(t)g(y)}{g(y)g(t)} = \frac{(f(y) - f(t))g(t) - f(t)(g(y) - g(t))}{g(y)g(t)}.$$
Both terms of the numerator have a value greater than $\nu(f(t)) + \nu(g(t)) + \varepsilon$, so the numerator has one too. The denominator has the value $2\nu(g(t))$. So $\nu(\sigma_y(c) - c) > \nu(f(t)) - \nu(g(t)) + \varepsilon = \nu(c) + \varepsilon$. Since $\varepsilon \ge 0$, this gives $\nu(\sigma_y(c)) = \nu(c)$. $\square$

### The Newton step and the density

**Lemma 8.7.2 (the Newton step).** Let $C \subseteq \Omega$ be a subfield with $K_0 \subseteq C$. Let $y \in C$ with $\nu(y - t) = \lambda + \varepsilon$ for a real number $\varepsilon > 0$. Then there is $y^+ \in K_0(y) \subseteq C$ with $\nu(y^+ - t) > \lambda + 2\varepsilon$.

Status: a result of this project, from Lemma 8.7.1. The proof is new in this text. We do not claim that it is new.

This statement is not in Lean.

*Proof.* Put $d = y - t$, so $\nu(d) = \lambda + \varepsilon$. The field $K_0(t)$ is dense in $\Omega$, so there is $c \in K_0(t)$ with $\nu(c - d) > \lambda + 2\varepsilon$. Then $\nu(c - d) > \nu(d)$, so $c \ne 0$ and $\nu(c) = \nu(d) = \lambda + \varepsilon$. Lemma 8.7.1 applies to $y$ with this $\varepsilon$, and it gives
$$\nu(\sigma_y(c) - c) > \nu(c) + \varepsilon = \lambda + 2\varepsilon.$$
Put $y^+ = y - \sigma_y(c)$. The element $\sigma_y(c)$ lies in $K_0(y)$, and $K_0(y) \subseteq C$ because $C$ is a field that contains $K_0$ and $y$. So $y^+ \in C$. We have
$$y^+ - t = d - \sigma_y(c) = (d - c) - (\sigma_y(c) - c).$$
Both terms have a value greater than $\lambda + 2\varepsilon$. So $\nu(y^+ - t) > \lambda + 2\varepsilon$. $\square$

The element $c$ is an approximation of the error $d = y - t$ by a rational function of $t$. We cannot subtract $c$ itself from $y$, because $c$ need not lie in $C$. The map $\sigma_y$ moves $c$ into $C$, and Lemma 8.7.1 says that this move costs less than the precision that we gain.

**Theorem 8.7.3 (perturbation inside the completion).** Let $t \in \Omega$ be immediate over $K_0$ with $\lambda = \Lambda(t) < \infty$, and assume that $K_0(t)$ is dense in $\Omega$. Let $z \in \Omega$ with $\nu(z - t) > \lambda$. Then $z$ is transcendental over $K_0$, and $K_0(z)$ is dense in $\Omega$.

Status: a result of this project. It is Lemma 3.57.4 for the system $\zeta = (t, x_1, \dots, x_m)$ and $\zeta' = (z, x_1, \dots, x_m)$, with a new proof that follows the plan of the Lean proof (tamnd/singularity-lean#676). We did not search the literature for this statement, and we do not claim that it is new. The proof is not in a journal, and no second person has checked it.

This statement is not in Lean.

*Proof.* The element $z$ is transcendental over $K_0$ by Theorem 8.6.7, part 2, with $\varepsilon = 0$. Let $C$ be the closure of $K_0(z)$ in $\Omega$. It is a closed subfield of $\Omega$ that contains $K_0$ and $z$ (see the setting). We show that $t \in C$.

If $z = t$, this is clear. Otherwise put $y_0 = z$ and $\varepsilon_0 = \nu(z - t) - \lambda$. It is a positive real number. We build elements $y_0, y_1, \dots$ of $C$ by induction. Let $y_j \in C$ be built, with $\nu(y_j - t) = \lambda + \varepsilon_j$ and $\varepsilon_j \ge 2^j\varepsilon_0$. If $y_j = t$, then $t \in C$, and we stop. Otherwise $\varepsilon_j$ is a positive real number, and Lemma 8.7.2 gives $y_{j + 1} \in C$ with $\nu(y_{j + 1} - t) > \lambda + 2\varepsilon_j$. We put $\varepsilon_{j + 1} = \nu(y_{j + 1} - t) - \lambda$. Then $\varepsilon_{j + 1} > 2\varepsilon_j \ge 2^{j + 1}\varepsilon_0$.

If the construction does not stop, then $\nu(y_j - t) \ge \lambda + 2^j\varepsilon_0$ for each $j$. Let $B$ be a real number. The real numbers have the archimedean property, so there is an integer $N$ with $N\varepsilon_0 > B - \lambda$. We have $2^j \ge j$, so $\nu(y_j - t) > B$ for each $j \ge N$. So $y_j \to t$. Each $y_j$ lies in $C$, and $C$ is closed, so $t \in C$.

So $K_0(t) \subseteq C$. The set $C$ is closed and contains $K_0(t)$, which is dense in $\Omega$. So $C = \Omega$, and $K_0(z)$ is dense in $\Omega$. $\square$

The real values enter twice: in the density with real bounds (fact (F5)) and in the archimedean property. The proof uses no power series, no derivation in the variables $x_i$, and no henselization.

**Remark 8.7.4 (the route of Section 3.52, and the choice made in Lean).** Section 3.57 proves Lemma 3.57.4 in another way. The steps are these.

1. Lemma 3.57.3, part 3, shows that the system $\zeta = (t, x_1, \dots, x_m)$ on $K_0(t)$ is analytically bounded (Definition 3.52.3) with the bound $C_0 = \lambda$ and $C_i = \nu(x_i) + \lambda - \nu(t)$. Its proof is Lemma 3.52.12, part 4, which uses [Kap42, Theorem 3] and [Kuh10, Theorem 1.1] through Volume 5, Corollary 4.5.6.
2. Lemma 3.52.2 extends the Hasse derivatives $\partial^{[\alpha]}$, $\alpha \in \mathbb{N}^{m + 1}$, from $k(\zeta)$ to its henselization $L$, and Lemma 3.52.4 extends them by continuity to the completion $\hat L$.
3. For $w \in \hat L^{m + 1}$ with $\nu(w_i) > C_i$, Lemma 3.52.5 defines the substitution $\sigma_w(y) = \sum_\alpha\hat\partial^{[\alpha]}(y)w^\alpha$, a convergent series in $m + 1$ variables. It is a homomorphism of fields $\hat L \to \hat L$ that keeps the values, with $\sigma_w(\zeta_i) = \zeta_i + w_i$, $\nu(\sigma_w(y) - y) \ge \nu(y) + \varepsilon$, and $\sigma_w(L) = h_{\hat L}(k(\zeta + w))$.
4. The Newton step takes $w = y - \zeta$ for $y$ in the closure $\bar M$ of $M = k(\zeta')$, and puts $y^+ = y - \sigma_w(w)$. It shows $\sigma_w(\hat L) \subseteq \bar M$ by continuity, because $\sigma_w(L)$ lies in the henselian field $\bar M$.

That route proves more: it moves all the coordinates of $\zeta$ at once, and it gives the full analytic bound. Here we need to move only $t$, and only into the closure. The route of Theorem 8.7.3 replaces steps 1 to 3 by Theorem 8.6.7 and Lemma 8.7.1. These need only the Hasse derivatives of polynomials in one variable, the substitution $t \mapsto y$ on rational functions, and density. In Mathlib these are `Polynomial.hasseDeriv`, `Polynomial.taylor`, and the universal property of the field of rational functions. The route of Section 3.52 would need in Lean the extension of derivations to a henselization and to a completion, and convergent power series in several variables over a complete field. None of these is in Mathlib. This is why the Lean plan (tamnd/singularity-lean#676, box E5) uses the Newton iteration of Lemma 8.7.2. The route of Theorem 8.7.3 also avoids [Kuh10, Theorem 1.1] when Lemma 8.6.5 is taken from Lemma 5.11.1.

The analytic bound of step 1 has one more consequence, which we do not use. The field $E_1 = K_0(t)$ has transcendence degree $m + 1$, the value group $\Gamma \cong \mathbb{Z}^m$ and the residue field $k$, so it is in the Setting of Definition 7.1.1. Theorem 7.2.15 then says that the completion of $E_1$ has the $p$-degree $p^{m + 1}$. Corollary 7.2.16 is a perturbation theorem for elements of the henselization in that case. Theorem 8.7.3 is a perturbation theorem for elements of the completion, and its proof does not use the $p$-degree.

### The choice of z

We now return to the setting of Target T4 (Section 8.1). Let $(F, \nu)$ be a valued function field over $k$ of rank one with $\operatorname{trdeg}_kF = m + s$ and $s \ge 1$. Let $x_1, \dots, x_m \in F$ have values that are linearly independent over $\mathbb{Q}$, let $\Omega = \hat F$, let $t_1 \in \hat F$ be immediate over $K_0$, let $E_1 = K_0(t_1)$ and $\lambda = \Lambda(t_1)$, and assume that $F \subseteq \bar E_1$. For a field $L$ of characteristic $p$ we write $L^p = \{a^p : a \in L\}$, and for a finite family $c$ in $L$ we write $L^p(c)$ for the subfield generated by $L^p$ and $c$.

We use two facts from Section 3.57, which Section 8.5 proves again. Theorem 3.57.5, part 1: $\hat F = \bar E_1$, $\Gamma_F = \Gamma$, the residue field of $F$ is $k$, and $x$ is $p$-independent in $F$. Lemma 3.57.2: the facts on $p$-bases of function fields. We also use the facts on $p$-bases of Section 7.2: fact (F3) (Lemma 3.55.5) and Lemma 7.2.2, part 3.

**Proposition 8.7.5 (the choice of $z$ when $\lambda < \infty$).** In the setting of Target T4, let $\lambda < \infty$.

1. There is $z \in F$ with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$.
2. Let $z \in F$ with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$. Then $(x, z)$ is $p$-independent in $F$, and it is a part of a $p$-basis $(x, z, s_2, \dots, s_s)$ of $F$. Each such $p$-basis is a separating transcendence basis of $F/k$. The element $z$ is transcendental over $K_0$, and $k(x, z)$ is dense in $\hat F$ and in $F$.
3. If $t_1 \in F$ and $t_1 \notin F^p(x)$, then $z = t_1$ satisfies the conditions of part 2.

Status: a result of this project. It is Theorem 3.57.5, part 3, without the Krasner step, with Theorem 8.7.3 in place of Lemma 3.57.4. We do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The field $F$ is dense in $\hat F$, so there is $z_0 \in F$ with $\nu(z_0 - t_1) > \lambda$ (fact (F5)). If $z_0 \notin F^p(x)$, put $z = z_0$. Otherwise we move $z_0$. By fact (F3), $[F : F^p] = p^{m + s}$. By Lemma 7.2.2, part 3, $[F^p(x) : F^p] \le p^m < p^{m + s}$, because $s \ge 1$. So $F^p(x) \ne F$, and there is $b \in F$ with $b \notin F^p(x)$. Then $b \ne 0$. The group $\Gamma$ is a nonzero subgroup of $\mathbb{R}$, so it is not bounded above, and there is $n \in \mathbb{Z}^m$ with $w(n) > \lambda - \nu(b)$. Put $z = z_0 + x^nb$. Then
$$\nu(z - t_1) \ge \min(\nu(z_0 - t_1), w(n) + \nu(b)) > \lambda.$$
If $z \in F^p(x)$, then $b = (z - z_0)x^{-n} \in F^p(x)$, because $z_0$ and $x^{-n}$ lie in the field $F^p(x)$. This is false. So $z \notin F^p(x)$.

(2) The family $x$ is $p$-independent in $F$ (Theorem 3.57.5, part 1). Since $z \notin F^p(x)$, Lemma 7.2.2, part 3, shows that $(x, z)$ is $p$-independent. By fact (F3) (Lemma 3.55.5, part 3) it is a part of a $p$-basis of $F$. A $p$-basis of $F$ has $m + s$ elements, by fact (F3), so it has the form $(x, z, s_2, \dots, s_s)$, and it is a separating transcendence basis of $F/k$ (Lemma 3.55.5, part 2). By Theorem 3.57.5, part 1, $\hat F = \bar E_1$, so $K_0(t_1)$ is dense in $\hat F$. So Theorem 8.7.3 applies with $\Omega = \hat F$ and $t = t_1$. It shows that $z$ is transcendental over $K_0$ and that $K_0(z) = k(x, z)$ is dense in $\hat F$. A subfield of $F$ that is dense in $\hat F$ is dense in $F$.

(3) We have $\nu(t_1 - t_1) = \infty > \lambda$. $\square$

The condition $z \notin F^p(x)$ cannot be dropped. Proposition 3.57.10 and Example 8.9.7 give an element $V'$ near $t_1$ with $(x, V', t_2)$ not a $p$-basis, although $(x, t_1, t_2)$ is one. In Example 8.9.7 the element $V'$ still lies outside $F^p(x)$, and it is a good choice with another completion to a $p$-basis.

**Proposition 8.7.6 (the case $\lambda = \infty$).** In the setting of Target T4, let $\lambda = \infty$. Then $t_1 \in \bar K_0$, $\bar E_1 = \bar K_0 = \hat F$, and $F$ lies in the closure of $K_0$. The family $x$ is a part of a $p$-basis $(x, b_1, \dots, b_s)$ of $F$. For each such $p$-basis, $z = b_1$ is transcendental over $K_0$, and $k(x, z)$ is dense in $\hat F$ and in $F$.

Status: elementary, given Theorem 3.57.5, part 1. It is Step 4 of the proof of Theorem 3.57.5, without the Krasner step.

This statement is not in Lean.

*Proof.* By Lemma 8.6.3, part 1, $t_1 \in \bar K_0$. So $K_0 \subseteq E_1 \subseteq \bar K_0$, and $\bar E_1 = \bar K_0$ by Lemma 3.57.1, part 2. By Theorem 3.57.5, part 1, $\hat F = \bar E_1 = \bar K_0$, and $F \subseteq \hat F$. The family $x$ is $p$-independent in $F$, so it is a part of a $p$-basis by fact (F3). A $p$-basis has $m + s \ge m + 1$ elements, so it has the form $(x, b_1, \dots, b_s)$. It is a transcendence basis of $F/k$ (Lemma 3.55.5, part 2), so $b_1$ is transcendental over $K_0$. The field $k(x, b_1)$ contains $K_0$, which is dense in $\hat F$. $\square$

### Examples

**Example 8.7.7 (an explicit perturbation).** Let $H$, $x_1$, $x_2$ and $t$ be as in Example 8.6.13, so $\lambda = 1$. Let $\Omega$ be the closure of $K_0(t)$ in $H$. Let
$$z = t + x_1^2t^p.$$
Then $\nu(z - t) = 2 + p(2 - \sqrt{2}) > 1$. So Theorem 8.7.3 shows that $K_0(z)$ is dense in $\Omega$. Here we can see it directly. Put $u_0 = z$ and $u_{j + 1} = z - x_1^2u_j^p$. Then $u_j \in K_0(z)$, and
$$u_{j + 1} - t = (z - t) - x_1^2u_j^p = x_1^2(t^p - u_j^p) = -x_1^2(u_j - t)^p.$$
So $\nu(u_{j + 1} - t) = 2 + p\nu(u_j - t)$, and the values tend to $\infty$. So $t$ is a limit of elements of $K_0(z)$. The element $t$ is a root of $X + x_1^2X^p - z$ over $K_0(z)$. This polynomial is separable, because its derivative is $1$. Its degree is $p$, and $[K_0(t) : K_0(z)] = p$, because $z$ is a rational function of degree $p$ in the transcendental element $t$. So $K_0(z)$ is a proper subfield of $K_0(t)$ that is dense in $\Omega$.

This statement is not in Lean.

**Example 8.7.8 (the threshold $\lambda$).** Let $t$ be as in Theorem 8.7.3, and let $\gamma < \lambda$. There is $a \in K_0$ with $\nu(a - t) > \gamma$. The field $K_0(a) = K_0$ is not dense in $\Omega$, because $t \notin \bar K_0$ (Lemma 8.6.3, part 1). So the hypothesis $\nu(z - t) > \lambda$ of Theorem 8.7.3 cannot be replaced by $\nu(z - t) > \gamma$ for any $\gamma < \lambda$. We do not know an element $z$ with $\nu(z - t) = \lambda$ for which $K_0(z)$ is not dense.

This statement is not in Lean.

### What this section does not prove

- It does not prove that the henselization of $K_0(z)$ is the henselization of $K_0(t)$. Theorem 8.7.3 gives only density. Section 8.9 gets the henselization of $F$ from density with the Krasner step.
- It does not prove the full analytic bound of Lemma 3.57.3, part 3, and it does not prove Theorem 7.2.15 or Corollary 7.2.16 again.
- It does not decide whether an element $z$ with $\nu(z - t) = \lambda$ can give a field $K_0(z)$ that is not dense.
- It says nothing on resolution of singularities in characteristic $p$ in dimension 4 or more, which stays open.

### Exercises

1. Let $z$ be as in Theorem 8.7.3. Show that $\Lambda(z) = \lambda$ and that $z$ is immediate over $K_0$. Hint: $\nu(z - a) = \nu(t - a)$ for each $a \in K_0$, because $\nu(t - a) < \lambda < \nu(z - t)$. For the second claim use the density of $K_0(z)$ and Lemma 3.45.5, part 2.
2. Find the places in the proof of Theorem 8.7.3 where the values must be real numbers. Hint: fact (F5) and the archimedean property.
3. Show that the map $\sigma_y$ of Lemma 8.7.1 is an isometry: $\nu(\sigma_y(c) - \sigma_y(c')) = \nu(c - c')$. Show that it extends to a continuous map from $\Omega$ to $\Omega$ if $K_0(y)$ is dense in $\Omega$. Hint: apply the last claim of Lemma 8.7.1 to $c - c'$, and use the completeness of $\Omega$.
4. In Example 8.7.7, carry out the first Newton step of Lemma 8.7.2 with $y = z$ and $c = d = x_1^2t^p$. Show that $y^+ = z - x_1^2z^p = u_1$, and compute $\nu(y^+ - t)$. Hint: $\sigma_z(x_1^2t^p) = x_1^2z^p$.
5. In Example 8.7.7, show that $K_0(t)/K_0(z)$ is separable of degree $p$. Show also that $K_0(t)/K_0(t^p)$ is purely inseparable of degree $p$, and that Theorem 8.7.3 does not apply to $t^p$. Hint: $\nu(t^p - t) = \nu(t) = 2 - \sqrt{2} < 1 = \lambda$.
6. In Proposition 8.7.5, part 1, let $z_0 \in F^p(x)$, $b \notin F^p(x)$ and $n \in \mathbb{Z}^m$. Show that $z_0 + x^nb \notin F^p(x)$ for each $n$, and that $\nu(z_0 + x^nb - t_1) > \lambda$ when $w(n)$ is large. Hint: Lemma 3.57.2, part 2.

### Status

- Lemmas 8.7.1 and 8.7.2 and Theorem 8.7.3 are results of this project. The proofs are new in this text and follow the Lean plan of tamnd/singularity-lean#676 (box E5). We did not search the literature for these statements, and we do not claim that they are new. No second person has checked them, and no outside expert has read them.
- Propositions 8.7.5 and 8.7.6 are Theorem 3.57.5, parts 2 and 3, without the Krasner step. They depend on Theorem 3.57.5, part 1, and on Lemma 3.57.2, which Section 8.5 proves again, and on the facts (F3) and (F5) and Lemma 7.2.2 of Section 7.2.
- Nothing in this section is in Lean. The Lean proofs of Theorem 8.7.3 and Proposition 8.7.5 are in progress (tamnd/singularity-lean#676, boxes E5 and E6).

### Notes and references

The Newton iteration in a closed subfield is the method of Section 3.52, with the substitution of one element in place of the substitution of all generators. The iteration doubles the precision at each step, as the Newton method does.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and closures, through the facts (F1), (F2) and (F5) of Section 7.2.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through fact (F3) of Section 7.2 and Lemma 3.55.5.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Theorem 8.6A, through fact (F3) of Section 7.2 and Lemma 3.55.5.
