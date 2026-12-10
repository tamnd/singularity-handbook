---
title: Results in all dimensions and the defect
nodes: [SG0000001E, SG0000001G]
sources: [KK05, Cut20, Tem13, Kuh-book, Kuh16, Kuh10, CM17, Hau10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Results in all dimensions and the defect

Two results on local uniformization hold in all dimensions and in each characteristic. The first one is for a special class of valuations, and the second one allows a purely inseparable extension of the function field. In this section we state them, and we explain why the general case is hard. The proofs are not in this volume.

### Abhyankar valuations

**Theorem 4.2.1 (Knaf-Kuhlmann, Cutkosky).** Let $K/k$ be a function field over a field $k$ of any characteristic. Each Abhyankar valuation of $K/k$ has local uniformization.

Node: SG0000001E · Lean: `Singularity.localUniformization_abhyankar_holds` (the proof of the statement `Singularity.localUniformization_abhyankar`)

Knaf and Kuhlmann prove this when $Kv/k$ is separable [KK05]. Cutkosky proves it without this condition, with a different method that follows Zariski and Abhyankar [Cut20]. Abhyankar valuations are defined in Definition 2.2.3.

The Lean statement `Singularity.localUniformization_abhyankar` is the form of [KK05]. It asks that $Kv$ is separably generated over $k$. This is the same as separable, because $Kv$ is finitely generated over $k$ for an Abhyankar valuation (Corollary 2.2.4). An Abhyankar valuation is `Singularity.IsAbhyankarValuation`, the equality in the Lean statement of Theorem 2.1.5. Knaf and Kuhlmann give a smooth center, and the Lean statement asks only for a regular center. The library proves the Lean statement in every characteristic, as `Singularity.localUniformization_abhyankar_holds`.

The rest of this subsection is a heuristic. It explains the idea of [KK05], and it is not a proof. Let $v$ be an Abhyankar valuation of $K/k$ with rational rank $r$, and let $s = \operatorname{trdeg}(Kv/k)$. By Corollary 2.2.4 the value group is $\mathbb{Z}^r$, and the residue field is finitely generated over $k$. Choose $x_1, \dots, x_r$ and $y_1, \dots, y_s$ as in Theorem 2.1.4, and let $K_0 = k(x_1, \dots, x_r, y_1, \dots, y_s)$. By the proof of Theorem 2.2.2, the extension $K/K_0$ is finite. By Lemma 2.1.2, the restriction of $v$ to $K_0$ is the monomial valuation of Lemma 1.6.1 with the weight $\gamma_i = v(x_i)$ on $x_i$ and the weight 0 on each $y_j$. We can replace $x_i$ by $x_i^{-1}$ if $\gamma_i < 0$. Then the restriction has a center on the affine space with the coordinates $x_i$ and $y_j$, and this center is a regular point. So for $K_0$ the problem is easy. The difficulty is the finite extension $K/K_0$. The restriction of $v$ to $K_0$ is again an Abhyankar valuation. By the generalized stability theorem of Kuhlmann (Section 2.2), $(K_0, v)$ is a defectless field. So $\sum_i e_if_i = [K : K_0]$, with the sum over the extensions of the restriction to $K$, and the value groups and the residue fields control the extension $K/K_0$.

### Purely inseparable extensions

**Theorem 4.2.2 (Temkin).** Let $K/k$ be a function field, let $v$ be a valuation of $K/k$, and let $S$ be a finite subset of $\mathcal{O}_v$. Then there is a finite purely inseparable extension $L/K$ such that the extension $w$ of $v$ to $L$ has a regular center on an affine model of $L/k$ that contains $S$, in the sense of Proposition 4.1.6.

Node: SG0000001G · Lean: `Singularity.localUniformization_inseparable` (the statement only)

This is the main theorem of [Tem13]. The extension of $v$ to $L$ is unique, because $L/K$ is purely inseparable: if $z^{p^n} \in K$, then $w(z) = v(z^{p^n})/p^n$ for each extension $w$. Volume 6, Lemma 2.1.5 proves this uniqueness for valuation rings, and the Lean library has it as `Singularity.existsUnique_valuationSubring_comap_eq`. The paper [Tem13] gives the precise form of the statement. Temkin works with relative forms of the Zariski-Riemann space (Section 1.5). In characteristic 0 the theorem is Theorem 4.1.3, because then $L = K$.

In [Tem13] the extension $L$ depends on the model. For this reason Theorem 4.2.2 and the Lean statement `Singularity.localUniformization_inseparable` take the finite subset $S$ of $\mathcal{O}_v$ first, and the extension $L$ depends on $S$. With one $L$ for all finite sets, the statement would be stronger than the theorem of Temkin.

The theorem does not say that a purely inseparable extension removes the defect. A purely inseparable extension can even create a defect. Use the notation of Section 3.2. By Lemma 3.2.4 with $m = 0$, the extension $K_0(\vartheta)/K_0$ has $e = p$, so it has no defect. The perfect hull $K$ is a purely inseparable extension of $K_0$, and by Proposition 3.2.5 the extension $K(\vartheta)/K$ has defect $p$.

### Why defect is the obstruction

This subsection is a heuristic. It describes a common pattern of the proofs, and it does not state a theorem. The proofs of local uniformization in low dimension follow this pattern. One writes $K$ as a finite extension of a subfield $K_0 = K'(x)$, where $K'$ has smaller transcendence degree, and one uses induction on the transcendence degree. In the simplest case $K = K_0(z)$, and $z$ is a root of a polynomial over $K_0$. Then one changes the coordinate $z$ to $z - a$ with $a \in K_0$ such that the value $v(z - a)$ is as large as possible, and one reads the new value or the new residue. After a pass to the henselization, the degree of the extension is $d \cdot e \cdot f$ (Section 3.2). The factor $e$ is seen by the value group and the factor $f$ by the residue field. The factor $d$ is seen by neither.

The best approximation exists when there is no defect.

**Corollary 4.2.3.** Let $(K, v)$ be a henselian valued field with $\operatorname{char} Kv = 0$, let $L/K$ be a finite extension, and let $w$ be the extension of $v$ to $L$. Then for each $z \in L \setminus K$ the set $w(z - K)$ has a largest element.

Lean: `Singularity.exists_forall_valuation_sub_le_of_eq_pow_mul` (with the conclusion of Theorem 3.1.4 and the families as hypotheses). Theorem 3.1.4 is in Lean for each henselian valued field, `Singularity.finrank_eq_pow_mul_ramificationIndex_mul_inertiaDegree`, but the corollary is not yet derived from it.

*Proof.* By Corollary 3.2.2, $d(L/K) = 1$, so $ef = [L : K]$. Proposition 3.2.3 gives the largest element. $\square$

In residue characteristic $p$ this fails. In Proposition 3.2.5 the values $w(\vartheta - s_m)$ increase with $m$, and no $a \in K$ gives the largest value. A change of coordinates cannot reach a best position, and the simple induction above gets stuck. This is one reason why local uniformization is known in characteristic 0 in all dimensions, but in characteristic $p$ only in dimension at most 3 and in the cases of Theorems 4.2.1 and 4.2.2. Abhyankar in dimension 2 and Cossart and Piltant in dimension 3 deal with the defect by a detailed analysis of the equations.

Several results make this precise. The *tame* valued fields are defectless, and Kuhlmann studies their algebra and model theory [Kuh16]. His book draft gives the theory of defect extensions [Kuh-book]. Cutkosky and Mourtada show that, in their setting, the defect of the extensions that come from projections is the only obstruction to the method of projections [CM17]. The survey [Hau10] explains how the invariants of characteristic 0 fail in characteristic $p$.

### Exercises

1. *A purely inseparable extension without defect.* Let $p$ be a prime, let $K = \mathbb{F}_p(x, y)$, and let $v$ be the monomial valuation of Example 2.1.8 over $\mathbb{F}_p$, with $v(x) = 1$ and $v(y) = \sqrt{2}$. Let $L = K(x^{1/p})$, and let $w$ be the extension of $v$ to $L$. (a) Show that $[L : K] = p$, that $e = p$ and $f = 1$, so $ef = [L : K]$. (b) Show that $L$ is a field of rational functions in two variables over $\mathbb{F}_p$, and that $w$ is a monomial valuation of $L$. Hint: for (a), the polynomial $X^p - x$ is irreducible over $K$ by the criterion of Eisenstein with the prime element $x$ of $\mathbb{F}_p[x, y]$. The value $w(x^{1/p}) = 1/p$ is not in $\Gamma_v = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, so $e \ge p$, and Corollary 2.1.3 gives $ef \le p$. For (b), $L = \mathbb{F}_p(x^{1/p}, y)$, with the weights $1/p$ and $\sqrt{2}$. So a purely inseparable extension can be harmless, and local uniformization of $w$ follows from Volume 5, Corollary 1.2.8. Compare with the end of the subsection on Theorem 4.2.2, where a purely inseparable extension creates a defect.
2. *Which result applies.* (a) Show the converse of Proposition 4.1.8, part 2: if $\mathcal{O}_v$ is essentially of finite type over $k$, then $\operatorname{trdeg}_k K \le \operatorname{trdeg}_k \kappa_v + 1$. (b) For each of the valuations of Examples 2.1.8, 2.1.9 and 2.1.10, decide whether Theorem 4.2.1 applies and whether Proposition 4.1.8 applies. Hint: for (a), the proof of Proposition 4.1.8, part 1, gives an affine model $A$ with $\mathcal{O}_v = A_\mathfrak{p}$, where $\mathfrak{p}$ is the center of $v$, and it shows that $\mathcal{O}_v$ is a field or a discrete valuation ring. Apply Corollary 2.3.4 with $X = \operatorname{Spec} A$ and $R = \mathcal{O}_v$. Then $\kappa = Kv$, and the formula gives $\operatorname{trdeg}_k K - \operatorname{trdeg}_k Kv = \dim R \le 1$. For (b), Example 2.1.8 is an Abhyankar valuation with $Kv = k$, so only Theorem 4.2.1 applies. Example 2.1.9 is divisorial, so both apply. Example 2.1.10 has $\Gamma_v = \mathbb{Z}$ and $Kv = k$, so it is not an Abhyankar valuation, and by (a) neither result applies. All three are valuations of $k(x, y)$, so Volume 5, Corollary 1.2.8, gives local uniformization for each of them.

### Where to go next

This volume proves local uniformization only in the easy cases of Propositions 4.1.7 and 4.1.8. Volume 5 proves local uniformization for the valuations of $k(x, y)$, for surfaces in characteristic 0 with a finitely generated value group, and for monomial valuations, and it proves the theorem of Knaf and Kuhlmann up to cited inputs. It explains the theorems of Zariski, Abhyankar and Temkin with references. Volume 9, Section 2.2, gives the failure of the methods of characteristic 0, with the Artin-Schreier example of Section 3.2. Volume 9, Section 2.3, gives the two open steps of the route of valuations in dimension 4: local uniformization (Conjecture 2.3.1) and patching (Conjecture 2.3.2).
