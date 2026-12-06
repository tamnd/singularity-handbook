---
title: "The codimension 2 lemma"
nodes: [SG000000BY]
sources: [Abh56, CP19, Cut09, Har, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The codimension 2 lemma

In dimension 3 the proofs of patching factor a birational morphism of regular 3-folds over the generic point of a curve, where the local rings have dimension 2. Cutkosky writes that this "fails completely in higher dimensions" [Cut09, Section 3, Step 4]. This section shows that the part of the argument over points of codimension 2 survives in every dimension: if Step 3 of Construction 8.2.3 uses strong principalization, then no point of the fundamental locus over $\mathrm{Reg}\, V_1$ maps to a point of codimension 2 of $V_1$ (Lemma 8.3.2, Corollary 8.3.3). The proof uses only the theorem of Abhyankar on regular local rings of dimension 2 and a base change. It is Volume 9, Lemma 3.24.11, which is stated for $n = 4$, with the dimension removed. As a consequence, every bad chain of the chain criterion starts at a component of the fundamental locus whose image in $V_1$ has codimension $c$ with $3 \le c \le n - 1$ (Corollary 8.3.5). What fails in dimension $n \ge 4$ is a closure argument over points of codimension at least 3, and Section 8.4 shows that the failure is real. We did not run Lean for this section.

### The theorem of Abhyankar

A *quadratic transform* of a regular local ring $S$ of dimension 2 along a valuation $\nu$ that dominates $S$ is the local ring of the blowup of $\operatorname{Spec} S$ at its closed point at the center of $\nu$.

**Theorem 8.3.1 (Abhyankar, cited).** Let $R \subseteq S$ be regular local rings of dimension 2 with the same fraction field, such that $S$ dominates $R$, and let $\nu$ be a valuation of the fraction field that dominates $S$. Then there is a sequence $R = S_0 \subsetneq S_1 \subsetneq \dots \subsetneq S_m = S$ in which $S_{j+1}$ is the quadratic transform of $S_j$ along $\nu$.

Lean: not in Lean.

Status: cited, [Abh56, Theorem 3], in the form of [CP19, Proposition 4.2]. There is no condition on the residue fields or the characteristic. The inclusions are strict, because $\mathfrak{m}_{S_j} S_{j+1}$ is principal and $\mathfrak{m}_{S_j}$ is not.

### The lemma

**Lemma 8.3.2 (the codimension 2 lemma).** Let $U$ be a regular Noetherian scheme, $\mathcal{K} \subseteq \mathcal{O}_U$ a nonzero coherent ideal, and $\alpha \colon Z \to U$ the normalization of $\mathrm{Bl}_{\mathcal{K}} U$, which we assume finite over $\mathrm{Bl}_{\mathcal{K}} U$ (for example, $U$ quasi-excellent). Let $\sigma \colon W = X_r \to \dots \to X_0 = U$ be a composite of blowups along regular closed centers $Y_i \subseteq X_i$, each contained in the locus where $\mathcal{K} \mathcal{O}_{X_i}$ is not invertible, with $\mathcal{K} \mathcal{O}_W$ invertible. Let $\tau \colon W \to Z$ be the induced morphism. Let $\zeta \in Z$ be a point such that $S = \mathcal{O}_{Z, \zeta}$ is regular of dimension 2 and $R = \mathcal{O}_{U, \alpha(\zeta)}$ has dimension 2. Then there is $w \in W$ with $\tau(w) = \zeta$ and $\mathcal{O}_{W, w} = S$ as subrings of the function field, and $\tau^{-1}$ is a morphism on a neighborhood of $\zeta$.

Node: SG000000BY · Lean: not in Lean.

Status: proved here, given Theorem 8.3.1 and cited standard results. For a regular variety $U$ of dimension 4 this is Volume 9, Lemma 3.24.11. The form for every $n$ is planned in tamnd/singularity-lean#1287.

*Proof.* Step 0 (the morphism $\tau$). Each $X_i$ is regular, because the blowup of a regular scheme along a regular center is regular. So $W$ is regular, hence normal. Since $\mathcal{K} \mathcal{O}_W$ is invertible, $\sigma$ factors through $\mathrm{Bl}_{\mathcal{K}} U$ [Har, Chapter II, Proposition 7.14], and then through its normalization $Z$, because $W$ is normal and the map is dominant [Stacks, Tag 035Q].

Step 1 (Abhyankar). The ring $R$ is regular of dimension 2, because $U$ is regular. The ring $S$ dominates $R$, and both have the fraction field of $U$. Fix a valuation $\nu$ of this field that dominates $S$ [Stacks, Tag 00IA]. Theorem 8.3.1 gives a sequence $R = S_0 \subsetneq S_1 \subsetneq \dots \subsetneq S_m = S$ of quadratic transforms along $\nu$.

Step 2 ($\mathcal{K} S_j$ is invertible only for $j = m$). The ideal $\mathcal{K} S = \mathcal{K} \mathcal{O}_{Z, \zeta}$ is invertible. Suppose that $\mathcal{K} S_j$ is invertible. Then $\operatorname{Spec} S_j \to U$ lifts to $\mathrm{Bl}_{\mathcal{K}} U$, and then to $Z$, because $S_j$ is normal. The closed point goes to a point $z$ such that $S_j$ dominates $\mathcal{O}_{Z, z}$. Then $\nu$ dominates $\mathcal{O}_{Z, z}$ and $\mathcal{O}_{Z, \zeta}$. The scheme $Z$ is separated, so $z = \zeta$ [Har, Chapter II, Exercise 4.5]. Hence $S \subseteq S_j \subseteq S$, and $j = m$.

Step 3 (base change). Put $X_i' = X_i \times_U \operatorname{Spec} R$ and $Y_i' = Y_i \times_U \operatorname{Spec} R$. The morphism $\operatorname{Spec} R \to U$ is flat, so blowing up commutes with this base change [Stacks, Tag 0805], and $X_{i+1}' = \mathrm{Bl}_{Y_i'} X_i'$. The local rings of $X_i'$ and $Y_i'$ are local rings of $X_i$ and $Y_i$. So $X_i'$ is regular, $Y_i'$ is regular, and $\mathcal{K}$ is invertible at a point of $X_i'$ if and only if it is invertible at its image in $X_i$. Let $y \in X_i'$ lie over $u \in \operatorname{Spec} R$. The ring $\mathcal{O}_{X_i', y}$ is a localization of a finitely generated $R_u$-algebra with the same fraction field, so $\dim \mathcal{O}_{X_i', y} \le \dim R_u \le 2$ by the dimension inequality [Mat, Theorem 15.5]. Hence $\dim X_i' \le 2$. If $y \in Y_i'$, then $\mathcal{K}$ is not invertible at $y$, so $\mathcal{O}_{X_i', y}$ is neither a field nor a discrete valuation ring, and $\dim \mathcal{O}_{X_i', y} = 2$. Then $y$ lies over the closed point of $\operatorname{Spec} R$, and $\overline{\{y\}}$ has dimension 0, so $y$ is a closed point. So $Y_i'$ is a finite set of closed points with the reduced structure, and $X_{i+1}' \to X_i'$ is the blowup of these points.

Step 4 (follow the center of $\nu$). The morphism $X_i' \to \operatorname{Spec} R$ is proper, so $\nu$ has a center $x_i$ on $X_i'$. We show that $\mathcal{O}_{X_i', x_i} = S_{j(i)}$ with $j(0) = 0$ and $j(i + 1) \in \{j(i), j(i) + 1\}$. If $x_i \notin Y_i'$, the local ring at the center does not change. If $x_i \in Y_i'$, then $\mathcal{K} S_{j(i)}$ is not invertible, so $j(i) < m$ by Step 2. The point $x_i$ is closed, the blowup near $x_i$ is the blowup of $\operatorname{Spec} S_{j(i)}$ at its closed point, and the center of $\nu$ on it has local ring $S_{j(i) + 1}$ by definition. At the end $\mathcal{K} \mathcal{O}_{X_r', x_r}$ is invertible, so $j(r) = m$ by Step 2. Let $w$ be the image of $x_r$ in $W$. Then $\mathcal{O}_{W, w} = S$, and $\tau(w)$ is the center of $\nu$ on $Z$, which is $\zeta$.

Step 5 ($\tau^{-1}$ near $\zeta$). Choose affine open sets $\operatorname{Spec} B \ni w$ and $\operatorname{Spec} C \ni \zeta$ with $\tau(\operatorname{Spec} B) \subseteq \operatorname{Spec} C$, so $C \subseteq B$ in the function field. Write $B = C[b_1, \dots, b_t]$, which is possible because $\tau$ is of finite type. Each $b_l$ lies in $S = C_{\mathfrak{p}}$, where $\mathfrak{p}$ is the prime of $\zeta$, so there is $s \in C \setminus \mathfrak{p}$ with $B \subseteq C_s$. Then $B_s = C_s$, and $\tau$ maps $\operatorname{Spec} B_s$ isomorphically onto the neighborhood $\operatorname{Spec} C_s$ of $\zeta$. $\square$

The proof uses the strong condition on the centers only after the base change to $\operatorname{Spec} \mathcal{O}_{U, x}$ for points $x$ of codimension 2. Section 8.5 records this as Proposition 8.5.4.

### Application to the construction

Apply Lemma 8.3.2 to Construction 8.2.3 with $U = U_1$, the ideal $\mathcal{K}|_{U_1}$, $Z = A$ and a strong principalization in Step 3. The scheme $A = \mathrm{Bl}_{\mathcal{K}|_{U_1}} U_1$ is open in the normal variety $V_2$, so it is its own normalization. Write $\mathcal{K}|_{U_1} = \mathcal{O}(-D) \mathcal{K}'$ and put $Z_\alpha = V(\mathcal{K}')$. By Volume 9, Proposition 12.23.3, $Z_\alpha$ is the set of the points of $U_1$ over which $\alpha$ is not an isomorphism, and it has codimension at least 2 in $U_1$.

**Corollary 8.3.3 (no fundamental points over codimension 2).** In Construction 8.2.3 with a strong principalization in Step 3, let $\eta \in \Phi \cap A \cap U_2$ and $x = \alpha(\eta)$. Then $\dim \mathcal{O}_{V_1, x} \ge 3$.

Lean: not in Lean.

Status: proved here.

*Proof.* The local rings of $U_1$ are factorial, so $\mathcal{K}$ is invertible exactly on $U_1 \setminus Z_\alpha$. The centers of a strong principalization lie over the locus where $\mathcal{K}$ is not invertible, so $W_1 \to U_1$ is an isomorphism over $U_1 \setminus Z_\alpha$, and so is $\alpha$. So $\tau$ is an isomorphism over $\alpha^{-1}(U_1 \setminus Z_\alpha)$, and $\gamma^{-1}$ is a morphism there. So $x \in Z_\alpha$, and $\dim \mathcal{O}_{V_1, x} \ge 2$. Suppose that $\dim \mathcal{O}_{V_1, x} = 2$. Then $R = \mathcal{O}_{V_1, x}$ is regular of dimension 2. The ring $S = \mathcal{O}_{V_2, \eta}$ is regular, because $\eta \in U_2$. By the dimension inequality [Mat, Theorem 15.5], $\dim S \le \dim R = 2$, and $\dim S \ge 2$ by (P4), because $\eta \in \Phi$. So Lemma 8.3.2 applies at $\zeta = \eta$, and $\gamma^{-1} = \tau^{-1}$ is a morphism near $\eta$. So $\eta \notin \Phi$, a contradiction. $\square$

**Example 8.3.4 (why the strong form is needed).** Weak principalization, and even $\mathrm{Princ}^{\mathrm{bl}}$, allows a blowup at a point where $\mathcal{K}$ is already invertible, if the point lies over $V(\mathcal{K}')$. Let $U$ be a regular surface, $\mathcal{K}$ the ideal of a closed point $x$, $Z = \mathrm{Bl}_x U$, and $W_1'$ the blowup of $Z$ at a closed point $w$ of the exceptional curve. Here $\mathcal{K}' = \mathcal{K}$. Then $W_1' \to U$ is a weak principalization of $\mathcal{K}$, and its centers are regular and map into $V(\mathcal{K}') = \{x\}$. The ring $\mathcal{O}_{Z, w}$ is regular of dimension 2, but no point of $W_1'$ has this local ring. So $\tau^{-1}$ is not defined at $w$, and $w$ lies in the fundamental locus of $Z \dashrightarrow W_1'$. So Lemma 8.3.2 is a property of strong principalizations. Volume 9, Theorem 12.7.29, gives only $\mathrm{Princ}^{\mathrm{bl}}$ in dimension 4 (its gap G4 in Volume 9, Remark 12.7.30), so it does not feed Lemma 8.3.2.

### Bad chains start in codimension 3 to $n - 1$

**Corollary 8.3.5 (bad chains in dimension $n$).** In Construction 8.2.3 with a strong principalization in Step 3, let $\Gamma_{i_0}, \dots, \Gamma_{i_s}$ be a bad chain of components of $\Phi$, and let $\eta_0$ be the generic point of $\Gamma_{i_0}$. Then $\eta_0 \in A \cap U_2$, and $Y_0 = \overline{\{\alpha(\eta_0)\}} \subseteq V_1$ has codimension $c$ with $3 \le c \le n - 1$, meets $U_1$, and meets $\alpha(L) \subseteq \mathrm{Sing}\, V_1$. Consequently:

1. $(\mathrm{A}^{\mathrm{w}})$ holds if no component of $\Phi$ whose generic point lies in $A \cap U_2$ and maps to a point of codimension $c \in [3, n - 1]$ of $V_1$ meets $L$; call this condition $(\mathrm{C}_n)$;
2. $(\mathrm{C}_n)$ is equivalent to Claim A of Volume 9, Remark 12.7.14: each component of $\Phi$ that meets $L$ lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$.

Lean: not in Lean. The chain criterion that it uses is `Singularity.weakPatching_iff_not_hasBadChain`.

Status: proved here.

*Proof.* The set $\Gamma_{i_0}$ meets $L \subseteq U_2$, so $\eta_0 \in U_2$, because an open set that contains a specialization of a point contains the point. The set $\Gamma_{i_0}$ meets $A$, at the link point if $s \ge 1$ or at a point of $B \subseteq A$ if $s = 0$, so $\eta_0 \in A$ in the same way. So $\eta_0 \in \Phi \cap A \cap U_2$, and $c \ge 3$ by Corollary 8.3.3. Since $\alpha(\eta_0) \in U_1$, $Y_0$ meets $U_1$. The set $\alpha(\Gamma_{i_0}) \subseteq Y_0$ meets $\alpha(L) \subseteq \mathrm{Sing}\, V_1$ (P2). So $Y_0$ meets both $U_1$ and $\mathrm{Sing}\, V_1$, so it is not a point, and $c \le n - 1$. Part 1 follows from Theorem 8.2.5, since no bad chain can start. For part 2, let $\Gamma$ be a component of $\Phi$ that meets $L$. Its generic point lies in $U_2$. If the generic point is not in $A$, then $\Gamma$ lies in the closed set $V_2 \setminus A = \alpha^{-1}(\mathrm{Sing}\, V_1)$. If it is in $A$, then $c \in [3, n - 1]$ as above. So $(\mathrm{C}_n)$ says that every component that meets $L$ lies in $\alpha^{-1}(\mathrm{Sing}\, V_1)$. $\square$

**Remark 8.3.6 (the strata of the fundamental locus).** For a component of $\Phi \cap A \cap U_2$ with generic point $\eta$, the right index is the codimension $c = \dim \mathcal{O}_{V_1, \alpha(\eta)}$ of its image in $V_1$, and not the dimension of the component. Always $2 \le c \le n$.

- $c = 2$: no component of $\Phi$, by Corollary 8.3.3. The input is the theorem of Abhyankar in dimension 2 together with strong principalization in dimension $n$.
- $c = n$: components over closed points of $U_1$. They can lie in bad chains only as links or ends, never as starts, because their image does not meet $\mathrm{Sing}\, V_1$.
- $3 \le c \le n - 1$: open. Local principalization at the generic point of $Y_0$ does not help. The local statement that would make $\gamma^{-1}$ defined at $\eta$ is a factorization statement for regular local rings $R \subseteq S$ of dimension $c$, and it is false for $c = 3$ (Theorem 8.4.5). So what is needed is a global closure statement.
- For $n = 3$ the open range is empty. For $n = 4$ it is $c = 3$, the curves of $V_1$.

This corrects a description in an earlier plan for G8, which indexed the strata by their dimension and asked for principalization in local dimension $n - d$ on strata of dimension $d$.

### Exercises

1. In Step 3 of the proof of Lemma 8.3.2, show that a regular closed subscheme of a regular scheme of dimension 2 is empty, a disjoint union of closed points, or contains a component of codimension at most 1, and that the blowup along a regular center of codimension 1 is an isomorphism. Deduce again that only points are blown up over the locus where $\mathcal{K}$ is not invertible.
2. Let $R = k[x, y]_{(x, y)}$ and $S = R[y/x]_{(x, y/x)}$. Take $\mathcal{K} = (x, y)$ and $\mathcal{K}' = (x, y^2)$. For each ideal, describe the strong principalization and check Lemma 8.3.2 at the point of $Z$ with local ring $S$.
3. Prove Step 5 of Lemma 8.3.2 in the form: a morphism of finite type between integral schemes that induces an isomorphism of local rings at $w \mapsto \zeta$ is an isomorphism near $w$.
4. Show that Corollary 8.3.3 fails if $\eta \notin U_2$. (Hint: the dimension inequality bounds $\dim S$, and Lemma 8.3.2 asks for $S$ regular.)
5. For $n = 3$, use Corollary 8.3.5 to show that every run of Construction 8.2.3 with a strong Step 3 satisfies $(\mathrm{A}^{\mathrm{w}})$.
6. Give a bad chain of length $s = 0$ in words: what does it mean for one component of $\Phi$ to meet both $L$ and $B$?

### What this section does not prove

- It does not control the components of $\Phi$ with $3 \le c \le n - 1$. For $n = 4$ Section 8.4 shows that they can start bad chains.
- It does not prove that a weak principalization can be made strong in codimension 2 (Problem 8.5.5).

### Status

- Theorem 8.3.1 is cited, [Abh56, Theorem 3] = [CP19, Proposition 4.2].
- Lemma 8.3.2 is proved here, given Theorem 8.3.1 and cited standard results. For $n = 4$ it is Volume 9, Lemma 3.24.11.
- Corollaries 8.3.3 and 8.3.5 are proved here.
- Example 8.3.4 is proved here. Remark 8.3.6 is proved here, given Theorem 8.4.5 for its third item.
- None of these results is in Lean. Lemma 8.3.2 and Corollary 8.3.5 are planned in tamnd/singularity-lean#1287.

### Notes and references

- [Abh56] S. Abhyankar, On the valuations centered in a domain, Amer. J. Math. 78 (1956), 321-348. Used: Theorem 3, in Theorem 8.3.1.
- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Used: Proposition 4.2, in Theorem 8.3.1.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127, arXiv:math/0606530. Used: the quotation from Section 3, Step 4.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, Proposition 7.14 and Exercise 4.5.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 15.5, the dimension inequality.
- [Stacks] The Stacks project. Used: Tag 00IA, Tag 035Q (normalization and dominant morphisms from normal schemes), Tag 0805 (blowing up commutes with flat base change). The tags were not checked for this edition [U].
- The other inputs are Volume 9, Lemma 3.24.11, Proposition 12.23.3, Remark 12.7.14 and Theorem 12.7.29.
