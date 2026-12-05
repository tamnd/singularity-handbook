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

### Direct factorization near $L$

A *$\mathrm{Fund}_4$ model* for the triple is a normal projective model of $K/k$ that dominates $V_0$ and $V_1$ and is regular at the center of each valuation in $N$ (Definition 12.6.1). For a model $V$ that dominates $V_1$ we write $\alpha_V \colon V \to V_1$.

**Definition 12.20.7 ($\mathrm{DF}_L$, $\mathrm{DF}_L^{\rm rel}$, $\mathrm{DF}_L^{\rm w}$ and $\mathrm{Fund}_4^{\rm str}$).** Let $(V_0, V_1, N)$ be a triple.

1. $\mathrm{DF}_L$ (direct factorization near $L$) for the triple is the statement: there are a normal projective model $V_2'$ that dominates $V_0$ and $V_1$, with $L' \subseteq \mathrm{Reg}\, V_2'$, and a composite $W \to U_1$ of blowups along regular centers, such that each point of $E_{L'}$ is realized by $W$. The scheme $W$ need not dominate $A'$.
2. $\mathrm{DF}_L^{\rm rel}$ for a strong admissible pair $(V_2, V_3)$ is the same statement, with the additional condition that $V_2'$ has a morphism $V_2' \to V_2$ that is a composite of blowups along centers that are regular at their points of $U_2$ (the control of Problem 3.67.16).
3. $\mathrm{DF}_L^{\rm w}$ is the same statement as $\mathrm{DF}_L$, except that $W$ is only a regular integral scheme with a projective birational morphism $W \to U_1$.
4. $\mathrm{Fund}_4^{\rm str}$ for the triple is the statement: there is a $\mathrm{Fund}_4$ model $V$ such that $\alpha_V^{-1}(U_1) \to U_1$ is a composite of blowups along regular centers.

Lean: none.

Status: definition.

So $\mathrm{DF}_L$ asks only for local rings. Each point of $A'$ whose closure meets $L'$ must have its local ring among the local rings of one composite of blowups of $U_1$ along regular centers. By Proposition 12.20.2, part 4, each such local ring lies over a regular local ring of $V_1$ of dimension at most 3.

**Theorem 12.20.8 ($\mathrm{DF}_L$, strong pairs and $\mathrm{Fund}_4$).** Let $(V_0, V_1, N)$ be a triple.

1. If some strong admissible pair $(V_2', V_3)$ satisfies Claim A, then $\mathrm{DF}_L$ holds, with this $V_2'$ and with $W = \beta^{-1}(U_1)$.
2. Assume strong K1, that is, $\mathrm{Princ}_4(k)$ (Conjecture 3.24.7) for regular quasi-projective 4-folds, with the centers in the locus where the transform of the ideal is not invertible. If $\mathrm{DF}_L$ holds with the model $V_2'$, then there is a model $V_3$ such that $(V_2', V_3)$ is a strong admissible pair that satisfies Claim A, so also (A$^{\rm w}$).
3. Assume K1 in the quasi-projective form. If $\mathrm{DF}_L^{\rm w}$ holds for the triple, in particular if $\mathrm{DF}_L$ holds, then the conclusion of $\mathrm{Fund}_4$ holds for the triple.

Lean: none for parts 1 and 2. The hypothesis of part 3 is the statement `Singularity.WeakPrincipalizationFourQP` (file `Singularity/Statements/PrincipalizationQP.lean`). Part 3 itself is not in Lean.

Status: part 1 is proved here. Part 2 is conditional on Conjecture 3.24.7. Part 3 is conditional on K1.

*Proof.* (1) Property 2 of Definition 3.67.1 gives $L' \subseteq \mathrm{Reg}\, V_2'$. By Corollary 12.20.4, (1) gives (4), so each point of $E_{L'}$ is realized by $W = \beta^{-1}(U_1)$. The pair is strong, so $W \to U_1$ is a composite of blowups along regular centers.

(2) Let $W$ be the composite of blowups of the definition. The morphism $\alpha' \colon V_2' \to V_1$ is projective and birational, and $V_1$ is projective, so $V_2' = \mathrm{Bl}_{\mathcal{K}'} V_1$ for a coherent ideal $\mathcal{K}'$ [Har, Theorem II.7.17], and $A' = \mathrm{Bl}_{\mathcal{K}'|_{U_1}} U_1$. The scheme $W$ is a regular quasi-projective 4-fold, because a composite of blowups of a quasi-projective scheme is projective over it. By strong K1 there is a composite $W' \to W$ of blowups along regular centers, each center in the locus where the transform of $\mathcal{K}' \mathcal{O}_W$ is not invertible, such that $\mathcal{K}' \mathcal{O}_{W'}$ is invertible.

Let $w \in W$ realize $\zeta \in E_{L'}$. The image of $w$ in $U_1$ is $\alpha'(\zeta)$, because $\mathcal{O}_{W, w} = \mathcal{O}_{V_2', \zeta}$ dominates the local rings of both points and $U_1$ is separated. So $\mathcal{K}' \mathcal{O}_{W, w} = \mathcal{K}' \mathcal{O}_{A', \zeta}$, and this ideal is invertible, because $A'$ is the blowup of $\mathcal{K}'$. So $w$ is not in the first center. The first blowup is an isomorphism over a neighborhood of $w$, the point over $w$ has the same local ring, and the transform of the ideal is invertible there. By induction no center contains the point over $w$, and the point of $W'$ over $w$ realizes $\zeta$. Here the condition on the centers is used: a principalization with arbitrary regular centers would not do.

The ideal $\mathcal{K}' \mathcal{O}_{W'}$ is invertible, so $W' \to U_1$ factors through $A'$ [Har, Proposition II.7.14]. The morphism $W' \to U_1$ is projective and birational and $U_1$ is quasi-projective, so $W' = \mathrm{Bl}_H U_1$ for a coherent ideal $H$ [Har, Theorem II.7.17]. Let $H^\sharp$ be the extension of $H$ to $V_1$ of Lemma 12.7.7, part 1, and let $V_3$ be the normalization of $\mathrm{Bl}_{H^\sharp} V_1$, with $\beta \colon V_3 \to V_1$. Blowups commute with restriction to open sets, and $W'$ is regular, so normal. So $\beta^{-1}(U_1) \cong W'$, and $\gamma$ is the morphism $W' \to A' \subseteq V_2'$ on it. So $(V_2', V_3)$ is a strong admissible pair: property 1 is in the definition of $\mathrm{DF}_L$, property 2 is $L' \subseteq \mathrm{Reg}\, V_2'$, property 3 holds because $W'$ is regular, and property 4 holds by the morphism $W' \to A'$. Each point of $E_{L'}$ is realized by $W' = \beta^{-1}(U_1)$, so Claim A holds by Corollary 12.20.4, (4) gives (1), and (A$^{\rm w}$) holds by the same corollary.

(3) Let $W$ be as in $\mathrm{DF}_L^{\rm w}$. It is projective over the quasi-projective $U_1$, so it is a regular quasi-projective 4-fold. Run the proof of part 2 with K1 in the place of strong K1. By Lemma 12.7.9, $\mathcal{K}' \mathcal{O}_W = \mathcal{O}_W(-D) \cdot I''$, and $V(I'')$ is the locus where $\mathcal{K}' \mathcal{O}_W$ is not invertible. K1 gives a projective birational $\sigma \colon W' \to W$ with $W'$ regular, $\mathcal{K}' \mathcal{O}_{W'}$ invertible, and $\sigma$ an isomorphism over $W \setminus V(I'')$. A point $w$ that realizes a point of $E_{L'}$ is not in $V(I'')$, as in part 2, so the point of $W'$ over $w$ realizes the same point. The rest of the proof of part 2 gives an admissible pair $(V_2', V_3)$, not strong in general, that satisfies Claim A, so (A$^{\rm w}$). The proof of Theorem 12.7.13, Steps 5 and 6, uses only properties 1 to 4 of Definition 3.67.1, the condition (A$^{\rm w}$) and K1 on a regular quasi-projective open set, as in the proof of Theorem 12.19.4, part 1. So it applies to $(V_2', V_3)$ and gives the conclusion of $\mathrm{Fund}_4$. $\square$

So, for the purpose of T8, the factorization content of K2 is $\mathrm{DF}_L$, and given K1 the weak form $\mathrm{DF}_L^{\rm w}$ does the same work. The next proposition shows that the weak form is $\mathrm{Fund}_4$ again.

**Proposition 12.20.9 (the weak form collapses).** $\mathrm{Fund}_4$ for the triple gives $\mathrm{DF}_L^{\rm w}$, with no use of K1. So, given K1, $\mathrm{DF}_L^{\rm w}$ is equivalent to $\mathrm{Fund}_4$ for the triple.

Lean: none.

Status: the direction from $\mathrm{Fund}_4$ to $\mathrm{DF}_L^{\rm w}$ is proved here. The other direction is conditional on K1 (Theorem 12.20.8, part 3).

*Proof.* Let $V$ be a $\mathrm{Fund}_4$ model and put $V_2' = V$. As in the proof of Proposition 3.67.3, part 2, each point of $V$ over $U_1$ or over $U_0$ is the center of a valuation in $N$, so it is regular. So $L' \subseteq \pi'^{-1}(U_0) \subseteq \mathrm{Reg}\, V$ by Lemma 3.67.2, and $A' \subseteq \mathrm{Reg}\, V$. Put $W = A'$. It is regular and integral, $W \to U_1$ is projective and birational, and each point of $A'$, in particular each point of $E_{L'}$, is realized by $W$. The other direction is Theorem 12.20.8, part 3. $\square$

So the whole content of $\mathrm{DF}_L$ that is not already $\mathrm{Fund}_4$ is the word "strong": the points of $E_{L'}$ must be local rings of a composite of blowups of $U_1$ along regular centers.

**Proposition 12.20.10 (the join form).** Let $(V_2, V_3)$ be a strong admissible pair. Let $\Gamma \subseteq V_2 \times_k V_3$ be the closure of the graph of $V_2 \dashrightarrow V_3$, with the reduced structure and the projections $p$ and $q$, and let $V_2^+$ be the normalization of $\Gamma$ (the *join*), with $p^+ \colon V_2^+ \to V_2$, $q^+ \colon V_2^+ \to V_3$ and $\alpha^+ = \alpha \circ p^+$. Write $A^+$, $L^+$ and $\Phi^+$ for the sets of $V_2^+$.

1. $V_2^+$ is a normal projective model that dominates $V_0$, $V_1$, $V_2$ and $V_3$, and $p^+$ is an isomorphism over $V_2 \setminus \Phi$. The morphism $q^+$ maps $A^+$ isomorphically onto $W$. The fundamental locus $\Phi^+$ of $V_2^+ \dashrightarrow V_3$ is empty, and $L^+ = (p^+)^{-1}(L)$.
2. If $V_2^+$ is regular at the points of $L^+$, then $(V_2^+, V_3)$ is a strong admissible pair with $\Phi^+ = \emptyset$, and $V_2^+$ is a $\mathrm{Fund}_4$ model whose part $A^+$ over $U_1$ is isomorphic to $W$. So $\mathrm{Fund}_4^{\rm str}$ holds, and $\mathrm{Fund}_4$ holds, with no use of K1.
3. Conversely, if $\mathrm{Fund}_4^{\rm str}$ holds with the model $V$, then $(V, V)$ is a strong admissible pair whose join is $V$, and $V$ is regular at the points of $L$. So $\mathrm{Fund}_4^{\rm str}$ holds for the triple if and only if some strong admissible pair has a join that is regular at the points of $L^+$.
4. $\mathrm{Fund}_4^{\rm str}$ gives $\mathrm{DF}_L$, with $V_2' = V$ and $W = \alpha_V^{-1}(U_1)$.

Lean: none.

Status: proved here.

*Proof.* (1) The scheme $\Gamma$ is projective and integral, and $V_2^+$ is normal and projective, because the normalization of a variety is finite. It dominates $V_2$ and $V_3$, so also $V_0$ and $V_1$. Over $V_2 \setminus \Phi$ the set $\Gamma$ is the graph of a morphism, so it is isomorphic to the normal scheme $V_2 \setminus \Phi$, and $p^+$ is an isomorphism there. The morphisms $\alpha \circ p$ and $\beta \circ q$ agree on a dense open subset of $\Gamma$, $\Gamma$ is reduced, and $V_1$ is separated, so $\alpha \circ p = \beta \circ q$. So $p^{-1}(A) = q^{-1}(W) = \Gamma \cap (V_2 \times W)$. The graph $G = \{(\gamma(w), w)\}$ of the morphism $\gamma|_W \colon W \to V_2$ is closed in $V_2 \times W$, because $V_2$ is separated, and $q$ maps it isomorphically onto $W$. The set $\Gamma \cap (V_2 \times W)$ is the closure in $V_2 \times W$ of the graph of the birational map, and that graph contains a dense open subset of $G$. So $\Gamma \cap (V_2 \times W) = G \cong W$. The scheme $W$ is regular, so normal, and the normalization does not change $\Gamma$ over it. So $A^+ = (p^+)^{-1}(A) \cong W$ by $q^+$. The morphism $q^+$ represents $V_2^+ \dashrightarrow V_3$, so $\Phi^+ = \emptyset$. Lemma 3.67.2 gives $L^+ = (p^+)^{-1}(L)$.

(2) Property 1 holds by part 1, property 2 is the hypothesis, property 3 is the same as for $(V_2, V_3)$, and property 4 holds because the inverse of the isomorphism $A^+ \to W$ is a morphism $W \to V_2^+$ that represents $\gamma^+$. The pair is strong because $V_3$ is not changed. Since $\Phi^+ = \emptyset$, the proof of Proposition 3.67.3, part 2, shows that $V_2^+$ is a $\mathrm{Fund}_4$ model, and it uses no form of K1. Its part over $U_1$ is $A^+ \cong W$, which is a composite of blowups of $U_1$ along regular centers.

(3) As in the proof of Proposition 3.67.3, part 2, $(V, V)$ is an admissible pair, and it is strong because $\alpha_V^{-1}(U_1) \to U_1$ is a composite of blowups along regular centers. The graph of the identity is the diagonal, which is isomorphic to the normal scheme $V$, so the join is $V$. The points of $L$ are centers of valuations in $N$, so they are regular on $V$. With part 2 this gives the equivalence.

(4) The points of $L'$ are centers of valuations in $N$, so $L' \subseteq \mathrm{Reg}\, V$. Each point of $A'$ is realized by $W = \alpha_V^{-1}(U_1) = A'$, which is a composite of blowups along regular centers. $\square$

So we have
$$\mathrm{Fund}_4^{\rm str} \Rightarrow \mathrm{DF}_L \Rightarrow \mathrm{Fund}_4,$$
the second arrow given K1 (Theorem 12.20.8, part 3). The join form is $\mathrm{Fund}_4^{\rm str}$, which is stronger than $\mathrm{DF}_L$: $\mathrm{DF}_L$ asks only that the points of $E_{L'}$ are realized. By part 1, $p^+$ is an isomorphism over $V_2 \setminus \Phi$, so the join is regular at the points of $L^+$ over $L \setminus \Phi$. The condition of part 2 is the regularity of $V_2^+$ at the points over $L \cap \Phi$, and only the components of $\Phi$ that meet $A$ matter there (Corollary 12.20.4). This is the place where the factorization question in dimension 3 becomes a question on the regularity of a 4-fold at closed points.

**Proposition 12.20.11 (upper bounds).** Let $(V_0, V_1, N)$ be a triple.

1. Strong K1 and $\mathrm{Res}_4^{\rm iso, pr}(k)$ give $\mathrm{Fund}_4^{\rm str}$ for the triple, so also $\mathrm{DF}_L$.
2. Let $V_0$ and $V_1$ be toric varieties for one split torus $T$ (a *toric triple*). Then $\mathrm{Fund}_4^{\rm str}$ holds for the triple, in each characteristic, so $\mathrm{DF}_L$ holds.

Lean: none.

Status: part 1 is conditional on strong K1 (Conjecture 3.24.7) and on $\mathrm{Res}_4^{\rm iso, pr}(k)$. Part 2 is proved here, given [Gow05, Theorem 2] in the form of [Har13, Theorem 1], with [CLS, Theorem 11.1.9] and [KKMS, Chapter I, Section 2]. We read the statement of [Gow05, Theorem 2] in [Har13], which states the same theorem for a larger class of schemes and says that its algorithm is Goward's; we did not read [Gow05] itself.

*Proof.* (1) With strong K1 in Step 3, Steps 2 and 3 of the proof of Theorem 3.24.13 give a strong admissible pair $(V_2, V_3)$ (the paragraph after Definition 3.67.1). Let $V_2^+$ be its join (Proposition 12.20.10). It is a normal projective 4-fold, and $A^+ \cong W$ is regular. By $\mathrm{Res}_4^{\rm iso, pr}(k)$ there is a projective birational $h \colon Y \to V_2^+$ with $Y$ regular and $h$ an isomorphism over $\mathrm{Reg}\, V_2^+ \supseteq A^+$. Then $Y$ is a regular projective model that dominates $V_0$ and $V_1$, so it is a $\mathrm{Fund}_4$ model, and $\alpha_Y^{-1}(U_1) = h^{-1}(A^+) \cong W$ is a composite of blowups of $U_1$ along regular centers. Proposition 12.20.10, part 4, gives $\mathrm{DF}_L$.

(2) Let $\Sigma_0$ and $\Sigma_1$ be the fans of $V_0$ and $V_1$ in $N_{\mathbb{R}} \cong \mathbb{R}^4$, and let $\Sigma_1^{\rm reg}$ be the subfan of the regular cones of $\Sigma_1$. Then $U_1 = X(\Sigma_1^{\rm reg})$ is a smooth toric variety, and its boundary divisors $D_\rho$, $\rho \in \Sigma_1^{\rm reg}(1)$, form a divisor with simple normal crossings. All the schemes, ideals and morphisms below are toric or $T$-invariant.

Step 1 (the target over $U_1$). The common refinement $\Sigma_0 \wedge \Sigma_1$ of the two fans is the normal fan of a Minkowski sum of polytopes, so $X(\Sigma_0 \wedge \Sigma_1)$ is projective, as in Construction 3.24.19. Let $\Sigma'$ be the fan of its cones that lie in the support of $\Sigma_1^{\rm reg}$. Then $X(\Sigma')$ is the preimage of $U_1$, and $X(\Sigma') \to U_1$ is projective and toric. By [KKMS, Chapter I, Section 2] it is the normalized blowup of a $T$-invariant coherent ideal $H_0$ of $\mathcal{O}_{U_1}$.

Step 2 ($H_0$ as a sum of divisorial ideals). On $U_\sigma$, for $\sigma \in \Sigma_1^{\rm reg}$, the ideal $H_0$ is generated by finitely many characters $\chi^m$ with $m \in \sigma^\vee \cap M$. For each such $\sigma$ and each such generator $\chi^m$, put
$$D_{\sigma, m} = \sum_{\rho \in \sigma(1)} \langle m, u_\rho \rangle D_\rho + \sum_{\rho \notin \sigma(1)} M_0 D_\rho,$$
where $\rho$ runs over $\Sigma_1^{\rm reg}(1)$, $u_\rho$ is the minimal generator of $\rho$, and $M_0$ is a large integer. On $U_\sigma$ the ideal $I_{D_{\sigma, m}}$ is generated by $\chi^m$. Let $\tau \in \Sigma_1^{\rm reg}$. Since $H_0$ is invariant, $H_0(U_{\sigma \cap \tau})$ is generated by the generators of $H_0(U_\tau)$, so $\chi^m = \chi^{m''} \chi^e$ with $\chi^{m''}$ a generator of $H_0(U_\tau)$ and $e \in (\sigma \cap \tau)^\vee$. So $\langle m'', u_\rho \rangle \le \langle m, u_\rho \rangle$ for $\rho \in \sigma(1) \cap \tau(1)$, and $\langle m'', u_\rho \rangle \le M_0$ for $\rho \in \tau(1) \setminus \sigma(1)$ if $M_0$ is large. The cone $\tau$ is regular, so on $U_\tau$ the ideal $I_{D_{\sigma, m}}$ is generated by a monomial whose exponents in the coordinates $\langle \cdot, u_\rho \rangle$, $\rho \in \tau(1)$, are at least those of $\chi^{m''}$, and $I_{D_{\sigma, m}} \subseteq H_0$ on $U_\tau$. There are finitely many $\sigma$, $m$ and $\tau$, so one $M_0$ works for all, and $H_0 = \sum_{\sigma, m} I_{D_{\sigma, m}}$. Put $D_j' = D_{\sigma, m} + \sum_\rho D_\rho$ for the pairs $j = (\sigma, m)$. Each $D_j'$ has all its coefficients at least 1, and $H_0 \cdot \mathcal{O}_{U_1}(-\sum_\rho D_\rho) = \sum_j I_{D_j'}$. This ideal has the same normalized blowup as $H_0$.

Step 3 (principalization by regular blowups). By [Gow05, Theorem 2], in the form of [Har13, Theorem 1] (its hypothesis is $D_j = \sum_i a_{ij} Y_i$ with all $a_{ij} > 0$ for divisors $Y_i$ with complete intersection crossings, which holds for an snc divisor), applied to the $D_j'$ and the $Y_i = D_\rho$, there is a sequence of blowups along centers $Y_i \cap Y_j$ of codimension 2, intersections of two components of the transformed boundary, after which $\sum_j I_{D_j'}$ is invertible. On a smooth toric variety with its boundary divisors, such a center is the orbit closure $V(\langle \rho_i, \rho_j \rangle)$ of a regular 2-dimensional cone, so it is regular and invariant, and its blowup is the star subdivision at $u_{\rho_i} + u_{\rho_j}$ [CLS, Section 3.3]. So we get a smooth fan $\Delta$ with the support of $\Sigma_1^{\rm reg}$ and a composite $W_1 = X(\Delta) \to U_1$ of blowups along regular centers such that $H_0 \mathcal{O}_{W_1}$ is invertible. Since $W_1$ is normal, $W_1 \to U_1$ factors through $X(\Sigma')$, so $\Delta$ refines $\Sigma'$, and so each cone of $\Delta$ lies in a cone of $\Sigma_0$.

Step 4 (the model $V_3$). The morphism $W_1 \to U_1$ is projective and toric, so by [KKMS, Chapter I, Section 2] it is the normalized blowup of an invariant ideal $H_W$; since $W_1$ is normal it is $W_1$ itself. The extension $H_W^\sharp$ of Lemma 12.7.7, part 1, is an invariant coherent ideal of $\mathcal{O}_{V_1}$, because $H_W$ is invariant and the open immersion of $U_1$ is equivariant. Let $V_3$ be the normalization of $\mathrm{Bl}_{H_W^\sharp} V_1$. It is a projective toric variety $X(\Sigma_3)$, and $\beta^{-1}(U_1) \cong W_1$, that is, the cones of $\Sigma_3$ in the support of $\Sigma_1^{\rm reg}$ are the cones of $\Delta$.

Step 5 (the join with $V_0$ and the resolution). Let $Z = X(\Sigma_3 \wedge \Sigma_0)$, the normalization of the closure of the graph of $V_3 \dashrightarrow V_0$. It is projective, and it dominates $V_0$ and $V_3$, so also $V_1$. Let $\delta \in \Delta$ and $\sigma \in \Sigma_0$, and let $\sigma'$ be a cone of $\Sigma_0$ with $\delta \subseteq \sigma'$. Then $\sigma \cap \sigma'$ is a face of $\sigma'$, so $\delta \cap \sigma = \delta \cap (\sigma \cap \sigma')$ is a face of $\delta$. A cone of $\Sigma_3 \wedge \Sigma_0$ that lies in a cone $\delta$ of $\Delta$ has the form $(\delta \cap \sigma_3) \cap \sigma$ with $\sigma_3 \in \Sigma_3$ and $\sigma \in \Sigma_0$, and $\delta \cap \sigma_3$ is a face of $\delta$, so it is a cone of $\Delta$. Conversely each $\delta = \delta \cap \sigma'$ is a cone of $\Sigma_3 \wedge \Sigma_0$. So the part of $Z$ over $\beta^{-1}(U_1) = X(\Delta)$, which is the part of $Z$ over $U_1$, is $W_1$. By [CLS, Theorem 11.1.9] there is a refinement $\Sigma$ of $\Sigma_3 \wedge \Sigma_0$ by star subdivisions that is smooth and contains each smooth cone of $\Sigma_3 \wedge \Sigma_0$, with $X(\Sigma) \to Z$ projective. Then $V = X(\Sigma)$ is a regular projective model that dominates $V_0$ and $V_1$, so it is a $\mathrm{Fund}_4$ model. The cones of $\Delta$ are smooth, so they are kept, and $\alpha_V^{-1}(U_1) \cong W_1$ is a composite of blowups of $U_1$ along regular centers. This is $\mathrm{Fund}_4^{\rm str}$. All the steps are combinatorial, so they hold in each characteristic. $\square$

The proof of part 2 uses no condition on where the centers of $W_1 \to U_1$ lie. So the caveat of Section 12.19 on [Gow05], that its centers were not checked to lie in the locus where the ideal is not invertible, does not apply here. [Har13, Proposition 5] shows, for two divisors, that each center lies in the locus where the ideal is not principal; we do not claim this for more divisors.

Part 1 parallels Theorem 12.19.4, part 4, for the S-form. Both statements become easy once resolution in dimension 4 is available, and then T8 follows anyway.

**Example 12.20.12 (Construction 3.24.19).** Let $(V_0, V_1, N)$ be the triple of Construction 3.24.19, in any characteristic, with the notation of Section 3.70: $R = \mathcal{O}_{V_1, \eta_1} = F[x, y, z]_{(x, y, z)}$ with $F = k(t)$, the surface $S_{13} = V(F_{13})$ with generic point $\xi$, and $T = \mathcal{O}_{V_0, \xi} = F(b)[a, c]_{(a, c)}$.

1. $\mathrm{Fac}_3^L$ fails for the triple (Theorem 3.24.20, part 1).
2. Let $V_2'$ be a normal projective model with a morphism $f \colon V_2' \to V_0$ that is an isomorphism over a neighborhood of $\xi$, and let $\xi'$ be the point over $\xi$. Then $\xi' \in E_{L'}$, and no composite $W \to U_1$ of blowups along regular centers realizes $\xi'$. So no pair $(V_2', W)$ is a witness for $\mathrm{DF}_L$.
3. In particular $\mathrm{DF}_L^{\rm rel}$ with $V_2' = V_2$ fails for each strong admissible pair $(V_2, V_3)$ such that $V_2 \to V_0$ is an isomorphism near $\xi$, for example $V_2 = V_0$.
4. Let $Y$ be a toric resolution of $V_0$ by star subdivisions that keeps the regular cones [CLS, Theorem 11.1.9]. Then $Y$ is a $\mathrm{Fund}_4$ model, and the trivial witness $(Y, A_Y)$ of Proposition 12.20.9 is not a witness for $\mathrm{DF}_L$: no strong $W$ works with $V_2' = Y$.
5. $\mathrm{Fund}_4^{\rm str}$ and $\mathrm{DF}_L$ hold for the triple. So each witness $V_2'$ for $\mathrm{DF}_L$, which dominates $V_0$, changes $V_0$ along $S_{13}$: its morphism to $V_0$ is not an isomorphism over any neighborhood of $\xi$.

Lean: the computation behind Corollary 3.70.3 is `Singularity.f13_columns_incomparable` (file `Singularity/Scheme/PatchingPermanence.lean`). The rest is not in Lean.

Status: proved here, with part 5 given [Gow05, Theorem 2] as in Proposition 12.20.11, part 2.

*Proof.* (2) We have $\alpha'(\xi') = \alpha_0(\xi) = \eta_1 \in U_1$, so $\xi' \in A'$. The closure of $\xi$ is $S_{13}$, which contains $p_2 \in L$. Since $f$ is proper, $f(\overline{\{\xi'\}}) = S_{13}$, so $\overline{\{\xi'\}}$ meets $f^{-1}(p_2) \subseteq L'$ (Lemma 3.67.2), and $\xi' \in E_{L'}$. Also $\mathcal{O}_{V_2', \xi'} = T$. Let $W \to U_1$ be a composite of blowups along regular centers, and suppose that $w \in W$ realizes $\xi'$. The image of $w$ in $U_1$ is $\eta_1$, because $\mathcal{O}_{W, w} = T$ dominates $R$ and $U_1$ is separated. Base change $W \to U_1$ along the flat morphism $\operatorname{Spec} R \to U_1$, as in the proof of Lemma 3.70.4, part 1. Blowups commute with flat base change, and a localization of a regular scheme is regular. This gives a composite $Y_R \to \operatorname{Spec} R$ of blowups along regular centers with a point over the closed point whose local ring is $T$. So $\xi$ is reachable from $V_1$, which contradicts Corollary 3.70.3.

(3) The model $V_2$ dominates $V_0$ and $V_1$, and the definition of $\mathrm{DF}_L^{\rm rel}$ with $V_2' = V_2$ asks for a strong $W$ that realizes each point of $E_L$. Part 2 applies with $f = \pi$.

(4) The morphism $Y \to V_0$ is an isomorphism over $\mathrm{Reg}\, V_0$. The point $\xi$ is a generization of the regular point $p_2$, so $\xi \in \mathrm{Reg}\, V_0$ (F1); this is Theorem 12.19.4, part 5. The model $Y$ is regular and projective and dominates $V_0$, which dominates $V_1$, so it is a $\mathrm{Fund}_4$ model. Part 2 applies with $V_2' = Y$.

(5) $V_0$ and $V_1$ are toric for one torus, so Proposition 12.20.11, part 2, gives $\mathrm{Fund}_4^{\rm str}$, and Proposition 12.20.10, part 4, gives $\mathrm{DF}_L$. By part 2, a witness $V_2'$ cannot be an isomorphism over a neighborhood of $\xi$. Part 1 is Theorem 3.24.20, part 1. $\square$

So the only known family that breaks the cheap forms ($\mathrm{Fac}_3^L$, and $\mathrm{DF}_L^{\rm rel}$ with $V_2' = V_2$) does not break $\mathrm{DF}_L$. The witness must change $V_0$ along $S_{13}$, in agreement with Theorem 3.70.5, part 1, which states the change along $S_{13}$. Every neighborhood of $z$ contains $\xi$, because $z \in S_{13}$, so a change at $z$ is forced by the change along $S_{13}$. Part 4 says only that one natural $\mathrm{Fund}_4$ model fails as a trivial witness. It does not show that $\mathrm{DF}_L$ fails, or that it does not follow from $\mathrm{Fund}_4$.

$\mathrm{DF}_L^{\rm rel}$ with strong K1 gives a strong pair with Claim A whose first model is controlled as in Problem 3.67.16 (Theorem 12.20.8, part 2). But the second model is new and need not dominate the given $V_3$. So $\mathrm{DF}_L^{\rm rel}$ is close to Problem 3.67.16, and it is not the same.

**Relation to Section 12.19.** $\mathrm{DF}_L$ and the S-form $\mathrm{K2}^{\rm meth}_{\rm S}$ of Definition 12.19.3 have the same known upper bound: a principalization together with $\mathrm{Res}_4^{\rm iso, pr}$ (Proposition 12.20.11, part 1, and Theorem 12.19.4, part 4). The trivial witness fails for both for the same reason, the point $\xi$ of $S_{13}$ (Example 12.20.12, part 4, and Theorem 12.19.4, part 5). We did not prove an implication between them. $\mathrm{DF}_L$ does not fix $V_2$ near $\mathrm{Reg}\, V_2$, since it allows any $V_2'$, so it is not a method form in the sense of Definition 12.19.3. It is closer to $\mathrm{Fund}_4^\Phi$ of Theorem 12.19.4, part 3, without the condition that $V_2' \to V_2$ is an isomorphism over $U_2 \setminus \Phi$.
