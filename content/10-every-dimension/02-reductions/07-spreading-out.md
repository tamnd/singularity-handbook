---
title: "Spreading out"
nodes: [SG00000006, SG0000000C]
sources: [EGA4, Har, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Spreading out

This section treats sub-target G2.8, spreading out. A variety over a field $K$ that is finitely generated over a perfect field $k$ is the generic fibre of a variety over $k$ of larger dimension. So resolution over $k$ in the larger dimension gives resolution over $K$ (Theorem 2.7.1). The plan states G2.8 for all fields of finite $p$-degree, and it reaches them with a step that chooses a finitely generated subfield that contains a $p$-basis and the coefficients, with a separable extension above it. That step fails (Proposition 2.7.4). For a field of finite $p$-degree that is not finitely generated over a perfect field, such as $\mathbb{F}_p((x))$, the statement is open (Problem 2.7.5). G2.8 is not in Lean.

### Setting

In this section $p$ is a prime and all fields have characteristic $p$. As in the rest of the volume, a variety over a field $k$ is a reduced separated scheme of finite type over $k$, and a resolution is a resolution in the sense of Definition 0.2.1. For a field $k$ and $m \ge 0$ we write $\mathrm{Res}_k(m)$ for the statement: each variety over $k$ of dimension at most $m$ has a resolution. So $\mathrm{Res}(p, m)$ (Definition 0.1.1) is the statement that $\mathrm{Res}_k(m)$ holds for every field $k$ of characteristic $p$. The *$p$-degree* of a field $K$ is $[K : K^p]$, if it is finite. A *$p$-basis* of $K$ is a finite set $b \subseteq K$ such that the monomials $b^\alpha$ with $0 \le \alpha_i < p$ form a basis of $K$ over $K^p$.

### Fields finitely generated over a perfect field

**Theorem 2.7.1 (spreading out).** Let $k$ be a perfect field and let $K/k$ be a finitely generated field extension of transcendence degree $d$. Let $n \ge 0$. If $\mathrm{Res}_k(n + d)$ holds, then $\mathrm{Res}_K(n)$ holds.

Status: proved here, given the cited facts on limits of schemes.

Lean: not in Lean. The plan has no Lean file for G2.8.

*Proof.* Let $X$ be a variety over $K$ with $\dim X \le n$. Choose a domain $A$ of finite type over $k$ with $\operatorname{Frac}(A) = K$, and put $S = \operatorname{Spec} A$, with generic point $\eta$. Then $\operatorname{Spec} K$ is the limit of the affine open sets $\operatorname{Spec} A_f$ with $f \ne 0$. By [EGA4, 8.8.2 and 8.10.5] there are $f \ne 0$ and a separated scheme $\mathcal{X}$ of finite type over $A_f$ with $\mathcal{X} \times_{A_f} \operatorname{Spec} K \cong X$. Replace $A$ by $A_f$. We write $\mathcal{X}_\eta = \mathcal{X} \times_A \operatorname{Spec} K$ and identify it with $X$.

The generic fibre is a limit of open subsets of $\mathcal{X}$. So the points of $\mathcal{X}_\eta$ are the points of $\mathcal{X}$ over $\eta$, and the local rings of $\mathcal{X}_\eta$ are the local rings of $\mathcal{X}$ at these points. We use this fact four times.

Step 1 (reduced). The local rings of $X$ are reduced. So the closed immersion $(\mathcal{X}_{\mathrm{red}})_\eta \to \mathcal{X}_\eta$ is an isomorphism on all local rings, hence an isomorphism. Replace $\mathcal{X}$ by $\mathcal{X}_{\mathrm{red}}$.

Step 2 (no extra components). Let $C$ be an irreducible component of $\mathcal{X}$ whose generic point does not lie over $\eta$. Its image in $S$ is constructible and does not contain $\eta$, so its closure does not contain $\eta$: a constructible set that is dense in $S$ contains a dense open subset. There are finitely many such $C$. Replace $A$ by a localization $A_g$ with $g \ne 0$ so that $\operatorname{Spec} A_g$ misses the closures of all these images. Now the generic point of each component of $\mathcal{X}$ lies over $\eta$. The set of points over $\eta$ is closed under generization, so the generic points of the components of $\mathcal{X}$ are the generic points of the components of $X$.

Step 3 (dimension). Let $C$ be a component of $\mathcal{X}$ with generic point $c$. It is an integral scheme of finite type over $k$, so $\dim C = \operatorname{trdeg}_k \kappa(c)$ [Har, Chapter I, Theorem 1.8A]. The point $c$ is the generic point of a component $X_c$ of $X$, and $\kappa(c)$ is its function field over $K$. So $\operatorname{trdeg}_k \kappa(c) = \operatorname{trdeg}_K \kappa(c) + d = \dim X_c + d \le n + d$. The scheme $\mathcal{X}$ is separated over $A$, and $A$ is affine over $k$, so $\mathcal{X}$ is a variety over $k$ of dimension at most $n + d$.

Step 4 (resolve and restrict). By $\mathrm{Res}_k(n + d)$, $\mathcal{X}$ has a resolution $\pi \colon \mathcal{Y} \to \mathcal{X}$. Let $\pi_\eta \colon Y = \mathcal{Y}_\eta \to X$ be its generic fibre. The local rings of $Y$ are local rings of $\mathcal{Y}$, so $Y$ is regular. The morphism $\pi_\eta$ is proper, by base change. A point of $X$ is regular in $X$ if and only if it is regular in $\mathcal{X}$, so $\operatorname{Reg}(X) = \operatorname{Reg}(\mathcal{X}) \times_A \operatorname{Spec} K$, and $\pi_\eta$ is an isomorphism over $\operatorname{Reg}(X)$, by base change. Last, let $y$ be the generic point of a component of $Y$. A generization of $y$ in $\mathcal{Y}$ lies over a generization of $\eta$, that is over $\eta$, so it lies in $Y$ and equals $y$. So $y$ is a generic point of $\mathcal{Y}$, and it lies in the dense open set $\pi^{-1}(\operatorname{Reg}(\mathcal{X}))$. So the open set $\pi_\eta^{-1}(\operatorname{Reg}(X))$ contains each generic point of $Y$, and it is dense. Thus $\pi_\eta$ is a resolution of $X$. $\square$

**Corollary 2.7.2 (fields finitely generated over a perfect field).** Let $n \ge 0$. If $\mathrm{Res}_k(m)$ holds for every perfect field $k$ of characteristic $p$ and every $m \ge 0$, then $\mathrm{Res}_K(n)$ holds for every field $K$ that is finitely generated over a perfect subfield.

Status: proved here, given Theorem 2.7.1.

Lean: not in Lean.

*Proof.* Let $K$ be finitely generated over a perfect subfield $k$, of transcendence degree $d$. Apply Theorem 2.7.1 with $m = n + d$. $\square$

The hypothesis of Theorem 2.7.1 is in dimension $n + d$, not $n$. So spreading out does not reduce $\mathrm{Res}(p, n)$ to perfect fields dimension by dimension. Example 2.7.7 shows how the total space differs from $X$: it can be regular when $X$ is regular and not smooth, and it changes when the ground field changes.

### The step with a $p$-basis

The plan reaches a field $K$ of finite $p$-degree as follows. Choose a subfield $K_0 \subseteq K$, finitely generated over $\mathbb{F}_p$, that contains a $p$-basis of $K$ and the coefficients of the equations of $X$, such that $K/K_0$ is separable. Then $X = X_0 \times_{K_0} \operatorname{Spec} K$ for a variety $X_0$ over $K_0$, a resolution of $X_0$ exists by Corollary 2.7.2, given its hypothesis, and its base change to $K$ is regular because $K/K_0$ is separable. We show that such a $K_0$ need not exist. We need four facts.

**Lemma 2.7.3 ($p$-degrees).**

1. Let $k$ be a perfect field and let $L/k$ be finitely generated of transcendence degree $r$. Then $[L : L^p] = p^r$.
2. Let $L \subseteq K$ be fields with $K/L$ separable. If $[L : L^p]$ is finite, then $[L : L^p] \le [K : K^p]$.
3. The field $K = \mathbb{F}_p((x))$ has $[K : K^p] = p$, with $p$-basis $\{x\}$.
4. There is an element $y \in \mathbb{F}_p((x))$ that is transcendental over $\mathbb{F}_p(x)$.

Status: proved here, elementary, given the criterion of MacLane for separable extensions [Lan02, Chapter VIII, Section 4].

Lean: not in Lean.

*Proof.* Part 1. Choose a transcendence basis $T = (t_1, \dots, t_r)$ of $L/k$. Then $L$ is finite over $k(T)$, because it is finitely generated and algebraic over it. The Frobenius map $a \mapsto a^p$ is an isomorphism of fields $L \to L^p$, and it maps $k(T)$ onto $k^p(T^p) = k(T^p)$, because $k$ is perfect. So $[L^p : k(T^p)] = [L : k(T)]$. Also $[k(T) : k(T^p)] = p^r$, with basis the monomials $T^\alpha$, $0 \le \alpha_i < p$. Since $k(T^p) \subseteq L^p \subseteq L$, we get $[L : L^p] = [L : k(T^p)] / [L^p : k(T^p)] = [L : k(T)] p^r / [L : k(T)] = p^r$. No separability is used.

Part 2. Work in an algebraic closure $\Omega$ of $K$. By the criterion of MacLane [Lan02, Chapter VIII, Section 4], $K/L$ is separable if and only if $K$ and $L^{1/p}$ are linearly disjoint over $L$. The Frobenius map is an automorphism of $\Omega$, so it preserves linear disjointness. It maps $K$, $L^{1/p}$ and $L$ to $K^p$, $L$ and $L^p$. So $K^p$ and $L$ are linearly disjoint over $L^p$. Thus a basis of $L$ over $L^p$ stays linearly independent over $K^p$, and it lies in $K$. So $[K : K^p] \ge [L : L^p]$.

Part 3. We have $K^p = \mathbb{F}_p((x^p))$. Sort the terms of a series by the residue of the exponent modulo $p$. This writes it in one way as $\sum_{i=0}^{p-1} x^i g_i$ with $g_i \in K^p$. So $1, x, \dots, x^{p-1}$ is a basis of $K$ over $K^p$.

Part 4. The algebraic closure of $\mathbb{F}_p(x)$ in $K$ is countable, and $K$ is uncountable. $\square$

**Proposition 2.7.4 (the step with a $p$-basis fails).** Let $K = \mathbb{F}_p((x))$ and let $y \in K$ be transcendental over $\mathbb{F}_p(x)$. There is no subfield $K_0 \subseteq K$, finitely generated over $\mathbb{F}_p$, with $x, y \in K_0$ and $K/K_0$ separable.

Status: proved here, elementary, given Lemma 2.7.3. Remark 7.4.12 gives the same degree count.

Lean: not in Lean.

*Proof.* Suppose that $K_0$ is such a field. It is finitely generated over the perfect field $\mathbb{F}_p$, and its transcendence degree $r$ is at least 2, because $x$ and $y$ are algebraically independent. By Lemma 2.7.3, part 1, $[K_0 : K_0^p] = p^r \ge p^2$. By part 2, $[K : K^p] \ge p^2$. This contradicts part 3. $\square$

So the step of the plan fails for each variety over $\mathbb{F}_p((x))$ whose equations have the coefficients $x$ and $y$, for example the curve $v^2 = u^3 + x u + y$, if one asks $K_0$ to contain these coefficients. We did not prove that such a curve has no model over a smaller field with a separable extension above it, so the proposition shows that the step fails as stated, not that every form of it fails. One coefficient is not enough for a counterexample: if $y \notin K^p$, then $\{y\}$ is a $p$-basis of $K$ and $K/\mathbb{F}_p(y)$ is separable (Exercise 2). The field $K$ itself is not finitely generated over a perfect subfield: its largest perfect subfield is $\bigcap_m K^{p^m} = \mathbb{F}_p$, and $K$ is uncountable. So Theorem 2.7.1 does not apply to $K$.

**Problem 2.7.5 (fields of finite $p$-degree).** Let $K$ be a field of finite $p$-degree, and let $n \ge 0$. Does $\mathrm{Res}_k(m)$ for all perfect fields $k$ of characteristic $p$ and all $m \ge 0$ imply $\mathrm{Res}_K(n)$? The first open case is $K = \mathbb{F}_p((x))$.

Status: open. The plan records G2.8 for fields of finite $p$-degree with the status [U]. Its proof uses the step of Proposition 2.7.4, so this handbook does not accept it.

Lean: not in Lean.

**Remark 2.7.6 (spreading out over a smooth algebra).** Remark 7.4.12 records a second way, and the plan names it in sub-target G7.4. Let $b$ be a $p$-basis of $K$. Then $K/\mathbb{F}_p(b)$ is separable, so by the theorem of Popescu on general Néron desingularization, $K$ is a filtered colimit of smooth $\mathbb{F}_p(b)$-algebras $B$. One spreads $X$ out to a scheme $\mathcal{X}_B$ of finite type over some $B$ and resolves $\mathcal{X}_B$. We do not see how to finish. The map $B \to K$ need not be injective. So $\operatorname{Spec} K$ maps to a point $q$ of $\operatorname{Spec} B$ that need not be the generic point, $X$ is the base change of the fibre of $\mathcal{X}_B$ over $q$ along $\kappa(q) \to K$, and the local rings of $X$ are not local rings of $\mathcal{X}_B$. A resolution of $\mathcal{X}_B$ need not restrict to a resolution of a fibre that is not generic, and the base change along $\kappa(q) \to K$ need not keep regularity. Also the dimension of $\mathcal{X}_B$ can be as large as $n + \dim B$. This way is not proved, and Problem 2.7.5 stays open.

### Worked example

**Example 2.7.7 (a regular curve with a smooth total space).** Let $K = \mathbb{F}_p(t)$ and $X = V(y^p - x^{p+1} - t) \subseteq \mathbb{A}^2_K$, the curve of Example 0.2.8. It is regular and it is not smooth over $K$. Take $k = \mathbb{F}_p$, $d = 1$ and $A = \mathbb{F}_p[t]$. The total space is $\mathcal{X} = \operatorname{Spec} \mathbb{F}_p[t, x, y]/(y^p - x^{p+1} - t)$. The relation gives $t = y^p - x^{p+1}$, so $\mathcal{X} \cong \operatorname{Spec} \mathbb{F}_p[x, y] = \mathbb{A}^2_{\mathbb{F}_p}$, which is smooth over $\mathbb{F}_p$. The identity of $\mathcal{X}$ is a resolution, and its generic fibre is the identity of $X$, as in Theorem 2.7.1. The morphism $\mathcal{X} \to \operatorname{Spec} A$ is not smooth: over the closure $\bar{\mathbb{F}}_p$ each fibre $y^p - x^{p+1} = c$ has a singular point at $x = 0$, $y = c^{1/p}$. So the regularity of $X$ comes from the total space, not from the morphism to $S$. Now let $K' = K(s)$ with $s^p = t$. It is finitely generated over $\mathbb{F}_p$ of transcendence degree 1, and $K'/K$ is not separable. The curve $X_{K'}$ is singular (Example 0.2.8). Its total space over $\mathbb{F}_p[s]$ is $\operatorname{Spec} \mathbb{F}_p[s, x, y]/((y - s)^p - x^{p+1})$, which is the product of the cusp $w^p = x^{p+1}$ with the line, with $w = y - s$. It is singular along $x = w = 0$, and Theorem 2.7.1 asks for its resolution.

### Exercises

1. Let $k$ be perfect and $T = (t_1, \dots, t_r)$. Show directly that the monomials $T^\alpha$ with $0 \le \alpha_i < p$ form a basis of $k(T)$ over $k(T)^p$.
2. Let $K$ be a field of characteristic $p$ and let $y \in K \setminus K^p$. Show that $K/\mathbb{F}_p(y)$ is separable. Hint: $K \otimes_{\mathbb{F}_p(y)} \mathbb{F}_p(y^{1/p}) \cong K[T]/(T^p - y)$.
3. Show that the largest perfect subfield of $\mathbb{F}_p((x))$ is $\mathbb{F}_p$.
4. Check the claims of Example 2.7.7: $\mathcal{X} \cong \mathbb{A}^2_{\mathbb{F}_p}$, the fibres over the closed points of $S$ are singular over $\bar{\mathbb{F}}_p$, and $X$ is not smooth over $K$.
5. In the proof of Theorem 2.7.1, show that Step 2 is needed. Give a scheme $\mathcal{X}$ of finite type over $A$ with generic fibre $X$ and with a component over a closed point of $S$ of dimension larger than $n + d$.

### Status

- Theorem 2.7.1 and Corollary 2.7.2 (G2.8 for fields finitely generated over a perfect field) are proved, given the cited facts on limits of schemes.
- Lemma 2.7.3 and Proposition 2.7.4 are proved. So the step of the plan with a $p$-basis fails as stated.
- G2.8 for fields of finite $p$-degree (Problem 2.7.5) is open. The way through a smooth algebra (Remark 2.7.6) is not proved.
- G2.8 is not in Lean.

### Notes and references

- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: 8.8.2 and 8.10.5 (schemes of finite presentation and their properties over a limit).
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter I, Theorem 1.8A (dimension and transcendence degree).
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer (2002). Used: Chapter VIII, Section 4 (separable extensions and the criterion of MacLane).
- D. Popescu, General Néron desingularization and approximation, Nagoya Math. J. 104 (1986), 85-115. Named in Remark 2.7.6. No proof of this section uses it.
- The plan: Volume 10 outline, Section 2.8 and sub-target G7.4.
