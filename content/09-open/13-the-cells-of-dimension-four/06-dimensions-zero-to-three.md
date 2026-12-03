---
title: "The transcendence degrees 0 to 3"
nodes: []
sources: [Lip78, CP08, CP09, CP19, KK05, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The transcendence degrees 0 to 3

The two arrows of Target T6 reduce $\mathrm{LU}(p, 4)$ to the statements $\mathrm{LU}(p, m)$ with $m \le 3$ and to $\mathrm{Core}(p, 4)$ (Corollary 13.5.7). This section collects the statements $\mathrm{LU}(p, m)$ for $m \le 3$. For $m = 0$ and $m = 1$ we prove them in full. For $m = 2$ we deduce them from the theorem of Lipman on the resolution of excellent surfaces [Lip78], and for $m = 3$ from the theorem of Cossart and Piltant on the resolution of quasi-excellent threefolds [CP19]. Both deductions go through one lemma: a resolution of each affine model gives local uniformization (Lemma 13.6.4).

The ground field matters here. Arrow (b) changes the ground field from $k$ to a purely transcendental extension $k(y_1, \dots, y_t)$, and this field is not perfect, even if $k$ is algebraically closed (Lemma 13.1.9). So $\mathrm{LU}(p, m)$ is a statement over each field of characteristic $p$, as in Definition 13.1.1. The older theorems for an algebraically closed field are not enough. The end of the section says which form of each input the proof of Corollary 13.5.7 needs (Proposition 13.6.8).

### Setting

As in Section 13.5, $k$ is a field of characteristic $p \ge 0$, and we use local uniformization in the affine form (Volume 3, Proposition 4.1.6). For a valuation $\nu$ of a function field $F/k$, the statement is: for each finite set $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A$ of $F/k$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that $A_{\mathfrak{m}_\nu \cap A}$ is regular. In each proof below we first choose generators of $F$ over $k$ in $\mathcal{O}_\nu$, by the trick of Section 13.5: if a generator $f$ is not in $\mathcal{O}_\nu$, then $1/f$ is. Then $C = k[Z, \text{generators}]$ is an affine model with $Z \subseteq C \subseteq \mathcal{O}_\nu$.

A Noetherian scheme $X$ is *regular* if each local ring $\mathcal{O}_{X, x}$ is a regular local ring. The set $\operatorname{Reg} X$ of the points with a regular local ring is the *regular locus*. If $X$ is excellent, for example of finite type over a field, then $\operatorname{Reg} X$ is open.

### Transcendence degrees 0 and 1

**Lemma 13.6.1 (transcendence degree 0).** Let $F/k$ be a function field of transcendence degree 0, that is, a finite extension of $k$. Then each valuation of $F/k$ is trivial and has local uniformization. So $\mathrm{LU}(p, 0)$ holds for each $p$.

Status: elementary.

Lean: `Singularity.localUniformizationInDim_zero`.

*Proof.* Each element of $F$ is algebraic over $k$. Let $\nu$ be a valuation of $F/k$. By Lemma 13.3.8 each nonzero element of $F$ has value 0, so $\nu$ is trivial and $\mathcal{O}_\nu = F$. Let $Z \subseteq F$ be finite, and let $A = k[Z, f_1, \dots, f_s]$, where $f_1, \dots, f_s$ generate $F$ over $k$. Each $f_i$ is algebraic over $k$, so $k[f_1, \dots, f_s]$ is a domain of finite dimension over $k$. A domain of finite dimension over a field is a field. So $k[f_1, \dots, f_s] = F$, and $A = F$. Then $\mathfrak{m}_\nu \cap A = 0$, and $A_{(0)} = F$ is a field. A field is a regular local ring of dimension 0. $\square$

**Proposition 13.6.2 (transcendence degree 1).** Let $F/k$ be a function field of transcendence degree 1. Then each valuation of $F/k$ has local uniformization. So $\mathrm{LU}(p, 1)$ holds for each $p$.

This is Volume 3, Proposition 4.1.7.

Status: elementary.

Lean: `Singularity.localUniformizationInDim_one` and `Singularity.hasLocalUniformization_of_trdeg_le_one`.

*Proof.* Let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Choose an affine model $C$ with $Z \subseteq C \subseteq \mathcal{O}_\nu$, as in the setting. By Theorem 13.2.7, $\dim C = 1$. Let $A$ be the integral closure of $C$ in $F$. By the finiteness of the normalization (Volume 1, Theorem 2.4.7), $A$ is a finite $C$-module, so $A$ is a finitely generated $k$-algebra, and $A$ is an affine model of $F/k$. A valuation ring is integrally closed, and $C \subseteq \mathcal{O}_\nu$, so $A \subseteq \mathcal{O}_\nu$. Also $Z \subseteq C \subseteq A$.

Let $P = \mathfrak{m}_\nu \cap A$. If $P = 0$, then $A_P = F$ is a field, and it is regular. Let $P \ne 0$. The ring $A$ is a $k$-domain of finite type with fraction field $F$, so $\operatorname{tr}(A) = 1$, and $\dim A = 1$ by Theorem 13.2.7, part 2. The ring $A$ is Noetherian, because it is a finitely generated $k$-algebra. The prime $P$ is not 0, so $\operatorname{ht} P \ge 1$, and $\operatorname{ht} P \le \dim A = 1$. So $A_P$ is a Noetherian local domain of dimension $\operatorname{ht} P = 1$. It is integrally closed, because a localization of an integrally closed domain is integrally closed. A Noetherian integrally closed local domain of dimension 1 is a discrete valuation ring (Volume 1, Theorem 1.4.2). So $A_P$ is regular. $\square$

The proof works over each field $k$, perfect or not. It uses no resolution and no case analysis on the valuation. A regular local ring of dimension 1 need not be smooth over $k$, as the next example shows. This is the reason why the chapter asks for regular centers and not for smooth centers (Example 13.1.10 and Remark 13.4.8).

**Example 13.6.3 (a regular center that is not smooth).** Let $p$ be an odd prime, let $k = \mathbb{F}_p(t)$, and let
$$C = k[x, y]/(y^2 - x^p + t).$$
The polynomial $x^p - t$ is irreducible over $k$, and its degree $p$ is odd, so it is not a square in $k[x]$. So $y^2 - (x^p - t)$ is irreducible, and $C$ is a domain of dimension 1. Let $\mathfrak{m} = (y, x^p - t)$. Then $C/\mathfrak{m} = k[x]/(x^p - t) = k(t^{1/p})$ is a field, so $\mathfrak{m}$ is a maximal ideal. In $C$ we have $x^p - t = y^2$, so $\mathfrak{m} = (y)$. So $\mathfrak{m} C_\mathfrak{m}$ has one generator, and $C_\mathfrak{m}$ is a discrete valuation ring. Let $\nu$ be its valuation. Then $\nu$ is a valuation of $F = \operatorname{Frac} C$ over $k$, the model $C$ is regular at the center of $\nu$, and $\nu$ has rank one, rational rank 1 and $d = 0$. Its residue field $k(t^{1/p})$ is purely inseparable of degree $p$ over $k$.

The point $\mathfrak{m}$ is not smooth over $k$. The partial derivatives of $y^2 - x^p + t$ are $-p x^{p-1} = 0$ and $2y$, and both lie in $\mathfrak{m}$. So the Jacobian matrix has rank 0 at $\mathfrak{m}$, and the Jacobian criterion for a curve in the plane asks for rank 1. So the center is regular but not smooth.

Status: elementary.

Lean: this example is not in Lean.

### From a resolution to local uniformization

**Lemma 13.6.4 (a resolution gives local uniformization).** Let $F/k$ be a function field. Assume that for each affine model $C$ of $F/k$ there is a regular integral scheme $X'$ and a proper birational morphism $\pi \colon X' \to \operatorname{Spec} C$. Then each valuation of $F/k$ has local uniformization.

This is Volume 5, Proposition 1.4.5, in the affine form, and it is the step in the proof of Lemma 3.43.3.

Status: elementary.

Lean: this statement is not in Lean in this form. The Lean library has `Singularity.hasLocalUniformization_of_affineResolution`, with a resolution of the affine models as a hypothesis (Volume 3, the Lean line of Theorem 4.1.3).

*Proof.* Let $\nu$ be a valuation of $F/k$, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Choose an affine model $C$ with $Z \subseteq C \subseteq \mathcal{O}_\nu$, and let $\pi \colon X' \to \operatorname{Spec} C$ be as in the hypothesis. The morphism $\pi$ is birational, so the function field of $X'$ is $F$, and the generic point of $X'$ gives a morphism $\operatorname{Spec} F \to X'$. The inclusion $C \subseteq \mathcal{O}_\nu$ gives a morphism $\operatorname{Spec} \mathcal{O}_\nu \to \operatorname{Spec} C$. The two morphisms agree on $\operatorname{Spec} F$. The morphism $\pi$ is proper and $\operatorname{Spec} C$ is Noetherian, so the valuative criterion of properness [Har, Chapter II, Theorem 4.7] gives a unique morphism $\operatorname{Spec} \mathcal{O}_\nu \to X'$ over $\operatorname{Spec} C$ that extends $\operatorname{Spec} F \to X'$. Let $\xi \in X'$ be the image of the closed point. Then $\mathcal{O}_{X', \xi} \subseteq \mathcal{O}_\nu$ inside $F$, and $\mathfrak{m}_\nu \cap \mathcal{O}_{X', \xi}$ is the maximal ideal of $\mathcal{O}_{X', \xi}$.

Let $\operatorname{Spec} A$ be an affine open subset of $X'$ that contains $\xi$. The morphism $\pi$ is of finite type, so $A$ is a finitely generated $C$-algebra, and so a finitely generated $k$-algebra. The scheme $X'$ is integral with function field $F$, so $A \subseteq F$ and $\operatorname{Frac} A = F$. The morphism $\operatorname{Spec} A \to \operatorname{Spec} C$ is the inclusion $C \subseteq A$ inside $F$, so $Z \subseteq A$. Also $A \subseteq \mathcal{O}_{X', \xi} \subseteq \mathcal{O}_\nu$. The point $\xi$ is the prime $\mathfrak{m}_\nu \cap A$ of $A$, so
$$A_{\mathfrak{m}_\nu \cap A} = \mathcal{O}_{X', \xi}.$$
This ring is regular, because $X'$ is regular. $\square$

The resolution theorems give $X'$ in a stronger form: $\pi$ is an isomorphism over the regular locus. Lemma 13.6.4 does not use this. It needs only a regular model that is proper and birational over $\operatorname{Spec} C$. It also does not need a smooth model.

### Transcendence degree 2: Lipman

**Theorem 13.6.5 (transcendence degree 2, from Lipman).** Let $k$ be a field of characteristic $p$, and let $F/k$ be a function field of transcendence degree 2. Then each valuation of $F/k$ has local uniformization. So $\mathrm{LU}(p, 2)$ holds for each $p$.

This is Volume 5, Proposition 3.1.2.

Status: cited. It follows from the theorem of Lipman [Lip78] (Volume 4, Theorem 2.2.1) by Lemma 13.6.4.

Lean: `Singularity.LocalUniformizationTrdegTwo`, the statement only, a definition of type `Prop` and not an axiom. The case $d \ge 1$ is proved, as `Singularity.hasLocalUniformization_of_trdeg_eq_two_of_one_le`.

*Proof.* Let $C$ be an affine model of $F/k$, and let $X = \operatorname{Spec} C$. The scheme $X$ is integral and Noetherian. It is of finite type over a field, so it is excellent, and $\dim X = 2$ by Theorem 13.2.7. The theorem of Lipman [Lip78] (Volume 4, Theorem 2.2.1) says that a reduced excellent Noetherian scheme of dimension at most 2 has a resolution: a regular scheme $X'$ and a proper morphism $\pi \colon X' \to X$ that is an isomorphism over the open set $\operatorname{Reg} X$, such that $\pi^{-1}(\operatorname{Reg} X)$ is dense in $X'$ (Volume 0, Definition 2.1.5). The set $\operatorname{Reg} X$ contains the generic point, because $C_{(0)} = F$ is a field. So $\operatorname{Reg} X$ is a nonempty open subset of the integral scheme $X$, and it is integral. The open set $\pi^{-1}(\operatorname{Reg} X) \cong \operatorname{Reg} X$ is irreducible and dense in $X'$, so $X'$ is irreducible. A regular scheme is reduced. So $X'$ is integral, its function field is the function field $F$ of $\operatorname{Reg} X$, and $\pi$ is birational. Lemma 13.6.4 gives the claim. $\square$

The theorem of Abhyankar (Volume 3, Theorem 4.1.4) also gives local uniformization in transcendence degree 2, but only over an algebraically closed field. Arrow (b) needs $\mathrm{LU}(p, 2)$ over the fields $k(y_1, y_2)$, which are not perfect. So the chapter needs the theorem of Lipman, which holds for each excellent surface. Example 13.6.9 gives a valuation over a field that is not perfect where the theorem of Knaf and Kuhlmann [KK05] does not apply either.

### Transcendence degree 3: Cossart and Piltant

**Theorem 13.6.6 (transcendence degree at most 3, from Cossart and Piltant).** Let $k$ be a field of characteristic $p > 0$, let $F/k$ be a function field of transcendence degree $m \le 3$, and let $\nu$ be a valuation of $F/k$. Then $\nu$ has local uniformization. So $\mathrm{LU}(p, m)$ holds for each $m \le 3$.

This is Lemma 3.43.3, and for $m = 3$ it is Volume 3, Theorem 4.1.5.

Status: cited. It follows from the theorem of Cossart and Piltant [CP19, Theorem 1.1] (Volume 6, Theorem 1.1.3) by Lemma 13.6.4.

Lean: `Singularity.localUniformization_three`, the statement for $m = 3$ only, for each prime $p$. It is a definition of type `Prop` and not an axiom. The cases $m \le 1$ are proved, as in Lemma 13.6.1 and Proposition 13.6.2.

*Proof.* For $m \le 1$ use Lemma 13.6.1 and Proposition 13.6.2, and for $m = 2$ use Theorem 13.6.5. Let $m = 3$, and let $C$ be an affine model of $F/k$. The scheme $X = \operatorname{Spec} C$ is integral, affine and so separated, Noetherian, and of finite type over a field, so it is quasi-excellent. By Theorem 13.2.7, $\dim X = 3$. The theorem of Cossart and Piltant [CP19, Theorem 1.1] (Volume 6, Theorem 1.1.3) says that a reduced, separated, quasi-excellent Noetherian scheme $X$ of dimension at most 3 has a proper birational morphism $\pi \colon X' \to X$ with $X'$ regular that induces an isomorphism $\pi^{-1}(\operatorname{Reg} X) \to \operatorname{Reg} X$.

This statement does not say that $\pi^{-1}(\operatorname{Reg} X)$ is dense in $X'$, so the argument of Theorem 13.6.5 does not apply as it stands. We replace $X'$ by one of its components, as in Step 1 of the proof of Lemma 3.43.3. The set $\operatorname{Reg} X$ contains the generic point of $X$, because $C_{(0)} = F$ is a field. The scheme $X$ is excellent, so $\operatorname{Reg} X$ is open. So $\operatorname{Reg} X$ is a nonempty open subset of the irreducible space $X$, and it is irreducible. So $U' = \pi^{-1}(\operatorname{Reg} X) \cong \operatorname{Reg} X$ is nonempty and irreducible, and in particular connected. Let $X'_0$ be the connected component of $X'$ that contains $U'$. The scheme $X'$ is Noetherian, so it has finitely many connected components, and $X'_0$ is open and closed in $X'$.

The scheme $X'_0$ is integral. Its local rings are regular, so they are domains, and $X'_0$ is reduced. Let $Y_1$ and $Y_2$ be two irreducible components of $X'_0$ with a common point $\xi$. The generic points of $Y_1$ and $Y_2$ give two minimal primes of $\mathcal{O}_{X'_0, \xi}$. A domain has only one minimal prime, the prime 0. So $Y_1 = Y_2$. So the irreducible components of $X'_0$ are pairwise disjoint. There are finitely many of them, and each is closed, so each is also open. The space $X'_0$ is connected, so it has only one irreducible component, and $X'_0$ is irreducible.

The set $U'$ is a nonempty open subset of the irreducible space $X'_0$, so it contains the generic point $\eta'$ of $X'_0$, and $U'$ is dense in $X'_0$. The isomorphism $U' \to \operatorname{Reg} X$ maps $\eta'$ to the generic point of $X$, so it identifies the function field of $X'_0$ with $F$, compatibly with $C \subseteq F$. So the restriction $\pi_0 \colon X'_0 \to X$ is birational. It is proper, because the closed immersion $X'_0 \to X'$ is proper and $\pi$ is proper. The scheme $X'_0$ is regular, because it is open in $X'$. So $\pi_0$ is a proper birational morphism from a regular integral scheme. This holds for each affine model $C$, and Lemma 13.6.4 gives the claim. $\square$

In characteristic 0 the theorem of Zariski (Volume 3, Theorem 4.1.3) gives $\mathrm{LU}(0, n)$ for each $n$. The chapter is about characteristic $p > 0$.

### Differentially finite fields

The earlier papers [CP08, CP09] of Cossart and Piltant prove resolution of threefolds, and local uniformization in transcendence degree 3, over a field $k$ that is *differentially finite* over a perfect subfield $k_0$: the module of differentials $\Omega_{k/k_0}$ has finite dimension over $k$ (Volume 3, the text after Theorem 4.1.5). The paper [CP19] removes this condition. We show that the fields of arrow (b) are differentially finite when $k$ is.

**Lemma 13.6.7 (differential finiteness and finitely generated extensions).** Let $k_0$ be a perfect field, and let $k \supseteq k_0$ be differentially finite over $k_0$. Let $K$ be a field that is finitely generated over $k$. Then $K$ is differentially finite over $k_0$. In particular, a field that is finitely generated over a perfect field $k_0$ is differentially finite over $k_0$, and if $k$ is perfect, then each field $k(y_1, \dots, y_t)$ is differentially finite over $k$.

Status: elementary.

Lean: this statement is not in Lean.

*Proof.* Let $K = k(x_1, \dots, x_N)$. The first exact sequence for differentials [Har, Chapter II, Proposition 8.3A], for $k_0 \to k \to K$, gives an exact sequence of $K$-vector spaces
$$\Omega_{k/k_0} \otimes_k K \to \Omega_{K/k_0} \to \Omega_{K/k} \to 0.$$
So $\dim_K \Omega_{K/k_0} \le \dim_k \Omega_{k/k_0} + \dim_K \Omega_{K/k}$. We show that $\Omega_{K/k}$ is spanned by $dx_1, \dots, dx_N$. Each element of $K$ is $g/h$ with $g, h \in k[x_1, \dots, x_N]$ and $h \ne 0$. The rules of a derivation give $dg = \sum_i (\partial g/\partial x_i)\, dx_i$, where we write $g$ as a polynomial in the $x_i$, and $d(g/h) = (h\, dg - g\, dh)/h^2$. So $\dim_K \Omega_{K/k} \le N$, and $\Omega_{K/k_0}$ has finite dimension. For the second claim take $k = k_0$: then $\Omega_{k_0/k_0} = 0$. $\square$

So if $k$ is perfect, or more generally differentially finite over a perfect subfield, then each field $k(y_1, \dots, y_t)$ that arrow (b) uses is differentially finite over the same perfect subfield, and [CP08, CP09] give $\mathrm{LU}(p, 3)$ over it. If $k$ is not of this kind, then the proof of Corollary 13.5.7 needs [CP19]. For example, the field $\mathbb{F}_p(t_1, t_2, \dots)$ in infinitely many variables is not differentially finite over its perfect subfield $\mathbb{F}_p$ (Exercise 4).

### The inputs for transcendence degree 4

**Proposition 13.6.8 (the inputs of the two arrows for $n = 4$).** Let $k$ be a field of characteristic $p > 0$, and let $F/k$ be a function field of transcendence degree 4. The proofs of Corollary 13.4.6 and Proposition 13.5.5 for $n = 4$ use $\mathrm{LU}(p, m)$ only in the following cases.

1. Arrow (b) for a valuation $\nu$ with $d \ge 1$: $\mathrm{LU}(p, 4 - d)$ over a field $k(y_1, \dots, y_d)$, purely transcendental over $k$.
2. Arrow (a), the coarsening: $\mathrm{LU}(p, 4 - d(\nu_1))$ over a field $k(y_1, \dots, y_{d(\nu_1)})$, with $1 \le d(\nu_1) \le 3$.
3. Arrow (a), Step (ii): $\mathrm{LU}(p, m)$ over the field $k$, with $m \le 3$.

So the proofs use $\mathrm{LU}(p, 3)$ only over $k$ and over fields $k(y_1)$, and $\mathrm{LU}(p, 2)$ only over $k$ and over fields $k(y_1, y_2)$. If $k$ is differentially finite over a perfect subfield, for example if $k$ is perfect, then [CP08, CP09] are enough for the cases with $m = 3$. The cases with $m = 2$ need the theorem of Lipman (Theorem 13.6.5), also when $k$ is algebraically closed, because the fields $k(y_1, y_2)$ are not perfect. The cases with $m \le 1$ use only Lemma 13.6.1 and Proposition 13.6.2.

Status: elementary, given the proofs of Corollary 13.4.6 and Proposition 13.5.5.

Lean: `Singularity.localUniformizationFour_iff_zeroDimensional` takes `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three` as its hypotheses, and these are the inputs with $m = 2$ and $m = 3$.

*Proof.* Corollary 13.4.6 uses the hypothesis only through Theorem 13.4.5, for $\mathrm{LU}(p, n - d)$ over the field $k' = k(y_1, \dots, y_d)$ of Proposition 13.4.4. This gives part 1. The proof of Proposition 13.5.5 uses the hypothesis twice (the text after the proof). In the preparation it applies Corollary 13.4.6 to $\nu_1$, and $d(\nu_1) \ge 1$ by Theorem 13.3.9, part 4. Also $d(\nu_1) \le 3$. Indeed, $\nu_1$ is not trivial, so its rational rank is at least 1, and the Abhyankar inequality (Proposition 13.1.3) gives $d(\nu_1) \le 4 - 1$. This gives part 2. In Step (ii) it applies $\mathrm{LU}(p, m)$ over $k$ to the field $L$, with $m = \operatorname{trdeg}_k L \le 3$. This gives part 3. Arrow (a) uses arrow (b) only for $\nu_1$, and the gluing lemma uses no local uniformization. The claim on $m = 3$ follows from Lemma 13.6.7, because each field $k(y_1)$ is finitely generated over $k$. The fields $k(y_1, y_2)$ are not perfect by Lemma 13.1.9. Theorem 4.1.4 of Volume 3 needs an algebraically closed ground field, so it does not apply over them. $\square$

The table lists the cases of Proposition 13.6.8. The last column gives the input for the case where $k$ is algebraically closed.

| step | ground field | $m$ | input |
|---|---|---|---|
| arrow (b), $d = 1$ | $k(y_1)$ | 3 | [CP08, CP09] |
| arrow (b), $d = 2$ | $k(y_1, y_2)$ | 2 | Lipman, Theorem 13.6.5 |
| arrow (b), $d = 3$ | $k(y_1, y_2, y_3)$ | 1 | Proposition 13.6.2 |
| arrow (b), $d = 4$ | $k(y_1, \dots, y_4)$ | 0 | Lemma 13.6.1 |
| arrow (a), $\nu_1$ | $k(y_1, \dots, y_{d(\nu_1)})$ | $4 - d(\nu_1) \le 3$ | as for arrow (b) |
| arrow (a), Step (ii) | $k$ | $\le 3$ | [CP08, CP09] for $m = 3$, Volume 3, Theorem 4.1.4, for $m = 2$ |

The proofs need regular centers only, never smooth centers. Over the fields $k(y_1, \dots, y_t)$ a regular center need not be smooth (Remark 13.4.8 and Example 13.6.3). The gluing lemma takes regular rings $R_\mathfrak{p}$ and $R/\mathfrak{p}$ and gives a regular ring $R'$, so the inputs in the form "regular" are enough.

### Examples

**Example 13.6.9 (an Abhyankar valuation with an inseparable residue field).** Let $k = \mathbb{F}_p(t)$ and $F = k(x, y)$. Let $u = y^p - t$. Then $x$ and $u$ are algebraically independent over $k$, and $F = k(x, u)(y)$ with $y^p = u + t$, so $F$ has degree $p$ over $k(x, u)$. Let $\nu_0$ be the monomial valuation of $k(x, u)$ with values in $\mathbb{R}$ and $\nu_0(x) = 1$, $\nu_0(u) = \sqrt 2$ (Volume 3, Lemma 1.6.1). Let $\nu$ be an extension of $\nu_0$ to $F$. Then $\nu(y^p - t) = \sqrt 2 > 0$, so the residue of $y^p$ is $t$, and the residue of $y$ is a $p$-th root of $t$. So $\kappa_\nu \supseteq k(t^{1/p})$, which has degree $p$ over $k$. The value group contains $\mathbb{Z} + \mathbb{Z}\sqrt 2$. By the fundamental inequality $e f \le p$, so $f = p$ and $e = 1$. So $\kappa_\nu = k(t^{1/p})$ and $\Gamma_\nu = \mathbb{Z} + \mathbb{Z}\sqrt 2$.

So $\nu$ has rank one, rational rank 2 and $d = 0$. It is an Abhyankar valuation, and its residue field is purely inseparable over $k$. The theorem of Knaf and Kuhlmann [KK05] asks for a separable residue field, so it does not apply. The theorem of Abhyankar (Volume 3, Theorem 4.1.4) asks for an algebraically closed field, so it does not apply either. Theorem 13.6.5 gives local uniformization of $\nu$. This is the Remark after Volume 5, Proposition 3.1.2.

Status: elementary, given the fundamental inequality.

Lean: this example is not in Lean.

**Example 13.6.10 (a valuation of rank 2 in transcendence degree 4).** Let $F = k(w, x, y, z)$, and let $\nu$ be the monomial valuation with values in $\mathbb{Z} \times \mathbb{R}$ with the lexicographic order and
$$\nu(w) = (1, 0), \qquad \nu(x) = (0, 1), \qquad \nu(y) = (0, \sqrt 2), \qquad \nu(z) = (0, \sqrt 3).$$
The values of the monomials are distinct, so $\nu$ is a valuation of rank 2 with $\Gamma = \mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3)$. Here $\Delta = 0 \times (\mathbb{Z} + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3)$, and the coarsening $\nu_1$ is the order of vanishing along $w = 0$, the valuation of $k(x, y, z)[w]_{(w)}$. Its residue field is $\kappa_1 = k(\bar x, \bar y, \bar z)$, so $d(\nu_1) = 3$. The residue valuation $\bar\nu$ is the monomial valuation of $\kappa_1$ with values $1, \sqrt 2, \sqrt 3$, and it has rank one and $d = 0$.

1. The coarsening. Corollary 13.4.6 for $\nu_1$ uses $\mathrm{LU}(p, 1)$ over $k(x, y, z)$, which is Proposition 13.6.2.
2. Step (ii). The field $L$ lies in $\kappa_1$ and has transcendence degree at most 3 over $k$. For a model that contains $x, y, z$ it is $\kappa_1$ itself. So Step (ii) uses $\mathrm{LU}(p, 3)$ over $k$, for the valuation $\bar\nu$. This valuation is an Abhyankar valuation with residue field $k$, so the theorem of Knaf and Kuhlmann [KK05] also applies to it.

In this example the model $k[w, x, y, z]$ is already regular at the center of $\nu$, and the proof is not needed. The example shows which inputs the proof calls.

Status: elementary.

Lean: this example is not in Lean.

### Exercises

1. Let $k = \mathbb{F}_p(t)$ and $F = k(t^{1/p})$. Show that $F/k$ is a function field of transcendence degree 0, and that $k[t^{1/p}] = F$. Hint: $t^{1/p}$ is a root of $X^p - t$, which is irreducible over $k$.
2. In Example 13.6.3, show that $\mathfrak{m}$ is the only point of $\operatorname{Spec} C$ where $C$ is not smooth over $k$. Show that $C$ is regular. Hint: at a maximal ideal that does not contain $y$, the partial derivative $2y$ is a unit. A maximal ideal that contains $y$ also contains $y^2 = x^p - t$, so it is $\mathfrak{m}$.
3. Show that the field $k_0(x_1, \dots, x_N)$, for a perfect field $k_0$, has $\dim \Omega_{k_0(x)/k_0} = N$ when $x_1, \dots, x_N$ are algebraically independent. Hint: the derivations $\partial/\partial x_i$ are $k_0$-linear and independent.
4. Let $K = \mathbb{F}_p(t_1, t_2, \dots)$ in infinitely many variables. Show that $K$ is not differentially finite over $\mathbb{F}_p$. Hint: the elements $dt_1, \dots, dt_N$ are independent for each $N$, by Exercise 3 applied to $\mathbb{F}_p(t_1, \dots, t_N)$ and the derivations $\partial/\partial t_i$ of $K$.
5. Let $F/k$ have transcendence degree 1, and let $C$ be an affine model. Show that the normalization $\operatorname{Spec} A \to \operatorname{Spec} C$ is a proper birational morphism from a regular integral scheme. Deduce Proposition 13.6.2 from Lemma 13.6.4. Hint: a finite morphism is proper, and $A$ is regular at each point by the proof of Proposition 13.6.2.
6. Let $n = 4$, and let $\nu$ be a valuation with $d = 1$. Show that Corollary 13.4.6 uses $\mathrm{LU}(p, 3)$ over a field $k(y_1)$. If $k$ is algebraically closed, show that [CP08, CP09] are enough for it. Hint: Lemma 13.6.7.
7. Let $k = \mathbb{F}_p(t)$ and $F = k(x)$, and let $\nu$ be the valuation of $k[x]_{(x^p - t)}$. Find its residue field, and find an affine model $A$ with $x \in A$ that is regular at the center of $\nu$. Hint: $x^p - t$ is irreducible, and $k[x]$ is a principal ideal domain.

### What this section does not prove

- It does not prove the theorems of Lipman [Lip78] and of Cossart and Piltant [CP08, CP09, CP19]. It cites them. Volume 4 treats the first and Volume 6 treats the second.
- It does not prove local uniformization in transcendence degree 4. The inputs of this section and the two arrows leave $\mathrm{Core}(p, 4)$ open (Corollary 13.5.7).
- It does not give smooth centers. The centers of Theorems 13.6.5 and 13.6.6 are regular, and over a field that is not perfect they need not be smooth.
- The cases $m = 2$ and $m = 3$ are not proved in Lean. The Lean library states them as hypotheses of type `Prop`.

### Status

- Lemma 13.6.1, Proposition 13.6.2, Lemma 13.6.4 and Lemma 13.6.7 are elementary. Lemma 13.6.1 and Proposition 13.6.2 are proved in Lean.
- Theorems 13.6.5 and 13.6.6 are theorems of the literature. Their deductions from the resolution theorems are elementary. In Lean they are named hypotheses, not axioms.
- Proposition 13.6.8 is elementary, given the proofs of Sections 13.4 and 13.5.
- Examples 13.6.3, 13.6.9 and 13.6.10 are elementary.

### Notes and references

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: the resolution of excellent surfaces, in Theorem 13.6.5.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Used: with [CP09], for the case $m = 3$ over differentially finite fields.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Used: with [CP08], as above.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: Theorem 1.1, in Theorem 13.6.6.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: only in Examples 13.6.9 and 13.6.10, to say where it applies.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter II, Theorem 4.7 (the valuative criterion), in Lemma 13.6.4, and Chapter II, Proposition 8.3A, in Lemma 13.6.7.
