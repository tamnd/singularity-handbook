---
title: Reduction of punctual uniformization to rank one
nodes: [SG000000BV, SG0000001J, SG0000001H]
sources: [Abh56, Mat, AM69, CP19, Lip78, NS14]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Reduction of punctual uniformization to rank one

Problem 12.46.13, part 2, concerns the valuations $v$ of rank at least $2$ that satisfy condition (C) at the local ring $A$ of a regular closed center and are not Abhyankar valuations. Theorem 14.42.4 reduces the pointwise step for such a valuation to punctual local uniformization $\mathrm{PLU}(A, v)$, and Example 12.46.10 shows that this is the right target. The problem asks for a reduction to data in rank one. This section gives it. Under (C), $\mathrm{PLU}(A, v)$ holds if and only if $\mathrm{PLU}(A, v_1)$ holds, where $v_1$ is the coarsest nontrivial coarsening of $v$, a valuation of rank one (Theorem 12.53.5). The same equivalence holds with any nontrivial proper coarsening in place of $v_1$. So the answer to Problem 12.46.13, part 2, is yes under (C).

The classical reduction of local uniformization to rank one is Proposition 13.5.5, a form of [NS14] for function fields. It does not keep the rings punctual, for two reasons. Its first step takes a uniformizing model of the coarsening, and this model has no relation to the punctual ideals of $A$. Its last two steps adjoin fractions whose denominators are units for the coarsening, and Example 12.53.12, part 3, gives a chart of this kind whose local ring is not a punctual local ring of the model. We replace the first step by $\mathrm{PLU}(A, v')$ for the coarsening $v'$. This hypothesis is necessary (Theorem 12.53.5, part 1). We repair the output of the last two steps with one more chart (Lemmas 12.53.3 and 12.53.4). Condition (C) is used only in the punctuality test of Lemma 12.53.4 and to read $\mathrm{PLU}(A, v')$ on the model $B_0$.

The reduction has these consequences under (C). If the quadratic sequence of $A$ along $v_1$ reaches $\mathcal{O}_{v_1}$, for example if $v_1$ is discrete, then $\mathrm{PLU}(A, v)$ and the pointwise step hold (Corollary 12.53.7). This covers every $v$ whose coarsening $v_1$ has residue transcendence degree $d_1 = 3$. The case $d_1 = 2$ also holds (Corollary 12.53.8). For $d_1 = 1$ the pointwise step is equivalent to $\mathrm{PLU}(A, v_1)$, and Proposition 12.53.9 gives sufficient conditions, among them the split Gauss case of Proposition 12.53.10. Without (C), Proposition 12.53.11 gives a necessary condition for $\mathrm{PLU}(A, v)$, which applies to the classes 3, 4 and 5 of Problem 12.46.13. Examples 12.53.12 and 12.53.13 are two valuations of rank $2$ and rational rank $3$ built from the valuation of Example 12.38.29, and Remark 12.53.14 treats the Abhyankar valuations with an inseparable residue field. Problem 12.53.15 states the open part: $d_1 = 1$ with $v_1$ not discrete.

All proofs are by hand. The external inputs are the gluing lemma (Lemma 13.5.2, a result of this project), local uniformization in transcendence degree at most $3$ (Lemma 13.6.1, Proposition 13.6.2, and Theorems 13.6.5 and 13.6.6, which cite [Lip78] and [CP19]), the theorem of Abhyankar in dimension $2$ (Volume 5, Theorem 1.2.6, from [Abh56]), the Abhyankar inequality (Volume 3, Theorem 2.1.5) with Volume 3, Corollary 2.2.4, and standard facts from [Mat] and [AM69]. Theorem 13.6.6 enters only through a residue field of transcendence degree $3$, and Example 12.53.12 shows how to avoid it in one case. The results come from a research note of this project and a referee report on it, and the handbook contains only what the referee accepts. No item depends on a computer.

### Conventions

We keep the Conventions of Section 12.48. In particular, affine models, their centers, punctual ideals, punctual local rings, the rings $\mathcal{O}(C, J, \mu)$, $\mu$-minimal elements and the intermediate ring lemma (Lemma 14.13.5, part 2) are as in Section 14.39. $\mathrm{PLU}(C)$ is Definition 14.39.4, part 2, and $\mathrm{PLU}(A, v)$ is Definition 14.42.2. For a subring $C \subseteq \mathcal{O}_\mu$ we write $C_\mu$ for the localization of $C$ at its center $\mathfrak{m}_\mu \cap C$, as in Lemma 13.5.1. Local uniformization of a valuation is as in Section 13.1. (D1) and (D2) are the dimension formulas of Lemma 13.2.8.

Let $k$ be a field of characteristic $p > 0$, let $X$ be an integral regular quasi-projective 4-fold over $k$ with function field $K$, let $s \in X$ be a closed point, and put $A = \mathcal{O}_{X, s}$, with maximal ideal $\mathfrak{m}$. Let $v$ be a valuation of $K$ centered at $s$, with value group $\Gamma$, rank $r$ and residue field $\kappa_v$. We fix an affine open neighbourhood $\operatorname{Spec} B_0$ of $s$. By Lemma 14.42.3, $B_0$ is an affine model of $v$ over $k$ with center $\mathfrak{b} = \mathfrak{m} \cap B_0$ and $(B_0)_{\mathfrak{b}} = A$, its punctual local rings are the rings $S_J$ with $J$ a punctual ideal of $A$, and $\mathrm{PLU}(A, v)$ holds if and only if $\mathrm{PLU}(B_0)$ holds. The *pointwise step at $v$* means the five statements of Theorem 14.42.4, part 3.

A *coarsening* of $v$ is the coarsening $v' = v_\Delta$ along a convex subgroup $\Delta$ of $\Gamma$ (Definition 13.3.5). Its valuation ring is $\mathcal{O}_{v'} = (\mathcal{O}_v)_{\mathfrak{p}_\Delta}$ (Proposition 13.3.6, part 3), so $\mathcal{O}_v \subseteq \mathcal{O}_{v'}$. The coarsening is *nontrivial and proper* if $\Delta \ne 0$ and $\Delta \ne \Gamma$, that is, if $\mathcal{O}_v \subsetneq \mathcal{O}_{v'} \subsetneq K$ (Proposition 13.3.6, part 4). We write $\kappa'$ for the residue field of $v'$, $x \mapsto \bar x$ for the residue map $\mathcal{O}_{v'} \to \kappa'$, and $\bar v'$ for the residue valuation of $\kappa'$ (Proposition 13.3.7). It has value group $\Delta$ and is trivial on $k$. For $x \in \mathcal{O}_{v'}$ we have $x \in \mathcal{O}_v$ if and only if $\bar x \in \mathcal{O}_{\bar v'}$, and $x \in \mathfrak{m}_v$ if and only if $\bar x \in \mathfrak{m}_{\bar v'}$ (Proposition 13.3.7, part 1).

If $r \ge 2$, let $v_1$ be the coarsest nontrivial coarsening of $v$, the coarsening along the largest proper convex subgroup $H$ of $\Gamma$, as in Section 12.38. It has rank one. We write $\kappa_1$ for its residue field, $d_1 = \operatorname{trdeg}_k \kappa_1$, and $\bar v$ for its residue valuation, which has value group $H$. Condition (C) is that of Lemma 12.38.15: $v_1$ is centered at $s$, or equivalently, each nontrivial coarsening of $v$ is centered at $s$.

We write $\operatorname{rr}$ for the rational rank. For each valuation $\mu$ of a field extension $L/k$ the Abhyankar inequality $\operatorname{rr}(\mu) + \operatorname{trdeg}_k \kappa_\mu \le \operatorname{trdeg}_k L$ holds (Volume 3, Theorem 2.1.5). We call $\mu$ an *Abhyankar valuation* of $L/k$ if equality holds.

### Coarsenings

**Lemma 12.53.1 (two facts on coarsenings).** Let $v'$ be a coarsening of $v$.

1. Let $x, y \in K$ with $y \ne 0$ and $v'(x) > v'(y)$. Then $v(x) > v(y)$.
2. Let $C \subseteq \mathcal{O}_v$ be a domain with fraction field $K$, let $J$ be a nonzero finitely generated ideal of $C$, and let $f \in J$ be $v$-minimal. Then $f$ is $v'$-minimal in $J$, and $\mathcal{O}(C, J, v')$ is the local ring of $C[J/f]$ at the center of $v'$. It is the localization of $\mathcal{O}(C, J, v)$ at its prime $\mathfrak{m}_{v'} \cap \mathcal{O}(C, J, v)$.

Status: elementary, given Lemmas 13.5.1 and 14.13.5.

Lean: none.

*Proof.* 1. If $x = 0$, the claim is clear. Otherwise $x/y \in \mathfrak{m}_{v'}$, and $\mathfrak{m}_{v'} \subseteq \mathfrak{m}_v$ by Lemma 13.5.1, part 1. So $v(x/y) > 0$.

2. For $g \in J$ we have $g/f \in \mathcal{O}_v \subseteq \mathcal{O}_{v'}$, so $v'(g) \ge v'(f)$. So $f$ is $v'$-minimal, and by Lemma 14.13.5, part 3, the local ring of $B = C[J/f]$ at the center of $v'$ is $\mathcal{O}(C, J, v')$. Since $B \subseteq \mathcal{O}_v$, Lemma 13.5.1, part 4, gives $(B_v)_{\mathfrak{p}'} = B_{v'}$ with $\mathfrak{p}' = \mathfrak{m}_{v'} \cap B_v$, and $B_v = \mathcal{O}(C, J, v)$. $\square$

**Lemma 12.53.2 (the shape of $v_1$).** Let $r \ge 2$.

1. $d_1 \ge 1$.
2. $\operatorname{rr}(v_1) \le 4 - d_1$.
3. $\operatorname{rr}(v) = \operatorname{rr}(v_1) + \operatorname{rr}(\bar v)$, and the residue field of $\bar v$ is $\kappa_v$. The valuation $v$ is an Abhyankar valuation of $K/k$ if and only if $v_1$ is an Abhyankar valuation of $K/k$ and $\bar v$ is an Abhyankar valuation of $\kappa_1/k$.
4. Let $d_1 = 1$. Then $\operatorname{rr}(\bar v) = 1$, $\kappa_v$ is algebraic over $k$, $\bar v$ has rank one, and $r = 2$. For each subfield $L \subseteq \kappa_1$ that is finitely generated over $k$, the restriction of $\bar v$ to $L$ is trivial or discrete of rank one. The valuation $v$ is not an Abhyankar valuation if and only if $\operatorname{rr}(v_1) \le 2$.

Status: proved here, given Volume 3, Theorem 2.1.5, Corollary 2.2.4 and Proposition 1.2.5, Lemmas 13.3.1 and 13.3.8, and Proposition 13.3.7.

Lean: none.

*Proof.* 1. Since $r \ge 2$, $\Gamma$ has a nonzero proper convex subgroup, so $H \ne 0$, and $\bar v$ is a nontrivial valuation of $\kappa_1$ that is trivial on $k$. By Lemma 13.3.8, $\kappa_1$ is not algebraic over $k$. So $d_1 \ge 1$.

2. This is the Abhyankar inequality for $v_1$ on $K/k$.

3. The value group of $v_1$ is $\Gamma/H$. The sequence $0 \to H \to \Gamma \to \Gamma/H \to 0$ stays exact after the tensor product with $\mathbb{Q}$, so $\operatorname{rr}(v) = \operatorname{rr}(\bar v) + \operatorname{rr}(v_1)$. The residue field of $\bar v$ is $\kappa_v$ by Proposition 13.3.7, part 3. The Abhyankar inequality for $v_1$ on $K/k$ and for $\bar v$ on $\kappa_1/k$ gives
$$\operatorname{rr}(v_1) \le 4 - d_1, \qquad \operatorname{rr}(\bar v) + \operatorname{trdeg}_k \kappa_v \le d_1.$$
The sum gives $\operatorname{rr}(v) + \operatorname{trdeg}_k \kappa_v \le 4$, with equality if and only if both inequalities are equalities.

4. The group $H$ is nonzero and torsion free, so $\operatorname{rr}(\bar v) \ge 1$. The second inequality of part 3 with $d_1 = 1$ gives $\operatorname{rr}(\bar v) = 1$ and $\operatorname{trdeg}_k \kappa_v = 0$. By Volume 3, Proposition 1.2.5, $\bar v$ has rank at most $1$, so it has rank one. By Lemma 13.3.1, part 4, $r = \operatorname{rank}(\Gamma/H) + \operatorname{rank} H = 2$. Let $L \subseteq \kappa_1$ be finitely generated over $k$, and assume that $\bar v|_L$ is nontrivial. Then $L$ is not algebraic over $k$ (Lemma 13.3.8), so $\operatorname{trdeg}_k L = 1$, and the Abhyankar inequality for $\bar v|_L$ is an equality with rational rank $1$. By Volume 3, Corollary 2.2.4, the value group of $\bar v|_L$ is $\mathbb{Z}$. Last, $\bar v$ is an Abhyankar valuation of $\kappa_1/k$, since $1 + 0 = d_1$. By part 3, $v$ is an Abhyankar valuation if and only if $\operatorname{rr}(v_1) = 3$, and $\operatorname{rr}(v_1) \le 3$ by part 2. $\square$

The restriction to finitely generated subfields in part 4 is needed: the field $\kappa_1$ need not be finitely generated over $k$, and Volume 3, Corollary 2.2.4, is a statement about function fields.

### Blowing up the center of a coarsening

The next lemma is the extra chart. It blows up the center of the coarsening $v'$ on a regular local ring with a denominator $H$ that is a unit for $v'$. The output is again regular, and its center for $v'$ lies in $H$ times the maximal ideal.

**Lemma 12.53.3 (blowing up the center of a coarsening over a denominator).** Let $v'$ be a coarsening of $v$. Let $R'$ be a regular local ring, essentially of finite type over $k$, with fraction field $K$ and maximal ideal $\mathfrak{m}'$, and dominated by $v$. Let $\mathfrak{p}' = \mathfrak{m}_{v'} \cap R'$, and assume that $\mathfrak{p}' = (y'_1, \dots, y'_\rho)R'$, where $y'_1, \dots, y'_\rho, w_1, \dots, w_e$ is a regular system of parameters of $R'$. Let $H \in R'$ with $v'(H) = 0$. Put $Y_j = y'_j/H$, $B = R'[Y_1, \dots, Y_\rho]$ and $R^\# = B_v$.

1. $Y_j \in \mathfrak{m}_{v'} \subseteq \mathfrak{m}_v$, so $B \subseteq \mathcal{O}_v$. Also $R' \subseteq R^\#$.
2. $R^\#/(Y)R^\# \cong R'/\mathfrak{p}'$, the residue fields of $R^\#$ and $R'$ are equal, and $\dim R^\# = \dim R'$. The ring $R^\#$ is regular, with the regular system of parameters $Y_1, \dots, Y_\rho, w_1, \dots, w_e$.
3. The center of $v'$ on $R^\#$ is $(Y)R^\#$, and $\mathfrak{p}'R^\# = H \cdot (Y)R^\# \subseteq HR^\#$.
4. If $H$ is a unit of $R'$, then $R^\# = R'$.

Status: proved here, given Lemma 13.5.1, (D1), and [Mat, Theorems 14.2 and 14.3].

Lean: none.

*Proof.* 1. Since $v'(H) = 0$ and $y'_j \in \mathfrak{m}_{v'}$, we get $Y_j \in \mathfrak{m}_{v'}$, and $\mathfrak{m}_{v'} \subseteq \mathfrak{m}_v$ by Lemma 13.5.1, part 1. The center of $v$ on $R'$ is $\mathfrak{m}'$, because $v$ dominates $R'$. So the elements of $R' \setminus \mathfrak{m}'$ have value $0$, they lie outside $\mathfrak{m}_v \cap B$, and they are units of $R^\#$. So $R' \subseteq R^\#$.

2. The map $R' \to B/(Y)B$ is onto, because each element of $B$ is a polynomial in the $Y_j$ with coefficients in $R'$. Let $I$ be its kernel. Since $y'_j = HY_j$, we have $\mathfrak{p}' \subseteq I$. By part 1, $(Y)B \subseteq \mathfrak{n} = \mathfrak{m}_v \cap B$, so $I \subseteq \mathfrak{m}_v \cap R' = \mathfrak{m}'$. So $B/(Y)B \cong R'/I$ is a local ring, and its maximal ideal is the image of $\mathfrak{n}$. A local ring does not change under localization at its maximal ideal, so $R^\#/(Y)R^\# \cong R'/I$. In particular the residue fields of $R^\#$ and $R'$ are equal. The ring $R^\#$ is a local domain essentially of finite type over $k$ with fraction field $K$, so (D1) for $R^\#$ and for $R'$ gives $\dim R^\# = \dim R'$. Krull's theorem, applied $\rho$ times, gives $\dim R'/I = \dim R^\#/(Y)R^\# \ge \dim R' - \rho$. The ring $R'/\mathfrak{p}'$ is a regular local domain of dimension $\dim R' - \rho$ [Mat, Theorems 14.2 and 14.3]. If $I \ne \mathfrak{p}'$, then $I/\mathfrak{p}'$ is a nonzero ideal of this domain, and $\dim R'/I < \dim R'/\mathfrak{p}'$, as in Step 3 of the proof of Lemma 13.5.2. This contradicts the inequality above. So $I = \mathfrak{p}'$. The maximal ideal of $R^\#/(Y)R^\# \cong R'/\mathfrak{p}'$ is generated by the images of $w_1, \dots, w_e$. So the maximal ideal of $R^\#$ is generated by the $\rho + e = \dim R' = \dim R^\#$ elements $Y_1, \dots, Y_\rho, w_1, \dots, w_e$, and $R^\#$ is regular.

3. Let $P = \mathfrak{m}_{v'} \cap R^\#$. By part 1, $(Y)R^\# \subseteq P$. Let $x \in P$. By part 2, $x = r' + y$ with $r' \in R'$ and $y \in (Y)R^\#$. Then $r' = x - y \in \mathfrak{m}_{v'} \cap R' = \mathfrak{p}'$, and $\mathfrak{p}' \subseteq (Y)R^\#$ because $y'_j = HY_j$. So $x \in (Y)R^\#$, and $P = (Y)R^\#$. The equality $\mathfrak{p}'R^\# = H \cdot (Y)R^\#$ is $y'_j = HY_j$.

4. If $H$ is a unit of $R'$, then $Y_j \in R'$, so $B = R'$ and $R^\# = R'$. $\square$

The proof is Steps 2 to 4 of the proof of Lemma 13.5.2, with the roles of $R$ and $R'$ exchanged. The ring $R'/\mathfrak{p}'$ is regular because $\mathfrak{p}'$ is generated by part of a regular system of parameters. So this is a consequence of the hypotheses, and the lemma does not assume it.

**Lemma 12.53.4 (a punctuality test for the extra chart).** Assume (C), and let $v'$ be a nontrivial proper coarsening of $v$. Let $J$ be a punctual ideal of $B_0$, let $f \in J$ be $v$-minimal, and put $C' = B_0[J/f]$. Let $H \in C'$ with $v'(H) = 0$. Let $B'$ be a finitely generated $C'$-algebra with $C' \subseteq B' \subseteq C'[1/H]$ and $B' \subseteq \mathcal{O}_v$. Assume that $R' = (B')_v$ satisfies the hypotheses of Lemma 12.53.3, with the elements $y'_1, \dots, y'_\rho$ in $B'$. Put $B^\# = B'[y'_1/H, \dots, y'_\rho/H]$. Then the ring $R^\#$ of Lemma 12.53.3 is the local ring of $B^\#$ at the center of $v$, and $R^\#$ is a regular punctual local ring of $B_0$.

Status: proved here, given Lemmas 12.53.3, 12.49.2, 14.13.5 and 12.38.15.

Lean: none.

*Proof.* Since $C' \subseteq B_0[1/f]$, we can write $H = H_0/f^e$ with $H_0 \in B_0$ and $e \ge 0$. Put $h = fH_0 = f^{e+1}H$, a nonzero element of $B_0$. Then $1/H = f^e/H_0$, so $C'[1/H] \subseteq B_0[1/h]$. So $B_0 \subseteq B^\# \subseteq B_0[1/h]$, the ring $B^\#$ is a finitely generated $B_0$-algebra, and $B^\# \subseteq \mathcal{O}_v$ by Lemma 12.53.3, part 1.

The local ring. We have $B^\# \subseteq R'[Y] = B$, and $B \subseteq (B^\#)_v$, because $R' = (B')_v \subseteq (B^\#)_v$ and $Y_j \in B^\#$. By the intermediate ring lemma (Lemma 14.13.5, part 2), $(B^\#)_v = B_v = R^\#$.

Punctuality. By Lemma 12.49.2, part 1, it is enough to show that $\mathfrak{b}R^\# \subseteq \sqrt{hR^\#}$. We show that $\mathfrak{b}R^\# \subseteq \sqrt{fR^\#}$ and $\mathfrak{b}R^\# \subseteq HR^\#$. Then, for $b \in \mathfrak{b}$, some power $b^M$ lies in $fR^\#$, and $b^{M(e+1)+1} \in f^{e+1}HR^\# = hR^\#$. For the first inclusion, Lemma 12.49.2, part 2, gives $\mathfrak{b}\mathcal{O}(B_0, J, v) \subseteq \sqrt{f\mathcal{O}(B_0, J, v)}$, and $\mathcal{O}(B_0, J, v) = C'_v \subseteq R^\#$, because $C' \subseteq B^\#$. For the second inclusion, (C) says that $v'$ is centered at $s$ (Lemma 12.38.15, part 2), so $\mathfrak{b} \subseteq \mathfrak{m}_{v'}$. Since $B_0 \subseteq C' \subseteq R'$, we get $\mathfrak{b} \subseteq \mathfrak{m}_{v'} \cap R' = \mathfrak{p}'$, and $\mathfrak{p}'R^\# \subseteq HR^\#$ by Lemma 12.53.3, part 3.

Regularity is Lemma 12.53.3, part 2. $\square$

The condition $y'_j \in B'$ costs nothing. Each $y'_j \in R'$ is $b_j/u_j$ with $b_j, u_j \in B'$ and $v(u_j) = 0$, and $u_j$ is a unit of $R'$. So $b_1, \dots, b_\rho$ generate $\mathfrak{p}'$ and are part of a regular system of parameters, and $R'[b/H] = R'[y'/H]$. So the replacement of $y'_j$ by $b_j$ changes neither $\mathfrak{p}'$ nor $R^\#$. In the application in Theorem 12.53.5 the elements $y'_j$ lie in $B'$ already.

### The reduction theorem

**Theorem 12.53.5 (reduction to a coarsening).** Let $v'$ be a nontrivial proper coarsening of $v$, and put $\mathfrak{p}'_0 = \mathfrak{m}_{v'} \cap B_0$.

1. Assume $\mathrm{PLU}(A, v)$. Then for each finite set $G \subseteq \mathcal{O}_{v'}$ there is a punctual ideal $J$ of $B_0$ such that $\mathcal{O}(B_0, J, v')$ is regular and contains $G$. If $v'$ is centered at $s$, this is $\mathrm{PLU}(A, v')$. If $v'$ is not centered at $s$, then $\mathcal{O}_{v'} = (B_0)_{\mathfrak{p}'_0}$. Part 1 does not use (C).
2. Assume (C) and $\mathrm{PLU}(A, v')$. Then $\mathrm{PLU}(A, v)$ holds.
3. Assume (C) and $r \ge 2$. Then $\mathrm{PLU}(A, v)$ holds if and only if $\mathrm{PLU}(A, v_1)$ holds, and if and only if $\mathrm{PLU}(A, v'')$ holds for each nontrivial proper coarsening $v''$ of $v$. The pointwise step at $v$ holds if and only if the pointwise step at $v_1$ holds.

Status: proved here, given Lemmas 12.53.1, 12.53.3 and 12.53.4, Lemma 13.5.2 (a result of this project), Lemmas 13.5.1, 14.13.5, 14.39.1, 14.42.3 and 12.38.15, Proposition 13.3.7, Theorem 14.42.4, (D1), (D2), local uniformization in transcendence degree at most $3$ (Lemma 13.6.1, Proposition 13.6.2, and Theorems 13.6.5 and 13.6.6), and [Mat, Theorem 19.3]. In part 2, Theorem 13.6.6, from [CP19], is used only when the field $L$ of Step 1 has transcendence degree $3$, and Theorem 13.6.5 only when it has transcendence degree $2$. Since $L \subseteq \kappa'$, part 2 uses only Lemma 13.6.1, Proposition 13.6.2 and Theorem 13.6.5 when $\operatorname{trdeg}_k \kappa' \le 2$.

Lean: none.

*Proof.* 1. Let $G \subseteq \mathcal{O}_{v'}$ be finite. Let $g \in G \setminus \mathcal{O}_v$. Then $b = 1/g \in \mathfrak{m}_v \subseteq \mathcal{O}_{v'}$, and $v'(b) = -v'(g) \le 0$, so $v'(b) = 0$. Let $Z \subseteq \mathcal{O}_v$ be the finite set of the elements of $G \cap \mathcal{O}_v$ and the elements $1/g$ with $g \in G \setminus \mathcal{O}_v$. By $\mathrm{PLU}(A, v)$ and Lemma 14.42.3 there is a punctual ideal $J$ of $B_0$ such that $S = \mathcal{O}(B_0, J, v)$ is regular and contains $Z$. Let $\mathfrak{q}' = \mathfrak{m}_{v'} \cap S$. By Lemma 12.53.1, part 2, $S_{\mathfrak{q}'} = \mathcal{O}(B_0, J, v')$, and this ring is regular [Mat, Theorem 19.3]. It contains $G \cap \mathcal{O}_v$, and for $g \in G \setminus \mathcal{O}_v$ the element $1/g \in S$ has $v'$-value $0$, so it lies outside $\mathfrak{q}'$, and $g \in S_{\mathfrak{q}'}$. If $v'$ is centered at $s$, then the center of $v'$ on $B_0$ is $\mathfrak{b}$, so $J$ is also a punctual ideal of $B_0$ for $v'$, and Lemma 14.42.3 for $v'$ gives $\mathrm{PLU}(A, v')$. If $v'$ is not centered at $s$, then $\mathfrak{p}'_0 = \mathfrak{q}' \cap B_0 \ne \mathfrak{b}$, and Lemma 14.39.1 gives $S_{\mathfrak{q}'} = (B_0)_{\mathfrak{p}'_0}$. So each finite subset of $\mathcal{O}_{v'}$ lies in $(B_0)_{\mathfrak{p}'_0}$. Conversely $(B_0)_{\mathfrak{p}'_0} \subseteq \mathcal{O}_{v'}$, because the elements of $B_0 \setminus \mathfrak{p}'_0$ are units of $\mathcal{O}_{v'}$. So $\mathcal{O}_{v'} = (B_0)_{\mathfrak{p}'_0}$.

2. Let $Z \subseteq \mathcal{O}_v$ be finite. We find a punctual ideal $J$ of $B_0$ such that $\mathcal{O}(B_0, J, v)$ is regular and contains $Z$. By Lemma 14.42.3 this proves $\mathrm{PLU}(A, v)$.

Step 1: the ring at the center of $v'$. By (C) and Lemma 12.38.15, part 2, $v'$ is centered at $s$. By $\mathrm{PLU}(A, v')$ and Lemma 14.42.3 for $v'$, there is a punctual ideal $J_0$ of $B_0$ such that $T = \mathcal{O}(B_0, J_0, v')$ is regular and contains $Z$. Choose $f \in J_0$ that is $v$-minimal, and put $C' = B_0[J_0/f]$ and $\mathfrak{q} = \mathfrak{m}_{v'} \cap C'$. By Lemma 12.53.1, part 2, $f$ is $v'$-minimal, $C' \subseteq \mathcal{O}_v$, and $T = C'_{\mathfrak{q}}$. If $\mathfrak{q} = 0$, then $T = K$, which is impossible because $T \subseteq \mathcal{O}_{v'} \ne K$. So $\mathfrak{q} \ne 0$. Let $L = \kappa(\mathfrak{q}) = \operatorname{Frac}(C'/\mathfrak{q})$. It is a subfield of $\kappa'$, and by (D1) for $T$, $\operatorname{trdeg}_k L = 4 - \operatorname{ht}\mathfrak{q} \le 3$.

Step 2: the ring at the center of $v$ modulo $\mathfrak{q}$. Each $z \in Z$ lies in $T = C'_{\mathfrak{q}}$, so $z = c_z/h_z$ with $c_z, h_z \in C'$ and $h_z \notin \mathfrak{q}$. Put $A_1 = C'[Z]$, a finitely generated $k$-algebra with $A_1 \subseteq \mathcal{O}_v$, and let $\bar s$ be the image in $\kappa'$ of a finite set of generators of $A_1$ over $k$. It lies in $\mathcal{O}_{\bar v'} \cap L$. The restriction of $\bar v'$ to $L$ is a valuation of $L/k$, possibly trivial, and $\operatorname{trdeg}_k L \le 3$. By local uniformization in transcendence degree at most $3$, there is an affine model $\bar A = k[\bar s, \gamma_1, \dots, \gamma_m]$ of $\bar v'|_L$ whose local ring at its center is regular. Each $\gamma_i$ lies in $L$, so $\gamma_i = \bar g_i/\bar h$ with $g_i, h \in C'$ and $h \notin \mathfrak{q}$. Then $v'(h) = 0$, so $g_i/h \in \mathcal{O}_{v'}$, and its residue $\gamma_i$ lies in $\mathcal{O}_{\bar v'}$. So $g_i/h \in \mathcal{O}_v$ by Proposition 13.3.7, part 1. Put
$$A_2 = A_1[g_1/h, \dots, g_m/h], \qquad R_2 = (A_2)_v, \qquad \mathfrak{p}_2 = \mathfrak{m}_{v'} \cap R_2.$$
Since $C' \subseteq A_2 \subseteq C'_{\mathfrak{q}}$, Lemma 13.5.1, parts 3 and 4, gives $(R_2)_{\mathfrak{p}_2} = (A_2)_{v'} = C'_{\mathfrak{q}} = T$, which is regular. The image of $A_2$ in $\kappa'$ is $\bar A$, and, as in Step (ii) of the proof of Proposition 13.5.5, $R_2/\mathfrak{p}_2$ is the local ring of $\bar A$ at the center of $\bar v'$, which is regular. If $\bar v'|_L$ is trivial, then $\bar A = L$, and this local ring is the field $L$.

Step 3: the gluing. Let $\rho = \operatorname{ht}\mathfrak{p}_2 = \dim T$. Lemma 13.5.2, for $R = R_2$, $\nu = v$ and $\nu_1 = v'$, gives $y_1, \dots, y_\rho \in \mathfrak{p}_2$ and $a \in R_2 \setminus \mathfrak{p}_2$ such that $R' = (R_2[y/a])_v$ is regular, $\dim R' = \dim R_2$, and $R'_{\mathfrak{p}'} = T$ for $\mathfrak{p}' = \mathfrak{m}_{v'} \cap R'$. Its proof (Steps 2 to 4) shows that the elements $y'_i = y_i/a$ satisfy $R'/(y')R' \cong R_2/\mathfrak{p}_2$ and are part of a regular system of parameters of $R'$. So $(y')R'$ is a prime of height $\rho$ by (D2). It lies in $\mathfrak{p}'$, because $y_i \in \mathfrak{m}_{v'}$ and $v'(a) = 0$, and $\operatorname{ht}\mathfrak{p}' = \dim T = \rho$. So $\mathfrak{p}' = (y')R'$. Write $y_i = y_i^0/u$ and $a = a^0/u$ with $y_i^0, a^0, u \in A_2$ and $v(u) = 0$. Then $v'(a^0) = 0$. Put $B' = A_2[y_1^0/a^0, \dots, y_\rho^0/a^0]$. Then $y'_i = y_i^0/a^0 \in B'$, and $R' = (B')_v$ by the intermediate ring lemma, because $B' \subseteq R_2[y/a] \subseteq (B')_v$.

Step 4: the extra chart. Put $H_1 = h\prod_{z \in Z} h_z \in C'$. Then $v'(H_1) = 0$ and $A_2 \subseteq C'[1/H_1]$. Write $a^0 = \alpha/H_1^N$ with $\alpha \in C'$. Then $v'(\alpha) = 0$. Put $H = H_1\alpha \in C'$. Then $v'(H) = 0$, and $y_i^0/a^0 = y_i^0H_1^N/\alpha$, so $C' \subseteq B' \subseteq C'[1/H]$. Also $H \in R'$. So Lemma 12.53.4 applies to $J_0$, $f$, $H$ and $B'$. It gives a regular punctual local ring $R^\#$ of $B_0$ with $Z \subseteq A_2 \subseteq R' \subseteq R^\#$. By Lemma 12.49.2, part 1, $R^\# = \mathcal{O}(B_0, J, v)$ for a punctual ideal $J$ of $B_0$.

3. Under (C) each nontrivial coarsening of $v$ is centered at $s$. Parts 1 and 2 give $\mathrm{PLU}(A, v) \Leftrightarrow \mathrm{PLU}(A, v'')$ for each nontrivial proper coarsening $v''$. If $r \ge 2$, then $v_1$ is one of them. The valuation $v_1$ has rank one and is centered at $s$, so it satisfies (C) (Lemma 12.38.15). Theorem 14.42.4, part 3, for $v$ and for $v_1$ makes the pointwise step at each of them equivalent to $\mathrm{PLU}(A, v)$ and to $\mathrm{PLU}(A, v_1)$. $\square$

The proof uses (C) in two places: to read $\mathrm{PLU}(A, v')$ on $B_0$ in Step 1, and in Lemma 12.53.4. It does not use that $v_1$ or any other coarsening has rank one. Both uses need only that $v'$ is centered at the center of the model. So part 2 holds without (C), at every affine model $C$ of $v$ with $\mathfrak{m}_{v'} \cap C = \mathfrak{c}$, and over every field (Theorem 12.57.4).

**Remark 12.53.6 (why the classical reduction is not enough).** We compare the proof with Proposition 13.5.5.

- (O1) Step (i) of Proposition 13.5.5 takes a uniformizing model of the coarsening from Corollary 13.4.6, over a field $k(y_1, \dots, y_d)$, and multiplies its generators by a power $w^N$ to put them into $\mathcal{O}_v$. Nothing in this step relates the model to the punctual ideals of $B_0$. Theorem 12.53.5, part 2, uses $\mathrm{PLU}(A, v')$ instead, and part 1 shows that $\mathrm{PLU}(A, v')$ is necessary for $\mathrm{PLU}(A, v)$.
- (O2) Steps (ii) and (iii) adjoin the fractions $g_i/h$ and $y_i^0/a^0$, whose denominators have $v'$-value $0$. The local ring of the result need not be a punctual local ring of $B_0$ (Example 12.53.12, part 3). Lemmas 12.53.3 and 12.53.4 repair this with the chart $B'[y'/H]$.
- (O3) Without (C), Step 1 of the proof fails, and Proposition 12.53.11 gives the obstruction.
- (O4) Condition (C) does not pass to the models above $B_0$: in Example 12.46.10 the chart $k[t, z, w_3, w_4]$ of the blowup of the origin has $(t)$ as the center of $\operatorname{ord}_t$. This does no harm, because Lemma 12.53.4 measures punctuality relative to $B_0$ only, where (C) holds.

Status: proved here, given Example 12.53.12, Proposition 12.53.11 and Example 12.46.10.

Lean: none.

*Proof.* Each item is a reading of the cited proof or example. $\square$

### Consequences under condition (C)

**Corollary 12.53.7 (a reaching coarsening).** Assume (C) and $r \ge 2$, and assume that the quadratic sequence of $A$ along $v_1$ reaches $\mathcal{O}_{v_1}$. This holds if $v_1$ is discrete, or more generally if $\sum_i\delta_i = \infty$ for this sequence (Lemma 14.40.1, parts 2 and 3). Then $\mathrm{PLU}(A, v_1)$, $\mathrm{PLU}(A, v)$ and the pointwise step at $v$ hold. This applies to each $v$ with $d_1 = 3$: then $v_1$ is discrete.

Status: proved here, given Corollary 14.42.6, Theorem 12.53.5, Theorem 14.42.4, Lemma 12.53.2 and Volume 3, Corollary 2.2.4. For $d_1 = 3$ the proof uses Theorem 13.6.6, from [CP19], through Theorem 12.53.5, part 2, unless the field $L$ of its Step 1 has transcendence degree at most $2$.

Lean: none.

*Proof.* The valuation $v_1$ has rank one and is centered at $s$ by (C). Corollary 14.42.6, part 1, for $v_1$ gives $\mathrm{PLU}(A, v_1)$. Theorem 12.53.5, part 2, with $v' = v_1$ gives $\mathrm{PLU}(A, v)$, and Theorem 14.42.4, part 3, gives the pointwise step. Let $d_1 = 3$. By Lemma 12.53.2, part 2, $\operatorname{rr}(v_1) \le 1$, and $\operatorname{rr}(v_1) \ge 1$ because $v_1$ is nontrivial. So $v_1$ is an Abhyankar valuation of $K/k$ of rational rank $1$, and its value group is $\mathbb{Z}$ by Volume 3, Corollary 2.2.4. $\square$

**Corollary 12.53.8 (the case $d_1 = 2$).** Assume (C), $r \ge 2$ and $d_1 = 2$. Then $\mathrm{PLU}(A, v_1)$, $\mathrm{PLU}(A, v)$ and the pointwise step at $v$ hold.

Status: proved here, given Volume 5, Corollary 3.1.3 (from Proposition 3.1.2 and the theorem of Lipman, Volume 4, Theorem 2.2.1), Volume 5, Theorem 1.2.6, Proposition 14.40.2, Lemma 14.42.3, Theorem 12.53.5, Theorem 14.42.4 and (D1). It uses local uniformization only in transcendence degree at most $2$: Lemma 13.6.1, Proposition 13.6.2 and Theorem 13.6.5. It does not use [CP19].

Lean: none.

*Proof.* Choose $y_1, y_2 \in \mathcal{O}_{v_1}$ whose residues are algebraically independent over $k$. The valuation $v_1$ of $K/k$ has residue transcendence degree $2 = 4 - 2$, so it has local uniformization by Volume 5, Corollary 3.1.3, which works over the field $k(y_1, y_2)$ with Proposition 3.1.2. So there is an affine model $B$ of $v_1$ over $k$ with $y_1, y_2 \in B$ whose local ring $B_{\mathfrak{c}}$ at its center $\mathfrak{c}$ is regular. Its residue field lies in $\kappa_1$ and contains the residues of $y_1$ and $y_2$, so it has transcendence degree $2$, and (D1) gives $\dim B_{\mathfrak{c}} = 2$. By the theorem of Abhyankar (Volume 5, Theorem 1.2.6), the quadratic sequence of $B_{\mathfrak{c}}$ along $v_1$ reaches $\mathcal{O}_{v_1}$. So condition (Q) of Proposition 14.40.2 holds for $v_1$ over $k$, and part 2 of that proposition gives $\mathrm{PLU}(B_0)$ for $v_1$. This is $\mathrm{PLU}(A, v_1)$ by Lemma 14.42.3, because $v_1$ is centered at $s$. Theorem 12.53.5, part 2, gives $\mathrm{PLU}(A, v)$. In its proof $L \subseteq \kappa_1$ has transcendence degree at most $2$. Theorem 14.42.4, part 3, gives the pointwise step. $\square$

**Proposition 12.53.9 (the case $d_1 = 1$).** Assume (C), $r \ge 2$ and $d_1 = 1$.

1. Then $r = 2$. The statements $\mathrm{PLU}(A, v)$, $\mathrm{PLU}(A, v_1)$, the pointwise step at $v$ and the pointwise step at $v_1$ are equivalent. Theorem 12.53.5, part 2, uses here only Lemma 13.6.1 and Proposition 13.6.2.
2. Each of the following conditions implies $\mathrm{PLU}(A, v_1)$.
   1. Condition (Q) of Proposition 14.40.2 holds for $v_1$ over $k$.
   2. Statement 3 of Theorem 14.39.6, part 3, holds for $\mu = v_1$ with $C_0 = B_0$: each affine model $C \supseteq B_0$ of $v_1$ lies in an affine model $B$ with $\mathrm{PLU}(B)$.
   3. The quadratic sequence of $A$ along $v_1$ reaches $\mathcal{O}_{v_1}$ (Corollary 12.53.7).
   4. The valuation $v_1$ is a Gauss extension as in Proposition 12.53.10.
3. Let $y \in \mathcal{O}_{v_1}$ have a residue $\bar y$ that is transcendental over $k$. Then $v_1$ is a valuation of the function field $K/k(y)$ of transcendence degree $3$, with residue field $\kappa_1$ algebraic over $k(y)$. For each affine model $B$ of $v_1$ over $k$ with $y \in B$, the ring $B' = S^{-1}B$, with $S = k[y] \setminus \{0\}$, is an affine model of $v_1$ over $k(y)$ with the same local ring $B_{\mathfrak{c}}$ at the center. If $B_{\mathfrak{c}}$ is regular, then $\dim B_{\mathfrak{c}} = 3$. The punctual ideals and punctual local rings of $B$ and of $B'$ correspond, and $\mathrm{PLU}(B)$ over $k$ is equivalent to $\mathrm{PLU}(B')$ over $k(y)$. If $\mathrm{PLU}(B)$ holds for each affine model $B \supseteq B_0 \cup \{y\}$ of $v_1$ over $k$ with $B_{\mathfrak{c}}$ regular, then condition 2 of part 2 holds.

Status: proved here, given Lemma 12.53.2, Theorem 12.53.5, Proposition 14.40.2, Theorem 14.39.6, Lemma 14.42.3, Corollary 12.53.7, Proposition 12.53.10, Volume 5, Lemma 1.4.2, Lemma 14.21.4, (D1) and [AM69, Proposition 3.11]. The last claim of part 3 uses local uniformization of $v_1$ from Corollary 13.5.7, a result of this project. For a valuation with residue transcendence degree $1$ that corollary uses Corollary 13.4.6 with $\mathrm{LU}(p, 3)$ over the field $k(y)$, that is, Theorem 13.6.6, which cites [CP19].

Lean: none.

*Proof.* 1. Lemma 12.53.2, part 4, gives $r = 2$. Theorem 12.53.5, part 3, gives the equivalences. In the proof of its part 2, $L \subseteq \kappa_1$ has transcendence degree at most $1$.

2. Under condition 1, Proposition 14.40.2, part 2, gives $\mathrm{PLU}(B_0)$ for $v_1$. Under condition 2, Theorem 14.39.6, part 3, gives $\mathrm{PLU}(C)$ for each affine model $C \supseteq B_0$, in particular for $C = B_0$. In both cases Lemma 14.42.3 turns $\mathrm{PLU}(B_0)$ into $\mathrm{PLU}(A, v_1)$, because $v_1$ is centered at $s$. Condition 3 is Corollary 12.53.7, and it is condition 1 with the model $B_0$. Condition 4 is Proposition 12.53.10 for the model $B_0$.

3. A nonzero $P \in k[y]$ has residue $P(\bar y) \ne 0$, so $v_1(P) = 0$. So $k(y) \subseteq \mathcal{O}_{v_1}$, and by Volume 5, Lemma 1.4.2, $v_1$ is a valuation of $K/k(y)$. Its residue field $\kappa_1$ has transcendence degree $1$ over $k$ and contains $\bar y$, so it is algebraic over $k(y)$. The elements of $S$ are units of $\mathcal{O}_{v_1}$, so $B' = S^{-1}B \subseteq \mathcal{O}_{v_1}$ is a finitely generated $k(y)$-algebra with fraction field $K$, and $S$ does not meet the center $\mathfrak{c}$ of $v_1$ on $B$. So $B'_{\mathfrak{c}B'} = B_{\mathfrak{c}}$. Its residue field lies in $\kappa_1$ and contains $\bar y$, so (D1) over $k$ gives $\dim B_{\mathfrak{c}} = 4 - 1 = 3$. By Lemma 14.21.4, $\mathcal{O}(B, L, v_1) = \mathcal{O}(B_{\mathfrak{c}}, LB_{\mathfrak{c}}, v_1)$ for each nonzero ideal $L$ of $B$, and the same holds for $B'$. An ideal is punctual if and only if its extension to $B_{\mathfrak{c}}$ contains a power of the maximal ideal. Each ideal of $B_{\mathfrak{c}}$ is the extension of its contraction to $B$ and to $B'$ [AM69, Proposition 3.11]. So the punctual local rings of $B$ and of $B'$ are the same rings, and $\mathrm{PLU}(B)$ is equivalent to $\mathrm{PLU}(B')$. For the last claim, let $C \supseteq B_0$ be an affine model of $v_1$ over $k$. By Corollary 13.5.7, $v_1$ has local uniformization, so there is an affine model $B \supseteq C \cup \{y\}$ of $v_1$ over $k$ with $B_{\mathfrak{c}}$ regular. By hypothesis $\mathrm{PLU}(B)$ holds. $\square$

So in the case $d_1 = 1$ the pointwise step is a rank one problem in dimension $3$ over the field $k(y)$, which is not perfect. Several results of Chapter 14 are stated over an arbitrary base field and apply there: Proposition 14.40.2, with its part 5 for discrete valuations, Theorem 14.41.2, and Proposition 14.41.6. Theorem 12.49.5 needs a residue field equal to the ground field, and here the residue field $\kappa_1$ is a proper algebraic extension of $k(y)$ in general. Theorem 14.39.9 needs a perfect ground field in which the ground field is algebraically closed in the function field.

**Proposition 12.53.10 (split Gauss extensions).** Let $L' \subseteq K$ be a subfield that contains $k$, with $\operatorname{trdeg}_k L' = 3$, and let $x \in K$ be transcendental over $L'$ with $K = L'(x)$. Let $\mu$ be a nontrivial valuation of $L'/k$ of rank one, and assume that $\mathrm{PLU}(E)$ holds for $\mu$ at each affine model $E$ of $\mu$ over $k$. For $P = \sum_ic_ix^i \in L'[x]$ put $v_1(P) = \min_i \mu(c_i)$.

1. The map $v_1$ extends to a valuation of $K/k$ of rank one, the *Gauss extension* of $\mu$. Its value group is the value group of $\mu$, and its residue field is $\kappa_\mu(\bar x)$, with $\bar x$ transcendental over $\kappa_\mu$.
2. $\mathrm{PLU}(C)$ holds for $v_1$ at each affine model $C$ of $v_1$ over $k$.
3. Let $v$ be centered at $s$, with $r \ge 2$ and (C), and assume that its coarsest nontrivial coarsening is this $v_1$. Then $\mathrm{PLU}(A, v_1)$, $\mathrm{PLU}(A, v)$ and the pointwise step at $v$ hold.

Status: proved here, given Theorem 14.39.6, Lemma 14.42.3, Theorem 12.53.5, Theorem 14.42.4 and [Mat, Theorems 19.3 and 19.5]. Part 3 uses local uniformization in transcendence degree $\operatorname{trdeg}_k \kappa_\mu + 1$ through Theorem 12.53.5, part 2.

Lean: none.

*Proof.* 1. We call $P \in L'[x]$ *normalized* if its coefficients lie in $\mathcal{O}_\mu$ and one of them is $1$. Each nonzero $P$ is $cP_0$ with $c \in L'$, $\mu(c) = v_1(P)$ and $P_0$ normalized: take for $c$ a coefficient of least value. For normalized $P_0$ and $Q_0$, the reductions $\bar P_0, \bar Q_0 \in \kappa_\mu[x]$ are nonzero, so $\bar P_0\bar Q_0 \ne 0$. So $P_0Q_0$ has a coefficient of value $0$, and $v_1(P_0Q_0) = 0$. This gives $v_1(PQ) = v_1(P) + v_1(Q)$. The inequality $v_1(P + Q) \ge \min(v_1(P), v_1(Q))$ is clear. So $v_1(P/Q) = v_1(P) - v_1(Q)$ is a valuation of $K$, trivial on $k$, with the value group of $\mu$. It has rank one. The residue field and the transcendence of $\bar x$ are Exercise 5.

2. Step 1: a model of product form. Let $C$ be an affine model of $v_1$ over $k$, with generators $P_j/Q_j$, where $P_j, Q_j \in L'[x]$. Divide $P_j$ and $Q_j$ by a coefficient of $Q_j$ of least value. Then $Q_j$ is normalized, and $v_1(P_j) \ge v_1(Q_j) = 0$, so the coefficients of $P_j$ lie in $\mathcal{O}_\mu$. Let $E'$ be the $k$-algebra generated by these coefficients and by a finite set of elements of $\mathcal{O}_\mu$ that generates $L'$ over $k$. Then $E'$ is an affine model of $\mu$ over $k$. Let $\mathfrak{n}$ be its center, put $s_C = \prod_jQ_j \in E'[x]$, and put $B = E'[x][1/s_C]$. Then $v_1(s_C) = 0$, $C \subseteq B \subseteq \mathcal{O}_{v_1}$, and $B$ has fraction field $K$. By the definition of $v_1$, a polynomial in $E'[x]$ has positive value if and only if all its coefficients lie in $\mathfrak{n}$. So the center of $v_1$ on $E'[x]$ is $\mathfrak{n}E'[x]$, and its center on $B$ is $\mathfrak{n}B$.

Step 2: $\mathrm{PLU}(B)$. Let $Z \subseteq \mathcal{O}_{v_1}$ be finite. Write each $z \in Z$ as $P_z/Q_z$ with $Q_z$ normalized, as in Step 1. Let $G$ be the finite set of the coefficients of all $P_z$ and $Q_z$. By $\mathrm{PLU}(E')$ there is a punctual ideal $\bar L$ of $E'$ such that $\bar T = \mathcal{O}(E', \bar L, \mu)$ is regular and contains $G$. The ideal $\mathfrak{n}^N$ is finitely generated and lies in $\bar LE'_{\mathfrak{n}}$ for some $N$, so there is $t \in E' \setminus \mathfrak{n}$ with $t\mathfrak{n}^N \subseteq \bar L$. Put $L = \bar LB$. Then $t(\mathfrak{n}B)^N \subseteq L$, and $t$ is a unit of $B_{\mathfrak{n}B}$, because $v_1(t) = \mu(t) = 0$. So $L$ is a punctual ideal of $B$. Let $l \in \bar L$ be $\mu$-minimal. Each element of $L$ is $\sum_il_ib_i$ with $l_i \in \bar L$ and $b_i \in B \subseteq \mathcal{O}_{v_1}$, so $l$ is $v_1$-minimal in $L$. Put $\bar E = E'[\bar L/l]$, with center $\bar{\mathfrak{n}}$ for $\mu$, so that $\bar T = \bar E_{\bar{\mathfrak{n}}}$. Then $B[L/l] = \bar E[x][1/s_C]$. As in Step 1, the center of $v_1$ on it is generated by $\bar{\mathfrak{n}}$, and its local ring there is
$$\mathcal{O}(B, L, v_1) = \bar E[x]_{\bar{\mathfrak{n}}\bar E[x]} = \bar T[x]_{\mathfrak{m}_{\bar T}\bar T[x]}.$$
The ring $\bar T[x]$ is regular [Mat, Theorem 19.5], so this localization is regular [Mat, Theorem 19.3]. The coefficients of $P_z$ and $Q_z$ lie in $\bar T$, and $Q_z$ has a coefficient equal to $1$, so $Q_z \notin \mathfrak{m}_{\bar T}\bar T[x]$. So $z = P_z/Q_z$ lies in this ring. This proves $\mathrm{PLU}(B)$.

Step 3. The valuation $v_1$ has rank one and is nontrivial. By Steps 1 and 2, each affine model of $v_1$ lies in an affine model $B$ with $\mathrm{PLU}(B)$. So statement 3 of Theorem 14.39.6, part 3, holds for each affine model $C_0$, and statement 2 gives $\mathrm{PLU}(C_0)$.

3. By (C), $v_1$ is centered at $s$, and part 2 for $C = B_0$ with Lemma 14.42.3 gives $\mathrm{PLU}(A, v_1)$. Theorem 12.53.5, part 2, and Theorem 14.42.4, part 3, give the rest. $\square$

### Without condition (C)

**Proposition 12.53.11 (punctual uniformization freezes the coarsening).** Let $C$ be an affine model of $v$ over $k$ with center $\mathfrak{c}$. Let $v'$ be a coarsening of $v$ with $\mathcal{O}_{v'} \ne K$ whose center $\mathfrak{p}' = \mathfrak{m}_{v'} \cap C$ is not $\mathfrak{c}$. Assume $\mathrm{PLU}(C)$.

1. $C_{\mathfrak{p}'} = \mathcal{O}_{v'}$.
2. $\mathcal{O}_{v'}$ is a discrete valuation ring, $\operatorname{ht}\mathfrak{p}' = 1$, and $\operatorname{trdeg}_k \kappa' = 3$.
3. Each coarsening $v''$ of $v$ with $\mathcal{O}_{v''} \subsetneq \mathcal{O}_{v'}$ has the center $\mathfrak{c}$ on $C$.
4. Let $r \ge 2$, assume that (C) fails, and assume $\mathrm{PLU}(A, v)$. Let $\mathfrak{p}_1 = \mathfrak{m}_{v_1} \cap A$. Then $A_{\mathfrak{p}_1} = \mathcal{O}_{v_1}$, the valuation $v_1$ is discrete, $d_1 = 3$, and $v_1$ is an Abhyankar valuation of $K/k$. The coarsening $w$ of Section 12.38 (before Proposition 12.38.22) is $v_1$. The valuation $v$ is an Abhyankar valuation if and only if $\bar v$ is an Abhyankar valuation of $\kappa_1/k$.

Status: proved here, given Proposition 14.39.3, Volume 3, Lemma 1.1.8, Lemma 13.5.1, Lemma 12.38.15, Lemma 14.42.3, Lemma 12.53.2 and (D1).

Lean: none.

*Proof.* 1. By Proposition 14.39.3, part 1, each punctual local ring of $C$ lies in $C_{\mathfrak{p}'}$. By $\mathrm{PLU}(C)$, each finite subset of $\mathcal{O}_v$ lies in a punctual local ring. So $\mathcal{O}_v \subseteq C_{\mathfrak{p}'}$, and $C_{\mathfrak{p}'}$ is a valuation ring of $K$ (Volume 3, Lemma 1.1.8, part 1). Also $C_{\mathfrak{p}'} \subseteq \mathcal{O}_{v'}$, and $\mathfrak{m}_{v'} \cap C_{\mathfrak{p}'} = \mathfrak{p}'C_{\mathfrak{p}'}$. Let $x \in \mathcal{O}_{v'} \setminus C_{\mathfrak{p}'}$. Then $1/x$ lies in the maximal ideal of the valuation ring $C_{\mathfrak{p}'}$, so $1/x \in \mathfrak{m}_{v'}$, and $1 = x \cdot (1/x) \in \mathfrak{m}_{v'}$. This is false. So $C_{\mathfrak{p}'} = \mathcal{O}_{v'}$.

2. The ring $C_{\mathfrak{p}'}$ is Noetherian, and it is not $K$. By Volume 3, Lemma 1.1.8, part 5, it is a discrete valuation ring. So $\operatorname{ht}\mathfrak{p}' = 1$, and (D1) gives $\operatorname{trdeg}_k \kappa' = 4 - 1 = 3$.

3. Let $v''$ be such a coarsening. We have $\mathfrak{m}_{v'} \subseteq \mathfrak{m}_{v''}$ by Lemma 13.5.1, part 1, applied to the coarsening $v'$ of $v''$. So $\mathfrak{m}_{v'}$ is a prime ideal of $\mathcal{O}_{v''}$. It is not zero, because $\mathcal{O}_{v'} \ne K$. It is not $\mathfrak{m}_{v''}$: for $x \in \mathcal{O}_{v'} \setminus \mathcal{O}_{v''}$ we have $1/x \in \mathfrak{m}_{v''}$, and $1/x \in \mathfrak{m}_{v'}$ would give $1 \in \mathfrak{m}_{v'}$. So $\mathcal{O}_{v''}$ has dimension at least $2$, and it is not Noetherian (Volume 3, Lemma 1.1.8, part 5). If the center of $v''$ on $C$ were not $\mathfrak{c}$, parts 1 and 2 for $v''$ would make $\mathcal{O}_{v''}$ a discrete valuation ring.

4. By Lemma 12.38.15, $v_1$ is not centered at $s$, so the center $\mathfrak{p}'_0 = \mathfrak{m}_{v_1} \cap B_0$ is not $\mathfrak{b}$. By Lemma 14.42.3, $\mathrm{PLU}(B_0)$ holds. Parts 1 and 2 for $C = B_0$ and $v' = v_1$ give $\mathcal{O}_{v_1} = (B_0)_{\mathfrak{p}'_0} = A_{\mathfrak{p}_1}$, a discrete valuation ring, and $d_1 = 3$. So $\operatorname{rr}(v_1) + d_1 = 1 + 3 = 4$. By part 3, each coarsening strictly finer than $v_1$ is centered at $s$, so $w = v_1$. The last claim is Lemma 12.53.2, part 3. $\square$

For the classes of Problem 12.46.13 with (C) failing at $A$, part 4 is a necessary condition for $\mathrm{PLU}(A, v)$. In class 3 it recovers Remark 14.42.5: if $\operatorname{ht}\mathfrak{p}_w \ge 2$, then $\mathrm{PLU}(A, v)$ fails. It also shows that $\mathrm{PLU}(A, v)$ fails if $w \ne v_1$ or if $A_{\mathfrak{p}_1}$ is not a discrete valuation ring. In class 4 it gives the shape of each $v$ with $\mathrm{PLU}(A, v)$: $v_1$ is the divisorial valuation of the prime $\mathfrak{p}_1$ of height $1$, and $\bar v$ is an Abhyankar valuation of $\kappa_1$, a field of transcendence degree $3$. In class 5 the condition is new: $\mathrm{PLU}(A, v)$ needs $A_{\mathfrak{p}_1} = \mathcal{O}_{v_1}$ and a valuation $\bar v$ of $\kappa_1/k$ that is not an Abhyankar valuation.

### Two examples of rank 2

We build both examples from the valuation of Example 12.38.29 in three variables. Let $k$ be a field of characteristic $p > 0$, and let $t$, $z$, $\theta$, $u_1 = 1/\theta$, $u_2 = z$ and $u_3 = x_3$ be as in Example 12.38.29. Put $F' = k(u_1, u_2, u_3)$ and $E = k(u_1, u_2)$, and let $\mu$ be the restriction to $F'$ of the valuation of Example 12.38.29. Since $1/t = \theta^p - \theta$, we have $E = k(t, z, \theta)$, and $E$ is an immediate extension of degree $p$ of $k(t, z)$. So $\mu|_E$ has value group $\Gamma_p$ and residue field $k$. On $F'$, $\mu(\sum_ic_iu_3^i) = \min_i(\mu(c_i) + i\sqrt 2)$ for $c_i \in E$. Since $\sqrt 2 \notin \mathbb{Q} = \mathbb{Q}\Gamma_p$, $\mu$ is a product valuation of $F'/k$ over $E$ with the product coordinate $u_3$ (Definition 12.48.1). It has rank one, value group $\Gamma_p + \mathbb{Z}\sqrt 2$ of rational rank $2$, and residue field $k$. Since $2 + 0 < 3$, it is not an Abhyankar valuation. Let $D_0 = k[u_1, u_2]$. Its center is $(u_1, u_2)$, because $\mu(u_1) = 1/p$ and $\mu(u_2) = p - 1/p$ (Example 12.48.5). Its local ring there is regular of dimension $2$, and its quadratic sequence along $\mu|_E$ reaches $\mathcal{O}_{\mu|_E}$ by Volume 5, Theorem 1.2.6. So Theorem 12.49.5, with $n = 3$ and $m = 2$, gives $\mathrm{PLU}(C)$ for $\mu$ at each affine model $C$ of $\mu$ over $k$. In particular $\mu$ has local uniformization: a finite subset of $\mathcal{O}_\mu$ lies in an affine model $C$, and $\mathrm{PLU}(C)$ puts it into a regular local ring of a chart of $C$.

**Example 12.53.12 (a composite with a discrete coarsening).** Let $x$ be transcendental over $F'$, and put $K = F'(x)$. For a nonzero $g \in F'[x]$ write $g = x^ag_1$ with $g_1(0) \ne 0$, and put
$$v(g) = (a, \mu(g_1(0))) \in \mathbb{Z} \times \mathbb{R},$$
with the lexicographic order. This is the composite of the $x$-adic valuation $\operatorname{ord}_x$ of $F'(x)$, whose residue field is $F'$, with $\mu$. So $v$ is a valuation of $K/k$ of rank $2$ and rational rank $3$, with residue field $k$. Here $v_1 = \operatorname{ord}_x$, $\kappa_1 = F'$, $d_1 = 3$ and $\bar v = \mu$, and $v$ is not an Abhyankar valuation. Let $D = k[x, xu_1, xu_2, xu_3]$, a polynomial ring in four variables with fraction field $K$, and let $A = D_{\mathfrak{d}}$ with $\mathfrak{d} = (x, xu_1, xu_2, xu_3)$.

1. The valuation $v$ is centered at the origin $\mathfrak{d}$ of $\operatorname{Spec} D = \mathbb{A}^4_k$ and satisfies (C) there. By Corollary 12.53.7, $\mathrm{PLU}(A, v)$ and the pointwise step hold. In the proof of Theorem 12.53.5, part 2, for this $v$, the field $L$ of Step 1 is $F'$ if $\operatorname{ht}\mathfrak{q} = 1$, and then the local uniformization of $\mu$ above applies. Otherwise $\operatorname{trdeg}_k L \le 2$. So for this valuation the proof does not use [CP19].
2. *The explicit form.* The ring $\mathcal{O}(D, \mathfrak{d}, v_1)$ is $k[x, u_1, u_2, u_3]_{(x)} = \mathcal{O}_{v_1}$. Let $\bar E = k[u][g_1/h, \dots, g_m/h]$ be an affine model of $\mu$ over $k$, with $g_i, h \in k[u] = k[u_1, u_2, u_3]$ and $h \ne 0$, whose local ring at its center $\bar{\mathfrak{n}}$ is regular. Let $d$ be the degree of $h$, and put $T = x/h$, $H_0 = x^dh$ and $h' = xH_0 = x^{d+1}h$. Then $H_0 \in D$, $D \subseteq \bar E[T] \subseteq D[1/h']$, and the local ring $R^* = \bar E[T]_{(\bar{\mathfrak{n}}, T)}$ of $\bar E[T]$ at the center of $v$ is a regular punctual local ring of $D$. Each finite set $Z \subseteq \mathcal{O}_v$ lies in such a ring $R^*$.
3. *A chart of the classical reduction that is not punctual.* Put $w = u_2/u_1$, so $\mu(w) = p - 2/p > 0$, and $T_{\rm cl} = k[x, u_1, w, u_3]$. Then $T_{\rm cl}$ contains $D$, and its local ring $R_{\rm cl}$ at the center $(x, u_1, w, u_3)$ of $v$ is regular. This is the output of Steps (ii) and (iii) of the proof of Proposition 13.5.5 from $k[x, u]$ with $\bar A = k[u_1, w, u_3]$, the blowup of $(u_1, u_2)$ with the denominator $u_1$, which has $v_1$-value $0$. It is an instance of (O2) of Remark 12.53.6. The ring $R_{\rm cl}$ is not a punctual local ring of $D$. The ring $T^\# = k[x/u_1, u_1, w, u_3]$ satisfies $D \subseteq T^\# \subseteq D[1/h]$ with $h = x^2u_1$, and its local ring $R^\#$ at the center of $v$ is a regular punctual local ring of $D$ that contains $R_{\rm cl}$. It is the ring $R^\#$ of Lemma 12.53.3 for $R' = R_{\rm cl}$, $\mathfrak{p}' = xR_{\rm cl}$ and $H = u_1$. In Lemma 12.53.4, with $J = \mathfrak{d}$, $f = x$ and $C' = k[x, u]$, we have $H = H_0/f$ with $H_0 = xu_1$ and $e = 1$, and $fH_0 = h$.
4. *A model where the coarsening is not centered at the closed point.* Let $C = k[x^2, x^3, u_1, u_2, u_3] = k[u] + x^2k[x, u]$. The center of $v_1$ on $C$ is $\mathfrak{p}' = x^2k[x, u]$, which is not the center of $v$. The ring $C_{\mathfrak{p}'}$ is not integrally closed. So $C_{\mathfrak{p}'} \ne \mathcal{O}_{v_1}$, and $\mathrm{PLU}(C)$ fails by Proposition 12.53.11.

Status: proved here, given Example 12.38.29, Definition 12.48.1, Theorem 12.49.5, Volume 5, Theorem 1.2.6, Corollary 12.53.7, Lemmas 12.49.2, 12.53.3, 12.53.4 and 14.39.1, Proposition 12.53.11, Volume 3, Lemma 1.1.8, and [Mat, Theorems 19.3 and 19.5].

Lean: none.

*Proof.* The elements $x, xu_1, xu_2, xu_3$ generate $K$ over $k$, so they are algebraically independent, and $D$ is a polynomial ring.

1. We have $v(x) = (1, 0)$ and $v(xu_i) = (1, \mu(u_i))$, all positive, so the center of $v$ on $D$ is the maximal ideal $\mathfrak{d}$. Also $v_1(x) = v_1(xu_i) = 1 > 0$, so $v_1$ is centered at the origin, and (C) holds. The valuation $v_1 = \operatorname{ord}_x$ is discrete, so Corollary 12.53.7 applies. If $\operatorname{ht}\mathfrak{q} = 1$, the ring $T = C'_{\mathfrak{q}}$ of Step 1 is a regular local ring of dimension $1$ dominated by $\mathcal{O}_{v_1}$, so it is a valuation ring, and it equals $\mathcal{O}_{v_1}$ by the argument of Proposition 12.53.11, part 1. Then $L = \kappa_1 = F'$. Otherwise (D1) gives $\operatorname{trdeg}_k L \le 2$.

2. The element $x$ is $v$-minimal and $v_1$-minimal in $\mathfrak{d}$, and $D[\mathfrak{d}/x] = k[x, u_1, u_2, u_3]$. The center of $\operatorname{ord}_x$ on it is $(x)$, and its local ring there is the valuation ring of $\operatorname{ord}_x$. The ring $\bar E[T]$ is a polynomial ring over $\bar E$. An element $\sum_je_jT^j$ with $e_j \in \bar E$ has positive value if and only if $e_0 \in \bar{\mathfrak{n}}$, because $v(T) = (1, -\mu(h)) > 0$ and the elements of $\bar E$ have values $(0, \cdot)$. So the center of $v$ on $\bar E[T]$ is $(\bar{\mathfrak{n}}, T)$, and $R^*$ is a localization of the regular ring $\bar E_{\bar{\mathfrak{n}}}[T]$ at a prime, so it is regular [Mat, Theorems 19.5 and 19.3]. It contains $x = hT$ and $xu_i$, so $D \subseteq \bar E[T]$. Since $h$ has degree $d$, $H_0 = x^dh$ is a polynomial in $x$ and the $xu_i$, so $H_0 \in D$. In $D[1/h']$ we have $1/x = H_0/h'$, so $u_i = xu_i/x$ lies there, and $1/h = x^{d+1}/h'$ and $T = x^{d+2}/h'$. So $\bar E[T] \subseteq D[1/h']$. The ideal $\mathfrak{d}R^*$ is $xR^*$, because $u_i \in R^*$, and $x^{d+2} = h'T \in h'R^*$. So $\mathfrak{d}R^* \subseteq \sqrt{h'R^*}$, and Lemma 12.49.2, part 1, shows that $R^*$ is a punctual local ring of $D$.

Let $Z \subseteq \mathcal{O}_v$ be finite. Write each $z \in Z$ as $z = x^ac/q$ with $a \in \mathbb{Z}$, $c, q \in k[u][x]$, $c_0 = c(0, u) \ne 0$ and $q_0 = q(0, u) \ne 0$. Then $v(z) = (a, \mu(c_0/q_0)) \ge 0$, so $a \ge 1$, or $a = 0$ and $c_0/q_0 \in \mathcal{O}_\mu$. By the local uniformization of $\mu$ there is $\bar E$ as above that contains the elements $c_0/q_0$ of the $z$ with $a = 0$. We multiply $h$ and the $g_i$ by $\prod_{z \in Z} q_0$. This does not change $\bar E$, and afterwards each $q_0$ divides $h$ in $k[u]$. Write $q = q_0 + xq'$ with $q' \in k[u][x]$. Then $q = q_0(1 + (h/q_0)Tq')$, and the second factor is a unit of $R^*$. If $a = 0$, then $c/q_0 = c_0/q_0 + T(h/q_0)c'$ with $c = c_0 + xc'$, and this lies in $\bar E[T]$. If $a \ge 1$, then $x^ac/q_0 = T^a(h^a/q_0)c \in \bar E[T]$. So $Z \subseteq R^*$. This is the ring $R^\#$ of the proof of Theorem 12.53.5 with the trivial gluing $y_1 = x$, $a = 1$, and with $H = h$.

3. The elements $x, u_1, w, u_3$ generate $K$, so $T_{\rm cl}$ is a polynomial ring, and $u_2 = u_1w$. Its center for $v$ is $(x, u_1, w, u_3)$, because all four generators have positive value. Assume that $R_{\rm cl}$ is a punctual local ring of $D$. The element $u_1$ is a regular parameter of $R_{\rm cl}$, so $\mathfrak{Q} = u_1R_{\rm cl}$ is a prime of height $1$, and $(R_{\rm cl})_{\mathfrak{Q}}$ is a discrete valuation ring. The element $x$ is not in $\mathfrak{Q}$, so $\mathfrak{Q} \cap D \ne \mathfrak{d}$. Lemma 14.39.1 gives $(R_{\rm cl})_{\mathfrak{Q}} = D_{\mathfrak{Q} \cap D}$. Since $x \notin \mathfrak{Q}$, this ring is the localization of $D[1/x] = k[x^{\pm 1}, u]$ at $\mathfrak{Q}' = \mathfrak{Q} \cap k[x^{\pm 1}, u]$. We claim that $\mathfrak{Q}' = (u_1, u_2)$. Both elements lie in $\mathfrak{Q}$. Conversely, write $P \in \mathfrak{Q}'$ as $P = P_0(x, u_2, u_3) + u_1P_1$. In $k[x^{\pm 1}, u_1, w, u_3]$ we get $P_0(x, u_1w, u_3) \in u_1k[x^{\pm 1}, u_1, w, u_3]$, and $u_1 = 0$ gives $P_0(x, 0, u_3) = 0$. So $u_2$ divides $P_0$, and $P \in (u_1, u_2)$. So $D_{\mathfrak{Q} \cap D}$ has dimension $2$, and it is not a discrete valuation ring. This contradiction shows that $R_{\rm cl}$ is not punctual. For $T^\#$: in $D[1/h]$ we have $1/x = xu_1/h$, $1/u_1 = x^2/h$ and $x/u_1 = x^3/h$, so $u_i$, $w$ and $x/u_1$ lie in $D[1/h]$. The center of $v$ on $T^\#$ is generated by its four generators, because $v(x/u_1) = (1, -1/p) > 0$, so $R^\#$ is regular. The ideal $\mathfrak{d}R^\#$ is $xR^\#$, and $x^3 = h \cdot (x/u_1)$, so Lemma 12.49.2, part 1, makes $R^\#$ punctual. The center of $v_1$ on $R_{\rm cl}$ is $xR_{\rm cl}$, and $v_1(u_1) = 0$. With $Y_1 = x/u_1$ the ring $R_{\rm cl}[Y_1]$ has $T^\#$ as a subring with the same local ring at the center of $v$, so $R^\#$ is the ring of Lemma 12.53.3, and it contains $R_{\rm cl}$.

4. An element $a(u) + x^2b$ of $C$ has positive $\operatorname{ord}_x$ if and only if $a = 0$, so $\mathfrak{p}' = x^2k[x, u]$, and $u_1 \in \mathfrak{c} \setminus \mathfrak{p}'$. The element $x = x^3/x^2$ is integral over $C$, since $x^2 \in C$. If $x = c/q$ with $c \in C$ and $q = q_0(u) + x^2b \in C \setminus \mathfrak{p}'$, then $q_0 \ne 0$, and the coefficient of $x$ in $xq = c$ is $q_0$, while the elements of $C$ have no term of degree $1$ in $x$. So $x \notin C_{\mathfrak{p}'}$, and $C_{\mathfrak{p}'}$ is not integrally closed. A valuation ring is integrally closed (Volume 3, Lemma 1.1.8, part 4), so $C_{\mathfrak{p}'} \ne \mathcal{O}_{v_1}$, and Proposition 12.53.11, part 1, shows that $\mathrm{PLU}(C)$ fails. This is the argument of Example 14.39.13. $\square$

**Example 12.53.13 (a composite with a Gauss coarsening).** Let $y$ be transcendental over $F'$, put $K = F'(y)$, and let $v_1$ be the Gauss extension of $\mu$ (Proposition 12.53.10, with $L' = F'$ and $x = y$). It has rank one, value group $\Gamma_p + \mathbb{Z}\sqrt 2$, and residue field $k(\bar y)$. Let $v$ be the composite of $v_1$ with the $\bar y$-adic valuation $\operatorname{ord}_{\bar y}$ of $k(\bar y)$: for $f \in K^\times$ choose $c \in F'$ with $\mu(c) = v_1(f)$, and put
$$v(f) = (v_1(f), \operatorname{ord}_{\bar y}(\overline{f/c})) \in \mathbb{R} \times \mathbb{Z},$$
with the lexicographic order. The second entry does not depend on $c$, because two choices differ by a unit of $\mathcal{O}_\mu$, whose residue lies in $k^\times$. Then $v$ has rank $2$, rational rank $3 = 2 + 1$, and residue field $k$, and $d_1 = 1$. Neither $v_1$ nor $v$ is an Abhyankar valuation, since $2 + 1 < 4$ and $3 + 0 < 4$. Let $D' = k[u_1, u_2, u_3, u_1y]$, a polynomial ring with fraction field $K$, and let $A'$ be its local ring at the origin.

1. The valuation $v$ is centered at the origin of $\operatorname{Spec} D'$ and satisfies (C) there.
2. $\mathrm{PLU}(A', v_1)$, $\mathrm{PLU}(A', v)$ and the pointwise step at $v$ hold.
3. The valuation $v_1$ is not discrete, and we do not know whether the quadratic sequence of $A'$ along $v_1$ reaches $\mathcal{O}_{v_1}$.

Status: proved here, given Proposition 12.53.10, Theorem 12.49.5, Theorem 12.53.5 (with Lemma 13.6.1 and Proposition 13.6.2 only) and Theorem 14.42.4.

Lean: none.

*Proof.* The four elements $u_1, u_2, u_3, u_1y$ generate $K$, so they are algebraically independent. We have $v_1(u_i) = \mu(u_i) > 0$ and $v_1(u_1y) = \mu(u_1) = 1/p > 0$. So $v_1$, and hence $v$, has the origin as its center on $D'$, and (C) holds. The valuation $\mu$ has $\mathrm{PLU}$ at each affine model by Theorem 12.49.5, as shown before Example 12.53.12. So Proposition 12.53.10, part 3, gives part 2. In Theorem 12.53.5, part 2, the field $L$ lies in $\kappa_1 = k(\bar y)$, so local uniformization in transcendence degree at most $1$ suffices. The value group of $v_1$ is not cyclic, so $v_1$ is not discrete. $\square$

On the coordinates $k[u_1, u_2, u_3, y]$ the center of $v_1$ is $(u_1, u_2, u_3)$, which is not maximal, so (C) fails there. The change to $u_1y$ makes (C) hold. In Example 12.53.12 the coordinates $xu_i$ play the same role.

### Abhyankar valuations with an inseparable residue field

**Remark 12.53.14 (class 6 in rank at least 2).** Let $k$ be imperfect, and let $v$ be an Abhyankar valuation of $K/k$ of rank $r \ge 2$ that satisfies (C), with $\kappa_v$ not separable over $k$. This is class 6 of Problem 12.46.13. By Lemma 12.53.2, part 3, $v_1$ and $\bar v$ are Abhyankar valuations.

- If $d_1 = 3$, then $v_1$ is discrete, and Corollary 12.53.7 gives $\mathrm{PLU}(A, v)$ and the pointwise step.
- If $d_1 = 2$, Corollary 12.53.8 gives them.
- If $d_1 = 1$, then $\operatorname{rr}(v_1) = 3$. The pointwise step needs $\mathrm{PLU}$ for an Abhyankar valuation of rank one over the imperfect field $k$, or over $k(y)$ as in Proposition 12.53.9, part 3. Theorem 14.39.9 needs a perfect ground field. This case stays open.

These consequences take Lemma 13.6.1, Proposition 13.6.2, and Theorems 13.6.5 and 13.6.6 as they are stated, over any field of characteristic $p$, imperfect fields included.

Status: proved here, given Lemma 12.53.2, Corollaries 12.53.7 and 12.53.8, and Theorem 14.39.9 for the comparison.

Lean: none.

*Proof.* Lemma 12.53.2, part 3, gives that $v_1$ and $\bar v$ are Abhyankar valuations. For $d_1 = 3$, Corollary 12.53.7 shows that $v_1$ is discrete. For $d_1 = 1$, $\operatorname{rr}(v_1) = 4 - d_1 = 3$. $\square$

### What stays open

**Problem 12.53.15 (the case $d_1 = 1$ with a coarsening that is not discrete).** Let $v$ satisfy (C) at $A$, with $r \ge 2$, $d_1 = 1$, and $v_1$ not discrete, that is, $v_1$ of rational rank $1$ with a value group that is not cyclic, or of rational rank $2$. Then $r = 2$, and $v$ is not an Abhyankar valuation (Lemma 12.53.2, part 4).

1. Prove $\mathrm{PLU}(A, v_1)$, which is equivalent to $\mathrm{PLU}(A, v)$ and to the pointwise step at $v$ (Proposition 12.53.9, part 1), outside the cases of Proposition 12.53.9, part 2.
2. Decide whether the converse of the last claim of Proposition 12.53.9, part 3, holds: does $\mathrm{PLU}(A, v_1)$ give $\mathrm{PLU}(B)$ at each affine model $B \supseteq B_0 \cup \{y\}$ with $B_{\mathfrak{c}}$ regular?
3. Treat the case $d_1 = 1$ of Remark 12.53.14, where $\operatorname{rr}(v_1) = 3$ and $\kappa_v$ is not separable over $k$.
4. Decide whether the quadratic sequence of $A'$ along $v_1$ in Example 12.53.13 reaches $\mathcal{O}_{v_1}$.

Status: open.

Lean: none.

The problem is related to Problem 12.46.13, part 1, but it is not a case of it. Part 1 asks for closed valuations of rank one of a function field of transcendence degree $4$ over $k$, and $v_1$ is not closed, since $d_1 = 1$. By Proposition 12.53.9, part 3, item 1 is a problem of the same kind one dimension lower: a valuation of rank one of a function field of transcendence degree $3$ over the field $k(y)$, with a residue field algebraic over $k(y)$ and rational rank $1$ or $2$. The field $k(y)$ is not perfect, and the residue field $\kappa_1$ can be a proper extension of $k(y)$. So a method for Problem 12.46.13, part 1, helps here only if it works in dimension $3$ over a field that is not perfect and allows residue fields that are proper algebraic extensions of the ground field. Theorem 12.49.5, for instance, needs the residue field to be the ground field.

### Exercises

1. Let $R' = k[x, u]_{(x, u)}$, let $v'$ be $\operatorname{ord}_x$ on $k(x, u)$, and let $v$ be the composite of $\operatorname{ord}_x$ with $\operatorname{ord}_u$ on the residue field $k(u)$, so $v(x) = (1, 0)$ and $v(u) = (0, 1)$. Apply Lemma 12.53.3 with $\mathfrak{p}' = xR'$ and $H = u$. Hint: $R^\#$ is the local ring of $k[x/u, u]$ at $(x/u, u)$.
2. In Example 12.53.12, let $(R_i)$ be the quadratic sequence of $A$ along $v_1$. Show that $R_1 = \mathcal{O}_{v_1}$ and $R_i = R_1$ for each $i \ge 1$. Hint: part 2 of the example, and a discrete valuation ring is its own quadratic transform.
3. In Example 12.53.12, part 3, show that $T_{\rm cl}$ contains $D$, has fraction field $K$, and is a chart of the blowup of $\operatorname{Spec} k[x, u_1, u_2, u_3]$ along $(u_1, u_2)$. Hint: $u_2 = u_1w$.
4. Let $v$ be the valuation of Example 12.38.24, which fails (C) with $\operatorname{ht}\mathfrak{p}_w = 1$. Check that the necessary condition of Proposition 12.53.11, part 4, holds: $A_{\mathfrak{p}_1} = \mathcal{O}_{v_1}$ and $d_1 = 3$. Hint: $\mathfrak{p}_1 = (x_1)$, and $A_{(x_1)}$ is the valuation ring of $\operatorname{ord}_{x_1}$.
5. In Proposition 12.53.10, part 1, show that the residue field of $v_1$ is $\kappa_\mu(\bar x)$ with $\bar x$ transcendental over $\kappa_\mu$, and that the value group of $v_1$ is the value group of $\mu$. Hint: write an element of $\mathcal{O}_{v_1}$ as $P/Q$ with $Q$ normalized, and reduce $P$ and $Q$ modulo $\mathfrak{m}_\mu$.

### What this section does not prove

- It does not prove the case $d_1 = 1$ with $v_1$ not discrete outside the conditions of Proposition 12.53.9, part 2 (Problem 12.53.15).
- It does not prove $\mathrm{PLU}(A, v)$ in the classes 3, 4 and 5 of Problem 12.46.13. Proposition 12.53.11 gives only a necessary condition there.
- It does not prove class 6 with $d_1 = 1$ (Remark 12.53.14).
- It does not prove $(\mathrm{Pt})$ at affine models other than $B_0$, and it does not treat a valuation at several regular closed centers at once.
- It does not touch the patching step (Problem 12.46.13, part 7).
- Lemma 13.5.2 and Corollary 13.5.7 are results of this project that an outside expert has not read. Some cases use Theorem 13.6.6, which cites [CP19].
- Nothing in this section is in Lean.

### Status

- Lemma 12.53.1: elementary, given Lemmas 13.5.1 and 14.13.5.
- Lemma 12.53.2: proved here, given Volume 3, Theorem 2.1.5, Corollary 2.2.4 and Proposition 1.2.5, Lemmas 13.3.1 and 13.3.8, and Proposition 13.3.7.
- Lemma 12.53.3: proved here, given Lemma 13.5.1, (D1) and [Mat, Theorems 14.2 and 14.3].
- Lemma 12.53.4: proved here, given Lemmas 12.53.3, 12.49.2, 14.13.5 and 12.38.15.
- Theorem 12.53.5: proved here, given Lemmas 12.53.1, 12.53.3 and 12.53.4, Lemma 13.5.2, local uniformization in transcendence degree at most $3$, and the results listed after the theorem. Theorem 13.6.6, from [CP19], is used only when the field $L$ has transcendence degree $3$.
- Remark 12.53.6: proved here.
- Corollary 12.53.7: proved here, given Corollary 14.42.6 and Theorem 12.53.5.
- Corollary 12.53.8: proved here, given Volume 5, Corollary 3.1.3 and Theorem 1.2.6, Proposition 14.40.2 and Theorem 12.53.5. It does not use [CP19].
- Proposition 12.53.9: proved here. The last claim of part 3 uses Corollary 13.5.7, and through it Theorem 13.6.6, from [CP19].
- Proposition 12.53.10: proved here, given Theorem 14.39.6 and [Mat, Theorems 19.3 and 19.5].
- Proposition 12.53.11: proved here, given Proposition 14.39.3 and Volume 3, Lemma 1.1.8.
- Example 12.53.12: proved here, given Theorem 12.49.5, Corollary 12.53.7 and Lemmas 12.49.2, 12.53.3, 12.53.4 and 14.39.1. It does not use [CP19].
- Example 12.53.13: proved here, given Proposition 12.53.10 and Theorem 12.49.5.
- Remark 12.53.14: proved here, given Corollaries 12.53.7 and 12.53.8. The case $d_1 = 1$ is open.
- Problem 12.53.15: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections. (1) The note assumed in Lemma 12.53.3 that $R'/\mathfrak{p}'$ is regular. This follows from the other hypotheses, and we dropped it. (2) Lemma 12.53.4 needs the elements $y'_j$ in $B'$, so that $B^\#$ is a finitely generated $C'$-algebra inside $C'[1/H]$. We added this hypothesis and the remark after the lemma. (3) The note stated Theorem 12.53.5, part 1, only under (C). Part 1 now holds without (C), and it gives $\mathcal{O}_{v'} = (B_0)_{\mathfrak{p}'_0}$ when $v'$ is not centered at $s$. (4) In Lemma 12.53.2, part 4, the note claimed that $\bar v$ is discrete. We claim this only on finitely generated subfields of $\kappa_1$. (5) The note proved Lemma 12.53.1, part 2, without a citation. The chart at the center of $v'$ is $\mathcal{O}(C, J, v')$ by Lemma 14.13.5, part 3. (6) The note used one letter for the rank of $v$ and for the height of $\mathfrak{p}'$. We write $r$ and $\rho$. (7) The note used a theorem of Zariski on divisorial valuations for the case $d_1 = 3$. We dropped it: Corollary 12.53.7 needs only that the quadratic sequence along $v_1$ reaches $\mathcal{O}_{v_1}$, and it covers every discrete $v_1$. (8) The note did not say that Corollary 12.53.8 depends on the theorem of Lipman. It depends on it through Volume 5, Corollary 3.1.3, and it uses (Q) of Proposition 14.40.2. (9) The note did not state that the $k(y)$ translation in Proposition 12.53.9, part 3, depends on [CP19] through Corollary 13.5.7. (10) The note asked for a stronger hypothesis in Proposition 12.53.9, part 2. Condition (Q) or statement 3 of Theorem 14.39.6, part 3, is enough, and so is $\mathrm{PLU}(A, v_1)$ itself. (11) We dropped a sentence of the note on the cases of $(\mathrm{Pt})$ known for $n \ge 3$, which was wrong. (12) Example 12.53.12, part 3, is an instance of (O2), with the denominator $h = x^2u_1$ named. (13) The note applied Proposition 12.53.11 to classes 3 and 4 only. It applies to classes 3, 4 and 5. (14) Example 12.53.12, part 1, cites Theorem 12.49.5 for the local uniformization of $\mu$, and part 2 names $h' = x^{d+1}h$. (15) Example 12.53.13 has rational rank $3$, not $2$. The referee checked two computations of Example 12.53.12, part 3, by machine, over fields with $2$, $3$ and $5$ elements. The proofs here are by hand.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section answers Problem 12.46.13, part 2, under (C): the pointwise step in rank at least $2$ reduces to punctual local uniformization of the coarsening $v_1$, a valuation of rank one. The reduction is a punctual form of the classical reduction to rank one, Proposition 13.5.5, which is a form of the theorem of Novacoski and Spivakovsky [NS14] for function fields (Remark 13.5.9). We do not use [NS14] in a proof. The new point is the extra chart of Lemmas 12.53.3 and 12.53.4, which keeps the local rings punctual. These are results of this project, and a referee of this project checked them.

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956), 321-348. Used: the theorem on quadratic sequences in dimension $2$, through Volume 5, Theorem 1.2.6, in Corollary 12.53.8 and before Example 12.53.12.
- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley, 1969. Used: Proposition 3.11 (ideals of a localization), in Proposition 12.53.9.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: local uniformization in transcendence degree $3$, through Theorem 13.6.6, in Theorem 12.53.5 when the field $L$ has transcendence degree $3$, in Corollary 12.53.7 for $d_1 = 3$, and in Proposition 12.53.9, part 3, through Corollary 13.5.7.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151-207. Used: local uniformization in transcendence degree $2$, through Volume 4, Theorem 2.2.1, Volume 5, Proposition 3.1.2 and Theorem 13.6.5, in Theorem 12.53.5 and Corollary 12.53.8.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press (1986). Used: Theorems 14.2 and 14.3 (regular systems of parameters), in Lemma 12.53.3, and Theorems 19.3 and 19.5 (localizations of regular rings and polynomial rings over them), in Theorem 12.53.5, Proposition 12.53.10 and Example 12.53.12.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv:1204.4751. Not used in any proof. Cited for the classical reduction, through Remark 13.5.9.
