---
title: Zariski's programme and the patching of local uniformizations
nodes: [SG0V102404, SG0000001F, SG0000001J]
sources: [Zar40, Zar44, Zar44b, ZS2, Abh66, Cut09, CP08, CP09, CP19, Cos92, Pil, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Zariski's programme and the patching of local uniformizations

Zariski divided resolution into two problems. The first is local uniformization, resolution along one valuation at a time (Definition 1.5.8). The second is patching: to combine the local answers into one regular model. The Zariski-Riemann space is quasi-compact, so finitely many local answers suffice, and the whole difficulty lies in making finitely many regular models compatible. This section proves the reduction to finitely many models in every dimension, computes the simplest instance of the patching problem, describes how the patching was carried out in dimension at most $3$, and explains where it stops and how the book proceeds instead.

### The reduction to finitely many models

Let $X$ be an integral scheme of finite type over a field $k$ with function field $K$. A valuation ring $V$ of $K$ with $k \subseteq V$ has a centre on an affine open subset $\operatorname{Spec}A$ of $X$ exactly when $A \subseteq V$, and then the centre is the prime $\mathfrak m_V \cap A$. If $X$ is separated, the centre on $X$ is unique when it exists, by the valuative criterion of separatedness.

**Proposition 24.7.1 (Zariski's reduction to finitely many models).** Let $k$ be a field and $X$ an integral separated scheme of finite type over $k$ with function field $K$, of any dimension $n$. Assume that every valuation ring of $K$ that contains $k$ and has a centre on $X$ admits local uniformization. Then there are finitely many integral schemes $X_1, \dots, X_N$, projective birational morphisms $\pi_j \colon X_j \to X$ and regular open subschemes $U_j \subseteq X_j$ such that every valuation ring of $K$ that contains $k$ and has a centre on $X$ has its centre on some $X_j$ in $U_j$.

Node: SG0V102404 · Lean: `Singularity.ZariskiReduction.exists_finset_isRegularModel_chart`

Lean: in the language of Zariski's models, where a model is a finite set of affine models of $K/k$, `Singularity.ZariskiReduction.exists_finset_isRegularModel_chart`, with the open step `Singularity.ZariskiReduction.exists_awayChart_isRegularModel`. Each model $X_j$ is the blowup of $X$ along a finite set $T \subseteq K$ with $1 \in T$, `Singularity.T8Nagata.blowupModel`, so $X_j \to X$ is projective, through `Singularity.ZariskiReduction.exists_mem_blowupModel`; it is also proper and birational over $X$.

*Proof.* Cover $X$ by affine open subsets $\operatorname{Spec}A_1, \dots, \operatorname{Spec}A_m$, where each $A_l$ is a finitely generated $k$-algebra with fraction field $K$. By the remark above, the set $Z$ of valuation rings of $K$ with $k \subseteq V$ that have a centre on $X$ is
$$Z = \operatorname{ZR}(K/A_1) \cup \dots \cup \operatorname{ZR}(K/A_m),$$
in the notation of Definition 4.2.2, and each $\operatorname{ZR}(K/A_l)$ is quasi-compact by Theorem 4.2.6. So $Z$ is quasi-compact in the topology of $\operatorname{ZR}(K/k)$.

Let $V \in Z$, and choose $l$ with $A_l \subseteq V$ and generators $a_1, \dots, a_s$ of $A_l$ as a $k$-algebra. Local uniformization with $S = \{a_1, \dots, a_s\}$ gives a finitely generated $k$-subalgebra $B \subseteq V$ with fraction field $K$ and $A_l \subseteq B$ such that $B_{\mathfrak p}$ is regular, where $\mathfrak p = \mathfrak m_V \cap B$. The ring $B$ is of finite type over a field, hence excellent, and the regular locus of $\operatorname{Spec}B$ is open [Mat, Section 32]. So there is $f \in B \setminus \mathfrak p$ such that $B' = B[1/f]$ is regular; since $f \notin \mathfrak m_V$, we have $1/f \in V$ and $B' \subseteq V$. Choose $b_1, \dots, b_r \in K$ with $B' = A_l[b_1, \dots, b_r]$. Then
$$W_V = \operatorname{ZR}(K/B') = \{\mathcal O \in \operatorname{ZR}(K/k) : a_1, \dots, a_s, b_1, \dots, b_r \in \mathcal O\}$$
is a basic open subset of $\operatorname{ZR}(K/k)$ that contains $V$, and it is contained in $\operatorname{ZR}(K/A_l) \subseteq Z$.

The sets $W_V$ for $V \in Z$ cover $Z$, so by quasi-compactness finitely many of them, $W_1, \dots, W_N$, cover $Z$. Let $W_j = \operatorname{ZR}(K/B'_j)$ with $B'_j = A_{l_j}[b_{j1}, \dots, b_{jr_j}]$ as above. Let $X_j$ be the closure in $X \times_k \mathbb P^{r_j}_k$ of the image of the $K$-point $(\eta, (1 : b_{j1} : \dots : b_{jr_j}))$, where $\eta$ is the generic point of $X$, with the reduced structure. Then $X_j$ is integral with function field $K$, and the projection $\pi_j \colon X_j \to X$ is projective, as the restriction of a projective morphism to a closed subscheme, and birational. Over the open subset $\operatorname{Spec}A_{l_j} \times_k D_+(T_0) = \operatorname{Spec}A_{l_j}[T_1, \dots, T_{r_j}]$ of $X \times_k \mathbb P^{r_j}_k$, the subscheme $X_j$ is the spectrum of the image of $A_{l_j}[T_1, \dots, T_{r_j}] \to K$, $T_i \mapsto b_{ji}$, which is $B'_j$. So $U_j = \operatorname{Spec}B'_j$ is a regular open subscheme of $X_j$. Finally, if $V \in Z$, then $V \in W_j$ for some $j$, so $B'_j \subseteq V$, and the centre of $V$ on $X_j$ is the point $\mathfrak m_V \cap B'_j$ of $U_j$. $\square$

The proposition holds in every dimension and in every characteristic, and it is where the quasi-compactness of the Zariski-Riemann space enters Zariski's programme [Zar44b]. It reduces resolution, given local uniformization, to the following problem: given finitely many modifications $X_j \to X$, each regular over the part $W_j$ of the Zariski-Riemann space, find one modification that is regular over $W_1 \cup \dots \cup W_N$. For $N = 1$ the modification $X_1$ is already regular wherever valuations are centred, and if $X$ is proper this means that $X_1$ is a resolution of $X$. For $N = 2$ the obvious candidate is the join of $X_1$ and $X_2$, the closure of the generic point in $X_1 \times_X X_2$, which dominates both. It need not be regular over $W_1 \cup W_2$, by Example 2.1.4.

### Repairing the join of two regular models

**Worked example 24.7.2 (repairing the join).** Let $X = \mathbb A^3_k$, $X_1 = \operatorname{Bl}_{(x,y)}X$, $X_2 = \operatorname{Bl}_{(x,z)}X$, and let $J$ be their join, which is the blowup of $X$ along $(x, y)(x, z)$. We use the notation of Example 2.1.4: on the chart $\operatorname{Spec}k[x_1, y, z]$ of $X_1$, with $x = x_1y$, the join has the chart
$$H = V(x_1y - zt) \subseteq \operatorname{Spec}k[x_1, y, z, t], \qquad t = \frac{x_1y}z = \frac xz,$$
and $J$ is singular exactly at the origin $P$ of $H$ (Exercise 2.8.2).

*Step 1: the valuations centred at $P$.* A valuation $v$ of $K = k(x, y, z)$ with $k \subseteq \mathcal O_v$ is centred at $P$ exactly when $v(x_1), v(y), v(z), v(t) > 0$, that is, when $v(y) > 0$, $v(z) > 0$, $v(x) > v(y)$ and $v(x) > v(z)$. On $X_1$ the centre of such a $v$ is the origin of the chart $\operatorname{Spec}k[x_1, y, z]$. On $X_2$, the chart where $z$ generates $(x, z)$ is $\operatorname{Spec}k[t, y, z]$ with $x = tz$, and the centre of $v$ there is its origin. Both centres are regular points. So every valuation centred at $P$ is uniformized on $X_1$ and on $X_2$, and not on $J$.

*Step 2: one more blowup.* Let $Y = \operatorname{Bl}_PJ \to J$. Since $J$ is regular away from $P$, so is $Y$ away from the exceptional divisor, and it suffices to look at the blowup of $H$ at its origin. On the chart where $x_1$ generates the maximal ideal, put $y = x_1y'$, $z = x_1z'$, $t = x_1t'$. Then
$$x_1y - zt = x_1^2(y' - z't'),$$
and the strict transform of $H$ is $V(y' - z't') \subseteq \operatorname{Spec}k[x_1, y', z', t']$, the graph of the function $z't'$, which is regular with coordinates $x_1, z', t'$. On the chart where $y$ generates, the strict transform is $V(x_1' - z't')$ in the coordinates $x_1 = yx_1'$, $z = yz'$, $t = yt'$, again regular. The charts where $z$ or $t$ generates are obtained by exchanging $(x_1, y)$ with $(z, t)$, which preserves the equation up to sign, so they are regular too. So $Y$ is regular. The exceptional divisor $E$ is the projective quadric $V(x_1y - zt) \subseteq \mathbb P^3_k$, which is isomorphic to $\mathbb P^1_k \times \mathbb P^1_k$.

*Step 3: the result.* The composite $Y \to J \to X$ is a proper birational morphism from a regular scheme, and it factors through $X_1$ and through $X_2$, so $Y$ dominates both. The valuation $\operatorname{ord}_E$ of Example 2.1.4 has $\operatorname{ord}_E(x_1) = \operatorname{ord}_E(y) = \operatorname{ord}_E(z) = \operatorname{ord}_E(t) = 1$, hence $\operatorname{ord}_E(x) = 2$, and its centre on $Y$ is the generic point of $E$, a regular point. In this example the patching problem is solved by blowing up the singular point of the join. A small resolution of $H$ also exists, by blowing up a plane through $P$ instead of $P$ (Exercise 24.9.12); it is regular and dominates $X_1$ and $X_2$ as well, which shows that the repair is not unique.

The example is easy because the join has one isolated singular point of a known kind. In general the join of two modifications that are regular over $W_1$ and $W_2$ can have arbitrary singularities over $W_1 \cup W_2$, and a resolution of them is what one is trying to construct.

### Patching in dimension at most three

Zariski solved the patching problem for surfaces and threefolds in characteristic zero [Zar44]. His argument for threefolds compares two modifications through the factorization of birational morphisms of regular threefolds over the general point of a curve, and he used Bertini theorems that fail in characteristic $p$.

Abhyankar proved resolution of threefolds over algebraically closed fields of characteristic $p > 5$ [Abh66]. Cutkosky simplified the proof and divided it into five steps [Cut09]:

1. embedded resolution of surfaces in a regular threefold, and principalization of ideals on a regular threefold;
2. reduction to a model whose points have multiplicity at most $d! = 6$, after Albanese, which is where the hypothesis $p > 5$ enters;
3. local resolution at points of multiplicity less than $p$, by Jung's method, which gives local uniformization;
4. patching, by principalization, blowing up only where the relevant ideal is not invertible, and by the factorization of a birational morphism of regular threefolds over the general point of a curve, proved with the universal property of blowups instead of Bertini theorems;
5. a modification of the resolution, due to Cossart [Cos92], to make it an isomorphism over the regular locus.

Cutkosky observes that the patching argument of step 4 does not extend to higher dimensions.

Cossart and Piltant removed the hypothesis $p > 5$. In [CP08] they reduced resolution of threefolds to local uniformization on Artin-Schreier and purely inseparable coverings of regular schemes, and in [CP09] they proved that local uniformization and obtained resolution of quasi-projective threefolds over fields that are differentially finite over a perfect subfield, in every positive characteristic. They later proved resolution of quasi-excellent schemes of dimension at most $3$, without the embedded form [CP19]. Their patching again follows Zariski, and Piltant formulated the patching step in an axiomatic form [Pil].

**Theorem 24.7.3 (local uniformization in dimension 3 [CP08], [CP09], [CP19]).** Let $k$ be a field of characteristic $p > 0$ and $K/k$ a function field of transcendence degree $3$. Every valuation ring $V$ of $K$ with $k \subseteq V$ admits local uniformization.

Node: SG0000001F · Lean: `Singularity.localUniformization_three` (the statement only)

For fields that are differentially finite over a perfect subfield this is in [CP08], [CP09]. Over an arbitrary field of characteristic $p$ it follows from the resolution of threefolds of [CP19] (Theorem 1.5.4), since resolution implies local uniformization (Section 1.5).

### Why the argument stops at dimension three

In dimension $4$ both inputs of the patching are missing.

The first input is principalization of ideals on a regular scheme of dimension $4$, and with it embedded resolution of a hypersurface of dimension $3$ in a regular scheme of dimension $4$. This is not known in characteristic $p$, and Cutkosky calls it the fundamental open problem [Cut09]. The patching in step 4 uses principalization one dimension above the dimension being resolved; for threefolds this is Abhyankar's embedded resolution of surfaces.

The second input is a factorization of birational morphisms. Over the general point of a curve, a birational morphism of regular threefolds becomes a birational morphism of regular surfaces over a field, which is a composite of blowups of points. In dimension $4$ one needs the corresponding statement over the generic point of a surface, for birational morphisms of regular schemes of dimension $3$ over a field of transcendence degree $2$, and no such factorization is known in characteristic $p$.

Local uniformization itself is open in dimension $4$. Even granted it, patching in dimension $4$ is open:

**Conjecture 24.7.4 (patching in dimension 4).** Let $k$ be a field of characteristic $p$. If every valuation of every function field over $k$ of transcendence degree at most $4$ admits local uniformization, then every variety of dimension at most $4$ over $k$ has a resolution.

Node: SG0000001J · Lean: `Singularity.resolution_of_localUniformization_four`

Lean: the conjecture is stated, not proved, in the form: for each prime $p$, if local uniformization holds in every transcendence degree at most $4$ over every field of characteristic $p$, then every variety of dimension at most $4$ over a field of characteristic $p$ has a resolution.

In every dimension $n$, the book supplies local uniformization under hypotheses: over a perfect field, Statements O, X and T give Statement M by Theorem 17.5.1, and with the reduction to rank one of Novacoski and Spivakovsky they give local uniformization of every valuation of every function field (Corollary 17.5.2). Proposition 24.7.1 then gives finitely many modifications, each regular over a part of the Zariski-Riemann space. The patching of these modifications is still missing, and the book does not go this way.

### How the book patches

The book patches ideals, not models. Theorem 10.2.1, the abstract patching theorem, holds in every dimension. Its objects are stable ideals on one fixed scheme, standing for their normalized blowups, and its space is the compact normalized link of rank one seminorms (Chapter 7), not the Zariski-Riemann space. Two local answers are compared through mutual control at points of the link (Definition 9.2.3), and the glued answer is a new ideal on the same scheme. No join of two modifications is formed, no birational map between two modifications is factored, no bad locus is shrunk by Noetherian induction, and no valuation of rank greater than one occurs (Remark 8.5.3 and the notes to Chapter 10).

The price is that the local input is stronger and has to be verified on the frames of Chapter 11. The hypotheses P1 to P8 of Theorem 10.2.1 for the link of a frame come from the triple induction of Chapter 11, which needs Statement $\mathrm P_n(k)$ of Section 11.2, and from property (R) at every valuative point. Property (R) at points is what Statements M, F and C are meant to give, through a positive answer to Question 8.4.3, and Theorem 12.3.1 turns global property (R) into one blowup over every F-finite field. So the role played in Zariski's programme by local uniformization is played in the book by Statements M, F and C with Question 8.4.3, and the role of patching is played by Theorem 10.2.1 with Statement P (Theorem 8.5.1).

[Zariski's programme is complete in dimension at most $3$, where both local uniformization and patching are known]{.unproved latex-cmd="hbwarn"}. In every dimension, the reduction of Proposition 24.7.1 holds, and both steps are open in dimension at least $4$.
