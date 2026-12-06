---
title: "Discrete valuations and the uniform level"
nodes: [SG0000001H]
sources: [Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Discrete valuations and the uniform level

Section 14.39 leaves three questions open for valuations of rank one: the statement $(\mathrm{Pt})$ for the reduced type, the passage of punctual uniformization from a model to its punctual blow-ups, and a uniform finite level when $k_\nu$ is infinite over $k$ (Remark 14.39.12). This section answers the three questions for the valuations whose value group is isomorphic to $\mathbb{Z}$. It also gives a sufficient condition for valuations of rank one that are not discrete. The results are these.

1. Let $\mu$ have rank one, let $R$ be a Noetherian local domain dominated by $\mu$, and let $\delta_i$ be the smallest value of $\mu$ on the maximal ideal of the $i$-th ring of the quadratic sequence of $R$ along $\mu$. If $\sum_i \delta_i$ diverges, then the quadratic sequence reaches $\mathcal{O}_\mu$. For a discrete valuation the sum always diverges (Lemma 14.40.1). The converse is false (Example 14.40.9), and for the valuation of Shannon the sum converges (Example 14.40.10).
2. Assume that $\mu$ has rank one and has one affine model whose local ring at the center is regular and whose quadratic sequence reaches $\mathcal{O}_\mu$. Then $\mu$ is punctually uniformized at each affine model, $\mathrm{PLU}(C)$ holds for each affine model $C$, and $\mu$ has local uniformization. So punctual uniformization passes from a model to its punctual blow-ups. For a discrete valuation one regular center is enough (Proposition 14.40.2).
3. Each instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$ in which $\nu$ has rank one and $\Gamma \cong \mathbb{Z}$ holds, for each $n$ and each perfect field $k$, also when $k_\nu$ is infinite over $k$. More generally an instance with $\nu$ of rank one holds when $\nu_1$ has one model as in point 2 (Theorem 14.40.3). For a discrete valuation the fixed level $k_1$ works at every model, so no uniform level in the sense of Theorem 14.39.11, part 4, is needed: if $\nu_s$ has local uniformization over $k_s$, then $\nu$ has local uniformization over $k$ (Corollary 14.40.4).
4. A valuation of rank one with $d = 0$ and $\kappa_\nu$ infinite over $k$ is not in the complete case and has $r \le n - 1$. For $n = 4$ it is of reduced type (Proposition 14.40.5). So, for $n = 4$, the discrete valuations with $d = 0$ and $\kappa_\nu$ infinite over $k$ are valuations of reduced type, and they are exactly the discrete valuations of reduced type to which Remark 14.39.12 applies. Example 14.28.4 is one of them. For each discrete valuation of reduced type, the instances of $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ hold, $(\mathrm{Pt})(C)$ holds at each affine model, and $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ with $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ gives local uniformization (Corollary 14.40.6).

The proofs are short. Point 1 is the argument of [HLOST, Corollary 3.9], written with the sum of the values. Points 2 and 3 combine it with Sections 14.38 and 14.39. The section does not prove $(\mathrm{Pt})$ for the valuations of reduced type that are not discrete, that is, for rational rank $1$ with a value group that is not finitely generated, and for rational rank $2$ or $3$. It does not prove local uniformization of a discrete valuation of reduced type: by point 2 that needs one regular center, and we do not know how to find one in general. It does not prove the rational descent for discrete valuations. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$, kernel G, kernel K3, kernel P, Target T0 and $\mathrm{Res}(p, 4)$ stay open.

### The setting

We keep the setting of Section 14.39. In the general statements, $K$ is a field, $E/K$ is a function field, and $\mu$ is a valuation of $E/K$. Affine models, centers, punctual ideals, punctual local rings, the phrase "punctually uniformized at $C$", $\mathrm{PLU}(C)$, fact (A) and the intermediate ring lemma are as in Section 14.39. For the descent we keep the setting of Section 14.38: $p$ is a prime, $k$ is a perfect field of characteristic $p$, $F/k$ is a function field of transcendence degree $n$, $k$ is algebraically closed in $F$, and $\nu$ is a valuation of $F/k$ with value group $\Gamma$, residue field $\kappa_\nu$, rational rank $r$ and residue transcendence degree $d$. The field $k_\nu$ is the algebraic closure of $k$ in $\kappa_\nu$. For an extension $\nu^\infty$ of $\nu$ to $F[\bar k]$, the fields $k_s$, $F_s$ and the valuation $\nu_s$ are as in Definition 14.20.4. Split data and the residue condition are as in Definition 14.13.9, part 2, and Definition 14.38.2, part 1.

As in Section 14.39, rank one allows the trivial valuation, so we say "nontrivial" when it is needed. A valuation $\mu$ is *discrete* if $\Gamma_\mu \cong \mathbb{Z}$. Then $\mu$ is nontrivial of rank one, and we normalize it so that $\mu(E^\times) = \mathbb{Z}$.

Let $R$ be a Noetherian local domain with fraction field $E$ and maximal ideal $\mathfrak{m}_R \ne 0$, dominated by $\mu$, that is, $R \subseteq \mathcal{O}_\mu$ and $\mathfrak{m}_R = \mathfrak{m}_\mu \cap R$. The *quadratic sequence* of $R$ along $\mu$ is $R_0 = R$ and $R_{i+1} = \mathcal{O}(R_i, \mathfrak{m}_i, \mu)$, where $\mathfrak{m}_i$ is the maximal ideal of $R_i$, as in Lemma 14.39.2, part 2. If $x_i \in \mathfrak{m}_i$ is $\mu$-minimal, then $R_{i+1}$ is the localization of $R_i[\mathfrak{m}_i/x_i]$ at the center of $\mu$ (Lemma 14.13.5, parts 1 and 3). So $R_{i+1}$ is a Noetherian local domain with fraction field $E$, dominated by $\mu$, and $R_i \subseteq R_{i+1}$ with $\mathfrak{m}_i \subseteq \mathfrak{m}_{i+1}$. In particular $\mathfrak{m}_i \ne 0$. We put
$$\delta_i = \mu(x_i) = \min\{\mu(x) : x \in \mathfrak{m}_i\} > 0.$$
We say that the quadratic sequence *reaches* $\mathcal{O}_\mu$ if $\bigcup_i R_i = \mathcal{O}_\mu$. For an affine model $B$ with center $\mathfrak{b} \ne 0$, the quadratic sequence of $B$ means the quadratic sequence of $B_{\mathfrak{b}}$.

### Quadratic sequences with a divergent sum

**Lemma 14.40.1 (quadratic sequences with a divergent sum).** Let $\mu$ have rank one, and let $R$, $(R_i)$ and $(\delta_i)$ be as in the setting.

1. Let $j \ge 0$, let $z \in \mathcal{O}_\mu$, and write $z = g/f$ with $f, g \in R_j$ and $f \ne 0$. If $l \ge j$ and $\sum_{i=j}^{l-1}\delta_i \ge \mu(f)$, then $z \in R_l$.
2. If $\sum_{i \ge 0}\delta_i = \infty$, then the quadratic sequence of $R$ reaches $\mathcal{O}_\mu$.
3. Let $\mu$ be discrete. Then $\delta_i \ge 1$ for each $i$, and the quadratic sequence of $R$ reaches $\mathcal{O}_\mu$. More precisely, if $z \in \mathcal{O}_\mu$ and $z = g/f$ with $f, g \in R$ and $f \ne 0$, then $z \in R_{\mu(f)}$. Here $\mu(f) \in \mathbb{N}$ is computed with the normalization $\mu(E^\times) = \mathbb{Z}$.
4. If $R$ is regular, then each $R_i$ is regular.

Status: proved here, given Lemma 14.13.5. Part 4 is from the proof of Corollary 14.39.7, part 1, which uses Volume 1, Theorem 1.10.6, and [Mat, Theorem 19.3]. Part 3 is the argument of [HLOST, Corollary 3.9].

Lean: not in Lean.

*Proof.* 1. We prove by induction on $m \ge j$: either $z \in R_m$, or $z = g_m/f_m$ with $f_m, g_m \in R_m$ and $\mu(f_m) = \mu(f) - \sum_{i=j}^{m-1}\delta_i$. For $m = j$ take $f_j = f$ and $g_j = g$. Assume the claim for $m$, and assume $z \notin R_m$. Then $f_m$ is not a unit of $R_m$, so $f_m \in \mathfrak{m}_m$. Also $\mu(g_m) = \mu(z) + \mu(f_m) \ge \mu(f_m) > 0$, so $g_m \in \mathfrak{m}_\mu \cap R_m = \mathfrak{m}_m$. Put $f_{m+1} = f_m/x_m$ and $g_{m+1} = g_m/x_m$. They lie in $R_m[\mathfrak{m}_m/x_m] \subseteq R_{m+1}$, $z = g_{m+1}/f_{m+1}$, and $\mu(f_{m+1}) = \mu(f_m) - \delta_m$. This proves the claim. Now let $l$ be as in part 1, and assume $z \notin R_l$. Then $z = g_l/f_l$ with $f_l \in R_l$ and $\mu(f_l) = \mu(f) - \sum_{i=j}^{l-1}\delta_i \le 0$. Since $f_l \in R_l \subseteq \mathcal{O}_\mu$, we get $\mu(f_l) = 0$, so $f_l \notin \mathfrak{m}_\mu \cap R_l = \mathfrak{m}_l$. So $f_l$ is a unit of $R_l$ and $z \in R_l$. This is a contradiction.

2. Let $z \in \mathcal{O}_\mu$. Since $E$ is the fraction field of $R$, we can write $z = g/f$ with $f, g \in R$ and $f \ne 0$. Since the sum diverges, there is an $l$ with $\sum_{i=0}^{l-1}\delta_i \ge \mu(f)$. Part 1 with $j = 0$ gives $z \in R_l$.

3. Each $\delta_i$ is a positive element of $\mu(E^\times) = \mathbb{Z}$, so $\delta_i \ge 1$. Then $\sum_{i=0}^{l-1}\delta_i \ge l$, so the sum diverges, and part 2 applies. Let $z \in \mathcal{O}_\mu$ and $z = g/f$ as in part 3. Part 1 with $j = 0$ and $l = \mu(f)$ gives $z \in R_{\mu(f)}$. The hypothesis $z \in \mathcal{O}_\mu$ is needed: for $z = 1/f$ with $f \in \mathfrak{m}_R$ nonzero, $z$ is not in $\mathcal{O}_\mu$, so it lies in no $R_i$.

4. The proof of Corollary 14.39.7, part 1, shows that each $R_i$ is regular when $R_0$ is regular. $\square$

Part 2 has no converse: Example 14.40.9 gives a quadratic sequence that reaches $\mathcal{O}_\mu$ with a convergent sum. The quadratic sequence of a regular local ring of dimension $2$ that is essentially of finite type over a field always reaches $\mathcal{O}_\mu$ (Volume 5, Theorem 1.2.6, used in Corollary 14.39.7, part 3). In dimension $3$ it need not, also in rank one (Example 14.39.14), and then the sum converges by part 2 (Example 14.40.10). We did not check an example in higher dimension, as in Section 14.39.

### One good model gives all models

**Proposition 14.40.2 (one good model gives all models).** Let $\mu$ be a nontrivial valuation of $E/K$ of rank one. Assume condition (Q): there is an affine model $B$ of $\mu$ over $K$, with center $\mathfrak{b}$, such that $B_{\mathfrak{b}}$ is regular and the quadratic sequence of $B_{\mathfrak{b}}$ along $\mu$ reaches $\mathcal{O}_\mu$.

1. Each affine model $C$ lies in an affine model $B'$ such that the local ring of $B'$ at its center is a ring $R_i$ of the quadratic sequence of $B_{\mathfrak{b}}$, and $\mathrm{PLU}(B')$ holds.
2. $\mathrm{PLU}(C)$ holds for each affine model $C$, and $\mu$ is punctually uniformized at each affine model $C$.
3. Punctual uniformization passes to punctual blow-ups: for each affine model $C$, each punctual ideal $J$ of $C$ and each $\mu$-minimal $f \in J$, the valuation $\mu$ is punctually uniformized at $C[J/f]$.
4. $\mu$ has local uniformization over $K$, and the statement $(\mathrm{Pt})(C)$ of Corollary 14.38.7, part 2, read for $\mu$ over $K$, holds at each affine model $C$.
5. If $\mu$ is discrete and some affine model $B$ of $\mu$ over $K$ has a regular local ring at its center, then (Q) holds for this $B$, so parts 1 to 4 hold.

Status: proved here, given Lemma 14.40.1, Lemma 14.13.5, Lemma 14.39.2, Theorem 14.39.6 and Corollary 14.39.7.

Lean: not in Lean.

*Proof.* The valuation $\mu$ is not trivial, so $\mathfrak{b} \ne 0$ by the remark after fact (A) in Section 14.39.

1. Let $c_1, \dots, c_m$ generate $C$ as a $K$-algebra. The rings $R_i$ increase and their union is $\mathcal{O}_\mu$, so there is an $i$ with $c_1, \dots, c_m \in R_i$. By Lemma 14.39.2, part 2, $R_i = \mathcal{O}(B, J_i, \mu)$ for a punctual ideal $J_i$ of $B$, and $R_i$ is regular. Let $f_i \in J_i$ be $\mu$-minimal, and put $B_i = B[J_i/f_i]$. It is a finitely generated $K$-algebra with fraction field $E$, it lies in $\mathcal{O}_\mu$ by Lemma 14.13.5, part 1, and its local ring at its center is $R_i$. Put $B' = B_i[c_1, \dots, c_m]$. Then $C \subseteq B'$ and $B_i \subseteq B' \subseteq R_i$, so by the intermediate ring lemma the local ring of $B'$ at its center is $R_i$. The quadratic sequence of $R_i$ along $\mu$ is $R_i, R_{i+1}, \dots$, and its union is $\mathcal{O}_\mu$. Corollary 14.39.7, part 1, applied to $B'$, gives $\mathrm{PLU}(B')$.

2. Let $C_0$ be an affine model. By part 1, statement 3 of Theorem 14.39.6, part 3, holds for $C_0$. So statements 1 and 2 hold: $\mu$ is punctually uniformized at each affine model $C \supseteq C_0$, and $\mathrm{PLU}(C)$ holds for each such $C$. Take $C_0 = C$.

3. The chart $C[J/f]$ is an affine model by Lemma 14.13.5, part 1. Part 2 applies to it.

4. Let $Z \subseteq \mathcal{O}_\mu$ be finite, and let $C_0$ be an affine model. One exists, as in the proof of Corollary 14.38.7, part 1. Put $C = C_0[Z]$. By $\mathrm{PLU}(C)$ there is a punctual ideal $L$ of $C$ with $\mathcal{O}(C, L, \mu)$ regular and containing $Z$. For a $\mu$-minimal $l \in L$, the chart $C[L/l]$ is an affine model that contains $Z$, and its local ring at its center is $\mathcal{O}(C, L, \mu)$, which is regular. The statement $(\mathrm{Pt})(C)$ asks that $\mu$ be punctually uniformized at $C$ when $\mu$ has a uniformizing model that contains $C$. Part 2 gives this without the hypothesis.

5. The ring $B_{\mathfrak{b}}$ is a Noetherian local domain with fraction field $E$, dominated by $\mu$, with $\mathfrak{b}B_{\mathfrak{b}} \ne 0$. Lemma 14.40.1, part 3, shows that its quadratic sequence reaches $\mathcal{O}_\mu$. $\square$

Part 3 answers the second question of Remark 14.39.12 for the valuations with (Q), and in particular for the discrete valuations with one regular center. Part 5 is the known fact that a discrete valuation of rank one has local uniformization as soon as it has one regular center, in the punctual form. We do not claim that part 5 is new. Part 5 also shows that the last sentence of item 1 of "What stays open" in Section 14.39 does not apply to the discrete valuations with one regular center: for them a model whose quadratic sequence reaches $\mathcal{O}_\nu$ exists in each dimension.

### The split descent for discrete valuations

**Theorem 14.40.3 (the split descent for discrete valuations).** Let $p$ be a prime and $n \ge 0$. Let $(k, k_1, F, \nu, \nu_1, Z)$ be an instance of $\mathrm{D}^{\mathrm{spl}}_n(p)$ in which $\nu$ is nontrivial of rank one.

1. Assume that $\nu_1$ satisfies condition (Q) of Proposition 14.40.2 over $k_1$: there is an affine model $B_1$ of $\nu_1$ over $k_1$ whose local ring at the center is regular and whose quadratic sequence reaches $\mathcal{O}_{\nu_1}$. Then $\nu$ has local uniformization over $k$. In particular the instance holds.
2. Let $\Gamma \cong \mathbb{Z}$. If $\nu_1$ has one affine model over $k_1$ whose local ring at the center is regular, then $\nu$ has local uniformization over $k$. In particular the instance holds.
3. So $\mathrm{D}^{\mathrm{spl}}_n(p)$ holds for each of its instances with $\Gamma \cong \mathbb{Z}$. No hypothesis on $k_\nu$ is needed.

Status: proved here, given Proposition 14.40.2, Lemma 14.20.1, Proposition 14.20.2, Theorem 14.38.3 and Theorem 14.38.5.

Lean: not in Lean.

*Proof.* By Proposition 14.20.2, $\nu_1$ has the value group $\Gamma$. So $\nu_1$ is a nontrivial valuation of $F_1/k_1$ of rank one, and it is discrete if $\nu$ is discrete. By Lemma 14.20.1, $F_1/k_1$ is a function field.

1. By Proposition 14.40.2, part 2, applied to $\mu = \nu_1$ over $K = k_1$, the valuation $\nu_1$ is punctually uniformized at each affine model of $\nu_1$ over $k_1$. Let $Z' \subseteq \mathcal{O}_\nu$ be finite. Let $\theta_1$ be a primitive element of $k_1$ over $k$. Since $(k_1, \nu_1)$ is a split datum, there is an $a \in \mathcal{O}_\nu$ with $\theta_1 - a \in \mathfrak{m}_{\nu_1}$. Let $A_0$ be an affine model of $\nu$ over $k$, and put $A = A_0[Z', a]$. Then $A$ satisfies the residue condition for $k_1$ (the remarks after Definition 14.38.2), and $A_1 = A[k_1]$ is an affine model of $\nu_1$ over $k_1$ (Theorem 14.38.3, part 1). So $\nu_1$ is punctually uniformized at $A_1$. Theorem 14.38.5, part 5, gives a uniformizing model $B \supseteq A \supseteq Z'$ of $\nu$ over $k$. With $Z' = Z$ this is the conclusion of the instance.

2. The valuation $\nu_1$ is discrete. By Proposition 14.40.2, part 5, condition (Q) holds for $\nu_1$, and part 1 applies.

3. If the hypothesis of the instance fails, there is nothing to prove. If it holds, it gives a uniformizing model of $\nu_1$ over $k_1$ for $Z$. This is an affine model whose local ring at the center is regular, so part 2 applies. $\square$

The proof does not use Theorem 14.39.11 and does not use $k_\nu$. The residue condition costs only the element $a$, and the level $k_1$ is fixed by the instance. In Remark 14.39.12 the level $k_2(A)$ depends on $A$, because punctual uniformization over $k_s$ is given one model at a time. For a discrete valuation, Proposition 14.40.2 gives punctual uniformization of $\nu_1$ at every affine model over $k_1$ at once. So the fixed level $k_1$ works at every model, and the circle of Remark 14.39.12 does not occur.

**Corollary 14.40.4 (discrete valuations need no uniform level).** Let $\nu$ be a discrete valuation of $F/k$, let $\nu^\infty$ be an extension of $\nu$ to $F[\bar k]$, and let $k_s$, $F_s$ and $\nu_s$ be as in Definition 14.20.4. Here $k_s$ can be infinite over $k$.

1. The valuation $\nu_s$ is discrete. If $\nu_s$ has local uniformization over $k_s$, or only one affine model over $k_s$ whose local ring at the center is regular, then $\nu$ has local uniformization over $k$.
2. If $\mathrm{LU}^{\mathrm{ac}}(p, n)$ holds and the instances $(k_s, F_s, \nu_s, Z_s)$ of $\mathrm{D}^{\mathrm{rat}}_n(p)$ hold for each finite $Z_s \subseteq \mathcal{O}_{\nu_s}$, then $\nu$ has local uniformization over $k$.
3. Let $n = 4$, and assume $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ and $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$. Then each discrete valuation of $F/k$ has local uniformization over $k$.

Status: proved here, given Lemma 14.10.1, Lemma 14.20.5, Theorem 14.39.11, part 1, Proposition 14.40.2 and Theorem 14.40.3. Part 3 also uses the proof of Theorem 14.20.7, part 3, and Proposition 13.11.8, with its status.

Lean: not in Lean.

*Proof.* 1. For each finite extension $k_1$ of $k$ inside $k_s$, the pair $(k_1, \nu^\infty|_{F[k_1]})$ is a split datum (Theorem 14.39.11, part 1), so $\nu^\infty|_{F[k_1]}$ has the value group $\Gamma$ (Proposition 14.20.2). The field $F_s$ is the union of the fields $F[k_1]$, so $\nu_s$ has the value group $\Gamma \cong \mathbb{Z}$. By Lemma 14.20.5, part 4, $F_s/k_s$ is a function field, so Proposition 14.40.2, part 5, applies to $\nu_s$ over $k_s$: one regular center gives local uniformization of $\nu_s$ over $k_s$. By Lemma 14.10.1 with $k^\infty = k_s$ and $Z = \emptyset$, there is a finite extension $k_2$ of $k$ inside $k_s$ such that $\nu_2 = \nu^\infty|_{F[k_2]}$ has a uniformizing model over $k_2$. The pair $(k_2, \nu_2)$ is a split datum. Theorem 14.40.3, part 2, applied to the instances $(k, k_2, F, \nu, \nu_2, Z)$, gives local uniformization of $\nu$ over $k$.

2. By $\mathrm{LU}^{\mathrm{ac}}(p, n)$, $\nu^\infty$ has local uniformization over $\bar k$. By Lemma 14.20.5, part 4, the data $(k_s, F_s, \nu_s)$ satisfy the hypotheses of $\mathrm{D}^{\mathrm{rat}}_n(p)$, and $\nu^\infty$ is the unique extension of $\nu_s$ to $F_s[\bar k]$. So the instances of $\mathrm{D}^{\mathrm{rat}}_n(p)$ give local uniformization of $\nu_s$ over $k_s$, as in the proof of Theorem 14.20.7, part 2. Part 1 applies.

3. As in the proof of Theorem 14.20.7, part 3, and of Corollary 14.38.7, part 3: if $\nu_s$ is of reduced type over $k_s$, then $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ gives local uniformization of $\nu_s$ over $k_s$, and otherwise Proposition 13.11.8 gives it. Part 1 applies. $\square$

So, for a discrete valuation, the split step of Theorem 14.20.7 holds without a hypothesis, and only the rational step and $\mathrm{LU}^{\mathrm{ac}}$ remain. Part 1 also shows that the uniform level in the hypothesis of Theorem 14.39.11, part 4, is more than is needed in the discrete case: the finite level comes from Lemma 14.10.1 once, and not from each model.

### The reduced type

**Proposition 14.40.5 (infinite residue fields give the reduced type).** Let $\nu$ be a nontrivial valuation of $F/k$ of rank one with $d = 0$, and assume that $\kappa_\nu$ is infinite over $k$.

1. $(F, \nu)$ is not in the complete case (Definition 13.8.1), and $1 \le r \le n - 1$.
2. Let $n = 4$. Then $\nu$ is of reduced type (Corollary 14.10.20).
3. In particular, for $n = 4$, each discrete valuation of $F/k$ with $d = 0$ and $\kappa_\nu$ infinite over $k$ is of reduced type, with $r = 1$. The valuation of Example 14.28.4 is one of them.

Status: proved here, given Lemma 3.45.5, part 2, and Volume 3, Corollary 2.2.4.

Lean: not in Lean.

*Proof.* 1. Since $d = 0$, the field $\kappa_\nu$ is algebraic over $k$. A finitely generated algebraic extension of $k$ is finite, so $\kappa_\nu$ is not finitely generated over $k$. Assume that $(F, \nu)$ is in the complete case, with a dense subfunction field $F_0$ such that $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$. By Lemma 3.45.5, part 2, the residue field of $F_0$ is $\kappa_\nu$. By Volume 3, Corollary 2.2.4, it is finitely generated over $k$. This is a contradiction. The valuation is not trivial, so $r \ge 1$. If $r = n$, then $r + d = n$, so $\nu$ is an Abhyankar valuation of $F/k$, and by Volume 3, Corollary 2.2.4, $\kappa_\nu$ is finitely generated over $k$. This is again a contradiction. So $r \le n - 1$.

2. By part 1, $\nu$ has rank one, $d = 0$, $1 \le r \le 3$, and $(F, \nu)$ is not in the complete case. This is the definition of the reduced type in Corollary 14.10.20.

3. A discrete valuation has rank one and $\Gamma \cong \mathbb{Z}$, so $r = 1$, and part 2 applies. Example 14.28.4, part 4, shows that its valuation is discrete, with $d = 0$ and $\kappa_\nu$ infinite over $\mathbb{F}_p$. $\square$

For $d = 0$ we have $k_\nu = \kappa_\nu$ (Lemma 14.20.5, part 5). A valuation of reduced type has $d = 0$. So, for $n = 4$, the discrete valuations of reduced type with $k_\nu$ infinite over $k$ are exactly the discrete valuations with $d = 0$ and $\kappa_\nu$ infinite over $k$. These are the discrete valuations of reduced type to which Remark 14.39.12 applies.

**Corollary 14.40.6 (discrete valuations of reduced type).** Let $p$ be a prime, and let $\nu$ be a valuation of reduced type of $F/k$, with $n = 4$ and $\Gamma \cong \mathbb{Z}$. Let $\nu^\infty$, $k_s$, $F_s$ and $\nu_s$ be as in Definition 14.20.4.

1. Each instance of $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ for $\nu$ holds, whether $k_\nu$ is finite or infinite over $k$.
2. The statement $(\mathrm{Pt})(C)$ of Corollary 14.38.7, part 2, holds for $\nu_s$ at each affine model $C$ of $\nu_s$ over $k_s$. The same statement read for $\nu$ over $k$ holds at each affine model of $\nu$ over $k$.
3. If $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ and $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ hold, then $\nu$ has local uniformization over $k$.
4. Such valuations exist with $k_\nu$ infinite over $k$ (Example 14.28.4).

Status: proved here, given Theorem 14.40.3, Proposition 14.40.2, Corollary 14.40.4 and Proposition 14.40.5.

Lean: not in Lean.

*Proof.* 1. This is Theorem 14.40.3, part 3.

2. By Corollary 14.40.4, part 1, $\nu_s$ is discrete. If $\nu_s$ has a uniformizing model over $k_s$ that contains $C$, then $\nu_s$ has a regular center, and Proposition 14.40.2, part 5, gives that $\nu_s$ is punctually uniformized at $C$. The same argument works for $\nu$ over $k$.

3. This is Corollary 14.40.4, part 3.

4. Proposition 14.40.5, part 3. $\square$

Part 2 gives $(\mathrm{Pt})$ for a nontrivial subclass of the reduced type: the valuations of rational rank $1$ with a finitely generated value group. Part 2 is stronger than $(\mathrm{Pt})$: the uniformizing model is used only to get one regular center, which need not contain $C$.

**Remark 14.40.7 (what the method needs beyond the discrete case).** Let $\nu$ be of rank one but not discrete. Theorem 14.40.3, part 1, still gives the split descent, and Proposition 14.40.2 still gives the passage to punctual blow-ups, as soon as one model at the level $k_1$ satisfies condition (Q). By Lemma 14.40.1, part 2, it is enough that one model with a regular local ring at the center has $\sum_i \delta_i = \infty$. This is a sufficient condition and not an equivalence. Example 14.40.9 shows that (Q) can hold with a convergent sum, and Example 14.40.10 shows that a regular model can fail (Q). We do not know whether each valuation of rank one with local uniformization has a model with (Q). For the reduced type with $r = 1$ and a value group that is not finitely generated, and with $r = 2$ or $3$, the numbers $\delta_i$ lie in $\Gamma$ and can tend to $0$. For these valuations Proposition 14.39.10 already excludes monomial models, and the present section gives no new model.

### Examples

**Example 14.40.8 (the valuation of Example 14.28.4 has a regular center).** Keep the notation of Example 14.28.4: $k = \mathbb{F}_p$, $F = \mathbb{F}_p(x_1, \dots, x_4)$, and $\nu = \operatorname{ord}_t \circ \varphi$ with $\varphi(x_1) = t$, $\varphi(x_2) = y = \sum_{i \ge 1}c_it^i$, $\varphi(x_3) = z$ and $\varphi(x_4) = w$, where $z, w \in \mathbb{F}_p[[t]]$. Let $z_0, w_0 \in \mathbb{F}_p$ be the constant terms of $z$ and $w$, and let $A = \mathbb{F}_p[x_1, x_2, x_3, x_4]$. The images of $x_1, x_2, x_3, x_4$ lie in $\bar{\mathbb{F}}_p[[t]]$, so $A \subseteq \mathcal{O}_\nu$. The elements $x_1$, $x_2$, $x_3 - z_0$ and $x_4 - w_0$ map to series without constant term, so they lie in the center $\mathfrak{p}$ of $\nu$ on $A$. They generate a maximal ideal, and $\mathfrak{p}$ is a proper ideal, so $\mathfrak{p} = (x_1, x_2, x_3 - z_0, x_4 - w_0)$. The ring $A_{\mathfrak{p}}$ is the local ring of $\mathbb{A}^4$ at a rational point, so it is regular. By Proposition 14.40.5, part 3, $\nu$ is of reduced type with $k_\nu$ infinite over $\mathbb{F}_p$. By Proposition 14.40.2, part 5, $\nu$ has local uniformization over $\mathbb{F}_p$ and is punctually uniformized at each affine model. So the valuation that Section 14.28 uses to show that $k_\nu$ can be infinite is not a hard case of local uniformization. The same argument shows that each discrete valuation of a purely transcendental extension $k(x_1, \dots, x_n)$ of $k$ has local uniformization over $k$ (Exercise 4).

**Example 14.40.9 (a convergent sum and a sequence that reaches the valuation ring).** Let $k$ be a field, $R = k[x, y]_{(x, y)}$, and let $\mu$ be the monomial valuation of $k(x, y)$ with $\mu(x) = 1$ and $\mu(y) = \sqrt 2$. It has rank one, and it is not discrete. We claim that each $R_i$ has the form $k[u_i, v_i]_{(u_i, v_i)}$, where $u_i, v_i$ are Laurent monomials in $x, y$ that form a basis of the group of Laurent monomials, $\mu$ is monomial in $u_i, v_i$, and the values $a_i = \mu(u_i)$, $b_i = \mu(v_i)$ are positive and rationally independent. For $i = 0$ take $u_0 = x$ and $v_0 = y$. Assume the claim for $i$, and let $a_i < b_i$, the other case being symmetric. Then $u_i$ is $\mu$-minimal in $\mathfrak{m}_i = (u_i, v_i)$, so $\delta_i = a_i$, and $R_{i+1}$ is the local ring of $k[u_i, v_i/u_i]$ at the center of $\mu$. Since $\mu(v_i/u_i) = b_i - a_i > 0$, the center is $(u_i, v_i/u_i)$, and the claim holds with $u_{i+1} = u_i$ and $v_{i+1} = v_i/u_i$. In both cases $a_{i+1} + b_{i+1} = a_i + b_i - \delta_i$. So
$$\sum_{i=0}^{m-1}\delta_i = (1 + \sqrt 2) - (a_m + b_m) < 1 + \sqrt 2$$
for each $m$, and $\sum_i\delta_i$ converges. But the quadratic sequence reaches $\mathcal{O}_\mu$, by Volume 5, Theorem 1.2.6, as in the proof of Corollary 14.39.7, part 3. So Lemma 14.40.1, part 2, has no converse.

**Example 14.40.10 (the valuation of Shannon has a convergent sum).** Let $B$, $\mathfrak{b}$ and $\mu$ be as in Example 14.39.14. By [HLOST, Example 7.4], as quoted there, the quadratic sequence of $B_{\mathfrak{b}}$ along $\mu$ does not reach $\mathcal{O}_\mu$. By Lemma 14.40.1, part 2, its sum $\sum_i\delta_i$ converges. So condition (Q) fails for the model $B$. This valuation is an Abhyankar valuation, so it is not of reduced type, and Proposition 14.39.8 gives its punctual uniformization by another route, as Example 14.39.14 shows.

### What stays open

1. $(\mathrm{Pt})(C)$ for the valuations of reduced type that are not discrete: $r = 1$ with a value group that is not finitely generated, and $r = 2$ or $3$. By Proposition 14.40.2 it is enough to find one model with (Q) at the right level, and by Lemma 14.40.1 a divergent sum is enough. We do not know such a model for any of these valuations with $n \ge 3$.
2. The passage of punctual uniformization to punctual blow-ups, and a uniform level as in Theorem 14.39.11, part 4, for valuations of rank one that are not discrete and have no model with (Q).
3. A regular center for a discrete valuation of reduced type. By Proposition 14.40.2, part 5, and Corollary 14.40.4, part 1, local uniformization of a discrete valuation $\nu$ over $k$, or of $\nu_s$ over $k_s$, is equivalent to one regular center over that field. We do not know how to find one when $F$ has no simple model, as in Example 14.40.8. Over $\bar k$ a regular center of $\nu^\infty$ is part of $\mathrm{LU}^{\mathrm{ac}}(p, 4)$. We do not use, and do not prove here, that $\nu^\infty$ is again discrete.
4. The rational descent $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$ for discrete valuations. By Corollary 14.40.4 it is the only descent that remains for them. The method of this section uses the residue condition, which fails for the inert extensions of the rational step.
5. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ for the valuations of reduced type that are not discrete, and kernel G.

### Exercises

1. Let $\mu$ be the order valuation of $R = k[x, y]_{(x, y)}$. Show that $\mu$ is discrete, that $R_1 = \mathcal{O}_\mu$, and that the quadratic sequence is constant from $i = 1$. Check Lemma 14.40.1, part 3, for $z = y^2/x^2$.
2. In Example 14.40.9, show that $a_i + b_i$ tends to $0$, so that $\sum_i\delta_i = 1 + \sqrt 2$. (Hint: the pairs $(a_i, b_i)$ run through the remainders of the subtractive Euclidean algorithm for $1$ and $\sqrt 2$.)
3. Show that Theorem 14.40.3, part 1, holds when condition (Q) is replaced by this condition: some affine model $B_1$ of $\nu_1$ over $k_1$ has a regular local ring at its center, and its quadratic sequence has $\sum_i\delta_i = \infty$.
4. Let $F = k(x_1, \dots, x_n)$ be purely transcendental, and let $\nu$ be a discrete valuation of $F/k$. Show that $\nu$ has local uniformization over $k$. (Hint: choose $z_j \in \{x_j, x_j^{-1}\}$ with $z_j \in \mathcal{O}_\nu$. The center of $\nu$ on $k[z_1, \dots, z_n]$ is a prime of a polynomial ring, and the local ring there is regular.)
5. In Corollary 14.40.4, part 1, write out the proof that $\nu_s$ is discrete when $k_s$ is infinite over $k$.

### What this section does not prove

- It does not prove $(\mathrm{Pt})(C)$ or punctual local uniformization for any valuation of reduced type that is not discrete.
- It does not prove local uniformization of the discrete valuations of reduced type. It reduces it to one regular center, and it does not find one in general.
- It does not prove $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$. It proves the instances in which $\Gamma \cong \mathbb{Z}$.
- It does not remove the residue condition for valuations of rank one that are not discrete and have no model with condition (Q).
- It does not prove $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$, $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, kernel G, kernel K3, kernel P, Target T0 or $\mathrm{Res}(p, 4)$.
- Nothing in this section is in Lean.

### Status

- Lemma 14.40.1: proved here, given Lemma 14.13.5. Part 4 uses Volume 1, Theorem 1.10.6, and [Mat, Theorem 19.3], through the proof of Corollary 14.39.7. By Proposition 14.41.3, part 2 never applies when the rational rank is at least $2$.
- Proposition 14.40.2: proved here, given Lemma 14.40.1, Lemma 14.39.2, Theorem 14.39.6 and Corollary 14.39.7. Part 5 is a known fact in punctual form, and we do not claim that it is new.
- Theorem 14.40.3: proved here, given Proposition 14.40.2, Lemma 14.20.1, Proposition 14.20.2, Theorem 14.38.3 and Theorem 14.38.5.
- Corollary 14.40.4: proved here, given Lemma 14.10.1, Lemma 14.20.5, Theorem 14.39.11, part 1, Proposition 14.40.2 and Theorem 14.40.3. Part 3 also uses Proposition 13.11.8, with its status.
- Proposition 14.40.5: proved here, given Lemma 3.45.5 and Volume 3, Corollary 2.2.4.
- Corollary 14.40.6: proved here, given the results above. Part 3 has the hypotheses $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ and $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, which are open.
- Remark 14.40.7: a description of what is missing.
- Examples 14.40.8 to 14.40.10: computed here. Example 14.40.9 uses Volume 5, Theorem 1.2.6, and Example 14.40.10 quotes [HLOST, Example 7.4]. Exercise 2 is proved in Example 14.41.12.
- The status of row $\mathrm{D}^{\mathrm{spl}}_4$ does not change: it stays open for each prime $p$, because the reduced type contains valuations that are not discrete. The status of Corollary 14.10.20 and of row G does not change. An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The argument of Lemma 14.40.1 is the proof of (1) implies (2) in [HLOST, Corollary 3.9], where $R$ is a regular local ring and the valuation is discrete. We wrote it for a Noetherian local domain and with the sum of the values. We know no source that states part 2 in this form, and we did not search the later literature on Shannon extensions for it. Proposition 14.40.2, part 5, is a known fact about discrete valuations. The punctual form, the passage to punctual blow-ups and the split descent of Theorem 14.40.3 are elementary consequences of Sections 14.38 and 14.39, and we know no source for them.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 19.3 (localizations of regular local rings), through the proof of Corollary 14.39.7, in Lemma 14.40.1, part 4.
- [HLOST] W. Heinzer, K. A. Loper, B. Olberding, H. Schoutens and M. Toeniskoetter, Ideal theory of infinite directed unions of local quadratic transforms, J. Algebra 474 (2017), 213-239, arXiv 1505.06445. Used: Corollary 3.9 (a Shannon extension dominated by a discrete valuation ring is that ring), whose proof is the argument of Lemma 14.40.1; Example 7.4, in Example 14.40.10. We read the arXiv version. It is not in the map of the project.
