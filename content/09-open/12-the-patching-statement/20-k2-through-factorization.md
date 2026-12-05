---
title: K2 through factorization
nodes: [SG000000BQ, SG000000BV, SG000000C0, SG000000C6, SG000000C9, SG000000CC]
sources: [Har, Mat, EGA4, ZS2, CP19, CJS20, Stacks, Abh56, Kar03, Cut99, Gow05, KK05, AT19, KKMS, Ful93]
status: drafted
drafted_by: writer
reviewed_by: []
---
## K2 through factorization

In dimension 3 the patching of local resolutions uses two inputs (Section 12.19, the subsection on the literature). The first is a principalization that changes nothing where the ideal is already principal. The second is a structure theorem for birational morphisms of regular schemes over the generic points of curves. In dimension 4 the first input is the kernel K1. The second input is the place where the proof of Theorem 3.24.13 needs factorization: Claim A of that proof asks for direct factorization of regular local rings of dimension 3 ($\mathrm{Fac}_3^L$), and Construction 3.24.19 shows that $\mathrm{Fac}_3^L$ is false (Theorem 3.24.20). The kernel K2 (Conjecture 12.1.10) is what is left of Claim A. Section 12.19 asks what form of K2 makes the method do the work. This section asks a different question. What is the weakest statement about factorization in dimension 3 that still gives the condition (A$^{\rm w}$)? Which parts of it are known in characteristic $p$? And does it collapse to $\mathrm{Fund}_4$ in the way that the Lean form of K2 does (Remark 3.67.17, part 1)?

The section has four parts. First, we give exact forms of (A$^{\rm w}$) and of Claim A [P]. The set $\Phi \cap A$ is the set of the points over which the morphism $W = \beta^{-1}(U_1) \to A$ is not a local isomorphism (Proposition 12.20.1). Each point that can start a bad chain lies over a local ring of $V_1$ of dimension at most 3 (Proposition 12.20.2). The condition (A$^{\rm w}$) is a statement on the connected components of $\Phi \cap A$ (Theorem 12.20.3). Claim A says that each point of $A$ whose closure meets $L$ is a local ring of $W$ (Corollary 12.20.4), and it is exactly the form of (A$^{\rm w}$) that holds for every choice of the regular open set (Proposition 12.20.5). Example 12.20.6 shows a point with $d = 2$ in $\Phi \cap A$ for a strong pair.

Second, we define the statement $\mathrm{DF}_L$ of direct factorization near $L$ and the strong form $\mathrm{Fund}_4^{\rm str}$ of $\mathrm{Fund}_4$ (Definition 12.20.7), and we place them [P]:
$$\mathrm{Fund}_4^{\rm str} \Rightarrow \mathrm{DF}_L \Rightarrow \mathrm{Fund}_4 \quad \text{(the second arrow with K1)}.$$
Without the word "strong", $\mathrm{DF}_L$ collapses to $\mathrm{Fund}_4$ (Proposition 12.20.9). A strong pair whose join is regular at $L$ gives $\mathrm{Fund}_4^{\rm str}$ with no conjecture (Proposition 12.20.10). Strong K1 and a projective resolution that is an isomorphism over the regular locus give $\mathrm{Fund}_4^{\rm str}$ [C], and each toric triple satisfies $\mathrm{Fund}_4^{\rm str}$ in each characteristic (Proposition 12.20.11). In Construction 3.24.19 the trivial witness fails, but $\mathrm{DF}_L$ holds (Example 12.20.12).

Third, we study the local content in dimension at most 3. Weak relative factorization holds in each characteristic (Proposition 12.20.14) [P]. Relative strong factorization at one point gives a modification of $V_2$ that keeps $L$ regular (Proposition 12.20.15) [P]. Relative strong factorization holds when the local ring of $V_2$ has dimension 2 (Theorem 12.20.17) [P], and this covers the surface $S_{13}$ of Construction 3.24.19. Local strong factorization holds along each valuation whose residue field is transcendental (Theorem 12.20.18) [P]. Remark 12.20.19 treats the Abhyankar valuations of rank 2 or 3 with an algebraic residue field [C]. Fourth, Problem 12.20.20 lists what is open.

The lesson of the section is this. The local statements in dimension 3 are not the obstruction. Each point that matters has a local solution in each characteristic, from principalization in dimension 3. What is open is global: one composite of blowups for all the points at once (the gluing), together with relative strong factorization at the generic points of curves. The word "strong" in $\mathrm{DF}_L$ carries the content. Without it, $\mathrm{DF}_L$ is $\mathrm{Fund}_4$ again.

### Conventions

In this section $k$ is an algebraically closed field of any characteristic, and $K/k$ is a function field of transcendence degree 4. The results that use [CP19] or [CJS20] hold in each characteristic. The results that use K1 or strong K1 are conditional on them.

We fix a triple $(V_0, V_1, N)$ as in $\mathrm{Fund}_4$ (Definition 12.6.1), with $U_i = \mathrm{Reg}\, V_i$. An admissible pair $(V_2, V_3)$ is as in Definition 3.67.1, with the morphisms $\pi \colon V_2 \to V_0$, $\alpha \colon V_2 \to V_1$ and $\beta \colon V_3 \to V_1$, and with $\gamma \colon V_3 \dashrightarrow V_2$ a morphism on $\beta^{-1}(U_1)$. The pair is *strong* if $\beta^{-1}(U_1) \to U_1$ is a composite of blowups along regular centers. We write $U_2 = \mathrm{Reg}\, V_2$, $\Phi$ for the fundamental locus of $\gamma^{-1} \colon V_2 \dashrightarrow V_3$, $L$ for the set of Lemma 3.67.2, and
$$W = \beta^{-1}(U_1), \qquad A = \alpha^{-1}(U_1), \qquad B = A \setminus U_2.$$
By Proposition 12.20.1, $\gamma$ maps $W$ into $A$, and we write $\gamma_A \colon W \to A$ for the restriction. The condition (A$^{\rm w}$) asks for an open set $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$ and $\overline{\Phi \cap \tilde U_2} \cap A \subseteq \tilde U_2$. All closures are taken in $V_2$. *Claim A* for the pair is the statement of the proof of Theorem 3.24.13: each irreducible component of $\Phi$ that meets $L$ lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$.

We put
$$E_L = \{\zeta \in A : \overline{\{\zeta\}} \cap L \ne \emptyset\}.$$
For $\zeta \in A$ we put $R_\zeta = \mathcal{O}_{V_1, \alpha(\zeta)}$, $T_\zeta = \mathcal{O}_{V_2, \zeta}$ and $d(\zeta) = \dim \overline{\{\alpha(\zeta)\}}$. Let $X$ be a scheme with a morphism to $U_1$, for example $W$. A point $\zeta \in A$ is *realized by $X$* if there is $x \in X$ with $\mathcal{O}_{X, x} = \mathcal{O}_{V_2, \zeta}$ as subrings of $K$. A point is *reachable from $V_1$* as in Definition 3.70.1. For a second normal projective model $V_2'$ with morphisms to $V_0$ and $V_1$ we write $\alpha'$, $A'$, $L'$ and $E_{L'}$ for the same objects on $V_2'$.

K1 is $\mathrm{Princ}_4^{\rm w}(k)$ (Definition 12.7.10, part 1, and Conjecture 12.8.4). *Strong K1* is $\mathrm{Princ}_4(k)$ (Conjecture 3.24.7 and Definition 12.7.10, part 3): for a regular quasi-projective 4-fold $U$ and a nonzero coherent ideal $I$ on $U$ there is a composite of blowups along regular centers, each center in the locus where the transform of $I$ is not invertible, such that $I$ becomes invertible. We write $\mathrm{Res}_4^{\rm iso, pr}(k)$ for the projective form of $\mathrm{Res}_4^{\rm iso}(k)$, as in Section 12.19. Monoidal transforms, direct factorization and local strong factorization are as in Definition 12.8.9. A monoidal transform is a local ring of a blowup, so its dimension can be smaller than the dimension of the ring that we start from. $\mathrm{RSF}(R, S)$ is Definition 12.8.16 (Definition 3.25.8).

We use these standard facts.

- (F1) If a point of a scheme lies in an open set, then each generization of the point lies in the open set.
- (F2) A nonempty open subset of an irreducible space is irreducible and dense in it.
- (F3) The set $\Phi$ is closed and has codimension at least 2 in $V_2$ (Lemma 12.2.23 and Theorem 12.2.24), and it has finitely many irreducible components.
- (F4) A variety over $k$ is a Jacobson scheme, so each nonempty locally closed subset of $V_2$ contains a closed point of $V_2$.
- (F5) For a point $x$ of a variety $X$, $\dim \mathcal{O}_{X, x} + \dim \overline{\{x\}} = \dim X$ [Har, Exercise II.3.20].

### What the literature says

Three results in dimension at most 3 hold in each characteristic, and this section uses them all. Cossart and Piltant prove strong principalization for regular excellent schemes of dimension 3 [CP19, Proposition 4.4]: for a nonzero ideal sheaf $I$ there is a sequence of blowups along regular integral centers, each in the locus where the transform of $I$ is not locally principal, after which $I$ is locally principal. Abhyankar proves that a regular local ring of dimension 2 that dominates another one with the same fraction field is an iterated quadratic transform of it [Abh56, Theorem 3], [CP19, Proposition 4.2]. Cossart, Jannsen and Saito prove embedded resolution of a reduced closed subscheme of dimension at most 2 of a regular excellent scheme of any dimension, by blowups along regular centers in the singular locus of the strict transforms [CJS20, Theorem 0.2]. In dimension 2, a proper birational morphism between regular integral Noetherian schemes of dimension 2 is a sequence of blowups in closed points [Stacks, Tag 0C5R].

For factorization in dimension 3 the state is this. Direct factorization ($\mathrm{Fac}_3$) is false (Theorem 3.24.20 and Corollary 12.8.13). Local strong factorization is a theorem of Cutkosky in characteristic 0 [Cut97], [Cut99]. Karu proves local strong factorization for toric birational maps in each characteristic [Kar03, Theorem 0.2], and in characteristic 0 for varieties [Kar03, Theorem 0.1], through Cutkosky's monomialization. Global strong factorization is open, even for toric varieties [Kar03, Remark 0.3]. Weak factorization of regular schemes of dimension 3 in characteristic $p$ would follow from functorial resolution in dimension 4 [AT19, Theorem 1.3.3, part 2], which is open. Local monomialization fails in characteristic $p$ already in dimension 2, but the known examples are finite extensions of fields with defect, not birational inclusions (Cutkosky, arXiv:1912.03546 and arXiv:2111.12818). We found no result in characteristic $p$ on local factorization of birational extensions of regular local rings of dimension 3 along zero-dimensional valuations that are not Abhyankar.

### Exact forms of (A$^{\rm w}$) and of Claim A

**Proposition 12.20.1 ($\Phi$ over the regular locus of $V_1$).** Let $(V_2, V_3)$ be an admissible pair.

1. The morphism $\gamma$ maps $W$ into $A$, and $\gamma_A \colon W \to A$ is proper and birational.
2. For $\zeta \in A$ these are equivalent: (a) $\zeta \notin \Phi$; (b) $\gamma_A$ is an isomorphism over an open neighborhood of $\zeta$ in $A$; (c) $\zeta$ is realized by $W$. In (c) the point $w$ is the only point of $W$ over $\zeta$.
3. So $\Phi \cap A$ is the set of the points of $A$ over which $\gamma_A$ is not a local isomorphism. An irreducible component of $\Phi$ meets $A$ if and only if it is the closure of an irreducible component of $\Phi \cap A$. The condition (A$^{\rm w}$) holds if and only if there is an open set $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$ and $\overline{\Phi \cap A \cap \tilde U_2} \cap A \subseteq \tilde U_2$. So (A$^{\rm w}$) depends only on $V_2$, $L$ and $\gamma_A$.

Lean: none.

Status: proved here.

*Proof.* (1) On $W$ the morphisms $\alpha \circ \gamma$ and $\beta$ agree on a dense open set, $W$ is reduced and $V_1$ is separated, so $\alpha \circ \gamma = \beta$ on $W$. So $\gamma(W) \subseteq \alpha^{-1}(U_1) = A$. The morphism $W \to U_1$ is proper, because it is the base change of the projective morphism $\beta$, and $A \to U_1$ is separated. So $\gamma_A$ is proper [Har, Corollary II.4.8]. It is birational, because $\gamma$ is.

(2) (a) gives (c). Let $g \colon O \to V_3$ be a morphism on an open neighborhood $O$ of $\zeta$ that represents $\gamma^{-1}$, and put $w = g(\zeta)$. As in part 1, $\beta \circ g = \alpha$ on $O$, so $\beta(w) = \alpha(\zeta) \in U_1$ and $w \in W$. The morphism $\gamma \circ g$ is defined on the open neighborhood $g^{-1}(W)$ of $\zeta$, and it is the identity on a dense open set. Since $V_2$ is separated, $\gamma(w) = \zeta$. The local homomorphisms that $g$ and $\gamma$ give are inclusions of subrings of $K$, so $\mathcal{O}_{W, w} \subseteq \mathcal{O}_{V_2, \zeta} \subseteq \mathcal{O}_{W, w}$, and the two rings are equal.

(c) gives (a). Let $\mathcal{O}_{W, w} = \mathcal{O}_{V_2, \zeta}$. The morphism $\operatorname{Spec} \mathcal{O}_{V_2, \zeta} = \operatorname{Spec} \mathcal{O}_{W, w} \to W \subseteq V_3$ extends to a morphism on an open neighborhood of $\zeta$, because $V_3$ is of finite type over $k$ [EGA4, Proposition 8.13.1]. It agrees with $\gamma^{-1}$ at the generic point, so $\gamma^{-1}$ is defined at $\zeta$.

(a) gives (b). Let $O$ and $g$ be as above, and put $O' = O \cap A$. Then $g(O') \subseteq W$, and $s = g|_{O'}$ is a section of $\gamma_A$ over $O'$. A section of a separated morphism is a closed immersion, so $s(O')$ is closed in $\gamma_A^{-1}(O')$. This set is a nonempty open subset of the integral scheme $W$, so it is irreducible (F2), and $s(O')$ contains its generic point. So $s(O') = \gamma_A^{-1}(O')$. A closed immersion onto a reduced scheme is an isomorphism, so $\gamma_A$ is an isomorphism over $O'$.

(b) gives (a). The inverse of $\gamma_A$ over the neighborhood is a morphism into $W \subseteq V_3$ that agrees with $\gamma^{-1}$ at the generic point.

The last sentence of part 2. Let $w' \in W$ with $\gamma(w') = \zeta$. Then $\mathcal{O}_{W, w'}$ dominates $\mathcal{O}_{V_2, \zeta} = \mathcal{O}_{W, w}$. A valuation ring of $K$ that dominates $\mathcal{O}_{W, w'}$ has both $w$ and $w'$ as centers on $W$. Since $W$ is separated, $w = w'$ [Har, Exercise II.4.5].

(3) The first sentence is part 2. Let $\Gamma$ be a component of $\Phi$ that meets $A$. Then $\Gamma \cap A$ is a nonempty open subset of $\Gamma$, so it is irreducible and dense in $\Gamma$ (F2). It is closed in $\Phi \cap A$, and an irreducible subset of $\Phi \cap A$ that contains it has its closure in a component of $\Phi$ that contains $\Gamma$, which is $\Gamma$. So $\Gamma \cap A$ is a component of $\Phi \cap A$ with closure $\Gamma$. Conversely, let $C$ be a component of $\Phi \cap A$, and let $\Gamma$ be a component of $\Phi$ that contains $C$. Then $\Gamma \cap A$ is irreducible and contains $C$, so $\Gamma \cap A = C$, and $\overline{C} = \Gamma$. For the condition (A$^{\rm w}$), the set $\Phi \cap \tilde U_2 \setminus A$ lies in the closed set $\alpha^{-1}(\mathrm{Sing}\, V_1)$, which does not meet $A$. So $\overline{\Phi \cap \tilde U_2} \cap A = \overline{\Phi \cap A \cap \tilde U_2} \cap A$. $\square$

**Proposition 12.20.2 (where the bad points are).** Let $(V_2, V_3)$ be an admissible pair.

1. $L \cap A = \emptyset$.
2. $E_L \subseteq U_2$.
3. $\overline{B} \cap L = \emptyset$.
4. For each $\zeta \in E_L$ we have $d(\zeta) \ge 1$, so $\dim R_\zeta = 4 - d(\zeta) \le 3$. Also $T_\zeta$ is regular and $\dim T_\zeta \le \dim R_\zeta$.

Lean: none. The planned Lean items for parts 1 to 3 are not on `main`.

Status: proved here.

*Proof.* (1) By Lemma 3.67.2, $\alpha(L) \subseteq \mathrm{Sing}\, V_1$. (2) A point of $E_L$ is a generization of a point of $L \subseteq U_2$, and $U_2$ is open (F1). (3) $B \subseteq V_2 \setminus U_2$, which is closed, and $L \subseteq U_2$. (4) Let $p \in \overline{\{\zeta\}} \cap L$. Then $\alpha(p) \in \overline{\{\alpha(\zeta)\}}$ and $\alpha(p) \in \mathrm{Sing}\, V_1$, while $\alpha(\zeta) \in U_1$. So $\alpha(\zeta) \ne \alpha(p)$, the point $\alpha(\zeta)$ is not closed, and $d(\zeta) \ge 1$. By (F5), $\dim R_\zeta = 4 - d(\zeta)$. The ring $T_\zeta$ is regular by part 2. The morphism $\alpha$ maps $\overline{\{\zeta\}}$ onto a dense subset of $\overline{\{\alpha(\zeta)\}}$, so $d(\zeta) \le \dim \overline{\{\zeta\}}$, and (F5) gives $\dim T_\zeta = 4 - \dim \overline{\{\zeta\}} \le \dim R_\zeta$. $\square$

Part 4 is the reason why K2 is a question about regular local rings of dimension at most 3: each point of $A$ that can start a bad chain lies over a point of $V_1$ whose local ring has dimension at most 3.

**Theorem 12.20.3 (the chain criterion on connected components).** Let $(V_2, V_3)$ be an admissible pair, and let $C_1, \dots, C_r$ be the connected components of $\Phi \cap A$. Then (A$^{\rm w}$) holds if and only if no $C_j$ satisfies both $C_j \cap B \ne \emptyset$ and $\overline{C_j} \cap L \ne \emptyset$.

Lean: none. The chain criterion that it rewrites, Theorem 3.67.4, is `Singularity.weakPatching_iff_not_hasBadChain`.

Status: proved here.

*Proof.* We use Theorem 3.67.4 with $X = V_2$, the open set $U = U_2$, the set $L \subseteq U_2$ and the components $\Gamma_1, \dots, \Gamma_n$ of $\Phi$, with generic points $\eta_i$. Let $I$ be the set of the $i$ with $\Gamma_i \cap A \ne \emptyset$. The set $A$ is open. So for $i \in I$ the set $\Gamma_i \cap A$ is irreducible, so connected, and its closure is $\Gamma_i$ (F2). Also $\Phi \cap A$ is the union of the $\Gamma_i \cap A$ with $i \in I$. Let $\sim$ be the equivalence relation on $I$ generated by the links $i \to j$, that is, by $\Gamma_i \cap \Gamma_j \cap A \ne \emptyset$. For a class $c$ put $M_c = \bigcup_{i \in c} (\Gamma_i \cap A)$. It is connected, because it is a finite union of connected sets that the links join. If a point of $\Gamma_i \cap A$ with $i \in c$ lies in $\Gamma_j \cap A$ with $j \in I$, then $i \to j$ is a link, so $j \in c$. So different classes give disjoint sets. Each $M_c$ is closed in $\Phi \cap A$, and there are finitely many classes, so each $M_c$ is also open in $\Phi \cap A$. So the sets $M_c$ are the connected components $C_j$, and $\overline{M_c} = \bigcup_{i \in c} \Gamma_i$.

Let $i_0, \dots, i_m$ be a bad chain. Each $\Gamma_{i_k}$ meets $A$: for $k < m$ because of the link, and for $k = m$ because $\Gamma_{i_m}$ meets $B \subseteq A$. So all the $i_k$ lie in $I$ and in one class $c$. Then $M_c$ meets $B$, because it contains $\Gamma_{i_m} \cap B$, and $\overline{M_c} \supseteq \Gamma_{i_0}$ meets $L$. Conversely, let $M_c$ meet $B$ and let $\overline{M_c}$ meet $L$. Then some $\Gamma_i$ with $i \in c$ meets $L$, some $\Gamma_j$ with $j \in c$ meets $B$, and a sequence of links in $c$ goes from $i$ to $j$. This is a bad chain. Theorem 3.67.4 finishes the proof. $\square$

By Proposition 12.20.1, Theorem 12.20.3 says: (A$^{\rm w}$) fails exactly when some connected component of the locus where $\gamma_A$ is not a local isomorphism comes near $L$ and contains a singular point of $V_2$.

**Corollary 12.20.4 (the pointwise form of Claim A).** Let $(V_2, V_3)$ be an admissible pair. These statements are equivalent.

1. Claim A holds.
2. No component of $\Phi$ meets both $L$ and $A$.
3. $\Phi \cap E_L = \emptyset$.
4. Each point of $E_L$ is realized by $W$.
5. There is an open set $O \supseteq L$ such that $\gamma_A$ is an isomorphism over $O \cap A$.

If they hold, then (A$^{\rm w}$) holds. Let $\zeta \in \Phi \cap E_L$ be the generic point of a component of $\Phi$. Then $d(\zeta) \in \{1, 2\}$. If $d(\zeta) = 2$, then $\dim T_\zeta = \dim R_\zeta = 2$. If $d(\zeta) = 1$, then $\dim R_\zeta = 3$ and $\dim T_\zeta \in \{2, 3\}$.

Lean: none.

Status: proved here.

*Proof.* (1) and (2) are equivalent, because a component lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$ if and only if it does not meet $A$. (2) gives (3): if $\zeta \in \Phi \cap E_L$, the component of $\Phi$ through $\zeta$ contains $\overline{\{\zeta\}}$, so it meets $L$, and it contains $\zeta \in A$. (3) gives (2): if a component $\Gamma$ meets $L$ and $A$, then its generic point $\eta_\Gamma$ lies in $A$ (F1, F2), and $\overline{\{\eta_\Gamma\}} = \Gamma$ meets $L$, so $\eta_\Gamma \in \Phi \cap E_L$. (3) and (4) are equivalent by Proposition 12.20.1, part 2. (2) gives (5): let $O$ be the complement of the union of the components of $\Phi$ that meet $A$. It is open, it contains $L$ by (2), and $O \cap A \cap \Phi = \emptyset$, so Proposition 12.20.1, part 2, applies at each point of $O \cap A$. (5) gives (2): if a component $\Gamma$ meets $L$ and $A$, then $\eta_\Gamma \in O$ (F1) and $\eta_\Gamma \in A$, and $\eta_\Gamma \in \Phi$, which contradicts Proposition 12.20.1, part 2. If (2) holds, then (A$^{\rm w}$) holds by Corollary 3.67.5, part 3.

For the dimensions: $\dim \overline{\{\zeta\}} \le 2$ by (F3), $d(\zeta) \ge 1$ by Proposition 12.20.2, part 4, and $d(\zeta) \le \dim \overline{\{\zeta\}}$. If $d(\zeta) = 2$, then $\dim \overline{\{\zeta\}} = 2$, and (F5) gives $\dim T_\zeta = \dim R_\zeta = 2$. If $d(\zeta) = 1$, then $\dim R_\zeta = 3$ and $\dim T_\zeta = 4 - \dim \overline{\{\zeta\}} \in \{2, 3\}$. $\square$

**Proposition 12.20.5 (the minimality of Claim A).** Let $(V_2, V_3)$ be an admissible pair. Claim A holds if and only if, for each open set $U'$ with $L \subseteq U' \subseteq U_2$, the condition (A$^{\rm w}$) holds with $U'$ in the place of $U_2$, that is, with $A \setminus U'$ in the place of $B$.

Lean: none.

Status: proved here.

*Proof.* If Claim A holds, then no component of $\Phi$ that meets $L$ meets $A$. Such a component has no link and does not meet $A \setminus U'$, so there is no bad chain for any $U'$, and Theorem 3.67.4 applies. Conversely, let a component $\Gamma$ meet $L$ and $A$. The set $\Gamma \cap A$ is open in $\Gamma$, so by (F4) it contains a closed point $q$ of $V_2$. Then $q \notin L$ by Proposition 12.20.2, part 1. So $U' = U_2 \setminus \{q\}$ is open and contains $L$, and $\Gamma$ meets $L$ and $A \setminus U'$. This is a bad chain of length 0 for $U'$, and (A$^{\rm w}$) fails for $U'$ by Theorem 3.67.4. $\square$

So Claim A is exactly the form of (A$^{\rm w}$) that uses no information on where $V_2$ is singular over $\mathrm{Reg}\, V_1$. A statement that is meant to give (A$^{\rm w}$) for each $V_2$, with no control of $B$, must give Claim A. In this sense the statements of the next subsection, which give Claim A, are the weakest statements of factorization type. A statement that uses $B$, for example $B = \emptyset$, is of resolution type.

**Example 12.20.6 (a point with $d = 2$ in $\Phi \cap A$ for a strong pair).** Lemma 3.24.11 says that the points $\zeta$ with $\dim T_\zeta = \dim R_\zeta = 2$ are never in $\Phi$ when $W \to U_1$ is a principalization of the ideal $\mathcal{K}$ of $V_2 = \mathrm{Bl}_{\mathcal{K}} V_1$ with centers in the locus where the transform of $\mathcal{K}$ is not invertible. This fails for a general strong pair. Let $V_0 = V_1 = \mathbb{P}^4_k$, let $S \subset \mathbb{P}^4_k$ be a plane, and let $V_2 = \mathrm{Bl}_S \mathbb{P}^4_k$. The normal bundle of $S$ is $\mathcal{O}(1)^{\oplus 2}$, so the exceptional divisor is $S \times \mathbb{P}^1$, and it has a section $\sigma(S)$ over $S$. Let $V_3 = \mathrm{Bl}_{\sigma(S)} V_2$. Then $U_1 = V_1$, $L = \emptyset$, and $(V_2, V_3)$ is a strong admissible pair: $V_3 \to V_1$ is a composite of two blowups along regular centers, and $\gamma$ is the blowup morphism. The fundamental locus of $V_2 \dashrightarrow V_3$ is $\sigma(S)$, so its generic point $\zeta$ lies in $\Phi \cap A$, with $d(\zeta) = 2$ and $\dim T_\zeta = \dim R_\zeta = 2$. Here $L = \emptyset$, so $\zeta \notin E_L$, and we do not build an example with $\zeta \in E_L$.

Lean: none.

Status: proved here.

The case $d = 2$ is easy for another reason. Let $\zeta \in E_L$ with $d(\zeta) = 2$ and $\dim T_\zeta = 2$. Then $T_\zeta$ is regular (Proposition 12.20.2, part 2) and dominates $R_\zeta$, so it is an iterated quadratic transform of $R_\zeta$ [CP19, Proposition 4.2], and $\zeta$ is reachable from $V_1$. So the points with $d = 2$ go with the points with $d = 1$ in the next subsection.
