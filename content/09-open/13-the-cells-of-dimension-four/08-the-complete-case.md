---
title: "The complete case"
nodes: []
sources: [KK09, KK05, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The complete case

Let $\nu$ be in a cell $(r, s)$ with $s \ge 1$. Then $\nu$ is not an Abhyankar valuation, and Section 13.7 does not apply. But $F$ can still lie in the completion of a subfield on which $\nu$ is an Abhyankar valuation. Knaf and Kuhlmann proved local uniformization in this case [KK09, Theorem 1.5]. Section 2.7 calls it the *complete case* (Theorem 2.7.7). This section states the theorem of [KK09] in its exact form, and it proves Proposition 2.7.9 in full: the complete case forces $\Gamma \cong \mathbb{Z}^r$, and for $r = 1$ the group $\Gamma \cong \mathbb{Z}$ gives the complete case. Then it gives the complete parts of the cells $(2, 2)$ and $(1, 3)$ of the table of Section 13.1.

### Setting

In this section $k$ is a field, $F/k$ is a function field of transcendence degree $n$, and $\nu$ is a valuation of $F/k$ of rank one with $d = 0$, so $\nu$ is in the cell $(r, n - r)$ for its rational rank $r$ (Lemma 13.1.5). We fix an embedding of $\Gamma = \nu(F^\times)$ in $(\mathbb{R}, +)$. A subfield $E \subseteq F$ is *dense* in $F$ if for each $z \in F$ and each $\gamma \in \Gamma$ there is $c \in E$ with $\nu(z - c) > \gamma$ (Definition 3.45.4). Since $\nu$ has rank one, this holds if and only if $F$ lies in the completion of $(E, \nu)$. A *subfunction field* of $F/k$ is a field $F_0$ with $k \subseteq F_0 \subseteq F$ that is finitely generated over $k$.

### The theorem of Knaf and Kuhlmann

**Definition 13.8.1 (the complete case).** The valued field $(F, \nu)$ is in the *complete case* if there is a subfunction field $F_0$ of $F/k$ such that $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$ and $F_0$ is dense in $F$.

Status: a definition. It is the hypothesis of Theorem 2.7.7.

Lean: `Singularity.IsCompleteCase` in the module `T6Statements`, a definition. It asks for an intermediate field $F_0$ of $F/k$ that is dense in $F$, with $\operatorname{trdeg}_k F_0$ equal to the rational rank of $\nu$ plus the transcendence degree of $\kappa_\nu$ over $k$. This is Definition 13.8.1. A dense subfield has the value group and the residue field of $F$ (Lemma 3.45.5, part 2), so the equation is the Abhyankar equation for $\nu|_{F_0}$. A subfield of the finitely generated field $F$ that contains $k$ is finitely generated over $k$, so $F_0$ is a subfunction field. The theorem `Singularity.isCompleteCase_of_isAbhyankarValuation` (proved) is the case $F_0 = F$.

[KK09] states the theorem in the language of places. A valued function field $(F|K, P)$ is a function field $F|K$ with a place $P$ of $F$. The place $P|_{F_0}$ is an *Abhyankar place* of $F_0|K$ if equality holds in the Abhyankar inequality for $F_0|K$. A place $P$ of $F|K$ is *strongly smoothly $K$-uniformizable* if for each finite set $Z \subseteq \mathcal{O}_P$ there is a $K$-model $X$ of $F|K$ that is smooth over $K$ at the center $x$ of $P$, with $Z \subseteq \mathcal{O}_{X, x}$ (Section 3.45).

**Theorem 13.8.2 (Knaf and Kuhlmann [KK09, Theorem 1.5]).** Let $(F|K, P)$ be a valued function field such that $(F, P)$ lies in the completion of a subfunction field $(F_0, P|_{F_0})$, where $P|_{F_0}$ is an Abhyankar place of $F_0|K$, $vF_0/vK$ is torsion free and $F_0P|KP$ is separable. If $P|_K$ is the identity of $K$, then $P$ is strongly smoothly $K$-uniformizable.

Status: a theorem of the literature. It is Theorem 2.7.7 and Theorem 3.23.2. Its proof is not in the handbook. Section 3.45 explains its structure and proves a form of it under the property M (Theorem 3.45.12).

Lean: `Singularity.LocalUniformizationCompleteCase` in the module `T6Statements`, the statement over an algebraically closed field. It is a cited statement, a definition of type `Prop` and not an axiom, and it is not proved in Lean. It is the field `complete` of the structure `Singularity.T6CellTableFour` (Remark 13.1.8).

A smooth center is regular. So strongly smoothly $k$-uniformizable implies local uniformization in the affine form of Section 13.4. We give the argument. Let $Z \subseteq \mathcal{O}_\nu$ be finite, and let $X$ and $x$ be as in the definition, with $Z \subseteq \mathcal{O}_{X, x}$. Choose an affine open set $\operatorname{Spec} A \subseteq X$ that contains $x$, and let $Q \subseteq A$ be the prime ideal of $x$. Then $A$ is a finitely generated $k$-algebra, and $A_Q = \mathcal{O}_{X, x}$. Each $z \in Z$ is a quotient $a_z/b_z$ with $a_z \in A$ and $b_z \in A \setminus Q$. Let $b$ be the product of the $b_z$, and let $A' = A[1/b]$. Then $A'$ is a finitely generated $k$-algebra with $Z \subseteq A'$. The ideal $Q' = QA'$ is prime, and $A'_{Q'} = A_Q$. The center $x$ of $\nu$ gives $\mathcal{O}_{X, x} \subseteq \mathcal{O}_\nu$ with $\mathfrak{m}_\nu \cap \mathcal{O}_{X, x} = \mathfrak{m}_{X, x}$, so $\mathfrak{m}_\nu \cap A' = Q'$. The ring $A'_{Q'} = \mathcal{O}_{X, x}$ is smooth over $k$, so it is regular.

### The complete case and the distance

For a subfield $K_0 \subseteq F$ and $y \in F$, the *distance* of $y$ to $K_0$ is $\Lambda(y) = \sup\{\nu(y - a) : a \in K_0\} \in \mathbb{R} \cup \{\infty\}$. So $K_0$ is dense in $F$ if and only if $\Lambda(y) = \infty$ for each $y \in F$.

**Proposition 13.8.3 (the complete case and the distance; Proposition 2.7.9).** Let $\nu$ be as in the Setting, of rational rank $r$.

1. If $(F, \nu)$ is in the complete case with the field $F_0$, then $\nu(F_0^\times) = \Gamma$, the residue field of $F_0$ is $\kappa_\nu$, $\operatorname{trdeg}_k F_0 = r$, and $\Gamma \cong \mathbb{Z}^r$.
2. Assume that $\Gamma \cong \mathbb{Z}^r$ and $\kappa_\nu = k$. Let $x_1, \dots, x_r \in F$ have values that are a basis of $\Gamma$, and let $K_0 = k(x)$. Then $\nu|_{K_0}$ is a monomial valuation and an Abhyankar valuation of $K_0/k$, and $F/K_0$ is immediate. For each $y \in F \setminus K_0$ the set $\{\nu(y - a) : a \in K_0\}$ has no largest element. If $\Lambda(y) = \infty$ for each $y \in F$, then $(F, \nu)$ is in the complete case, with $F_0 = K_0$. If $(F, \nu)$ is not in the complete case, then some $y \in F$ has $\Lambda(y) < \infty$.
3. Assume that $r = 1$, $\Gamma \cong \mathbb{Z}$ and $\kappa_\nu = k$. Let $t \in F$ with $\nu(t)$ the positive generator of $\Gamma$. Then $k(t)$ is dense in $F$. So $(F, \nu)$ is in the complete case, with $F_0 = k(t)$.

Status: a result of this project. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new. Parts 1 and 3 are proved in Lean (tamnd/singularity-lean#716, box B8): in part 1 the claim $\Gamma \cong \mathbb{Z}^r$, and part 3 over an algebraically closed field. Part 2 is not in Lean.

Lean: in `Singularity/Valuation/T6CompleteCase.lean`. Part 1: `Singularity.IsCompleteCase.finite_free` ($\Gamma$ is finitely generated and free) and `Singularity.IsCompleteCase.exists_valueGroup_linearEquiv` ($\Gamma \cong \mathbb{Z}^r$, with $r$ the rational rank). These two theorems hold over each field $k$, and they do not ask for rank one. The steps $\nu(F_0^\times) = \Gamma$ and the bound for the residue field are `Singularity.T6CompleteCase.valueGroupComap_surjective_of_dense` and `Singularity.T6CompleteCase.residueTrdeg_le_comap`. Part 3, for $k$ algebraically closed: `Singularity.T6CompleteCase.exists_denseSubfield_adjoin` ($k(t)$ is dense in $F$) and `Singularity.T6CompleteCase.isCompleteCase_of_rationalRank_eq_one_of_finite` (the complete case with $F_0 = k(t)$). The Lean hypothesis on the value group is "finitely generated of rational rank 1", which is $\Gamma \cong \mathbb{Z}$. `Singularity.T6CompleteCase.isCompleteCase_iff_finite_of_rationalRank_eq_one` joins parts 1 and 3: for $r = 1$ and $k$ algebraically closed, $(F, \nu)$ is in the complete case if and only if $\Gamma$ is finitely generated. Part 2 is not in Lean.

*Proof.* 1. The field $F_0$ is dense in $F$. By Lemma 3.45.5, part 2, $F/F_0$ is immediate: $\nu(F_0^\times) = \Gamma$, and the residue field of $F_0$ is $\kappa_\nu$. We recall the argument. Let $a \in F^\times$, and choose $b \in F_0$ with $\nu(a - b) > \nu(a)$. Then $\nu(b) = \nu(a)$. If $\nu(a) = 0$, choose $b \in F_0$ with $\nu(a - b) > 0$. Then $a$ and $b$ have the same residue. So the rational rank of $\nu(F_0^\times)$ is $r$, and $\operatorname{trdeg}_k$ of the residue field of $F_0$ is $d = 0$. The valuation $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$, so $\operatorname{trdeg}_k F_0 = r + 0 = r$. By Volume 3, Corollary 2.2.4, applied to $F_0$, $\Gamma = \nu(F_0^\times) \cong \mathbb{Z}^r$.

2. By the proof of Lemma 13.7.2, parts 1 and 2, which uses only that the values of the $x_i$ are a basis of $\Gamma$, the $x_i$ are algebraically independent over $k$, $\nu|_{K_0}$ is the monomial valuation with the weights $\nu(x_i)$, its value group is $\Gamma$, and its residue field is $k$. So $\operatorname{trdeg}_k K_0 = r$, and $\nu|_{K_0}$ is an Abhyankar valuation. The value group of $F$ is $\Gamma$ and its residue field is $\kappa_\nu = k$, so $F/K_0$ is immediate.

Let $y \in F \setminus K_0$, and let $a \in K_0$. Then $y \ne a$, and $\gamma = \nu(y - a)$ lies in $\Gamma = \nu(K_0^\times)$. Choose $b \in K_0$ with $\nu(b) = \gamma$. The element $(y - a)/b$ has the value 0, and its residue is some $c \in k^\times$. So $\nu((y - a)/b - c) > 0$, and $\nu(y - (a + cb)) > \gamma$ with $a + cb \in K_0$. So the set $\{\nu(y - a) : a \in K_0\}$ has no largest element.

If $\Lambda(y) = \infty$ for each $y \in F$, then $K_0$ is dense in $F$. The field $K_0$ is finitely generated over $k$, and $\nu|_{K_0}$ is an Abhyankar valuation. So $(F, \nu)$ is in the complete case with $F_0 = K_0$. The last claim of part 2 is the contrapositive.

3. The group $\Gamma$ is infinite cyclic, so it has a positive generator $\nu(t)$, and $\Gamma = \mathbb{Z}\nu(t)$. Apply part 2 with $r = 1$ and $x_1 = t$, so $K_0 = k(t)$. Let $y \in F$. If $y \in K_0$, then $\Lambda(y) = \infty$. If $y \notin K_0$, then the set $S = \{\nu(y - a) : a \in K_0\}$ is a nonempty subset of $\mathbb{Z}\nu(t)$ with no largest element, by part 2. A nonempty set of multiples of $\nu(t)$ that is bounded above has a largest element. So $S$ is not bounded above, and $\Lambda(y) = \infty$. So $\Lambda(y) = \infty$ for each $y \in F$, and part 2 gives the complete case with $F_0 = k(t)$. $\square$

The proof of part 3 also gives the approximations explicitly. Normalize $\nu(t) = 1$. Let $\phi \in F^\times$ with $\nu(\phi) = m$. The residue $c$ of $\phi t^{-m}$ lies in $k^\times$, and $\nu(\phi - ct^m) > m$, so $\nu(\phi - ct^m) \ge m + 1$. Repeat with $\phi - ct^m$ in place of $\phi$. This gives Laurent polynomials $P_j \in k[t, t^{-1}]$ with $\nu(\phi - P_j) \ge m + j$, or $\phi = P_j$ for some $j$. This is the proof of Proposition 3.35.3 and Section 2.7, Exercise 4.

Part 2 splits the valuations with $\Gamma \cong \mathbb{Z}^r$ and $\kappa_\nu = k$ into two classes: the complete case, and the case of an element at a finite distance. For $\Gamma$ not finitely generated, the complete case does not occur, by part 1. For $r = 1$ the second class of part 2 is empty, by part 3.

**Proposition 13.8.4 (the complete case with a monomial subfield).** Let $k$ be algebraically closed, and let $\nu$ be as in the Setting, of rational rank $r$. The following are equivalent:

1. $(F, \nu)$ is in the complete case;
2. there are $x_1, \dots, x_r \in F$ with values that are linearly independent over $\mathbb{Q}$ such that $k(x)$ is dense in $F$.

In 2 the values of the $x_i$ are then a basis of $\Gamma$.

Status: a result of this project, from Proposition 13.7.4. The proof is new, and it is not yet in a journal.

Lean: this statement is not in Lean. The definition `Singularity.IsCompleteCase` uses the form of Definition 13.8.1, with an intermediate field $F_0$ in place of the elements $x_1, \dots, x_r$.

*Proof.* Assume 2. By the proof of Lemma 13.7.2, parts 1 and 2, the $x_i$ are algebraically independent, the value group of $k(x)$ is $\bigoplus_i \mathbb{Z}\nu(x_i)$, and its residue field is $k$. So $\nu|_{k(x)}$ is an Abhyankar valuation of $k(x)/k$, and 1 holds with $F_0 = k(x)$. By Lemma 3.45.5, part 2, $\Gamma = \nu(k(x)^\times) = \bigoplus_i \mathbb{Z}\nu(x_i)$, so the values are a basis of $\Gamma$.

Assume 1, with the field $F_0$. By Proposition 13.8.3, part 1, $\nu(F_0^\times) = \Gamma$, the residue field of $F_0$ is $\kappa_\nu$, and $\operatorname{trdeg}_k F_0 = r$. Since $k$ is algebraically closed and $d = 0$, $\kappa_\nu = k$ (Remark 13.1.6). The group $\Gamma$ is archimedean, so $\nu|_{F_0}$ has rank one. So $\nu|_{F_0}$ is in the cell $(r, 0)$ of $F_0/k$. Choose $x_1, \dots, x_r \in F_0$ with values that are a basis of $\Gamma$. By Proposition 13.7.4, part 3, applied to $F_0$, the field $k(x)$ is dense in $F_0$. Let $z \in F$ and $\gamma \in \Gamma$. Choose $c_0 \in F_0$ with $\nu(z - c_0) > \gamma$, and $c \in k(x)$ with $\nu(c_0 - c) > \gamma$. Then $\nu(z - c) > \gamma$. So $k(x)$ is dense in $F$, and 2 holds. $\square$

### Local uniformization in the complete case

**Theorem 13.8.5 (the complete case over a perfect field).** Let $k$ be a perfect field, and let $\nu$ be as in the Setting. If $(F, \nu)$ is in the complete case, then $\nu$ has local uniformization.

Status: a theorem of the literature [KK09, Theorem 1.5]. It is Theorem 2.7.7 and Theorem 3.23.2.

Lean: `Singularity.LocalUniformizationCompleteCase`, the statement for an algebraically closed field. It is a cited statement of type `Prop`, and it is not proved in Lean. Over a perfect field that is not algebraically closed, the statement is not in Lean.

*Proof.* Let $F_0$ be as in Definition 13.8.1. We check the hypotheses of Theorem 13.8.2 with $K = k$ and $P$ the place of $\nu$. The place $P|_{F_0}$ is an Abhyankar place of $F_0|k$. The valuation is trivial on $k$, so $vk = 0$, and the residue map is the identity on $k$. So $P|_k$ is the identity of $k$. The group $vF_0/vk = \nu(F_0^\times)$ is free by Volume 3, Corollary 2.2.4, so it is torsion free. The residue field $F_0P$ is $\kappa_\nu$ by Proposition 13.8.3, part 1. It is finitely generated over $k$ (Volume 3, Corollary 2.2.4) and algebraic, so it is finite over $k$. Since $k$ is perfect, $F_0P|k$ is separable. By Theorem 13.8.2, $P$ is strongly smoothly $k$-uniformizable. A smooth center is regular, so $\nu$ has local uniformization. $\square$

For $s = 0$ the complete case always holds, with $F_0 = F$, and Theorem 13.8.5 is Corollary 13.7.7. For $s = 1$ and $\Gamma \cong \mathbb{Z}^r$, Proposition 3.55.3 proves the complete case over an algebraically closed field with the tools of the handbook. Section 13.9 uses Theorem 4.1.1 for the whole finitely generated part of the cell $(3, 1)$.

### The complete parts of the cells (2, 2) and (1, 3)

**Corollary 13.8.6 (the complete parts of the cells $(2, 2)$ and $(1, 3)$).** Let $k$ be an algebraically closed field, let $F/k$ be a function field of transcendence degree 4, and let $\nu$ be a valuation of $F/k$.

1. If $\nu$ is in the cell $(1, 3)$ and $\Gamma \cong \mathbb{Z}$, then $(F, \nu)$ is in the complete case, and $\nu$ has local uniformization.
2. If $\nu$ is in the cell $(2, 2)$, $\Gamma \cong \mathbb{Z}^2$ and $(F, \nu)$ is in the complete case, then $\nu$ has local uniformization.
3. If $\nu$ is in the cell $(2, 2)$ or $(1, 3)$ and $\Gamma$ is not finitely generated, then $(F, \nu)$ is not in the complete case.

Status: a consequence of Proposition 13.8.3 and [KK09, Theorem 1.5]. This is case 4 of the proof of Theorem 13.1.7. Parts 1 and 2 are proved in Lean with the cited theorem [KK09, Theorem 1.5] as a hypothesis, and part 3 is proved in Lean with no hypothesis (tamnd/singularity-lean#716, box A5).

Lean: the cited theorem is `Singularity.LocalUniformizationCompleteCase` in the module `T6Statements`, a statement of type `Prop` that is not proved in Lean. In `Singularity/Valuation/T6CompleteCase.lean`, with this cited statement as a hypothesis: `Singularity.T6CompleteCase.hasLocalUniformization_of_rationalRank_eq_one_of_finite` (part 1), `Singularity.T6CompleteCase.localUniformizationCompleteCell_one_three` (the complete part of the cell $(1, 3)$) and `Singularity.T6CompleteCase.localUniformizationCompleteCell_two_two` (part 2). The complete part of a cell is the statement `Singularity.T6CompleteCase.LocalUniformizationCompleteCell`. The complete case of part 1 is `Singularity.T6CompleteCase.isCompleteCase_of_rationalRank_eq_one_of_finite`. Part 3 is `Singularity.T6CompleteCase.not_isCompleteCase_of_not_finite`, with no hypothesis. The theorem `Singularity.localUniformizationCellAlgClosed_of_completeCase` (proved) gives a cell from the complete case and the kernel K3.

*Proof.* By Remark 13.1.6, $\kappa_\nu = k$. 1. By Proposition 13.8.3, part 3, $(F, \nu)$ is in the complete case, and Theorem 13.8.5 gives local uniformization, since $k$ is perfect. 2. This is Theorem 13.8.5. 3. This is Proposition 13.8.3, part 1. $\square$

**Remark 13.8.7 (what the complete case leaves open).** In the cell $(1, 3)$ the complete case is the case $\Gamma \cong \mathbb{Z}$, that is, the discrete case. The rest of the cell has a group $\Gamma \subseteq \mathbb{R}$ of rational rank 1 that is not finitely generated, such as $\mathbb{Z}[1/p]$ or $\mathbb{Q}$. In the cell $(2, 2)$ two parts are left: $\Gamma \cong \mathbb{Z}^2$ outside the complete case, and $\Gamma$ not finitely generated. In the first part, for each choice of $x_1, x_2$ with values that are a basis of $\Gamma$, some element of $F$ is at a finite distance from $k(x_1, x_2)$ (Proposition 13.8.3, part 2). Conversely, by Proposition 13.8.4, the complete case holds if one choice of $x_1, x_2$ gives $\Lambda(y) = \infty$ for each $y \in F$. These parts are the kernel K3, Conjecture 2.7.12. They are open, and Section 13.11 states them.

Status: a remark.

Lean: the kernel K3 is the open statement `Singularity.LocalUniformizationNotCompleteCell` in the module `T6Statements`, a definition of type `Prop` and not an axiom. It is the field `k3` of `Singularity.T6CellTableFour`. The complete part of a cell is `Singularity.T6CompleteCase.LocalUniformizationCompleteCell`, and `Singularity.T6CompleteCase.localUniformizationCellAlgClosed_of_completeCell` (proved, tamnd/singularity-lean#716) joins the two parts into the cell.

| Cell | Value group | Complete case | Status |
|---|---|---|---|
| $(1, 3)$ | $\mathbb{Z}$ | always (Proposition 13.8.3, part 3) | known: [KK09, Theorem 1.5] |
| $(1, 3)$ | not finitely generated | never (Proposition 13.8.3, part 1) | open: kernel K3 |
| $(2, 2)$ | $\mathbb{Z}^2$ | if one choice of $x_1, x_2$ gives each $\Lambda(y) = \infty$ | known: [KK09, Theorem 1.5] |
| $(2, 2)$ | $\mathbb{Z}^2$ | otherwise not complete: each choice leaves some $\Lambda(y) < \infty$ | open: kernel K3 |
| $(2, 2)$ | not finitely generated | never | open: kernel K3 |

### Examples

**Example 13.8.8 (a discrete valuation of rank one in the cell $(1, 3)$).** Let $k$ be algebraically closed, and let $F = k(x, y, z, w)$. Choose power series $\varphi_1, \varphi_2, \varphi_3 \in tk[[t]]$ such that $t, \varphi_1, \varphi_2, \varphi_3$ are algebraically independent over $k$ (Exercise 1). The map $x \mapsto t$, $y \mapsto \varphi_1$, $z \mapsto \varphi_2$, $w \mapsto \varphi_3$ is an injective homomorphism $k[x, y, z, w] \to k[[t]]$, so it extends to a field embedding $\iota \colon F \to k((t))$. Let $\nu = \operatorname{ord}_t \circ \iota$. This is a valuation of $F/k$ with values in $\mathbb{Z}$, and $\nu(x) = 1$, so $\Gamma = \mathbb{Z}$ and $\nu$ has rank one. An element of value 0 maps to a series $c_0 + c_1t + \dots$ with $c_0 \in k^\times$, and its residue is $c_0$. So $\kappa_\nu = k$, $d = 0$ and $r = 1$, and $\nu$ is in the cell $(1, 3)$. It is not an Abhyankar valuation, because $r + d = 1 < 4$. By Proposition 13.8.3, part 3, $k(x)$ is dense in $F$. Here this is visible: if $\iota(\phi) = \sum_{j \ge m} a_jt^j$, then $P_N = \sum_{m \le j < N} a_jx^j \in k[x, x^{-1}]$ has $\nu(\phi - P_N) \ge N$. So $F$ lies in the completion $k((x))$ of $k(x)$, and Corollary 13.8.6, part 1, gives local uniformization. The field $F$ has transcendence degree 3 over $k(x)$, and it is an immediate extension of $k(x)$.

We give one chart explicitly. Write $\varphi_1 = a_1t + a_2t^2 + a_3t^3 + \dots$ with $a_j \in k$.

1. The center of $\nu$ on $k[x, y, z, w]$ is $(x, y, z, w)$. Each $\varphi_i$ lies in $tk[[t]]$, so $\nu(y), \nu(z), \nu(w) \ge 1$, and $\nu(x) = 1$. So the maximal ideal $(x, y, z, w)$ is in $\mathfrak{m}_\nu$, and it is the center. The local ring at the center is regular, so for $Z = \emptyset$ there is nothing to do.
2. Let $y' = (y - a_1x - a_2x^2)/x^3$, and let $Z = \{y'\}$. Then $\iota(y - a_1x - a_2x^2) = a_3t^3 + a_4t^4 + \dots$, so $\iota(y') = a_3 + a_4t + \dots$. So $\nu(y') \ge 0$, $y' \in \mathcal{O}_\nu$, and the residue of $y'$ is $a_3$. The element $y'$ is not in $k[x, y, z, w]_{(x, y, z, w)}$. Assume that $y' = f/g$ with $f, g \in k[x, y, z, w]$ and $g \notin (x, y, z, w)$. Then $x^3f = g(y - a_1x - a_2x^2)$. The prime element $x$ does not divide $g$, because $g \notin (x)$. So $x^3$ divides $y - a_1x - a_2x^2$, which is false, because this polynomial has the term $y$.
3. Let $A = k[x, y, z, w][y']$. Since $y = a_1x + a_2x^2 + x^3y'$, $A = k[x, y', z, w]$. The four elements $x, y', z, w$ generate $F$ over $k$, and $F$ has transcendence degree 4, so they are algebraically independent. So $A$ is a polynomial ring in four variables over $k$.
4. Let $Q = \mathfrak{m}_\nu \cap A$. The elements $x$, $y' - a_3$, $z$ and $w$ have positive value, so they lie in $Q$. The ideal $(x, y' - a_3, z, w)$ of the polynomial ring $A$ is maximal, and $Q \ne A$. So $Q = (x, y' - a_3, z, w)$. The ring $A_Q$ is a regular local ring of dimension 4 with residue field $k$, and $Z \subseteq A_Q \subseteq \mathcal{O}_\nu$.
5. The invariants are: rank 1, $r = 1$, $d = 0$ and $s = 3$. More steps of the same kind, with $y - P_N(x)$ in place of $y - a_1x - a_2x^2$, and the same for $z$ and $w$, give the charts for larger sets $Z$. Theorem 13.8.5 gives local uniformization for each finite $Z$.

Status: elementary, given Exercise 1.

Lean: this example is not in Lean.

**Example 13.8.9 (the complete case in the cell $(2, 2)$).** Let $k$ be algebraically closed, and let $G = \mathbb{Z} + \mathbb{Z}\sqrt 2 \subseteq \mathbb{R}$. Let $L = k((t))$, let $s$ be transcendental over $L$, and give $L(s)$ the valuation $\nu(\sum_j a_js^j) = \min_j(\operatorname{ord}_t(a_j) + j\sqrt 2)$ for $a_j \in L$. The numbers $\operatorname{ord}_t(a_j) + j\sqrt 2$ for distinct $j$ are distinct, so this is the monomial valuation of Volume 3, Lemma 1.6.1, over $L$, and it is a valuation. Its value group is $G$, and its residue field is $k$, by the argument of Lemma 13.7.2, part 2, over $L$. Choose $\varphi_1, \varphi_2 \in tk[[t]]$ with $t, \varphi_1, \varphi_2$ algebraically independent over $k$ (Exercise 1). Let $F = k(x_1, x_2, y_1, y_2)$, and map $x_1 \mapsto t$, $x_2 \mapsto s$, $y_1 \mapsto \varphi_1$, $y_2 \mapsto \varphi_2$. The elements $t, \varphi_1, \varphi_2$ are algebraically independent over $k$, and $s$ is transcendental over $L \supseteq k(t, \varphi_1, \varphi_2)$. So the four images are algebraically independent, and the map is a field embedding of $F$ in $L(s)$. Let $\nu$ be the restriction. Then $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt 2$, so $\nu(F^\times) = G \cong \mathbb{Z}^2$, the rank is one, and the residue field is $k$. So $\nu$ is in the cell $(2, 2)$. The elements $y_1$ and $y_2$ are limits of polynomials in $x_1$, as in Example 13.8.8. The limits of elements of $k(x_1, x_2)$ form a subfield of $F$, because sums, products and inverses of nonzero limits are limits. It contains $x_1, x_2, y_1, y_2$, so it is $F$. So $k(x_1, x_2)$ is dense in $F$, and $(F, \nu)$ is in the complete case. Corollary 13.8.6, part 2, gives local uniformization.

Status: elementary, given Exercise 1.

Lean: this example is not in Lean.

### Exercises

1. Let $k$ be a field. Show that there are $\varphi_1, \varphi_2, \varphi_3 \in tk[[t]]$ such that $t, \varphi_1, \varphi_2, \varphi_3$ are algebraically independent over $k$. Hint: first let $k_0$ be the prime field of $k$. The field $k_0((t))$ is uncountable, and the algebraic closure of a countable field in it is countable. Then show that elements of $k$ that are linearly independent over $k_0$ stay linearly independent over $k_0((t))$ in $k((t))$, by comparing the coefficients of each power of $t$. So $k$ and $k_0((t))$ are linearly disjoint over $k_0$, and algebraic independence over $k_0(t)$ gives algebraic independence over $k(t)$.
2. In Example 13.8.8 with $\varphi_1 = \sum_{j \ge 1} t^{j!}$, find $P_N \in k[x]$ with $\nu(y - P_N) \ge N$ for each $N$. Hint: take $P_N = \sum_{j \ge 1,\, j! < N} x^{j!}$, and compute $\iota(y - P_N)$.
3. Show that each valuation of the cell $(n, 0)$ is in the complete case, with $F_0 = F$. Over an algebraically closed field, show that one can take $F_0 = k(x)$ with $x$ as in Lemma 13.7.2. Hint: Proposition 13.7.4, part 3.
4. Let $\nu$ be in a cell $(1, s)$ with $\Gamma = \mathbb{Z}[1/p]$. Show directly that no element $t \in F$ makes $k(t)$ dense in $F$. Hint: the value group of $k(t)$ is $\mathbb{Z}\nu(t)$ or $0$, and Lemma 3.45.5, part 2.
5. In Example 13.8.9, show that $\nu(L(s)^\times) = G$ and that the residue field of $L(s)$ is $k$. Hint: two distinct $j$ give values that differ by an element of $\mathbb{Z} + (j - j')\sqrt 2$, which is not 0.
6. Let $k$ be algebraically closed, and let $(F, \nu)$ be in the complete case with $F_0$. Show that $F/F_0$ has transcendence degree $s = n - r$, so $F_0 = F$ only if $s = 0$. Hint: Proposition 13.8.3, part 1, gives $\operatorname{trdeg}_k F_0 = r$, and transcendence degrees add in the tower $k \subseteq F_0 \subseteq F$.
7. Prove Proposition 13.8.3, part 3, with the Laurent polynomials of the paragraph after the proof, and without part 2. Hint: for $\phi \in F^\times$ and $\gamma \in \Gamma$, choose $j$ with $m + j > \gamma$. Then $P_j \in k(t)$ and $\nu(\phi - P_j) > \gamma$. The field $k(t)$ has the value group $\mathbb{Z}\nu(t) = \Gamma$ and the residue field $k$, so $\nu|_{k(t)}$ is an Abhyankar valuation of $k(t)/k$.

### What this section does not prove

- It does not prove [KK09, Theorem 1.5]. Theorem 13.8.2 is cited. Section 3.45 proves a form of it under the property M.
- It does not prove local uniformization in the parts of the cells $(2, 2)$ and $(1, 3)$ that are not in the complete case. These are the kernel K3, Conjecture 2.7.12, which is open.
- It does not prove local uniformization in transcendence degree 4, and it does not prove resolution of singularities in characteristic $p$ in dimension 4 or more.

### Status

- Proposition 13.8.3 (Proposition 2.7.9) is proved here in full. Parts 1 and 3 are proved in Lean (tamnd/singularity-lean#716): in part 1 the claim $\Gamma \cong \mathbb{Z}^r$, over each field, and part 3 over an algebraically closed field. Part 2 is not in Lean.
- Proposition 13.8.4 is proved here from Proposition 13.7.4. It is not in Lean.
- Definition 13.8.1 is `Singularity.IsCompleteCase` in Lean.
- Theorem 13.8.2 and Theorem 13.8.5 are theorems of the literature [KK09]. In Lean the complete case over an algebraically closed field is the cited statement `Singularity.LocalUniformizationCompleteCase`, which is not proved in Lean.
- Corollary 13.8.6 is a consequence of Proposition 13.8.3 and [KK09, Theorem 1.5]. Its Lean form takes the cited theorem as a hypothesis (tamnd/singularity-lean#716). It is not a Lean proof of the complete parts with no hypothesis.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, in Theorem 13.8.2, Theorem 13.8.5 and Corollary 13.8.6.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). The case $s = 0$ of Theorem 13.8.5.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the completion of a valued field, through Lemma 3.45.5.
