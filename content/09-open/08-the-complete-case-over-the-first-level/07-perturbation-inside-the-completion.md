---
title: Perturbation inside the completion
nodes: []
sources: [Kuh-book, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Perturbation inside the completion

Let $t$ be immediate over $K_0 = k(x)$ with a finite distance $\lambda$ to $K_0$, and assume that $K_0(t)$ is dense in a complete field $\Omega$. This section proves that each element $z \in \Omega$ with $\nu(z - t) > \lambda$ is transcendental over $K_0$ and that $K_0(z)$ is dense in $\Omega$ (Theorem 8.7.3). Proposition 8.7.9 extends this to $\nu(z - t) \ge \lambda$, and Example 8.7.8 shows that the bound $\lambda$ is sharp. This is Lemma 3.57.4 for the system $\zeta' = (z, x_1, \dots, x_m)$. The proof is a Newton iteration inside the closure of $K_0(z)$. Each step doubles the excess of the distance over $\lambda$, and the archimedean property of $\mathbb{R}$ ends the proof. The only estimate that it uses is the Taylor bound of Section 8.6. Remark 8.7.4 explains the proof of Section 3.57 through the maps $\sigma_w$ of Section 3.52, and why the Lean proof does not take that route.

In the second part of the section we apply Theorem 8.7.3 to the element $z$ of Proposition 8.5.4. This gives the density of $k(x, z)$ in $F$ that Theorem 8.1.2 needs (Corollary 8.7.5). If the distance is infinite, each $p$-basis that contains $x$ works (Proposition 8.7.6).

The reason for this section is the following. The field $E_1 = K_0(t_1)$ is dense in $\hat F$, but $t_1$ need not lie in $F$, and $E_1$ need not be a subfield of $F$. The proof of Theorem 8.1.2 needs a dense subfield $k(x, z)$ of $F$ itself. So we must replace $t_1$ by an element $z \in F$ near $t_1$, and we must show that the density survives this change.

### What this section uses

From this chapter: Lemma 8.2.2, parts 2 and 4 (dense subfields), Lemma 8.2.5, parts 1, 2 and 5 (closures), Lemma 8.2.7, part 3 (the case $\Lambda = \infty$), Theorem 8.5.3 and Proposition 8.5.4 (the value group and the choice of $z$), and Theorem 8.6.7 (the Taylor bound). From Section 7.2: the fact (F3) on $p$-bases. Remark 8.7.4 also refers to Sections 3.52 and 3.57 and to Theorem 7.2.15 and Corollary 7.2.16, and no proof of this section uses them.

### Setting and notation

We keep the setting of Section 8.6: $k$ is algebraically closed of characteristic $p > 0$, $(\Omega, \nu)$ is a complete valued field with real values, $\nu$ is trivial on $k$, $x_1, \dots, x_m \in \Omega^\times$ have values that are linearly independent over $\mathbb{Q}$, $K_0 = k(x)$, $\Gamma = w(\mathbb{Z}^m)$, and $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$. For a subfield $A \subseteq \Omega$, $\bar A$ is its closure and $h(A)$ its henselization in $\Omega$.

In this section $t \in \Omega$ is immediate over $K_0$, $\lambda = \Lambda(t) < \infty$, and we assume that $K_0(t)$ is dense in $\Omega$: $\overline{K_0(t)} = \Omega$. By Theorem 8.6.7, part 2, $t$ is transcendental over $K_0$. By Lemma 8.2.2, part 4, for each $y \in \Omega$ and each real number $B$ there is $c \in K_0(t)$ with $\nu(y - c) > B$.

The closure $\bar A$ of a subfield $A$ is a closed subfield of $\Omega$ (Lemma 8.2.5, part 1).

### The substitution map

**Lemma 8.7.1 (the substitution).** Let $\varepsilon \ge 0$ be a real number, and let $y \in \Omega$ with $\nu(y - t) \ge \lambda + \varepsilon$. Then $y$ is transcendental over $K_0$, and there is exactly one homomorphism of fields $\sigma_y \colon K_0(t) \to K_0(y)$ over $K_0$ with $\sigma_y(t) = y$. It is an isomorphism, it is given by $\sigma_y(f(t)/g(t)) = f(y)/g(y)$ for $f, g \in K_0[X]$ with $g \ne 0$, and
$$\nu(\sigma_y(c) - c) > \nu(c) + \varepsilon \quad \text{and} \quad \nu(\sigma_y(c)) = \nu(c) \quad \text{for each } c \in K_0(t)^\times.$$

Status: a result of this project, from Theorem 8.6.7. The proof is new in this text. We do not claim that it is new.

Lean: the estimate is in Lean in a form for $\Omega = F$ and $t = t_1 \in F$ (tamnd/singularity-lean#724). For $f \in K_0[X]$ and $y \in F$ it is `Singularity.T4Perturbation.valuation_aeval_sub_aeval_mul_lt`, for a quotient $f/g$ it is `Singularity.T4Perturbation.valuation_div_sub_div_mul_lt`, and for $c \in K_0(t_1)$ it is `Singularity.T4Perturbation.exists_mem_valuation_sub_mul_lt`. The map $\sigma_y$ is not a Lean definition. Lean uses only its values $f(y)/g(y)$. The transcendence of $y$ is not in Lean.

*Proof.* By Theorem 8.6.7, part 2, $y$ is transcendental over $K_0$, and so is $t$. So $K_0(t)$ and $K_0(y)$ are fields of rational functions in one variable over $K_0$, and $\sigma_y$ exists, is unique, and is an isomorphism. Let $c = f(t)/g(t)$ with $f, g \in K_0[X]$, $f \ne 0$ and $g \ne 0$. Theorem 8.6.7, part 2, gives
$$\nu(f(y) - f(t)) > \nu(f(t)) + \varepsilon, \qquad \nu(g(y) - g(t)) > \nu(g(t)) + \varepsilon, \qquad \nu(g(y)) = \nu(g(t)).$$
We have
$$\sigma_y(c) - c = \frac{f(y)g(t) - f(t)g(y)}{g(y)g(t)} = \frac{(f(y) - f(t))g(t) - f(t)(g(y) - g(t))}{g(y)g(t)}.$$
Both terms of the numerator have a value greater than $\nu(f(t)) + \nu(g(t)) + \varepsilon$, so the numerator has one too. The denominator has the value $2\nu(g(t))$. So $\nu(\sigma_y(c) - c) > \nu(f(t)) - \nu(g(t)) + \varepsilon = \nu(c) + \varepsilon$. Since $\varepsilon \ge 0$, this gives $\nu(\sigma_y(c)) = \nu(c)$. $\square$

### The Newton step and the density

**Lemma 8.7.2 (the Newton step).** Let $C \subseteq \Omega$ be a subfield with $K_0 \subseteq C$. Let $y \in C$ with $\nu(y - t) = \lambda + \varepsilon$ for a real number $\varepsilon > 0$. Then there is $y^+ \in K_0(y) \subseteq C$ with $\nu(y^+ - t) > \lambda + 2\varepsilon$.

Status: a result of this project, from Lemma 8.7.1. The proof is new in this text. We do not claim that it is new.

Lean: the Newton step is a part of the proof of `Singularity.T4Perturbation.exists_valuation_sub_lt_of_near` (tamnd/singularity-lean#724). It is not a separate statement in Lean.

*Proof.* Put $d = y - t$, so $\nu(d) = \lambda + \varepsilon$. The field $K_0(t)$ is dense in $\Omega$, so there is $c \in K_0(t)$ with $\nu(c - d) > \lambda + 2\varepsilon$. Then $\nu(c - d) > \nu(d)$, so $c \ne 0$ and $\nu(c) = \nu(d) = \lambda + \varepsilon$. Lemma 8.7.1 applies to $y$ with this $\varepsilon$, and it gives
$$\nu(\sigma_y(c) - c) > \nu(c) + \varepsilon = \lambda + 2\varepsilon.$$
Put $y^+ = y - \sigma_y(c)$. The element $\sigma_y(c)$ lies in $K_0(y)$, and $K_0(y) \subseteq C$ because $C$ is a field that contains $K_0$ and $y$. So $y^+ \in C$. We have
$$y^+ - t = d - \sigma_y(c) = (d - c) - (\sigma_y(c) - c).$$
Both terms have a value greater than $\lambda + 2\varepsilon$. So $\nu(y^+ - t) > \lambda + 2\varepsilon$. $\square$

The element $c$ is an approximation of the error $d = y - t$ by a rational function of $t$. We cannot subtract $c$ itself from $y$, because $c$ need not lie in $C$. The map $\sigma_y$ moves $c$ into $C$, and Lemma 8.7.1 says that this move costs less than the precision that we gain.

**Theorem 8.7.3 (perturbation inside the completion).** Let $t \in \Omega$ be immediate over $K_0$ with $\lambda = \Lambda(t) < \infty$, and assume that $K_0(t)$ is dense in $\Omega$. Let $z \in \Omega$ with $\nu(z - t) > \lambda$. Then $z$ is transcendental over $K_0$, and $K_0(z)$ is dense in $\Omega$.

Status: a result of this project. It is Lemma 3.57.4 for the system $\zeta = (t, x_1, \dots, x_m)$ and $\zeta' = (z, x_1, \dots, x_m)$, with a new proof that follows the plan of the Lean proof (tamnd/singularity-lean#676). We did not search the literature for this statement, and we do not claim that it is new. The proof is not in a journal, and no second person has checked it.

Lean: the density part for $\Omega = F$ and $t = t_1 \in F$ is proved (tamnd/singularity-lean#724, box E5). The approximation of $t_1$ by elements of $K_0(z)$ is `Singularity.T4Perturbation.exists_valuation_sub_lt_of_near`, the density of $k(x, z)$ in $F$ is `Singularity.T4Perturbation.denseSubfield_adjoin_of_near`, and the named statement `Singularity.T4Assembly.PerturbationInClosure` (tamnd/singularity-lean#689) is proved by `Singularity.T4Perturbation.perturbationInClosure_holds`. For $t = t_1$ in a valued field $\Omega$ over $F$ and $z \in F$, the density part is `Singularity.T4ClosureForm.perturbationInClosureExt_holds` (tamnd/singularity-lean#768, box A4). Its proof applies `Singularity.T4Perturbation.exists_valuation_sub_lt_of_near` in the closure of $F$ in $\Omega$, which has rank one. The transcendence of $z$, and the case of a general complete field $\Omega$ with $z \in \Omega$, are not in Lean.

*Proof.* The element $z$ is transcendental over $K_0$ by Theorem 8.6.7, part 2, with $\varepsilon = 0$. Let $C$ be the closure of $K_0(z)$ in $\Omega$. It is a closed subfield of $\Omega$ that contains $K_0$ and $z$ (Lemma 8.2.5, part 1). We show that $t \in C$.

If $z = t$, this is clear. Otherwise put $y_0 = z$ and $\varepsilon_0 = \nu(z - t) - \lambda$. It is a positive real number. We build elements $y_0, y_1, \dots$ of $C$ by induction. Let $y_j \in C$ be built, with $\nu(y_j - t) = \lambda + \varepsilon_j$ and $\varepsilon_j \ge 2^j\varepsilon_0$. If $y_j = t$, then $t \in C$, and we stop. Otherwise $\varepsilon_j$ is a positive real number, and Lemma 8.7.2 gives $y_{j + 1} \in C$ with $\nu(y_{j + 1} - t) > \lambda + 2\varepsilon_j$. We put $\varepsilon_{j + 1} = \nu(y_{j + 1} - t) - \lambda$. Then $\varepsilon_{j + 1} > 2\varepsilon_j \ge 2^{j + 1}\varepsilon_0$.

If the construction does not stop, then $\nu(y_j - t) \ge \lambda + 2^j\varepsilon_0$ for each $j$. Let $B$ be a real number. The real numbers have the archimedean property, so there is an integer $N$ with $N\varepsilon_0 > B - \lambda$. We have $2^j \ge j$, so $\nu(y_j - t) > B$ for each $j \ge N$. So $y_j \to t$. Each $y_j$ lies in $C$, and $C$ is closed, so $t \in C$.

So $K_0(t) \subseteq C$. The set $C$ is closed and contains $K_0(t)$, which is dense in $\Omega$. So $C = \Omega$, and $K_0(z)$ is dense in $\Omega$. $\square$

The real values enter twice: in the density with real bounds (Lemma 8.2.2, part 4) and in the archimedean property. The proof uses no power series, no derivation in the variables $x_i$, and no henselization.

**Remark 8.7.4 (the route of Section 3.52, and the choice made in Lean).** Section 3.57 proves Lemma 3.57.4 in another way. The steps are these.

1. Lemma 3.57.3, part 3, shows that the system $\zeta = (t, x_1, \dots, x_m)$ on $K_0(t)$ is analytically bounded (Definition 3.52.3) with the bound $C_0 = \lambda$ and $C_i = \nu(x_i) + \lambda - \nu(t)$. Its proof is Lemma 3.52.12, part 4, which uses [Kap42, Theorem 3] and [Kuh10, Theorem 1.1] through Volume 5, Corollary 4.5.6.
2. Lemma 3.52.2 extends the Hasse derivatives $\partial^{[\alpha]}$, $\alpha \in \mathbb{N}^{m + 1}$, from $k(\zeta)$ to its henselization $L$, and Lemma 3.52.4 extends them by continuity to the completion $\hat L$.
3. For $w \in \hat L^{m + 1}$ with $\nu(w_i) > C_i$, Lemma 3.52.5 defines the substitution $\sigma_w(y) = \sum_\alpha\hat\partial^{[\alpha]}(y)w^\alpha$, a convergent series in $m + 1$ variables. It is a homomorphism of fields $\hat L \to \hat L$ that keeps the values, with $\sigma_w(\zeta_i) = \zeta_i + w_i$, $\nu(\sigma_w(y) - y) \ge \nu(y) + \varepsilon$, and $\sigma_w(L) = h_{\hat L}(k(\zeta + w))$.
4. The Newton step takes $w = y - \zeta$ for $y$ in the closure $\bar M$ of $M = k(\zeta')$, and puts $y^+ = y - \sigma_w(w)$. It shows $\sigma_w(\hat L) \subseteq \bar M$ by continuity, because $\sigma_w(L)$ lies in the henselian field $\bar M$.

That route proves more: it moves all the coordinates of $\zeta$ at once, and it gives the full analytic bound. Here we need to move only $t$, and only into the closure. The route of Theorem 8.7.3 replaces steps 1 to 3 by Theorem 8.6.7 and Lemma 8.7.1. These need only the Hasse derivatives of polynomials in one variable, the substitution $t \mapsto y$ on rational functions, and density. In Mathlib these are `Polynomial.hasseDeriv`, `Polynomial.taylor`, and the universal property of the field of rational functions. The route of Section 3.52 would need in Lean the extension of derivations to a henselization and to a completion, and convergent power series in several variables over a complete field. None of these is in Mathlib. This is why the Lean proof (tamnd/singularity-lean#724, box E5) uses the Newton iteration of Lemma 8.7.2. The route of Theorem 8.7.3 also avoids [Kuh10, Theorem 1.1] when Lemma 8.6.5 is taken from Lemma 5.11.1.

The analytic bound of step 1 has one more consequence, which we do not use. The field $E_1 = K_0(t)$ has transcendence degree $m + 1$, the value group $\Gamma \cong \mathbb{Z}^m$ and the residue field $k$, so it is in the Setting of Definition 7.1.1. Theorem 7.2.15 then says that the completion of $E_1$ has the $p$-degree $p^{m + 1}$. Corollary 7.2.16 is a perturbation theorem for elements of the henselization in that case. Theorem 8.7.3 is a perturbation theorem for elements of the completion, and its proof does not use the $p$-degree.

### The choice of z

We now return to the setting of Target T4 (Definition 8.1.1). Let $(F, x, t_1)$ be in this setting, with $\operatorname{trdeg}_kF = m + s$ and $s \ge 1$. Let $\Omega = \hat F$, $E_1 = K_0(t_1)$ and $\lambda = \Lambda(t_1)$. For a field $L$ of characteristic $p$ and a finite family $c$ in $L$ we write $L^p(c)$ as in Section 8.5.

Proposition 8.5.4 already gives an element $z \in F$ near $t_1$ with $z \notin F^p(x)$, and the completion of $(x, z)$ to a $p$-basis. We do not prove it again. The next corollary adds the density.

**Corollary 8.7.5 (the density for the chosen $z$).** In the setting of Target T4, let $\lambda < \infty$, and let $z \in F$ with $\nu(z - t_1) > \lambda$.

1. The element $z$ is transcendental over $K_0$, and $k(x, z)$ is dense in $\hat F$ and in $F$.
2. The extension $k(x, z)/K_0$ is immediate, and $\Lambda(z) = \lambda$.
3. An element $z$ with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$ exists (Proposition 8.5.4, part 1, with $B = \lambda$). For such $z$ the family $(x, z)$ is a part of a $p$-basis $(x, z, s_2, \dots, s_s)$ of $F$, and each such $p$-basis is a separating transcendence basis of $F/k$ (Proposition 8.5.4, part 2).

Status: a result of this project. Parts 1 and 3 are Theorem 3.57.5, part 3, without the Krasner step, with Theorem 8.7.3 in place of Lemma 3.57.4. We do not claim that it is new.

Lean: `Singularity.T4PBasis.exists_dense_not_mem_adjoin` (tamnd/singularity-lean#689) proves that some $z \notin F^p(x)$ with $k(x, z)$ dense in $F$ exists. It takes the named statement `Singularity.T4Assembly.PerturbationInClosure` as a hypothesis, and `Singularity.T4Perturbation.perturbationInClosure_holds` (tamnd/singularity-lean#724) proves this statement. So the existence form is proved with no hypothesis (box E6). Part 2 is not in Lean.

*Proof.* (1) By Theorem 8.5.3, part 1, $\hat F = \bar E_1$, so $K_0(t_1)$ is dense in $\hat F$. So Theorem 8.7.3 applies with $\Omega = \hat F$ and $t = t_1$. It shows that $z$ is transcendental over $K_0$ and that $K_0(z) = k(x, z)$ is dense in $\hat F$. We have $k(x, z) \subseteq F \subseteq \hat F$, so $k(x, z)$ is dense in $F$ by Lemma 8.2.2, part 3.

(2) By part 1 and Lemma 8.2.2, part 2, the extension $\hat F/k(x, z)$ is immediate. By Theorem 8.5.3, part 2, $\hat F/K_0$ is immediate. So $k(x, z)$ has the value group $\Gamma$ and the residue field $k$, and $k(x, z)/K_0$ is immediate. Let $a \in K_0$. Then $\nu(t_1 - a) \le \lambda < \nu(z - t_1)$, so $\nu(z - a) = \nu((t_1 - a) + (z - t_1)) = \nu(t_1 - a)$ by the ultrametric rule. So $\nu(z - a) = \nu(t_1 - a)$ for each $a \in K_0$, and $\Lambda(z) = \Lambda(t_1) = \lambda$.

(3) This is Proposition 8.5.4, parts 1 and 2. $\square$

In the proof of Theorem 8.1.2 we take $z$ as in part 3. Proposition 8.5.4 allows each real bound $B$, and the corollary needs only $B = \lambda$. Remark 8.5.5 and Example 8.5.9 show that the condition $z \notin F^p(x)$ cannot be dropped, and that an allowed $z$ can have a completion $(x, z, s_2, \dots, s_s)$ that is not a $p$-basis. Corollary 8.7.5 asks for a $p$-basis, so it excludes such a completion.

**Proposition 8.7.6 (the case $\lambda = \infty$).** In the setting of Target T4, let $\lambda = \infty$. Then $t_1 \in \bar K_0$, $\bar E_1 = \bar K_0 = \hat F$, and $F$ lies in the closure of $K_0$. The family $x$ is a part of a $p$-basis $(x, b_1, \dots, b_s)$ of $F$. For each such $p$-basis, $z = b_1$ is transcendental over $K_0$, and $k(x, z)$ is dense in $\hat F$ and in $F$.

Status: elementary, given Theorem 8.5.3. It is Step 4 of the proof of Theorem 3.57.5, without the Krasner step.

Lean: for $t_1 \in F$, the density of $K_0$ in $F$ when $\lambda = \infty$ is `Singularity.T4Perturbation.denseSubfield_monomial_of_infinite_distance` (tamnd/singularity-lean#724). The case $\lambda = \infty$ of `Singularity.T4PBasis.exists_dense_not_mem_adjoin` gives an element $z \notin F^p(x)$ with $k(x, z)$ dense in $F$. The other claims are not in Lean in this form.

*Proof.* By Lemma 8.2.7, part 3, $t_1 \in \bar K_0$. So $K_0 \subseteq E_1 \subseteq \bar K_0$, and $\bar E_1 = \bar K_0$ by Lemma 8.2.5, part 2. By Theorem 8.5.3, part 1, $\hat F = \bar E_1 = \bar K_0$, and $F \subseteq \hat F$. By Theorem 8.5.3, part 4, the family $x$ is a part of a $p$-basis $(x, b_1, \dots, b_s)$ of $F$, and each $p$-basis is a transcendence basis of $F/k$. So $b_1$ is transcendental over $K_0$. The field $k(x, b_1)$ contains $K_0$, and $K_0$ is dense in $\hat F$ by Lemma 8.2.5, part 5. So $k(x, b_1)$ is dense in $\hat F$, and in $F$ by Lemma 8.2.2, part 3. $\square$

### Examples

**Example 8.7.7 (an explicit perturbation).** Let $H$, $x_1$, $x_2$ and $t$ be as in Example 8.6.13, so $\lambda = 1$. Let $\Omega$ be the closure of $K_0(t)$ in $H$. Let
$$z = t + x_1^2t^p.$$
Then $\nu(z - t) = 2 + p(2 - \sqrt{2}) > 1$. So Theorem 8.7.3 shows that $K_0(z)$ is dense in $\Omega$. Here we can see it directly. Put $u_0 = z$ and $u_{j + 1} = z - x_1^2u_j^p$. Then $u_j \in K_0(z)$, and
$$u_{j + 1} - t = (z - t) - x_1^2u_j^p = x_1^2(t^p - u_j^p) = -x_1^2(u_j - t)^p.$$
So $\nu(u_{j + 1} - t) = 2 + p\nu(u_j - t)$, and the values tend to $\infty$. So $t$ is a limit of elements of $K_0(z)$. The element $t$ is a root of $X + x_1^2X^p - z$ over $K_0(z)$. This polynomial is separable, because its derivative is $1$. Its degree is $p$, and $[K_0(t) : K_0(z)] = p$, because $z$ is a rational function of degree $p$ in the transcendental element $t$. So $K_0(z)$ is a proper subfield of $K_0(t)$ that is dense in $\Omega$.

This statement is not in Lean.

**Example 8.7.8 (the threshold $\lambda$).** Let $t$ be as in Theorem 8.7.3, and let $\gamma < \lambda$. There is $a \in K_0$ with $\nu(a - t) > \gamma$. The field $K_0(a) = K_0$ is not dense in $\Omega$, because $t \notin \bar K_0$ (Lemma 8.2.7, part 3). So the hypothesis $\nu(z - t) > \lambda$ of Theorem 8.7.3 cannot be replaced by $\nu(z - t) > \gamma$ for any $\gamma < \lambda$. Proposition 8.7.9 shows that the bound $\lambda$ itself is allowed: each $z$ with $\nu(z - t) = \lambda$ also gives a dense field $K_0(z)$.

This statement is not in Lean.

### The threshold itself

Example 8.7.8 shows that no bound below $\lambda$ works. The next proposition shows that the bound $\lambda$ works. The idea is one correction of $t$ by a monomial, as in the proof of Lemma 5.14.1, part 2. The correction does not change the field $K_0(t)$, and it moves $t$ nearer to $z$.

**Proposition 8.7.9 (the threshold is allowed).** Let $t \in \Omega$ be immediate over $K_0$ with $\lambda = \Lambda(t) < \infty$, and assume that $K_0(t)$ is dense in $\Omega$. Let $z \in \Omega$ with $\nu(z - t) \ge \lambda$. Then $z$ is transcendental over $K_0$, and $K_0(z)$ is dense in $\Omega$.

Status: a result of this project, from Theorem 8.7.3. The proof is elementary. We do not claim that it is new.

This statement is not in Lean.

*Proof.* If $\nu(z - t) > \lambda$, this is Theorem 8.7.3. Let $\nu(z - t) = \lambda$. Then $z \ne t$, because $\lambda$ is finite. The field $K_0(t)$ is dense in $\Omega$, so $\Omega/K_0(t)$ is immediate (Lemma 8.2.2, part 2). The extension $K_0(t)/K_0$ is immediate by hypothesis. So $\Omega$ has the value group $\Gamma$ and the residue field $k$. So $\lambda = \nu(z - t)$ lies in $\Gamma$, and $\lambda = w(n)$ for some $n \in \mathbb{Z}^m$. The element $(z - t)/x^n$ has the value $0$, and its residue lies in the residue field $k$. So there is $c \in k^\times$ with $\nu((z - t)/x^n - c) > 0$. Put $t' = t + cx^n$. We check the hypotheses of Theorem 8.7.3 for $t'$ and $z$.

- $K_0(t') = K_0(t)$, because $cx^n \in K_0$. So $t'$ is immediate over $K_0$, and $K_0(t')$ is dense in $\Omega$.
- $\Lambda(t') = \lambda$. For $a \in K_0$ we have $t' - a = t - (a - cx^n)$, and the map $a \mapsto a - cx^n$ is a bijection of $K_0$. So the sets $\{\nu(t' - a) : a \in K_0\}$ and $\{\nu(t - a) : a \in K_0\}$ are equal, and so are their suprema.
- $\nu(z - t') = \nu(x^n) + \nu((z - t)/x^n - c) > w(n) = \lambda$.

Theorem 8.7.3 for $t'$ and $z$ gives the claims. $\square$

So the condition on $z$ in Theorem 8.7.3 is exactly $\nu(z - t) \ge \lambda$: by Example 8.7.8 no weaker bound of the form $\nu(z - t) > \gamma$ with $\gamma < \lambda$ works. In Theorem 8.1.2 we keep the strict condition $\nu(z - t_1) > \lambda$, because Corollary 8.7.5, Proposition 8.8.4 and the Lean statement `Singularity.T4Assembly.PerturbationInClosure` are stated with it.

### What this section does not prove

- It does not prove that the henselization of $K_0(z)$ is the henselization of $K_0(t)$. Theorem 8.7.3 gives only density. Section 8.9 gets the henselization of $F$ from density with the Krasner step (Lemma 8.9.1).
- It does not choose $z$ outside $F^p(x)$. Proposition 8.5.4 does this.
- It does not prove the full analytic bound of Lemma 3.57.3, part 3, and it does not prove Theorem 7.2.15 or Corollary 7.2.16 again.
- It says nothing on resolution of singularities in characteristic $p$ in dimension 4 or more, which stays open.

### Exercises

1. Let $z$ be as in Theorem 8.7.3. Show that $\Lambda(z) = \lambda$ and that $z$ is immediate over $K_0$, without Corollary 8.7.5. Hint: $\nu(z - a) = \nu(t - a)$ for each $a \in K_0$, because $\nu(t - a) \le \lambda < \nu(z - t)$. For the second claim use the density of $K_0(z)$ and Lemma 8.2.2, part 2.
2. Find the places in the proof of Theorem 8.7.3 where the values must be real numbers. Hint: Lemma 8.2.2, part 4, and the archimedean property.
3. Show that the map $\sigma_y$ of Lemma 8.7.1 is an isometry: $\nu(\sigma_y(c) - \sigma_y(c')) = \nu(c - c')$. Show that it extends to an isometric homomorphism of fields $\hat\sigma_y \colon \Omega \to \Omega$. Show that $\hat\sigma_y$ is onto if $K_0(y)$ is dense in $\Omega$. Hint: apply the last claim of Lemma 8.7.1 to $c - c'$. A Cauchy sequence in $K_0(t)$ goes to a Cauchy sequence, and $\Omega$ is complete. For the last claim, the image of $\hat\sigma_y$ is complete, so it is closed, and it contains $K_0(y)$.
4. In Example 8.7.7, carry out the first Newton step of Lemma 8.7.2 with $y = z$ and $c = d = x_1^2t^p$. Show that $y^+ = z - x_1^2z^p = u_1$, and compute $\nu(y^+ - t)$. Hint: $\sigma_z(x_1^2t^p) = x_1^2z^p$.
5. In Example 8.7.7, show that $K_0(t)/K_0(z)$ is separable of degree $p$. Show also that $K_0(t)/K_0(t^p)$ is purely inseparable of degree $p$, and that Theorem 8.7.3 does not apply to $t^p$. Hint: $\nu(t^p - t) = \nu(t) = 2 - \sqrt{2} < 1 = \lambda$.
6. In the proof of Proposition 8.5.4, part 1, with $B = \lambda$, let $z_0 \in F^p(x)$, $b \notin F^p(x)$ and $n \in \mathbb{Z}^m$. Show that $z_0 + x^nb \notin F^p(x)$ for each $n$, and that $\nu(z_0 + x^nb - t_1) > \lambda$ when $\nu(z_0 - t_1) > \lambda$ and $w(n)$ is large. Then apply Corollary 8.7.5 to $z = z_0 + x^nb$. Hint: Lemma 8.5.2, part 2.

### Status

- Lemmas 8.7.1 and 8.7.2 and Theorem 8.7.3 are results of this project. The proofs are new in this text and follow the plan of the Lean proof in tamnd/singularity-lean#676 (box E5). We did not search the literature for these statements, and we do not claim that they are new. No second person has checked them, and no outside expert has read them.
- Proposition 8.7.9 is a result of this project, with an elementary proof from Theorem 8.7.3. It shows that the case $\nu(z - t) = \lambda$ is allowed. We do not claim that it is new.
- Corollary 8.7.5 and Proposition 8.7.6 are Theorem 3.57.5, parts 3 and 2, without the Krasner step. They depend on Theorem 8.5.3 and Proposition 8.5.4 (Theorem 3.57.5, part 1, and Lemma 3.57.2), and on Lemmas 8.2.2, 8.2.5 and 8.2.7.
- A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) checked each proof of this section as a referee and as a student, and it found no false step. It replaced the second proof of the choice of $z$ by a citation of Proposition 8.5.4, and the second proof that a closure is a field by a citation of Lemma 8.2.5, part 1. It proves $\Lambda(z) = \lambda$ once, in Corollary 8.7.5, part 2.
- The density part of Theorem 8.7.3, for $\Omega = F$ and $t = t_1 \in F$, is the named statement `Singularity.T4Assembly.PerturbationInClosure`, and it is proved in Lean (tamnd/singularity-lean#724, box E5). The density part for $t_1$ in a valued field over $F$ and $z \in F$ is proved in Lean too (tamnd/singularity-lean#768, box A4). The estimates of Lemma 8.7.1 are in Lean, and the Newton step of Lemma 8.7.2 is a part of this proof. Corollary 8.7.5 is in Lean in an existence form (box E6), and Proposition 8.7.6 is in Lean in a form for $t_1 \in F$. The transcendence of $z$, the general complete field $\Omega$ with $z \in \Omega$, Proposition 8.7.9 and the examples are not in Lean.

### Notes and references

The Newton iteration in a closed subfield is the method of Section 3.52, with the substitution of one element in place of the substitution of all generators. The iteration doubles the precision at each step, as the Newton method does.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and closures, through Section 8.2.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through fact (F3) of Section 7.2 and Lemma 3.55.5.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Theorem 8.6A, through fact (F3) of Section 7.2 and Lemma 3.55.5.
