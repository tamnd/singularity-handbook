---
title: "Punctual local uniformization in rank one"
nodes: [SG0000001H]
sources: [Mat, Abh56, CLS, KK05, Cut20]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Punctual local uniformization in rank one

Section 14.38 reduces the split step of Theorem 14.20.7 to the statement $(\mathrm{Pt})$ of Corollary 14.38.7, under the residue condition, when $k_\nu$ is finite over $k$. Three points stay open there: the statement $(\mathrm{Pt})$, the residue condition when $k_\nu$ is infinite, and the centers that are not punctual. This section studies the first two points. The results are these.

1. Away from the center, the blow-up of a punctual ideal changes nothing, and two punctual blow-ups compose to one punctual blow-up (Lemmas 14.39.1 and 14.39.2). So each coarsening of the valuation must already have a regular center. This is an obstruction in rank at least $2$, and $(\mathrm{Pt})(C)$ fails for some valuations of rank $2$ in each dimension $n \ge 2$ (Proposition 14.39.3 and Example 14.39.13). In rank one there is no such obstruction. The valuations of reduced type have rank one.
2. In rank one it is enough to uniformize inside the singular locus (Theorem 14.39.5). The statement $(\mathrm{Pt})$ at all models above a given model is equivalent to punctual local uniformization on a cofinal set of models (Theorem 14.39.6).
3. Punctual local uniformization holds on a regular model when the quadratic sequence along the valuation reaches the valuation ring (Corollary 14.39.7). So for $n = 2$ each valuation of rank one is punctually uniformized at each affine model. It also holds on a regular model whose parameters have rationally independent values (Proposition 14.39.8). Knaf and Kuhlmann give such models for Abhyankar valuations [KK05, Theorem 1.1]. So, for $k$ perfect, finite or infinite, each Abhyankar valuation of rank one is punctually uniformized at each affine model (Theorem 14.39.9). Cutkosky gives such models over every field [Cut20], and Theorem 12.55.2 proves Theorem 14.39.9 over every field. For $n = 4$ this includes each valuation of rank one and rational rank $4$. For the valuation of Shannon, the punctual local rings reach elements that the quadratic sequence never reaches (Example 14.39.14).
4. The exact obstruction for the reduced type: a valuation with $d = 0$ that is monomial in a regular system of parameters of some model is an Abhyankar valuation (Proposition 14.39.10). So neither method of part 3 reaches a valuation of reduced type, and for these valuations $(\mathrm{Pt})$ is equivalent to punctual local uniformization on one model above each model.
5. The residue condition, at a fixed finite level $k_1 \subseteq k_s$, can be reached by a punctual blow-up, and in rank one punctual uniformization at the blow-up gives punctual uniformization at the base. Punctual uniformization over $k_s$ comes from a finite level, and a uniform finite level gives local uniformization over $k$ (Theorem 14.39.11). The circle of Section 14.38 is that the finite level depends on the model (Remark 14.39.12).

No new case of $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ is proved here, and $(\mathrm{Pt})$ is proved for no valuation of reduced type. The section proves $(\mathrm{Pt})$ in rank one for $n = 2$ and for the Abhyankar valuations, it shows that $(\mathrm{Pt})$ is false in rank $2$, and it locates the obstruction for the reduced type. The residue condition when $k_\nu$ is infinite stays open. Kernel G stays open.

### The setting

We keep the settings of Sections 14.13, 14.15, 14.20 and 14.38. In the general statements, $K$ is a field, $E/K$ is a function field, and $\mu$ is a valuation of $E/K$ with value group $\Gamma_\mu$. We apply them to $\nu$ over $k$ and to $\nu_s$ over $k_s$. An *affine model* of $\mu$ over $K$ is a finitely generated $K$-subalgebra $C \subseteq \mathcal{O}_\mu$ with fraction field $E$, as in Section 14.15. Its center is $\mathfrak{c} = \mathfrak{m}_\mu \cap C$. Punctual ideals, punctual local rings and the phrase "punctually uniformized at $C$" are as in Definition 14.38.2, part 2. The ring $\mathcal{O}(C, J, \mu)$ is as in Lemma 14.13.5, part 3. We use Lemma 14.13.5, part 2, in this form: if $D \subseteq D' \subseteq D_{\mathfrak{d}}$, where $\mathfrak{d}$ is the center of $\mu$ on $D$, then $D'$ and $D$ have the same local ring at the center. We call this the *intermediate ring lemma*.

The valuation $\mu$ has *rank one* if $\Gamma_\mu$ embeds in $\mathbb{R}$ as an ordered group. We use this fact many times.

(A) Let $\mu$ have rank one, let $C \subseteq \mathcal{O}_\mu$ be a Noetherian domain with center $\mathfrak{c} \ne 0$, and let $f \in C$ be nonzero. Then there is an $N \ge 1$ with $\mu(g) \ge \mu(f)$ for each $g \in \mathfrak{c}^N$.

Indeed, let $c_1, \dots, c_m$ generate $\mathfrak{c}$, and put $\delta = \min_i \mu(c_i) > 0$. Each element of $\mathfrak{c}^N$ has value at least $N\delta$, and $N\delta \ge \mu(f)$ for $N$ large, because $\Gamma_\mu \subseteq \mathbb{R}$. If $\mu$ is not trivial and $C$ is an affine model, then $\mathfrak{c} \ne 0$, because $C_{(0)} = E$ is not in $\mathcal{O}_\mu$.

A valuation of $F/k$ with $n = 4$ is of *reduced type* if it has rank one, $d = 0$ and $1 \le r \le 3$, and it is not in the complete case with $\kappa_\nu/k$ separable (Corollary 14.10.20). So it is not an Abhyankar valuation. Local uniformization of Abhyankar valuations with a separable residue field is known [KK05, Theorem 1.1]. The cases of this section in which we prove $(\mathrm{Pt})$ are test cases: they show what a proof of $(\mathrm{Pt})$ must do, but they do not touch the reduced type.

### Punctual blow-ups away from the center

**Lemma 14.39.1 (punctual charts away from the center).** Let $C \subseteq \mathcal{O}_\mu$ be a Noetherian domain with center $\mathfrak{c}$, let $J$ be a punctual ideal of $C$, let $f \in J$ be $\mu$-minimal, put $C' = C[J/f]$ and $S = \mathcal{O}(C, J, \mu)$. Let $\mathfrak{q}$ be a prime of $S$ and put $\mathfrak{p} = \mathfrak{q} \cap C$. Then $\mathfrak{p} \subseteq \mathfrak{c}$. If $\mathfrak{p} \ne \mathfrak{c}$, then $f \notin \mathfrak{q}$ and $S_{\mathfrak{q}} = C_{\mathfrak{p}}$.

Status: proved here.

Lean: not in Lean.

*Proof.* The maximal ideal of $S$ contracts to $\mathfrak{c}$, so $\mathfrak{p} \subseteq \mathfrak{c}$. Assume $\mathfrak{p} \ne \mathfrak{c}$, and choose $c \in \mathfrak{c} \setminus \mathfrak{p}$. Choose $N$ with $\mathfrak{c}^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$. The ideal $\mathfrak{c}^N$ is finitely generated, so there is an $s \in C \setminus \mathfrak{c}$ with $s\mathfrak{c}^N \subseteq J$. Then $sc^N \in J$, so $sc^N/f \in C'$, and $sc^N = f \cdot (sc^N/f)$ is a product of two elements of $S$. The element $sc^N$ does not lie in $\mathfrak{p}$, because $s \notin \mathfrak{c} \supseteq \mathfrak{p}$ and $c \notin \mathfrak{p}$. So $sc^N \notin \mathfrak{q}$, and then $f \notin \mathfrak{q}$. The ring $S_{\mathfrak{q}}$ is the localization of $C'$ at $\mathfrak{q}' = \mathfrak{q} \cap C'$, and $f \notin \mathfrak{q}'$. Since $C \subseteq C' \subseteq C[1/f]$, we get $C'_{\mathfrak{q}'} = C[1/f]_{\mathfrak{q}'C[1/f]} = C_{\mathfrak{p}}$. $\square$

**Lemma 14.39.2 (composition of punctual blow-ups).** Let $C \subseteq \mathcal{O}_\mu$ be a Noetherian domain with center $\mathfrak{c}$, let $J$ be a punctual ideal of $C$, let $f \in J$ be $\mu$-minimal, put $C' = C[J/f]$ and $S = \mathcal{O}(C, J, \mu)$.

1. Let $I$ be a nonzero ideal of $C'$ with $\mathfrak{c}^MS \subseteq IS$ for some $M \ge 1$. Then there is a punctual ideal $H'$ of $C$ with $\mathcal{O}(C', I, \mu) = \mathcal{O}(C, H', \mu)$. In particular this holds for each punctual ideal $I$ of $C'$. So a punctual local ring of $C'$ is a punctual local ring of $C$.
2. Let $C_{\mathfrak{c}}$ be regular, and let $\mathfrak{c} \ne 0$. Then each ring $R_i$ of the quadratic sequence of $C_{\mathfrak{c}}$ along $\mu$ is a punctual local ring of $C$. Here $R_0 = C_{\mathfrak{c}}$, and $R_{i+1} = \mathcal{O}(R_i, \mathfrak{m}_i, \mu)$, where $\mathfrak{m}_i$ is the maximal ideal of $R_i$.
3. For punctual ideals $J_1$, $J_2$ of $C$, the ideal $J_1J_2$ is punctual, and $\mathcal{O}(C, J_1J_2, \mu)$ contains $\mathcal{O}(C, J_1, \mu)$ and $\mathcal{O}(C, J_2, \mu)$. If $\mu$ has rank one and $\mathfrak{c} \ne 0$, then the union of the punctual local rings of $C$ is $\mathcal{O}_\mu$.

Status: proved here, given Lemma 14.13.5, Lemma 14.21.4 and fact (A). The last claim of part 2 also uses Volume 1, Theorem 1.10.6, and [Mat, Theorem 19.3].

Lean: not in Lean.

*Proof.* 1. Put $I_1 = I + \mathfrak{c}^MC'$. Then $I_1S = IS$, so $\mathcal{O}(C', I_1, \mu) = \mathcal{O}(C', I, \mu)$ by Lemma 14.21.4. Let $\varphi_1, \dots, \varphi_a$ generate $I$, and let $c_1, \dots, c_b$ generate $\mathfrak{c}^M$. Each $\varphi_i$ is a polynomial in elements $g/f$ with $g \in J$ and with coefficients in $C$. So there is an $e \ge 1$ with $h_i = f^e\varphi_i \in J^e$ for each $i$. Put $H = (h_1, \dots, h_a) + J^e\mathfrak{c}^M$, an ideal of $C$. Since $JC' = fC'$, we have $HC' = f^eI_1$. Let $\psi$ be a $\mu$-minimal element of the set $\{\varphi_1, \dots, \varphi_a, c_1, \dots, c_b\}$. Then $\psi$ is $\mu$-minimal in $I_1$, and $h = f^e\psi$ lies in $H$. Each element of $H$ lies in $f^eI_1$, so it has value at least $\mu(h)$. So $h$ is $\mu$-minimal in $H$. By Lemma 14.13.5, part 4, $fh$ is $\mu$-minimal in $H' = JH$, and $C[H'/(fh)]$ is the ring generated by $C[J/f] = C'$ and $C[H/h]$. This ring is $C'[H/h] = C'[HC'/h] = C'[I_1/\psi]$. So $\mathcal{O}(C, H', \mu) = \mathcal{O}(C', I_1, \mu) = \mathcal{O}(C', I, \mu)$. If $\mathfrak{c}^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$, then $H'C_{\mathfrak{c}} \supseteq J^{e+1}\mathfrak{c}^MC_{\mathfrak{c}} \supseteq \mathfrak{c}^{N(e+1)+M}C_{\mathfrak{c}}$, so $H'$ is punctual. If $I$ is punctual for $C'$, with center $\mathfrak{c}'$, then $\mathfrak{c}^MS \subseteq \mathfrak{c}'^MS \subseteq IS$ for some $M$.

2. The ideal $\mathfrak{c}$ is punctual, and $R_1 = \mathcal{O}(C_{\mathfrak{c}}, \mathfrak{c}C_{\mathfrak{c}}, \mu) = \mathcal{O}(C, \mathfrak{c}, \mu)$ by Lemma 14.21.4. Assume that $R_i = \mathcal{O}(C, J_i, \mu)$ with $J_i$ punctual, and let $C_i$ be the chart, with center $\mathfrak{c}_i$. Then $\mathfrak{m}_i = \mathfrak{c}_iR_i$, so $R_{i+1} = \mathcal{O}(C_i, \mathfrak{c}_i, \mu)$ by Lemma 14.21.4. Part 1, with $I = \mathfrak{c}_i$ and $M = 1$, shows that $R_{i+1}$ is a punctual local ring of $C$. Each $R_i$ is regular, by Volume 1, Theorem 1.10.6, and [Mat, Theorem 19.3], as in the proof of Corollary 14.39.7. If some $R_i$ has dimension $1$, then it is a discrete valuation ring dominated by $\mu$, so $R_i = \mathcal{O}_\mu$, and the sequence is constant from there.

3. If $\mathfrak{c}^{N_j}C_{\mathfrak{c}} \subseteq J_jC_{\mathfrak{c}}$, then $\mathfrak{c}^{N_1+N_2}C_{\mathfrak{c}} \subseteq J_1J_2C_{\mathfrak{c}}$. Let $f_j \in J_j$ be $\mu$-minimal. By Lemma 14.13.5, part 4, the chart $C[J_1J_2/(f_1f_2)]$ contains the charts $C[J_j/f_j]$, and its center contracts to their centers. So its local ring contains their local rings. Now let $\mu$ have rank one and let $z \in \mathcal{O}_\mu$. Write $z = g/f$ with $f, g \in C$ and $f \ne 0$. Choose $N$ as in fact (A), and put $J = (f, g) + \mathfrak{c}^N$. Then $J$ is punctual, $f$ is $\mu$-minimal in $J$, because $\mu(g) \ge \mu(f)$, and $z \in C[J/f] \subseteq \mathcal{O}(C, J, \mu)$. $\square$

Part 1 goes in one direction only. A punctual local ring of $C$ that contains $C'$ need not be a punctual local ring of $C'$, because an ideal of $C$ that is punctual at $\mathfrak{c}$ need not be punctual at the center of $C'$. This is the reason for the circle of Remark 14.39.12.

**Proposition 14.39.3 (coarsenings obstruct punctual uniformization).** Let $C \subseteq \mathcal{O}_\mu$ be a Noetherian domain with center $\mathfrak{c}$. Let $\mu'$ be a coarsening of $\mu$, that is, a valuation of $E$ with $\mathcal{O}_\mu \subseteq \mathcal{O}_{\mu'}$, and let $\mathfrak{p}' = \mathfrak{m}_{\mu'} \cap C$ be its center on $C$. Assume $\mathfrak{p}' \ne \mathfrak{c}$.

1. Each punctual local ring $S$ of $C$ satisfies $S \subseteq C_{\mathfrak{p}'}$. More precisely, $\mathfrak{q}' = \mathfrak{m}_{\mu'} \cap S$ is a prime of $S$, and $S_{\mathfrak{q}'} = C_{\mathfrak{p}'}$.
2. If $\mu$ is punctually uniformized at $C$, then $C_{\mathfrak{p}'}$ is regular.
3. If $C$ is an affine model of $\mu$, $C_{\mathfrak{p}'}$ is not regular, and $\mu$ has a uniformizing model that contains $C$, then $(\mathrm{Pt})(C)$ fails for $\mu$.
4. If $\mu$ has rank one, then the only coarsenings are $\mu$ and the trivial valuation, with centers $\mathfrak{c}$ and $0$, and $C_{(0)}$ is a field. So the obstruction of parts 2 and 3 does not occur.

Status: proved here, given Lemma 14.39.1 and [Mat, Theorem 19.3].

Lean: not in Lean.

*Proof.* 1. We have $S \subseteq \mathcal{O}_\mu \subseteq \mathcal{O}_{\mu'}$, so $\mathfrak{q}'$ is a prime of $S$, and $\mathfrak{q}' \cap C = \mathfrak{p}' \ne \mathfrak{c}$. Lemma 14.39.1 gives $S_{\mathfrak{q}'} = C_{\mathfrak{p}'}$, and $S \subseteq S_{\mathfrak{q}'}$.

2. If $S$ is regular, then its localization $S_{\mathfrak{q}'} = C_{\mathfrak{p}'}$ is regular [Mat, Theorem 19.3].

3. This is part 2 and the definition of $(\mathrm{Pt})(C)$ in Corollary 14.38.7, part 2, read for $\mu$ over $K$.

4. The valuation rings between $\mathcal{O}_\mu$ and $E$ correspond to the convex subgroups of $\Gamma_\mu$, and a subgroup of $\mathbb{R}$ has no convex subgroups other than $0$ and itself. $\square$

So in rank at least $2$, a punctual blow-up of $C$ can only resolve the singularities of $C$ at the center $\mathfrak{c}$ of $\mu$. It cannot resolve those at the centers of the coarsenings. Lipman made the same observation for quadratic sequences, as quoted in [HLOST, Introduction]: if $P$ is a prime of a regular local ring $R$ that is not maximal, then some infinite sequence of local quadratic transforms of $R$ has its union inside $R_P$. Example 14.39.13 shows that the obstruction occurs. The valuations of reduced type have rank one, so part 4 applies to them, and the obstruction says nothing about them.

### The singular locus and good models

From now on $C$, $B$ and $C_0$ denote affine models of $\mu$ over $K$, and their centers are $\mathfrak{c}$, $\mathfrak{b}$ and $\mathfrak{c}_0$. By Theorem 12.3.6 the regular locus of $\operatorname{Spec} C$ is open. Let $\mathfrak{s}(C)$ be the radical ideal of $C$ whose zero set is the singular locus. It is not zero, because $C_{(0)} = E$ is regular.

**Definition 14.39.4 (uniformization inside the singular locus, and PLU).**

1. The valuation $\mu$ is *uniformized at $C$ inside the singular locus* if there is a nonzero ideal $K'$ of $C$ with $\mathfrak{s}(C)^MC_{\mathfrak{c}} \subseteq K'C_{\mathfrak{c}}$ for some $M \ge 1$ such that $\mathcal{O}(C, K', \mu)$ is regular.
2. The valuation $\mu$ has *punctual local uniformization on* $B$, written $\mathrm{PLU}(B)$, if for each finite set $Z \subseteq \mathcal{O}_\mu$ there is a punctual ideal $L$ of $B$ such that $\mathcal{O}(B, L, \mu)$ is regular and contains $Z$.

Status: definitions.

Lean: not in Lean.

If $C_{\mathfrak{c}}$ is regular, then $\mathfrak{s}(C) \not\subseteq \mathfrak{c}$, and $K' = C$ satisfies part 1. If $\mu$ has rank one and is not trivial, then by Lemma 14.39.2, part 3, the punctual local rings of $B$ form a directed family with union $\mathcal{O}_\mu$. So $\mathrm{PLU}(B)$ says that the regular punctual local rings are cofinal in this family. $\mathrm{PLU}(B)$ is the punctual local uniformization of Remark 14.13.14, part 2, with the base model $B$ fixed.

**Theorem 14.39.5 (the singular locus is enough).** Let $\mu$ have rank one and be nontrivial.

1. If $\mu$ is punctually uniformized at $C$, then $\mu$ is uniformized at $C$ inside the singular locus.
2. Assume $\mathfrak{c} \supseteq \mathfrak{s}(C)$, and let $g \in \mathfrak{s}(C)$ be nonzero. Choose $N$ for $g$ as in fact (A), put $J_0 = gC + \mathfrak{c}^N$, $C_1 = C[J_0/g]$ and $S_1 = \mathcal{O}(C, J_0, \mu)$. Then $\mathfrak{c}^mS_1 \subseteq \mathfrak{s}(C_1)S_1$ for some $m \ge 1$. If $\mu$ is uniformized at $C_1$ inside the singular locus, then $\mu$ is punctually uniformized at $C$.
3. Let $C_0$ be an affine model. Then $\mu$ is punctually uniformized at each affine model $C \supseteq C_0$ if and only if $\mu$ is uniformized inside the singular locus at each affine model $C \supseteq C_0$.

Status: proved here, given Theorem 12.3.6, Lemmas 14.39.1 and 14.39.2 and fact (A).

Lean: not in Lean.

*Proof.* 1. Let $J$ be punctual with $\mathcal{O}(C, J, \mu)$ regular, and $\mathfrak{c}^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$. If $C_{\mathfrak{c}}$ is regular, take $K' = C$. Otherwise $\mathfrak{s}(C) \subseteq \mathfrak{c}$, so $\mathfrak{s}(C)^NC_{\mathfrak{c}} \subseteq \mathfrak{c}^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$, and $K' = J$ works.

2. The ideal $J_0$ is punctual, and $g$ is $\mu$-minimal in $J_0$ by the choice of $N$. Let $\mathfrak{q}$ be a prime of $S_1$ at which $S_1$ is not regular, and put $\mathfrak{p} = \mathfrak{q} \cap C$. If $\mathfrak{p} \ne \mathfrak{c}$, then by Lemma 14.39.1, $g \notin \mathfrak{q}$ and $(S_1)_{\mathfrak{q}} = C_{\mathfrak{p}}$. Then $g \notin \mathfrak{p}$, so $\mathfrak{s}(C) \not\subseteq \mathfrak{p}$, and $C_{\mathfrak{p}}$ is regular. This is a contradiction. So $\mathfrak{p} = \mathfrak{c}$, that is, $\mathfrak{c}S_1 \subseteq \mathfrak{q}$. The ring $S_1$ is a localization of $C_1$, so its singular locus is the zero set of $\mathfrak{s}(C_1)S_1$, and this ideal is radical. So $\mathfrak{c}S_1$ lies in each prime that contains $\mathfrak{s}(C_1)S_1$, hence in $\mathfrak{s}(C_1)S_1$. Since $\mathfrak{c}$ is finitely generated, $\mathfrak{c}^mS_1 \subseteq \mathfrak{s}(C_1)S_1$ for some $m$. Now let $K'$ be an ideal of $C_1$ with $\mathfrak{s}(C_1)^M(C_1)_{\mathfrak{c}_1} \subseteq K'(C_1)_{\mathfrak{c}_1}$ and $\mathcal{O}(C_1, K', \mu)$ regular. Here $(C_1)_{\mathfrak{c}_1} = S_1$, so $\mathfrak{c}^{mM}S_1 \subseteq K'S_1$. Lemma 14.39.2, part 1, shows that $\mathcal{O}(C_1, K', \mu)$ is a punctual local ring of $C$.

3. Part 1 gives one direction. Conversely, let $C \supseteq C_0$. If $C_{\mathfrak{c}}$ is regular, there is nothing to prove. Otherwise $\mathfrak{c} \supseteq \mathfrak{s}(C)$, and the ring $C_1$ of part 2 is an affine model with $C_1 \supseteq C \supseteq C_0$. By hypothesis $\mu$ is uniformized at $C_1$ inside the singular locus, and part 2 gives the claim. $\square$

So a punctual blow-up never has to touch the regular points of $C$ near $\mathfrak{c}$. This is the form in which embedded resolution algorithms work, and it is a necessary condition for $(\mathrm{Pt})$. It does not reduce $(\mathrm{Pt})$ to a known statement.

**Theorem 14.39.6 (reduction to good models).** Let $\mu$ have rank one and be nontrivial. Let $C \subseteq B$ be affine models. Write $B = C[I/h]$ with $I = (h, hb_1, \dots, hb_m)$ as in Lemma 14.13.5, part 5. Choose $N$ for $h$ as in fact (A), and put $P = I + \mathfrak{c}^N$, $C_P = C[P/h]$ and $S_P = \mathcal{O}(C, P, \mu)$. Then $P$ is punctual, $h$ is $\mu$-minimal in $P$, $B \subseteq C_P$ and $B_{\mathfrak{b}} \subseteq S_P$.

1. Let $L$ be a punctual ideal of $B$ with $R = \mathcal{O}(B, L, \mu) \supseteq S_P$. Then $R$ is a punctual local ring of $C$.
2. If $\mathrm{PLU}(B)$ holds, then $\mu$ is punctually uniformized at $C$.
3. Let $C_0$ be an affine model. These statements are equivalent.
   1. $\mu$ is punctually uniformized at each affine model $C \supseteq C_0$.
   2. $\mathrm{PLU}(C)$ holds for each affine model $C \supseteq C_0$.
   3. Each affine model $C \supseteq C_0$ lies in an affine model $B$ with $\mathrm{PLU}(B)$.
4. Assume that $\mu$ has local uniformization over $K$. Then $(\mathrm{Pt})(C)$ holds for each affine model $C \supseteq C_0$ if and only if the statements of part 3 hold.

Status: proved here, given Lemmas 14.13.5, 14.21.4 and 14.39.2 and fact (A).

Lean: not in Lean.

*Proof.* The ideal $P$ contains $\mathfrak{c}^N$, so it is punctual. The elements of $I$ have values at least $\mu(h)$, because $b_i \in \mathcal{O}_\mu$, and so do the elements of $\mathfrak{c}^N$. So $h$ is $\mu$-minimal in $P$, and $C_P = B[\mathfrak{c}^N/h] \supseteq B$. The center of $\mu$ on $C_P$ contracts to $\mathfrak{b}$, so $B_{\mathfrak{b}} \subseteq S_P$.

1. Let $l \in L$ be $\mu$-minimal. The ring $R$ is the local ring of $B[L/l]$ at its center, and $R \supseteq S_P \supseteq C_P$. So $B[L/l] \subseteq C_P[L/l] \subseteq R$, and by the intermediate ring lemma $\mathcal{O}(C_P, LC_P, \mu) = R$. The ideal $L$ is punctual for $B$, so $\mathfrak{b}^MB_{\mathfrak{b}} \subseteq LB_{\mathfrak{b}}$ for some $M$. Then $\mathfrak{c}^MS_P \subseteq \mathfrak{b}^MS_P \subseteq LS_P$, because $\mathfrak{c} \subseteq \mathfrak{b}$ and $B_{\mathfrak{b}} \subseteq S_P$. Lemma 14.39.2, part 1, applied to $C' = C_P$ and the ideal $LC_P$, shows that $R$ is a punctual local ring of $C$.

2. Let $Z$ be a finite set of generators of the $K$-algebra $C_P$. By $\mathrm{PLU}(B)$ there is a punctual $L$ with $R = \mathcal{O}(B, L, \mu)$ regular and $Z \subseteq R$. Then $C_P \subseteq R$. The ring $R$ is local and dominated by $\mu$, so the elements of $C_P$ outside the center of $\mu$ are units of $R$, and $S_P \subseteq R$. Part 1 applies.

3. Statement 2 implies statement 3 with $B = C$, and statement 3 implies statement 1 by part 2. Assume statement 1, let $C \supseteq C_0$, and let $Z \subseteq \mathcal{O}_\mu$ be finite. Apply the construction above to $B = C[Z]$. Then $C_P \supseteq B \supseteq C_0$, so by statement 1 there is a punctual ideal $L'$ of $C_P$ with $R = \mathcal{O}(C_P, L', \mu)$ regular. By Lemma 14.39.2, part 1, applied to $C' = C_P$, the ring $R$ is a punctual local ring of $C$, and $R \supseteq C_P \supseteq Z$. So $\mathrm{PLU}(C)$ holds.

4. Local uniformization gives a uniformizing model that contains $C$, for each $C$. So $(\mathrm{Pt})(C)$ for all $C \supseteq C_0$ is statement 1. $\square$

So, for a valuation of rank one with local uniformization, $(\mathrm{Pt})$ above $C_0$ asks for one good model above each model: a model $B$ with $\mathrm{PLU}(B)$. The good model need not be the given model, and it need not be regular at the center, but in all cases below it is.

### Two sources of good models

**Corollary 14.39.7 (quadratic sequences).** Let $\mu$ have rank one and be nontrivial.

1. Let $B$ be an affine model with $B_{\mathfrak{b}}$ regular, and assume that the union of the quadratic sequence of $B_{\mathfrak{b}}$ along $\mu$ is $\mathcal{O}_\mu$. Then $\mathrm{PLU}(B)$ holds.
2. Assume that $\mathcal{O}_\mu = B_{\mathfrak{b}}$ for some affine model $B$, for example that $\mu$ is divisorial, that is, $\mathcal{O}_\mu$ is the local ring of an affine model at a prime of height one. Then $\mu$ is punctually uniformized at each affine model $C$.
3. Let $\operatorname{trdeg}_KE = 2$. Then $\mu$ is punctually uniformized at each affine model $C$.
4. If $\dim B_{\mathfrak{b}} = 3$, the union of the quadratic sequence of $B_{\mathfrak{b}}$ along $\mu$ can be smaller than $\mathcal{O}_\mu$, also for valuations of rank one. Then part 1 does not apply (Example 14.39.14).

Status: parts 1 and 2 proved here, given Lemma 14.39.2, Theorem 14.39.6, Volume 1, Theorem 1.10.6, and [Mat, Theorem 19.3]. Part 3 proved here, given also Volume 5, Proposition 3.1.2, with its status, and Volume 5, Theorem 1.2.6. Part 4 is from [HLOST, Example 7.4], after Shannon [Sha73, Example 4.17].

Lean: not in Lean.

*Proof.* 1. Let $(R_i)$ be the quadratic sequence. The ring $R_{i+1}$ is a localization of $R_i[\mathfrak{m}_i/x]$, where $x$ is a $\mu$-minimal element of a regular system of parameters of $R_i$, so $x \in \mathfrak{m}_i \setminus \mathfrak{m}_i^2$. By Volume 1, Theorem 1.10.6, and [Mat, Theorem 19.3], each $R_i$ is regular. Each $R_i$ is a punctual local ring of $B$ by Lemma 14.39.2, part 2. The union is increasing and equal to $\mathcal{O}_\mu$, so a finite set $Z \subseteq \mathcal{O}_\mu$ lies in some $R_i$.

2. Let $C$ be an affine model, and put $B_1 = B[C]$. Then $B \subseteq B_1 \subseteq \mathcal{O}_\mu = B_{\mathfrak{b}}$, so $B_1$ has the local ring $\mathcal{O}_\mu$ at its center, by the intermediate ring lemma. This ring is a valuation ring and a Noetherian local domain that is not a field, so it is a discrete valuation ring, and it is regular. With $L = B_1$ we get $\mathcal{O}(B_1, B_1, \mu) = \mathcal{O}_\mu \supseteq Z$ for each $Z$, so $\mathrm{PLU}(B_1)$ holds, and Theorem 14.39.6, part 2, applies to $C \subseteq B_1$.

3. Let $C$ be an affine model. By Volume 5, Proposition 3.1.2, $\mu$ has local uniformization, so there is an affine model $B \supseteq C$ with $B_{\mathfrak{b}}$ regular. The ring $B_{\mathfrak{b}}$ is not a field, because $\mu$ is not trivial, and $\dim B_{\mathfrak{b}} \le \dim B = \operatorname{trdeg}_KE = 2$. If $\dim B_{\mathfrak{b}} = 1$, then $B_{\mathfrak{b}}$ is a discrete valuation ring dominated by $\mu$, so $B_{\mathfrak{b}} = \mathcal{O}_\mu$, and part 2 applies. If $\dim B_{\mathfrak{b}} = 2$, then Volume 5, Theorem 1.2.6, gives that the union of the quadratic sequence is $\mathcal{O}_\mu$. Part 1 gives $\mathrm{PLU}(B)$, and Theorem 14.39.6, part 2, gives the claim. $\square$

Part 3 holds for each field $K$, also for a finite or an imperfect field: Volume 5, Proposition 3.1.2, holds over each field, and Volume 5, Theorem 1.2.6, holds for each regular local ring of dimension $2$ that is essentially of finite type over a field. No separability enters. Part 3 gives no case of $(\mathrm{Pt})$ for $n \ge 3$. For valuations of rank one that are not discrete, Shannon and Granja give a criterion for the union of the quadratic sequence to be $\mathcal{O}_\mu$, in terms of the height one primes of the rings $R_i$ ([Sha73, Proposition 4.18], [Gra04, Theorem 13], as quoted in [HLOST, Introduction]). Part 4 is stated for $\dim B_{\mathfrak{b}} = 3$ only, because Example 14.39.14 is in dimension $3$ and we did not check an example in higher dimension. We do not know whether every valuation of reduced type has a model where this criterion holds.

**Proposition 14.39.8 (monomial models).** Let $\mu$ have rank one. Let $B$ be an affine model with $B_{\mathfrak{b}}$ regular of dimension $n$, and let $x_1, \dots, x_n \in B$ be a regular system of parameters of $B_{\mathfrak{b}}$ such that the values $w_i = \mu(x_i)$ are linearly independent over $\mathbb{Q}$. Then $\mathrm{PLU}(B)$ holds. In more detail, for each finite set $Z \subseteq \mathcal{O}_\mu$ there are elements $y_1, \dots, y_n \in \mathcal{O}_\mu$ of the form $y_j = x^{u_j}$ with $u_j \in \mathbb{Z}^n$, an element $h = x^\beta$ with $\beta \in \mathbb{N}^n$, and an $N \ge 1$ such that, for $I = (h, hy_1, \dots, hy_n) + \mathfrak{b}^N$, the ring $\mathcal{O}(B, I, \mu)$ is the local ring of $B[y_1, \dots, y_n]$ at its center, it is regular with the regular system of parameters $y_1, \dots, y_n$, and it contains $Z$.

Status: proved here, given Lemma 14.13.5, [Abh56, Theorem 1], [CLS, Theorem 11.1.9] and [Mat, Theorem 13.5].

Lean: not in Lean.

*Proof.* We write $R = B_{\mathfrak{b}}$, $\mathfrak{m} = \mathfrak{b}R$, $x^\alpha = \prod_ix_i^{\alpha_i}$ for $\alpha \in \mathbb{Z}^n$, $\langle \alpha, w \rangle = \sum_i\alpha_iw_i$ and $\delta = \min_iw_i > 0$. Since the $w_i$ are linearly independent over $\mathbb{Q}$, distinct $\alpha$ give distinct values $\langle \alpha, w \rangle$.

Step 1 (expansions). Let $f \in R$ be nonzero, and choose $m$ with $m\delta > \mu(f)$. Each element of $\mathfrak{m}^j$ has the form $\sum_{|\alpha| = j}r_\alpha x^\alpha$ with $r_\alpha \in R$, and each $r_\alpha$ is a unit or lies in $\mathfrak{m}$. By induction on $j$ we get
$$f = \sum_{|\alpha| < m}c_\alpha x^\alpha + \sum_{|\gamma| = m}r_\gamma x^\gamma,$$
with each $c_\alpha$ a unit of $R$ or $0$, and $r_\gamma \in R$. The terms $c_\alpha x^\alpha$ with $c_\alpha \ne 0$ have the distinct values $\langle \alpha, w \rangle$, and the second sum has value at least $m\delta > \mu(f)$. So some $c_\alpha$ is not zero, there is exactly one $\alpha_0 = \alpha_0(f)$ with $c_{\alpha_0} \ne 0$ and $\langle \alpha_0, w \rangle$ minimal, and $\mu(f) = \langle \alpha_0, w \rangle$. Let $D(f)$ be the finite set of the vectors $\alpha - \alpha_0$ with $c_\alpha \ne 0$ and $\alpha \ne \alpha_0$, and $\gamma - \alpha_0$ with $|\gamma| = m$. Each $d \in D(f)$ has $\langle d, w \rangle > 0$.

Step 2 (a regular cone). Write each $z \in Z$ as $z = f_z/g_z$ with $f_z, g_z \in B$, and put $a_z = \alpha_0(f_z) - \alpha_0(g_z)$. Then $\langle a_z, w \rangle = \mu(z) \ge 0$, and $a_z = 0$ if $\mu(z) = 0$. Let $D$ be the union of the sets $D(f_z)$ and $D(g_z)$, the vectors $a_z \ne 0$ and the unit vectors $e_1, \dots, e_n$. It is finite, and $\langle d, w \rangle > 0$ for each $d \in D$. So $U = \{v \in \mathbb{R}^n : \langle d, v \rangle > 0 \text{ for each } d \in D\}$ is an open convex cone with $w \in U$, and $U$ lies in the positive orthant. Choose rational points $q_1, \dots, q_n$ of $U$ near $w$ such that $w$ lies in the interior of the cone $\sigma_0$ that they span. Then $\sigma_0 \setminus \{0\} \subseteq U$. By [CLS, Theorem 11.1.9], the fan of the faces of $\sigma_0$ has a refinement by regular cones. The vector $w$ lies in no hyperplane defined over $\mathbb{Q}$, because its coordinates are linearly independent over $\mathbb{Q}$. So $w$ lies in the interior of a regular cone $\sigma$ of dimension $n$ of the refinement. Let $v_1, \dots, v_n$ be its primitive generators. They form a basis of $\mathbb{Z}^n$, they lie in $U$, so they have positive integer coordinates, and $w = \sum_j\lambda_jv_j$ with each $\lambda_j > 0$.

Step 3 (the new parameters). Let $u_1, \dots, u_n \in \mathbb{Z}^n$ be the dual basis, $\langle u_j, v_i \rangle = \delta_{ij}$, and put $y_j = x^{u_j}$. For each $d \in \mathbb{Z}^n$ we have $d = \sum_j\langle d, v_j \rangle u_j$, so $x^d = \prod_jy_j^{\langle d, v_j \rangle}$. In particular $\mu(y_j) = \langle u_j, w \rangle = \lambda_j > 0$, and $x_i = \prod_jy_j^{(v_j)_i}$ with positive exponents. Put $B' = B[y_1, \dots, y_n] \subseteq \mathcal{O}_\mu$, with center $\mathfrak{b}'$, and $R' = B'_{\mathfrak{b}'}$. Then $R \subseteq R'$, and $R'$ is a localization of $R[y_1, \dots, y_n]$. Modulo $(y_1, \dots, y_n)$ the ring $R[y_1, \dots, y_n]$ becomes a quotient of $R/(x_1, \dots, x_n) = \kappa(\mathfrak{b})$, because each $x_i$ lies in $(y_1, \dots, y_n)$. So $R'/(y_1, \dots, y_n)R'$ is a localization of a quotient of a field, and it is not zero. So it is a field, and $(y_1, \dots, y_n)R'$ is the maximal ideal of $R'$. By [Mat, Theorem 13.5], $\dim R' \le n$. The valuation $\mu$ dominates $R'$ and has rational rank at least $n$, so $\dim R' \ge n$ by [Abh56, Theorem 1]. So $R'$ is regular of dimension $n$ with the regular system of parameters $y_1, \dots, y_n$.

Step 4 (a punctual ideal). Choose $\beta \in \mathbb{N}^n$ with $\beta + u_j \ge 0$ coordinatewise for each $j$, put $h = x^\beta \in B$, and choose $N \ge \max_j\langle \beta, v_j \rangle$. Then $hy_j = x^{\beta + u_j} \in B$. Put $I = (h, hy_1, \dots, hy_n) + \mathfrak{b}^N$. It is punctual. An element of $\mathfrak{b}^N$ has the form $\sum_{|\gamma| = N}r_\gamma x^\gamma$ with $r_\gamma \in R$, and $x^\gamma/h = \prod_jy_j^{\langle \gamma - \beta, v_j \rangle}$ with $\langle \gamma, v_j \rangle \ge |\gamma| = N \ge \langle \beta, v_j \rangle$. So $\mathfrak{b}^N/h \subseteq R[y_1, \dots, y_n] \subseteq R' \subseteq \mathcal{O}_\mu$. So $h$ is $\mu$-minimal in $I$, and $B' \subseteq B[I/h] \subseteq R'$. By the intermediate ring lemma, $\mathcal{O}(B, I, \mu) = R'$.

Step 5 ($Z \subseteq R'$). Let $f \in \{f_z, g_z\}$, with the expansion of Step 1. For $d \in D(f)$ we have $\langle d, v_j \rangle > 0$ for each $j$, because $v_j \in U$, so $x^d$ lies in the maximal ideal of $R'$. So $f = x^{\alpha_0(f)}\epsilon_f$, where $\epsilon_f = c_{\alpha_0} + \sum_{\alpha \ne \alpha_0}c_\alpha x^{\alpha - \alpha_0} + \sum_\gamma r_\gamma x^{\gamma - \alpha_0}$ is a unit of $R'$. Then $z = x^{a_z}\epsilon_{f_z}\epsilon_{g_z}^{-1}$. If $a_z \ne 0$, then $a_z \in D$, and $x^{a_z} \in R'$ as before. So $z \in R'$. $\square$

The ideal $(h, hy_1, \dots, hy_n)$ alone gives $B[y_1, \dots, y_n]$ by Lemma 14.13.5, part 5, but it is not punctual in general (Example 14.39.14). The summand $\mathfrak{b}^N$ makes it punctual and does not change the local ring. This is the step that a toric chart needs in order to become a punctual blow-up.

**Theorem 14.39.9 (punctual uniformization of Abhyankar valuations).** Let $k$ be a perfect field of characteristic $p$, finite or infinite, let $F/k$ be a function field of transcendence degree $n$ in which $k$ is algebraically closed, and let $\nu$ be a valuation of $F/k$ of rank one, rational rank $r$ and residue transcendence degree $d$ with $r + d = n$, that is, an Abhyankar valuation of rank one. Then $\nu$ is punctually uniformized at each affine model $C$ of $\nu$ over $k$. So $(\mathrm{Pt})(C)$ holds for $\nu$ at each affine model $C$. In particular this holds for $n = 4$ and each valuation of rank one and rational rank $4$.

Status: proved here, given [KK05, Theorem 1.1]. For $n = 4$, $r = 4$ and $k$ infinite, Theorem 12.18.43, with its status, gives a second proof.

Lean: not in Lean.

*Proof.* The valuation has rank one, so it is not trivial, and $r \ge 1$. The field $k$ is perfect, so $\kappa_\nu/k$ is separable. The group $\Gamma$ has rational rank $r$, so it contains elements $\gamma_1, \dots, \gamma_r$ that are linearly independent over $\mathbb{Q}$. We can take them positive. Choose $\zeta_j \in F$ with $\nu(\zeta_j) = \gamma_j$. Then $\zeta_j \in \mathcal{O}_\nu$. Let $Z$ be the union of a finite set of generators of the $k$-algebra $C$ and the set $\{\zeta_1, \dots, \zeta_r\}$. By [KK05, Theorem 1.1] there is a variety $X$ over $k$ with function field $F$ such that $\nu$ is centered at a smooth point $x \in X$, $\dim \mathcal{O}_{X, x} = r$, $Z \subseteq \mathcal{O}_{X, x}$, and each element of $Z$ is a unit of $\mathcal{O}_{X, x}$ times a monomial in a regular system of parameters $a_1, \dots, a_r$ of $\mathcal{O}_{X, x}$. Put $w_i = \nu(a_i)$. Then each $\gamma_j$ is a combination of $w_1, \dots, w_r$ with coefficients in $\mathbb{N}$. So the $\mathbb{Q}$-span of $w_1, \dots, w_r$ contains $r$ linearly independent elements, and $w_1, \dots, w_r$ are linearly independent over $\mathbb{Q}$. Let $\operatorname{Spec} B_0$ be an affine open set of $X$ that contains $x$, and let $B$ be the $k$-algebra generated by $B_0$, $Z$ and $a_1, \dots, a_r$. Then $B_0 \subseteq B \subseteq \mathcal{O}_{X, x} \subseteq \mathcal{O}_\nu$, and $\mathcal{O}_{X, x}$ is the local ring of $B_0$ at the center of $\nu$. So $B$ is an affine model of $\nu$ with $C \subseteq B$ and $B_{\mathfrak{b}} = \mathcal{O}_{X, x}$, by the intermediate ring lemma. Proposition 14.39.8, with $\dim B_{\mathfrak{b}} = r$ and the parameters $a_1, \dots, a_r \in B$, gives $\mathrm{PLU}(B)$, and Theorem 14.39.6, part 2, gives the claim. $\square$

The proof uses [KK05, Theorem 1.1] only to find one regular model above $C$ with parameters of rationally independent values. Then Proposition 14.39.8 and Theorem 14.39.6 build the punctual ideal. Cutkosky gives such a model over every ground field, with no hypothesis on the residue field [Cut20, Theorems 1.1 and 1.3]. With it, Theorem 12.55.2 proves the conclusion of Theorem 14.39.9 over every field, without the hypotheses that $k$ is perfect and algebraically closed in $F$. For $n = 4$, $r = 4$ and $k$ infinite, Theorem 12.18.43 with $r = 4$ and $s = 0$ gives another such model: a normal projective model $W$ above the normalization of the closure of $\operatorname{Spec} C$, with a regular center and a regular system of parameters whose values form a $\mathbb{Z}$-basis of $\Gamma$. That route needs $k$ infinite, because Theorem 12.18.43 uses it (the conventions of Section 12.18). Theorem 12.18.41, the case of rational rank $4$ in Section 12.18, blows up an ideal supported at the center and then normalizes. Normalization is not a blow-up, so Theorem 12.18.41 does not give Theorem 14.39.9 directly. Theorem 14.39.9 does not touch the reduced type, where $d = 0$ and $r \le 3$, so $r + d < 4$.

### The obstruction for the reduced type

**Proposition 14.39.10 (monomial valuations with $d = 0$ are Abhyankar).** Let $\mu$ have rank one, let $B$ be an affine model with $B_{\mathfrak{b}}$ regular of dimension $n$, and let $x_1, \dots, x_n$ be a regular system of parameters of $B_{\mathfrak{b}}$, with $w_i = \mu(x_i)$. Assume that $\mu$ is *monomial in* $x$: for each finite set $A \subseteq \mathbb{N}^n$ and units $c_\alpha$ of $B_{\mathfrak{b}}$,
$$\mu\Big(\sum_{\alpha \in A}c_\alpha x^\alpha\Big) = \min_{\alpha \in A}\langle \alpha, w \rangle.$$
Assume also that $\kappa_\mu$ is algebraic over $\kappa(\mathfrak{b})$. Then $w_1, \dots, w_n$ are linearly independent over $\mathbb{Q}$, and $\mu$ has rational rank $n$. So, when $E/K$ has transcendence degree $n$, $\mu$ is an Abhyankar valuation.

Status: proved here, given [Abh56, Theorem 1].

Lean: not in Lean.

*Proof.* Assume $\langle a, w \rangle = 0$ for some nonzero $a \in \mathbb{Z}^n$. Write $a = a^+ - a^-$ with $a^\pm \in \mathbb{N}^n$ of disjoint supports. Then $t = x^{a^+}/x^{a^-}$ has value $0$. Its residue $\tau \in \kappa_\mu$ is algebraic over $\kappa(\mathfrak{b})$. Let $T^e + \bar b_{e-1}T^{e-1} + \dots + \bar b_0$ be its minimal polynomial over $\kappa(\mathfrak{b})$. For each $i$ choose $c_i \in B_{\mathfrak{b}}$ with residue $\bar b_i$, with $c_i$ a unit if $\bar b_i \ne 0$ and $c_i = 0$ if $\bar b_i = 0$, and put $c_e = 1$. Then $Q = \sum_{i \le e}c_it^i$ has residue $0$, so $\mu(Q) > 0$. The element $G = x^{ea^-}Q = \sum_ic_ix^{ea^- + ia}$ is a sum of terms $c_ix^{ea^- + ia}$ with distinct exponents in $\mathbb{N}^n$, all of the value $e\langle a^-, w \rangle$, and with unit coefficients $c_i$ for the $i$ with $c_i \ne 0$. The term with $i = e$ occurs. By the hypothesis, $\mu(G) = e\langle a^-, w \rangle$. But $\mu(G) = e\langle a^-, w \rangle + \mu(Q) > e\langle a^-, w \rangle$. This is a contradiction. So the $w_i$ are linearly independent over $\mathbb{Q}$, and the rational rank is at least $n$. By [Abh56, Theorem 1], it is at most $\dim B_{\mathfrak{b}} = n$. $\square$

For a valuation $\nu$ of reduced type we have $d = 0$, so $\kappa_\nu$ is algebraic over $k$, and $r \le 3 < 4$. So $\nu$ is monomial in no regular system of parameters of any model. Conversely, the hypothesis of Proposition 14.39.8 implies that $\mu$ is monomial in $x$, by Step 1 of its proof. So the method of Proposition 14.39.8 does not reach the reduced type, and Corollary 14.39.7, part 1, needs a model whose quadratic sequence reaches $\mathcal{O}_\nu$, which we do not know how to find when $n \ge 3$. With Theorem 14.39.6 this is the exact form of what stays open: for a valuation $\nu_s$ of reduced type over $k_s$ with local uniformization, $(\mathrm{Pt})$ holds above $C_0$ if and only if each affine model above $C_0$ lies in an affine model $B$ with $\mathrm{PLU}(B)$, and no known construction of such a $B$ applies.

### The residue condition at a finite level

**Theorem 14.39.11 (the residue condition by a punctual blow-up).** Let $\nu^\infty$ be an extension of $\nu$ to $F[\bar k]$, and let $k_s$, $F_s$ and $\nu_s$ be as in Definition 14.20.4. Here $k_s$ can be infinite over $k$. For a finite extension $k_1$ of $k$ with $k_1 \subseteq k_s$, put $\nu_1 = \nu^\infty|_{F[k_1]}$, and let $\theta_1$ be a primitive element of $k_1$ over $k$.

1. $(k_1, \nu_1)$ is a split datum. Let $\nu$ have rank one and be nontrivial, and let $A$ be an affine model of $\nu$ over $k$ with center $\mathfrak{p}$. Choose $a \in \mathcal{O}_\nu$ with $\theta_1 - a \in \mathfrak{m}_{\nu_1}$, write $a = g/h$ with $g, h \in A$, choose $N$ for $h$ as in fact (A), and put $J = (g, h) + \mathfrak{p}^N$ and $A' = A[J/h]$. Then $J$ is punctual, $h$ is $\nu$-minimal in $J$, and $A'$ satisfies the residue condition for $k_1$.
2. In part 1, if $\nu_1$ is punctually uniformized at $A'[k_1]$, then $\nu$ is punctually uniformized at $A'$ and at $A$.
3. Let $C$ be an affine model of $\nu$ over $k$, of any rank. If $\nu_s$ is punctually uniformized at $C[k_s]$, then there is a finite extension $k_2$ of $k$ with $k_2 \subseteq k_s$ such that $\nu_3 = \nu^\infty|_{F[k_3]}$ is punctually uniformized at $C[k_3]$ for each finite extension $k_3$ of $k$ with $k_2 \subseteq k_3 \subseteq k_s$.
4. Assume that there are an affine model $A_0$ of $\nu$ over $k$ and a finite extension $k_1$ of $k$ with $k_1 \subseteq k_s$ such that for each affine model $A \supseteq A_0$ there is a punctual ideal $J_s$ of $A[k_s]$ for $\nu_s$, generated by elements of $A[k_1]$, with $\mathcal{O}(A[k_s], J_s, \nu_s)$ regular. Then $\nu$ has local uniformization over $k$.

Status: proved here, given Lemma 14.20.1, Theorem 14.38.5, Lemma 14.39.2, fact (A) and [Mat, Theorems 7.5 and 23.7 (i)].

Lean: not in Lean.

*Proof.* 1. Let $\lambda \in k_1$. It is integral over $k$, so $\lambda \in \mathcal{O}_{\nu^\infty}$, and its residue lies in $\kappa_\nu$ by the definition of $k_s$. Choose $a_\lambda \in \mathcal{O}_\nu$ with the same residue. Then $\lambda - a_\lambda \in \mathfrak{m}_{\nu^\infty} \cap F[k_1] = \mathfrak{m}_{\nu_1}$. So $(k_1, \nu_1)$ is a split datum. Since $a = g/h \in \mathcal{O}_\nu$, we have $\nu(g) \ge \nu(h)$, and $\nu(\mathfrak{p}^N) \ge \nu(h)$ by fact (A), so $h$ is $\nu$-minimal in $J$. The ideal $J$ contains $\mathfrak{p}^N$, so it is punctual. The ring $A'$ contains $a$, so the residue of $\theta_1$ lies in $\kappa(\mathfrak{m}_\nu \cap A')$, and $A'$ satisfies the residue condition (the remarks after Definition 14.38.2).

2. By Theorem 14.38.5, part 5, applied to $A'$ and $(k_1, \nu_1)$, $\nu$ is punctually uniformized at $A'$. Let $L$ be a punctual ideal of $A'$ with $\mathcal{O}(A', L, \nu)$ regular. The center $\mathfrak{p}'$ of $A'$ contains $\mathfrak{p}$, so $L$ satisfies the hypothesis of Lemma 14.39.2, part 1, for $C = A$ and $C' = A'$. So $\mathcal{O}(A', L, \nu)$ is a punctual local ring of $A$.

3. Let $J_s$ be a punctual ideal of $C_s = C[k_s]$ with $S_s = \mathcal{O}(C_s, J_s, \nu_s)$ regular. Let $g_1, \dots, g_a$ generate $J_s$, with $g_1$ $\nu_s$-minimal. By Lemma 14.20.1, $C \otimes_k k_s \to C_s$ is an isomorphism. Each $g_i$ is a finite sum of elements $c \otimes \lambda$, so there is a finite extension $k_2$ of $k$ inside $k_s$ with $g_i \in C[k_2]$ for each $i$. Let $k_3$ be finite with $k_2 \subseteq k_3 \subseteq k_s$, put $C_3 = C[k_3]$, $J_3 = (g_1, \dots, g_a)C_3$ and $\nu_3 = \nu^\infty|_{F[k_3]}$. Then $J_3C_s = J_s$, and $g_1$ is $\nu_3$-minimal in $J_3$. By Lemma 14.20.1 over $k_3$, $C_3 \otimes_{k_3} k_s \to C_s$ and $F[k_3] \otimes_{k_3} k_s \to F_s$ are isomorphisms. So $C_s$ is free over $C_3$. The chart $C'_3 = C_3[J_3/g_1]$ satisfies $C'_3[k_s] = C_s[J_s/g_1]$, as in the proof of Theorem 14.38.5, part 1, and $C'_3 \otimes_{k_3} k_s \to C'_3[k_s]$ is an isomorphism, because it is the restriction of the isomorphism for $F[k_3]$. So $C'_3 \to C_s[J_s/g_1]$ is flat. The centers of $\nu_s$ contract to the centers of $\nu_3$. So the map $S_3 = \mathcal{O}(C_3, J_3, \nu_3) \to S_s$ is a local homomorphism and a localization of a flat map, so it is faithfully flat. Since $S_s$ is regular, $S_3$ is regular [Mat, Theorem 23.7 (i)]. Let $R_3 \to R_s$ be the map of the local rings of $C_3$ and $C_s$ at the centers, with maximal ideals $\mathfrak{m}_3$ and $\mathfrak{m}_s$. It is faithfully flat for the same reason. If $\mathfrak{m}_s^N \subseteq J_sR_s$, then $\mathfrak{m}_3^NR_s \subseteq J_3R_s$, so $\mathfrak{m}_3^N \subseteq J_3R_s \cap R_3 = J_3R_3$ [Mat, Theorem 7.5]. So $J_3$ is punctual for $\nu_3$, and $\nu_3$ is punctually uniformized at $C_3$.

4. Let $Z \subseteq \mathcal{O}_\nu$ be finite. Choose $a_1 \in \mathcal{O}_\nu$ with $\theta_1 - a_1 \in \mathfrak{m}_{\nu_1}$, and put $A = A_0[Z, a_1]$. It satisfies the residue condition for $k_1$. Let $J_s$ be as in the hypothesis. The proof of part 3, with $k_2 = k_3 = k_1$, shows that $\nu_1$ is punctually uniformized at $A[k_1]$. Theorem 14.38.5, part 5, gives a uniformizing model $B \supseteq A \supseteq Z$ over $k$. $\square$

Parts 1 and 2 weaken the residue condition. At a fixed finite level $k_1$, the residue condition costs only a punctual blow-up of $A$, and this blow-up does not lose punctual uniformization at $A$. Part 3 holds for all $k_\nu$, finite or infinite. Part 4 shows that a uniform finite level for the ideals upstairs is enough. When $k_\nu$ is finite over $k$, the field $k_s$ is finite over $k$, the hypothesis of part 4 with $k_1 = k_s$ is the conclusion of $(\mathrm{Pt})(A[k_s])$, and part 4 gives back Corollary 14.38.7, part 2.

**Remark 14.39.12 (the circle when $k_\nu$ is infinite).** Let $k_\nu$ be infinite over $k$, and let $\nu_s$ be punctually uniformized at $A[k_s]$ for each affine model $A$. Part 3 of Theorem 14.39.11 gives a finite level $k_2(A)$, and part 1 gives a punctual blow-up $A'$ of $A$ with the residue condition for $k_2(A)$. To descend, we need $\nu_2$ to be punctually uniformized at $A'[k_2(A)]$. Part 3 applied to $A'$ gives this only at the level $k_2(A')$, and $k_2(A')$ can be larger than $k_2(A)$. Two statements would break the circle. The first is a uniform level as in part 4. The second is that punctual uniformization passes from a model to its punctual blow-ups: if $\mu$ is punctually uniformized at $C$ and $C' = C[J/f]$ with $J$ punctual, then $\mu$ is punctually uniformized at $C'$. Lemma 14.39.2, part 1, gives the other direction only. We do not know either statement for the reduced type, and the residue condition when $k_\nu$ is infinite stays open.

### Examples

**Example 14.39.13 ($(\mathrm{Pt})$ fails in rank 2).** Let $K = k$ be any field, $E = k(t, z)$, and let $\nu$ be the valuation of rank $2$ obtained by composing $\operatorname{ord}_t$ with $\operatorname{ord}_z$ on the residue field $k(z)$. For $f \in k[t, z]$ nonzero, write $f = t^ag$ with $g(0, z) \ne 0$. Then $\nu(f) = (a, \operatorname{ord}_zg(0, z)) \in \mathbb{Z}^2$, ordered lexicographically. It has rational rank $2$ and residue field $k$, so it is an Abhyankar valuation. Its coarsening $\nu' = \operatorname{ord}_t$ has $\mathcal{O}_\nu \subseteq \mathcal{O}_{\nu'}$. Let $C = k[t^2, t^3, z] = k[z] + t^2k[t, z]$. The center of $\nu$ on $C$ is $\mathfrak{c} = (t^2, t^3, z)$. The center of $\nu'$ on $C$ is $\mathfrak{p}' = t^2k[t, z] = (t^2, t^3)C$, because an element $a(z) + t^2b$ of $C$ is divisible by $t$ in $k[t, z]$ if and only if $a = 0$. So $\mathfrak{p}' \ne \mathfrak{c}$. The ring $C_{\mathfrak{p}'}$ is not normal. Indeed, $t = t^3/t^2$ is integral over $C$, since $t^2 \in C$. If $t = f/g$ with $f \in C$ and $g = g_0(z) + t^2b \in C \setminus \mathfrak{p}'$, then $g_0 \ne 0$, and the coefficient of $t$ in $tg = f$ is $g_0(z)$, while elements of $C$ have no term of degree $1$ in $t$. So $C_{\mathfrak{p}'}$ is not regular. The model $k[t, z] \supseteq C$ is a uniformizing model, since its center $(t, z)$ is a regular point. By Proposition 14.39.3, part 3, $(\mathrm{Pt})(C)$ fails for $\nu$. For each $n \ge 2$, take $E = k(t, z, w_3, \dots, w_n)$, $C = k[t^2, t^3, z, w_3, \dots, w_n]$, and let $\nu$ be $\operatorname{ord}_t$ composed with any valuation of $k(z, w_3, \dots, w_n)$ centered at the origin of $k[z, w_3, \dots, w_n]$. The same argument works: the center of $\operatorname{ord}_t$ on $C$ is $t^2k[t, z, w]$, its local ring is not normal, and $k[t, z, w]$ is a uniformizing model. These valuations have rank at least $2$, so they are not of reduced type. If the valuation of $k(z, w_3, \dots, w_n)$ has rank one, for example the order valuation of $k[z, w_3, \dots, w_n]_{(z, w_3, \dots, w_n)}$, then $\nu$ has rank exactly $2$.

**Example 14.39.14 (the valuation of Shannon).** Let $k$ be a field, $B = k[x, y, z]$, $\mathfrak{b} = (x, y, z)$, and let $\mu$ be the monomial valuation of $k(x, y, z)$ with
$$a = \mu(x) = 2 + \sqrt 2 + \sqrt 3,\quad b = \mu(y) = 1 + \sqrt 2 + \sqrt 3,\quad c = \mu(z) = 6 + 4\sqrt 2 + 5\sqrt 3.$$
These numbers are linearly independent over $\mathbb{Q}$, and $c - a - b = 3 + 2\sqrt 2 + 3\sqrt 3 > 0$. By [HLOST, Example 7.4], which follows Shannon [Sha73, Example 4.17], the element $\theta = z/(xy)$ does not lie in the union $S$ of the quadratic sequence of $B_{\mathfrak{b}}$ along $\mu$, and $S$ is not a valuation ring. So Corollary 14.39.7, part 1, does not apply to $B$. Proposition 14.39.8 applies. Put $v_1 = (2, 1, 6)$, $v_2 = (1, 1, 4)$ and $v_3 = (1, 1, 5)$. These vectors form a basis of $\mathbb{Z}^3$ (the determinant is $1$), they have positive coordinates, and $w = (a, b, c) = v_1 + \sqrt 2\,v_2 + \sqrt 3\,v_3$. The dual basis is $u_1 = (1, -1, 0)$, $u_2 = (1, 4, -1)$, $u_3 = (-2, -2, 1)$, so
$$y_1 = \frac{x}{y},\quad y_2 = \frac{xy^4}{z},\quad y_3 = \frac{z}{x^2y^2},$$
with values $1$, $\sqrt 2$ and $\sqrt 3$, and $x = y_1^2y_2y_3$, $y = y_1y_2y_3$, $z = y_1^6y_2^4y_3^5$ and $\theta = y_1^3y_2^2y_3^3$. Take $\beta = (2, 2, 1)$ and $h = x^2y^2z$. Then $hy_1 = x^3yz$, $hy_2 = x^3y^6$, $hy_3 = z^2$, and $\langle \beta, v_j \rangle = 12, 8, 9$, so $N = 12$ works. For
$$I = (x^2y^2z,\ x^3yz,\ x^3y^6,\ z^2) + (x, y, z)^{12},$$
the element $h$ is $\mu$-minimal in $I$, $B[I/h] = k[y_1, y_2, y_3]$, and $\mathcal{O}(B, I, \mu) = k[y_1, y_2, y_3]_{(y_1, y_2, y_3)}$. This is a regular punctual local ring of $B$ that contains $\theta$, so it is contained in no ring of the quadratic sequence. The ideal $(h, hy_1, hy_2, hy_3)$ alone has the zero set $\{z = 0,\ xy = 0\}$, two lines through the origin, so it is not punctual. This valuation has rank one and rational rank $3$ in transcendence degree $3$, so it is an Abhyankar valuation. The example shows that the punctual local rings are more flexible than the quadratic sequence. It does not say anything about the reduced type.

### What stays open

1. $(\mathrm{Pt})(C)$ for the valuations of reduced type. By Theorem 14.39.6 and Proposition 14.39.10, it asks for a model $B$ with $\mathrm{PLU}(B)$ above each model, and such a $B$ cannot be monomial. Corollary 14.39.7 needs a model whose quadratic sequence reaches $\mathcal{O}_\nu$, and we do not know such a model for $n \ge 3$.
2. Whether punctual uniformization passes from a model to its punctual blow-ups (Remark 14.39.12). A positive answer, together with Theorem 14.39.11, would remove the residue condition when $k_\nu$ is infinite, for valuations of rank one.
3. A uniform finite level as in Theorem 14.39.11, part 4, when $k_\nu$ is infinite over $k$.
4. Centers that are not punctual. Example 14.39.13 shows that in rank at least $2$ the uniformizing models are not punctual in general, so a split descent for such valuations needs centers that leave the closed point. For the reduced type this question is open, as in Section 14.38.
5. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ for each prime $p$, and kernel G.

### Exercises

1. In Lemma 14.39.1, show that the hypothesis that $J$ is punctual is needed. Let $C = k[x, y, z]$, let $\mu$ be the monomial valuation with $\mu(x) = 1$, $\mu(y) = \sqrt 2$, $\mu(z) = \sqrt 3$, let $J = (x, y)$ and $f = x$. Show that $\mathfrak{q} = xS$ is a prime of $S = \mathcal{O}(C, J, \mu)$ with $\mathfrak{q} \cap C = (x, y)$, and that $S_{\mathfrak{q}}$ has dimension $1$ while $C_{(x, y)}$ has dimension $2$.
2. Prove the first claim of Lemma 14.39.2, part 3, in detail: show that the center of $\mu$ on $C[J_1J_2/(f_1f_2)]$ contracts to the center on $C[J_1/f_1]$.
3. Let $\mu$ be the monomial valuation of $k(x, y)$ with $\mu(x) = 1$ and $\mu(y) = \sqrt 2$, and let $Z = \{y/x, x^2/y\}$. Follow the proof of Proposition 14.39.8 to find a punctual ideal $I$ of $k[x, y]$ with $\mathcal{O}(k[x, y], I, \mu)$ regular and containing $Z$. (Hint: use the cone spanned by $(2, 3)$ and $(3, 4)$.)
4. Show that the hypothesis on $\kappa_\mu$ in Proposition 14.39.10 is needed: the order valuation of $k[x, y]_{(x, y)}$ is monomial in $x, y$ with $w = (1, 1)$, and its residue field is $k(y/x)$.
5. In Example 14.39.13, show that the integral closure of $C_{\mathfrak{p}'}$ is $k[t, z]_{(t)}$, and that the center of $\operatorname{ord}_t$ on each affine model that contains $k[t, z]$ is a regular point.
6. In Example 14.39.14, check that $\langle \gamma, v_j \rangle \ge \langle \beta, v_j \rangle$ for each $\gamma \in \mathbb{N}^3$ with $|\gamma| = 12$, and that $k[y_1, y_2, y_3]/(y_1, y_2, y_3) = k$.

### What this section does not prove

- It does not prove $(\mathrm{Pt})(C)$ or punctual local uniformization for any valuation of reduced type.
- It does not remove the residue condition when $k_\nu$ is infinite over $k$. It reduces that case to a uniform level or to the passage of punctual uniformization to punctual blow-ups, and it proves neither.
- It does not treat centers that are not punctual.
- It does not prove $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$, or any instance of it that is not covered by Proposition 13.11.8.
- It does not prove $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$, kernel G, kernel K3, kernel P, Target T0 or $\mathrm{Res}(p, 4)$.
- Nothing in this section is in Lean.

### Status

- Lemmas 14.39.1 and 14.39.2: proved here, given Lemma 14.13.5 and Lemma 14.21.4.
- Proposition 14.39.3: proved here, given [Mat, Theorem 19.3].
- Definition 14.39.4: definitions.
- Theorem 14.39.5: proved here, given Theorem 12.3.6.
- Theorem 14.39.6: proved here.
- Corollary 14.39.7: parts 1 and 2 proved here, given Volume 1, Theorem 1.10.6. Part 3 proved here, given Volume 5, Proposition 3.1.2, with its status, and Volume 5, Theorem 1.2.6. Part 4, in dimension $3$, is quoted from [HLOST, Example 7.4].
- Proposition 14.39.8: proved here, given [Abh56, Theorem 1], [CLS, Theorem 11.1.9] and [Mat, Theorem 13.5].
- Theorem 14.39.9: proved here, given [KK05, Theorem 1.1]. For $n = 4$, $r = 4$ and $k$ infinite, Theorem 12.18.43, with its status, gives a second proof. Theorem 12.55.2 proves it over every field, without these hypotheses, given [Cut20, Theorem 1.3].
- Proposition 14.39.10: proved here, given [Abh56, Theorem 1].
- Theorem 14.39.11: proved here, given Lemma 14.20.1, Theorem 14.38.5 and [Mat, Theorems 7.5 and 23.7 (i)].
- Remark 14.39.12: a description of what is missing.
- Examples 14.39.13 and 14.39.14: computed here. Example 14.39.14 quotes [HLOST, Example 7.4] for $\theta \notin S$.
- The status of row $\mathrm{D}^{\mathrm{spl}}_4$, of Corollary 14.10.20 and of row G does not change. An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Punctual blow-ups and the comparison with quadratic sequences are elementary. We know no source that states Lemmas 14.39.1 and 14.39.2 or Theorem 14.39.6 in this form. The toric step of Proposition 14.39.8 is the standard construction of a regular cone around an irrational vector. The facts about quadratic sequences in dimension at least $3$ are from [HLOST], which we read in the arXiv version. We did not read [Sha73] and [Gra04] directly. We cite them only as [HLOST] quotes them.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 7.5 (faithful flatness and contraction of extended ideals), Theorem 13.5 (the height theorem), Theorem 19.3 (localizations of regular local rings) and Theorem 23.7 (i) (descent of regularity), in Proposition 14.39.3, Proposition 14.39.8 and Theorem 14.39.11.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956), 321-348. Used: Theorem 1, the inequality between the rational rank, the residue transcendence degree and the dimension, in Propositions 14.39.8 and 14.39.10. Proposition 4 and Lemma 12 are cited only as [HLOST] quotes them.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, AMS (2011). Used: Theorem 11.1.9, regular refinements of fans, in Proposition 14.39.8.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used: Theorem 1.1 (an Abhyankar place with a separable residue field extension is uniformizable at a smooth point of dimension the rational rank, with the elements of a given finite set monomial in a regular system of parameters), in the setting, and in the proof of Theorem 14.39.9.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), no. 4, 859 to 891, doi 10.1307/mmj/20205888, arXiv:2003.06374. Cited after the proof of Theorem 14.39.9: Theorems 1.1 and 1.3 give local uniformization of Abhyankar valuations over every ground field, with a regular system of parameters whose values form a basis of the value group in rank one. Theorem 12.55.2 uses them.
- [HLOST] W. Heinzer, K. A. Loper, B. Olberding, H. Schoutens and M. Toeniskoetter, Ideal theory of infinite directed unions of local quadratic transforms, J. Algebra 474 (2017), 213-239, arXiv 1505.06445. Used: Example 7.4 (the element $z/(xy)$ is not in the union of the quadratic sequence), in Corollary 14.39.7, part 4, and Example 14.39.14; the Introduction, for the observation of Lipman after Proposition 14.39.3 and for the results of Abhyankar, Shannon and Granja after Corollary 14.39.7. It is not in the map of the project.
- [Sha73] D. Shannon, Monoidal transforms of regular local rings, Amer. J. Math. 95 (1973), 294-320. Cited through [HLOST]: Example 4.17 is the source of [HLOST, Example 7.4]. It is not in the map of the project.
- [Gra04] A. Granja, Valuations determined by quadratic transforms of a regular ring, J. Algebra 280 (2004), 699-718. Cited through [HLOST]: Theorem 13. It is not in the map of the project.
