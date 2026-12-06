---
title: "Dimension four"
nodes: []
sources: [CP19, EGA4, Har, Lip78, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension four

By Theorem 8.10.6 with $n = 4$, and by Corollary 8.9.7 for the hypothesis $\mathrm{H}(p, 3)$, projective resolution with the isomorphism clause in dimension 4 over a field $K$ is equivalent to the conjunction of local uniformization $\mathrm{LU}_4(K)$ and two statements in dimension 4: the residual statement $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ and the statement $\mathrm{SA}_4(K)$ on strict transforms. This section collects what we know about the two statements. We reduce $\mathrm{SA}_4(K)$ to a statement $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ about one surface whose bad points lie over finitely many closed points (Theorem 8.11.5). We list the reductions of $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ (Proposition 8.11.2), and we explain why the methods of dimension 3 stop. Both statements remain open (Problems 8.11.9 and 8.11.10).

We keep the conventions of Sections 8.6 to 8.10. We did not run Lean for this section.

### The statements

The two open statements, written out, are as follows. $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ (Definition 8.7.6): for every regular quasi-projective variety $U$ of dimension 4 over $K$, every finite set $T$ of closed points of $U$, and every projective birational morphism $\sigma \colon Y \to U$ with $Y$ normal and $Y \setminus \sigma^{-1}(T)$ regular, there is a projective birational morphism $g \colon Y' \to Y$ with $Y'$ regular that is an isomorphism over $Y \setminus \sigma^{-1}(T)$. $\mathrm{ISO}^{\mathrm{pr}}(p, 4)$ (Definition 8.9.1): for every field $K$ of characteristic $p$ and every quasi-projective variety $X$ of dimension 4 over $K$ that has a projective regular modification, there is a projective birational morphism $X' \to X$ with $X'$ regular that is an isomorphism over $\mathrm{Reg}\, X$.

**Definition 8.11.1 (surfaces with bad points over closed points).** Let $K$ be a field. $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ is the statement: let $X$ be a normal quasi-projective variety of dimension 4 over $K$, let $\beta \colon Z \to X$ be a projective birational morphism with $Z$ normal that is an isomorphism over $\mathrm{Reg}\, X$, and let $S \subseteq Z$ be an integral surface with generic point in $\beta^{-1}(\mathrm{Reg}\, X)$ such that $\beta(S \cap \mathrm{Sing}\, Z)$ is a finite set of closed points. Then there is a projective birational morphism $Z_1 \to Z$ with $Z_1$ normal that is an isomorphism over $\mathrm{Reg}\, Z$, such that the strict transform of $S$ lies in $\mathrm{Reg}\, Z_1$.

Lean: not in Lean.

The special case $Z = X$ of $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ is $\mathrm{SA}^{\mathrm{surf, pt}}_4(K)$ of Definition 8.8.2: $S \cap \mathrm{Sing}\, X$ is finite. In the general case $S \cap \mathrm{Sing}\, Z$ can contain curves, but each of them is contracted by $\beta$ to a closed point of $X$.

### The residual statement

**Proposition 8.11.2 (reductions of $\mathrm{RelRes}_{4, \mathrm{closed}}$).** Let $K$ be a field of characteristic $p$.

1. $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ holds if every input $(U, T, \mathrm{Bl}_{\mathcal{K}} U \to U)$ in dimension 4 has a strong $\varphi$ that satisfies $(\mathrm{C}^4_{\mathrm{rel}})$.
2. Under $\mathrm{H}(p, 3)$, $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ is equivalent to its restriction to inputs $(U, T, \sigma \colon Y \to U)$ with $T = \sigma(\mathrm{Sing}\, Y)$.
3. $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ contains the following special case: for every regular quasi-projective variety $U$ of dimension 4 over $K$ and every nonzero coherent ideal $\mathcal{K}$ whose cosupport $T$ is a finite set of closed points, the normalization $Y$ of $\mathrm{Bl}_{\mathcal{K}} U$ has a projective regular modification that is an isomorphism over $Y \setminus \sigma^{-1}(T) \cong U \setminus T$.

Lean: not in Lean.

Status: proved here. Part 2 uses $\mathrm{H}(p, 3)$, which Corollary 8.9.7 gives with the caveat stated there.

*Proof.* 1. This is Proposition 8.7.11, part 3, with $n = 4$.

2. Let $(U, T, \sigma)$ be an input. Proposition 8.7.4 gives $h \colon Y_1 \to Y$, an isomorphism over $\mathrm{Reg}\, Y$, with $T_1 := \sigma h(\mathrm{Sing}\, Y_1) \subseteq \sigma(\mathrm{Sing}\, Y) \subseteq T$ and $\mathrm{Sing}\, Y_1 \subseteq (\sigma h)^{-1}(T_1)$. So $(U, T_1, \sigma h)$ is an input of the restricted kind. A repair $g_1$ of it, composed with $h$, is an isomorphism over $\mathrm{Reg}\, Y \setminus \sigma^{-1}(T_1) \supseteq Y \setminus \sigma^{-1}(T)$, as in the proof of Lemma 8.9.3. So $h g_1$ is a repair of $(U, T, \sigma)$. The other direction is clear.

3. The morphism $\mathrm{Bl}_{\mathcal{K}} U \to U$ is an isomorphism over $U \setminus T$, and so is its composite with the normalization. So $(U, T, \sigma)$ is an input, and a repair is the required modification. $\square$

Part 2 is not the statement that inputs with $\mathrm{Sing}\, Y$ finite are enough. Proposition 8.7.4 makes $\mathrm{Sing}\, Y_1$ lie over finitely many closed points of $U$. It does not make $\mathrm{Sing}\, Y_1$ finite (Remark 8.7.5). Part 3 is the global form of the observation in Volume 9, Remark 12.32.21, part 4: even with finite cosupport, a repair is a resolution of the singularities of $Y$ over the closed fibre, and the closed fibre can have dimension 3. The local form of $\mathrm{RelRes}_{4, \mathrm{closed}}$ in Volume 9, Definition 12.36.2, is equivalent to $\mathrm{RelPrinc}_{4, \mathrm{closed}}$ by Volume 9, Proposition 12.36.3, and Remark 8.7.7 relates it to the global form.

Proposition 8.11.2, part 1, needs two inputs, and both are open. First, $\mathrm{Princ}^{\mathrm{st}}(p, 4)$ is open (Problem 8.5.6). It would follow from embedded resolution of 3-folds in regular 4-folds by blowups in the non-invertible locus, which is not known. Second, the condition $(\mathrm{C}^4_{\mathrm{rel}})$ concerns the components of $F_\varphi$ that lie over the generic point of a curve $\Gamma \subseteq U$ through a point of $T$. Near the generic point of $\Gamma$ the problem is a problem in dimension 3 over the field $K(\Gamma)$, and there Theorem 8.7.8 applies. But the components of $F_\varphi$ over $\Gamma$ can meet the components over $T$ that meet $\mathrm{Sing}\, Y$, and nothing in Lemma 8.3.2 prevents this. Theorem 8.12.14 shows that this happens: it gives an input for which $(\mathrm{C}^4_{\mathrm{rel}})$ fails for every strong $\varphi$. So the hypothesis of part 1 is false in general.

### Strict transforms in dimension 4

**Theorem 8.11.3 (the isomorphism clause in dimension 4).** Let $K$ be a field of characteristic $p$, assume $\mathrm{H}(p, 3)$ and $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$. Then $\mathrm{SA}_4(K) \Rightarrow \mathrm{ISO}^{\mathrm{pr}}_4(K)$. If $\mathrm{LU}_4(K)$ holds in addition, then $\mathrm{SA}_4(K) \Leftrightarrow \mathrm{ISO}^{\mathrm{pr}}_4(K) \Leftrightarrow \mathrm{H}_4(K)$.

Lean: not in Lean.

Status: proved here, given $\mathrm{H}(p, 3)$ and $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$. Corollary 8.9.7 gives $\mathrm{H}(p, 3)$ from [CP19, Theorem 1.1(i)] as published. The published proof of [CP19, Theorem 1.1(i)] uses clause (ii) for $\operatorname{Spec} \hat A$ through [CP19, Proposition 4.8], and clause (ii) rests on the sketch in [CP19, Proposition 4.6, Step 4]. So the theorem, with $\mathrm{H}(p, 3)$ taken from Corollary 8.9.7, depends on statement (M) of Remark 8.9.8.

*Proof.* This is Theorem 8.10.6 with $n = 4$. $\square$

**Lemma 8.11.4 (one component at a time).** Let $K$ be a field and $n \ge 2$. $\mathrm{SA}_n(K)$ holds if and only if it holds for every irreducible $G$. In particular, $\mathrm{SA}_4(K)$ is equivalent to the conjunction of $\mathrm{SA}^{\mathrm{curve}}_4(K)$ and $\mathrm{SA}^{\mathrm{surf}}_4(K)$, and so, by Theorem 8.8.3, to $\mathrm{SA}^{\mathrm{surf}}_4(K)$.

Lean: not in Lean.

Status: proved here.

*Proof.* One direction is clear. Let $G_1, \dots, G_r$ be the irreducible components of $G$. A component that is a point is a closed point of $\mathrm{Reg}\, X$, and every later model is an isomorphism over it, so we can omit it. Put $Z_0 = X$. Given $\beta_{i-1} \colon Z_{i-1} \to X$, normal, projective and birational, an isomorphism over $\mathrm{Reg}\, X$, let $G_i'$ be the strict transform of $G_i$ in $Z_{i-1}$. It is irreducible, of dimension at most $n - 2$, with generic point in $\beta_{i-1}^{-1}(\mathrm{Reg}\, X) \subseteq \mathrm{Reg}\, Z_{i-1}$. The variety $Z_{i-1}$ is normal and quasi-projective. The irreducible case gives $Z_i \to Z_{i-1}$, normal, projective and birational, an isomorphism over $\mathrm{Reg}\, Z_{i-1}$, with the strict transform of $G_i'$ in $\mathrm{Reg}\, Z_i$. The composite $\beta_i \colon Z_i \to X$ is projective (Lemma 8.6.6) and an isomorphism over $\mathrm{Reg}\, X$. The strict transforms of $G_1, \dots, G_{i-1}$ in $Z_{i-1}$ lie in $\mathrm{Reg}\, Z_{i-1}$, over which $Z_i \to Z_{i-1}$ is an isomorphism. So their strict transforms in $Z_i$ lie in $\mathrm{Reg}\, Z_i$. Strict transforms with respect to different open sets agree, because each is the closure of the generic point. At the end $\tilde G = \bigcup_i \tilde G_i \subseteq \mathrm{Reg}\, Z_r$. For $n = 4$, the irreducible $G$ of dimension at most 2 with generic point in $\mathrm{Reg}\, X$ are points, curves and surfaces. $\square$

**Theorem 8.11.5 (reduction to surfaces with bad points over closed points).** Let $K$ be a field, let $X$ be a normal quasi-projective variety of dimension 4 over $K$, and let $S \subseteq X$ be an integral surface with generic point in $\mathrm{Reg}\, X$. Then there is a projective birational morphism $\beta \colon Z \to X$ with $Z$ normal that is an isomorphism over $\mathrm{Reg}\, X$, such that $\tilde S \cap \mathrm{Sing}\, Z$ lies over finitely many closed points of $X$. So $\mathrm{SA}_4(K) \Leftrightarrow \mathrm{SA}^{\mathrm{surf, fib}}_4(K)$.

Lean: not in Lean.

Status: proved here, given Theorem 8.8.3 in case (ii) and Theorem 8.6.1.

*Proof.* Call a *model* a projective birational morphism $\beta \colon Z \to X$ with $Z$ normal that is an isomorphism over $\mathrm{Reg}\, X$. For a model put $E(Z) = \beta(\tilde S \cap \mathrm{Sing}\, Z)$. It is closed, because $\beta$ is proper. It lies in $S \cap \mathrm{Sing}\, X$, because $\mathrm{Sing}\, Z \subseteq \beta^{-1}(\mathrm{Sing}\, X)$. It has dimension at most 1, because $S \cap \mathrm{Sing}\, X$ is a proper closed subset of the surface $S$. We show: if $E(Z)$ has an irreducible component $D_0$ of dimension 1, with generic point $\xi$, then there is a projective birational morphism $Z_{\mathrm{new}} \to Z$ with $Z_{\mathrm{new}}$ normal that is an isomorphism over $\mathrm{Reg}\, Z$, such that $E(Z_{\mathrm{new}}) \subseteq E(Z) \setminus \{\xi\}$. Then $E(Z_{\mathrm{new}})$ is a closed set strictly smaller than $E(Z)$. Closed subsets of the Noetherian space $X$ satisfy the descending chain condition, so after finitely many steps we reach a model with $E(Z)$ finite. The composite of the steps is projective (Lemma 8.6.6), normal, and an isomorphism over $\mathrm{Reg}\, X$.

The step. Let $\Lambda = \mathcal{O}_{X, \xi}$. It is a normal local domain of dimension 3, a localization of a finitely generated $K$-algebra, so it is excellent. Let $Z_\xi = Z \times_X \operatorname{Spec} \Lambda$. It is a normal integral scheme of dimension 3, projective over $\Lambda$, and its local rings are local rings of a scheme of finite type over $K$, so they are quotients of regular local rings. Let $S_\xi$ be the localization of $\tilde S$, an integral curve in $Z_\xi$ with generic point in $\mathrm{Reg}\, Z_\xi$.

A point of $S_\xi \cap \mathrm{Sing}\, Z_\xi$ maps to a generization $\zeta$ of $\xi$ with $\zeta \in E(Z)$. Since $D_0$ is a component of $E(Z)$ and $\dim E(Z) \le 1$, another generization of $\xi$ in $E(Z)$ would give a component of dimension at least 2. So $\zeta = \xi$. Hence these points lie in the closed fibre over $\xi$. The fibre of $\tilde S \to S$ over $\xi$ is finite, because $\tilde S \to S$ is birational and proper and $D_0$ is a curve on the surface $S$. So these points are the generic points of the finitely many curves of $\tilde S \cap \mathrm{Sing}\, Z$ that dominate $D_0$, and they are closed points of $Z_\xi$, with $\dim \mathcal{O}_{Z, y} = 3$.

Theorem 8.8.3, case (ii), over $\Lambda$, gives a projective birational morphism $Z'_\xi \to Z_\xi$ with $Z'_\xi$ normal that is an isomorphism over $Z_\xi \setminus (S_\xi \cap \mathrm{Sing}\, Z_\xi)$, such that the strict transform of $S_\xi$ lies in $\mathrm{Reg}\, Z'_\xi$. The composite $Z'_\xi \to \operatorname{Spec} \Lambda$ is projective and birational, so by Theorem 8.6.1 over the Noetherian local ring $\Lambda$, $Z'_\xi \cong \mathrm{Bl}_{\mathfrak{a}} \operatorname{Spec} \Lambda$ for a nonzero ideal $\mathfrak{a} \subseteq \Lambda$.

Choose an affine open set $\operatorname{Spec} B \ni \xi$ of $X$ and generators of $\mathfrak{a}$ in $B$. The ideal of $B$ that they generate extends to a coherent ideal $\mathcal{A} \subseteq \mathcal{O}_X$ [Har, Chapter II, Exercise 5.15]. Put $\mathfrak{b} = \mathcal{A} \mathcal{O}_Z$. We claim that $\mathrm{Bl}_{\mathfrak{b} \mathcal{O}_{Z_\xi}} Z_\xi \cong Z'_\xi$ over $Z_\xi$. The morphism $Z'_\xi \to Z_\xi$ factors through $\mathrm{Bl}_{\mathfrak{b} \mathcal{O}_{Z_\xi}} Z_\xi$, because $\mathfrak{a} \mathcal{O}_{Z'_\xi}$ is invertible. Conversely, $\mathrm{Bl}_{\mathfrak{b} \mathcal{O}_{Z_\xi}} Z_\xi \to \operatorname{Spec} \Lambda$ factors through $\mathrm{Bl}_{\mathfrak{a}} \operatorname{Spec} \Lambda = Z'_\xi$, and the factorization is compatible with the morphisms to $Z_\xi$, because they agree on a dense open set and $Z_\xi$ is separated. Both composites are birational endomorphisms of reduced schemes over the separated scheme $Z_\xi$ that are the identity on a dense open set, so they are the identity. In particular $\mathfrak{b} \mathcal{O}_{Z_\xi}$ is invertible on $\mathrm{Reg}\, Z_\xi$, by Lemma 8.6.2, because $Z'_\xi \to Z_\xi$ is an isomorphism there.

Let $V_{\mathfrak{b}} \subseteq Z$ be the closed set where $\mathfrak{b}$ is not invertible. An irreducible component of $V_{\mathfrak{b}}$ whose image contains $\xi$ has its generic point over a generization of $\xi$, so in $Z_\xi$, and so in $\mathrm{Sing}\, Z_\xi \subseteq \mathrm{Sing}\, Z$. So the component lies in the closed set $\mathrm{Sing}\, Z$. Let $N \ni \xi$ be the complement in $X$ of the images of the other components, which are closed. Then $\mathfrak{b}$ is invertible on $\beta^{-1}(N) \cap \mathrm{Reg}\, Z$. Apply Lemma 8.6.3 on the open set $\beta^{-1}(N) \cup \mathrm{Reg}\, Z$, with $A = \beta^{-1}(N)$ and $P = \mathrm{Reg}\, Z$. Extend the resulting ideal to $Z$, blow up, and normalize. This gives $Z_{\mathrm{new}} \to Z$, normal, projective and birational, an isomorphism over $\mathrm{Reg}\, Z$, and equal over $\beta^{-1}(N)$ to the normalization of $\mathrm{Bl}_{\mathfrak{b}} Z$. Blowing up commutes with the flat base change $Z_\xi \to Z$, and normalization commutes with localization. So $Z_{\mathrm{new}} \times_X \operatorname{Spec} \Lambda \cong Z'_\xi$, which is already normal. The points of $\tilde S_{\mathrm{new}}$ over $\xi$ lie in the strict transform of $S_\xi$ in $Z'_\xi$, so in $\mathrm{Reg}\, Z_{\mathrm{new}}$. So $\xi \notin E(Z_{\mathrm{new}})$. The morphism $Z_{\mathrm{new}} \to Z$ is an isomorphism over $\mathrm{Reg}\, Z$, so $\mathrm{Sing}\, Z_{\mathrm{new}}$ maps into $\mathrm{Sing}\, Z$, and $\tilde S_{\mathrm{new}}$ maps onto $\tilde S$. So $E(Z_{\mathrm{new}}) \subseteq E(Z)$.

The consequence. $\mathrm{SA}_4(K) \Rightarrow \mathrm{SA}^{\mathrm{surf, fib}}_4(K)$: apply $\mathrm{SA}_4(K)$ to the normal quasi-projective variety $Z$ and to $S$, whose generic point lies in $\beta^{-1}(\mathrm{Reg}\, X) \subseteq \mathrm{Reg}\, Z$. Conversely, by Lemma 8.11.4 and Theorem 8.8.3 it suffices to treat one surface $S$. The first part gives a model $\beta \colon Z \to X$, and $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ applied to $(X, Z, \beta, \tilde S)$ gives $Z_1 \to Z$, an isomorphism over $\mathrm{Reg}\, Z \supseteq \beta^{-1}(\mathrm{Reg}\, X)$, with the strict transform of $\tilde S$ in $\mathrm{Reg}\, Z_1$. This strict transform is the strict transform of $S$, because both are the closure of the same generic point. $\square$

**Remark 8.11.6 (what Theorem 8.11.5 does not give).** When $E(Z)$ is finite, $\tilde S \cap \mathrm{Sing}\, Z$ can still contain curves that $\beta$ contracts to closed points of $X$. The step of the proof leaves such a curve untouched. If we run the same step over $Z$ instead of $X$, we get a model $Z_1 \to Z$ such that the image in $Z$ of the bad locus of the strict transform is finite. But new contracted curves can appear in $Z_1$, and we know no invariant that makes this iteration stop. So the reduction of $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ to its special case $\mathrm{SA}^{\mathrm{surf, pt}}_4(K)$ is open.

**Remark 8.11.7 (why the surface case is open).** Both steps of the proof of Theorem 8.8.3 fail for a surface. Step (a) would make $\tilde S$ regular at the points of $\mathrm{Sing}\, Z$ with point blowups and normalizations of $Z$ only. The strict transform of $S$ under a point blowup is a point blowup of $S$. But the normalization of $Z$ induces on $S$ only some finite birational morphism, which need not be the normalization of $S$. So Lipman's theorem [Lip78] does not apply as it stands. Step (b) uses the Smith normal form of a matrix over the local ring of the curve at the point, which is a discrete valuation ring. For a surface this ring is a regular local ring of dimension 2, and a matrix over it has no Smith normal form in general. One would have to monomialize the matrix by blowups of $S$ with centers over $\mathrm{Sing}\, Z$. But the curves on $\tilde S$ where the matrix degenerates can pass through regular points of $Z$, where no blowup is allowed. If these curves lie in $\mathrm{Sing}\, Z$, we expect that a principalization on the surface $S$ gives a positive answer. We did not check the details [U].

**Remark 8.11.8 (a caution from Volume 9).** Volume 9, Theorem 3.24.20, runs the construction of Volume 9, Theorem 3.24.13 (the form of Construction 8.2.3 for $n = 4$) on the toric triple of Volume 9, Construction 3.24.19, with any principalization in Step 3. It finds a component of the fundamental locus $\Phi$ of $\gamma^{-1} \colon V_2 \dashrightarrow V_3$ over the generic point $\eta_1$ of a curve $C_1 \subseteq V_1$. The curve $C_1$ passes through the singular point $p_1$ of $V_1$, which is not in $U_1$, and the component meets the set $L \subseteq \mathrm{Reg}\, V_2$ at the point $p_2$. Theorem 8.4.7 is the same phenomenon in this chapter. This shows that components over the generic points of curves through bad points occur in practice, which is what $(\mathrm{C}^4_{\mathrm{rel}})$ must exclude. But the set $\Phi$ there is the fundamental locus of a birational map, and not the set $F_\varphi$ of an input of $\mathrm{RelRes}_{4, \mathrm{closed}}$. The construction does not give an input that violates $(\mathrm{C}^4_{\mathrm{rel}})$: the model over $U_1$ is not the blowup that a strong principalization of the relevant ideal resolves, and its singular locus over $U_1$ was not shown to lie over a finite set of closed points. So the example is a caution. It does not give a counterexample. Theorem 8.12.14 gives an actual input, toric and with $\mathrm{Sing}\, Y$ one point of type $\frac12(1, 1, 1, 1)$, that violates $(\mathrm{C}^4_{\mathrm{rel}})$ for every strong $\varphi$, over every field. It has a repair, so it is not a counterexample to $\mathrm{RelRes}_{4, \mathrm{closed}}$.

### The open problems

**Problem 8.11.9 ($\mathrm{RelRes}_{4, \mathrm{closed}}$).** Prove $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ for every field $K$, or for every field of characteristic $p$ for one $p > 0$. Proposition 8.11.2, part 1, names a first route: $\mathrm{Princ}^{\mathrm{st}}(p, 4)$ together with $(\mathrm{C}^4_{\mathrm{rel}})$ for every input. This route is closed, because $(\mathrm{C}^4_{\mathrm{rel}})$ fails for the input of Theorem 8.12.14, for every strong $\varphi$ and over every field. The second route, the local form of Volume 9, Definition 12.36.2, stays open. Section 8.12 makes it precise. The local form at a closed point is equivalent to $\mathrm{Fib}_4 \wedge \mathrm{Ext}^{\mathrm{c3}}_4$ (Corollary 8.12.11), and weak principalization gives $\mathrm{Fib}_4$ (Corollary 8.12.6). So, given $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ and the local to global passage of Remark 8.7.7, Problem 8.11.9 is equivalent to Problem 8.12.17: extend to $\operatorname{Spec} \mathcal{O}_{U, x}$ every regular model of the punctured spectrum that is a contraction, over finitely many primes of height 3, of a model that already extends.

Status: open. The route through $(\mathrm{C}^4_{\mathrm{rel}})$ is closed (Theorem 8.12.14). Under $\mathrm{H}(p, 3)$ it gives $\mathrm{Fund}_4(K)$ and $\mathrm{Princ}^{\mathrm{w}}(p, 4)$ over $K$ (Theorem 8.10.5), and with $\mathrm{LU}_4(K)$ it gives $\mathrm{Res}^{\mathrm{pr}}_4(K)$.

**Problem 8.11.10 ($\mathrm{SA}^{\mathrm{surf, fib}}_4$).** Prove $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ for every field $K$. As a first step, prove $\mathrm{SA}^{\mathrm{surf, pt}}_4(K)$, and reduce $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ to it (Remark 8.11.6).

Status: open. With Problem 8.11.9 and $\mathrm{H}(p, 3)$ it gives $\mathrm{ISO}^{\mathrm{pr}}_4(K)$ (Theorems 8.11.3 and 8.11.5), and with $\mathrm{LU}_4(K)$ in addition it gives $\mathrm{H}_4(K)$, so $\mathrm{Res}_4(K)$ by Theorem 8.10.1.

So $\mathrm{ISO}^{\mathrm{pr}}(p, 4)$ is open. Under $\mathrm{H}(p, 3)$ and $\mathrm{RelRes}_{4, \mathrm{closed}}$ it is reduced to $\mathrm{SA}^{\mathrm{surf, fib}}_4$ (Theorems 8.11.3 and 8.11.5). We found no reduction of either open statement to local uniformization in dimension 4 (target G4) or to target G5. Each of them is a statement about the fibres over finitely many closed points of a fixed variety. Local uniformization only gives models on which a given valuation has a regular center, and this says nothing about a prescribed closed point. We found no counterexample either. The toric triple of Volume 9, Theorem 3.24.20, is not one (Remark 8.11.8), and the input of Theorem 8.12.14 is not one either, because it has a repair.

### Exercises

1. In the proof of Lemma 8.11.4, show that the strict transform of $G_i'$ in $Z_i$ is the strict transform of $G_i$ with respect to $\beta_i$.
2. In the proof of Theorem 8.11.5, show that $E(Z)$ is closed in $X$ and lies in $S \cap \mathrm{Sing}\, X$.
3. Show that the special case of Proposition 8.11.2, part 3, with $\mathcal{K}$ the ideal of one closed point, is a statement about the resolution of a blowup of a regular local ring of dimension 4 along an ideal primary to the maximal ideal.
4. Find a normal 4-fold $X$ and a surface $S$ with generic point in $\mathrm{Reg}\, X$ such that $S \cap \mathrm{Sing}\, X$ is a curve. Compute $E(X)$.

### What this section does not prove

- It does not prove $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$ for any field $K$.
- It does not prove $\mathrm{SA}^{\mathrm{surf}}_4(K)$, $\mathrm{SA}^{\mathrm{surf, fib}}_4(K)$ or $\mathrm{SA}^{\mathrm{surf, pt}}_4(K)$ for any field $K$.
- It does not prove $\mathrm{ISO}^{\mathrm{pr}}(p, 4)$ or $\mathrm{H}(p, 4)$ for any $p$.

### Status

- Proposition 8.11.2, Lemma 8.11.4 and Theorem 8.11.5 are proved here. Part 2 of Proposition 8.11.2 uses $\mathrm{H}(p, 3)$.
- Theorem 8.11.3 is proved here, given $\mathrm{H}(p, 3)$ and $\mathrm{RelRes}_{4, \mathrm{closed}}(K)$. With $\mathrm{H}(p, 3)$ from Corollary 8.9.7 it carries the caveat on the sketch in [CP19, Proposition 4.6, Step 4], through statement (M).
- Problems 8.11.9 and 8.11.10 are open. The first route of Problem 8.11.9, through $(\mathrm{C}^4_{\mathrm{rel}})$, is closed by Theorem 8.12.14, and the second route is Problem 8.12.17. So are $\mathrm{ISO}^{\mathrm{pr}}(p, 4)$ and the reduction of $\mathrm{SA}^{\mathrm{surf, fib}}_4$ to $\mathrm{SA}^{\mathrm{surf, pt}}_4$.
- The positive case in Remark 8.11.7 is not checked [U].
- None of these results is in Lean.

### Notes and references

- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used through Corollary 8.9.7 and Theorem 8.7.8.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used through Remark 8.7.7.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Exercise 5.15.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151-207. Used in Remark 8.11.7.
- [Stacks] The Stacks Project. Used through Sections 8.6 and 8.10.
- This section is Section 9 of the research note on the projective induction, with the corrections of its referee report: the caveat on $\mathrm{H}(p, 3)$ in Theorem 8.11.3, and the wording of Remark 8.11.8.
