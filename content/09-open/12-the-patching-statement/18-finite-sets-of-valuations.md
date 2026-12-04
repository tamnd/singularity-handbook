---
title: Finite sets of valuations
nodes: [SG000000BQ, SG000000C6, SG000000C9, SG000000CG]
sources: [KK05, Kuh10, Abh56, Har, Mat, Stacks, ZS2, Liu, BH, Ful93, KKMS, Cut20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Finite sets of valuations

The kernel K2 asks for the condition (A$^{\rm w}$) for all the valuations of the set $N$ of $\mathrm{Fund}_4$ (Conjecture 12.1.10). The set $N$ is infinite. This section studies the finite form $\mathrm{Fund}_4(N_0)$ for a finite set $N_0$ of valuations (item 5 of the list at the start of Section 12.7). The finite form is the open core of K2 that we can attack with the methods of valuation theory. Proposition 12.7.18 proves it when all the members of $N_0$ are divisorial, and Remark 3.67.17, part 3(b), proves it for one valuation with local uniformization. Section 3.67, open item 6, asks for the other cases.

The section has six parts. First, we show that $\mathrm{Fund}_4(N_0)$ is a problem of simultaneous local uniformization of $N_0$ over one model, the normalized join of the pair (Proposition 12.18.2 and Theorem 12.18.5). Then the mixed case of two valuations is the whole case (Corollary 12.18.6). Second, we prove that coarsenings and divisorial valuations can be added to a set for free (Propositions 12.18.8 and 12.18.9), and we show where the argument for one valuation stops (Lemmas 12.18.10 and 12.18.11 and Example 12.18.12). We introduce a relative form $\mathrm{LU}^{\rm reg}$ of local uniformization, and we show that it gives the finite form for all finite sets (Theorem 12.18.15). Third, we read the chain criterion for two valuations (Proposition 12.18.18), and we prove relative strong factorization when it is a direct factorization (Proposition 12.18.19). Fourth, we prove the finite form for finitely many valuations of rank 1 and rational rank 4, with no condition on the value groups (Theorem 12.18.27). The proof has a toric step, an étale step and a descent step. Fifth, we state the open core as it was before the sixth part (Problems 12.18.30 and 12.18.31 and Conjecture 12.18.32, and Problem 12.18.33). Sixth, we prove $\mathrm{LU}^{\rm reg}$, in a stronger form $\mathrm{LU}^{\rm iso}$, for each Abhyankar valuation of rank 1 (Theorems 12.18.41 and 12.18.43). The proof uses one blowup of a monomial ideal supported on the closure of the center, and one normalization. With Theorem 12.18.15 this gives $\mathrm{Sim}(N_0)$ when $N_0$ consists of one valuation with local uniformization, finitely many Abhyankar valuations of rank 1 and coarsenings (Theorem 12.18.45). This solves Problem 12.18.33 (Theorem 12.18.46). We end with a worked example and the open core after these results (Problems 12.18.49 and 12.18.50).

### Conventions

In this section $k$ is an algebraically closed field of any characteristic, and $K/k$ is a function field of transcendence degree 4. A *model* of $K/k$ is as in Definition 12.2.1, and a valuation of $K/k$ is a valuation of $K$ that is trivial on $k$. We write $\mathcal{O}_\nu$, $\mathfrak{m}_\nu$ and $\kappa(\nu)$ for the ring, the maximal ideal and the residue field of $\nu$, and $c_X(\nu)$ for the center of $\nu$ on a model $X$ (Definition 12.2.2). A valuation has at most one center on a model (Proposition 12.2.5), it has a center on each proper model, and a birational morphism maps centers to centers (Proposition 12.2.8). For an affine model $A$ and a valuation $\nu$ with $A \subseteq \mathcal{O}_\nu$ we write $P_\nu = \mathfrak{m}_\nu \cap A$. This is the center of $\nu$ on $\operatorname{Spec} A$, and $A_{P_\nu} \subseteq \mathcal{O}_\nu$ (Lemma 12.2.3).

For normal projective models $V_0$ and $V_1$ we write $N(V_0, V_1)$ for the set of the valuations of $K/k$ whose center on $V_0$ or on $V_1$ is a regular point. This is the largest set $N$ of Definition 12.6.1. For a finite set $N_0 \subseteq N(V_0, V_1)$, $\mathrm{Fund}_4(N_0)$ for the pair $(V_0, V_1)$ is the statement of item 5 of the list at the start of Section 12.7.

The normalization of a model is finite over it [Har, Chapter I, Theorem 3.9A]. So the normalization of a projective model is a normal projective model. A morphism $f \colon W \to M$ from a projective $k$-scheme $W$ to a separated $k$-scheme $M$ of finite type is projective: it is the closed immersion of the graph $W \to W \times_k M$, followed by the projection $W \times_k M \to M$, and $W \times_k M$ is closed in $\mathbb{P}^r_M$. We use this fact without comment.

Most of the proofs never use that $k$ is algebraically closed or that the transcendence degree is 4. We say so in the remarks. Lemma 12.18.3 and Lemma 12.18.25 use that $k$ is infinite, and Lemmas 12.18.24 and 12.18.26 use that $\kappa(\nu) = k$ for the valuations there. Lemmas 12.18.37 to 12.18.39 and Theorems 12.18.41 and 12.18.43 use that $k$ is perfect and infinite. They hold in each characteristic.

### Three forms of the finite problem

**Definition 12.18.1 (simultaneous local uniformization).** Let $N_0$ be a finite set of valuations of $K/k$.

1. The *normalized join* of normal projective models $X_1, \dots, X_m$ is the normalization of the closure of the image of $\operatorname{Spec} K$ in $X_1 \times_k \dots \times_k X_m$. It is a normal projective model, and it has birational morphisms to each $X_i$ (Definition 12.2.18 and Proposition 12.2.19, applied $m - 1$ times).
2. Let $M$ be a normal projective model. $\mathrm{Sim}(N_0; M)$ is the statement: there is a projective birational morphism $f \colon W \to M$, with $W$ a normal projective model, such that $c_W(\nu)$ is a regular point for each $\nu \in N_0$.
3. $\mathrm{Sim}(N_0)$ is the statement: $\mathrm{Sim}(N_0; M)$ holds for each normal projective model $M$.
4. $\mathrm{SimLU}(N_0)$ is the statement: for each finite set $S \subseteq \bigcap_{\nu \in N_0} \mathcal{O}_\nu$ there is an affine model $A$ of $K/k$ with $S \subseteq A \subseteq \bigcap_{\nu \in N_0} \mathcal{O}_\nu$ such that $A_{P_\nu}$ is regular for each $\nu \in N_0$.

For $N_0 = \{\nu\}$, $\mathrm{SimLU}(\{\nu\})$ is the affine form of local uniformization (Definition 12.1.3, part 2). By Lemma 12.1.4, part 3, it is equivalent to the plain form.

Lean: none. In Lean, $\mathrm{Fund}_4(N_0)$ is `Singularity.T8FundamentalRoute.FundamentalOn`, for complete normal Zariski models, and the affine form for one valuation is `Singularity.HasLocalUniformization`.

Status: definition.

**Proposition 12.18.2 (the finite problem sees only the join).** Let $V_0$ and $V_1$ be normal projective models, let $M$ be their normalized join, and let $N_0 \subseteq N(V_0, V_1)$ be finite. Then $\mathrm{Fund}_4(N_0)$ holds for $(V_0, V_1)$ if and only if $\mathrm{Sim}(N_0; M)$ holds.

Lean: none. The normalized join of two projective Zariski models is projective by `Singularity.T8ProjectiveModels.isProjectiveNormal_normalization_join`.

Status: proved here.

*Proof.* If $W \to M$ is as in $\mathrm{Sim}(N_0; M)$, then the composites $W \to M \to V_i$ are birational morphisms, so $W$ satisfies $\mathrm{Fund}_4(N_0)$. Conversely, let $W$ be a normal projective model with birational morphisms $g_i \colon W \to V_i$, such that each $\nu \in N_0$ has a regular center on $W$. The morphism $(g_0, g_1) \colon W \to V_0 \times_k V_1$ maps the generic point of $W$ to the image $\xi$ of $\operatorname{Spec} K$. Let $J$ be the closure of $\xi$ with the reduced structure. The preimage of $J$ is closed and contains the generic point of $W$, so it is all of $W$. The scheme $W$ is reduced, so $(g_0, g_1)$ factors through $J$. The morphism $W \to J$ is dominant, and $W$ is normal and integral, so it factors through the normalization $M$ of $J$ [Har, Chapter II, Exercise 3.8]. The morphism $W \to M$ is birational, and it is projective. So $\mathrm{Sim}(N_0; M)$ holds. $\square$

So $\mathrm{Fund}_4(N_0)$ does not use that the members of $N_0$ are regular on $V_0$ or on $V_1$. It is the problem of simultaneous local uniformization of $N_0$ over the one model $M$.

**Lemma 12.18.3 (a common affine chart).** Let $X$ be a projective scheme over an infinite field $k$, let $U \subseteq X$ be open, and let $x_1, \dots, x_n \in U$ be points, not necessarily closed. Then there is an affine open set $U' \subseteq U$ that contains $x_1, \dots, x_n$.

Lean: none.

Status: proved here. It is also [Liu, Proposition 3.3.36], by homogeneous prime avoidance [BH, Lemma 1.5.10].

*Proof.* Write $X = \operatorname{Proj} R$ with $R = k[T_0, \dots, T_r]/I$, and let $R_+$ be the irrelevant ideal. Let $J \subseteq R$ be a homogeneous ideal with $V_+(J) = X \setminus U$. The point $x_i$ is a homogeneous prime $\mathfrak{p}_i$ with $R_+ \not\subseteq \mathfrak{p}_i$, and $x_i \in U$ means $J \not\subseteq \mathfrak{p}_i$. Choose homogeneous elements $a_i \in J \setminus \mathfrak{p}_i$ and $s_i \in R_+ \setminus \mathfrak{p}_i$. Then $g_i = a_i s_i$ is homogeneous of positive degree, it lies in $J$, and it is not in $\mathfrak{p}_i$, because $\mathfrak{p}_i$ is prime. Let $D$ be a common multiple of the degrees of the $g_i$. Then $g_i^{D / \deg g_i}$ lies in the degree $D$ part $J_D$ and not in $\mathfrak{p}_i$. So each $J_D \cap \mathfrak{p}_i$ is a proper subspace of the finite dimensional $k$-vector space $J_D$. A vector space over an infinite field is not a finite union of proper subspaces. So there is $f \in J_D$ with $f \notin \mathfrak{p}_i$ for each $i$. Then $U' = D_+(f)$ is affine, it contains each $x_i$, and it lies in $U$, because $V_+(J) \subseteq V_+(f)$. $\square$

**Lemma 12.18.4 (adjoining elements).** Let $A$ be an affine model of $K/k$, let $N_0$ be a finite set of valuations with $A \subseteq \mathcal{O}_\nu$ for each $\nu \in N_0$, and let $Z \subseteq \bigcap_{\nu \in N_0} A_{P_\nu}$ be finite. Put $A' = A[Z]$ and $P'_\nu = \mathfrak{m}_\nu \cap A'$. Then $A'$ is an affine model, $A' \subseteq \bigcap_{\nu \in N_0} \mathcal{O}_\nu$, and $A'_{P'_\nu} = A_{P_\nu}$ for each $\nu \in N_0$.

Lean: none.

Status: proved here.

*Proof.* The ring $A'$ is a finitely generated $k$-algebra with $A \subseteq A' \subseteq K$, so it is an affine model. Fix $\nu \in N_0$. Then $A \subseteq A' \subseteq A_{P_\nu} \subseteq \mathcal{O}_\nu$. So $A_{P_\nu} \subseteq A'_{P'_\nu}$, because $A \setminus P_\nu \subseteq A' \setminus P'_\nu$. Conversely, let $s \in A' \setminus P'_\nu$. Then $s \in A_{P_\nu}$ and $s \notin \mathfrak{m}_\nu$. The ring $\mathcal{O}_\nu$ dominates $A_{P_\nu}$, so $\mathfrak{m}_\nu \cap A_{P_\nu} = P_\nu A_{P_\nu}$, and $s$ is a unit of $A_{P_\nu}$. So $A'_{P'_\nu} \subseteq A_{P_\nu}$. $\square$

**Theorem 12.18.5 (three forms of the finite problem).** Let $N_0$ be a finite set of valuations of $K/k$. These statements are equivalent.

1. $\mathrm{SimLU}(N_0)$.
2. $\mathrm{Sim}(N_0)$.
3. Each $\nu \in N_0$ has local uniformization, and $\mathrm{Fund}_4(N'_0)$ holds for each pair $(V_0, V_1)$ of normal projective models and each $N'_0 \subseteq N_0$ with $N'_0 \subseteq N(V_0, V_1)$.

Lean: none.

Status: proved here.

*Proof.* (1 implies 2.) Let $M$ be a normal projective model. By Lemma 12.18.3 there is an affine open set $\operatorname{Spec} C \subseteq M$ that contains $c_M(\nu)$ for each $\nu \in N_0$. Then $C \subseteq \mathcal{O}_{M, c_M(\nu)} \subseteq \mathcal{O}_\nu$ for each $\nu$. Let $S$ be a finite set of generators of the $k$-algebra $C$, and let $A$ be as in $\mathrm{SimLU}(N_0)$ for $S$. Then $C \subseteq A$. Write $A = k[a_1, \dots, a_m]$, and let $\bar Z \subseteq \mathbb{P}^m_k$ be the closure of the image of $\operatorname{Spec} K$ under the point $(1 : a_1 : \dots : a_m)$. Then $\bar Z \cap \{x_0 \ne 0\} = \operatorname{Spec} A$. Let $X'$ be the join of $M$ and $\bar Z$ (Definition 12.2.18), and let $W$ be the normalization of $X'$. The projection $X' \to M$ is projective (Proposition 12.2.19, part 3), so $W \to M$ is projective and birational. Let $\nu \in N_0$. The center $y'$ of $\nu$ on $X'$ maps to $c_M(\nu) \in \operatorname{Spec} C$ and to the center of $\nu$ on $\bar Z$, which lies in $\operatorname{Spec} A$, because $A \subseteq \mathcal{O}_\nu$. So $y'$ lies in the open set $X' \cap (\operatorname{Spec} C \times_k \operatorname{Spec} A)$. By Proposition 12.2.19, part 2, this open set is $\operatorname{Spec}(CA) = \operatorname{Spec} A$. So $\mathcal{O}_{X', y'} = A_{P_\nu}$. This ring is regular, so it is a normal domain. The local rings of $W$ over $y'$ are the localizations of the integral closure of $A_{P_\nu}$, which is $A_{P_\nu}$. So exactly one point of $W$ lies over $y'$, and its local ring is $A_{P_\nu}$. This point is $c_W(\nu)$, and it is regular.

(2 implies 1.) Let $S \subseteq D = \bigcap_{\nu \in N_0} \mathcal{O}_\nu$ be finite. Keep only the members of $N_0$ whose rings are minimal for inclusion, and keep one member for each such ring. This does not change $D$. Then $D$ is a semilocal ring whose localizations at its maximal ideals are the rings $\mathcal{O}_\nu$ [Mat, Theorem 12.2]. So the fraction field of $D$ is $K$. Choose generators $t_1, \dots, t_r$ of the field $K$ over $k$, and write $t_i = a_i / b_i$ with $a_i, b_i \in D$. Then $B = k[S, a_1, b_1, \dots, a_r, b_r] \subseteq D$ is an affine model. Let $M$ be the normalization of the closure of $\operatorname{Spec} B$ in a projective space, as in the first part. The preimage of $\operatorname{Spec} B$ in $M$ is $\operatorname{Spec} B'$, where $B'$ is the integral closure of $B$. Valuation rings are integrally closed, so $B' \subseteq D$, and each $\nu \in N_0$ has its center in $\operatorname{Spec} B'$ (Lemma 12.2.3). Let $f \colon W \to M$ be as in $\mathrm{Sim}(N_0; M)$. The centers $c_W(\nu)$ lie in $f^{-1}(\operatorname{Spec} B')$. By Lemma 12.18.3 there is an affine open set $\operatorname{Spec} A \subseteq f^{-1}(\operatorname{Spec} B')$ that contains them. The morphism $\operatorname{Spec} A \to \operatorname{Spec} B'$ is birational, so $B' \subseteq A$ inside $K$. The centers lie in $\operatorname{Spec} A$, so $A \subseteq \mathcal{O}_\nu$, and $A_{P_\nu} = \mathcal{O}_{W, c_W(\nu)}$ is regular. So $S \subseteq B \subseteq A \subseteq D$, as required.

(2 implies 3.) $\mathrm{Sim}(N_0)$ gives $\mathrm{Sim}(\{\nu\})$ for each $\nu \in N_0$, with the same $W$. The proof of (2 implies 1) for $\{\nu\}$ gives $\mathrm{SimLU}(\{\nu\})$, which is the affine form of local uniformization. By Lemma 12.1.4, part 3, $\nu$ has local uniformization. For $\mathrm{Fund}_4(N'_0)$, apply $\mathrm{Sim}(N_0)$ to the normalized join $M$ of $V_0$ and $V_1$. The model $W$ makes each member of $N'_0$ regular, and Proposition 12.18.2 gives $\mathrm{Fund}_4(N'_0)$.

(3 implies 2.) We use induction on the number of elements of $N_0$. Statement 3 for $N_0$ gives statement 3 for each subset. For $N_0 = \{\nu\}$, the affine form of local uniformization is $\mathrm{SimLU}(\{\nu\})$, and (1 implies 2) gives $\mathrm{Sim}(\{\nu\})$. Let $N_0 = N''_0 \cup \{\nu\}$ with $\nu \notin N''_0$, and let $M$ be given. By induction there is $W' \to M$ such that each member of $N''_0$ has a regular center on $W'$. By the case of one valuation there is $W'' \to M$ such that $\nu$ has a regular center on $W''$. Then $N_0 \subseteq N(W', W'')$, and $\mathrm{Fund}_4(N_0)$ for the pair $(W', W'')$ gives a normal projective model $W$ with a birational morphism $W \to W'$. The composite $W \to W' \to M$ is projective and birational. $\square$

For two valuations we can say more.

**Corollary 12.18.6 (the mixed case is the whole case).** Let $\nu_1$ and $\nu_2$ be valuations of $K/k$ with local uniformization. Then $\mathrm{Sim}(\{\nu_1, \nu_2\})$ holds if and only if $\mathrm{Fund}_4(\{\nu_1, \nu_2\})$ holds for each pair $(V_0, V_1)$ of normal projective models such that $c_{V_0}(\nu_1)$ and $c_{V_1}(\nu_2)$ are regular and $c_{V_1}(\nu_1)$ and $c_{V_0}(\nu_2)$ are singular.

Lean: none.

Status: proved here.

*Proof.* "Only if" is Theorem 12.18.5. For "if", let $M$ be given. By Theorem 12.18.5 for one valuation there are $W' \to M$ and $W'' \to M$ such that $c_{W'}(\nu_1)$ and $c_{W''}(\nu_2)$ are regular. If $c_{W''}(\nu_1)$ is regular, take $W = W''$. If $c_{W'}(\nu_2)$ is regular, take $W = W'$. Otherwise $(W', W'')$ is a mixed pair, and $\mathrm{Fund}_4(\{\nu_1, \nu_2\})$ gives $W$ over $W'$, hence over $M$. $\square$

### What is known, and two rules of absorption

Volume 5, Theorem 2.2.1, gives local uniformization for each Abhyankar valuation [KK05]. For finite sets of Abhyankar valuations, an unpublished preprint of Knaf and Kuhlmann [KK03, Theorem 1.4] states a simultaneous form. It is not in the published paper [KK05], which has Sections 1 to 5 only. We cite it with a caveat.

**Corollary 12.18.7 (Abhyankar valuations with isomorphic value groups, after [KK03]).** Let $N_0$ be a finite set of Abhyankar valuations of $K/k$ whose value groups are pairwise isomorphic as ordered groups. Assume [KK03, Theorem 1.4]. Then $\mathrm{SimLU}(N_0)$ and $\mathrm{Sim}(N_0)$ hold. So $\mathrm{Fund}_4(N'_0)$ holds for each pair $(V_0, V_1)$ and each $N'_0 \subseteq N_0 \cap N(V_0, V_1)$.

Lean: none.

Status: the deduction is proved here. The input [KK03, Theorem 1.4] is a theorem of the unpublished preprint arXiv:math/0304159v1 of Knaf and Kuhlmann. It is not a published theorem. Its proof in the preprint has an unjustified step in Lemma 6.2: for dependent valuations, the compatibility condition of the approximation theorem is not justified. The value part of that step can be repaired. The residue part, for residue transcendence degree $\tau > 0$, has not been checked. So this corollary is conditional.

*Proof.* Apply [KK03, Theorem 1.4] to the function field $K/k$ with $R = k$ and the places of the members of $N_0$. We check its hypotheses. The common restriction to $k$ is trivial, and a trivially valued field is defectless. Each residue field is separable over $k$, because $k$ is perfect. The isomorphisms of the value groups exist by assumption, and the condition that they are the identity on the value group of $k$ is empty, because this group is $0$. Each value group is torsion free over the value group $0$ of $k$. The ring $R = k$ is a regular local ring of dimension 0. For a finite set $Z \subseteq \bigcap_{\nu \in N_0} \mathcal{O}_\nu$ the theorem gives an affine model $A$ such that each $\nu \in N_0$ has a regular center $P_\nu$ on $\operatorname{Spec} A$, with $Z \subseteq A_{P_\nu}$ for each $\nu$. It does not say that $Z \subseteq A$. Lemma 12.18.4 gives $A' = A[Z]$ with $Z \subseteq A' \subseteq \bigcap_\nu \mathcal{O}_\nu$ and $A'_{P'_\nu} = A_{P_\nu}$ regular. This is $\mathrm{SimLU}(N_0)$. Theorem 12.18.5 gives the rest. $\square$

All divisorial valuations have the value group $\mathbb{Z}$, so Corollary 12.18.7 contains Proposition 12.7.18 in dimension 4, but Proposition 12.7.18 has a proof that does not use the preprint. Two valuations of rank 1 and rational rank $r \ge 2$ satisfy the hypothesis exactly when their value groups, as subgroups of $\mathbb{R}$, differ by a positive real factor, because an isomorphism of ordered subgroups of $\mathbb{R}$ is a multiplication by a positive real number. So $\mathbb{Z} + \mathbb{Z}\sqrt2 + \mathbb{Z}\sqrt3 + \mathbb{Z}\sqrt5$ and $\mathbb{Z} + \mathbb{Z}\sqrt6 + \mathbb{Z}\sqrt7 + \mathbb{Z}\sqrt{11}$ are not covered. Theorem 12.18.27 below covers them, with a proof that does not use the preprint.

**Proposition 12.18.8 (coarsenings are free).** Let $\nu$ and $\omega$ be valuations of $K/k$ with $\mathcal{O}_\nu \subseteq \mathcal{O}_\omega$. Let $X$ be a model on which $\nu$ has a center $x$, and let $\mathfrak{q} = \mathfrak{m}_\omega \cap \mathcal{O}_{X,x}$. Then the center of $\omega$ on $X$ is the generization $y$ of $x$ that corresponds to $\mathfrak{q}$, and $\mathcal{O}_{X,y} = (\mathcal{O}_{X,x})_{\mathfrak{q}}$. If $x$ is regular, then $y$ is regular. So, if $\nu \in N_0$, then $\mathrm{Sim}(N_0 \cup \{\omega\}) \iff \mathrm{Sim}(N_0)$ and $\mathrm{SimLU}(N_0 \cup \{\omega\}) \iff \mathrm{SimLU}(N_0)$.

Lean: none.

Status: proved here.

*Proof.* We have $\mathfrak{m}_\omega \subseteq \mathfrak{m}_\nu$: if $a \in \mathfrak{m}_\omega$ is nonzero, then $a^{-1} \notin \mathcal{O}_\omega$, so $a^{-1} \notin \mathcal{O}_\nu$, so $a \in \mathfrak{m}_\nu$. So $\mathfrak{q} \subseteq \mathfrak{m}_\nu \cap \mathcal{O}_{X,x}$, which is the maximal ideal of $\mathcal{O}_{X,x}$. So $\mathfrak{q}$ is a prime of $\mathcal{O}_{X,x}$, and it corresponds to a generization $y$ of $x$ with $\mathcal{O}_{X,y} = (\mathcal{O}_{X,x})_{\mathfrak{q}}$. The elements of $\mathcal{O}_{X,x} \setminus \mathfrak{q}$ lie in $\mathcal{O}_\omega \setminus \mathfrak{m}_\omega$, so they are units of $\mathcal{O}_\omega$. So $\mathcal{O}_{X,y} \subseteq \mathcal{O}_\omega$, and $\mathfrak{m}_\omega \cap \mathcal{O}_{X,y} = \mathfrak{q}\, \mathcal{O}_{X,y}$. So $\mathcal{O}_\omega$ dominates $\mathcal{O}_{X,y}$, and $y$ is the center of $\omega$ (Proposition 12.2.5). A localization of a regular local ring is regular [Mat, Theorem 19.3]. This gives the claim for $\mathrm{Sim}$. For $\mathrm{SimLU}$, note that $\bigcap_{N_0 \cup \{\omega\}} \mathcal{O} = \bigcap_{N_0} \mathcal{O}$. If $A$ works for $N_0$, then $A \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_\omega$, and $A_{P_\omega}$ is a localization of $A_{P_\nu}$, because $P_\omega \subseteq P_\nu$. So $A$ works for $N_0 \cup \{\omega\}$. $\square$

**Proposition 12.18.9 (divisorial valuations are free).** Let $d$ be a divisorial valuation of $K/k$, and let $N_0$ be a finite set of valuations. Then $\mathrm{Sim}(N_0)$ implies $\mathrm{Sim}(N_0 \cup \{d\})$. In particular $\mathrm{Sim}(\{\nu, d\})$ holds for each valuation $\nu$ with local uniformization.

Lean: none. For sets of divisorial valuations, compare `Singularity.T8FundamentalRoute.fundamentalOn_of_divisorial` (Proposition 12.7.18).

Status: proved here.

*Proof.* There is a normal projective model $X_d$ on which the center $x$ of $d$ has codimension 1 [ZS2, Chapter VI, Section 14], as in the proof of Proposition 12.7.18. The ring $\mathcal{O}_{X_d, x}$ is a normal local domain of dimension 1, so it is a discrete valuation ring, and $\mathcal{O}_d$ dominates it. So $\mathcal{O}_{X_d, x} = \mathcal{O}_d$. Let $M$ be a normal projective model, and let $M'$ be the normalized join of $M$ and $X_d$. $\mathrm{Sim}(N_0; M')$ gives $W \to M' \to M$, such that each member of $N_0$ has a regular center on $W$. The center $y$ of $d$ on $W$ maps to $x$. So $\mathcal{O}_d = \mathcal{O}_{X_d, x} \subseteq \mathcal{O}_{W, y} \subseteq \mathcal{O}_d$, and $\mathcal{O}_{W,y} = \mathcal{O}_d$ is regular. The last claim follows, because $\mathrm{Sim}(\{\nu\})$ holds by Theorem 12.18.5 and Lemma 12.1.4, part 3. $\square$

### Where the argument for one valuation stops

Remark 3.67.17, part 3(b), proves $\mathrm{Fund}_4(\{\nu\})$ for one valuation $\nu$ with local uniformization. Can two such modifications be glued? They can if each one is an isomorphism near the center of the other valuation.

**Lemma 12.18.10 (separation).** Let $M$ be a normal projective model, let $\nu_1$ and $\nu_2$ be valuations, and let $f_i \colon W_i \to M$ be projective birational morphisms, with $W_i$ a normal projective model and $c_{W_i}(\nu_i)$ regular. Assume that $f_2$ is an isomorphism over an open neighbourhood $U_1$ of $c_M(\nu_1)$, and $f_1$ is an isomorphism over an open neighbourhood $U_2$ of $c_M(\nu_2)$. Let $W$ be the normalization of the closure of the image of $\operatorname{Spec} K$ in $W_1 \times_M W_2$. Then $W \to M$ is projective and birational, and $c_W(\nu_1)$ and $c_W(\nu_2)$ are regular.

Lean: none.

Status: proved here.

*Proof.* Over $U_1$, the scheme $W_1 \times_M W_2$ is $f_1^{-1}(U_1) \times_{U_1} f_2^{-1}(U_1) \cong f_1^{-1}(U_1)$, which is integral and normal. So over $U_1$ the closure of the image of $\operatorname{Spec} K$ is $f_1^{-1}(U_1)$, and the normalization does not change it. The center of $\nu_1$ on $W$ lies over $c_M(\nu_1) \in U_1$, so under this isomorphism it is the point $c_{W_1}(\nu_1)$, which is regular. The same argument over $U_2$ works for $\nu_2$. The morphism $W_1 \times_M W_2 \to M$ is projective, as a base change followed by a projective morphism, so $W \to M$ is projective. $\square$

**Lemma 12.18.11 (one center specializes the other).** Let $M$ be a model, let $x_1, x_2 \in M$ with $x_2 \in \overline{\{x_1\}}$ and $x_1 \in \mathrm{Sing}\, M$, and let $\nu_1$ have the center $x_1$. Then no proper birational morphism $f \colon W \to M$ with $c_W(\nu_1)$ regular is an isomorphism over a neighbourhood of $x_2$.

Lean: none.

Status: proved here.

*Proof.* Each open set that contains $x_2$ contains its generization $x_1$. If $f$ were an isomorphism over such a set, then $\mathcal{O}_{W, c_W(\nu_1)} \cong \mathcal{O}_{M, x_1}$, and this ring is not regular. $\square$

So when the more general center is singular, Lemma 12.18.10 never applies. The next example shows that the obstruction also appears for two distinct closed points.

**Example 12.18.12 (two closed centers with a common coarsening).** Let $X = \operatorname{Spec} k[x, y, z, w, t]/(xy - zw)$. We check four facts.

1. $X$ is a normal 4-fold, and its singular locus is the line $C = \{x = y = z = w = 0\}$. Indeed $X$ is a hypersurface, and it is singular exactly where the partial derivatives $y$, $x$, $-w$, $-z$ vanish. This holds in each characteristic. A hypersurface is Cohen-Macaulay, and the singular locus has codimension 3, so $X$ is normal by the criterion of Serre.
2. Let $Q = \operatorname{Spec} k[x, y, z, w]/(xy - zw)$, so $X = Q \times_k \mathbb{A}^1_t$. The blowup of $Q$ at its vertex is the total space of a line bundle over the smooth quadric surface $\mathbb{P}^1 \times \mathbb{P}^1$, so it is regular. Blowups commute with the flat base change $\mathbb{A}^1_t \to \operatorname{Spec} k$, so $Y = \operatorname{Bl}_C X$ is $\operatorname{Bl}_0 Q \times_k \mathbb{A}^1_t$, and it is regular. Its exceptional divisor is $E \cong \mathbb{P}^1 \times \mathbb{P}^1 \times \mathbb{A}^1_t$, and it maps onto $C$. Let $\omega = \mathrm{ord}_E$. It is a divisorial valuation, and its center on $X$ is the generic point $\eta_C$ of $C$.
3. For $i = 1, 2$, choose a closed point $e_i \in E$ over $t = i - 1$, and a valuation $\bar u_i$ of the function field $k(E)$ with the center $e_i$ on $E$. Let $\nu_i$ be the composite valuation with $\mathcal{O}_{\nu_i} = \{g \in \mathcal{O}_\omega : \bar g \in \mathcal{O}_{\bar u_i}\}$, where $\bar g$ is the residue of $g$ in $\kappa(\omega) = k(E)$. The center of $\nu_i$ on $Y$ is $e_i$. Indeed $\mathcal{O}_{Y, e_i} \subseteq \mathcal{O}_{Y, \eta_E} = \mathcal{O}_\omega$. For $g \in \mathcal{O}_{Y, e_i}$, the residue $\bar g$ lies in $\mathcal{O}_{E, e_i} \subseteq \mathcal{O}_{\bar u_i}$, so $g \in \mathcal{O}_{\nu_i}$. If $g$ lies in the maximal ideal of $\mathcal{O}_{Y, e_i}$, then either $g$ lies in the ideal of $E$, so $g \in \mathfrak{m}_\omega \subseteq \mathfrak{m}_{\nu_i}$, or $\bar g$ lies in the maximal ideal of $\mathcal{O}_{E, e_i}$, so $\bar g \in \mathfrak{m}_{\bar u_i}$ and $g \in \mathfrak{m}_{\nu_i}$. So $\mathcal{O}_{\nu_i}$ dominates $\mathcal{O}_{Y, e_i}$. So $c_X(\nu_1) = (0, 0, 0, 0, 0)$ and $c_X(\nu_2) = (0, 0, 0, 0, 1)$. These are distinct closed points of $C$, and neither specializes the other.
4. Let $\bar X$ be the normalization of the closure of $X$ in $\mathbb{P}^5_k$. It is a normal projective model, and $X$ is open in it, because $X$ is normal. Lemma 12.18.10 never applies on $\bar X$. Let $f_1 \colon W_1 \to \bar X$ be proper and birational with $c_{W_1}(\nu_1)$ regular. Since $\mathcal{O}_{\nu_1} \subseteq \mathcal{O}_\omega$, Proposition 12.18.8 shows that $c_{W_1}(\omega)$ is regular. If $f_1$ were an isomorphism over a neighbourhood of $c_X(\nu_2)$, this neighbourhood would contain $\eta_C$, and $c_{W_1}(\omega)$ would have the singular local ring $\mathcal{O}_{X, \eta_C}$. The same holds with the roles of $\nu_1$ and $\nu_2$ exchanged.
5. Still $\mathrm{Sim}(\{\nu_1, \nu_2\}; \bar X)$ holds. Let $W$ be the normalization of the blowup of $\bar X$ along the closure of $C$. Over $X$ it is $Y$, which is regular, hence normal. The centers of $\nu_1$ and $\nu_2$ lie over $X$. So $W \to \bar X$ is projective and birational, and both centers on $W$ are regular. So the example breaks the method of Lemma 12.18.10, not the statement.

Lean: none.

Status: proved here.

If the $\bar u_i$ are divisorial, the $\nu_i$ have the value group $\mathbb{Z}^2$ with the lexicographic order. If the $\bar u_i$ have rank 1 and value groups that are not homothetic, the value groups of the $\nu_i$ are not isomorphic.

### The relative form of local uniformization

**Definition 12.18.13 ($\mathrm{LU}^{\rm reg}$).** A valuation $\nu$ of $K/k$ has $\mathrm{LU}^{\rm reg}$ if for each normal projective model $M$ there is a projective birational morphism $f \colon W \to M$, with $W$ a normal projective model, such that $c_W(\nu)$ is regular and $f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$.

Lean: none.

Status: definition.

**Proposition 12.18.14 (divisorial valuations have $\mathrm{LU}^{\rm reg}$).** Let $d$ be a divisorial valuation of $K/k$ and $M$ a normal projective model. Then $d$ has $\mathrm{LU}^{\rm reg}$. If $c_M(d)$ is a singular point of $M$, then more is true: there is a projective birational morphism $f \colon W \to M$, with $W$ a normal projective model, such that $\mathcal{O}_{W, c_W(d)} = \mathcal{O}_d$ and $f$ is an isomorphism over $\mathrm{Reg}\, M$.

Lean: none.

Status: proved here.

*Proof.* If $c_M(d)$ is regular, then $W = M$ and the identity $f$ satisfy Definition 12.18.13. So assume that $c_M(d)$ is singular. Normalize $d$ so that its value group is $\mathbb{Z}$. As in the proof of Proposition 12.18.9, $\mathcal{O}_d$ is a local ring of an affine model, so $\mathcal{O}_d = B_{\mathfrak{p}}$ for an affine model $B = k[g_1, \dots, g_m]$ with $g_1, \dots, g_m \in \mathcal{O}_d$ and $\mathfrak{p} = \mathfrak{m}_d \cap B$.

Put $X_0 = M$. Given $X_i$, let $x_i = c_{X_i}(d)$, $R_i = \mathcal{O}_{X_i, x_i}$, and let $Z_i$ be the closure of $x_i$ with the reduced structure. Put $X_{i+1} = \operatorname{Bl}_{Z_i} X_i$. Each $X_i$ is an integral projective scheme over $k$, and $X_{i+1} \to X_i$ is projective and birational. The center $x_{i+1}$ maps to $x_i$, so $R_i \subseteq R_{i+1} \subseteq \mathcal{O}_d$.

For $g \in \mathcal{O}_d$ and $i \ge 0$, let $n_i(g)$ be the least value $d(b)$ over all ways to write $g = a/b$ with $a, b \in R_i$ and $b \ne 0$. Then $n_{i+1}(g) \le n_i(g)$, because $R_i \subseteq R_{i+1}$. If $n_i(g) = 0$, then $g = a/b$ with $b \notin \mathfrak{m}_d$. The ring $\mathcal{O}_d$ dominates $R_i$, so $b$ is a unit of $R_i$, and $g \in R_i$. Assume $n_i(g) > 0$, and write $g = a/b$ with $d(b) = n_i(g)$. Then $b$ and $a$ lie in $\mathfrak{m}_d \cap R_i$, the maximal ideal of $R_i$. The ideal of $Z_i$ in $R_i$ is this maximal ideal, so after the blowup it becomes principal: its extension to $R_{i+1}$ is $h R_{i+1}$ for some $h$ in the maximal ideal of $R_i$. Then $d(h) \ge 1$. Write $a = h a'$ and $b = h b'$ with $a', b' \in R_{i+1}$. Then $g = a'/b'$ and $d(b') = d(b) - d(h) < d(b)$. So $n_{i+1}(g) < n_i(g)$. The values $n_i(g)$ are nonnegative integers. So there is $N$ with $g_1, \dots, g_m \in R_N$. Then $B \subseteq R_N \subseteq \mathcal{O}_d$. An element of $B \setminus \mathfrak{p}$ lies in $R_N$ and not in $\mathfrak{m}_d$, so it is a unit of $R_N$. So $\mathcal{O}_d = B_{\mathfrak{p}} \subseteq R_N$, and $R_N = \mathcal{O}_d$.

We show by induction that $X_i \to M$ is an isomorphism over $\mathrm{Reg}\, M$. The set $\mathrm{Sing}\, M$ is closed (Theorem 12.3.6). The center $x_i$ maps to $c_M(d) \in \mathrm{Sing}\, M$, so $Z_i$ maps into $\overline{\{c_M(d)\}} \subseteq \mathrm{Sing}\, M$. By induction, the preimage of $\mathrm{Reg}\, M$ in $X_i$ is isomorphic to $\mathrm{Reg}\, M$, and it does not meet $Z_i$. So the blowup is an isomorphism there.

Let $W$ be the normalization of $X_N$. Over $\mathrm{Reg}\, M$ the scheme $X_N$ is regular, hence normal, so the normalization changes nothing there. So $f \colon W \to M$ is projective, birational, and an isomorphism over $\mathrm{Reg}\, M$. The center of $d$ on $W$ maps to $x_N$, so $\mathcal{O}_d = R_N \subseteq \mathcal{O}_{W, c_W(d)} \subseteq \mathcal{O}_d$. So $\mathcal{O}_{W, c_W(d)} = \mathcal{O}_d$, a discrete valuation ring, which is regular. In particular $f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$, and $d$ has $\mathrm{LU}^{\rm reg}$. $\square$

The proof does not use the lemma of Zariski on the blowups of the center of a divisorial valuation [ZS2, Chapter VI, Section 14]. It shows directly that the local ring of the center grows until it is $\mathcal{O}_d$. If $c_M(d)$ is regular, the same blowups still give $\mathcal{O}_{W, c_W(d)} = \mathcal{O}_d$, but they need not be isomorphisms over $\mathrm{Reg}\, M$: the blowup of a regular point is an example.

Corollary 12.18.44 gives a second proof by one blowup and one normalization, in the $\mathrm{LU}^{\rm iso}$ form. The blowups above are also isomorphisms over $M \setminus Z_M(d)$: each $Z_i$ maps into $Z_M(d)$, and $M \setminus Z_M(d)$ is normal.

**Theorem 12.18.15 (one valuation with LU and the others with $\mathrm{LU}^{\rm reg}$).** Let $N_0 = \{\nu_1, \dots, \nu_n\}$, where $\nu_1$ has local uniformization and $\nu_2, \dots, \nu_n$ have $\mathrm{LU}^{\rm reg}$. Then $\mathrm{Sim}(N_0)$ holds. So $\mathrm{Fund}_4(N'_0)$ holds for each pair $(V_0, V_1)$ and each $N'_0 \subseteq N_0 \cap N(V_0, V_1)$.

Lean: none.

Status: proved here.

*Proof.* Let $M$ be given. By Theorem 12.18.5 for $\{\nu_1\}$ there is $W_1 \to M$ with $c_{W_1}(\nu_1)$ regular. For $j = 2, \dots, n$, let $f_j \colon W_j \to W_{j-1}$ be given by $\mathrm{LU}^{\rm reg}(\nu_j)$ on $W_{j-1}$. We show by induction on $j$ that $c_{W_j}(\nu_i)$ is regular for each $i \le j$. For $i = j$ this holds by the choice of $f_j$. For $i < j$, the point $c_{W_j}(\nu_i)$ maps to $c_{W_{j-1}}(\nu_i)$, which is regular by induction. So $c_{W_j}(\nu_i) \in f_j^{-1}(\mathrm{Reg}\, W_{j-1}) \subseteq \mathrm{Reg}\, W_j$. The composite $W_n \to M$ is projective and birational. Proposition 12.18.2 gives the last claim. $\square$

With Proposition 12.18.14 this gives Proposition 12.18.9 again. It also shows where the difficulty is: in the relative statement $\mathrm{LU}^{\rm reg}$ for one valuation. For a normal projective model $M$ we write $N_M$ for the set of the valuations of $K/k$ with a regular center on $M$.

**Proposition 12.18.16 ($\mathrm{Fund}_4$ gives $\mathrm{LU}^{\rm reg}$).** Let $M$ be a normal projective model and $\nu$ a valuation of $K/k$.

1. Let $M_1$ be a normal projective model with $c_{M_1}(\nu)$ regular. If the conclusion of $\mathrm{Fund}_4$ holds for $(M, M_1, N(M, M_1))$, then $\mathrm{LU}^{\rm reg}(\nu)$ holds over $M$.
2. $\mathrm{LU}^{\rm reg}(\nu)$ holds over $M$ if and only if there is a normal projective model $M_1$ with $c_{M_1}(\nu)$ regular such that the conclusion of $\mathrm{Fund}_4$ holds for $(M, M_1, N_M \cup \{\nu\})$.

Lean: none.

Status: proved here.

*Proof.* Part 1 and the "if" part of part 2. Let $W$ dominate $M$ and $M_1$, with $f \colon W \to M$, such that each member of $N_M \cup \{\nu\}$ has a regular center on $W$. Then $c_W(\nu)$ is regular. Let $y \in W$ with $f(y) \in \mathrm{Reg}\, M$. A valuation ring of $K$ dominates $\mathcal{O}_{W,y}$ (Volume 3, Theorem 1.3.2). It contains $k$, so $y = c_W(\omega)$ for a valuation $\omega$ of $K/k$. Then $c_M(\omega) = f(y)$ is regular, so $\omega \in N_M$, and $y = c_W(\omega)$ is regular. So $f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$. The morphism $f$ is projective and birational.

"Only if" in part 2. Let $f \colon W \to M$ be as in $\mathrm{LU}^{\rm reg}(\nu)$, and take $M_1 = W$. Then $W$ dominates $M$ and $M_1$, $c_W(\nu)$ is regular, and each $\omega \in N_M$ has $c_W(\omega) \in f^{-1}(\mathrm{Reg}\, M) \subseteq \mathrm{Reg}\, W$. $\square$

So, if all valuations have local uniformization, we have the chain: $\mathrm{Fund}_4$ for all pairs gives $\mathrm{LU}^{\rm reg}$ for all valuations, which gives $\mathrm{Sim}(N_0)$ for all finite sets $N_0$, which gives $\mathrm{Fund}_4(N_0)$ for all finite sets and all pairs. By part 2, $\mathrm{LU}^{\rm reg}(\nu)$ is itself a problem of type $\mathrm{Fund}_4$ in the mixed form. One side carries all of $N_M$, and the other side carries $\nu$.

**Remark 12.18.17 (two dead ends).**

1. *No reduction from finite sets to pairs.* If $\nu_1$ has local uniformization, then $\mathrm{Sim}(\{\nu_1, \nu_2\})$ is equivalent to the relative statement: for each normal projective $M$ with $c_M(\nu_1)$ regular there is $W \to M$ with both centers regular. An induction from $n - 1$ to $n$ valuations needs the relative statement with $n - 1$ given regular centers. Pairs give this only if the regularity of one center forces the regularity of the others. By Proposition 12.18.8 this happens when the valuations form a chain under coarsening. We know no other case, and we know no reduction of $\mathrm{Sim}(N_0)$ to $\mathrm{Sim}$ for pairs.
2. *No compactness.* $\mathrm{LU}^{\rm reg}$ for all valuations does not give $\mathrm{Fund}_4$ by compactness. For a pair $(V_0, V_1)$, $\mathrm{LU}^{\rm reg}$ gives for each valuation $\omega$ a model $W_\omega$ over $V_0$ that keeps the preimage of $\mathrm{Reg}\, V_0$ regular and makes $\omega$ regular. The set of the valuations whose center on $V_0$ is singular is closed in the quasi-compact space $\operatorname{ZR}(K/k)$ (Section 12.3), so finitely many models $W_{\omega_1}, \dots, W_{\omega_m}$ cover it. To combine them into one model that keeps all their regular loci is again a problem of type $\mathrm{Fund}_4$ for $m$ models.
3. *The ping-pong with K1.* Let $\nu$ have local uniformization with $c_M(\nu) \in \mathrm{Sing}\, M$, and try to prove $\mathrm{LU}^{\rm reg}(\nu)$ over $M$ with K1. Let $V_1 = \operatorname{Bl}_I M$ make $\nu$ regular [Har, Chapter II, Theorem 7.17]. K1 on $\mathrm{Reg}\, M$ makes $I$ invertible there, and extension of the ideal gives $W_0 \to M$ that is regular over $\mathrm{Reg}\, M$ and maps there to $V_1$. The normalized join of $W_0$ and $V_1$ proves $\mathrm{LU}^{\rm reg}(\nu)$ if $c_{V_1}(\nu)$ is not in the fundamental locus of $V_1 \dashrightarrow W_0$. If it is, the natural repair with K1 near $c_{V_1}(\nu)$ changes $V_1$, and then $W_0 \dashrightarrow V_1$ is no longer a morphism over $\mathrm{Reg}\, M$. This is Steps 2 and 3 of Construction 12.7.11 for the pair $(M, V_1)$ and the set $N_M \cup \{\nu\}$. The termination of such alternating repairs is the need (N4) of Section 3.25, which is open.

### The chain criterion and relative strong factorization

We now read the method of Section 12.7 for two valuations. Let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_4$, and let $V_2$, $V_3$, $\alpha$, $U_2 = \mathrm{Reg}\, V_2$, $\Phi$ and $A = \alpha^{-1}(U_1)$ be as in Construction 12.7.11.

**Proposition 12.18.18 (the chain criterion for two valuations).** Let $N_0 = \{\nu_1, \nu_2\} \subseteq N$ with $c_{V_1}(\nu_1) \in \mathrm{Sing}\, V_1$ and $c_{V_1}(\nu_2) \in U_1$. So $L_0 = \{\ell\}$ and $A_0 = \{a\}$ in Definition 12.7.12, with $\ell = c_{V_2}(\nu_1)$ and $a = c_{V_2}(\nu_2)$.

1. The condition (A$^{\rm w}$)$(N_0)$ fails if and only if $a \notin U_2$ and some irreducible component of $\Phi$ contains both $\ell$ and $a$.
2. Assume $\mathrm{Princ}_4^{\rm w}(k)$. If $a \in U_2$, or if no irreducible component of $\Phi$ contains both $\ell$ and $a$, then $\mathrm{Fund}_4(N_0)$ holds.

Lean: none. The chain criterion is `Singularity.weakPatching_iff_not_hasBadChain`, and Theorem 12.7.13, part 2, is `Singularity.T8FundamentalRoute.fundamentalOn_of_weakPatchingCondition`.

Status: proved here.

*Proof.* Part 1. The center of $\nu_1$ on $V_0$ is regular, because $\nu_1 \in N$ and its center on $V_1$ is singular. So $\ell \in \pi^{-1}(U_0) \subseteq U_2$ (Construction 12.7.11). The fundamental locus $\Phi$ is closed, and it has finitely many irreducible components $\Gamma_1, \dots, \Gamma_n$, each the closure of its generic point. Apply Theorem 12.7.15 with $X = V_2$, the set $A_0$ in place of $A$, $U = U_2$ and $L = L_0$. Its statement 1 is (A$^{\rm w}$)$(N_0)$. So (A$^{\rm w}$)$(N_0)$ fails if and only if there is a bad chain $i_0, \dots, i_m$. This means: $\ell \in \Gamma_{i_0}$, $a \in \Gamma_{i_k} \cap \Gamma_{i_{k+1}}$ for each $k < m$, because $A_0 = \{a\}$, and $a \in \Gamma_{i_m} \setminus U_2$. If $m \ge 1$, the first link gives $a \in \Gamma_{i_0}$, and $a \notin U_2$, so $i_0$ alone is a bad chain of length 0. So a bad chain exists if and only if some $\Gamma_i$ contains $\ell$ and $a$, and $a \notin U_2$.

Part 2. By part 1, (A$^{\rm w}$)$(N_0)$ holds. Theorem 12.7.13, part 2, gives $\mathrm{Fund}_4(N_0)$. $\square$

So for two valuations the chains of length at least 1 never matter. If $\ell$ and $a$ lie on no common component of $\Phi$, then (A$^{\rm w}$)$(N_0)$ holds. If $a \in \overline{\{\ell\}}$ and $\ell \in \Phi$, then the component through $\ell$ contains $a$, and (A$^{\rm w}$)$(N_0)$ fails exactly when $a$ is singular on $V_2$. Remark 12.7.19 is an instance: there $L_0 = \{p_2\}$, $A_0 = \{z\}$, and a curve of $\Phi$ contains both. If both members of $N_0$ have their centers on the same side, then $L_0$ or $A_0$ is empty, and there is no bad chain.

Conjecture 3.24.25 needs relative strong factorization $\mathrm{RSF}(R, S)$ (Definition 3.25.8 and Definition 12.8.16). We prove it in the case where $S$ is an iterated monoidal transform of $R$. This is Exercise 8 of Section 3.25.

**Proposition 12.18.19 ($\mathrm{RSF}$ for iterated monoidal transforms).** Let $R \subseteq S$ be as in Definition 3.25.8. Assume that $R$ is a Nagata ring, for example essentially of finite type over a field. If $S$ is an iterated monoidal transform of $R$ (Definition 3.24.14), then $\mathrm{RSF}(R, S)$ holds, with $Z = Y$, with $\zeta$ the point with the local ring $S$, and with an empty second composite.

Lean: none.

Status: proved here.

*Proof.* Let $R = R_0 \subseteq R_1 \subseteq \dots \subseteq R_n = S$, where $R_{i+1}$ is a local ring of $\operatorname{Bl}_{P_i} \operatorname{Spec} R_i$ that dominates $R_i$, and $R_i / P_i$ is regular. We build $Y_i \to \operatorname{Spec} R$, a composite of blowups along regular centers, and a point $y_i \in Y_i$ with $\mathcal{O}_{Y_i, y_i} = R_i$. Start with $Y_0 = \operatorname{Spec} R$ and its closed point $s$.

We first collect four facts. (i) Each $R_i$ has dimension 3. The dimension inequality [Mat, Theorem 15.5] gives $\dim R_{i+1} \le \dim R_i$, and $\dim R_n = \dim R_0 = 3$. (ii) The residue field of $R_{i+1}$ is algebraic over that of $R_i$. Indeed $R_i$ is regular, hence universally catenary, so the dimension formula holds [Mat, Theorem 15.6], and the transcendence degree is $\dim R_i - \dim R_{i+1} = 0$. (iii) The point $y_i$ is a closed point of $Y_i$. It lies over $s$, because $R_i$ dominates $R$, and its residue field is algebraic over $\kappa(s)$ by (ii). So it is a closed point of the fibre over $s$, which is of finite type over $\kappa(s)$, and this fibre is closed in $Y_i$. (iv) Each closed point $y$ of $Y_i$ lies over $s$, because $Y_i \to \operatorname{Spec} R$ is proper, hence closed. By the dimension formula, and because $\kappa(y)$ is finite over $\kappa(s)$, $\dim \mathcal{O}_{Y_i, y} = 3$.

The step from $i$ to $i + 1$. If $P_i$ has height 1, then it is principal, because $R_i$ is factorial [Mat, Theorem 20.3]. The blowup is an isomorphism, and $R_{i+1} = R_i$. Put $Y_{i+1} = Y_i$. If $P_i$ is the maximal ideal, blow up the closed point $y_i$, which is a regular center. Otherwise $P_i$ has height 2. Let $q \in Y_i$ be the point that corresponds to $P_i$, and let $C$ be its closure with the reduced structure. Then $\mathcal{O}_{C, y_i} = R_i / P_i$, so $C$ is regular at $y_i$.

$C$ is a curve. For each closed point $y \in C$, the ring $\mathcal{O}_{Y_i, y}$ is a catenary local domain of dimension 3 by (iv), so $\dim \mathcal{O}_{C, y} = 3 - \operatorname{ht}(q\, \mathcal{O}_{Y_i, y}) = 3 - 2 = 1$ [Mat, Theorem 31.4]. Here $\operatorname{ht}(q\, \mathcal{O}_{Y_i, y}) = \dim \mathcal{O}_{Y_i, q} = \operatorname{ht} P_i = 2$.

We make $C$ regular by blowups of closed points other than $y_i$. The generic point of $C$ is regular. $C$ is of finite type over the Nagata ring $R$, so its normalization $\tilde C \to C$ is finite. So the non-normal locus is closed, and it does not contain the generic point. So it is a finite set of closed points. On a curve, a point is normal if and only if it is regular. Let $y \ne y_i$ be a singular point of $C$, and blow up $Y_i$ at $y$. This blowup is an isomorphism near $y_i$, and the strict transform of $C$ is $\operatorname{Bl}_y C$ [Har, Chapter II, Corollary 7.15]. Put $B = \mathcal{O}_{C, y}$, with maximal ideal $\mathfrak{n}$, normalization $\bar B$, finite over $B$, and $\delta(B) = \ell_B(\bar B / B) < \infty$. The blowup $\operatorname{Bl}_{\mathfrak{n}} \operatorname{Spec} B$ is projective and quasi-finite over $\operatorname{Spec} B$, hence finite. So it is $\operatorname{Spec} B'$ with $B \subseteq B' \subseteq \bar B$. Also $B' \ne B$: otherwise $\mathfrak{n}$ would be invertible, hence principal, and $B$ would be a discrete valuation ring. For the maximal ideals $\mathfrak{n}'$ of $B'$ we have $\ell_B(\bar B / B') = \sum_{\mathfrak{n}'} [\kappa(\mathfrak{n}') : \kappa(\mathfrak{n})]\, \ell_{B'_{\mathfrak{n}'}}(\bar B_{\mathfrak{n}'} / B'_{\mathfrak{n}'}) \ge \sum_{\mathfrak{n}'} \delta(B'_{\mathfrak{n}'})$. So $\sum_{\mathfrak{n}'} \delta(B'_{\mathfrak{n}'}) \le \delta(B) - \ell_B(B'/B) < \delta(B)$. So the sum of $\delta$ over the finitely many singular points of the curve strictly drops, and the process stops. We get $Y'_i \to Y_i$, a composite of blowups of closed points, which is an isomorphism near $y_i$, such that the strict transform $C'$ of $C$ is regular.

Blow up $Y'_i$ along $C'$, a regular center, to get $Y_{i+1}$. Blowups commute with the flat base change $\operatorname{Spec} R_i \to Y'_i$, and the ideal of $C'$ at $y_i$ is $P_i$. So $Y_{i+1} \times_{Y'_i} \operatorname{Spec} R_i = \operatorname{Bl}_{P_i} \operatorname{Spec} R_i$, and $R_{i+1}$ is the local ring of $Y_{i+1}$ at a point $y_{i+1}$.

Conclusion. $Y = Y_n \to \operatorname{Spec} R$ is a composite of blowups along regular centers. It is projective, because blowups of coherent ideals are projective and $\operatorname{Spec} R$ is quasi-compact. Take $Z = Y$ and $\zeta = y_n$, so $\mathcal{O}_{Z, \zeta} = S$. Then $Y \to Z$ is the identity, and $Y \times_Z \operatorname{Spec} S \to \operatorname{Spec} S$ is the identity, the empty composite of blowups. $\square$

**Remark 12.18.20 (what Proposition 12.18.19 does not give).**

1. The proposition is the case where $\mathrm{Fac}_3$ already holds at the point. By Lemma 3.24.15, $\mathrm{Fac}_3$ makes $S$ an iterated monoidal transform of $R$. So the proposition says nothing about Construction 3.24.19, where $\mathrm{Fac}_3^L$ fails (Theorem 3.24.20). The content of $\mathrm{RSF}_3$ lies in the pairs where $S$ is not an iterated monoidal transform of $R$. Theorem 3.24.17 and Corollary 3.24.18 show that such pairs exist.
2. The proof does not give the strong variant of Definition 3.25.8. The blowups of the singular points of $C$ lie over $s$, but $C'$ need not lie over the non-invertible locus of the ideal $K$.
3. The second composite is empty. Definition 3.25.8 allows this: the empty composite is the identity. Lemma 3.25.9 needs only this.
4. The Nagata hypothesis is used only to make the singular locus of $C$ finite and $\delta$ finite. It holds in all the applications to $\mathrm{Fund}_4$.

### A toric case with arbitrary value groups

A *monomial valuation* of $k(T_1, \dots, T_4)$ in the coordinates $T$ with the weight vector $\beta \in \mathbb{R}^4_{>0}$ is the valuation $\omega$ with $\omega(\sum_a c_a T^a) = \min\{\beta \cdot a : c_a \ne 0\}$ on polynomials. Its value group is $\sum_i \mathbb{Z} \beta_i$. If the coordinates of $\beta$ are linearly independent over $\mathbb{Q}$, then $\beta \cdot a = \beta \cdot b$ for $a, b \in \mathbb{Z}^4$ forces $a = b$. So for each nonzero polynomial $g$ the minimum is attained at exactly one exponent, which we call $a_\omega(g)$. For a toric variety $X_\Sigma$ of a fan $\Sigma$ in $\mathbb{R}^4$ and a cone $\sigma \in \Sigma$, we write $U_\sigma = \operatorname{Spec} k[\sigma^\vee \cap \mathbb{Z}^4]$ for its affine chart and $x_\sigma$ for its distinguished point, when $\sigma$ has dimension 4 [Ful93, Sections 1.3 and 3.1].

**Lemma 12.18.21 (the toric step with separate sets).** Let $E = k(T_1, \dots, T_4)$, and let $\omega_1, \dots, \omega_n$ be monomial valuations in $T$ with weight vectors $\beta_1, \dots, \beta_n \in \mathbb{R}^4_{>0}$, each with coordinates that are linearly independent over $\mathbb{Q}$. Repetitions are allowed. Let $S_j \subseteq \mathcal{O}_{\omega_j}$ be finite sets. Then there is a regular projective model $X$ of $E/k$ such that $S_j \subseteq \mathcal{O}_{X, c_X(\omega_j)}$ for each $j$.

Lean: none.

Status: proved here.

*Proof.* Write each $s \in \bigcup_j S_j$ as $s = g_s / h_s$ with polynomials $g_s, h_s$, and let $G$ be the finite set of all the $g_s$ and $h_s$. Write $a_j = a_{\omega_j}$, and for $s \in S_j$ put $e_j(s) = a_j(g_s) - a_j(h_s)$. Then $\beta_j \cdot e_j(s) = \omega_j(s) \ge 0$, and $\beta_j \cdot e_j(s) \ne 0$ if $e_j(s) \ne 0$, by the $\mathbb{Q}$-independence.

For each $j$ let $\Omega_j$ be the set of the $u \in \mathbb{R}^4_{>0}$ such that $u \cdot (b - a_j(g)) > 0$ for each $g \in G$ and each exponent $b \ne a_j(g)$ of $g$, and $u \cdot e_j(s) > 0$ for each $s \in S_j$ with $e_j(s) \ne 0$. It is a finite intersection of open half-spaces with the open orthant, so it is an open convex cone, and it contains $\beta_j$. Choose rational vectors $r_1, \dots, r_4 \in \Omega_j$, close to $\beta_j$, such that $\beta_j$ lies in the interior of the cone $\tau_j$ that they span. Then $\tau_j$ is a rational simplicial cone, and $\tau_j \setminus \{0\} \subseteq \Omega_j$, because $\Omega_j$ is a convex cone.

Let $\mathcal{H}$ be the finite set of the hyperplanes spanned by the facets of the cones $\tau_j$, together with the four coordinate hyperplanes. For each $H \in \mathcal{H}$ choose a primitive integral normal vector $n_H$. Let $\Sigma_0$ be the fan of the arrangement $\mathcal{H}$: its maximal cones are the closures of the connected components of $\mathbb{R}^4 \setminus \bigcup \mathcal{H}$. Its cones are strongly convex and rational, because the coordinate hyperplanes are in $\mathcal{H}$. The fan $\Sigma_0$ is the normal fan of the lattice zonotope $\sum_H [-n_H, n_H]$, because the normal fan of a Minkowski sum is the common refinement of the normal fans of the summands. So $X_{\Sigma_0}$ is projective [Ful93, Section 1.5]. Let $\Sigma'$ be a regular refinement of $\Sigma_0$ by star subdivisions. Then $X_{\Sigma'} \to X_{\Sigma_0}$ is projective (Cox, Little and Schenck [CLS, Theorem 11.1.9]). Put $X = X_{\Sigma'}$. It is regular, because $\Sigma'$ is regular, and projective. These constructions are combinatorial, and they work over each field [KKMS, Chapter I].

Fix $j$, and let $\sigma_j$ be the smallest cone of $\Sigma'$ that contains $\beta_j$. A rational subspace of dimension less than 4 contains no vector with $\mathbb{Q}$-independent coordinates. So $\sigma_j$ has dimension 4, and $\beta_j$ lies in its interior. The cone of $\Sigma_0$ that contains $\sigma_j$ is the closure of the chamber that contains $\beta_j$. On each facet hyperplane of $\tau_j$ this chamber has the sign of the interior of $\tau_j$, so it lies in $\tau_j$. So $\sigma_j \subseteq \tau_j$.

The center of $\omega_j$ on $X$ is $x_{\sigma_j}$. Indeed, each monomial $T^m$ with $m \in \sigma_j^\vee$ has the value $\beta_j \cdot m \ge 0$, so $k[\sigma_j^\vee \cap \mathbb{Z}^4] \subseteq \mathcal{O}_{\omega_j}$. Each monomial with $m \in \sigma_j^\vee \setminus \{0\}$ has a positive value, because $\beta_j$ is in the interior of $\sigma_j$. These monomials span the maximal ideal of $x_{\sigma_j}$. So $\mathcal{O}_{\omega_j}$ dominates $\mathcal{O}_{X, x_{\sigma_j}}$.

Let $g \in G$ and write $a = a_j(g)$. In the chart $U_{\sigma_j}$ we have $g = T^a (c_a + \sum_{b \ne a} c_b T^{b - a})$ with $c_a \ne 0$. For $u \in \sigma_j \setminus \{0\} \subseteq \Omega_j$ we have $u \cdot (b - a) > 0$. So $b - a$ lies in the interior of $\sigma_j^\vee$, and $T^{b-a}$ vanishes at $x_{\sigma_j}$. Also $a \in \mathbb{Z}^4_{\ge 0} \subseteq \sigma_j^\vee$. So $g$ is a unit of $\mathcal{O}_{X, x_{\sigma_j}}$ times $T^{a}$. For $s \in S_j$, it follows that $s$ is a unit times $T^{e_j(s)}$. If $e_j(s) = 0$, this is a unit. Otherwise $u \cdot e_j(s) > 0$ for each $u \in \sigma_j \setminus \{0\}$, so $e_j(s) \in \sigma_j^\vee$, and $T^{e_j(s)} \in \mathcal{O}_{X, x_{\sigma_j}}$. So $S_j \subseteq \mathcal{O}_{X, x_{\sigma_j}}$. $\square$

**Proposition 12.18.22 (monomial valuations in one system of coordinates).** Let $K = k(x_1, \dots, x_4)$, and let $\nu_1, \dots, \nu_n$ be monomial valuations in $x$ with weight vectors in $\mathbb{R}^4_{>0}$, each with $\mathbb{Q}$-independent coordinates. Then $\mathrm{SimLU}(\{\nu_1, \dots, \nu_n\})$ holds. There is no condition on the value groups.

Lean: none.

Status: proved here.

*Proof.* Let $S \subseteq \bigcap_j \mathcal{O}_{\nu_j}$ be finite. Lemma 12.18.21 with $S_j = S$ gives a regular projective model $X$ with $S \subseteq \mathcal{O}_{X, c_X(\nu_j)}$ for each $j$. By Lemma 12.18.3 there is an affine open set $\operatorname{Spec} A_0 \subseteq X$ that contains each $c_X(\nu_j)$. Then $\mathcal{O}_{X, c_X(\nu_j)} = (A_0)_{P_{\nu_j}}$. By Lemma 12.18.4, $A = A_0[S]$ satisfies $S \subseteq A \subseteq \bigcap_j \mathcal{O}_{\nu_j}$, and $A_{P_{\nu_j}} = (A_0)_{P_{\nu_j}}$ is regular. $\square$

For example, the weights $(1, \sqrt2, \sqrt3, \sqrt5)$ and $(1, \sqrt6, \sqrt7, \sqrt{11})$ give value groups that are not homothetic. A factor $\lambda$ with $\lambda G_2 = G_1$ would lie in $G_1 \subseteq F = \mathbb{Q}(\sqrt2, \sqrt3, \sqrt5)$, because $1 \in G_2$, and it would give $\sqrt7 = (\lambda \sqrt7)/\lambda \in F$, which is false. So the hypothesis on the value groups in Corollary 12.18.7 is not necessary for the conclusion.

### Finitely many valuations of rank 1 and rational rank 4

Proposition 12.18.22 needs one system of coordinates in which all the valuations are monomial. We now remove this condition for valuations of rank 1 and rational rank 4. The route is that of [KK03, Section 6], with one new step (Lemma 12.18.25). In this subsection $N_0 = \{\nu_1, \dots, \nu_n\}$ is a finite set of valuations of $K/k$, each of rank 1 and rational rank 4, and the $\nu_j$ are pairwise distinct. By the inequality of Abhyankar [Abh56], the residue field $\kappa(\nu_j)$ is algebraic over $k$, so $\kappa(\nu_j) = k$. The value group $\nu_j K \subseteq \mathbb{R}$ is finitely generated [KK05, Corollary 2.2] and torsion free of rational rank 4, so it is free of rank 4. Distinct valuations of rank 1 are independent, so the approximation theorem for independent valuations applies to them [EP, Theorem 2.4.1].

**Lemma 12.18.23 (a common transcendence basis).** There is a transcendence basis $T = (T_1, \dots, T_4)$ of $K/k$ with $T_i \in \bigcap_j \mathfrak{m}_{\nu_j}$, such that for each $j$ the values $\nu_j(T_1), \dots, \nu_j(T_4)$ form a $\mathbb{Z}$-basis of $\nu_j K$. For each such $T$, the restriction $\omega_j$ of $\nu_j$ to $E = k(T)$ is the monomial valuation in $T$ with the weight vector $\beta_j = (\nu_j(T_1), \dots, \nu_j(T_4))$, and $\omega_j E = \nu_j K$.

Lean: none.

Status: proved here. This is the case of rank 1 of [KK03, Remark 6.3], which is in the preprint only and is stated there without proof.

*Proof.* For each $j$ choose a $\mathbb{Z}$-basis $(\beta_{j,1}, \dots, \beta_{j,4})$ of $\nu_j K$ with all $\beta_{j,i} > 0$. To get it, start with any basis, change the sign of $\beta_{j,1}$ if needed, and replace $\beta_{j,i}$ by $\beta_{j,i} + N \beta_{j,1}$ for $i \ge 2$ and a large integer $N$. Choose $a_{j,i} \in K$ with $\nu_j(a_{j,i}) = \beta_{j,i}$. The approximation theorem gives $T_i \in K$ with $\nu_j(T_i - a_{j,i}) > \beta_{j,i}$ for each $j$. Then $\nu_j(T_i) = \beta_{j,i} > 0$. For a polynomial $g = \sum_a c_a T^a$ with coefficients in $k$, the values $\nu_j(c_a T^a) = \beta_j \cdot a$ of its nonzero terms are pairwise distinct, because the $\beta_{j,i}$ are $\mathbb{Q}$-independent. So $\nu_j(g) = \min\{\beta_j \cdot a : c_a \ne 0\}$, which is finite if $g \ne 0$. So $T$ is algebraically independent over $k$, hence a transcendence basis, and $\omega_j$ is the monomial valuation with the weights $\beta_j$. Its value group is $\sum_i \mathbb{Z} \beta_{j,i} = \nu_j K$. $\square$

Fix $T$ as in Lemma 12.18.23, and put $E = k(T)$. The extension $K/E$ is finite. Fix an algebraic closure $\bar E$ of $E$, the separable closure $E^{\rm sep} \subseteq \bar E$ of $E$, and for each $j$ an extension $\bar\omega_j$ of $\omega_j$ to $\bar E$. Let $D_j \subseteq \operatorname{Gal}(E^{\rm sep}/E)$ be the decomposition group of the restriction of $\bar\omega_j$ to $E^{\rm sep}$, and let $E^h_j \subseteq E^{\rm sep}$ be its fixed field. This is the henselization of $(E, \omega_j)$ [EP, Section 5.2]. It is separable over $E$, and it is an immediate extension: it has the value group $\omega_j E$ and the residue field $k$. For an algebraic extension $L/E$ inside $\bar E$, the henselization of $(L, \bar\omega_j|_L)$ inside $\bar E$ is the compositum $L \cdot E^h_j$ [EP, Section 5.2]. Each extension of $\omega_j$ to $K$ has the form $\bar\omega_j \circ \iota$ for an $E$-embedding $\iota \colon K \to \bar E$ [EP, Theorem 3.2.15].

**Lemma 12.18.24 (local degree one).** Let $\iota \colon K \to \bar E$ be an $E$-embedding with $\bar\omega_j \circ \iota = \nu_j$. Then $\iota(K) \subseteq E^h_j$. In particular $K/E$ is separable. If $\iota'$ is another $E$-embedding with $\bar\omega_j \circ \iota' = \nu_j$, then $\iota' = \iota$.

Lean: none.

Status: proved here, given the Generalized Stability Theorem [KK05, Theorem 3.1], [Kuh10] and [KK05, Corollary 3.3]. The first claim is also [KK05, Theorem 3.4(c)]: here the absolute inertia field is the henselization, because the residue field $k$ is separably closed.

*Proof.* The valued field $(E, \omega_j)$ is a valued function field over the trivially valued field $k$ without transcendence defect: its rational rank is 4, which is the transcendence degree. A trivially valued field is defectless. By the Generalized Stability Theorem [KK05, Theorem 3.1], whose primary source is [Kuh10], $(E, \omega_j)$ is defectless. By [KK05, Corollary 3.3], the henselization $E^h_j$ has no proper immediate algebraic extension. This holds for all algebraic extensions, separable or not, because defectless is defined by all finite extensions.

Let $L = \iota(K) \cdot E^h_j$. By the compositum fact above, $L$ is the henselization of $(\iota(K), \bar\omega_j)$. The valued field $(\iota(K), \bar\omega_j)$ is isomorphic to $(K, \nu_j)$, so it has the value group $\nu_j K$ and the residue field $k$, and so does its henselization $L$, which is immediate. The field $E^h_j$ has the value group $\omega_j E = \nu_j K$ (Lemma 12.18.23) and the residue field $k$. So $L / E^h_j$ is an immediate algebraic extension, and $L = E^h_j$. So $\iota(K) \subseteq E^h_j \subseteq E^{\rm sep}$, and $K/E$ is separable.

For the last claim, extend $\iota' \circ \iota^{-1} \colon \iota(K) \to \bar E$ to $\sigma \in \operatorname{Aut}(\bar E / E)$, so that $\iota' = \sigma \circ \iota$. On $\iota(K)$, both $\bar\omega_j \circ \sigma$ and $\bar\omega_j$ restrict to $\nu_j \circ \iota^{-1}$. By the conjugacy of extensions over $\iota(K)$ [EP, Theorem 3.2.15] there is $\rho \in \operatorname{Aut}(\bar E / \iota(K))$ with $\bar\omega_j \circ \sigma = \bar\omega_j \circ \rho$. Then $g = \sigma \rho^{-1}$ satisfies $\bar\omega_j \circ g = \bar\omega_j$. So the restriction of $g$ to $E^{\rm sep}$ lies in $D_j$, and $g$ fixes $E^h_j \supseteq \iota(K)$. So $\iota' = \sigma \circ \iota = g \circ \rho \circ \iota = g \circ \iota = \iota$. $\square$

**Lemma 12.18.25 (one étale primitive element for all the valuations).** There is $u \in K$ with $K = E(u)$ and the minimal polynomial $\mu$ of $u$ over $E$, such that:

1. $u \in \mathcal{O}_{\nu'}$ for each extension $\nu'$ to $K$ of each $\omega_j$, and the coefficients of $\mu$ lie in $\bigcap_j \mathcal{O}_{\omega_j}$;
2. $\mu'(u) \notin \mathfrak{m}_{\nu_j}$ for each $j$.

Lean: none.

Status: proved here.

*Proof.* Let $V$ be the finite set of all the extensions to $K$ of all the $\omega_j$. Its members have rank 1, because $K/E$ is algebraic, so distinct members are independent. Choose constants $c(\nu') \in k$, pairwise distinct for $\nu' \in V$. This is possible, because $k$ is infinite. The approximation theorem gives $u_0 \in K$ with $\nu'(u_0 - c(\nu')) > 0$ for each $\nu' \in V$.

We make $u_0$ primitive. By Lemma 12.18.24, $K/E$ is finite and separable. Choose a primitive element $z_0$ of $K/E$. Each $\nu' \in V$ extends some $\omega_j$, so $\nu'(T_1) = \omega_j(T_1) > 0$. So there is $M \ge 0$ with $z = T_1^M z_0 \in \bigcap_{\nu' \in V} \mathcal{O}_{\nu'}$. For $N \ge 1$ put $u_N = u_0 + T_1^N z$. Then $\nu'(u_N - c(\nu')) > 0$ for each $\nu' \in V$. There are only finitely many fields between $E$ and $K$, so $E(u_N) = E(u_{N'})$ for some $N \ne N'$. Call this field $L$. Then $(T_1^N - T_1^{N'}) z \in L$, and $T_1^N \ne T_1^{N'}$, so $z \in L$ and $L = K$. Put $u = u_N$.

Part 1. For $\nu' \in V$ we have $\nu'(u - c(\nu')) > 0$ and $c(\nu') \in k$, so $u \in \mathcal{O}_{\nu'}$. The integral closure of $\mathcal{O}_{\omega_j}$ in $K$ is the intersection of the rings $\mathcal{O}_{\nu'}$ over the extensions $\nu'$ of $\omega_j$ [EP, Theorem 3.1.3]. So $u$ is integral over $\mathcal{O}_{\omega_j}$. The coefficients of $\mu$ are symmetric functions of the conjugates of $u$, so they are integral over $\mathcal{O}_{\omega_j}$. They lie in $E$, and $\mathcal{O}_{\omega_j}$ is integrally closed, so they lie in $\mathcal{O}_{\omega_j}$.

Part 2. Let $\iota$ be an $E$-embedding with $\bar\omega_j \circ \iota = \nu_j$. The roots of $\mu$ in $\bar E$ are the elements $\iota'(u)$ for the $[K : E]$ distinct $E$-embeddings $\iota'$, and they are distinct. So $\mu'(\iota(u)) = \prod_{\iota' \ne \iota} (\iota(u) - \iota'(u))$. Let $\iota' \ne \iota$. The valuation $\nu' = \bar\omega_j \circ \iota'$ is an extension of $\omega_j$, and $\nu' \ne \nu_j$ by Lemma 12.18.24. We have $\bar\omega_j(\iota(u) - c(\nu_j)) = \nu_j(u - c(\nu_j)) > 0$ and $\bar\omega_j(\iota'(u) - c(\nu')) = \nu'(u - c(\nu')) > 0$, while $c(\nu_j) - c(\nu') \in k^\times$ has the value 0. So $\bar\omega_j(\iota(u) - \iota'(u)) = 0$ for each factor, and $\nu_j(\mu'(u)) = \bar\omega_j(\mu'(\iota(u))) = 0$. $\square$

**Lemma 12.18.26 (descent to the valuation ring).** Let $u$ and $\mu$ be as in Lemma 12.18.25, and let $R_j$ be the localization of $\mathcal{O}_{\omega_j}[u]$ at the prime $\mathfrak{m}_{\nu_j} \cap \mathcal{O}_{\omega_j}[u]$. Then $R_j = \mathcal{O}_{\nu_j}$.

Lean: none.

Status: proved here, given the cited facts of [Stacks] on henselization.

*Proof.* The polynomial $\mu$ is monic with coefficients in $\mathcal{O}_{\omega_j}$, and $1, u, \dots, u^{d-1}$ are linearly independent over $E$, where $d = [K : E]$. The ring $\mathcal{O}_{\omega_j}[X]/(\mu)$ is free over $\mathcal{O}_{\omega_j}$ with the basis $1, X, \dots, X^{d-1}$. So the map $\mathcal{O}_{\omega_j}[X]/(\mu) \to \mathcal{O}_{\omega_j}[u]$ is an isomorphism. So $S' = \mathcal{O}_{\omega_j}[u][\mu'(u)^{-1}]$ is a standard étale $\mathcal{O}_{\omega_j}$-algebra [Stacks, Tag 00UB]. Since $\mu'(u) \notin \mathfrak{m}_{\nu_j}$, $R_j$ is the localization of $S'$ at the prime $Q = \mathfrak{m}_{\nu_j} \cap S'$, which lies over $\mathfrak{m}_{\omega_j}$. Its residue field lies between $k$ and $\kappa(\nu_j) = k$, so it is $k$, the residue field of $\mathcal{O}_{\omega_j}$.

The henselization $R_j^h$ is a filtered colimit of local rings of étale $S'$-algebras at primes over $Q$ with the residue field $k$ [Stacks, Tag 04GV]. These algebras are étale over $\mathcal{O}_{\omega_j}$, because a composite of étale ring maps is étale [Stacks, Tag 00U2]. So $R_j^h$ is a henselian local ring, a filtered colimit of local rings of étale $\mathcal{O}_{\omega_j}$-algebras, with the residue field $k$. By the uniqueness of the henselization [Stacks, Tag 08HT], $R_j^h \cong \mathcal{O}_{\omega_j}^h$ as $\mathcal{O}_{\omega_j}$-algebras. The ring $\mathcal{O}_{\omega_j}^h$ is a valuation ring [Stacks, Tag 0ASK]. The map $R_j \to R_j^h$ is faithfully flat [Stacks, Tag 07QM], so it is injective, and it extends to an $E$-embedding $\iota'' \colon K = \operatorname{Frac} R_j \to \operatorname{Frac}(R_j^h)$.

Let $s = c/e \in K$ with $c, e \in R_j$, $e \ne 0$, and $\iota''(s) \in R_j^h$. Then $c \in e R_j^h \cap R_j = e R_j$, because $R_j \to R_j^h$ is faithfully flat [Stacks, Tag 05CK]. So $s \in R_j$. Hence $R_j = \iota''^{-1}(R_j^h)$. The preimage of a valuation ring under a field embedding is a valuation ring, so $R_j$ is a valuation ring of $K$. It is dominated by $\mathcal{O}_{\nu_j}$, and a valuation ring is maximal for domination. So $R_j = \mathcal{O}_{\nu_j}$. $\square$

**Theorem 12.18.27 (finitely many valuations of rank 1 and rational rank 4).** Let $k$ be an algebraically closed field of any characteristic, and let $K/k$ be a function field of transcendence degree 4. Let $N_0$ be a finite set of valuations of $K/k$, each of rank 1 and rational rank 4. Then $\mathrm{SimLU}(N_0)$ and $\mathrm{Sim}(N_0)$ hold. So $\mathrm{Fund}_4(N'_0)$ holds for each pair $(V_0, V_1)$ of normal projective models and each $N'_0 \subseteq N_0 \cap N(V_0, V_1)$. There is no condition on the value groups.

Lean: none.

Status: proved here. The proof is new in this handbook and has had one independent check. No outside expert has read it yet. It uses the known results cited in Lemmas 12.18.23 to 12.18.26.

*Proof.* Let $S \subseteq \bigcap_j \mathcal{O}_{\nu_j}$ be finite. Take $T$, $E$ and $\omega_j$ from Lemma 12.18.23, and $u$ and $\mu$ from Lemma 12.18.25. By Lemma 12.18.26, for each $s \in S$ and each $j$ we can write $s = \alpha_{s,j} / \gamma_{s,j}$ with $\alpha_{s,j}, \gamma_{s,j} \in \mathcal{O}_{\omega_j}[u]$ and $\gamma_{s,j} \notin \mathfrak{m}_{\nu_j}$. Write $\alpha_{s,j}$ and $\gamma_{s,j}$ as polynomials in $u$ with coefficients in $\mathcal{O}_{\omega_j}$. Let $S_j \subseteq \mathcal{O}_{\omega_j}$ be the finite set of these coefficients for all $s \in S$, together with the coefficients of $\mu$.

The weight vectors $\beta_j$ have positive and $\mathbb{Q}$-independent coordinates, because they form a $\mathbb{Z}$-basis of a free group of rank 4 inside $\mathbb{R}$. Lemma 12.18.21 gives a regular projective model $X$ of $E/k$ with $S_j \subseteq \mathcal{O}_{X, x_j}$, where $x_j = c_X(\omega_j)$. By Lemma 12.18.3 there is an affine open set $\operatorname{Spec} A_0 \subseteq X$ that contains each $x_j$. Let $B = A_0[\text{coefficients of } \mu]$. The coefficients of $\mu$ lie in $S_j \subseteq (A_0)_{\mathfrak{m}_{\omega_j} \cap A_0}$. By Lemma 12.18.4, $B \subseteq \bigcap_j \mathcal{O}_{\omega_j}$, and $B_{P_j} = \mathcal{O}_{X, x_j}$, where $P_j = \mathfrak{m}_{\omega_j} \cap B$. This ring is regular, and it contains $S_j$.

Let $C = B[u, \mu'(u)^{-1}]$. As in the proof of Lemma 12.18.26, $B[u] \cong B[X]/(\mu)$, so $C$ is a standard étale $B$-algebra. It lies in $\bigcap_j \mathcal{O}_{\nu_j}$, because $\mathcal{O}_{\omega_j} \subseteq \mathcal{O}_{\nu_j}$, $u \in \mathcal{O}_{\nu_j}$ and $\mu'(u)^{-1} \in \mathcal{O}_{\nu_j}$ by Lemma 12.18.25. Its fraction field is $E(u) = K$, and it is a finitely generated $k$-algebra, so it is an affine model. Let $Q_j = \mathfrak{m}_{\nu_j} \cap C$. It lies over $\mathfrak{m}_{\omega_j} \cap B = P_j$. The local homomorphism $B_{P_j} \to C_{Q_j}$ is flat, and its closed fibre $C_{Q_j} / P_j C_{Q_j}$ is the field $\kappa(Q_j)$, because $C$ is étale over $B$. So $C_{Q_j}$ is regular [Mat, Theorem 23.7].

Each $s \in S$ lies in $C_{Q_j}$. Indeed, the coefficients of $\alpha_{s,j}$ and $\gamma_{s,j}$ lie in $S_j \subseteq B_{P_j} \subseteq C_{Q_j}$, and $u \in C$. So $\alpha_{s,j}, \gamma_{s,j} \in C_{Q_j}$. The ring $\mathcal{O}_{\nu_j}$ dominates $C_{Q_j}$, and $\gamma_{s,j} \notin \mathfrak{m}_{\nu_j}$, so $\gamma_{s,j}$ is a unit of $C_{Q_j}$. Finally let $A = C[S]$. By Lemma 12.18.4, $S \subseteq A \subseteq \bigcap_j \mathcal{O}_{\nu_j}$, and $A_{\mathfrak{m}_{\nu_j} \cap A} = C_{Q_j}$ is regular. This is $\mathrm{SimLU}(N_0)$. Theorem 12.18.5 gives the rest. $\square$

The hypotheses are used as follows. The field $k$ is algebraically closed, so the residue fields are $k$. This is used in Lemmas 12.18.24 and 12.18.26. The field $k$ is infinite, for Lemmas 12.18.3 and 12.18.25. The rank is 1, so the extensions are pairwise independent and the approximation theorem applies. The rational rank equals the transcendence degree. Nothing is assumed on the characteristic or on the value groups. The number 4 is not used: the same proof gives $\mathrm{SimLU}$ for finitely many valuations of rank 1 whose rational rank is the transcendence degree, in each dimension.

### A worked example

**Example 12.18.28 (the route in coordinates).** Let $K = k(x_1, \dots, x_4)$. Let $\nu_1$ be the monomial valuation in $x$ with the weights $(1, \sqrt2, \sqrt3, \sqrt5)$. Put $y = (x_1, x_2 + x_1, x_3, x_4)$, and let $\nu_2$ be the monomial valuation in $y$ with the weights $(1, \sqrt6, \sqrt7, \sqrt{11})$.

1. Neither valuation is monomial in the coordinates of the other. We have $\nu_1(y_2 - y_1) = \nu_1(x_2) = \sqrt2$, but $\min(\nu_1(y_2), \nu_1(y_1)) = \min(1, 1) = 1$. And $\nu_2(x_2 + x_1) = \nu_2(y_2) = \sqrt6$, but $\nu_2(x_2) = \nu_2(y_2 - y_1) = 1 = \nu_2(x_1)$. The value groups are not homothetic (after Proposition 12.18.22). So Corollary 12.18.7 does not apply, and the example rules out the two given coordinate systems for Proposition 12.18.22, not every coordinate system.
2. Lemma 12.18.23 can be made explicit. Put $u = x_2 / x_1$ and $t = u^2 + u = x_2 (x_2 + x_1) / x_1^2$, and $T = (x_1, t, x_3, x_4)$. Then $\nu_1(u) = \sqrt2 - 1$ and $\nu_1(u + 1) = \nu_1((x_2 + x_1)/x_1) = 0$, so $\nu_1(t) = \sqrt2 - 1$. And $\nu_2(t) = \nu_2(x_2) + \nu_2(x_2 + x_1) - 2\nu_2(x_1) = 1 + \sqrt6 - 2 = \sqrt6 - 1$. So the $\nu_1$-values of $T$ are $(1, \sqrt2 - 1, \sqrt3, \sqrt5)$, and the $\nu_2$-values are $(1, \sqrt6 - 1, \sqrt7, \sqrt{11})$. Each is a $\mathbb{Z}$-basis of the value group, and all the values are positive.
3. $K = k(T)(u)$, because $x_2 = u x_1$. The minimal polynomial of $u$ over $k(T)$ is $\mu(X) = X^2 + X - t$. Indeed $u$ is transcendental over $k(x_1, x_3, x_4)$, and $k(T) = k(x_1, x_3, x_4)(u^2 + u)$. The rational function $u^2 + u$ has degree 2, so $[K : k(T)] = 2$. The polynomial $\mu$ is separable in each characteristic: $\mu' = 2X + 1$, and in characteristic 2 it is the Artin-Schreier polynomial $X^2 + X - t$ with $\mu' = 1$.
4. $\mu'(u) = 2u + 1$. Since $\nu_1(u) > 0$, $\mu'(u) \equiv 1$ modulo $\mathfrak{m}_{\nu_1}$. We have $u = y_2 / y_1 - 1$ and $\nu_2(y_2/y_1) = \sqrt6 - 1 > 0$, so $\mu'(u) \equiv -1$ modulo $\mathfrak{m}_{\nu_2}$. So $\mu'(u)$ is a unit for both valuations, and $u$ satisfies part 2 of Lemma 12.18.25. The other root of $\mu$ is $-1 - u$. The conjugate valuations $\nu_i \circ \sigma$, with $\sigma(u) = -1 - u$, give $u$ the values $\nu_1(-1-u) = 0$ and $\nu_2(-1-u) = \nu_2(y_2/y_1) > 0$. So $u$ satisfies part 1 too, and the proof of Theorem 12.18.27 runs with this $u$.

Lean: none.

Status: proved here.

**Remark 12.18.29 (what the proof uses, and what stops it).**

1. The new step, compared with [KK03], is Lemma 12.18.25. In [KK03] all the valuations have the same restriction to $k(T)$, and Lemma 6.4 there finds a primitive element for one local ring. Here the restrictions differ, and the approximation theorem over all the extensions of all the $\omega_j$ replaces the construction with Galois groups. The approximation step needs the extensions to be pairwise independent, which is automatic in rank 1.
2. For higher rank, Lemma 12.18.21 needs a toric argument for monomial valuations with values in $\mathbb{Z}^r$ with an order that is not archimedean, and the extensions of different $\omega_j$ can be dependent. Then the approximation theorem of Lemma 12.18.25 must be replaced by the general theorem of Ribenboim, with its compatibility conditions. For residue transcendence degree $\tau > 0$, the residue field $\kappa(\nu_j)$ is not $k$, the local degree in Lemma 12.18.24 is not 1 in general, and the choice of the constants in Lemma 12.18.25 must respect the residue field extension. Conjecture 12.18.32 states the expected general result.

### The open core

We collect what is known for finite sets. Let $N_0$ be the union of a core set $N_1$, finitely many divisorial valuations (Proposition 12.18.9) and coarsenings of members (Proposition 12.18.8). Then $\mathrm{Sim}(N_0)$ holds, and so $\mathrm{Fund}_4(N'_0)$ holds for each pair $(V_0, V_1)$ and each $N'_0 \subseteq N_0 \cap N(V_0, V_1)$, if $N_1$ is one of these sets.

1. A set of Abhyankar valuations with pairwise isomorphic value groups (Corollary 12.18.7). This case is conditional: it rests on [KK03, Theorem 1.4], a theorem of an unpublished preprint, whose Lemma 6.2 has the gap described in the status of Corollary 12.18.7.
2. A set of valuations of rank 1 and rational rank 4 (Theorem 12.18.27).
3. A set of monomial valuations, with positive $\mathbb{Q}$-independent weights, in one system of coordinates (Proposition 12.18.22).
4. A set in which one member has local uniformization and all the others have $\mathrm{LU}^{\rm reg}$ (Theorem 12.18.15). Each Abhyankar valuation of rank 1 has $\mathrm{LU}^{\rm reg}$ (Theorem 12.18.43 and Lemma 12.18.35), and so does each divisorial valuation. So this case contains a set of one valuation with local uniformization, finitely many Abhyankar valuations of rank 1 and coarsenings (Theorem 12.18.45). It contains item 2 and Proposition 12.18.9.

A union of sets of different kinds is covered when all the members except one, and the coarsenings of that one, are Abhyankar valuations of rank 1 (Theorem 12.18.45). For example, a valuation of rank 1 and rational rank 4 together with an Abhyankar valuation of rank 2 is covered (Theorem 12.18.46). Two incomparable valuations, neither of which is an Abhyankar valuation of rank 1, are not covered in general (Problem 12.18.50). By Theorem 12.18.5 and Corollary 12.18.6, $\mathrm{Fund}_4(N_0)$ for two valuations with local uniformization is $\mathrm{Sim}(\{\nu_1, \nu_2\})$, and the relative form is enough.

**Problem 12.18.30 (the open core for two valuations).** Let $\nu_1$ and $\nu_2$ be valuations of $K/k$ with local uniformization, such that:

1. $\mathcal{O}_{\nu_1}$ and $\mathcal{O}_{\nu_2}$ are not comparable (otherwise Proposition 12.18.8 applies);
2. neither is divisorial (otherwise Proposition 12.18.9 applies);
3. $\{\nu_1, \nu_2\}$ is not one of the sets of items 1 to 3 above;
4. neither is known to have $\mathrm{LU}^{\rm reg}$ (otherwise Theorem 12.18.15 applies). By Theorem 12.18.43 this excludes each Abhyankar valuation of rank 1.

Show: for each normal projective model $M$ with $c_M(\nu_1)$ regular, there is a projective birational morphism $W \to M$, with $W$ a normal projective model, such that $c_W(\nu_1)$ and $c_W(\nu_2)$ are regular.

Lean: none.

Status: open. By Corollary 12.18.6 it is equivalent to $\mathrm{Fund}_4(\{\nu_1, \nu_2\})$ for each mixed pair.

**Problem 12.18.31 (the relative core for one valuation).** Show that each valuation $\nu$ of $K/k$ with local uniformization has $\mathrm{LU}^{\rm reg}$ (Definition 12.18.13).

Lean: none.

Status: open. We know these facts.

- It implies $\mathrm{Sim}(N_0)$ for each finite set $N_0$ of valuations with local uniformization (Theorem 12.18.15).
- It follows from $\mathrm{Fund}_4$ (Proposition 12.18.16, part 1), and it is itself an instance of $\mathrm{Fund}_4$ for the set $N_M \cup \{\nu\}$ (Proposition 12.18.16, part 2).
- It holds for divisorial valuations (Proposition 12.18.14).
- It holds for each Abhyankar valuation of rank 1, in the stronger form $\mathrm{LU}^{\rm iso}$ (Theorems 12.18.41 and 12.18.43 and Corollary 12.18.44). Theorem 12.18.27 does not give it, because $\mathrm{Reg}\, M$ carries infinitely many valuations.
- It is open for Abhyankar valuations of rank at least 2 (Problem 12.18.49). For valuations that are not Abhyankar it is open, and it contains local uniformization (Lemma 12.18.35).
- The natural attempt with K1 is the ping-pong of Remark 12.18.17, part 3, which is the termination question (N4) of Section 3.25.

Two refinements of Problem 12.18.30 show where the difficulty is. If $\nu_1$ and $\nu_2$ are independent, a function $f$ with $f \in \mathfrak{m}_{\nu_1}$ and $f^{-1} \in \mathfrak{m}_{\nu_2}$, chosen with the approximation theorem so that the same holds for all the nontrivial coarsenings, separates the centers of $\nu_1$ and $\nu_2$ on the normalized join of $M$ and the graph of $f$. Then Lemma 12.18.10 would apply if the modification of local uniformization for $\nu_1$ could be chosen to be an isomorphism away from the fibre $f = 0$, and the one for $\nu_2$ away from the fibre $f = \infty$. We cannot prove this localized form of local uniformization, and we know no counterexample. If $\nu_1$ and $\nu_2$ have a common nontrivial coarsening $\omega$, then each solution must make the center of the finest common coarsening regular and keep it regular, as in Example 12.18.12. If $\omega$ is divisorial, Proposition 12.18.14 makes its center a divisor without a change over $\mathrm{Reg}\, M$. Then one needs simultaneous local uniformization of the residue valuations on the exceptional divisor together with the regularity of the ambient space. This is a relative form of the same problem in dimension 3.

**Conjecture 12.18.32 (the Abhyankar part).** $\mathrm{SimLU}(N_0)$ holds for each finite set $N_0$ of Abhyankar valuations of $K/k$. In particular $\mathrm{Fund}_4(N_0)$ holds for each pair $(V_0, V_1)$ with $N_0 \subseteq N(V_0, V_1)$.

Lean: none.

Status: open. Problem 12.18.49 implies it: then all Abhyankar valuations have $\mathrm{LU}^{\rm reg}$, they have local uniformization, and Theorem 12.18.15 applies. Theorem 12.18.45 proves it when $N_0$ has at most one member of rank at least 2, together with the coarsenings of that member. The proof of Theorem 12.18.27 has four steps, and we expect each to extend.

1. A common transcendence basis $T$ adapted to each $\nu_j$ in the sense of [KK05, Theorem 3.4] (Lemma 12.18.23). In general this is [KK03, Remark 6.3]. That remark is in the unpublished preprint only, and it is stated there without proof. It uses the approximation theorem of Ribenboim for incomparable valuations.
2. A toric step for the restrictions $\omega_j = \nu_j|_{k(T)}$ with separate sets $S_j$ (Lemma 12.18.21).
3. An étale primitive element $u$ of $K/k(T)$ that works at all the $\nu_j$ at once (Lemma 12.18.25).
4. The descent $\mathcal{O}_{\nu_j} = (\mathcal{O}_{\omega_j}[u])_{\mathfrak{m}_{\nu_j}}$ (Lemma 12.18.26), and the étale lift (Theorem 12.18.27).

Steps 1 and 4 should go through for all Abhyankar valuations with the same proofs, if [KK03, Remark 6.3] is proved for step 1, and with the absolute inertia field in place of the henselization in step 4. The open points are these.

- (G1) Step 2 for monomial valuations of higher rank and with residue transcendence degree $\tau > 0$. This is a toric statement for valuations of $k(x, y)$ given by an ordered group of rank up to 4 on the variables $x$ and a generic point in the variables $y$.
- (G2) Step 3 in general: a semilocal form of [KK03, Lemma 6.4] for a ring $\mathcal{O}_{\omega_1} \cap \dots \cap \mathcal{O}_{\omega_m}$ with several different restrictions $\omega_i$, when the extensions of the $\omega_i$ to $K$ need not be independent and the residue fields need not be $k$.

We expect (G1) to follow from a toric argument as in Lemma 12.18.21, with the order of $\mathbb{Z}^r$ realized by finitely many real weights, and (G2) from the general approximation theorem. We have not carried this out.

**Problem 12.18.33 (the first case not covered).** In $K = k(x_1, \dots, x_4)$, let $\nu_1$ be the monomial valuation in $x$ with the weights $(1, \sqrt2, \sqrt3, \sqrt5)$. Let $y = (x_1, x_2 + x_1, x_3, x_4)$, let $\bar u$ be the monomial valuation in $y_1, y_2, y_3$ on $k(y_1, y_2, y_3)$ with the weights $(1, \sqrt6, \sqrt7)$, and let $\nu_2 = \mathrm{ord}_{y_4} \circ \bar u$, the composite valuation. Then $\nu_2$ is an Abhyankar valuation of rank 2 with the value group $\mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt6 + \mathbb{Z}\sqrt7)$, ordered lexicographically. The value groups of $\nu_1$ and $\nu_2$ are not isomorphic, and $\nu_2$ does not have rank 1. Prove $\mathrm{Sim}(\{\nu_1, \nu_2\})$.

Lean: none.

Status: solved by Theorem 12.18.46. The proof goes around (G1): it needs no common toric step, because $\nu_1$ is an Abhyankar valuation of rank 1 and has $\mathrm{LU}^{\rm reg}$. The new smallest test of Conjecture 12.18.32 is Problem 12.18.50.

### $\mathrm{LU}^{\rm reg}$ for Abhyankar valuations of rank 1

Local uniformization is known for each Abhyankar valuation of $K/k$, in any characteristic. Knaf and Kuhlmann prove it when $\kappa(\nu)/k$ is separable [KK05, Theorem 1.1], which is automatic here because $k$ is perfect, and Cutkosky proves it in the local form without this condition [Cut20, Theorem 1.3]. Neither result gives $\mathrm{LU}^{\rm reg}$ as stated. The model of [KK05] is an affine model built on an affine space in new coordinates, and it is not a modification of a given model $M$. The results of [Cut20] are about local rings. This is our reading of the two papers, and it is not a theorem. In this subsection we prove $\mathrm{LU}^{\rm reg}$, in a stronger form, for each Abhyankar valuation of rank 1. We use the valuation theory of [KK05] unchanged, and we replace its geometric steps by one blowup of a monomial ideal and one normalization (Remark 12.18.42).

In this subsection $\nu$ is a valuation of $K/k$ and $\Gamma = \nu K$. For a local domain $R$ that is dominated by $\mathcal{O}_\nu$, the *value semigroup* is $\Lambda_R = \{\nu(f) : f \in R \setminus \{0\}\}$. For a model $M$ on which $\nu$ has a center, $Z_M(\nu)$ is the closure of $c_M(\nu)$ with the reduced structure. We write $n = 4$ for the transcendence degree. The proofs use only $n \ge 2$, and they use that $k$ is perfect and infinite.

**Definition 12.18.34 ($\mathrm{LU}^{\rm iso}$).** A valuation $\nu$ of $K/k$ has $\mathrm{LU}^{\rm iso}$ if for each normal projective model $M$ there is a projective birational morphism $f \colon W \to M$, with $W$ a normal projective model, such that $c_W(\nu)$ is regular and $f$ is an isomorphism over $M \setminus Z_M(\nu)$.

Lean: `Singularity.T8LUReg.HasLUIso` and `Singularity.T8LUReg.HasLUIsoOn` (tamnd/singularity-lean#940). In Lean the isomorphism over $M \setminus Z_M(\nu)$ is stated valuation by valuation: each valuation whose center on $M$ is not in $Z_M(\nu)$ has the same local ring on $W$. The closure $Z_M(\nu)$ is `Singularity.T8LUReg.CenterSpecializes`.

Status: definition.

**Lemma 12.18.35 ($\mathrm{LU}^{\rm iso}$, $\mathrm{LU}^{\rm reg}$ and LU).** If $\nu$ has $\mathrm{LU}^{\rm iso}$, then $\nu$ has $\mathrm{LU}^{\rm reg}$. If $\nu$ has $\mathrm{LU}^{\rm reg}$, then $\nu$ has local uniformization.

Lean: `Singularity.T8LUReg.regularPreservingLU_of_hasLUIso` (the first claim), `Singularity.T8LUReg.hasLocalUniformization_of_regularPreservingLU` (the second claim) and `Singularity.T8LUReg.hasLocalUniformization_of_hasLUIso` (tamnd/singularity-lean#940). The step $Z_M(\nu) \subseteq \mathrm{Sing}\, M$ is `Singularity.T8LUReg.isRegularLocalRing_atPrime_of_le`.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it.

*Proof.* Let $M$ be a normal projective model, and let $f \colon W \to M$ be as in $\mathrm{LU}^{\rm iso}$. If $c_M(\nu)$ is regular, then $W = M$ and the identity satisfy Definition 12.18.13. Otherwise $c_M(\nu) \in \mathrm{Sing}\, M$. The set $\mathrm{Sing}\, M$ is closed (Theorem 12.3.6), so $Z_M(\nu) \subseteq \mathrm{Sing}\, M$ and $\mathrm{Reg}\, M \subseteq M \setminus Z_M(\nu)$. Over $M \setminus Z_M(\nu)$ the morphism $f$ is an isomorphism, so $f^{-1}(\mathrm{Reg}\, M)$ is isomorphic to $\mathrm{Reg}\, M$, and it is regular. So $f$ satisfies Definition 12.18.13.

For the second claim, let $M$ be any normal projective model and $f \colon W \to M$ as in $\mathrm{LU}^{\rm reg}$. Then $c_W(\nu)$ is regular, so $\mathrm{Sim}(\{\nu\})$ holds. By Theorem 12.18.5, $\mathrm{SimLU}(\{\nu\})$ holds. This is the affine form of local uniformization, which is equivalent to the plain form by Lemma 12.1.4, part 3. $\square$

**Lemma 12.18.36 (a basis inside the value semigroup).** Let $R$ be a local domain with fraction field $K$, dominated by $\mathcal{O}_\nu$. Assume that $\Gamma$ is a free abelian group of finite rank $r \ge 2$. Then $\Lambda_R$ contains a $\mathbb{Z}$-basis of $\Gamma$.

Lean: `Singularity.ValueSemigroupBasis.exists_basis_mem_of_closure_eq_top` (the form for a submonoid that generates a free abelian group of rank at least 2), `Singularity.ValueSemigroupBasis.exists_basis_mem_valueSemigroup` and `Singularity.ValueSemigroupBasis.exists_basis_mem_valueSemigroup_of_rationalRank` (tamnd/singularity-lean#940). The case $r = 1$ of Exercise 11 is `Singularity.ValueSemigroupBasis.not_exists_basis_mem_closure_two_three`.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it.

*Proof.* Since $\operatorname{Frac} R = K$, we have $\Gamma = \Lambda_R - \Lambda_R$. So there are $s_1, \dots, s_q \in \Lambda_R$ that generate $\Gamma$ as a group. Put $\Lambda_0 = \sum_j \mathbb{N} s_j \subseteq \Lambda_R$, $V = \Gamma \otimes \mathbb{R} \cong \mathbb{R}^r$ and $C = \sum_j \mathbb{R}_{\ge 0} s_j \subseteq V$. The group $\Gamma$ is a lattice in $V$, and the $s_j$ span $V$. So the cone $C$ has a nonempty interior $\operatorname{int} C$.

Step 1 (a conductor). Let $B = \{\sum_j \mu_j s_j : 0 \le \mu_j < 1\}$. It is bounded, so $B \cap \Gamma$ is finite. Each $h \in B \cap \Gamma$ is an integer combination of the $s_j$, so $h = a_h - b_h$ with $a_h, b_h \in \Lambda_0$. Put $c = \sum_{h \in B \cap \Gamma} b_h \in \Lambda_0$. Let $x \in C \cap \Gamma$, say $x = \sum_j \lambda_j s_j$ with $\lambda_j \ge 0$. Then $h = x - \sum_j \lfloor \lambda_j \rfloor s_j = \sum_j (\lambda_j - \lfloor \lambda_j \rfloor) s_j$ lies in $B \cap \Gamma$, and $c + x = \sum_j \lfloor \lambda_j \rfloor s_j + a_h + \sum_{h' \ne h} b_{h'}$ lies in $\Lambda_0$. So $c + (C \cap \Gamma) \subseteq \Lambda_0$.

Step 2 (a basis in $c + C$). Choose $g \in \operatorname{int} C \cap \Gamma$. If we divide $g$ by the greatest common divisor of its coordinates in a basis of $\Gamma$, it stays in the open cone $\operatorname{int} C$. So we can take $g$ primitive, and extend it to a basis $(g, e_2, \dots, e_r)$ of $\Gamma$. For integers $N, N' \ge 0$ put $b_i = e_i + N g$ for $i \ge 2$ and $b_1 = g + N'(b_2 + \dots + b_r)$. Each of these two changes of basis is unimodular, so $(b_1, \dots, b_r)$ is a basis of $\Gamma$. We have $b_i - c = N(g + (e_i - c)/N)$, and this lies in $\operatorname{int} C$ for $N$ large, because $\operatorname{int} C$ is an open cone that contains $g$. Then $b_2 + \dots + b_r$ lies in $\operatorname{int} C$. Here we use $r \ge 2$, so that the sum has at least one term. So $b_1 - c = N'((b_2 + \dots + b_r) + (g - c)/N')$ lies in $\operatorname{int} C$ for $N'$ large. By Step 1, each $b_i$ lies in $\Lambda_0 \subseteq \Lambda_R$. $\square$

The proof does not use the order of $\Gamma$. It uses only that $\Lambda_R$ is a submonoid that generates $\Gamma$. The lemma is false for $r = 1$ (Exercise 11). This is why the case of rational rank 1 is handled differently below.

**Lemma 12.18.37 (parameters with prescribed values).** Let $(R, \mathfrak{m})$ be a noetherian local domain of dimension $r \ge 1$ with an infinite residue field, and let $\nu$ be a valuation of finite rank that dominates $R$. Let $\eta$ be the coarsening of rank 1 of $\nu$, and assume that $\mathfrak{m}_\eta \cap R = \mathfrak{m}$. This holds if $\nu$ has rank 1, because then $\eta = \nu$. Let $\beta_1, \dots, \beta_r \in \Lambda_R \setminus \{0\}$. Then there is a system of parameters $T_1, \dots, T_r$ of $R$ with $\nu(T_i) = \beta_i$ for each $i$.

Lean: `Singularity.ParametersPrescribedValues.exists_parameters_with_values` (tamnd/singularity-lean#940). The Lean form is the case of rank 1, for a valuation with real values.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it. The note states the case of rank 1. The form with $\mathfrak{m}_\eta \cap R = \mathfrak{m}$ is from the referee report, and it has the same proof.

*Proof.* The ring $\mathcal{O}_\eta$ is the localization of $\mathcal{O}_\nu$ at its smallest nonzero prime. So $\eta K = \Gamma / \Delta$, where $\Delta$ is the largest proper convex subgroup of $\Gamma$, and the projection $\pi \colon \Gamma \to \eta K \subseteq \mathbb{R}$ preserves the order. If $\pi(\gamma) > \pi(\beta)$, then $\gamma > \beta$. For $\beta \in \Lambda_R \setminus \{0\}$ put $I_\beta = \{f \in R : \nu(f) \ge \beta\}$ and $I_\beta^+ = \{f \in R : \nu(f) > \beta\}$. These are ideals of $R$.

- $I_\beta$ is $\mathfrak{m}$-primary. It lies in $\mathfrak{m}$, because $\beta > 0$. Let $\mathfrak{m} = (f_1, \dots, f_q)$. Each $f_l$ lies in $\mathfrak{m} = \mathfrak{m}_\eta \cap R$, so $\eta(f_l) > 0$. The group $\eta K$ is archimedean, so there is $N$ with $N \min_l \eta(f_l) > \pi(\beta)$. Each $g \in \mathfrak{m}^N$ has $\pi(\nu(g)) = \eta(g) > \pi(\beta)$, so $\nu(g) > \beta$. So $\mathfrak{m}^N \subseteq I_\beta$.
- $I_\beta^+ \ne I_\beta$, because $\beta \in \Lambda_R$. And $\mathfrak{m} I_\beta \subseteq I_\beta^+$, because $\nu$ is positive on $\mathfrak{m}$.

We choose $T_1, \dots, T_r$ one by one. Assume that $T_1, \dots, T_{j-1}$ are chosen with $\nu(T_i) = \beta_i$, for some $j \le r$. Then $\dim R/(T_1, \dots, T_{j-1}) \ge r - j + 1 \ge 1$ [Mat, Theorem 13.6]. Let $\mathfrak{q}_1, \dots, \mathfrak{q}_t$ be the minimal primes of $(T_1, \dots, T_{j-1})$. None of them is $\mathfrak{m}$, because otherwise $\mathfrak{m}$ would be the only prime that contains the ideal, and the dimension would be 0. Put $I = I_{\beta_j}$, $I^+ = I_{\beta_j}^+$ and $V = I / \mathfrak{m} I$. This is a finite dimensional vector space over $R/\mathfrak{m}$. Consider the subspaces $U_0 = I^+ / \mathfrak{m} I$ and $U_l = (I \cap \mathfrak{q}_l + \mathfrak{m} I) / \mathfrak{m} I$ for $l = 1, \dots, t$.

- $U_0 \ne V$. Otherwise $I = I^+ + \mathfrak{m} I$, and Nakayama's lemma applied to $I / I^+$ gives $I = I^+$.
- $U_l \ne V$. Otherwise $I = (I \cap \mathfrak{q}_l) + \mathfrak{m} I$, and Nakayama's lemma gives $I = I \cap \mathfrak{q}_l$. Then $I \subseteq \mathfrak{q}_l$, so $\mathfrak{m} = \sqrt{I} \subseteq \mathfrak{q}_l$. This is false.

A vector space over an infinite field is not a finite union of proper subspaces. So there is $T_j \in I$ whose class avoids $U_0, U_1, \dots, U_t$. Then $\nu(T_j) \ge \beta_j$ and $T_j \notin I^+$, so $\nu(T_j) = \beta_j$. The element $T_j$ lies in no minimal prime of $(T_1, \dots, T_{j-1})$, so $\dim R/(T_1, \dots, T_j) \le \dim R/(T_1, \dots, T_{j-1}) - 1$. After $r$ steps, $\dim R/(T_1, \dots, T_r) \le 0$, so $T_1, \dots, T_r$ is a system of parameters. $\square$

**Lemma 12.18.38 (adapted coordinates and one étale element).** Let $\nu$ be an Abhyankar valuation of $K/k$ of rank 1, rational rank $r \ge 1$ and residue transcendence degree $s = n - r$. Let $T = (T_1, \dots, T_r)$ and $y = (y_1, \dots, y_s)$ be elements of $\mathcal{O}_\nu$ such that:

- (a) the values $\beta_i = \nu(T_i)$ are positive, and $\beta_1, \dots, \beta_r$ is a $\mathbb{Z}$-basis of $\Gamma$;
- (b) the residues $\theta_j \in \kappa(\nu)$ of the $y_j$ form a separating transcendence basis of $\kappa(\nu)/k$.

Put $F = k(y)$, $E = F(T) = k(y, T)$ and $\omega = \nu|_E$. Then:

1. $y, T$ are algebraically independent over $k$. The valuation $\omega$ is trivial on $F$, and on $F[T]$ it is the monomial valuation $\omega(\sum_a c_a T^a) = \min\{\beta \cdot a : c_a \ne 0\}$, with $c_a \in F$. We have $\omega E = \Gamma$ and $\kappa(\omega) = k(\theta)$.
2. $K/E$ is finite and separable.
3. There is $u \in K$ with $K = E(u)$, such that the minimal polynomial $\mu$ of $u$ over $E$ has its coefficients in $\mathcal{O}_\omega$, and $\mu'(u) \notin \mathfrak{m}_\nu$.

Lean: none.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it, with three fixes to part 3, which we have made. It uses [KK05, Theorems 2.1, 3.1 and 3.4 and Lemma 3.2] and the facts of [EP] on henselization.

*Proof.* Part 1 is [KK05, Theorem 2.1]. The values of the monomials $T^a y^b$ with distinct $a$ are distinct, and for a fixed $a$ the residues of the $y^b$ are algebraically independent. So the value of a polynomial is the least value of its monomials. A nonzero polynomial in $y$ has the value 0 by (b), so $\omega$ is trivial on $F$. The value group is $\sum_i \mathbb{Z} \beta_i = \Gamma$, and the residue field is $k(\theta)$. The field $E$ has transcendence degree $n$ over $k$, so $K/E$ is finite.

Part 2. The trivially valued field $k$ is defectless. The extension $(K/k, \nu)$ has no transcendence defect, the group $\Gamma$ is torsion free, and $\kappa(\nu)/k$ is separable because $k$ is perfect. So [KK05, Theorem 3.4] applies. Its last sentence says that its assertion (c) holds for each transcendence basis that satisfies its (a) and (b), and $T \cup y$ is such a basis. So $(K, \nu)$ lies in the absolute inertia field of $(E, \omega)$, which is a subfield of the separable closure. So $K/E$ is separable.

Part 3. Fix a separable closure $E^{\rm sep}$ of $E$ that contains $K$, and an extension $\bar\omega$ of $\nu$ to $E^{\rm sep}$. Let $\iota \colon K \to E^{\rm sep}$ be the inclusion, so that $\bar\omega \circ \iota = \nu$. Let $D \subseteq \operatorname{Gal}(E^{\rm sep}/E)$ be the decomposition group of $\bar\omega$, and $E^h$ its fixed field. This is the henselization of $(E, \omega)$ [EP, Section 5.2]. The valued field $(E, \omega)$ is a function field over $k$ without transcendence defect, so it is defectless by the Generalized Stability Theorem [KK05, Theorem 3.1], [Kuh10]. So $(E^h, \bar\omega)$ is defectless [KK05, Lemma 3.2]. Let $L = \iota(K) \cdot E^h$. This is the henselization of $(\iota(K), \bar\omega)$, by the fact $L^h = L \cdot E^h$ for algebraic $L$, recalled before Lemma 12.18.24. So $L$ has the value group $\Gamma$ and the residue field $\kappa(\nu)$. The field $E^h$ has the value group $\omega E = \Gamma$ and the residue field $k(\theta)$. So $L / E^h$ has ramification index 1 and residue degree $f = [\kappa(\nu) : k(\theta)]$, which is finite because $\kappa(\nu)$ is finitely generated over $k$ [KK05, Corollary 2.2]. By defectlessness, $[L : E^h] = f$.

The $E$-embeddings $\iota' \colon K \to E^{\rm sep}$ with $\bar\omega \circ \iota' = \nu$ are exactly the maps $\sigma \circ \iota$ with $\sigma \in D$. If $\sigma \in D$, then $\bar\omega \circ \sigma \circ \iota = \bar\omega \circ \iota = \nu$. Conversely, let $\bar\omega \circ \iota' = \nu$, and extend $\iota' \circ \iota^{-1}$ to $\tau \in \operatorname{Gal}(E^{\rm sep}/E)$. Then $\bar\omega \circ \tau$ and $\bar\omega$ agree on $\iota(K)$. By the conjugacy of extensions [EP, Theorem 3.2.15] there is $\rho \in \operatorname{Gal}(E^{\rm sep}/\iota(K))$ with $\bar\omega \circ \tau \circ \rho = \bar\omega$. Then $\sigma = \tau \rho$ lies in $D$, and $\sigma \circ \iota = \tau \circ \iota = \iota'$. The maps $\sigma \circ \iota$ with $\sigma \in D$ correspond to the $E^h$-embeddings of $L$ into $E^{\rm sep}$, so there are $[L : E^h] = f$ of them.

Let $\mathcal{V}$ be the finite set of the extensions of $\omega$ to $K$. Its members have rank 1, because $K/E$ is algebraic, so distinct members are independent. Choose $\theta_0 \in \kappa(\nu)$ as follows. If $f > 1$, let $\theta_0$ be a primitive element of the separable extension $\kappa(\nu)/k(\theta)$. If $f = 1$, let $\theta_0 \in k$. For each $\nu' \in \mathcal{V} \setminus \{\nu\}$ choose $c(\nu') \in k$, with $c(\nu') \ne \theta_0$ if $f = 1$. Choose $u_1 \in \mathcal{O}_\nu$ with the residue $\theta_0$. The approximation theorem [EP, Theorem 2.4.1] gives $u_0 \in K$ with $\nu(u_0 - u_1) > 0$ and $\nu'(u_0 - c(\nu')) > 0$ for each $\nu' \in \mathcal{V} \setminus \{\nu\}$. We make $u_0$ primitive as in the proof of Lemma 12.18.25. Choose a primitive element $z_0$ of $K/E$ and $N_0 \ge 0$ with $z = T_1^{N_0} z_0 \in \bigcap_{\nu' \in \mathcal{V}} \mathcal{O}_{\nu'}$, and put $u_N = u_0 + T_1^N z$ for $N \ge 1$. Each $\nu' \in \mathcal{V}$ has $\nu'(T_1) = \beta_1 > 0$, so $u_N$ has the same residue as $u_0$ at each $\nu' \in \mathcal{V}$. There are finitely many fields between $E$ and $K$, so $E(u_N) = E(u_{N'})$ for some $N \ne N'$. This field contains $(T_1^N - T_1^{N'}) z$, hence $z$, so it is $K$. Put $u = u_N$.

The coefficients of $\mu$ lie in $\mathcal{O}_\omega$. Indeed $u \in \mathcal{O}_{\nu'}$ for each $\nu' \in \mathcal{V}$, and $\bigcap_{\nu' \in \mathcal{V}} \mathcal{O}_{\nu'}$ is the integral closure of $\mathcal{O}_\omega$ in $K$ [EP, Theorem 3.1.3]. So the coefficients of $\mu$ are integral over $\mathcal{O}_\omega$. They lie in $E$, and $\mathcal{O}_\omega$ is integrally closed.

We show $\mu'(u) \notin \mathfrak{m}_\nu$. The roots of $\mu$ in $E^{\rm sep}$ are the elements $\iota'(u)$ for the $[K : E]$ distinct $E$-embeddings $\iota'$, and they are distinct. So $\mu'(\iota(u)) = \prod_{\iota' \ne \iota} (\iota(u) - \iota'(u))$. We take residues in the residue field of $\bar\omega$. The residue of $\iota(u)$ is $\theta_0$. Let $\iota' \ne \iota$.

- Let $\bar\omega \circ \iota' = \nu$, so $\iota' = \sigma \circ \iota$ with $\sigma \in D$. Since $K = E(u)$, an embedding is determined by its value at $u$. So the $f$ maps $\sigma \circ \iota$ give $f$ distinct elements $\sigma\iota(u)$, and these are the roots of the minimal polynomial $\mu_0$ of $\iota(u)$ over $E^h$. So $[E^h(\iota(u)) : E^h] = f$. Each $\sigma \in D$ preserves $\bar\omega$, so $\bar\omega(\sigma\iota(u)) = \bar\omega(\iota(u)) \ge 0$. The coefficients of $\mu_0$ are symmetric functions of the roots, so they lie in the valuation ring of $\bar\omega$. The reduction $\bar\mu_0$ is monic of degree $f$, and it has the root $\theta_0$, which has the degree $f$ over $k(\theta)$. So $\bar\mu_0$ is the minimal polynomial of $\theta_0$ over $k(\theta)$. It is separable, because $\kappa(\nu)/k(\theta)$ is separable. The residues of the $f$ roots of $\mu_0$ are the $f$ roots of $\bar\mu_0$, so they are pairwise distinct. So $\bar\omega(\iota(u) - \iota'(u)) = 0$.
- Let $\nu' = \bar\omega \circ \iota' \ne \nu$. Then $\nu' \in \mathcal{V} \setminus \{\nu\}$, and $\bar\omega(\iota'(u) - c(\nu')) = \nu'(u - c(\nu')) > 0$. So the residue of $\iota'(u)$ is $c(\nu') \in k$. It is not $\theta_0$: if $f > 1$, then $\theta_0 \notin k(\theta) \supseteq k$, and if $f = 1$, then $c(\nu') \ne \theta_0$ by the choice. So $\bar\omega(\iota(u) - \iota'(u)) = 0$.

So $\nu(\mu'(u)) = \bar\omega(\mu'(\iota(u))) = 0$. $\square$

For $s = 0$ the residue fields are $k$ and $f = 1$, and part 3 is Lemma 12.18.25 for one valuation.

**Lemma 12.18.39 (an $\mathfrak{m}$-primary monomial ideal with a smooth chart).** Let $F$ be a field, $A_0 \subseteq F$ a subring with $\operatorname{Frac} A_0 = F$, and $T = (T_1, \dots, T_r)$ indeterminates. Let $\omega$ be the monomial valuation of $F(T)$, trivial on $F$, with a weight vector $\beta \in \mathbb{R}^r_{>0}$ whose coordinates are $\mathbb{Q}$-linearly independent. Let $S \subseteq \mathcal{O}_\omega$ be finite. Then there are a $\mathbb{Z}$-basis $d_1, \dots, d_r$ of $\mathbb{Z}^r$, a vector $m \in \mathbb{N}^r \setminus \{0\}$ and an integer $N \ge 1$ with these properties, for the monomial ideal $\mathcal{J}_0 = (T^m, T^{m + d_1}, \dots, T^{m + d_r}, T_1^N, \dots, T_r^N)$ and the Laurent monomials $T'_k = T^{d_k}$.

1. All the listed exponents lie in $\mathbb{N}^r$. So $\mathcal{J}_0$ is an ideal of $A_0[T]$, and it contains $T_1^N, \dots, T_r^N$.
2. $A_0[T][\mathcal{J}_0 / T^m] = A_0[T'_1, \dots, T'_r]$, and $T'_1, \dots, T'_r$ are algebraically independent over $F$. Each $T_i$ is a monomial in $T'$ with exponents in $\mathbb{N}$.
3. $\omega(T'_k) > 0$ for each $k$, and $\omega(g) > \omega(T^m)$ for each listed generator $g \ne T^m$.
4. $S \subseteq D$, where $D = F[T']_{(T')}$ is the local ring of $F[T']$ at the prime $(T'_1, \dots, T'_r)$.

Lean: none.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it. It uses one regular cone, not a whole fan.

*Proof.* Write each $z \in S$ as $g_z / h_z$ with $g_z, h_z \in F[T]$, and let $G$ be the set of these polynomials. By the $\mathbb{Q}$-independence, $\beta \cdot a = \beta \cdot b$ for $a, b \in \mathbb{Z}^r$ forces $a = b$. So each nonzero $g \in F[T]$ has a unique exponent $a(g)$ of least weight. Let $\Omega$ be the set of the $v \in \mathbb{R}^r_{>0}$ with $v \cdot (b - a(g)) > 0$ for each $g \in G$ and each $b \in \operatorname{supp}(g) \setminus \{a(g)\}$, and with $v \cdot e(z) > 0$ for each $z \in S$ such that $e(z) = a(g_z) - a(h_z)$ is not 0. We have $\beta \cdot e(z) = \omega(z) \ge 0$, and this is not 0 if $e(z) \ne 0$. So $\Omega$ is an open convex cone that contains $\beta$. This is the cone of Lemma 12.18.21 for one valuation.

Choose a rational simplicial cone $\tau_0$ of dimension $r$ with $\beta$ in its interior and $\tau_0 \setminus \{0\} \subseteq \Omega$. This is possible, because the rational points are dense. The cone $\tau_0$ has a regular refinement [CLS, Theorem 11.1.9]. Its maximal cones have dimension $r$ and cover $\tau_0$. We need only one of them: a regular cone $\tau = \operatorname{cone}(c_1, \dots, c_r) \subseteq \tau_0$ that contains $\beta$, with $(c_j)$ a $\mathbb{Z}$-basis of $\mathbb{Z}^r$. Let $(d_k)$ be the dual basis. Then $\tau^\vee \cap \mathbb{Z}^r = \bigoplus_k \mathbb{N} d_k$. Since $\tau \setminus \{0\} \subseteq \mathbb{R}^r_{>0}$, each standard vector $e_i$ lies in $\tau^\vee$. The set of the unit vectors in $\tau$ is compact, so there is $\varepsilon > 0$ with $v_i \ge \varepsilon |v|$ for each $v \in \tau$ and each $i$.

Choose $m = (L, \dots, L)$ with $L \ge 1$ and $L \ge |d_{k,i}|$ for all $k$ and $i$. Then $m \in \mathbb{N}^r \setminus \{0\}$ and $m + d_k \in \mathbb{N}^r$. Choose $N > |m| / \varepsilon$. For $v \in \tau \setminus \{0\}$ we have $N v_i - m \cdot v \ge (N \varepsilon - |m|) |v| > 0$. So $N e_i - m \in \tau^\vee \setminus \{0\}$. This gives part 1.

Part 2. The ring $A_0[T][\mathcal{J}_0 / T^m]$ is generated over $A_0[T]$ by the monomials $T^{d_k}$ and $T^{N e_i - m}$. All the exponents $d_k$, $N e_i - m$ and $e_i$ lie in $\tau^\vee \cap \mathbb{Z}^r = \bigoplus_k \mathbb{N} d_k$. So the ring lies in $A_0[T']$, and it contains the generators $T'_k = T^{d_k}$ of $A_0[T']$. The $T'_k$ are algebraically independent, because $(d_k)$ is a basis of $\mathbb{Z}^r$, so distinct monomials in $T'$ are distinct monomials in $T^{\pm 1}$. The last claim holds because $e_i \in \bigoplus_k \mathbb{N} d_k$.

Part 3. For $0 \ne d \in \tau^\vee \cap \mathbb{Z}^r$ we have $\beta \cdot d \ge 0$, because $\beta \in \tau$, and $\beta \cdot d \ne 0$ by the $\mathbb{Q}$-independence. Apply this to $d_k$, to $(m + d_k) - m = d_k$ and to $N e_i - m$.

Part 4. Each $0 \ne d \in \tau^\vee \cap \mathbb{Z}^r$ is $\sum_k n_k d_k$ with $n_k \in \mathbb{N}$, not all 0, so $T^d \in (T') F[T']$. Let $g = \sum_b c_b T^b \in G$. Then $g = T^{a(g)} (c_{a(g)} + \sum_{b \ne a(g)} c_b T^{b - a(g)})$, and $b - a(g) \in \tau^\vee \setminus \{0\}$, because $\tau \setminus \{0\} \subseteq \Omega$. So $g = T^{a(g)} \epsilon_g$ with $\epsilon_g \in F[T'] \setminus (T')$, a unit of $D$. Hence $z = g_z / h_z = T^{e(z)} \epsilon_{g_z} / \epsilon_{h_z}$. The vector $e(z)$ is 0 or positive on $\tau \setminus \{0\}$, so $T^{e(z)} \in F[T']$ and $z \in D$. $\square$

**Lemma 12.18.40 (blowups supported on a closed set).** Let $X$ be a normal projective variety over $k$, $Y \subseteq X$ a closed set, $U = \operatorname{Spec} C \subseteq X$ an affine open set, and $J \subseteq C$ a nonzero ideal with $V(J) \subseteq Y \cap U$.

1. There is a coherent ideal $\mathcal{J} \subseteq \mathcal{O}_X$ with $\mathcal{J}|_U = \tilde J$ and $V(\mathcal{J}) \subseteq Y$.
2. Let $X' = \operatorname{Bl}_{\mathcal{J}} X$, and let $W$ be the normalization of $X'$. Then $W$ is a normal projective variety, $W \to X$ is birational, and it is an isomorphism over $X \setminus Y$.
3. Let $J = (g_0, \dots, g_t)$, and let $\nu$ be a valuation with a center in $U$, so that $C \subseteq \mathcal{O}_\nu$, such that $\nu(g_0) \le \nu(g_i)$ for each $i$. Then the center of $\nu$ on $X'$ lies in the chart $\operatorname{Spec} C[J/g_0]$, and $C[J/g_0] = C[g_1/g_0, \dots, g_t/g_0] \subseteq \mathcal{O}_\nu$. Let $Q = \mathfrak{m}_\nu \cap C[J/g_0]$, $S = C[J/g_0]_Q$, and let $\bar S$ be the integral closure of $S$ in $K$. Then $\mathcal{O}_{W, c_W(\nu)} = \bar S_{\mathfrak{m}_\nu \cap \bar S}$.

Lean: none.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it.

*Proof.* Part 1. There is a coherent ideal $\mathcal{J}_1 \subseteq \mathcal{O}_X$ with $\mathcal{J}_1|_U = \tilde J$ [Har, Chapter II, Exercise 5.15]. Let $\mathcal{I}_Y$ be the ideal of $Y$ with the reduced structure. On $U$, $V(J) \subseteq Y \cap U$ gives $\mathcal{I}_Y|_U \subseteq \sqrt{\tilde J}$. The ring $C$ is noetherian, so $\mathcal{I}_Y^N|_U \subseteq \tilde J$ for some $N$. Put $\mathcal{J} = \mathcal{J}_1 + \mathcal{I}_Y^N$. Then $\mathcal{J}|_U = \tilde J$ and $V(\mathcal{J}) = V(\mathcal{J}_1) \cap Y \subseteq Y$.

Part 2. The blowup of a nonzero coherent ideal on a variety is a variety, and the morphism to the variety is projective and birational [Har, Chapter II, Proposition 7.16]. It is an isomorphism over the complement of $V(\mathcal{J})$ [Har, Chapter II, Proposition 7.13]. So $X'$ is projective, and $X' \to X$ is an isomorphism over $X \setminus Y$. The normalization is finite [Har, Chapter I, Theorem 3.9A], so $W$ is projective. The open set of $X'$ over $X \setminus Y$ is isomorphic to $X \setminus Y$, which is normal, so the normalization is an isomorphism over it.

Part 3. Over $U$ the blowup is covered by the charts $\operatorname{Spec} C[J/g_i]$. Since $C \subseteq \mathcal{O}_\nu$ and $\nu(g_i / g_0) \ge 0$, we have $C[J/g_0] \subseteq \mathcal{O}_\nu$. So $\nu$ has a center on this chart, and this is its center on $X'$ (Proposition 12.2.5). Over the chart, the normalization is $\operatorname{Spec} C^*$, where $C^*$ is the integral closure of $C[J/g_0]$ in $K$. The center of $\nu$ on $W$ maps to the center on $X'$, so it is the prime $\mathfrak{m}_\nu \cap C^*$ of $C^*$. Integral closure commutes with localization, so $C^*_{\mathfrak{m}_\nu \cap C^*} = \bar S_{\mathfrak{m}_\nu \cap \bar S}$. $\square$

**Theorem 12.18.41 ($\mathrm{LU}^{\rm iso}$ for rank 1 and rational rank 4).** Let $\nu$ be a valuation of $K/k$ of rank 1 and rational rank 4. Let $M$ be a normal projective model and $x = c_M(\nu)$. Then $x$ is a closed point, and there are a system of parameters $T = (T_1, \dots, T_4)$ of $\mathcal{O}_{M,x}$ and a coherent ideal $\mathcal{J}$ with $V(\mathcal{J}) \subseteq \{x\}$, with these properties. Let $W$ be the normalization of $\operatorname{Bl}_{\mathcal{J}} M$, and $f \colon W \to M$ the morphism.

1. $W$ is a normal projective model, $f$ is projective and birational, and $f$ is an isomorphism over $M \setminus \{x\}$.
2. $c_W(\nu)$ is a regular closed point. Its local ring is a localization of a standard étale algebra over the regular local ring $k[T'_1, \dots, T'_4]_{(T')}$, where the $T'_k$ are Laurent monomials in $T$.

So $\nu$ has $\mathrm{LU}^{\rm iso}$ and $\mathrm{LU}^{\rm reg}$.

Lean: none.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it, including the step with Zariski's Main Theorem. The result is new in this handbook. No outside expert has read it yet.

*Proof.* By the inequality of Abhyankar [Abh56], $\kappa(\nu)$ is algebraic over $k$, so $\kappa(\nu) = k$ and $\nu$ is Abhyankar. The group $\Gamma$ is finitely generated [KK05, Corollary 2.2] and torsion free of rational rank 4, so $\Gamma \cong \mathbb{Z}^4$. The residue field $\kappa(x)$ embeds into $\kappa(\nu) = k$ over $k$, so $x$ is a closed point, and $R = \mathcal{O}_{M,x}$ has dimension 4.

Step 1 (coordinates in $R$). By Lemma 12.18.36 there is a $\mathbb{Z}$-basis $\beta_1, \dots, \beta_4$ of $\Gamma$ inside $\Lambda_R$. All $\beta_i$ are positive, because $\mathcal{O}_\nu$ dominates $R$. By Lemma 12.18.37 there is a system of parameters $T_1, \dots, T_4$ of $R$ with $\nu(T_i) = \beta_i$. So (a) of Lemma 12.18.38 holds, with $s = 0$ and $F = k$. Let $E = k(T)$ and $\omega = \nu|_E$, and let $u$ and $\mu$ be as in Lemma 12.18.38, part 3. The $\beta_i$ are $\mathbb{Q}$-independent real numbers, because they form a basis of a group of rational rank 4.

Step 2 (the toric data). Apply Lemma 12.18.39 with $F = A_0 = k$, the weight $\beta$, and $S$ the set of the coefficients of $\mu$, which lies in $\mathcal{O}_\omega$. We get $\mathcal{J}_0 \subseteq k[T]$, the monomials $T'$ and $D = k[T']_{(T')}$, which contains the coefficients of $\mu$.

Step 3 (the ideal on $M$). Choose an affine open set $U = \operatorname{Spec} C$ that contains $x$, with $T_i \in C$. The closed set $V(T) \cap U$ has finitely many irreducible components. Those through $x$ correspond to the minimal primes of $R/(T)R$. This ring is Artinian, so its only prime is the maximal ideal, and $\{x\}$ is a component. Replace $U$ by a basic open set that contains $x$ and does not meet the other components. Then $V(T) \cap U = \{x\}$. Let $J = \mathcal{J}_0 C$. It contains $T_1^N, \dots, T_4^N$, so $V(J) \subseteq V(T) \cap U = \{x\}$. Lemma 12.18.40, part 1, with $Y = \{x\}$, gives $\mathcal{J}$, and part 2 gives part 1 of the theorem.

Step 4 (the center). We have $C \subseteq R \subseteq \mathcal{O}_\nu$. By Lemma 12.18.39, part 3, $T^m$ has the least value among the generators of $J$. The computation of Lemma 12.18.39, part 2, done in $K$, gives $C[J/T^m] = C[T']$. By Lemma 12.18.40, part 3, the center of $\nu$ on $\operatorname{Bl}_{\mathcal{J}} M$ lies in the chart $\operatorname{Spec} C[T']$. Let $Q = \mathfrak{m}_\nu \cap C[T']$ and $S = C[T']_Q$. Then $\mathcal{O}_{W, c_W(\nu)} = \bar S_{\mathfrak{m}_\nu \cap \bar S}$.

Step 5 (the étale local ring). First, $D \subseteq S$. An element of $k[T'] \setminus (T')$ is a nonzero constant plus an element of $(T')$, and $\nu(T'_k) > 0$, so it has the value 0 and is not in $Q$. Let $E' = D[u]_{\mathfrak{m}_\nu \cap D[u]}$.

- $E'$ is regular of dimension 4. The polynomial $\mu$ is monic with coefficients in $D$, of degree $[K : E]$, and $1, u, \dots, u^{\deg \mu - 1}$ are linearly independent over $E$. So $D[X]/(\mu) \to D[u]$ is an isomorphism. The maximal ideal of $D$ is $\mathfrak{m}_\nu \cap D$, and $\mu'(u) \notin \mathfrak{m}_\nu$. So $E'$ is the localization of the standard étale $D$-algebra $(D[X]/(\mu))_{\mu'}$ [Stacks, Tag 00UB] at a prime over the maximal ideal of $D$. The local map $D \to E'$ is flat, and its closed fibre is a field. So $E'$ is regular [Mat, Theorem 23.7], of dimension $\dim D = 4$ [Mat, Theorem 15.1]. So $E'$ is a normal domain with the fraction field $E(u) = K$, and its maximal ideal is $\mathfrak{m}_\nu \cap E'$.
- $E' \subseteq \bar S_{\mathfrak{m}_\nu \cap \bar S}$. The element $u$ is integral over $D \subseteq S$, so $D[u] \subseteq \bar S$, and the elements of $D[u] \setminus \mathfrak{m}_\nu$ are units of $\bar S_{\mathfrak{m}_\nu \cap \bar S}$.
- $\bar S_{\mathfrak{m}_\nu \cap \bar S} \subseteq E'$. The map $k[T] \to C$ is of finite type. The point $x$ lies over the maximal ideal $(T)$ of $k[T]$, and $C_x / (T) C_x = R/(T)R$ has dimension 0. So $k[T] \to C$ is quasi-finite at $x$ [Stacks, Tag 00PK]. Let $C'$ be the integral closure of $k[T]$ in $C$. By Zariski's Main Theorem in the algebraic form [Stacks, Tag 00Q9], there is $g \in C'$ with $g \notin x$ and $C'_g = C_g$. The elements of $C'$ are integral over $k[T]$, and $k[T] \subseteq k[T'] \subseteq D \subseteq E'$ by Lemma 12.18.39, part 2. The ring $E'$ is integrally closed in $K$, so $C' \subseteq E'$. The element $g$ is not in $x = \mathfrak{m}_\nu \cap C$, so $\nu(g) = 0$, and $g$ is a unit of $E'$. So $C \subseteq C_g = C'_g \subseteq E'$. Then $C[T'] \subseteq E'$, and the elements of $C[T'] \setminus Q$ have the value 0, so they are units of $E'$. So $S \subseteq E'$. Then $\bar S \subseteq E'$, because $E'$ is integrally closed, and the elements of $\bar S \setminus \mathfrak{m}_\nu$ are units of $E'$. So $\bar S_{\mathfrak{m}_\nu \cap \bar S} \subseteq E'$.

So $\mathcal{O}_{W, c_W(\nu)} = E'$. It is regular, and its residue field lies in $\kappa(\nu) = k$, so $c_W(\nu)$ is a closed point. This gives part 2. The isomorphism of part 1 is over $M \setminus \{x\} = M \setminus Z_M(\nu)$, so $\nu$ has $\mathrm{LU}^{\rm iso}$, and Lemma 12.18.35 gives $\mathrm{LU}^{\rm reg}$. $\square$

The number 4 is used only through $\dim R = 4 \ge 2$, for Lemma 12.18.36. The same proof works for valuations of rank 1 whose rational rank is the transcendence degree $n \ge 2$, in each dimension.

**Remark 12.18.42 (comparison with [KK05]).** The proof of [KK05, Theorem 1.1] has three steps. It chooses a transcendence basis $T \subseteq \mathcal{O}_\nu$ that satisfies (a) and (b) of [KK05, Theorem 3.4]. It does a toric step on an affine space, with new monomial coordinates [KK05, Theorem 4.1 and Lemma 4.2]. It lifts the result along a standard étale algebra $B[x]_{g(x)}$ [KK05, Lemma 5.1].

1. As written, these steps do not give a modification of a given model $M$. The elements of $T$ are arbitrary elements of $\mathcal{O}_\nu$, and the model is built on an affine space. To compare it with $M$ one passes to a normalized join, and we see no reason why the join should be an isomorphism over $\mathrm{Reg}\, M$. This is a heuristic, not a theorem.
2. Theorem 12.18.41 changes three things.
   - (i) $T$ is a system of parameters of $\mathcal{O}_{M,x}$ whose values form a basis of $\Gamma$ (Lemmas 12.18.36 and 12.18.37). The last sentence of [KK05, Theorem 3.4] allows each transcendence basis with (a) and (b), so the valuation theory is unchanged. The new point is that $k[T] \to \mathcal{O}_{M,x}$ is quasi-finite, so Zariski's Main Theorem applies.
   - (ii) The toric step is done only in the chart that contains the center, and this chart comes from the blowup of one $\mathfrak{m}_x$-primary monomial ideal (Lemma 12.18.39). The powers $T_i^N$ make the ideal supported at $x$.
   - (iii) Normalization replaces the step that adjoins $u$ and inverts $\mu'(u)$. Normalization changes nothing over the normal locus, and Zariski's Main Theorem shows that at the center it gives exactly the étale local ring $D[u]_{\mathfrak{m}_\nu}$.
3. Step (i) needs the valuation ideals of $\mathcal{O}_{M,x}$ to be $\mathfrak{m}_x$-primary. This holds exactly when the coarsening of rank 1 of $\nu$ is centered at $x$ (the proof of Lemma 12.18.37). It is automatic in rank 1, and it fails in higher rank when that coarsening has a center of positive dimension (Remark 12.18.48).

**Theorem 12.18.43 ($\mathrm{LU}^{\rm iso}$ for each Abhyankar valuation of rank 1).** Let $\nu$ be an Abhyankar valuation of $K/k$ of rank 1, rational rank $r \ge 1$ and residue transcendence degree $s = 4 - r$. Then $\nu$ has $\mathrm{LU}^{\rm iso}$: for each normal projective model $M$ there is a projective birational morphism $f \colon W \to M$, with $W$ a normal projective model, such that $c_W(\nu)$ is regular and $f$ is an isomorphism over $M \setminus Z_M(\nu)$. So $\nu$ has $\mathrm{LU}^{\rm reg}$.

Lean: the statement is `Singularity.T8LUReg.LUIsoRankOneAbhyankar` (tamnd/singularity-lean#940), with `Singularity.T8LUReg.IsRankOneAbhyankar`. It is an open Prop in Lean: the library does not prove it.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it. The result is new in this handbook. No outside expert has read it yet.

*Proof.* Let $z = c_M(\nu)$, $Z = Z_M(\nu)$ and $R = \mathcal{O}_{M,z}$.

Step 0 (a large residue field). The field $\kappa(\nu)$ is finitely generated over $k$ [KK05, Corollary 2.2], and $k$ is perfect. So $\kappa(\nu)$ has a separating transcendence basis $\theta_1, \dots, \theta_s$ over $k$. Choose $b, a_1, \dots, a_s \in R$ with $b \ne 0$, such that $y_j = a_j / b$ lies in $\mathcal{O}_\nu$ and has the residue $\theta_j$. This is possible, because $K = \operatorname{Frac} R$: take any lifts of the $\theta_j$ and a common denominator. Choose an affine open set $U = \operatorname{Spec} C$ that contains $z$, with $b, a_j \in C$. Let $I = \mathfrak{m}_\nu \cap C$. This is the prime of $Z \cap U$. Let $h_1, \dots, h_q$ be generators of $I$. They have positive values. The group $\Gamma$ is archimedean, so there is $N$ with $N \min_l \nu(h_l) \ge \nu(b)$. Put $J = (b, a_1, \dots, a_s) + I^N$. Then $V(J) \subseteq V(I) = Z \cap U$. The generators of $J$ are $b$, the $a_j$ and the monomials $h^\alpha$ with $|\alpha| = N$, and $b$ has the least value among them: $\nu(a_j) = \nu(b) + \nu(y_j) \ge \nu(b)$ and $\nu(h^\alpha) \ge N \min_l \nu(h_l) \ge \nu(b)$. Lemma 12.18.40 gives $f_0 \colon W_0 \to M$, with $W_0$ a normal projective model, an isomorphism over $M \setminus Z$. Let $x_0 = c_{W_0}(\nu)$ and $R_0 = \mathcal{O}_{W_0, x_0}$. By Lemma 12.18.40, part 3, $R_0$ contains $C[J/b]$, which contains the $y_j$. So $\kappa(x_0) \supseteq k(\theta)$. Since $\kappa(x_0) \subseteq \kappa(\nu)$, we get $\operatorname{trdeg}_k \kappa(x_0) = s$, and $\kappa(\nu)/\kappa(x_0)$ is finite. By the dimension formula [Mat, Theorem 15.6], $\dim R_0 = 4 - s = r$. A nonzero polynomial $g(y) \in k[y]$ has the residue $g(\theta) \ne 0$, so it lies in $R_0 \setminus \mathfrak{m}_\nu$ and is a unit of $R_0$. So $F = k(y) \subseteq R_0$.

If $r = 1$, then $R_0$ is a normal noetherian local domain of dimension 1, hence a discrete valuation ring, hence regular. Take $W = W_0$. From now on let $r \ge 2$.

Steps 1 to 5 over $W_0$. We run the proof of Theorem 12.18.41 with $W_0$, $x_0$ and $R_0$ in place of $M$, $x$ and $R$. These are the changes.

- Step 1. $\Gamma \cong \mathbb{Z}^r$ with $r \ge 2$ [KK05, Corollary 2.2]. Lemma 12.18.36 gives a basis $\beta_1, \dots, \beta_r$ of $\Gamma$ in $\Lambda_{R_0}$. The field $\kappa(x_0) \supseteq k$ is infinite, so Lemma 12.18.37 gives a system of parameters $T_1, \dots, T_r$ of $R_0$ with $\nu(T_i) = \beta_i$. Then $T$ and $y$ satisfy (a) and (b) of Lemma 12.18.38. Let $E = k(y, T)$, $\omega = \nu|_E$, and let $u$ and $\mu$ be as in Lemma 12.18.38, part 3.
- Step 2. Apply Lemma 12.18.39 with $A_0 = k[y]$, $F = k(y)$, the weight $\beta$, and $S$ the set of the coefficients of $\mu$. By Lemma 12.18.38, part 1, $\omega$ is the monomial valuation of $F(T)$ that is trivial on $F$. The ring $D = F[T']_{(T')}$ is regular of dimension $r$, and it contains the coefficients of $\mu$.
- Step 3. Choose an affine open set $U_0 = \operatorname{Spec} C_0$ of $W_0$ that contains $x_0$, with $y_j, T_i \in C_0$. The ring $R_0/(T)R_0$ is Artinian, so the only component of $V(T) \cap U_0$ through $x_0$ is the closure of $x_0$ in $U_0$. After we shrink $U_0$ as in Step 3 of Theorem 12.18.41, $V(T) \cap U_0 = Z_{W_0}(\nu) \cap U_0$. Lemma 12.18.40, with $X = W_0$, $Y = Z_{W_0}(\nu)$ and $J_0 = \mathcal{J}_0 C_0$, gives $g \colon W \to W_0$, an isomorphism over $W_0 \setminus Z_{W_0}(\nu)$.
- Step 4 is unchanged, with the chart $C_0[T']$ and $S = C_0[T']_Q$.
- Step 5. $D \subseteq S$: we have $R_0 \subseteq S$, so $F \subseteq S$, and an element of $F[T'] \setminus (T')$ is a nonzero element of $F$ plus an element of $(T')$, so it has the value 0. The ring $E' = D[u]_{\mathfrak{m}_\nu \cap D[u]}$ is a localization of a standard étale $D$-algebra by Lemma 12.18.38, part 3, so it is regular of dimension $r$. For Zariski's Main Theorem, use $k[y, T] \to C_0$. By Lemma 12.18.38, part 1, an element of $k[y, T]$ has a positive value exactly when its part free of $T$ vanishes. So $x_0$ lies over the prime $P_0 = (T)$ of $k[y, T]$. We have $\kappa(P_0) = k(y)$, and $\kappa(x_0)$ is finite over $k(\theta)$, the image of $k(y)$. The ring $(C_0)_{x_0} / P_0 (C_0)_{x_0} = R_0/(T)R_0$ has dimension 0. So the map is quasi-finite at $x_0$ [Stacks, Tag 00PK]. The rest is unchanged: the integral closure of $k[y, T]$ in $C_0$ lies in $E'$, because $k[y, T] \subseteq D \subseteq E'$.

So $\mathcal{O}_{W, c_W(\nu)} = E'$ is regular. The composite $f = f_0 \circ g$ is projective and birational. Since $f_0(x_0) = z$ and $f_0$ is continuous, $f_0(Z_{W_0}(\nu)) \subseteq Z$. So $f_0^{-1}(M \setminus Z) \subseteq W_0 \setminus Z_{W_0}(\nu)$, and $g$ is an isomorphism over it. So $f$ is an isomorphism over $M \setminus Z$. Lemma 12.18.35 gives $\mathrm{LU}^{\rm reg}$. $\square$

Step 0 alone is a form with one blowup of the lemma of Zariski for Abhyankar valuations of rank 1: one blowup of an ideal supported on $Z_M(\nu)$, followed by normalization, makes the dimension of the local ring at the center equal to the rational rank.

**Corollary 12.18.44 (divisorial valuations by one blowup).** Let $d$ be a divisorial valuation of $K/k$ and $M$ a normal projective model. Then there is a projective birational morphism $f \colon W \to M$, with $W$ a normal projective model, such that $\mathcal{O}_{W, c_W(d)} = \mathcal{O}_d$ and $f$ is an isomorphism over $M \setminus Z_M(d)$. So $d$ has $\mathrm{LU}^{\rm iso}$.

Lean: none.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it. It is a second proof of Proposition 12.18.14, not a new result.

*Proof.* A divisorial valuation is an Abhyankar valuation of rank 1, rational rank 1 and residue transcendence degree 3. Apply Theorem 12.18.43 with $r = 1$. The proof ends after Step 0, with one blowup and one normalization. The ring $\mathcal{O}_{W, c_W(d)}$ is a discrete valuation ring dominated by $\mathcal{O}_d$. A valuation ring is maximal for domination, so $\mathcal{O}_{W, c_W(d)} = \mathcal{O}_d$. $\square$

### Finite sets and Problem 12.18.33

**Theorem 12.18.45 (one valuation with LU and finitely many Abhyankar valuations of rank 1).** Let $N_0 = \{\nu_0\} \cup N_1 \cup N_2$ be a finite set of valuations of $K/k$, where:

- $\nu_0$ has local uniformization, for example $\nu_0$ is an Abhyankar valuation of any rank (Volume 5, Theorem 2.2.1, which is [KK05, Theorem 1.1]; here $\kappa(\nu_0)/k$ is separable because $k$ is perfect);
- each member of $N_1$ is an Abhyankar valuation of rank 1, of any rational rank and any residue transcendence degree, for example a divisorial valuation;
- each member of $N_2$ is a coarsening of a member of $\{\nu_0\} \cup N_1$.

Then $\mathrm{Sim}(N_0)$ and $\mathrm{SimLU}(N_0)$ hold. So $\mathrm{Fund}_4(N'_0)$ holds for each pair $(V_0, V_1)$ of normal projective models and each $N'_0 \subseteq N_0 \cap N(V_0, V_1)$.

Lean: `Singularity.T8LUReg.simultaneous_of_regularPreservingLU_of_le` (the form with $\mathrm{LU}^{\rm reg}$ of the members of $N_1$ as a hypothesis), `Singularity.T8LUReg.simultaneous_of_luIsoRankOneAbhyankar`, `Singularity.T8LUReg.simultaneous_of_luIsoRankOneAbhyankar_of_isAbhyankarValuation` (the case where $\nu_0$ is an Abhyankar valuation), `Singularity.T8LUReg.fundamentalOnProjective_of_luIsoRankOneAbhyankar` and `Singularity.T8LUReg.hasSimultaneousLocalUniformization_of_luIsoRankOneAbhyankar` (tamnd/singularity-lean#940). The members of $N_2$ are added by `Singularity.T8LUReg.Simultaneous.union_of_le`, and the step with Theorem 12.18.15 is `Singularity.T8FiniteFundamental.simultaneous_of_regularPreservingLU` (tamnd/singularity-lean#930). The last four results assume `Singularity.T8LUReg.LUIsoRankOneAbhyankar`, so in Lean the theorem is conditional on Theorem 12.18.43.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it.

*Proof.* By Theorem 12.18.43 and Lemma 12.18.35, each member of $N_1$ has $\mathrm{LU}^{\rm reg}$. Theorem 12.18.15 gives $\mathrm{Sim}(\{\nu_0\} \cup N_1)$. Proposition 12.18.8 adds the members of $N_2$, one at a time, and gives $\mathrm{Sim}(N_0)$. Theorem 12.18.5 gives $\mathrm{SimLU}(N_0)$, and Proposition 12.18.2 gives the last claim. $\square$

This contains the $\mathrm{Sim}$ part of Theorem 12.18.27, because a valuation of rank 1 and rational rank 4 is an Abhyankar valuation of rank 1, and it contains Proposition 12.18.9 for finitely many divisorial valuations. It adds each rational rank, each residue transcendence degree and one valuation with local uniformization. It does not need the common étale element of Lemma 12.18.25: the valuations are treated one at a time, and each step keeps the earlier regular centers. A coarsening of a valuation of rank 1 is trivial or the valuation itself, so $N_2$ matters only for $\nu_0$.

**Theorem 12.18.46 (Problem 12.18.33 is solved).** Let $\nu_1$, $\nu_2$, $y$ and $\bar u$ be as in Problem 12.18.33, and let $d = \mathrm{ord}_{y_4}$. Then $\mathrm{Sim}(\{\nu_1, \nu_2, d\})$ and $\mathrm{SimLU}(\{\nu_1, \nu_2, d\})$ hold. In particular $\mathrm{Sim}(\{\nu_1, \nu_2\})$ holds, and $\mathrm{Fund}_4(N'_0)$ holds for each pair $(V_0, V_1)$ of normal projective models and each $N'_0 \subseteq \{\nu_1, \nu_2, d\} \cap N(V_0, V_1)$.

Lean: none.

Status: proved in the research note on $\mathrm{LU}^{\rm reg}$; one referee has checked it.

*Proof.* We first collect the facts on $\nu_2$. We have $k(y) = k(x) = K$, and $\mathcal{O}_d = k[y]_{(y_4)}$. The valuation $d$ is divisorial, with the value group $\mathbb{Z}$ and the residue field $k(y_1, y_2, y_3)$. On $k[y]$ its residue map is $g \mapsto g(y_1, y_2, y_3, 0)$. The ring of $\nu_2$ is $\mathcal{O}_{\nu_2} = \{g \in \mathcal{O}_d : \bar g \in \mathcal{O}_{\bar u}\}$. For $g = \sum_{a \ge a_0} g_a(y_1, y_2, y_3) y_4^a \in k[y]$ with $g_{a_0} \ne 0$ we have $\nu_2(g) = (a_0, \bar u(g_{a_0}))$, in $\mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt6 + \mathbb{Z}\sqrt7)$ with the lexicographic order. In $x$ this gives $\nu_2(x_4) = (1, 0)$, $\nu_2(x_1) = (0, 1)$, $\nu_2(x_2 + x_1) = (0, \sqrt6)$ and $\nu_2(x_3) = (0, \sqrt7)$. The numbers $1, \sqrt6, \sqrt7$ are $\mathbb{Q}$-independent. So $\nu_2$ has rank 2, rational rank 4 and the residue field $k$, and it is Abhyankar. Its only proper nontrivial coarsening is $d$, because $\mathcal{O}_{\nu_2} \subseteq \mathcal{O}_d$ and the rank is 2. By Volume 5, Theorem 2.2.1 [KK05, Theorem 1.1], $\nu_2$ has local uniformization. The valuation $\nu_1$ has rank 1 and rational rank 4, so it is an Abhyankar valuation of rank 1. Theorem 12.18.45 with $\nu_0 = \nu_2$, $N_1 = \{\nu_1\}$ and $N_2 = \{d\}$ gives the claims.

In explicit terms, let $M$ be a normal projective model.

1. Local uniformization of $\nu_2$ gives a projective birational morphism $W_1 \to M$, with $W_1$ a normal projective model and $c_{W_1}(\nu_2)$ regular (Theorem 12.18.5 for $\{\nu_2\}$).
2. $\mathcal{O}_{\nu_2} \subseteq \mathcal{O}_d$, so $c_{W_1}(d)$ is a generization of $c_{W_1}(\nu_2)$, and it is regular (Proposition 12.18.8).
3. If $c_{W_1}(\nu_1)$ is regular, take $W = W_1$. Otherwise apply Theorem 12.18.41 to $\nu_1$ on $W_1$. The morphism $W \to W_1$ is an isomorphism over $W_1 \setminus \{c_{W_1}(\nu_1)\}$. This open set contains the regular points $c_{W_1}(\nu_2)$ and $c_{W_1}(d)$, because $c_{W_1}(\nu_1)$ is singular. So the centers of $\nu_2$ and $d$ on $W$ are regular, and $c_W(\nu_1)$ is regular by Theorem 12.18.41. It does no harm that $c_{W_1}(d)$ need not be a closed point, and that its closure can contain $c_{W_1}(\nu_1)$. $\square$

The proof goes around the gap (G1) of Conjecture 12.18.32. It needs no common toric step for $\nu_1$ and $\nu_2$, and it uses only that one of the two valuations is an Abhyankar valuation of rank 1. The order of the steps, first $\nu_2$ and then $\nu_1$, is forced for this method, because $\nu_2$ is not known to have $\mathrm{LU}^{\rm reg}$. The gaps (G1) and (G2) are still there for two valuations of rank at least 2 (Problem 12.18.50).

### A worked example of Theorem 12.18.41

**Example 12.18.47 (a singular center).** Let $C = k[a, b, c, e, t]/(ae - bc)$. This is the ring of Example 12.18.12 with new names. It is a normal domain of dimension 4, and its singular locus is the line $a = b = c = e = 0$. Let $M$ be a normal projective model that contains $\operatorname{Spec} C$ as an open set, for example the normalization of the closure of $\operatorname{Spec} C$ in $\mathbb{P}^5_k$. Put $a = z_1$, $b = z_1 z_3$, $c = z_2$, $e = z_2 z_3$ and $t = z_4$. Then $K = k(z_1, \dots, z_4)$. Let $\nu$ be the monomial valuation in $z$ with the weights $(\sqrt2, \sqrt3, -1, \sqrt5)$. It has rank 1 and rational rank 4.

1. The values are $\nu(a) = \sqrt2$, $\nu(b) = \sqrt2 - 1$, $\nu(c) = \sqrt3$, $\nu(e) = \sqrt3 - 1$ and $\nu(t) = \sqrt5$. They are positive, so the center of $\nu$ is the origin $x$, which is a singular point of $M$.
2. Step 1. Put $T = (b + c, a + e, a, t)$. Then $\beta = \nu(T) = (\sqrt2 - 1, \sqrt3 - 1, \sqrt2, \sqrt5)$. In the basis $(1, \sqrt2, \sqrt3, \sqrt5)$ of $\Gamma$ the matrix of $\beta$ has determinant 1, so $\beta$ is a basis of $\Gamma$ in $\Lambda_R$. We have $C/(T) = k[c]/(c^2)$, because $a = e = t = 0$ and $b = -c$ give $ae - bc = c^2$. So $T$ is a system of parameters of $R = C_x$, and $V(T) = \{x\}$ in $\operatorname{Spec} C$. No shrinking is needed.
3. The field $K$ over $E = k(T)$. We have $z_1 = T_3$, $z_4 = T_4$ and $z_2 = T_1 - T_3 z_3$, and $z_3$ satisfies $T_3 z_3^2 - T_1 z_3 + (T_2 - T_3) = 0$. The automorphism $\sigma$ of $C$ that exchanges $b$ and $c$ fixes $T$ and moves $z_3$. So $[K : E] = 2$, and $\sigma$ generates $\operatorname{Gal}(K/E)$.
4. The étale element. Put $u = b/(b + c)$. Then $u + \sigma(u) = 1$ and $u \sigma(u) = q$, with $q = bc/(b + c)^2 = T_3 (T_2 - T_3)/T_1^2$, because $bc = ae = T_3(T_2 - T_3)$. So $\mu = X^2 - X + q$, and $\omega(q) = \sqrt3 - \sqrt2 + 1 > 0$. We have $u = 1/(1 + c/b)$ and $\nu(c/b) > 0$, so the residue of $u$ at $\nu$ is 1. At $\nu \circ \sigma$ the residue is 0. So $\mu'(u) = 2u - 1 \equiv 1$ modulo $\mathfrak{m}_\nu$, in each characteristic.
5. Step 2. Write $q = g/h$ with $g = T_2 T_3 - T_3^2$ and $h = T_1^2$. The least exponent of $g$ is $(0, 1, 1, 0)$, so the cone of Lemma 12.18.39 is $\Omega = \{v \in \mathbb{R}^4_{>0} : v_3 > v_2,\ v_2 + v_3 > 2 v_1\}$. Let $c_1 = (1, 1, 2, 3)$, $c_2 = (1, 1, 2, 4)$, $c_3 = (1, 2, 3, 5)$ and $c_4 = (1, 2, 4, 6)$. They lie in $\Omega$, and their determinant is 1. We have $\beta = \sum_j \lambda_j c_j$ with $\lambda = (3\sqrt2 - 2 - \sqrt5,\ 1 + \sqrt5 - \sqrt3 - \sqrt2,\ 2\sqrt3 - 2 - \sqrt2,\ 2 - \sqrt3)$, approximately $(0.0066, 0.0898, 0.0499, 0.2679)$. So $\tau = \operatorname{cone}(c_1, \dots, c_4)$ is a regular cone in $\Omega \cup \{0\}$ that contains $\beta$. The dual basis is $d_1 = (2, 0, 1, -1)$, $d_2 = (0, -1, -1, 1)$, $d_3 = (0, 2, -1, 0)$ and $d_4 = (-1, -1, 1, 0)$. So $T'_1 = T_1^2 T_3 / T_4$, $T'_2 = T_4/(T_2 T_3)$, $T'_3 = T_2^2 / T_3$ and $T'_4 = T_3/(T_1 T_2)$, with the values $\omega(T'_k) = \lambda_k > 0$. Conversely $T_1 = T'_1 T'_2 T'_3 T'_4$, $T_2 = T'_1 T'_2 T'^2_3 T'^2_4$, $T_3 = T'^2_1 T'^2_2 T'^3_3 T'^4_4$ and $T_4 = T'^3_1 T'^4_2 T'^5_3 T'^6_4$, and $q = T'_1 T'_2 T'^3_3 T'^4_4 (1 - T'_1 T'_2 T'_3 T'^2_4)$, which is a monomial times a unit of $D = k[T']_{(T')}$.
6. Step 3. Take $m = (2, 2, 2, 2)$. Then $m + d_1 = (4, 2, 3, 1)$, $m + d_2 = (2, 1, 1, 3)$, $m + d_3 = (2, 4, 1, 2)$ and $m + d_4 = (1, 1, 3, 2)$. We have $m \cdot c_j = 14, 16, 22, 26$, and each coordinate of each $c_j$ is at least 1. So $N = 26$ gives $(N e_i - m) \cdot c_j \ge 0$ for all $i$ and $j$, and $N e_i - m \in \tau^\vee$. Let $J = (T^m, T^{m + d_1}, \dots, T^{m + d_4}, T_1^{26}, \dots, T_4^{26}) C$.
7. Steps 4 and 5. Let $W$ be the normalization of the blowup of $M$ along the ideal of Lemma 12.18.40 that extends $J$. Then $\mathcal{O}_{W, c_W(\nu)} = D[u]_{\mathfrak{m}_\nu \cap D[u]}$. Its maximal ideal is generated by $T'_1, \dots, T'_4$, because $u - 1 = -q/u$ and $u$ is a unit. So it is a regular local ring of dimension 4 with the parameters $T'$.
8. The morphism $W \to M$ is an isomorphism outside $x$. So the rest of the singular line, the points with $a = b = c = e = 0$ and $t \ne 0$, stays singular on $W$. The theorem makes the center of $\nu$ regular and changes nothing else.

Lean: none.

Status: proved here. The computations of item 5 can be checked by hand (Exercise 13).

### The open core after these results

**Remark 12.18.48 (where the method stops in rank 2).** Let $\nu$ be an Abhyankar valuation of $K/k$ of rank 2 and rational rank 4, and let $\eta$ be its coarsening of rank 1. Then $\nu = \eta \circ \bar u$ for a valuation $\bar u$ of $\kappa(\eta)$ of rank 1. Let $M$ be a normal projective model, let $x = c_M(\nu)$ be a closed point, let $R = \mathcal{O}_{M,x}$, and let $P = \mathfrak{m}_\eta \cap R$, the prime of the center of $\eta$. Assume $P \ne \mathfrak{m}$, that is, the center of $\eta$ on $M$ is not the point $x$. Let $\Delta$ be the convex subgroup of $\Gamma$ of rank 1.

1. The valuation ideals are not $\mathfrak{m}$-primary. Let $t \in \mathfrak{m} \setminus P$. Then $\nu(t^N) \in \Delta$ for each $N$, so $t^N \notin I_\beta$ for each $\beta \in \Gamma$ with $\beta > \Delta$. So $I_\beta$ contains no power of $\mathfrak{m}$, and the proof of Lemma 12.18.37 does not apply.
2. Parameters must enter $P$. The values $\nu(t)$ with $t \in R \setminus P$ lie in $\Delta$, and they are values of $\bar u$ on $\operatorname{Frac}(R/P)$. So they generate a group of rational rank at most $\operatorname{trdeg}_k \operatorname{Frac}(R/P) = 4 - \operatorname{ht} P$, by the inequality of Abhyankar for $\bar u$ on $\operatorname{Frac}(R/P)$. A $\mathbb{Z}$-basis of $\Gamma$, which has rational rank 4, therefore needs at least $\operatorname{ht} P$ values of elements of $P$. If $\operatorname{ht} P \ge 2$, then for each system of parameters $T$ whose values form a basis of $\Gamma$, the vector $(\eta(T_1), \dots, \eta(T_4))$ has at least two coordinates that are not 0.
3. A conditional obstruction. Let $\mathcal{J}_0$ be an $\mathfrak{m}$-primary monomial ideal in $T$, let $a^*$ be a vertex of its Newton polyhedron, and let $\tau$ be the normal cone at $a^*$. Assume that $\tau$ contains $\omega_1 = (\eta(T_1), \dots, \eta(T_4))$, and that $I = \operatorname{supp}(\omega_1)$ is not $\{1, \dots, 4\}$. Then $e_i \in \tau$ for each $i \in I$. Indeed, the polyhedron contains $N e_j$ for some $N$, and for $j \notin I$ we get $a^* \cdot \omega_1 \le N e_j \cdot \omega_1 = 0$, so $a^*_i = 0$ for $i \in I$. Now let $T_1, T_2 \in P$ with $\eta(T_1) = \eta(T_2)$ and $\nu(T_1) < \nu(T_2)$. Then $T_1 + T_2$ is not a unit times a monomial in the chart of $a^*$. So the toric step of Theorem 12.18.41 fails if three things hold: $I \ne \{1, \dots, 4\}$, there are two parameters in $P$ with the same value under $\eta$, and such a binomial is among the elements to be made monomial. The first holds when $P \ne \mathfrak{m}$ and some parameter lies outside $P$. The other two are not shown to be forced. So item 3 shows only that this construction can fail. It does not show that each $\mathfrak{m}$-primary monomial blowup fails for each choice of parameters.

When $\operatorname{ht} P = 1$, the center of $\eta$ on $M$ is a divisor and $R_P = \mathcal{O}_\eta$. Then one can take one parameter $T_1 \in P$ with $\eta(T_1) = 1$, and lift the other parameters from $R/P$ by Lemmas 12.18.36 and 12.18.37 for $\bar u$. Then $\omega_1 = e_1$, and item 3 is no obstruction. We have not checked this case in full (Problem 12.18.49, part (a)). One could first make the center of $\eta$ a divisor, for example by Step 0 of Theorem 12.18.43 for $\eta$, which is an Abhyankar valuation of rank 1. But this is not known to keep the regular points of $Z_M(\eta)$ regular, since Step 0 blows up an ideal whose support passes through them.

**Problem 12.18.49 ($\mathrm{LU}^{\rm reg}$ in rank at least 2).** Let $\nu$ be an Abhyankar valuation of $K/k$ of rank at least 2, and let $\eta$ be its coarsening of rank 1. Show that $\nu$ has $\mathrm{LU}^{\rm reg}$. For a normal projective model $M$ let $x = c_M(\nu)$, $R = \mathcal{O}_{M,x}$ and $P = \mathfrak{m}_\eta \cap R$. The local problem at $x$ has three cases.

- (a) $\operatorname{ht} P = 1$, so the center of $\eta$ is a divisor. We expect the method of Theorem 12.18.41 to work with three changes: the parameters of Remark 12.18.48 (one in $P$, the others lifted from $R/P$); a regular cone $\operatorname{cone}(e_1, (t, \rho'_2), \dots, (t, \rho'_4))$, with $(\rho'_j)$ a regular cone around the values of $\bar u$ and $t$ large; and the étale element of [KK05, Section 5], which exists for one valuation of each rank. This case is a conjecture. Neither the note nor the referee has checked it.
- (b1) $\operatorname{ht} P \ge 2$ and $P \ne \mathfrak{m}$. Open. Remark 12.18.48, part 3, shows that the construction of Theorem 12.18.41 can fail. A solution must blow up ideals that are not supported at $x$ and show that the regular points stay regular, or find another kind of modification.
- (b2) $P = \mathfrak{m}$, so the coarsening $\eta$ is centered at $x$. Open, and we know no obstruction. All the valuation ideals of $R$ are $\mathfrak{m}$-primary, and Lemmas 12.18.36 and 12.18.37 apply. An example is $R = k[x_1, \dots, x_4]_{(x)}$, $\eta = \mathrm{ord}_{\mathfrak{m}}$, the valuation of the blowup of the origin, and $\nu = \eta \circ \bar u$ for a valuation $\bar u$ of $\kappa(\eta)$ (Exercise 12). It is not known whether the toric step can be done for a lexicographic weight $(\omega_1, \omega_2)$ with $\omega_1 \in \mathbb{R}^4_{>0}$.

Lean: none.

Status: open. Part (a) is a conjecture, and parts (b1) and (b2) are open. A solution gives $\mathrm{LU}^{\rm reg}$ for all Abhyankar valuations, together with Theorem 12.18.43. Then Theorem 12.18.15 gives $\mathrm{Sim}(N_0)$ for each finite set $N_0$ of Abhyankar valuations, and Theorem 12.18.5 gives Conjecture 12.18.32. The smallest instance is $\nu_2$ of Problem 12.18.33, on a model on which the center of $\mathrm{ord}_{y_4}$ is a curve or a point.

For a valuation that is not Abhyankar, $\mathrm{LU}^{\rm reg}$ contains local uniformization (Lemma 12.18.35). In characteristic $p > 0$ and dimension 4, local uniformization is open for these valuations [Cut20, introduction]. Problem 12.18.31 asks for $\mathrm{LU}^{\rm reg}$ only for valuations with local uniformization, but this section proves it for no valuation that is not Abhyankar.

**Problem 12.18.50 (the new smallest test for two valuations).** In $K = k(x_1, \dots, x_4)$ let $\nu_2 = \mathrm{ord}_{y_4} \circ \bar u$ be as in Problem 12.18.33. Let $\nu'_2 = \mathrm{ord}_{x_4} \circ \bar u'$, where $\bar u'$ is the monomial valuation in $x_1, x_2, x_3$ on $k(x_1, x_2, x_3)$ with the weights $(1, \sqrt2, \sqrt3)$. Prove $\mathrm{Sim}(\{\nu_2, \nu'_2\})$.

Lean: none.

Status: open. Both valuations are Abhyankar of rank 2, so both have local uniformization, and neither is known to have $\mathrm{LU}^{\rm reg}$. Their value groups $\mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt6 + \mathbb{Z}\sqrt7)$ and $\mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt2 + \mathbb{Z}\sqrt3)$ are not isomorphic as ordered groups. An isomorphism would map the convex subgroup of rank 1 onto the convex subgroup of rank 1 by a positive homothety, by the theorem of Hölder, and then $\sqrt2 \in \mathbb{Q}(\sqrt6, \sqrt7)$, which is false. Neither valuation is monomial in the coordinates of the other: $\nu_2(x_2) = \nu_2(y_2 - y_1) = (0, 1) = \nu_2(x_1)$, and $\nu'_2(y_2) = \nu'_2(x_2 + x_1) = (0, 1) = \nu'_2(y_1)$. So the pair is an instance of Problem 12.18.30, and Theorem 12.18.45 does not apply. It is the case of Problem 12.18.30 closest to what is known. It follows from Problem 12.18.49 for $\nu_2$ or for $\nu'_2$, with Theorem 12.18.15, or from Conjecture 12.18.32.

### Relation to the rest of the handbook

1. Problem 3.67.16 asks for a repair of an admissible pair by controlled blowups. The results of this section build $W$ from scratch over the normalized join (Theorem 12.18.5), so they do not touch Problem 3.67.16. Proposition 12.18.18 shows that for two valuations the chains of length at least 1 never matter.
2. Open item 6 of Section 3.67 is now the pair of Problems 12.18.30 and 12.18.31. The cases of the list above are known or proved here. After Theorems 12.18.43 and 12.18.45, Problem 12.18.31 is open for Abhyankar valuations of rank at least 2 (Problem 12.18.49) and for valuations that are not Abhyankar, and Problem 12.18.50 is the smallest open case of Problem 12.18.30.
3. The finite form is a test, not a step. A full proof of Conjecture 12.18.32 and of Problem 12.18.30 does not give $\mathrm{Fund}_4$, because $N$ is infinite (Remark 12.18.17, part 2). Problem 12.18.31 for all valuations comes closest, and it follows from $\mathrm{Fund}_4$.

### Lean

No statement of this section is in Lean. The related Lean statements are these. The finite form $\mathrm{Fund}_4(N_0)$ is `Singularity.T8FundamentalRoute.FundamentalOn`, for complete normal Zariski models, and `Singularity.T8FundamentalRoute.FundamentalOn.mono` restricts it to subsets. Proposition 12.7.18 is `Singularity.T8FundamentalRoute.fundamentalOn_of_divisorial`, and Theorem 12.7.13, part 2, is `Singularity.T8FundamentalRoute.fundamentalOn_of_weakPatchingCondition`. The chain criterion, Theorem 12.7.15, is `Singularity.weakPatching_iff_not_hasBadChain`. The affine form of local uniformization for one valuation is `Singularity.HasLocalUniformization`, and the normalized join of two projective Zariski models is projective by `Singularity.T8ProjectiveModels.isProjectiveNormal_normalization_join`. A Lean form of Theorem 12.18.5, Proposition 12.18.9 and Theorem 12.18.27 would need the projective normalized join, Lemma 12.18.3 and, for Theorem 12.18.27, henselizations and the Generalized Stability Theorem, which Mathlib does not have.

### Exercises

1. Let $N_0 \subseteq N'_0$ be finite sets of valuations. Show that $\mathrm{Sim}(N'_0)$ implies $\mathrm{Sim}(N_0)$, and that $\mathrm{SimLU}(N'_0)$ implies $\mathrm{SimLU}(N_0)$. Hint: the first claim is direct. For the second, a finite set $S \subseteq \bigcap_{\nu \in N_0} \mathcal{O}_\nu$ need not lie in the smaller ring $\bigcap_{\nu \in N'_0} \mathcal{O}_\nu$, so use Theorem 12.18.5.
2. Let $X = \mathbb{P}^1_{\mathbb{F}_2}$. Show that its three rational points lie in no common affine open set of the form $D_+(f)$ with $f$ of degree 1, but that they lie in $D_+(f)$ for a form $f$ of degree 2. Hint: each nonzero linear form over $\mathbb{F}_2$ vanishes at one of the three points. Try $f = x^2 + xy + y^2$.
3. Let $\nu$ be a valuation of rank 2, and let $\omega$ be its coarsening of rank 1. Show that $c_X(\nu) \in \overline{\{c_X(\omega)\}}$ on each model $X$ on which $\nu$ has a center. Give an example where $c_X(\omega)$ is regular and $c_X(\nu)$ is singular. So the converse of Proposition 12.18.8 is false. Hint: on a normal model, take for $\omega$ the order of vanishing along a prime divisor $D$ that passes through a singular point $x$, and compose it with a valuation of $k(D)$ with the center $x$ on $D$.
4. In Example 12.18.12, compute the value groups of $\nu_1$ and $\nu_2$ when $\bar u_1$ and $\bar u_2$ are monomial valuations of $k(E)$ in local coordinates at $e_1$ and $e_2$ with the weights $(1, \sqrt2, \sqrt3)$ and $(1, \sqrt6, \sqrt7)$. Hint: the value group of a composite valuation is an extension of the value group of $\bar u_i$ by $\mathbb{Z}$, with the lexicographic order.
5. Run the blowups of the proof of Proposition 12.18.14 for $M = \mathbb{P}^2_k$ and the order of vanishing $d$ along the exceptional curve of the blowup of the origin. The proof does not use the dimension. Show that $R_1 = \mathcal{O}_d$. Hint: $\mathcal{O}_d = k[x, y/x]_{(x)}$.
6. In Proposition 12.18.18, take $\ell = a$. Show directly from Definition 12.7.12 that (A$^{\rm w}$)$(N_0)$ holds. Hint: $\ell \in U_2$.
7. Prove Exercise 8 of Section 3.25 when $S$ is a single monoidal transform of $R$ along a prime $P$ of height 2, without Proposition 12.18.19. Hint: the closed set $V(P) = \operatorname{Spec} R/P$ of $\operatorname{Spec} R$ is regular, because each localization of the regular local ring $R/P$ is regular. So you can blow it up at once.
8. In Lemma 12.18.21, take $n = 1$, $\beta_1 = (1, \sqrt2, \sqrt3, \sqrt5)$ and $S_1 = \{x_2 / x_1\}$. Find a cone $\tau_1$ and describe a regular fan that works. Hint: you need $u_2 > u_1$ on $\tau_1$.
9. In Lemma 12.18.24, show that the fixed field in $\bar E$ of the group $\{\sigma \in \operatorname{Aut}(\bar E/E) : \bar\omega_j \circ \sigma = \bar\omega_j\}$ contains the perfect hull of $E$ when $k$ has characteristic $p > 0$. Show that its value group is $\omega_j E \otimes \mathbb{Z}[1/p]$. This is why the proof works in $E^{\rm sep}$. Hint: each automorphism of $\bar E$ fixes the purely inseparable closure of $E$.
10. In Example 12.18.28, find the constants $c(\nu')$ of the proof of Lemma 12.18.25 for the four extensions $\nu_1$, $\nu_1 \circ \sigma$, $\nu_2$, $\nu_2 \circ \sigma$ for the given $u$. Show that they are not pairwise distinct, and explain why $u$ still satisfies Lemma 12.18.25. Hint: $c(\nu_1) = 0$, $c(\nu_1 \circ \sigma) = -1$, $c(\nu_2) = -1$ and $c(\nu_2 \circ \sigma) = 0$. Part 2 compares only extensions of the same $\omega_j$.
11. Let $R = k[t^2, t^3]_{(t^2, t^3)}$ and $\nu = \mathrm{ord}_t$. Show that $\Lambda_R = \{0, 2, 3, 4, \dots\}$ generates $\Gamma = \mathbb{Z}$, and that $\Lambda_R$ contains no basis of $\mathbb{Z}$. So Lemma 12.18.36 needs $r \ge 2$. Where does its proof use $r \ge 2$? Hint: a basis of $\mathbb{Z}$ is $1$ or $-1$. In Step 2, the sum $b_2 + \dots + b_r$ is empty when $r = 1$.
12. Let $R = k[x_1, \dots, x_4]_{(x)}$, let $\eta = \mathrm{ord}_{\mathfrak{m}}$ be the valuation of the blowup of the origin, and let $\nu = \eta \circ \bar u$ for a nontrivial valuation $\bar u$ of $\kappa(\eta) = k(x_2/x_1, x_3/x_1, x_4/x_1)$ that is trivial on $k$. Show that $\nu$ has rank 2, that $\mathfrak{m}_\eta \cap R = \mathfrak{m}$, and that each ideal $I_\beta$ with $\beta = (\beta_1, \beta_2) > 0$ contains $\mathfrak{m}^N$ for each integer $N > \beta_1$. So Lemma 12.18.37 applies, and this is case (b2) of Problem 12.18.49. Hint: $\nu(f) = (\mathrm{ord}(f), \dots)$, and each $f \in \mathfrak{m}^N$ has $\mathrm{ord}(f) \ge N$.
13. In Example 12.18.47, check that $c_1, \dots, c_4$ lie in $\Omega$ and have determinant 1, that $\sum_j \lambda_j c_j = \beta$, and that $d_1, \dots, d_4$ is the dual basis. Then check the formula for $q$ in $T'$. As a second part, check the claim of Problem 12.18.50 that the value groups of $\nu_2$ and $\nu'_2$ are not isomorphic. Hint: the matrix with the rows $c_j$ has the inverse with the columns $d_k$. For the second part, the quadratic subfields of $\mathbb{Q}(\sqrt6, \sqrt7)$ are $\mathbb{Q}(\sqrt6)$, $\mathbb{Q}(\sqrt7)$ and $\mathbb{Q}(\sqrt{42})$.

### What this section does not prove

- It does not prove $\mathrm{Fund}_4(N_0)$ for all finite sets $N_0$, and it does not prove Problems 12.18.30, 12.18.31, 12.18.49 and 12.18.50 or Conjecture 12.18.32. Problem 12.18.33 is solved (Theorem 12.18.46).
- It does not prove $\mathrm{LU}^{\rm reg}$ for any valuation of rank at least 2, or for any valuation that is not Abhyankar. Part (a) of Problem 12.18.49 is a conjecture that neither the note nor the referee has checked.
- It does not prove [KK03, Theorem 1.4]. Corollary 12.18.7 is conditional on it. We do not repair the gap of [KK03, Lemma 6.2], and we do not check its residue part for $\tau > 0$.
- It does not prove K2 (Conjecture 12.1.10), $\mathrm{Fund}_4$ or $\mathrm{RSF}_3$, and it does not touch Problem 3.67.16.
- It does not prove the strong variant of $\mathrm{RSF}(R, S)$ in Proposition 12.18.19.
- It does not prove the cited results: the Generalized Stability Theorem [KK05, Theorem 3.1], [Kuh10], [KK05, Corollaries 2.2 and 3.3], the approximation theorem and the facts on henselization of [EP], the facts of [Stacks] on henselization, the toric facts of [Ful93] and [CLS], [KK05, Theorem 2.1 and Lemma 3.2], and the facts of [Stacks, Tags 00PK and 00Q9] on quasi-finite maps and Zariski's Main Theorem. We did not check the numbering of the theorems of [EP] against the book.

### Status

- Proposition 12.18.2, Lemmas 12.18.3 and 12.18.4, Theorem 12.18.5, Corollary 12.18.6, Propositions 12.18.8 and 12.18.9, Lemmas 12.18.10 and 12.18.11, Example 12.18.12, Propositions 12.18.14, 12.18.16, 12.18.18 and 12.18.19, Theorem 12.18.15, Lemma 12.18.21 and Proposition 12.18.22 are proved here. They are elementary consequences of known results, and we do not claim that they are new.
- Lemmas 12.18.23 to 12.18.26, Theorem 12.18.27 and Example 12.18.28 are proved here, given the cited results of [KK05], [Kuh10], [EP], [Stacks] and [Mat]. The proof of Theorem 12.18.27 is new in this handbook and has had one independent check. No outside expert has read it yet.
- Corollary 12.18.7 is conditional on [KK03, Theorem 1.4], a theorem of the unpublished preprint arXiv:math/0304159v1. It is not a published theorem.
- Problems 12.18.30, 12.18.31, 12.18.49 and 12.18.50 and Conjecture 12.18.32 are open. Problem 12.18.33 is solved by Theorem 12.18.46.
- Lemmas 12.18.35 to 12.18.40, Theorems 12.18.41, 12.18.43, 12.18.45 and 12.18.46 and Corollary 12.18.44 are proved in the research note on $\mathrm{LU}^{\rm reg}$ of this project, and one referee has checked them. Theorems 12.18.41 and 12.18.43 are new in this handbook. No outside expert has read them yet. Example 12.18.47 is new here. Definition 1.2 of the note is Definition 12.18.34, Lemma 1.3 is Lemma 12.18.35, Lemmas 3.1 to 3.5 are Lemmas 12.18.36 to 12.18.40, Theorem 3.6 is Theorem 12.18.41, Remark 3.7 is Remark 12.18.42, Theorem 3.8 is Theorem 12.18.43, Corollary 3.9 is Corollary 12.18.44, Theorem 3.10 is Theorem 12.18.45, Theorem 3.11 is Theorem 12.18.46, Remark 4.2 is Remark 12.18.48, Problem 4.3 is Problem 12.18.49, and Problem 4.4$'$ is Problem 12.18.50.
- We made these corrections to the note, after its referee report. In Lemma 12.18.38, part 3, we cite $L^h = L \cdot E^h$, we derive $[E^h(\iota(u)) : E^h] = f$ directly, and we show that $\mu_0$ has integral coefficients because its roots are $D$-conjugates of $\iota(u)$. Lemma 12.18.39 uses one regular cone that contains $\beta$. Remark 12.18.42, part 1, is a heuristic, and part 3 says that the valuation ideals are $\mathfrak{m}_x$-primary exactly when the coarsening of rank 1 of $\nu$ is centered at $x$. Corollary 12.18.44 is a second proof of Proposition 12.18.14, not a proof without the lemma of Zariski. Theorem 12.18.45 gives $\mathrm{SimLU}$ as well as $\mathrm{Sim}$, by Theorem 12.18.5. In Theorem 12.18.46 the sets $N'_0$ lie in $\{\nu_1, \nu_2, d\} \cap N(V_0, V_1)$, and the order of the steps is forced only for this method. Remark 12.18.48 assumes $P \ne \mathfrak{m}$ and rational rank 4, and its part 3 is conditional. Problem 12.18.49 splits case (b) into (b1) and (b2), and part (a) is a conjecture. Lemma 12.18.37 holds in each rank when the coarsening of rank 1 is centered at the point. The claim that no published result gives $\mathrm{LU}^{\rm reg}$ is our reading of [KK05] and [Cut20], not a theorem.
- The section comes from the research note on $\mathrm{Fund}_4$ for two and for finitely many valuations of this project, and from the referee report on it. Proposition 3.1 of the note is Proposition 12.18.2, Lemma 3.2 is Lemma 12.18.3, Theorem 3.3 is Theorem 12.18.5, Corollary 3.4 is Corollary 12.18.6, Corollary 3.5 is Corollary 12.18.7, Propositions 3.6 and 3.7 are Propositions 12.18.8 and 12.18.9, Lemmas 3.8 and 3.9 are Lemmas 12.18.10 and 12.18.11, Example 3.10 is Example 12.18.12, Definition and Proposition 3.13 are Definition 12.18.13 and Proposition 12.18.14, Theorem 3.14 is Theorem 12.18.15, Proposition 3.15 is Proposition 12.18.16, Remarks 3.16 and 3.17 are Remark 12.18.17, Proposition 3.18 is Proposition 12.18.18, Proposition 3.21 is Proposition 12.18.19, Remark 3.22 is Remark 12.18.20, Proposition 3.23 is Proposition 12.18.22, Lemmas 3.24 to 3.28 are Lemma 12.18.21 and Lemmas 12.18.23 to 12.18.26, Theorem 3.29 is Theorem 12.18.27, Example 3.30 is Example 12.18.28, Problems 4.1 and 4.2 are Problems 12.18.30 and 12.18.31, Conjecture 4.3 is Conjecture 12.18.32, and Problem 4.4 is Problem 12.18.33. Lemma 12.18.4 is new here; it is the step that the note repeats in Corollary 3.5, Proposition 3.23 and Theorem 3.29.
- While we checked the note, we made these corrections, after the referee report. The henselization in Lemma 12.18.24 is taken in $E^{\rm sep}$, not in $\bar E$: in characteristic $p$ the fixed field in $\bar E$ is the perfect hull of the henselization, and its value group is too large (Exercise 9). We added the fact $L^h = L \cdot E^h$ for algebraic $L$, and we read $g \in D_j$ as a statement on the restriction of $g$ to $E^{\rm sep}$. The citations of Knaf and Kuhlmann are split between the published paper [KK05], which has Theorems 1.1, 1.2, 3.1, 3.4, 4.1 and 5.3, Corollaries 1.3, 2.2, 3.3 and 5.2 and Lemma 5.1, and the preprint [KK03], which alone has Theorem 1.4, Section 6, Lemmas 6.1 to 6.4 and Remark 6.3. The minimal polynomial is called $\mu$, and the constants of Lemma 12.18.25 are pairwise distinct for all the valuations. The toric step uses a complete fan with a projective toric variety, so it needs no relative projectivity criterion. The proof of Proposition 12.18.14 does not use the lemma of Zariski. Example 12.18.12 is placed on a projective model. The second composite in Proposition 12.18.19 is empty, and Definition 3.25.8 now says that this is allowed.
- In Lean, none of these statements is formalized. The related Lean statements are listed in the subsection Lean.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833 to 846. Used: Theorem 3.1 (the Generalized Stability Theorem, quoted there), Corollary 2.2, Corollary 3.3 and Theorem 3.4, in Lemmas 12.18.23 and 12.18.24; Theorem 1.1, through Volume 5, Theorem 2.2.1, for local uniformization of Abhyankar valuations; Theorem 2.1, Lemma 3.2, Corollary 2.2 and Theorems 3.1 and 3.4, in Lemma 12.18.38 and Theorems 12.18.41, 12.18.43 and 12.18.45; Theorem 4.1, Lemma 4.2 and Lemma 5.1, for comparison in Remark 12.18.42. The published paper has Sections 1 to 5 only.
- [KK03] H. Knaf and F.-V. Kuhlmann, the same title, preprint arXiv:math/0304159v1 (2003), Sections 1 to 6. Not published in this form. Used: Theorem 1.4, in Corollary 12.18.7, with the caveat stated there; Section 6, Lemma 6.2, Remark 6.3 and Lemma 6.4, for comparison.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Used: the Generalized Stability Theorem, the primary source of [KK05, Theorem 3.1].
- [EP] A. J. Engler and A. Prestel, Valued Fields (2005). Used: Theorem 2.4.1 (approximation for independent valuations), Theorem 3.1.3 (integral closure), Theorem 3.2.15 (conjugacy of extensions) and Section 5.2 (henselization, and $L^h = L \cdot E^h$), also in Lemma 12.18.38. We did not check the numbering against the book.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: the inequality of Abhyankar.
- [Stacks] The Stacks project. Used: Tags 00UB (standard étale), 00U2 (composites of étale maps), 04GV and 08HT (construction and uniqueness of the henselization), 07QM (the henselization is faithfully flat), 05CK (faithfully flat extensions and ideals) and 0ASK (the henselization of a valuation ring); 00PK (quasi-finite at a prime) and 00Q9 (Zariski's Main Theorem, algebraic form), in Theorems 12.18.41 and 12.18.43.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorems 12.2, 13.6, 15.1, 15.5, 15.6, 19.3, 20.3, 23.7 and 31.4.
- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter I, Theorem 3.9A; Chapter II, Exercise 3.8, Corollary 7.15 and Theorem 7.17; Chapter II, Exercise 5.15 and Propositions 7.13 and 7.16, in Lemma 12.18.40.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II (1960). Used: Chapter VI, Section 14, for the model on which a divisorial valuation has a center of codimension 1.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves (2002). Used: Proposition 3.3.36, for comparison with Lemma 12.18.3.
- [BH] W. Bruns and J. Herzog, Cohen-Macaulay Rings (1993). Used: Lemma 1.5.10, homogeneous prime avoidance.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Sections 1.3, 1.5 and 3.1, for affine charts, projective toric varieties from polytopes, and the distinguished points.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties (2011). Used: Theorem 11.1.9, regular refinements by star subdivisions with a projective morphism, also in Lemma 12.18.39.
- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal Embeddings I (1973). Used: Chapter I, for toric varieties over each field.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859 to 891, arXiv:2003.06374. Used: Theorem 1.3 and the introduction, in the literature paragraph before Definition 12.18.34 and in the open core.
