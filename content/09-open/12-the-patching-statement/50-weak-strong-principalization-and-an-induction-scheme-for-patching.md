---
title: Weak strong principalization and an induction scheme for patching
nodes: [SG000000BV, SG0000001J, SG000000CC, SG000000C9]
sources: [Stacks, RG71, EGA4, Mat, ZS2, Har, AM69]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Weak strong principalization and an induction scheme for patching

The patching step of Problem 12.38.30, part 3, asks how to pass from local uniformization at each valuation to a repair of one input of $\mathrm{RelPrinc}_{4, \rm closed}(k)$. Section 12.46 states a global form of it, $(\mathrm{PATCH})(K)$, and leaves it open. This section works with one input $Y$ at a time and makes the patching step precise in three parts.

The first part is relative patching. Theorem 12.19.11 and Theorem 12.7.13 have relative forms over the closed fibre of an input. They need a weak form of strong principalization over the closed fibre, which we call $\mathrm{SP}^{\rm w}$, and the relative form of the closure condition (A$^{\rm w}$). The second part is the regress. $\mathrm{SP}^{\rm w}$ at any datum reduces, by Theorem A, to repairs in blowup form at finitely many new inputs. The relative closure condition reduces in the same way, given a relative form of Theorem 12.36.14 that we state as a conjecture. Section 12.54 proves this conjecture (Theorem 12.54.5). So a repair of one input reduces to repairs of finitely many descendants, and the question is whether the tree of descendants is finite. The third part is an induction scheme for this tree. We state axioms (A1) to (A5) for an invariant $\iota$, prove that they give a repair, and test them on three examples.

The results are these.

1. Relative patching: local uniformization in blowup form at the closed points of $\mathcal{V}_s$ and two-model patching give a repair in blowup form (Theorem 12.50.5). Two-model patching follows from $\mathrm{SP}^{\rm w}$ and the relative closure condition (Theorem 12.50.8).
2. Under $\mathrm{SP}^{\rm w}$ every projective repair can be put in blowup form (Proposition 12.50.11).
3. $\mathrm{SP}^{\rm w}$ follows from Theorem A and repairs in blowup form at finitely many explicit inputs (Theorem 12.50.13). Projective $\mathrm{RelPrinc}_{4, \rm closed}(k)$ implies $\mathrm{SP}^{\rm w}$ over $k$. So the projective form and the blowup form of $\mathrm{RelPrinc}_{4, \rm closed}(k)$ are equivalent, given the theorem of Raynaud and Gruson (Theorem 12.50.14). This settles the global form of Remark 12.32.27.
4. The relative closure condition follows from repairs in blowup form at finitely many explicit inputs, if a bad image is finite (Theorem 12.50.17). The finiteness is Conjecture 12.50.18, the relative form of Theorem 12.36.14, which Theorem 12.54.5 proves.
5. A repair of one input reduces to repairs of finitely many descendants, whose base rings strictly dominate the base ring of the input (Theorem 12.50.19).
6. The $\iota$-induction theorem (Theorem 12.50.23) and the equivalence of a global invariant with termination (Proposition 12.50.24). With or without the locality axiom (A3), the axioms are equivalent to $\mathrm{RelPrinc}^{\rm bl}(K)$ as long as (A5) is existential (Section 12.56).
7. Tests: the repair of item 9 is an instance of the induction (Example 12.50.26). The invariant $\Psi_C$ of Section 12.45 and the recursion of Theorem D give no such invariant (Remarks 12.50.27 and 12.50.28).

Nothing here is in Lean.

### Conventions

Fix a field $k$ and an input $(X, I, s, f \colon Y \to X_s)$ of Definition 12.32.20. So $A = \mathcal{O}_{X, s}$, $X_s = \operatorname{Spec} A$, $X_s^* = X_s \setminus \{s\}$, $Z$ is the non-invertible locus of $I$, $Y^* = f^{-1}(X_s^*)$, and $Y_s = f^{-1}(s) = Y \setminus Y^*$. Let $K$ be the function field of $X$. All schemes are Noetherian.

An *input over $Y$* is a projective birational morphism $g \colon M \to Y$ with $M$ integral and $g$ an isomorphism over $Y^*$. Then $f \circ g \colon M \to X_s$ is projective, because $X_s$ is affine, and it is an input for the same $(X, I, s)$. We write $M^* = (f g)^{-1}(X_s^*) \cong Y^*$ and $M_s = (f g)^{-1}(s)$. The input $M$ is *in blowup form* if $M \cong \mathrm{Bl}_{K_M} Y$ over $Y$ for a coherent ideal $K_M$ with $V(K_M) \subseteq Y_s$. An input $M'$ over $Y$ *dominates* $M$ if there is a morphism $M' \to M$ over $Y$. Since $Y^*$ is dense and $M$ is separated over $Y$, this morphism is unique [Har, Chapter II, Exercise 4.2].

$\mathrm{Good}(M)$ is the set of points of $M$ at which $M$ is regular and $I \mathcal{O}_M$ is invertible. It is open, because $M$ is of finite type over the excellent ring $A$. Its complement $\mathrm{Bad}(M)$ is closed, and it lies in $M_s$ by (H2). $M$ is *good* if $\mathrm{Bad}(M) = \emptyset$. A good input over $Y$ is a repair of $Y$, and a good input over $Y$ in blowup form is a repair in blowup form.

$\mathcal{V}_s$ is the set of valuation rings of $K$ that dominate $A$, with the topology induced from $\operatorname{ZR}(K/A)$ (Definition 12.3.1). For $\nu \in \mathcal{V}_s$ and an input $M$, the center $c_M(\nu)$ exists and is unique, because $M$ is proper over $X_s$, and it lies in $M_s$. Put $G(M) = \{\nu \in \mathcal{V}_s : c_M(\nu) \in \mathrm{Good}(M)\}$. A point $\nu$ of $\mathcal{V}_s$ is *closed* if it is a closed point of the space $\mathcal{V}_s$.

We use three facts on blowups. (F1) $\mathrm{Bl}_{K_1 K_2} T \cong \mathrm{Bl}_{K_2 \mathcal{O}_{T_1}} T_1$ over $T$, with $T_1 = \mathrm{Bl}_{K_1} T$; we prove it in Lemma 12.50.1. (F2) If $U \subseteq T$ is a quasi-compact open set, a $U$-admissible blowup of a $U$-admissible blowup of $T$ is a $U$-admissible blowup of $T$ [Stacks, Tag 080L]. Applied with $U = Y^*$, a blowup of an input in blowup form along an ideal whose zero set lies in its closed fibre is again in blowup form over $Y$. (F3) Blowing up commutes with flat base change [Stacks, Tag 0805], in particular with restriction to open sets and with localization.

Lemma 12.7.9 is stated for a regular variety. Its proof uses only that the local rings are factorial [Mat, Theorem 20.3], so it holds on every regular integral Noetherian scheme. We use it on open subsets of $\mathrm{Good}(M)$. For a nonzero coherent ideal $L$ on such a scheme we write $L = \mathcal{O}(-D) \cdot L'$ as there, so that $V(L')$ is the non-invertible locus of $L$.

We write $\mathrm{RelPrinc}(k)$ for $\mathrm{RelPrinc}_{4, \rm closed}(k)$, and $\mathrm{RelPrinc}^{\rm bl}(k)$ for the statement that every input over $k$ has a repair in blowup form.

### Blowups over the closed fibre

**Lemma 12.50.1 (products, joins, domination, extension).** Let $T$ be an integral Noetherian scheme.

1. Let $R$ be a local domain and $\mathfrak{a}, \mathfrak{b}$ ideals with $\mathfrak{a} \mathfrak{b} = (g)$, $g \ne 0$. Then $\mathfrak{a}$ and $\mathfrak{b}$ are principal.
2. (F1) For nonzero coherent ideals $K_1, K_2$ on $T$, $\mathrm{Bl}_{K_1 K_2} T \cong \mathrm{Bl}_{K_2 \mathcal{O}_{T_1}} T_1$ over $T$, where $T_1 = \mathrm{Bl}_{K_1} T$.
3. (Joins.) Let $M_a = \mathrm{Bl}_{K_a} Y$ and $M_b = \mathrm{Bl}_{K_b} Y$ be inputs over $Y$ in blowup form. The closure of the generic point in $M_a \times_Y M_b$ is $\mathrm{Bl}_{K_a K_b} Y$. It is an input over $Y$ in blowup form, and it dominates $M_a$ and $M_b$. If $O \subseteq M_a$ is an open set on which the rational map $M_a \dashrightarrow M_b$ is a morphism, the projection from the join to $M_a$ is an isomorphism over $O$.
4. (Domination.) Let $Q$ be any input over $Y$, and let $P = \mathrm{Bl}_{K_P} Y$ be an input in blowup form that dominates $Q$. Then $P \cong \mathrm{Bl}_{K_P \mathcal{O}_Q} Q$ over $Q$, and $V(K_P \mathcal{O}_Q) \subseteq Q_s$.
5. (Extension inside the closed fibre.) Let $M$ be an input over $Y$, let $\tilde U \subseteq M$ be open, let $G \subseteq \tilde U$ be closed with $G \subseteq M_s$, and let $H \subseteq \mathcal{O}_{\tilde U}$ be a coherent ideal with $V(H) \subseteq G$. Then there is a coherent ideal $H^\sharp \subseteq \mathcal{O}_M$ with $H^\sharp|_{\tilde U} = H$, $H^\sharp = \mathcal{O}_M$ off the closure $\bar G$ of $G$ in $M$, and $V(H^\sharp) \subseteq \bar G \subseteq M_s$.

Lean: none.

Status: proved here.

*Proof.* 1. Write $g = \sum_i a_i b_i$ with $a_i \in \mathfrak{a}$ and $b_i \in \mathfrak{b}$. Each $a_i b_i / g$ lies in $R$, and their sum is 1. Since $R$ is local, some $u = a_i b_i / g$ is a unit. For $a \in \mathfrak{a}$ the element $a b_i / g$ lies in $R$, and $a = (a b_i / g) u^{-1} a_i$. So $\mathfrak{a} = (a_i)$. The same holds for $\mathfrak{b}$.

2. Put $T_{12} = \mathrm{Bl}_{K_2 \mathcal{O}_{T_1}} T_1$ and $B = \mathrm{Bl}_{K_1 K_2} T$. Both are integral, since the ideals are nonzero. On $T_{12}$ the ideals $K_1 \mathcal{O}$ and $K_2 \mathcal{O}$ are invertible, so their product is invertible, and the universal property [Har, Chapter II, Proposition 7.14] gives a $T$-morphism $T_{12} \to B$. On $B$ the product $(K_1 \mathcal{O}_B)(K_2 \mathcal{O}_B)$ is invertible, so by part 1 each factor is locally principal, and it is nonzero because $B$ is integral. So $K_1 \mathcal{O}_B$ is invertible, and $B \to T$ factors through $T_1$. Then $K_2 \mathcal{O}_B$ is invertible, so $B \to T_1$ factors through $T_{12}$. The composite $B \to T_{12} \to B$ is a $T$-morphism, and the factorization through $\mathrm{Bl}_{K_1 K_2} T$ is unique, so it is the identity. The composite $T_{12} \to B \to T_{12}$ is the identity for the same reason, applied first to $T_1$ and then to $T_{12}$ over $T_1$.

3. Let $\Gamma$ be the join. On $\Gamma$ both $K_a \mathcal{O}$ and $K_b \mathcal{O}$ are invertible, so $\Gamma$ maps to $\mathrm{Bl}_{K_a K_b} Y$. On $\mathrm{Bl}_{K_a K_b} Y$ both factors are invertible by part 1, so it maps to $M_a \times_Y M_b$, and its image lies in $\Gamma$, because it is integral. Both maps are morphisms over $Y$ between integral schemes that are separated over $Y$ and isomorphic to $Y^*$ over $Y^*$, so they are inverse to each other. Also $V(K_a K_b) = V(K_a) \cup V(K_b) \subseteq Y_s$. Over $O$, the graph of the morphism $O \to M_b$ is closed in $O \times_Y M_b$, because $M_b$ is separated over $Y$. The graph is integral and contains the generic point, so it is the closure of the generic point over $O$, and it is isomorphic to $O$.

4. The ideal $K_P \mathcal{O}_P = (K_P \mathcal{O}_Q) \mathcal{O}_P$ is invertible, so $P \to Q$ factors through $B = \mathrm{Bl}_{K_P \mathcal{O}_Q} Q$. The composite $B \to Q \to Y$ makes $K_P$ invertible, so it factors through $P$. The composite $P \to B \to P$ is a $Y$-morphism, so it is the identity by the uniqueness in the universal property of $P = \mathrm{Bl}_{K_P} Y$. The two morphisms $B \to P \to Q$ and $B \to Q$ agree over the dense open set $Y^*$, and $Q$ is separated over $Y$, so they are equal. So $B \to P \to B$ is a $Q$-morphism, and it is the identity by the universal property of $B$. Finally $V(K_P \mathcal{O}_Q)$ is the preimage of $V(K_P) \subseteq Y_s$, so it lies in $Q_s$.

5. Apply Lemma 12.7.7, part 2, to the closed set $G$ of $\tilde U$. The closure $\bar G$ lies in $M_s$, because $M_s$ is closed in $M$. $\square$

**Lemma 12.50.2 (covering the closed fibre of the Zariski-Riemann space).** Let $M$ be an input over $Y$.

1. The center map $c_M \colon \mathcal{V}_s \to M$ is continuous, so $G(M)$ is open in $\mathcal{V}_s$.
2. $\mathcal{V}_s$ is quasi-compact.
3. Every point of $\mathcal{V}_s$ specializes to a closed point of $\mathcal{V}_s$. So a family of open sets of $\mathcal{V}_s$ that contains every closed point covers $\mathcal{V}_s$, and finitely many of its members cover $\mathcal{V}_s$.
4. $M$ is good if and only if $G(M) = \mathcal{V}_s$.

Lean: none.

Status: proved here, given Theorem 12.3.2.

*Proof.* 1. Let $\operatorname{Spec} B \subseteq M$ be an affine open set. A valuation $\nu \in \mathcal{V}_s$ has its center on $M$ in $\operatorname{Spec} B$ if and only if $B \subseteq \mathcal{O}_\nu$, by the uniqueness of the center. So $c_M^{-1}(\operatorname{Spec} B)$ is the intersection of $\mathcal{V}_s$ with $U(S)$ for a finite set $S$ of generators of $B$ over $A$, and on it $c_M$ is the continuous map $c_B$ of Proposition 12.3.3. So $c_M$ is continuous, and $G(M) = c_M^{-1}(\mathrm{Good}(M))$ is open.

2. $\mathcal{V}_s = c_A^{-1}(\{s\})$ is closed in $\operatorname{ZR}(K/A)$, since $c_A$ is continuous (Proposition 12.3.3). $\operatorname{ZR}(K/A)$ is quasi-compact (Theorem 12.3.2, [ZS2, Chapter VI, Section 17, Theorem 40]), so $\mathcal{V}_s$ is quasi-compact.

3. Let $\nu \in \mathcal{V}_s$, and let $C_0$ be the closure of $\{\nu\}$ in $\mathcal{V}_s$. It is quasi-compact. The intersection of a chain of nonempty closed subsets of $C_0$ is nonempty, so by Zorn's lemma $C_0$ contains a minimal nonempty closed subset $C$. The space is $T_0$: two different valuation rings differ in some element $a$, and $U(\{a\})$ contains one of them and not the other. If $x, y \in C$, then the closures of $\{x\}$ and $\{y\}$ are nonempty closed subsets of $C$, so both equal $C$, and $x$ and $y$ lie in each other's closure. So $x = y$, and $C = \{\mu\}$ for a closed point $\mu$ in the closure of $\nu$. An open set that contains $\mu$ contains $\nu$. The last claim follows from part 2.

4. Every point $y$ of $M_s$ is the center of some $\nu \in \mathcal{V}_s$: a valuation ring of $K$ that dominates $\mathcal{O}_{M, y}$ exists [AM69, Theorem 5.21], and it dominates $A$, because $y$ lies over $s$. Points off $M_s$ lie in $M^* \cong Y^*$, which is good by (H2). $\square$

### Weak strong principalization and relative patching

**Definition 12.50.3 ($\mathrm{SP}^{\rm w}$, $\mathrm{LU}^{\rm rel}_{\rm bl}$ and $\mathrm{Fund}^{\rm rel}$).**

1. An *SP-datum* over $Y$ is a triple $(M, U, L)$, where $M$ is an input over $Y$, not necessarily in blowup form, $U \subseteq \mathrm{Good}(M)$ is open, and $L \subseteq \mathcal{O}_U$ is a nonzero coherent ideal with $V(L) \subseteq U_s = U \cap M_s$.
2. $\mathrm{SP}^{\rm w}(M, U, L)$ is the statement: there is a coherent ideal $H \subseteq \mathcal{O}_U$ with $V(H) \subseteq V(L')$ such that $\mathrm{Bl}_H U$ is regular and $L \mathcal{O}_{\mathrm{Bl}_H U}$ is invertible.
3. $\mathrm{SP}^{\rm w}(Y)$ is the statement that $\mathrm{SP}^{\rm w}(M, U, L)$ holds for every SP-datum $(M, U, L)$ over $Y$, with $M$ any input over $Y$. $\mathrm{SP}^{\rm w}(k)$ is the statement that $\mathrm{SP}^{\rm w}(Y)$ holds for every input $Y$ over $k$.
4. For $\nu \in \mathcal{V}_s$, $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ is the statement that there is an input $M$ over $Y$ in blowup form with $\nu \in G(M)$. This is $\mathrm{LU}^{\rm rel}(\nu, Y)$ in blowup form (Definition 12.38.1).
5. For inputs $P, Q$ over $Y$ in blowup form, $\mathrm{Fund}^{\rm rel}(P, Q)$ is the statement that there is an input $W$ over $Y$ in blowup form that dominates $P$ and $Q$ with $G(W) \supseteq G(P) \cup G(Q)$.

**Remark 12.50.4 (on the definition of $\mathrm{SP}^{\rm w}$).**

1. Let $H$ be as in part 2 and $W = \mathrm{Bl}_H U$. Then $W \to U$ is projective and birational, it is an isomorphism over $U \setminus V(L')$, and $W$ is good, because $I \mathcal{O}_U$ is already invertible. Conversely, let $W \to U$ be projective and birational with $W$ integral and regular, $L \mathcal{O}_W$ invertible, and an isomorphism over $U \setminus V(L')$. Then $W \cong \mathrm{Bl}_H U$ with $V(H) \subseteq V(L')$. This is the proof of Lemma 12.7.6 with $U$ in place of $X$ and $V(L')$ in place of $G$. That proof uses that $U$ is regular, that $V(L')$ has codimension at least 2 (Lemma 12.7.9), and that a projective birational morphism to $U$ is a blowup, which is Corollary 12.32.14, since $U$ is open in $M$, which is projective over the affine scheme $X_s$, so $U$ has an ample line bundle.
2. $V(L') \subseteq V(L) \subseteq U_s$. So the center of $\mathrm{SP}^{\rm w}$ lies in the closed fibre.
3. The form of strong principalization over the closed fibre in the planning of this chapter asks in addition that the output is compatible with restriction and that its centers lie in the non-principal locus. It implies $\mathrm{SP}^{\rm w}$: extend $L'$ to $M$ by Lemma 12.50.1, part 5, apply the strong form, restrict to $U$ by (F3), and use Lemma 12.7.9 to pass from $L'$ to $L$. Every use of $\mathrm{SP}^{\rm w}$ below takes only the conclusion of part 2: $\mathrm{Bl}_H U$ is regular, $L$ becomes invertible, and $V(H) \subseteq V(L')$. No proof below follows centers one at a time. This is the relative form of the paragraph "Where weak principalization is used" after Theorem 12.7.13.
4. The scope in part 3 matters. Proposition 12.50.11 applies $\mathrm{SP}^{\rm w}$ to an input that is only projective over $Y$, and Theorem 12.50.13 proves $\mathrm{SP}^{\rm w}$ for any input.

**Theorem 12.50.5 (relative form of Theorem 12.19.11).**

1. Assume $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ for every closed point $\nu$ of $\mathcal{V}_s$, and $\mathrm{Fund}^{\rm rel}(P, Q)$ for all inputs $P, Q$ over $Y$ in blowup form. Then $Y$ has a repair in blowup form.
2. If $Y$ has a repair in blowup form, then $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ holds for every $\nu \in \mathcal{V}_s$.
3. If every input over $Y$ in blowup form has a repair in blowup form, then $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ holds at all closed $\nu \in \mathcal{V}_s$ and $\mathrm{Fund}^{\rm rel}(P, Q)$ holds for all inputs $P, Q$ over $Y$ in blowup form.

Lean: none.

Status: proved here, given Lemma 12.50.2.

*Proof.* 1. For each closed $\nu$ choose an input $M_\nu$ over $Y$ in blowup form with $\nu \in G(M_\nu)$. By Lemma 12.50.2, parts 1 and 3, the open sets $G(M_\nu)$ cover $\mathcal{V}_s$, and finitely many of them suffice, say for $M_1, \dots, M_r$. Put $W_1 = M_1$, and let $W_{j+1}$ be the input that $\mathrm{Fund}^{\rm rel}(W_j, M_{j+1})$ gives. By induction $G(W_j) \supseteq G(M_1) \cup \dots \cup G(M_j)$. So $G(W_r) = \mathcal{V}_s$, and $W_r$ is good by Lemma 12.50.2, part 4. It is in blowup form over $Y$.

2. Take $M = R$, the repair. Then $G(R) = \mathcal{V}_s$ by Lemma 12.50.2, part 4.

3. The first claim is part 2, applied to $Y$, which is an input over itself in blowup form with $K_Y = \mathcal{O}_Y$. For the second, let $J$ be the join of $P$ and $Q$ (Lemma 12.50.1, part 3). It is an input over $Y$ in blowup form. Let $R = \mathrm{Bl}_{K'} J$ be a repair of $J$ in blowup form, so $V(K') \subseteq J_s$. By (F2), $R$ is in blowup form over $Y$. It dominates $P$ and $Q$, and $G(R) = \mathcal{V}_s$. $\square$

A repair of $Y$ alone does not give $\mathrm{Fund}^{\rm rel}(P, Q)$. The repair need not dominate $P$ or $Q$, and the join of $P$, $Q$ and the repair can have bad points over the indeterminacy of the rational maps from the repair to $P$ and $Q$. So part 3 asks for repairs at all inputs over $Y$. For the global statements over $k$ this makes no difference. Example 12.19.15 shows that local uniformization at every point together with the monotonicity of good loci does not give patching by a formal argument. So $\mathrm{Fund}^{\rm rel}$ is a real hypothesis, and the rest of this part is about it.

**Construction 12.50.6 (relative form of Construction 12.7.11).** Let $M_0 = \mathrm{Bl}_{K_0} Y$ and $M_1 = \mathrm{Bl}_{K_1} Y$ be inputs over $Y$ in blowup form. Put $U_0 = \mathrm{Good}(M_0)$, $U_1 = \mathrm{Good}(M_1)$ and $N = G(M_0) \cup G(M_1)$.

Step 1. Let $\Gamma$ be the join of $M_0$ and $M_1$. By Lemma 12.50.1, parts 2 and 3, $\Gamma = \mathrm{Bl}_{K_0 K_1} Y = \mathrm{Bl}_{K_1 \mathcal{O}_{M_0}} M_0$.

Step 2. The triple $(M_0, U_0, K_1 \mathcal{O}_{U_0})$ is an SP-datum, because $V(K_1 \mathcal{O}_{M_0}) \subseteq M_{0, s}$. Let $W_0 = \mathrm{Bl}_{H_0} U_0$ be an output of $\mathrm{SP}^{\rm w}$ for it. Extend $H_0$ to $H_0^\sharp$ on $M_0$ by Lemma 12.50.1, part 5, with $G = V(H_0)$, and put
$$V_2 = \mathrm{Bl}_{H_0^\sharp \cdot K_1 \mathcal{O}_{M_0}} M_0, \qquad \pi \colon V_2 \to M_0.$$
The zero set of the center lies in $M_{0, s}$, so $V_2$ is in blowup form over $Y$ by (F2). Over $U_0$, by (F1) and (F3), $V_2$ restricts to $\mathrm{Bl}_{K_1 \mathcal{O}} W_0 = W_0$, because $K_1 \mathcal{O}_{W_0}$ is invertible. So $\pi^{-1}(U_0) \cong W_0$ is good. The ideal $K_1 \mathcal{O}_{V_2}$ is invertible, so $V_2$ maps to $\Gamma$ and to $M_1$. Call the second map $\alpha \colon V_2 \to M_1$.

Step 3. $V_2$ dominates $M_1$, so $V_2 = \mathrm{Bl}_{\mathcal{K}} M_1$ with $V(\mathcal{K}) \subseteq M_{1, s}$ (Lemma 12.50.1, part 4). The triple $(M_1, U_1, \mathcal{K}|_{U_1})$ is an SP-datum. Let $W_1 = \mathrm{Bl}_{H_1} U_1$ be an output of $\mathrm{SP}^{\rm w}$ for it. The choice of $W_1$ matters (Theorem 12.50.17). Extend $H_1$ to $H_1^\sharp$ on $M_1$, and put $V_3 = \mathrm{Bl}_{H_1^\sharp} M_1$ with $\beta \colon V_3 \to M_1$. Then $\beta^{-1}(U_1) \cong W_1$ is good, and $V_3$ is in blowup form over $Y$ by (F2), say $V_3 = \mathrm{Bl}_{K_3} Y$. The ideal $\mathcal{K} \mathcal{O}_{W_1}$ is invertible, so $W_1$ maps to $\mathrm{Bl}_{\mathcal{K}} U_1 = \alpha^{-1}(U_1)$. So the rational map $\gamma \colon V_3 \dashrightarrow V_2$ is a morphism on $\beta^{-1}(U_1)$.

Step 4. Put
$$L = \{c_{V_2}(\nu) : \nu \in N, \ c_{M_1}(\nu) \in \mathrm{Bad}(M_1)\}, \qquad A_1 = \alpha^{-1}(U_1),$$
and let $\Phi$ be the fundamental locus of $V_2 \dashrightarrow V_3$, the complement of the largest open set on which this map is a morphism. It is closed.

The construction has three properties.

(i) $L \subseteq \pi^{-1}(U_0) \subseteq \mathrm{Good}(V_2)$. Indeed, if $\nu \in N$ and $c_{M_1}(\nu)$ is bad, then $\nu \in G(M_0)$, and $c_{V_2}(\nu)$ maps to $c_{M_0}(\nu) \in U_0$.

(ii) $\Phi \subseteq V_{2, s}$. Over $Y^*$ both $V_2$ and $V_3$ are identified with $Y^*$, compatibly, so the map is a morphism there.

(iii) $\beta^{-1}(U_1)$ is good, and $\gamma$ is a morphism on it.

Steps 3 to 6 below use only these facts about $V_2$: it is an input over $Y$ in blowup form, it dominates $M_0$ and $M_1$, and $\pi^{-1}(U_0)$ is good. We call such a $V_2$ a *choice in Step 2 in the wide sense*. This is the relative form of Lemma 12.36.11, part 1.

**Definition 12.50.7 (the relative closure condition).** Construction 12.50.6, with its choices of $V_2$ and $W_1$, satisfies (A$^{\rm w}$)$^{\rm rel}$ if there is an open set $\tilde U_2$ of $V_2$ with
$$L \subseteq \tilde U_2 \subseteq \mathrm{Good}(V_2) \quad \text{and} \quad \overline{\Phi \cap \tilde U_2} \cap A_1 \subseteq \tilde U_2,$$
where the closure is taken in $V_2$. This is Definition 12.7.12 with $\mathrm{Reg}$ replaced by $\mathrm{Good}$ and $V_0, V_1$ replaced by $M_0, M_1$.

**Theorem 12.50.8 (relative form of Theorem 12.7.13).** Let $M_0, M_1$ be inputs over $Y$ in blowup form. Assume $\mathrm{SP}^{\rm w}$ at the SP-data of Steps 2 and 3 of Construction 12.50.6 and of Step 5 below. If the construction satisfies (A$^{\rm w}$)$^{\rm rel}$ for some choice, then $\mathrm{Fund}^{\rm rel}(M_0, M_1)$ holds.

Lean: none.

Status: proved here.

*Proof.* Put $G = \Phi \cap \tilde U_2$. It is closed in $\tilde U_2$, and its closure $\bar G$ in $V_2$ lies in $V_{2, s}$ by property (ii).

Step 5 (removal of the fundamental locus over $\tilde U_2$). By Lemma 12.50.1, parts 2 and 3, the join of $V_2$ and $V_3$ is $\mathrm{Bl}_{K_3 \mathcal{O}_{V_2}} V_2$. Put $J_2 = K_3 \mathcal{O}_{\tilde U_2}$. Then $V(J_2) \subseteq \tilde U_2 \cap V_{2, s}$, so $(V_2, \tilde U_2, J_2)$ is an SP-datum. We claim $V(J_2') \subseteq G$. Let $x \in \tilde U_2 \setminus \Phi$. Near $x$ the map to $V_3$ is a morphism, so by Lemma 12.50.1, part 3, the join is an isomorphism over a neighbourhood of $x$. So $J_2$ is invertible at $x$, and $J'_{2, x} = \mathcal{O}_x$ by Lemma 12.7.9. Now $\mathrm{SP}^{\rm w}$ gives $W_2 = \mathrm{Bl}_{H_2} \tilde U_2$ with $V(H_2) \subseteq V(J_2') \subseteq G$, $W_2$ regular and $J_2 \mathcal{O}_{W_2}$ invertible. Extend $H_2$ to $H_2^\sharp$ on $V_2$ by Lemma 12.50.1, part 5, so that $V(H_2^\sharp) \subseteq \bar G$ and $H_2^\sharp = \mathcal{O}$ off $\bar G$. Put $V_4 = \mathrm{Bl}_{H_2^\sharp} V_2$ with $\delta \colon V_4 \to V_2$. Then $V_4$ is in blowup form over $Y$ by (F2), $\delta^{-1}(\tilde U_2) \cong W_2$ is good, $\delta$ is an isomorphism over $V_2 \setminus \bar G$, and on $\delta^{-1}(\tilde U_2)$ the rational map $V_4 \dashrightarrow V_3$ is the morphism $W_2 \to \mathrm{Bl}_{J_2} \tilde U_2 \to V_3$.

Step 6 (the final model). Let $W$ be the join of $V_4$ and $V_3$. It is an input over $Y$ in blowup form by Lemma 12.50.1, part 3, and it dominates $V_4$, $V_2$, $M_0$, $V_3$ and $M_1$. Let $\nu \in N$, and let $p_2, p_3, p_4$ be its centers on $V_2, V_3, V_4$.

- Case (a): $c_{M_1}(\nu) \in \mathrm{Bad}(M_1)$. Then $p_2 \in L \subseteq \tilde U_2$, so $p_4 \in \delta^{-1}(\tilde U_2)$, which is good, and the map to $V_3$ is a morphism near $p_4$. By Lemma 12.50.1, part 3, $W \cong V_4$ near the center of $\nu$ on $W$, so $\nu \in G(W)$.
- Case (b): $c_{M_1}(\nu) \in U_1$ and $p_2 \in \tilde U_2$. The same argument applies.
- Case (c): $c_{M_1}(\nu) \in U_1$ and $p_2 \notin \tilde U_2$. Then $p_2 \in A_1 \setminus \tilde U_2$, so $p_2 \notin \bar G$ by (A$^{\rm w}$)$^{\rm rel}$, and $\delta$ is an isomorphism over a neighbourhood $O_2$ of $p_2$. Also $p_3 \in \beta^{-1}(U_1)$, which is good, and $\gamma(p_3) = p_2$. On $O_3 = \beta^{-1}(U_1) \cap \gamma^{-1}(O_2)$ the map $V_3 \dashrightarrow V_4$ is the morphism $(\delta|_{\delta^{-1}(O_2)})^{-1} \circ \gamma$. By Lemma 12.50.1, part 3, with the roles exchanged, $W \cong V_3$ near the center of $\nu$, and $\nu \in G(W)$.

So $G(W) \supseteq N = G(M_0) \cup G(M_1)$. $\square$

The condition (A$^{\rm w}$)$^{\rm rel}$ is used only in case (c). As in Section 12.20, it can be replaced by the relative form of (A$^\natural$) (Definition 12.20.105), with the proof of Theorem 12.20.106. No normalization is needed in Construction 12.50.6. All models are blowups of $Y$ with centers in $Y_s$, joins of such blowups are such blowups, and Lemma 12.7.9 is used only on good loci, which are regular.

**Corollary 12.50.9 (patching from three hypotheses).** Assume $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ for every closed $\nu \in \mathcal{V}_s$, $\mathrm{SP}^{\rm w}(Y)$, and that for every pair of inputs over $Y$ in blowup form Construction 12.50.6 has a choice that satisfies (A$^{\rm w}$)$^{\rm rel}$. Then $Y$ has a repair in blowup form.

Lean: none.

Status: proved here.

*Proof.* Theorem 12.50.8 gives $\mathrm{Fund}^{\rm rel}$, and Theorem 12.50.5, part 1, gives the repair. $\square$

**Remark 12.50.10 ($\mathrm{SP}^{\rm w}$ and local uniformization are not known to suffice).** $\mathrm{SP}^{\rm w}$ controls a modification of $M$ over $\mathrm{Good}(M)$ only. In Construction 12.50.6 this is enough for Steps 2, 3 and 5. It also gives a model that dominates $M_0$ and $M_1$ and is good on $G(M_0)$: take $V_2$ and Lemma 12.50.1, part 3. The two-sided conclusion of $\mathrm{Fund}^{\rm rel}$ needs case (c) of Step 6, and case (c) needs (A$^{\rm w}$)$^{\rm rel}$ or its weaker form. No form of $\mathrm{SP}^{\rm w}$ says how the closure of the fundamental locus over $\mathrm{Good}(V_2)$ meets $A_1$, and Remark 12.36.10 shows that the closure condition can fail for a given choice. So the statement "$\mathrm{SP}^{\rm w}$ and $\mathrm{LU}^{\rm rel}$ give $\mathrm{RelPrinc}$" is open. Under $\mathrm{RelPrinc}^{\rm bl}(k)$ its conclusion holds, so it cannot be refuted without refuting $\mathrm{RelPrinc}^{\rm bl}(k)$. The relative closure condition is the relative form of the kernel K2, and Theorem 12.50.17 reduces it to repairs at new inputs. Section 12.54 makes this precise. Over one function field $K$, the statement is equivalent to the statement that $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ give the agreement condition $\mathrm{AG}(K)$ of Definition 12.54.9 (Theorem 12.54.12). At one datum, AG is equivalent to repairs at the inputs $E_t$, and the stronger claim that every output of $\mathrm{SP}^{\rm w}$ agrees is false (Proposition 12.54.10). The statement stays open.

**Proposition 12.50.11 (from projective form to blowup form).** Assume $\mathrm{SP}^{\rm w}(Y)$. Let $M$ be an input over $Y$, projective over $Y$ and not necessarily in blowup form. Then there is an input $M'''$ over $Y$ in blowup form that dominates $M$, such that the preimage of $\mathrm{Good}(M)$ in $M'''$ is good. So $G(M''') \supseteq G(M)$, and $\mathrm{Bad}(M''')$ lies over $\mathrm{Bad}(M)$. In particular:

1. $\mathrm{LU}^{\rm rel}(\nu, Y)$ implies $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$;
2. if $Y$ has a repair, then $Y$ has a repair in blowup form.

The proof uses $\mathrm{SP}^{\rm w}$ at one SP-datum on $M$ only.

Lean: none.

Status: proved here, given Theorem 12.35.2.

*Proof.* The morphism $M \to Y$ is proper, $Y$ is Noetherian, and it is an isomorphism over the quasi-compact open set $Y^*$. Theorem 12.35.2 [Stacks, Tag 081T] gives a $Y^*$-admissible blowup $P = \mathrm{Bl}_K Y$ that dominates $M$. Since $Y$ is Noetherian, $K$ is a coherent ideal with $V(K) \cap Y^* = \emptyset$, so $V(K) \subseteq Y_s$. By Lemma 12.50.1, part 4, with $Q = M$, we have $P = \mathrm{Bl}_{K \mathcal{O}_M} M$. The triple $(M, \mathrm{Good}(M), K \mathcal{O}_{\mathrm{Good}(M)})$ is an SP-datum, and $\mathrm{SP}^{\rm w}$ gives $\mathrm{Bl}_H \mathrm{Good}(M)$, regular, with $K \mathcal{O}$ invertible and $V(H) \subseteq M_s$. Extend $H$ to $H^\sharp$ on $M$ by Lemma 12.50.1, part 5, and put $M''' = \mathrm{Bl}_{H^\sharp \cdot K \mathcal{O}_M} M$. By (F1), $M''' = \mathrm{Bl}_{H^\sharp \mathcal{O}_P} P$, and $V(H^\sharp \mathcal{O}_P) \subseteq P_s$. So $M'''$ is in blowup form over $Y$ by (F2). Over $\mathrm{Good}(M)$, by (F1) and (F3), $M'''$ restricts to $\mathrm{Bl}_{K \mathcal{O}}(\mathrm{Bl}_H \mathrm{Good}(M)) = \mathrm{Bl}_H \mathrm{Good}(M)$, which is good. This gives the main claim. For part 1, let $M$ be good at $c_M(\nu)$; then $c_{M'''}(\nu)$ lies over $\mathrm{Good}(M)$, so it is good. For part 2, take $M$ to be the repair; then $M'''$ is good. $\square$

### The regress

**Lemma 12.50.12 (spreading out an SP-datum).** Let $(M, U, L)$ be an SP-datum over $Y$. There are an affine open neighbourhood $X^\circ$ of $s$ in $X$, an integral regular quasi-projective 4-fold $U^\circ$ over $k$ with a morphism $U^\circ \to X^\circ$, and a nonzero coherent ideal $L^\circ \subseteq \mathcal{O}_{U^\circ}$ with these properties.

1. $U^\circ \times_{X^\circ} X_s \cong U$, and every point of $U^\circ$ over $s$ lies in $U$.
2. $L^\circ|_U = L$, and $L^\circ = \mathcal{O}$ off the fibre over $s$. So $V(L^\circ) = V(L)$ and $V(L^{\circ\prime}) = V(L')$ as subsets of $U_s$.

Lean: none.

Status: proved here, given [EGA4, 8.8.2 and 8.10.5].

*Proof.* 1. $M$ is projective over $A$, and $X_s$ is the limit of the affine open neighbourhoods of $s$ in $X$. By [EGA4, 8.8.2 and 8.10.5] there are an affine open $X^\circ \ni s$ and a projective morphism $M^\circ \to X^\circ$ with $M^\circ \times_{X^\circ} X_s \cong M$ (Remark 12.32.21, part 3). The generic point $\eta$ of $M$ maps to a point $\eta^\circ$ of $M^\circ$. Let $M^\circ_1$ be the closure of $\eta^\circ$ with its reduced structure. Then $M^\circ_1 \times_{X^\circ} X_s$ is a closed subscheme of the integral scheme $M$ that contains $\eta$. Its ideal $\mathcal{J}$ has $\mathcal{J}_\eta = 0$, and $\mathcal{O}_M$ is torsion free, so $\mathcal{J} = 0$. So we may replace $M^\circ$ by $M^\circ_1$, which is integral. The map $M \to M^\circ$ is a homeomorphism onto its image, and the local rings agree. Let $C$ be the closure in $M^\circ$ of the image of $M \setminus U$. Then $C \cap M = M \setminus U$, because $M \setminus U$ is closed in $M$. The regular locus of $M^\circ$ is open, because $M^\circ$ is of finite type over $k$, and it contains $U$. Put $U^\circ = (M^\circ \setminus C) \cap \mathrm{Reg}(M^\circ)$. It is open in $M^\circ$, so it is integral, regular and quasi-projective over $k$, and it has dimension 4, because its function field is $K$. Also $U^\circ \times_{X^\circ} X_s = U$, and a point of $U^\circ$ over $s$ is a point of $M$ off $C$, so it lies in $U$.

2. $V(L) \subseteq U_s = V(\mathfrak{m}_s \mathcal{O}_U)$, and $U$ is Noetherian, so $L \supseteq \mathfrak{m}_s^n \mathcal{O}_U$ for some $n$. The closed subscheme $U_n = U \times_{X_s} \operatorname{Spec}(A / \mathfrak{m}_s^n)$ of $U$ is also the closed subscheme $U^\circ \times_{X^\circ} \operatorname{Spec}(\mathcal{O}_X / \mathfrak{m}_s^n)$ of $U^\circ$. Let $L^\circ$ be the kernel of $\mathcal{O}_{U^\circ} \to \mathcal{O}_{U_n} / L \mathcal{O}_{U_n}$. It is coherent and equal to $\mathcal{O}$ off $U_n$. Its restriction to $U$ is the kernel of $\mathcal{O}_U \to \mathcal{O}_{U_n} / L \mathcal{O}_{U_n}$, which is $L$, because $L \supseteq \mathfrak{m}_s^n \mathcal{O}_U$. So $V(L^\circ) = V(L)$. At a point of $V(L^\circ)$ the local rings of $U$ and $U^\circ$ and the stalks of $L$ and $L^\circ$ are the same, so the divisorial parts agree there, and $V(L^{\circ\prime}) = V(L')$. $\square$

This is the kernel construction of Remark 12.32.23(b). No shrinking of $U^\circ$ is needed, and nothing off the fibre over $s$ is changed. The ideal $I \mathcal{O}_{U^\circ}$ need not be invertible off the fibre over $s$. This does no harm, because the inputs below use the ideal $L^\circ$.

**Theorem 12.50.13 ($\mathrm{SP}^{\rm w}$ from Theorem A and repairs at finitely many points).** Let $(M, U, L)$ be an SP-datum over $Y$, and let $U^\circ$, $L^\circ$ be as in Lemma 12.50.12. Let $\sigma \colon W_A \to U^\circ$ and $F$ be the output of Theorem 12.32.17 (Theorem A) for $(U^\circ, L^\circ)$, so that $W_A = \mathrm{Bl}_{J_A} U^\circ$ with $V(J_A) \subseteq V(L^{\circ\prime})$. Then $F$ is a finite set of closed points of $U_s \cap V(L')$, and for each $t \in F$,
$$D_t = (U^\circ, \ L^\circ, \ t, \ W_A \times_{U^\circ} \operatorname{Spec} \mathcal{O}_{U^\circ, t})$$
is an input over $k$. If every $D_t$ has a repair in blowup form, then $\mathrm{SP}^{\rm w}(M, U, L)$ holds. The base ring $\mathcal{O}_{U^\circ, t} = \mathcal{O}_{M, t}$ of $D_t$ strictly dominates $A$.

Lean: none.

Status: proved here, given Theorem 12.32.17, Lemma 12.50.12 and Remark 12.32.23(b).

*Proof.* Theorem 12.32.17 applies, since $U^\circ$ is an integral regular quasi-projective 4-fold over $k$. It gives $W_A$ with $\sigma$ an isomorphism over $U^\circ \setminus V(L^{\circ\prime})$, $L^\circ \mathcal{O}_{W_A}$ invertible, $W_A$ regular over $U^\circ \setminus F$, and $F \subseteq V(L^{\circ\prime})$. So $F$ lies over $s$, and by Lemma 12.50.12 it is a finite set of closed points of $U_s \cap V(L')$. Theorem A changes $U^\circ$ only over $V(L^{\circ\prime})$, which lies over $s$. So the surfaces it treats by Proposition 12.32.5 and the curves it treats by Theorem 12.32.15 lie in the closed fibre $U_s$ (Remark 12.32.19).

$D_t$ is an input. The base $U^\circ$ is an integral regular quasi-projective 4-fold, $L^\circ$ is a nonzero coherent ideal, and $t$ is a closed point of its non-invertible locus. (H1) holds, because $\sigma$ is an isomorphism over $U^\circ \setminus V(L^{\circ\prime})$. (H2) holds, because the points of the punctured spectrum of $\mathcal{O}_{U^\circ, t}$ are not closed in $U^\circ$, so they lie in $U^\circ \setminus F$, over which $W_A$ is regular and $L^\circ \mathcal{O}_{W_A}$ is invertible.

$W_A \to U^\circ$ is a model as in the proof of Theorem 12.32.22 for $(U^\circ, L^\circ)$, with finite bad image contained in $F$. Let $\mathrm{Bl}_{K_t}(W_A \times_{U^\circ} \operatorname{Spec} \mathcal{O}_{U^\circ, t})$ be the given repairs. Remark 12.32.23(b) gives a coherent ideal $\mathcal{K}$ on $W_A$ with $V(\mathcal{K})$ over $F$, such that $W'' = \mathrm{Bl}_{\mathcal{K}} W_A$ is isomorphic to the given repair over each $t \in F$ and to $W_A$ over $U^\circ \setminus F$. So $W''$ is regular and $L^\circ \mathcal{O}_{W''}$ is invertible. The composite $W'' \to U^\circ$ is a blowup of a blowup, and both centers lie over $V(L^{\circ\prime})$. By (F2), applied with the quasi-compact open set $U^\circ \setminus V(L^{\circ\prime})$, $W'' = \mathrm{Bl}_{J''} U^\circ$ with $V(J'') \subseteq V(L^{\circ\prime})$.

Localize. By (F3), $W'' \times_{X^\circ} X_s = \mathrm{Bl}_{J''|_U} U$. Its local rings are local rings of $W''$, so it is regular, and $L \mathcal{O}$ is invertible on it. Also $V(J''|_U) \subseteq V(L')$. This is $\mathrm{SP}^{\rm w}(M, U, L)$ with $H = J''|_U$.

For the last claim, $t$ lies over $s$, so $\mathcal{O}_{M, t}$ dominates $A$. The point $t$ lies in $U \subseteq \mathrm{Good}(M)$, so $I \mathcal{O}_{M, t}$ is principal, while $I A$ is not principal, because $s \in Z$. So $\mathcal{O}_{M, t} \ne A$. $\square$

The descendants $D_t$ have three features. Their base point $t$ is a good point of $M$, so the regress creates new problems where a join of good models is bad, not where $Y$ is bad. Their ideal is $L^\circ$, not $I$. And $L^\circ \mathcal{O}_{W_A}$ is already invertible, so $D_t$ is a pure resolution problem in the sense of Proposition 12.36.3.

**Theorem 12.50.14 (projective form and blowup form are equivalent).** Let $k$ be a field.

1. $\mathrm{RelPrinc}(k)$ implies $\mathrm{SP}^{\rm w}(k)$.
2. $\mathrm{RelPrinc}(k)$ holds if and only if $\mathrm{RelPrinc}^{\rm bl}(k)$ holds.

Lean: none.

Status: proved here, given Theorem 12.35.2 (Raynaud and Gruson, [Stacks, Tag 081T]) and Theorem 12.32.17.

*Proof.* 1. Let $(M, U, L)$ be an SP-datum over an input $Y$ over $k$, and let $U^\circ$, $L^\circ$ be as in Lemma 12.50.12. Theorem 12.32.22 (Theorem C), applied to $(U^\circ, L^\circ)$ under $\mathrm{RelPrinc}(k)$, gives $W \to U^\circ$ with $W$ regular and integral, an isomorphism over the invertible locus of $L^\circ$, $L^\circ \mathcal{O}_W$ invertible, and $W \cong \mathrm{Bl}_J U^\circ$ with $V(J) \subseteq V(L^{\circ\prime})$. By (F3), $\mathrm{Bl}_{J|_U} U = W \times_{X^\circ} X_s$ is regular and makes $L$ invertible, and $V(J|_U) \subseteq V(L')$ by Lemma 12.50.12, part 2. So $\mathrm{SP}^{\rm w}(M, U, L)$ holds.

2. A repair in blowup form is projective over $Y$, because a blowup along a coherent ideal of a Noetherian scheme is projective. So $\mathrm{RelPrinc}^{\rm bl}(k)$ implies $\mathrm{RelPrinc}(k)$. Conversely, assume $\mathrm{RelPrinc}(k)$, and let $Y$ be an input over $k$. By part 1, $\mathrm{SP}^{\rm w}(Y)$ holds, and $Y$ has a repair. Proposition 12.50.11, part 2, gives a repair in blowup form. $\square$

**Remark 12.50.15 (what stays open in Remark 12.32.27).**

1. Theorem 12.50.14 settles the global form of Remark 12.32.27. The per-input form stays open: given a projective repair of one input $Y$, does $Y$ have a repair in blowup form? Proposition 12.50.11 answers it under $\mathrm{SP}^{\rm w}(Y)$, and Theorem 12.50.13 reduces $\mathrm{SP}^{\rm w}(Y)$ to repairs at other inputs.
2. The proof of Theorem 12.32.22 applies projective $\mathrm{RelPrinc}(k)$ at a sequence of inputs, one point at a time. Only the first of them is a germ of $W_A$. The later ones are germs of models that Lemma 12.32.13 has already changed. So Theorem C does not use repairs exactly at the inputs $D_t$ of Theorem 12.50.13. Only the route through repairs in blowup form, Theorem 12.50.13, uses exactly the $D_t$, because Remark 12.32.23(b) glues repairs in blowup form at all points of $F$ at once.

In the rest of this part let $F_1$ be the *bad image* of $A_1 = \alpha^{-1}(U_1) \to U_1$ in Construction 12.50.6, the set of points of $U_1$ over which $A_1$ is not good.

**Lemma 12.50.16 (the bad image).** $F_1$ is closed in $U_1$, $F_1 \subseteq V(\mathcal{K}') \subseteq U_{1, s}$, and $F_1 \cap \alpha(L) = \emptyset$.

Lean: none.

Status: proved here.

*Proof.* $F_1$ is the image of the closed set $\mathrm{Bad}(V_2) \cap A_1$ under the proper morphism $A_1 \to U_1$, so it is closed. Here $\mathcal{K}'$ is the non-invertible part of $\mathcal{K}|_{U_1}$, as in Lemma 12.7.9 on the regular scheme $U_1$. Over $U_1 \setminus V(\mathcal{K}')$ the ideal $\mathcal{K}$ is invertible, so $A_1 = \mathrm{Bl}_{\mathcal{K}} U_1 \to U_1$ is an isomorphism there, and $A_1$ is good there. Finally $\alpha(L) \subseteq \mathrm{Bad}(M_1)$, while $F_1 \subseteq U_1 = \mathrm{Good}(M_1)$. $\square$

**Theorem 12.50.17 (the relative closure condition from a finite bad image).** In Construction 12.50.6 fix a choice of $V_2$ in the wide sense, and assume that $F_1$ is a finite set of closed points of $M_1$. Spread out the SP-datum $(M_1, U_1, \mathcal{K}|_{U_1})$ by Lemma 12.50.12 to $U_1^\circ$ and $\mathcal{K}^\circ$. For $t \in F_1$ put
$$E_t = (U_1^\circ, \ \mathcal{K}^\circ, \ t, \ \mathrm{Bl}_{\mathcal{K}^\circ} U_1^\circ \times_{U_1^\circ} \operatorname{Spec} \mathcal{O}_{U_1^\circ, t}).$$
Each $E_t$ is an input over $k$, and its base ring $\mathcal{O}_{M_1, t}$ strictly dominates $A$. If every $E_t$ has a repair in blowup form, then $W_1$ in Step 3 can be chosen so that (A$^{\rm w}$)$^{\rm rel}$ holds.

Lean: none.

Status: proved here, given Lemma 12.50.12 and Remark 12.32.23(b).

*Proof.* Put $A^\circ = \mathrm{Bl}_{\mathcal{K}^\circ} U_1^\circ$. Off the fibre over $s$ we have $\mathcal{K}^\circ = \mathcal{O}$, so $A^\circ$ is isomorphic to the regular scheme $U_1^\circ$ there, and $\mathcal{K}^\circ$ is invertible there. Over $X_s$ we have $A^\circ \times_{X^\circ} X_s = A_1$ by (F3). So the bad image of $A^\circ \to U_1^\circ$ is $F_1$, and $A^\circ$ is a model as in the proof of Theorem 12.32.22 for $(U_1^\circ, \mathcal{K}^\circ)$: it is an isomorphism over the invertible locus of $\mathcal{K}^\circ$, by Lemma 12.7.9, and $\mathcal{K}^\circ \mathcal{O}_{A^\circ}$ is invertible. As in the proof of Theorem 12.50.13, $E_t$ is an input, since $t \in F_1 \subseteq V(\mathcal{K}') = V(\mathcal{K}^{\circ\prime})$, and its base ring strictly dominates $A$.

Glue the repairs by Remark 12.32.23(b). This gives $Y'^\circ = \mathrm{Bl}_{\mathcal{K}''} A^\circ$, good, with $V(\mathcal{K}'')$ over $F_1$, and isomorphic to $A^\circ$ over $U_1^\circ \setminus F_1$. By (F2), $Y'^\circ = \mathrm{Bl}_{H^\circ} U_1^\circ$ with $V(H^\circ) \subseteq V(\mathcal{K}^{\circ\prime})$. Localize by (F3): $Y' = Y'^\circ \times_{X^\circ} X_s = \mathrm{Bl}_{H_1} U_1$ with $H_1 = H^\circ|_{U_1}$ and $V(H_1) \subseteq V(\mathcal{K}')$. It is regular, and $\mathcal{K} \mathcal{O}_{Y'}$ is invertible, because $Y'$ maps to $A_1 = \mathrm{Bl}_{\mathcal{K}} U_1$. So $W_1 = Y'$ is an output of $\mathrm{SP}^{\rm w}$ for the datum of Step 3. We make this choice.

With this choice, $\gamma$ on $\beta^{-1}(U_1) \cong Y'$ is the morphism $Y' \to A_1$. It is an isomorphism over $A_1 \setminus \alpha^{-1}(F_1)$, so $V_2 \dashrightarrow V_3$ is a morphism on $A_1 \setminus \alpha^{-1}(F_1)$, and $\Phi \cap A_1 \subseteq \alpha^{-1}(F_1)$. The set $\alpha^{-1}(F_1)$ is closed in $V_2$, because $F_1$ is a finite set of closed points of $M_1$, and it misses $L$ by Lemma 12.50.16. Put $\tilde U_2 = \mathrm{Good}(V_2) \setminus \alpha^{-1}(F_1)$. It is open, and it contains $L$ by property (i). Then
$$\Phi \cap \tilde U_2 \subseteq \Phi \setminus \alpha^{-1}(F_1) \subseteq V_2 \setminus A_1 = \alpha^{-1}(\mathrm{Bad}(M_1)),$$
which is closed. So $\overline{\Phi \cap \tilde U_2} \cap A_1 = \emptyset$, and (A$^{\rm w}$)$^{\rm rel}$ holds. $\square$

This follows the pattern of Theorem 12.36.5, part 4. It does not need the route through Section 12.26.

**Conjecture 12.50.18 (relative form of Theorem 12.36.14).** In Construction 12.50.6, after Step 2, there is a projective birational morphism $h \colon V_2^+ \to V_2$ with $V_2^+$ integral and $h$ an isomorphism over $\mathrm{Good}(V_2)$, such that the bad image of $(\alpha h)^{-1}(U_1) \to U_1$ is a finite set of closed points of $M_1$.

Lean: none.

Status: proved, by Theorem 12.54.5, in a stronger form: $V_2^+$ is normal, and $h$ is an isomorphism over all of $\operatorname{Reg}(V_2)$. Step 4 of the plan below is not needed (Lemma 12.54.1). The proof uses neither K1, nor $\mathrm{RelPrinc}(k)$, nor $\mathrm{SP}^{\rm w}$. It rests on Theorem 12.35.1, so on clause 2 of Theorem 12.35.5, which its source proves only by a sketch.

Given the conjecture, $V_2^+$ dominates $M_0$ and $M_1$, and it is good over $\pi^{-1}(U_0)$, because $h$ is an isomorphism over $\mathrm{Good}(V_2)$. Proposition 12.50.11, applied to $V_2^+$, gives an input in blowup form with the same properties, whose bad points lie over $\mathrm{Bad}(V_2^+)$. So it is a choice in Step 2 in the wide sense with a finite bad image $F_1$, and Theorem 12.50.17 applies to it. This is Corollary 12.54.6.

The proof of Theorem 12.36.14 has to be rewritten in the relative setting in six steps. Theorem 12.54.5 does this, and Remark 12.54.7 compares the steps. One step of the proof of Theorem 12.36.14 fails as written: a point closed in an open subset of $V_2$ need not be a closed point, since $V_2$ is not a Jacobson scheme. Lemma 12.54.2 replaces it.

1. *Normalize.* $V_2$, or its part $A_1$, can have singular components of codimension 1, and Proposition 12.36.13 uses the condition $R_1$ of a normal scheme to bound the dimension of the bad set by 2. Replace $V_2$ by its normalization. It is finite over $V_2$, because $V_2$ is excellent, it is an isomorphism over the regular set $\mathrm{Good}(V_2)$, and it still dominates $M_0$ and $M_1$. The blowup form is lost here. Step 6 restores it.
2. *Bad equals singular on $A_1$.* Over $U_1$ the ideal $I$ is invertible, so on the part over $U_1$ the bad locus is the singular locus. This is what lets Propositions 12.36.12 and 12.36.13, which are about singular loci, apply.
3. *Heights.* For a point $x$ of $V_2$ over $s$, $\dim \mathcal{O}_{V_2, x} = 4 - \dim \overline{\{x\}}$, where the closure is taken in the closed fibre. This follows from the dimension formula over the universally catenary ring $A$ [Mat, Theorem 15.6], since $V_2$ is integral, of finite type and birational over $A$. The dimension counts of Proposition 12.36.13 and of Proposition 12.36.12 need it: the generic points of the 2-dimensional components of the bad set have height 2, and those of its 1-dimensional components have height 3.
4. *Spread out before Lemma B (not needed).* Lemma 12.54.1 proves Lemma 12.32.13 and Lemma 12.36.15 over a base with an ample invertible sheaf, so this step can be omitted. Lemma 12.32.13 and Lemma 12.36.15 assume that the base is an integral quasi-projective scheme over $k$. So spread $V_2$ out to $V_2^\circ$ over $X^\circ$ as in Lemma 12.50.12, part 1, apply the two lemmas there, and localize at $s$. After localization the part that the lemmas do not control lies over $\mathrm{Bad}(V_2) \subseteq V_{2, s}$.
5. *Theorem 12.35.1 is used unchanged.* It is stated for reduced, separated, Noetherian, excellent schemes of dimension at most 3 with an ample invertible sheaf, so it applies to the semilocalization at the curves directly. Theorem 12.5.7 applies to the 2-dimensional semilocalization at the surfaces, as in Proposition 12.36.13.
6. *Restore blowup form.* Apply Proposition 12.50.11 to the model of steps 1 to 5. This uses $\mathrm{SP}^{\rm w}$ at one SP-datum. By Theorem 12.50.13 it is a call of the regress, and its inputs $D_t$ count among the descendants in Theorem 12.50.19.

**Theorem 12.50.19 (the regress for one input).** Let $Y$ be an input over $k$. Assume $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ for every closed $\nu \in \mathcal{V}_s$,. Then there is a finite set $\mathcal{D}(Y)$ of inputs over $k$, the *descendants* of $Y$, such that if every member of $\mathcal{D}(Y)$ has a repair in blowup form, then $Y$ has a repair in blowup form. The descendants are:

1. the inputs $D_t$ of Theorem 12.50.13 for the $\mathrm{SP}^{\rm w}$ calls in Steps 2 and 5 of each of the $r - 1$ applications of Theorem 12.50.8, and for the call of Proposition 12.50.11 in step 6 of the plan after Conjecture 12.50.18 (Corollary 12.54.6);
2. the inputs $E_t$ of Theorem 12.50.17.

The base ring of every descendant is a regular local ring $\mathcal{O}_{N, t}$ of dimension 4 with fraction field $K$, for an input $N$ over $Y$ and a closed point $t$ of $\mathrm{Good}(N) \cap N_s$. It strictly dominates $A$.

Lean: none.

Status: proved here, given Theorem 12.54.5 and Corollary 12.54.6. It is a proved reduction in $\mathrm{SP}^{\rm w}$ form, given cited results. It keeps $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ as a hypothesis, and through Theorem 12.54.5 it depends on Theorem 12.35.1, so on the sketched clause 2 of Theorem 12.35.5 (Remark 12.54.8).

*Proof.* Follow the proof of Theorem 12.50.5, part 1, with $r$ models $M_1, \dots, M_r$. For each of the $r - 1$ uses of $\mathrm{Fund}^{\rm rel}$, run Construction 12.50.6, with $V_2$ replaced by the model in blowup form of Corollary 12.54.6 and with $W_1$ chosen by Theorem 12.50.17. Then Theorem 12.50.8 gives $\mathrm{Fund}^{\rm rel}$, with Theorem 12.50.13 at every $\mathrm{SP}^{\rm w}$ call. Each call contributes finitely many descendants, and there are finitely many calls. The last claim is part of Theorems 12.50.13 and 12.50.17. $\square$

The same argument applies to a descendant, whose base ring $R$ plays the role of $A$. So every descendant of a descendant has a base ring that strictly dominates $R$.

**Remark 12.50.20 (the tree of descendants).**

1. Applying Theorem 12.50.19 to each descendant gives a rooted tree of inputs over $k$ with finite branching. Along a branch the base rings form a chain $A \subsetneq R_1 \subsetneq R_2 \subsetneq \dots$ of regular local rings of dimension 4 with fraction field $K$, each strictly dominating the previous one. By König's lemma the tree is finite if and only if every branch is finite. If every leaf has a repair in blowup form, so does $Y$.
2. The union of an infinite chain $R_1 \subsetneq R_2 \subsetneq \dots$ is a local ring that dominates $A$, and it is dominated by some $\nu_\infty \in \mathcal{V}_s$. It need not be a valuation ring. $\mathrm{LU}^{\rm rel}(\nu_\infty)$ gives an input that is good at the center of $\nu_\infty$. It does not stop the branch, because the descendants come from patching, which is a global operation over $\mathcal{V}_s$. This is Example 12.19.15 again. We know no argument that turns local uniformization at limit valuations into the finiteness of the tree.
3. So a repair of $Y$ in blowup form follows from two things: $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ for every input that occurs, and the finiteness of the tree. Conjecture 12.50.18 was a third condition, and it is now Theorem 12.54.5. The spreading out, the gluing at finitely many points and the relative patching are proved.

### An induction scheme

**Definition 12.50.21 (reductions and their soundness).** Let $\mathcal{I}(k)$ be the class of all inputs over $k$. A *reduction* of an input $\mathbf{Y} = (X, I, s, Y)$ is a finite list $\mathbf{Y}_1, \dots, \mathbf{Y}_m$ of inputs over $k$, its *descendants*, with a proof that repairs of the $\mathbf{Y}_j$ give a repair of $\mathbf{Y}$. It is *bl-sound* if repairs in blowup form of the $\mathbf{Y}_j$ give a repair in blowup form of $\mathbf{Y}$, and *proj-sound* if repairs of the $\mathbf{Y}_j$ give a repair of $\mathbf{Y}$. We use these reductions.

- (R0) *Blowup form modification.* $\mathbf{Y} \mapsto (X, I, s, Y_1)$, for an input $Y_1$ over $Y$ in blowup form. It is bl-sound by (F2), and proj-sound, because a composite of projective morphisms to $X_s$ is projective.
- (R0') *Projective modification.* The same with $Y_1$ any input over $Y$. It is proj-sound. It is bl-sound under $\mathrm{SP}^{\rm w}(Y)$, by Proposition 12.50.11.
- (R1) *Point blowup of the base.* Let $X' = \mathrm{Bl}_s X^\circ$ for an affine open $X^\circ \ni s$, with exceptional divisor $E$, and put $X'_s = X' \times_{X^\circ} X_s$. The join $Y_1 = \mathrm{Bl}_{\mathfrak{m}_s \mathcal{O}_Y} Y$ of $Y$ and $X'_s$ is an input over $Y$ in blowup form. By Corollary 12.32.14, $Y_1 = \mathrm{Bl}_{\mathfrak{b}} X'_s$ for a coherent ideal $\mathfrak{b}$, and we spread $\mathfrak{b}$ out to a coherent ideal on an open neighbourhood $X''$ of $E$ in $X'$ [EGA4, 8.8.2]. If the bad image $F_1 \subseteq E$ of $Y_1 \to X'_s$ is a finite set of closed points, the descendants are $(X'', I \mathcal{O}_{X''} \cdot \mathfrak{b}, t', Y_1 \times_{X''} \operatorname{Spec} \mathcal{O}_{X'', t'})$ for $t' \in F_1$. (H1) holds, because $\mathrm{Bl}_{\mathfrak{b}}$ is an isomorphism where $\mathfrak{b}$ is invertible, and $\mathfrak{b}$ is invertible where $I \mathfrak{b}$ is, by Lemma 12.50.1, part 1. (H2) holds, because the punctured spectrum at $t'$ lies in $X'_s$ off $F_1$. A repair for $I \mathfrak{b}$ makes $I$ invertible, by Lemma 12.50.1, part 1. It is bl-sound, by the gluing of Remark 12.32.23(b) and (F2).
- (R2) *Change of ideal and model at the same point.* $\mathbf{Y} \mapsto (X, I_1, s, Y_1)$ for another input at $s$, provided every repair of the new input has a morphism to $Y$ over $X_s$ that is a repair of $\mathbf{Y}$. It is proj-sound by definition. Example 12.50.26 uses it.
- (R3) *Patching.* $\mathbf{Y} \mapsto \mathcal{D}(Y)$ of Theorem 12.50.19, given $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$. Its use of Conjecture 12.50.18 is now covered by Theorem 12.54.5. It is bl-sound. It is not known to be proj-sound, because the gluing of Remark 12.32.23(b) needs blowup form.

So (R0) has both types, (R0') and (R2) are proj-sound, and (R1) and (R3) are bl-sound.

**Definition 12.50.22 (the axioms).** Let $\mathcal{C} \subseteq \mathcal{I}(k)$ be a class of inputs, let $\tau \in \{\text{proj}, \text{bl}\}$ be a soundness type, let $(\Lambda, <)$ be an ordered set, and let $\bot$ be a new least element. Let $\iota$ assign to each $\mathbf{Y} \in \mathcal{C}$ and each closed point $y$ of $\mathrm{Bad}(Y)$ a value $\iota(\mathbf{Y}, y) \in \Lambda$. Put $\iota(\mathbf{Y}) = \max_y \iota(\mathbf{Y}, y)$ when it exists, and $\iota(\mathbf{Y}) = \bot$ when $\mathbf{Y}$ is good.

- (A1) *Well order.* $\Lambda$ is well ordered.
- (A2) *Finiteness.* For each $\mathbf{Y} \in \mathcal{C}$ the map $y \mapsto \iota(\mathbf{Y}, y)$ takes finitely many values. So $\iota(\mathbf{Y})$ exists.
- (A3) *Locality.* $\iota(\mathbf{Y}, y)$ depends only on the formal germ at $y$: the complete local ring $\hat{\mathcal{O}}_{Y, y}$ with the ideals $I \hat{\mathcal{O}}_{Y, y}$ and $\mathfrak{m}_s \hat{\mathcal{O}}_{Y, y}$, up to isomorphism. In the *weak form*, it depends only on the formal germ at the image of $y$ in a fixed auxiliary model. Then $\iota$ does not change under spreading out, localization and completion (Lemma 12.32.24), so it is well defined on descendants, which are defined only up to the choice of a spreading out.
- (A4) *Base.* There is a down-set $\Lambda_0$ of $\Lambda \cup \{\bot\}$ with $\bot \in \Lambda_0$ such that every $\mathbf{Y} \in \mathcal{C}$ with $\iota(\mathbf{Y}) \in \Lambda_0$ has a repair of type $\tau$ by a proved theorem.
- (A5) *Descent.* Every $\mathbf{Y} \in \mathcal{C}$ with $\iota(\mathbf{Y}) \notin \Lambda_0$ has a $\tau$-sound reduction, built from (R0) to (R3) with all their hypotheses verified, whose descendants lie in $\mathcal{C}$ and satisfy $\iota(\mathbf{Y}_j) < \iota(\mathbf{Y})$ for all $j$.

A repair of type proj is a repair, and a repair of type bl is a repair in blowup form. Only (A3) refers to the points $y$. The quantifier in (A5) is "there is a reduction". Example 12.50.26 shows that this freedom is needed: the reduction that Theorem A would choose does not make the invariant drop. The same freedom makes the axioms easy to satisfy once repairs exist (Proposition 12.56.10).

**Theorem 12.50.23 ($\iota$-induction).** Fix a soundness type $\tau$, and assume (A1), (A2), (A4) and (A5) for $\iota$ on $\mathcal{C}$.

1. Every $\mathbf{Y} \in \mathcal{C}$ has a repair of type $\tau$.
2. If $\mathcal{C} = \mathcal{I}(k)$ and $\tau = \text{proj}$, then $\mathrm{RelPrinc}(k)$ holds. If $\mathcal{C} = \mathcal{I}(k)$ and $\tau = \text{bl}$, then $\mathrm{RelPrinc}^{\rm bl}(k)$ holds.
3. Let $\tau = \text{bl}$, and allow in (A5) also proj-sound reductions $\mathbf{Y} \mapsto (\mathbf{Y}_j)_j$, followed at $\mathbf{Y}$ by the conversion of Proposition 12.50.11. This conversion uses $\mathrm{SP}^{\rm w}$ at one SP-datum over $Y$. Add the inputs $D_t$ of Theorem 12.50.13 for this datum to the descendants, and require (A5) for them as well. Then part 1 holds with $\tau = \text{bl}$.

Lean: none.

Status: proved here.

*Proof.* 1. By (A1) the set $\Lambda \cup \{\bot\}$ is well ordered, and by (A2) $\iota(\mathbf{Y})$ is defined. We use well-founded induction on $\iota(\mathbf{Y})$. If $\iota(\mathbf{Y}) \in \Lambda_0$, (A4) gives a repair of type $\tau$. Otherwise (A5) gives a $\tau$-sound reduction whose descendants have smaller values. By induction they have repairs of type $\tau$, and soundness gives a repair of type $\tau$ of $\mathbf{Y}$.

2. This is part 1.

3. At a node where a proj-sound reduction is used, the descendants have repairs in blowup form by induction. These are repairs, so the reduction gives a repair $M$ of $Y$. The descendants $D_t$ of the conversion have repairs in blowup form by induction, so Theorem 12.50.13 gives $\mathrm{SP}^{\rm w}$ at the SP-datum $(M, \mathrm{Good}(M), K \mathcal{O})$ of the proof of Proposition 12.50.11, and that proof gives a repair in blowup form. $\square$

A run that mixes proj-sound and bl-sound reductions without conversion gives at the root neither a repair nor a repair in blowup form. Part 3 counts the cost of the conversion in the tree.

**Proposition 12.50.24 (where the content of the axioms lies).** Fix $\mathcal{C}$, a soundness type $\tau$, a subclass $\mathcal{C}_0 \subseteq \mathcal{C}$ that contains the good inputs of $\mathcal{C}$ and whose members have repairs of type $\tau$ by a proved theorem, and a *strategy*: a function that assigns to each $\mathbf{Y} \in \mathcal{C} \setminus \mathcal{C}_0$ one $\tau$-sound reduction with finitely many descendants, all in $\mathcal{C}$. The tree $T(\mathbf{Y})$ of $\mathbf{Y}$ has root $\mathbf{Y}$, the children of a node outside $\mathcal{C}_0$ are the descendants of its strategy reduction, and the nodes in $\mathcal{C}_0$ are leaves. Then these are equivalent:

1. there are $\iota$ on $\mathcal{C}$ with (A1) and (A2), and a down-set $\Lambda_0 \ni \bot$, such that $\iota(\mathbf{Y}) \in \Lambda_0$ implies $\mathbf{Y} \in \mathcal{C}_0$, and every descendant $\mathbf{Y}_j$ of the strategy reduction of every $\mathbf{Y} \in \mathcal{C} \setminus \mathcal{C}_0$ satisfies $\iota(\mathbf{Y}_j) < \iota(\mathbf{Y})$;
2. every tree $T(\mathbf{Y})$ is finite.

Lean: none.

Status: proved here.

*Proof.* (1) implies (2). Along a branch of $T(\mathbf{Y})$, every node outside $\mathcal{C}_0$ has a child with a smaller value of $\iota$. Since $\Lambda \cup \{\bot\}$ is well ordered, every branch is finite. The tree has finite branching, so by König's lemma it is finite.

(2) implies (1). Since the strategy is a function of the input, the subtree of $T(\mathbf{Y})$ at a child $\mathbf{Y}_j$ is $T(\mathbf{Y}_j)$. Define $h$ by recursion on the finite tree $T(\mathbf{Y})$: $h(\mathbf{Y}) = 0$ for $\mathbf{Y} \in \mathcal{C}_0$, and $h(\mathbf{Y}) = 1 + \max_j h(\mathbf{Y}_j)$ for $\mathbf{Y} \notin \mathcal{C}_0$, where $\mathbf{Y}_j$ runs over the children and the maximum of the empty set is $0$. So $h(\mathbf{Y}) = 0$ if and only if $\mathbf{Y} \in \mathcal{C}_0$, and $h(\mathbf{Y}_j) < h(\mathbf{Y})$ for every child. (The height of the tree does not work: a node outside $\mathcal{C}_0$ whose reduction has no descendants has a tree of height $0$. See Remark 12.56.8.) Take $\Lambda = \mathbb{N}$, put $\iota(\mathbf{Y}, y) = h(\mathbf{Y})$ for every bad point $y$, and $\Lambda_0 = \{\bot, 0\}$. Then (A1) and (A2) hold, $\Lambda_0$ is a down-set, $\iota(\mathbf{Y}) \in \Lambda_0$ implies that $\mathbf{Y}$ is good or $h(\mathbf{Y}) = 0$, so $\mathbf{Y} \in \mathcal{C}_0$, and $\iota$ drops from each node to its children, a good child having the value $\bot$. $\square$

So without (A3) the existence of $\iota$ only restates the termination of a strategy. With (A3) the same is true, as long as (A5) is existential: the axioms, with (A3) in either form, hold for some $\iota$ if and only if $\mathrm{RelPrinc}^{\rm bl}(K)$ holds (Proposition 12.56.10). Locality alone does not give the axioms content. Content needs a restriction on the choices in (A5): a reduction that the invariant determines, as in the invariants of Hironaka type, or a fixed supply of choices that does not consult repairs. These are the forms $\mathrm{N3c}^{\rm can}(K)$ and $\mathrm{N3c}^{\rm fix}(K, S)$ of Definition 12.56.11.

**Remark 12.50.25 (where node N3c has content).** Node N3c of the proof tree of Target T8, in the form of Theorem 12.54.14, is equivalent to $\mathrm{RelPrinc}^{\rm bl}(K)$ (Theorem 12.56.7), and so are the axioms (A1) to (A5) with an existential (A5) (Proposition 12.56.10). The open forms of node N3c, which are not known to follow from $\mathrm{RelPrinc}^{\rm bl}(K)$, are the canonical form $\mathrm{N3c}^{\rm can}(K)$ and the fixed-supply form $\mathrm{N3c}^{\rm fix}(K, S)$ of Definition 12.56.11. Neither is known when $k$ has characteristic $p > 0$. Theorem 12.50.19 gives one fact to start from: the base rings strictly increase along every branch of the regress. The tests below show what a canonical rule must do: by Example 12.50.26 it must allow preparatory point blowups before the surface step of Theorem A, and by Remark 12.50.28 the invariants of the recursion of Theorem D fail (A4) or (A5).

### Tests of the axioms

**Example 12.50.26 (the repair of item 9 is an instance).** We use the notation of Section 12.39: the chart $X = \mathbb{A}^4$ with coordinates $(x, y, c, e)$, $g = x y + c^2$, $I = (e^3, g^2)$, $S = V(e, g)$, the point $q$, the input $Y = \mathrm{NBl}_{I M} X_s$ of Corollary 12.39.5 with the comparison ideal $M$ of Lemma 12.39.4, and $J = \mathfrak{b}_1 \mathfrak{b}_2 \mathfrak{b}_3$ of Definition 12.39.6. To avoid a clash with Construction 12.50.6 we rename the models of Definition 12.39.6: $N_1 = \mathrm{Bl}_S X_s$ (called $W_0$ there), $N_2 = \mathrm{Bl}_z N_1$ (called $W_1''$) and $N_3 = \mathrm{Bl}_v N_2$ (called $W_1$). The repair is $W = \mathrm{NBl}_J N_3$. Put $\Phi'(N) = \mathrm{NBl}_{J M} N$. Then $\Phi'(N_3) = W$ by Lemma 12.39.1, part 2, because $M \mathcal{O}_W$ is invertible (Corollary 12.39.18).

*The inputs.* Put $\mathbf{Y}_0 = (X, I, q, Y)$ and $\mathbf{Y}_i = (X, J M, q, \Phi'(N_i))$ for $i = 1, 2, 3$. The $\mathbf{Y}_i$ are inputs. Each of $\mathfrak{b}_1, \mathfrak{b}_2, \mathfrak{b}_3$ and $M$ lies in $(e, g)$ and contains a power of $e$ and a power of $g$. So $J M = \mathcal{O}$ off $S$, and $V(J M) = S$ has codimension 2, so $J M$ is not principal at any point of $S$. So the non-invertible locus of $J M$ is $S$. (H1) holds, because $N_i \to X_s$ is an isomorphism off $S$, and $\Phi'$ changes nothing there. (H2) holds, because $z$ and $v$ lie over $q$, so $N_i \cong N_3$ over $X_s^*$, and $\Phi'(N_i) \cong W$ over $X_s^*$, which is regular with $J$ and $M$ invertible.

*The reductions.* $\mathbf{Y}_0 \mapsto \mathbf{Y}_1$ is an (R2) reduction. A repair $R$ of $\mathbf{Y}_1$ makes $J M$ invertible, so it makes $J$, $M$ and $I = \mathfrak{b}_2$ invertible (Lemma 12.50.1, part 1). By Corollary 12.39.5, $R$ factors through $Y$, and the factorization is an isomorphism over $Y^*$, because $\Phi'(N_1) \cong W$ over $X_s^*$ and $W \to Y$ is an isomorphism over $Y^*$ (Proposition 12.39.22). So it is a repair of $\mathbf{Y}_0$. For $i = 1, 2$, $\mathbf{Y}_i \mapsto \mathbf{Y}_{i+1}$ is an (R0') reduction: $N_{i+1} \to N_i$, and $J M$ is invertible on $\Phi'(N_{i+1})$, so $\Phi'(N_{i+1}) \to \Phi'(N_i)$ by Lemma 12.39.1, part 1, and this map is an isomorphism over $X_s^*$.

*The invariant.* Let $D = D_S + D_G + D_z + D_v$ be the divisor of Lemma 12.39.11, with the components that exist on $N_i$. Call a closed point $n$ of $N_i$ over $q$ *skeleton-good* if $N_i$ is regular at $n$ and each of $I$, $M$ and $J$ is, at $n$, either invertible or a monomial times a unit in a part of a regular system of parameters whose members are local equations of components of $D$. Otherwise $n$ is *skeleton-bad*. For a skeleton-bad $n$ put $\iota_9(n) = (\sigma, \mu, \varepsilon) \in \{0, 1\} \times \mathbb{N} \times \{0, 1\}$, ordered lexicographically: $\sigma = 1$ if $N_i$ is singular at $n$, and 0 otherwise; $\mu$ is the multiplicity of $N_i$ at $n$ if $\sigma = 1$, and the largest multiplicity at $n$ of a component of $D$ through $n$ if $\sigma = 0$; $\varepsilon = 0$ if $D$ is a simple normal crossings divisor at $n$, and 1 otherwise. Put $\iota_9(\mathbf{Y}_i) = \max \iota_9(n)$ over the skeleton-bad points $n$ of $N_i$ over $q$, and $\bot$ if there are none. The input $\mathbf{Y}_0$ has no skeleton. We add a top element $\top$ to $\Lambda_9 = \{0, 1\} \times \mathbb{N} \times \{0, 1\}$ and put $\iota_9(\mathbf{Y}_0) = \top$. So (A1) and (A2) hold. This is an invariant of the input together with its skeleton $N_i$, and its values are read at the skeleton-bad points, not at the bad points of $\Phi'(N_i)$. Every bad point of $\Phi'(N_1)$ lies over $z$, and every bad point of $\Phi'(N_2)$ lies over $v$, because $N_3 \to N_i$ is an isomorphism off the preimage of $z$, respectively of $v$, and $\Phi'(N_3) = W$ is good.

*The values.* They follow from Lemmas 12.39.8 to 12.39.11, Proposition 12.39.12 (Table 2) and Proposition 12.39.14.

- On $N_1$ the only skeleton-bad point over $q$ is $z$. The other points of $N_1$ over $q$ lie in $G$ or in the part of $Q$ where $T$ is a unit. On $G$ all the ideals are invertible (Lemma 12.39.8). Where $T$ is a unit, $g = e T$ is $e$ times a unit, and $I \mathcal{O} = (e^2)$, $\mathfrak{b}_1 \mathcal{O} = (e)$, $\mathfrak{b}_3 \mathcal{O} = (e^3)$ and $M \mathcal{O} = (e^5)$, by the list of generators in the proof of Proposition 12.39.12. At $z$, $N_1$ is a quadric cone, so $\iota_9(\mathbf{Y}_1) = (1, 2, 1)$.
- On $N_2$ the only skeleton-bad point over $q$ is $v$. At $v$, $N_2$ is regular, $D_S = V(f)$ with $f = x_1 y_1 + c_1^2$ of order 2, and $D_S$ is singular at $v$. So $\iota_9(\mathbf{Y}_2) = (0, 2, 1)$. The point $v$ is skeleton-bad: $I \mathcal{O} = T^3 f^2 (f, T)$ near $v$, the only admissible parameter is $T$, and $(f, T)$ is not principal.
- On $N_3$ every point over $q$ is skeleton-good. On the Type 2 pieces $V_x$, $V_y$, $V_c \cap D(x_2)$, $V_c \cap D(y_2)$ the components $D_v$, $D_z$, $D_S$ are coordinate hyperplanes, $(f, T) = x_1 (x_1 w, T_2)$ or its analogue, the strict transform $w$ of $f$ is a coordinate, and Table 2 lists monomials. On $V_c \cap D(w)$ the ideals are monomial in the coordinates of $D_z$ and $D_v$. The Type 1 pieces $R_x$, $R_y$, $R_c \cap D(x_1)$, $R_c \cap D(y_1)$ are monomial by Table 2. On $G$, $R_c \cap D(e_1)$, $R_e$ and $V_T$ all five ideals of Table 2 are invertible (Remark 12.39.13). So $\iota_9(\mathbf{Y}_3) = \bot$.

So along the run $\mathbf{Y}_0 \mapsto \mathbf{Y}_1 \mapsto \mathbf{Y}_2 \mapsto \mathbf{Y}_3$ the values are $\top > (1, 2, 1) > (0, 2, 1) > \bot$. The base is $\Lambda_0 = \{\bot\}$. We do not claim that a skeleton without skeleton-bad points gives a good input in general: monomial ideals need not give regular fans. Here $\mathbf{Y}_3$ is good by Corollary 12.39.18, since $\Phi'(N_3) = W$ is regular with $J M$ invertible. So (A4) holds for the class $\{\mathbf{Y}_0, \mathbf{Y}_1, \mathbf{Y}_2, \mathbf{Y}_3\}$, and (A5) holds for the run by $\mathrm{Bl}_z$ and then $\mathrm{Bl}_v$. (A3) holds only in the weak form for $\mathbf{Y}_1, \mathbf{Y}_2, \mathbf{Y}_3$: $\iota_9$ is computed on the skeleton $N_i$, not on $\Phi'(N_i)$. It fails for $\mathbf{Y}_0$.

The reductions of the run are (R2) and (R0'), which are proj-sound. So the run is of type proj, and Theorem 12.50.23 gives a repair, which is Theorem 12.39.7. The blowup form of the repair comes from Theorem 12.44.10 and not from the induction.

*The natural next step fails (A5).* Theorem A, applied with the base $N_2$, starts with Proposition 12.32.5, which blows up the integral surface $V(f, T)$ in the non-invertible locus at its generic point, by the theorem of Lipman. This is $\mathrm{Bl}_{(f, T)} N_2$. It is a change of the base 4-fold, outside the reductions (R0) to (R3). By Proposition 12.39.14, part 1, it produces a point $v'$ of the chart $x_1 y_1 + c_1^2 - T U = 0$ in $\mathbb{A}^5$, the same quadric cone as at $z$. So $\iota_9(v') = (1, 2, 1) > (0, 2, 1)$, and the invariant goes up. The point blowup $\mathrm{Bl}_v$ makes $(f, T)$ monomial (Proposition 12.39.14, part 2) and makes it drop.

Two lessons follow. The quantity that drops is $\mu$, the multiplicity of the non-monomial component, and the center $v$ is the locus of its maximum. This is the shape of Hironaka's invariants. And (A5) must allow a preparatory point blowup before the surface step of Theorem A. Whether such a preparation exists in general is open. It is the analogue of Problem 12.45.13.

**Remark 12.50.27 (the invariant $\Psi_C$).** Let $(H, r, \varphi)$ be a node of the recursion of Theorem D and $C$ a formal curve at it, with $\Psi_C$ as in Definition 12.45.3. Then $\Psi_C$ is a natural number, so it satisfies (A1). By Theorem 12.45.5, $\Psi_{C'} \le \Psi_C - 2$ at every step that follows $C$ when $C$ satisfies (H'), and Corollary 12.45.6 gives what follows from this: no infinite chain of steps follows one formal curve with (H') at every node. This is all we claim. $\Psi_C$ is attached to a curve and not to a point, so it does not satisfy (A2) or (A3) on pairs (node, bad point). Steps that do not follow $C$ are not controlled, so (A5) fails for the other children. $\Psi_C$ gives no information when the lifted curve fails (H') or when a curve of singular points lies in $\operatorname{Supp} G$. Remark 12.45.12 records such curves inside a new exceptional divisor in characteristic 3, with computer evidence only. The recursion is not defined beyond level 1 in general (Remark 12.45.2), so the handbook gives no finite branching for it, and König's lemma cannot be applied. $\Psi_C$ is an invariant along valuations, of the kind that proves local uniformization along a branch, and Example 12.19.15 explains why this is not enough for patching.

**Remark 12.50.28 (the recursion of Theorem D).** The recursion of Theorem D (Section 12.41) principalizes a hypersurface with boundary on a regular germ. In the regress it would sit inside the descendants $D_t$, which are problems of this kind. Every candidate invariant known to us fails an axiom.

1. Invariants read off from faces fail (A4). In Example 12.41.8 the germs $m^p + a^2$ and $H_0 = m^p + a^2 + u^p a + u^{2p} a$ have the same face $m^p + a^2$. All faces of the first are non-degenerate, while $H_0$ has a degenerate compact face, and the recursion descends to it. So the face does not decide whether the recursion stops, and a base $\Lambda_0$ read off from faces is not correct for $H_0$. Problem 12.41.11, part 1, says that an invariant must see the monomials off the face.
2. The largest coefficient $\varphi_{\max}$ fails (A5). Lemma 12.41.7 controls only steps of weight at most 1. In Example 12.45.8, in characteristic 3, $\varphi_{\max}$ goes from 10 to 18 along a step that follows the curve $C$, and the computer run of Remark 12.45.12 goes from 13 to 22.
3. No class defined at level 0 is known to be closed under the recursion (Problem 12.41.11, part 2), so (A4) and (A5) cannot even be posed on a fixed class.

In positive characteristic the classical resolution invariants are not monotone. This is the reason no local invariant is known for this recursion.

**Problem 12.50.29 (what remains of the patching step).** Let $k$ be a field of characteristic $p > 0$.

1. *Termination (node N3c).* Prove $\mathrm{N3c}^{\rm can}(K)$, or $\mathrm{N3c}^{\rm fix}(K, S)$ for a named supply $S$ (Definition 12.56.11), for every function field $K/k$ of transcendence degree 4. An invariant with (A1) to (A5) and an existential (A5) is not enough, since such an invariant exists if and only if $\mathrm{RelPrinc}^{\rm bl}(K)$ holds (Proposition 12.56.10). Example 12.50.26 shows that the reductions must allow preparatory point blowups.
2. *Relative local uniformization.* Prove $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ at the closed points $\nu$ of $\mathcal{V}_s$ for every input $Y$ that occurs in the regress. Section 12.38 proves it for Abhyankar valuations with condition (C), and Section 12.47 treats some cases without (C).
3. *The relative form of Theorem 12.36.14.* Prove Conjecture 12.50.18, along its six steps. Solved by Theorem 12.54.5. What remains of Remark 12.50.10 is the agreement condition AG (Problem 12.54.15).
4. *The per-input blowup form.* Decide whether every input that has a repair has a repair in blowup form (Remark 12.50.15, part 1).

Status: open. Parts 1 and 2 are open in general. Part 3 is solved by Theorem 12.54.5. Part 4 holds under $\mathrm{SP}^{\rm w}(Y)$ by Proposition 12.50.11.

### Exercises

1. Let $R$ be a local domain and $\mathfrak{a}_1, \dots, \mathfrak{a}_n$ nonzero ideals whose product is principal. Show that each $\mathfrak{a}_i$ is principal. Hint: apply Lemma 12.50.1, part 1, to $\mathfrak{a}_1$ and $\mathfrak{a}_2 \cdots \mathfrak{a}_n$, and use induction.
2. Show that Theorem 12.50.5, part 1, holds with $\mathrm{Fund}^{\rm rel}$ assumed only for pairs $(P, Q)$ in which $Q$ is one of finitely many given inputs $M_\nu$. Hint: in the proof, $\mathrm{Fund}^{\rm rel}$ is applied to $(W_j, M_{j+1})$ only.
3. In Construction 12.50.6 assume that $M_1$ is good. Show that $L = \emptyset$ and that (A$^{\rm w}$)$^{\rm rel}$ holds with $\tilde U_2 = \emptyset$, so that $\mathrm{Fund}^{\rm rel}(M_0, M_1)$ holds under $\mathrm{SP}^{\rm w}$. Hint: $\mathrm{Bad}(M_1) = \emptyset$, and the closure condition is empty for $\tilde U_2 = \emptyset$.
4. Show that the descendant base rings of Theorem 12.50.19 are not $A$, by an argument with the ideal $I$ only. Hint: $I$ is principal at a good point and not principal at $s$.
5. Let $\Lambda = \mathbb{N} \times \mathbb{N}$ with the lexicographic order. Show that $\Lambda$ is well ordered, and give a sequence of reductions in which the first coordinate drops and the second goes up without bound, so that the run still terminates. Hint: $(1, n) > (0, m)$ for all $n, m$.
6. In Example 12.50.26 show that $(f, T)$ is not a principal ideal at $v$. Hint: $T$ is a regular parameter, so it is a prime element. If $(f, T) = (h)$, then $h$ divides $T$, so $h$ is a unit or $T$ times a unit. Both cases contradict $f(v) = 0$ and $f \notin (T)$.

### What this section does not prove

- It does not prove $\mathrm{RelPrinc}(k)$ or the patching step of Problem 12.38.30, part 3. It reduces a repair of one input to open statements, listed in Problem 12.50.29. Of these, part 3 is solved by Theorem 12.54.5.
- It does not prove that $\mathrm{SP}^{\rm w}$ and $\mathrm{LU}^{\rm rel}$ give $\mathrm{RelPrinc}(k)$ (Remark 12.50.10). Theorem 12.54.12 reduces this statement to the agreement condition AG.
- It does not prove Conjecture 12.50.18. The six steps are a plan. Theorem 12.54.5 proves it.
- It does not prove that the tree of descendants is finite, and it gives no canonical or fixed-supply strategy with finite trees in dimension 4 (Remark 12.50.25 and Section 12.56).
- It does not prove the per-input form of Remark 12.32.27. Only the global form is settled (Theorem 12.50.14).
- It gives no termination statement for the recursion of Theorem D. Remark 12.50.27 claims only Corollary 12.45.6.
- Nothing in this section is in Lean.

### Status

- Lemma 12.50.1: proved here.
- Lemma 12.50.2: proved here, given Theorem 12.3.2.
- Definition 12.50.3 and Remark 12.50.4: definitions. The equivalence with the projective form in Remark 12.50.4, part 1, is proved here, given Corollary 12.32.14.
- Theorem 12.50.5: proved here, given Lemma 12.50.2.
- Construction 12.50.6 and Definition 12.50.7: constructions and definitions.
- Theorem 12.50.8 and Corollary 12.50.9: proved here, with $\mathrm{SP}^{\rm w}$, $\mathrm{LU}^{\rm rel}_{\rm bl}$ and (A$^{\rm w}$)$^{\rm rel}$ as hypotheses. The hypotheses are open.
- Remark 12.50.10: the statement "$\mathrm{SP}^{\rm w}$ and $\mathrm{LU}^{\rm rel}$ give $\mathrm{RelPrinc}$" is open. Per function field it is equivalent to "$\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ give $\mathrm{AG}(K)$" (Theorem 12.54.12).
- Proposition 12.50.11: proved here, given Theorem 12.35.2.
- Lemma 12.50.12: proved here, given [EGA4, 8.8.2 and 8.10.5].
- Theorem 12.50.13: proved here, given Theorem 12.32.17 and Remark 12.32.23(b).
- Theorem 12.50.14: proved here, given Theorem 12.35.2 and Theorem 12.32.17.
- Remark 12.50.15: the per-input form of Remark 12.32.27 is open.
- Lemma 12.50.16: proved here.
- Theorem 12.50.17: proved here, given Remark 12.32.23(b).
- Conjecture 12.50.18: proved by Theorem 12.54.5, given Theorem 12.35.1.
- Theorem 12.50.19: proved here, given Theorem 12.54.5 and Corollary 12.54.6. A proved reduction in $\mathrm{SP}^{\rm w}$ form, given cited results. It keeps $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ as a hypothesis (node N2) and depends on Theorem 12.35.1.
- Remark 12.50.20: part 1 is proved here; the finiteness of the tree is open.
- Definitions 12.50.21 and 12.50.22: definitions. The soundness of (R0), (R0') and (R2) is proved here; (R1) is proved here, given [EGA4, 8.8.2] and Remark 12.32.23(b); (R3) is proved here, given Theorem 12.54.5.
- Theorem 12.50.23 and Proposition 12.50.24: proved here. The height function in the proof of Proposition 12.50.24 is corrected as in Remark 12.56.8.
- Remark 12.50.25: the equivalences are proved in Section 12.56. The forms $\mathrm{N3c}^{\rm can}(K)$ and $\mathrm{N3c}^{\rm fix}(K, S)$ are open.
- Example 12.50.26: proved here, given Section 12.39 and Theorem 12.44.10.
- Remarks 12.50.27 and 12.50.28: the claims are those of Sections 12.41 and 12.45. A local invariant for the recursion of Theorem D is open.
- Problem 12.50.29: open. Part 3 is solved by Theorem 12.54.5.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) The converse of Theorem 12.50.5 is stated for repairs at all inputs over $Y$ in blowup form; a repair of $Y$ alone gives only the local uniformization half. (2) $\mathrm{SP}^{\rm w}(Y)$ covers SP-data on all inputs over $Y$, so that Proposition 12.50.11 applies. (3) The note said that a descendant can sit at the same point as its parent. This is false: the base rings strictly dominate, since $\mathcal{O}_{M, t} \ne A$ (Theorem 12.50.13). (4) The plan for Conjecture 12.50.18 now has six steps: normalization, bad equals singular, the height count, spreading out before Lemma B, Theorem 12.35.1 unchanged, and the blowup form restored by Proposition 12.50.11 as a counted call of the regress. (5) In Proposition 12.50.24, $\Lambda_0$ is a down-set and descent is asked for every strategy reduction outside $\mathcal{C}_0$; König's lemma is used in (1) implies (2). (6) Theorem 12.50.23 uses one soundness type per run, or a counted conversion at each node. (7) In Example 12.50.26, $\mathbf{Y}_0$ has the value $\top$, the base status is claimed only because $\mathbf{Y}_3$ is good, the step $\mathrm{Bl}_{(f, T)}$ is attributed to Theorem A on the base $N_2$ and placed outside (R0) to (R3), and the Type 1 pieces are checked. (8) For $\Psi_C$ only Corollary 12.45.6 is claimed, with no termination and no König's lemma. (9) Citations: Remark 12.32.19 for what Theorem A does to non-closed points, Corollary 12.32.14 for projective modifications, Theorem 12.35.2 for Raynaud and Gruson, an inline proof of (F1), and Theorem 12.3.2 for quasi-compactness. (10) Theorem 12.50.14 is new in the report: projective $\mathrm{RelPrinc}(k)$ gives $\mathrm{SP}^{\rm w}(k)$ through Theorem C, which settles the global form of Remark 12.32.27. (11) Section 12.56 corrects two points. The height in the proof of Proposition 12.50.24 is now defined by recursion, since the height of the tree is $0$ at a node outside $\mathcal{C}_0$ whose reduction has no descendants (Remark 12.56.8). The text after Proposition 12.50.24 and Remark 12.50.25 said that locality gives the axioms content; it does not (Proposition 12.56.10).

### Notes and references

Theorem 12.50.5 and Theorem 12.50.8 follow the pattern of Theorem 12.19.11 and Theorem 12.7.13 over the closed fibre of an input. The kernel construction of Lemma 12.50.12 and the gluing of Theorems 12.50.13 and 12.50.17 come from Remark 12.32.23(b) and Lemma 12.16.34. The theorem of Raynaud and Gruson enters only through Theorem 12.35.2. The induction scheme of the last part is formal. With an existential (A5) it is equivalent to $\mathrm{RelPrinc}^{\rm bl}(K)$, even with locality. Its content lies in restricted choices: a reduction determined by the invariant, as for the invariants of Hironaka type, or a fixed supply (Section 12.56).

- [Stacks] The Stacks project authors, *The Stacks project*. Used: Tag 080L for composites of admissible blowups (F2), Tag 0805 for flat base change (F3), and Tag 081T through Theorem 12.35.2.
- [RG71] M. Raynaud and L. Gruson, Critères de platitude et de projectivité, Invent. Math. 13 (1971), 1 to 89. Used: through Theorem 12.35.2.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964 to 1967). Used: 8.8.2 and 8.10.5 for spreading out in Lemma 12.50.12 and in (R1).
- [Mat] H. Matsumura, *Commutative ring theory*, Cambridge University Press, 1986. Used: Theorem 20.3 for factorial local rings in Lemma 12.7.9, and Theorem 15.6 for the dimension formula in step 3 of the plan after Conjecture 12.50.18.
- [ZS2] O. Zariski and P. Samuel, *Commutative algebra*, Volume II, Van Nostrand, 1960. Used: Chapter VI, Section 17, Theorem 40, through Theorem 12.3.2.
- [Har] R. Hartshorne, *Algebraic geometry*, Springer, 1977. Used: Chapter II, Proposition 7.14 and Exercise 4.2.
