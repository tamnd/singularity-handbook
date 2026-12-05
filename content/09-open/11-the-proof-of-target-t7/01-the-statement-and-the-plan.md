---
title: The statement and the plan
nodes: []
sources: [Tem13, KK05, Abh56s, CP08, CP09, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The statement and the plan

This chapter studies one step of degree $p$ along a valuation. A field $K$ carries a valuation $\nu$ that has local uniformization, and we adjoin a $p$-th root of an element of $K$. Does the extension of $\nu$ again have local uniformization? This question is Target T7. The theorem of Temkin [Tem13] reduces local uniformization in characteristic $p$ to purely inseparable steps of this kind. So the step is the heart of the open problem in dimension 4. Section 2.8 records this chain of statements with a mark on each arrow. This section states Target T7 and a second form of it with one regular center, splits the valuations into five cells, and proves the reduction with all its bookkeeping. It also says plainly what the reduction does not give.

### The setting

In this chapter $p$ is a prime number and $k$ is an algebraically closed field of characteristic $p$. Some statements need only that $k$ is perfect, and we say so where it matters. A *function field* over $k$ is a finitely generated field extension $F/k$. A *valuation of $F/k$* is a valuation of $F$ that is trivial on $k$. We use the additive notation. For a valued field $(F, \nu)$ we write $\mathcal{O}_\nu$ for the valuation ring, $\mathfrak{m}_\nu$ for its maximal ideal, $\Gamma_F = \nu(F^\times)$ for the value group and $F\nu$ for the residue field. We write $F^p = \{y^p : y \in F\}$. This is a subfield of $F$, because $y \mapsto y^p$ is a ring homomorphism in characteristic $p$.

A valuation has *rank one* if its value group is not zero and is archimedean. By Volume 3, Lemma 1.2.6, this holds if and only if the value group has exactly two convex subgroups. By the theorem of Hölder [Kuh-book], an archimedean ordered group embeds in $\mathbb{R}$ as an ordered group. So the values of a valuation of rank one are real numbers, and we take them in $\mathbb{R}$. The *rational rank* $\operatorname{rr}\Gamma$ of an abelian group $\Gamma$ is the largest number of elements of $\Gamma$ that are linearly independent over $\mathbb{Z}$.

An *affine model* of $F/k$ is a finitely generated $k$-algebra $A \subseteq F$ with fraction field $F$. If $A \subseteq \mathcal{O}_\nu$, the *center* of $\nu$ on $A$ is the prime ideal $\mathfrak{m}_\nu \cap A$. We say that *$\nu$ has a regular center on an affine model that contains $S$* if there is an affine model $A$ of $F/k$ with $S \subseteq A \subseteq \mathcal{O}_\nu$ such that the local ring $A_{\mathfrak{m}_\nu \cap A}$ is regular. In Lean this condition is `Singularity.HasRegularCenter`. By Volume 3, Proposition 4.1.6, the valuation $\nu$ has *local uniformization* if and only if it has a regular center on an affine model that contains $S$, for each finite set $S \subseteq \mathcal{O}_\nu$. We use this affine form as the definition. In Lean it is `Singularity.HasLocalUniformization`.

### The class and the cells

**Definition 11.1.1 (the class $\mathcal{C}(n, k)$ and the transcendence defect).** Let $n \ge 1$. The class $\mathcal{C}(n, k)$ is the class of the pairs $(F, \nu)$, where $F/k$ is a function field of transcendence degree $n$ and $\nu$ is a valuation of $F/k$ of rank one with $F\nu = k$. For such a pair let $r = \operatorname{rr}\Gamma_F$. The *transcendence defect* of $(F, \nu)$ is $s = n - r$.

Lean: `Singularity.IsInT7Class k n V` (tamnd/singularity-lean#827). The Lean class does not ask that $k$ is algebraically closed. Each theorem on Target T7 assumes this separately.

This is Definition 2.8.1 with $k$ algebraically closed. The Abhyankar inequality (Volume 3, Theorem 2.1.5) gives $r + \operatorname{trdeg}_k F\nu \le n$. Here $F\nu = k$, so $r \le n$. The group $\Gamma_F$ is not zero, so $r \ge 1$. Thus $0 \le s \le n - 1$. The four fields of `Singularity.IsInT7Class` are these conditions: `IsFunctionField k K`, `Algebra.trdeg k K = n`, `ringKrullDim V = 1` and the surjectivity of `algebraMap k (ResidueField V)`. A valuation ring has Krull dimension one if and only if its valuation has rank one (Volume 3, Section 1.2).

Since $k$ is algebraically closed, the condition $F\nu = k$ is the condition that $F\nu$ is algebraic over $k$. If $k$ is algebraically closed and $n = 4$, the valuations of $F/k$ that Theorem 2.7.5 does not treat are exactly the pairs of $\mathcal{C}(4, k)$ (Section 2.8).

**Definition 11.1.2 (Target T7).** Let $n \ge 1$. *Target T7 for $n$ over $k$*, written T7($n, k$), is this statement. Let $(K, \nu) \in \mathcal{C}(n, k)$, and assume that $\nu$ has local uniformization. Let $a \in K$ with $a \notin K^p$. Let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $K'$. Then $w$ has local uniformization.

Lean: `Singularity.LocalUniformizationPthRootStep p n`

The Lean statement is a proposition, not an axiom. It asks T7($n, k$) for each algebraically closed field $k$ of characteristic $p$. It does not build the field $K(\theta)$. It takes any field $L$ over $K$ and $k$ with an element $z$ such that $z^p = a$ and $K[z] = L$, and any valuation subring $W$ of $L$ with $W \cap K = \mathcal{O}_\nu$. Such a $W$ is unique (`Singularity.existsUnique_valuationSubring_comap_eq`, and Exercise 5 below). The Lean file also states the two halves of T7 in case R and in case D of Section 11.3 (`Singularity.LocalUniformizationPthRootStepRamified` and `Singularity.LocalUniformizationPthRootStepDefect`), and it proves that T7 is equivalent to the two halves together (`Singularity.localUniformizationPthRootStep_iff_cases`). That is only the case split. It proves no case. The module `Singularity.Valuation.T7Assembly` states T7 in each of the five cells of Definition 11.1.4, and `Singularity.T7Assembly.localUniformizationPthRootStep_iff_cells` proves that T7 is equivalent to the five cell statements together (tamnd/singularity-lean#831). For $n = 1$ Lean proves T7 with no hypothesis (`Singularity.localUniformizationPthRootStep_one`, #851).

The extension $w$ exists and is unique. Section 11.3 proves this with the formula $w(y) = \nu(y^p)/p$ (Lemma 11.3.1). For $n \le 3$ the statement T7($n, k$) holds, because local uniformization is known in these dimensions (the cell 1 below). For $n \ge 4$ it is open.

The proof of the reduction below needs a second form of the step. It has a weaker hypothesis: one regular center below, for one finite set.

**Definition 11.1.3 (Target T7 with a regular center).** Let $n \ge 1$. *Target T7$^{\mathrm{rc}}$ for $n$ over $k$*, written T7$^{\mathrm{rc}}$($n, k$), is this statement. Let $(K, \nu) \in \mathcal{C}(n, k)$, let $a \in K \setminus K^p$, let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $K'$. Let $S \subseteq K$ be finite. If $\nu$ has a regular center on an affine model of $K/k$ that contains $S$, then $w$ has a regular center on an affine model of $K'/k$ that contains $S$.

Lean: `Singularity.RegularCenterPthRootStep p n` (tamnd/singularity-lean#838). It is a proposition, not an axiom. It asks T7$^{\mathrm{rc}}$($n, k$) for each algebraically closed field $k$ of characteristic $p$, with the field $L$ and the ring $W$ as in Definition 11.1.2. The form for all fields of transcendence degree $n$ and all valuations is `Singularity.RegularCenterInseparableStep`, which is Volume 5, Definition 4.3.1.

T7$^{\mathrm{rc}}$($n, k$) is Volume 5, Definition 4.3.1, restricted to the class $\mathcal{C}(n, k)$. A purely inseparable extension of degree $p$ is always of the form $K(\theta)$ with $\theta^p \in K \setminus K^p$ (Volume 5, Lemma 4.3.3), so the two forms of the extension agree.

Let $c$ be a set of pairs of $\mathcal{C}(n, k)$. We say that T7 *holds in $c$* if the statement of Definition 11.1.2 holds for each $(K, \nu)$ in $c$, and we use the same words for T7$^{\mathrm{rc}}$. The next definition splits $\mathcal{C}(n, k)$ into cells. Corollary 11.2.7 shows that a step $K \subseteq K(\theta)$ never leaves its cell.

**Definition 11.1.4 (the cells).** Let $(F, \nu) \in \mathcal{C}(n, k)$, with $r = \operatorname{rr}\Gamma_F$ and $s = n - r$. The pair lies in

1. the *cell 1* if $n \le 3$;
2. the *cell 2* if $n \ge 4$ and $s = 0$;
3. the *cell 3* if $n \ge 4$, $s = 1$ and $\Gamma_F$ is finitely generated;
4. the *cell 4* if $n \ge 4$, $s = 1$ and $\Gamma_F$ is not finitely generated;
5. the *cell 5* if $n \ge 4$ and $s \ge 2$.

A pair of the cell 4 is *tame* if $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = n - 1$, and *wild* otherwise.

Lean: the cell statements `Singularity.LocalUniformizationPthRootStepCellOne` to `Singularity.LocalUniformizationPthRootStepCellFive` for T7 (tamnd/singularity-lean#831), and `Singularity.RegularCenterPthRootStepCellOne` to `Singularity.RegularCenterPthRootStepCellFive` for T7$^{\mathrm{rc}}$ (#844). Lean gives each cell by the rational rank $r$ of $\nu$: $n \le 3$; $n \ge 4$ and $r = n$; $n \ge 4$, $r + 1 = n$ and $\Gamma_F$ finitely generated; $n \ge 4$, $r + 1 = n$ and $\Gamma_F$ not finitely generated; $n \ge 4$ and $r + 2 \le n$. `Singularity.T7Proof.cell_cases` proves that each pair lies in one of the five cells. The tame part and the wild part of the cell 4 are not in Lean. The Lean library also states local uniformization in cells of the form (rational rank, transcendence defect) in the module `Singularity.Valuation.LocalUniformizationCells`.

Each pair lies in exactly one cell. Lemma 11.2.3 shows that $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F \le r$, so in the cell 4 the pair is tame or wild. A value group is torsion-free, and a finitely generated torsion-free group of rational rank $n - 1$ is $\mathbb{Z}^{n-1}$, and then the dimension is $n - 1$. So a pair of the cell 3 would be tame in the same sense. Chapter 7 writes $s$ for $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$. In this chapter $s$ is always the transcendence defect.

The table gives what is known about local uniformization for the pairs of each cell. Theorem 11.1.8 shows that, in each cell, this is also the status of T7$^{\mathrm{rc}}$, and that it gives T7.

| Cell | Condition | Local uniformization of $\nu$ | Source |
|---|---|---|---|
| 1 | $n \le 3$ | known | Volume 3, Proposition 4.1.7 ($n = 1$), Theorem 4.1.4 ($n = 2$, [Abh56s]), Theorem 4.1.5 ($n = 3$, [CP08, CP09]) |
| 2 | $n \ge 4$, $s = 0$ | known | Theorem 2.7.6 [KK05, Theorem 1.1] |
| 3 | $n \ge 4$, $s = 1$, $\Gamma_F$ finitely generated | proved in this project, and in Lean | Theorem 4.1.3 (Target T1), `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` |
| 4, tame | $n \ge 4$, $s = 1$, $\Gamma_F$ not finitely generated, $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = n - 1$ | a claim of this project with a written proof; in Lean for a prime $p$ | Theorem 5.1.1 (Target T2), `Singularity.T2Proof.localUniformizationTameCorankOne_holds` |
| 4, wild | $n \ge 4$, $s = 1$, $\Gamma_F$ not finitely generated, $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F < n - 1$ | proved in this project with a written proof and no outside reading; in Lean | Theorem 7.14.1 (Target T3), `Singularity.T3Main.localUniformizationWildCorankOne_holds` |
| 5 | $n \ge 4$, $s \ge 2$ | open | Targets T4, T5 and T9 treat parts of $s = 2$ (Chapters 8, 9 and 10) |

We comment on the table. In the cell 2 the valuation is an Abhyankar valuation, and Knaf and Kuhlmann proved local uniformization for these in each characteristic. Lean proves the cell 2 with no hypothesis through Theorem 13.7.5 (`Singularity.localUniformizationCellAlgClosed_abhyankar_holds`). That proof is a result of this project, and an outside expert has not read it. The cell 3 is the case $m = n - 1$ of Theorem 4.1.3. Its Lean statement is `Singularity.LocalUniformizationDefectOneFinitelyGenerated p (n - 1)`, and it has a proof in Lean. The proof on paper has been read inside the project, and no outside expert has read it. The tame part of the cell 4 is Theorem 5.1.1 with $m = n - 1$. Its proof is written, and no outside expert has read it. Its Lean statement `Singularity.LocalUniformizationTameCorankOne p (n - 1)` is proved in Lean for each prime $p$, as a result of this project (tamnd/singularity-lean#698, Section 5.18). The case $p = 0$ of the Lean statement is proved in Lean too, as a result of this project (tamnd/singularity-lean#744, Section 5.19). The wild part of the cell 4 is Target T3. Theorem 7.1.3, parts 1 and 3, give local uniformization when the completion $\hat F$ has $[\hat F : \hat F^p] \le p^{n-1}$. Theorem 7.14.1, part 1, with $m = n - 1$, gives the rest. It is a result of this project with a complete written proof, and no outside expert has read it. Its Lean statement is proved in Lean (tamnd/singularity-lean#1065). The cell 5 is open. Chapters 8, 9 and 10 treat some fields with $s = 2$, and they do not cover the cell.

### The theorem of Temkin, the descent and the tower

**Theorem 11.1.5 (Temkin, the affine form).** Let $F/k$ be a function field, let $\nu$ be a valuation of $F/k$, and let $S \subseteq \mathcal{O}_\nu$ be finite. There are a finite purely inseparable extension $L/F$, the extension $w$ of $\nu$ to $L$, and an affine model $B$ of $L/k$ with $S \subseteq B \subseteq \mathcal{O}_w$ such that the local ring of $B$ at the center of $w$ is regular.

Lean: the hypothesis `Singularity.localUniformization_inseparable`

Status: a theorem of the literature. It is [Tem13, Theorem 1.3.2], in the affine form of Volume 5, Proposition 4.1.2. We cite it, and we do not prove it. In Lean it is a named hypothesis, not a theorem.

Temkin proves more: the extension $L/F$ and the model have a precise form. We need only the statement above. The extension $w$ is unique, because $L/F$ is purely inseparable (Exercise 5).

The next proposition is the part of the proof of Volume 5, Theorem 4.3.2, that does not use a hypothesis on the steps. It turns the field $L$ of Theorem 11.1.5 into a subfield of $F$, and it writes $F$ over this subfield as a tower of steps of degree $p$.

**Proposition 11.1.6 (the Frobenius descent and the tower).** Let $F/k$ be a function field of transcendence degree $n$, let $\nu$ be a valuation of $F/k$, and let $S \subseteq \mathcal{O}_\nu$ be finite. Let $L$, $w$ and $B$ be as in Theorem 11.1.5. There are a power $q = p^N$ and fields $K_0 = M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_r = F$ with these properties.

1. Each $y \in L$ has $y^q \in F$. The map $\varphi(y) = y^q$ is a ring isomorphism from $L$ onto the subfield $K_0 = L^q$ of $F$. It maps $k$ onto $k$, it maps $\mathcal{O}_w$ onto $\mathcal{O}_\nu \cap K_0$, and $\nu(\varphi(y)) = q\,w(y)$ for each $y \in L$. We have $F^q \subseteq K_0 \subseteq F$, and $F/K_0$ is finite and purely inseparable.
2. The ring $B_0 = \varphi(B)$ is an affine model of $K_0/k$ with $S^q = \{s^q : s \in S\} \subseteq B_0 \subseteq \mathcal{O}_\nu$, and its local ring at the center of $\nu$ is regular.
3. For $1 \le i \le r$ there is $b_i \in M_i$ with $M_i = M_{i-1}(b_i)$ and $a_i = b_i^p \in M_{i-1} \setminus M_{i-1}^p$. So $[M_i : M_{i-1}] = p$, and $[F : K_0] = p^r$.
4. Each $M_i$ is a function field over $k$ of transcendence degree $n$.

Lean: `Singularity.IsInT7Class.exists_pthRoot_tower` (tamnd/singularity-lean#838), for the pairs of the class, with the theorem of Temkin as the hypothesis `Singularity.localUniformization_inseparable`. It gives $q$ and the field $K_0$ with $F^q \subseteq K_0$ and $F/K_0$ finite and purely inseparable, a regular center of $\nu$ on an affine model of $K_0/k$ that contains $S^q$ (part 2), and a tower of steps of degree $p$ from $K_0$ to $F$ (part 3, with `Singularity.IsInseparableStep`). It also puts each field between $K_0$ and $F$ in the class, and this gives part 4. The map $\varphi$ of part 1 is `Singularity.T7ClassClosure.descent`. The descent in the form of the proof of Volume 5, Theorem 4.3.2, is `Singularity.exists_intermediateField_hasRegularCenter_of_isPurelyInseparable`.

Status: proved in this handbook. The proof is the proof of Volume 5, Theorem 4.3.2, parts "The Frobenius descent" and "The tower", which we write again. It needs only that $k$ is perfect.

*Proof.* Part 1. The extension $L/F$ is finite and purely inseparable. By Volume 1, Lemma 2.4.1, there is a power $q = p^N$ with $y^q \in F$ for each $y \in L$. The map $\varphi$ is a ring homomorphism, because we are in characteristic $p$. It is injective, because $L$ is a field. So $\varphi$ is a ring isomorphism from $L$ onto its image $K_0 = L^q$, and $K_0$ is a subfield of $F$. Let $c \in k$. The field $k$ is perfect, so $c = d^q$ for one $d \in k$. Thus $c = \varphi(d)$, and $\varphi(k) = k$. In particular $k \subseteq K_0$. Since $F \subseteq L$, we have $F^q \subseteq L^q = K_0$. So each $x \in F$ is a root of $X^q - x^q \in K_0[X]$, and $F/K_0$ is purely inseparable. The field $F$ is generated over $k$ by finitely many elements, each of them algebraic over $K_0$, so $F/K_0$ is finite.

The valuation $w$ extends $\nu$, so $\nu(\varphi(y)) = w(y^q) = q\,w(y)$. Let $y \in L$. If $y \in \mathcal{O}_w$, then $w(y) \ge 0$, so $\nu(y^q) \ge 0$ and $\varphi(y) \in \mathcal{O}_\nu \cap K_0$. If $y \notin \mathcal{O}_w$, then $w(y) < 0$, so $\nu(y^q) < 0$ and $\varphi(y) \notin \mathcal{O}_\nu$. Thus $\varphi(\mathcal{O}_w) = \mathcal{O}_\nu \cap K_0$. In the same way $\varphi(\mathfrak{m}_w) = \mathfrak{m}_\nu \cap K_0$.

Part 2. Write $B = k[c_1, \dots, c_m]$. Since $\varphi(k) = k$, the ring $B_0 = \varphi(B)$ is $k[\varphi(c_1), \dots, \varphi(c_m)]$. It is a finitely generated $k$-algebra. Its fraction field is $\varphi(L) = K_0$. So $B_0$ is an affine model of $K_0/k$. By part 1, $B_0 \subseteq \varphi(\mathcal{O}_w) \subseteq \mathcal{O}_\nu$. For $s \in S$ we have $s \in B$, so $s^q = \varphi(s) \in B_0$. Let $\mathfrak{q} = \mathfrak{m}_w \cap B$. By part 1, the center of $\nu$ on $B_0$ is $\mathfrak{m}_\nu \cap B_0 = \varphi(\mathfrak{q})$. The ring isomorphism $\varphi \colon B \to B_0$ induces a ring isomorphism $B_\mathfrak{q} \to (B_0)_{\varphi(\mathfrak{q})}$. Regularity is a property of the ring, so $(B_0)_{\varphi(\mathfrak{q})}$ is regular.

Part 3. We build the fields one by one. Let $M_{i-1}$ be built, with $K_0 \subseteq M_{i-1} \subseteq F$, and assume $M_{i-1} \ne F$. Choose $x \in F \setminus M_{i-1}$. Since $x^q \in K_0 \subseteq M_{i-1}$, there is a least $\ell \ge 1$ with $x^{p^\ell} \in M_{i-1}$. Let $b_i = x^{p^{\ell - 1}}$. Then $b_i \notin M_{i-1}$ and $a_i = b_i^p \in M_{i-1}$. If $a_i = c^p$ with $c \in M_{i-1}$, then $(b_i - c)^p = 0$, so $b_i = c \in M_{i-1}$, which is false. So $a_i \notin M_{i-1}^p$. By Lemma 11.3.1, part 1, the polynomial $X^p - a_i$ is irreducible over $M_{i-1}$. So $M_i = M_{i-1}(b_i)$ has degree $p$ over $M_{i-1}$. The degrees $[F : M_i]$ decrease strictly, and $[F : K_0]$ is finite. So the construction stops, with $M_r = F$. The degrees multiply in a tower, so $[F : K_0] = p^r$.

Part 4. The field $F$ is finite over $M_i$, because it is finite over $K_0 \subseteq M_i$. Lemma 11.2.1, part 1, gives part 4. $\square$

Section 11.3 does not use this proposition, so the forward reference to Lemma 11.3.1 is not circular. The step from the top of the tower down to the set $S$ needs one more lemma. At the top we get a regular center on a model that contains $S^q$, and we want a model that contains $S$.

**Lemma 11.1.7 (the roots).** Let $F/k$ be a function field, let $\nu$ be a valuation of $F/k$, and let $A$ be an affine model of $F/k$ with $A \subseteq \mathcal{O}_\nu$. Let $\mathfrak{p} = \mathfrak{m}_\nu \cap A$, and assume that $R = A_\mathfrak{p}$ is regular. Let $S \subseteq F$ be finite, and assume that for each $s \in S$ there is $m \ge 1$ with $s^m \in A$. Then $A' = A[S]$ is an affine model of $F/k$ with $S \subseteq A' \subseteq \mathcal{O}_\nu$, and its local ring at the center of $\nu$ is $R$. In particular this local ring is regular.

Lean: `Singularity.HasRegularCenter.union_of_pow_mem`

Status: proved in this handbook. It is the part "The roots" of the proof of Volume 5, Theorem 4.3.2, with the proof of Volume 5, Lemma 1.1.1, written out.

*Proof.* The ring $R$ lies between $A$ and $F$, so its fraction field is $F$. Let $s \in S$, with $s^m \in A \subseteq R$. A regular local ring is integrally closed, and an element of its fraction field with a power in the ring lies in the ring (Volume 1, Corollary 1.3.13). So $s \in R$. The elements of $A \setminus \mathfrak{p}$ have the value $0$, so they are units of $\mathcal{O}_\nu$, and $R \subseteq \mathcal{O}_\nu$. Thus $A \subseteq A' \subseteq R \subseteq \mathcal{O}_\nu$. The ring $A'$ is generated over $k$ by the generators of $A$ and the finite set $S$, and its fraction field is $F$. So $A'$ is an affine model of $F/k$.

Let $\mathfrak{p}' = \mathfrak{m}_\nu \cap A'$. We show $A'_{\mathfrak{p}'} = R$. First, $\mathfrak{m}_\nu \cap R = \mathfrak{p}R$. Indeed, let $x = b/t$ with $b \in A$ and $t \in A \setminus \mathfrak{p}$. Then $\nu(t) = 0$, so $\nu(x) > 0$ if and only if $\nu(b) > 0$, that is, if and only if $b \in \mathfrak{p}$. Now let $u \in A' \setminus \mathfrak{p}'$. Then $u \in R$ and $\nu(u) = 0$, so $u \notin \mathfrak{p}R$. The ring $R$ is local with the maximal ideal $\mathfrak{p}R$, so $u$ is a unit of $R$. Thus each fraction with numerator in $A' \subseteq R$ and denominator in $A' \setminus \mathfrak{p}'$ lies in $R$, and $A'_{\mathfrak{p}'} \subseteq R$. Conversely, $A \subseteq A'$ and $A \setminus \mathfrak{p} \subseteq A' \setminus \mathfrak{p}'$, because an element of $A$ of value $0$ is an element of $A'$ of value $0$. So $R = A_\mathfrak{p} \subseteq A'_{\mathfrak{p}'}$. $\square$

### The reduction

**Theorem 11.1.8 (the reduction, cell by cell).** Let $n \ge 1$, and let $c$ be one of the cells 1, 2, 3, 4 and 5 of Definition 11.1.4, or the tame part or the wild part of the cell 4, for this $n$.

1. If T7$^{\mathrm{rc}}$ holds in $c$, then each pair $(F, \nu)$ in $c$ has local uniformization.
2. If each pair in $c$ has local uniformization, then T7$^{\mathrm{rc}}$ and T7 hold in $c$.
3. So T7$^{\mathrm{rc}}$ holds in $c$ if and only if each pair in $c$ has local uniformization, and then T7 holds in $c$. In particular T7$^{\mathrm{rc}}$($n, k$) holds if and only if each pair of $\mathcal{C}(n, k)$ has local uniformization, and then T7($n, k$) holds.

Lean: part 1 for the whole class is `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` (tamnd/singularity-lean#838). Its hypotheses are the theorem of Temkin (`Singularity.localUniformization_inseparable`) and T7$^{\mathrm{rc}}$($n, k$) (`Singularity.RegularCenterPthRootStep p n`). Part 2 for one pair is `Singularity.T7Proof.hasRegularCenter_image_of_hasLocalUniformization` for T7$^{\mathrm{rc}}$ (#844) and `Singularity.T7Assembly.hasLocalUniformization_of_step` for T7 (#831). The end theorems of Section 11.10 use part 1 with T7$^{\mathrm{rc}}$ in the cells 4 and 5 as inputs and the cells 1, 2 and 3 proved (#844). Part 1 for one cell alone, and part 3, are not in Lean in this form. Volume 5, Theorem 4.3.2, for all valuations of all function fields of transcendence degree $n$, is `Singularity.hasLocalUniformization_of_regularCenterInseparableStep`.

Status: proved in this handbook, from a theorem of the literature (Theorem 11.1.5). The proof is new in this form, cell by cell, and it is not yet in a journal. The statement is elementary once Theorem 11.1.5 is given, and we do not claim that it is new. Its parts 1 and 2 are the content of Volume 5, Theorem 4.3.2, and of Theorem 2.8.3, part 4, restricted to one cell.

The proof uses Proposition 11.2.9 and Corollary 11.2.7 of the next section. Their proofs do not use this theorem.

*Proof.* Part 1. Let $(F, \nu)$ be in $c$, and let $S \subseteq \mathcal{O}_\nu$ be finite. We must find a regular center of $\nu$ on an affine model of $F/k$ that contains $S$. Theorem 11.1.5 gives $L$, $w$ and $B$. Proposition 11.1.6 gives $q$, $K_0 = M_0 \subsetneq \dots \subsetneq M_r = F$ and $B_0$. By Proposition 11.2.9, part 1, each pair $(M_i, \nu)$ lies in $c$. Here and below we write $\nu$ also for the restriction of $\nu$ to a subfield.

We show by induction on $i$ that $\nu$ has a regular center on an affine model of $M_i/k$ that contains $S^q$. For $i = 0$ this is Proposition 11.1.6, part 2, with the model $B_0$. Let $i \ge 1$. The pair $(M_{i-1}, \nu)$ lies in $c$, and $M_i = M_{i-1}(b_i)$ with $b_i^p = a_i \in M_{i-1} \setminus M_{i-1}^p$. The valuation $\nu$ of $M_i$ is the extension of the valuation $\nu$ of $M_{i-1}$, and it is the only one (Lemma 11.3.1, part 2). The set $S^q$ is finite and lies in $K_0 \subseteq M_{i-1}$. By the induction hypothesis, $\nu$ has a regular center on an affine model of $M_{i-1}/k$ that contains $S^q$. T7$^{\mathrm{rc}}$ in $c$, for the step $M_{i-1} \subseteq M_i$ and the set $S^q$, gives a regular center of $\nu$ on an affine model of $M_i/k$ that contains $S^q$. This ends the induction.

For $i = r$ we get an affine model $A$ of $F/k$ with $S^q \subseteq A \subseteq \mathcal{O}_\nu$ and a regular local ring at the center of $\nu$. Lemma 11.1.7, with $m = q$ for each $s \in S$, gives the affine model $A[S]$ of $F/k$. It contains $S$, it lies in $\mathcal{O}_\nu$, and its local ring at the center of $\nu$ is regular. Since $S$ was arbitrary, $\nu$ has local uniformization.

Part 2. Let $(K, \nu)$ be in $c$, let $a \in K \setminus K^p$, let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $K'$. By Corollary 11.2.7, the pair $(K', w)$ lies in $c$. So $w$ has local uniformization by the hypothesis. This is the conclusion of T7, whatever its hypothesis. For T7$^{\mathrm{rc}}$, let $S \subseteq K$ be finite, and assume that $\nu$ has a regular center on an affine model of $K/k$ that contains $S$. Then $S \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_w$. Local uniformization of $w$, for the finite set $S$, gives a regular center of $w$ on an affine model of $K'/k$ that contains $S$.

Part 3. Parts 1 and 2 give the equivalence in each cell and the implication to T7. The class $\mathcal{C}(n, k)$ is the union of its cells, and a step does not leave its cell, so the statement for $\mathcal{C}(n, k)$ follows. $\square$

With the table of Definition 11.1.4, Theorem 11.1.8 gives T7 and T7$^{\mathrm{rc}}$ in the cells 1, 2 and 3. In the cell 3 we give a direct proof in Section 11.2 (Theorem 11.2.10). In the tame part of the cell 4 both follow from Theorem 5.1.1, which is a claim with a written proof. In the wild part of the cell 4 both follow from Theorem 7.14.1, which is a result of this project with a written proof that no outside expert has read. In the cell 5 both are open. In particular, for $n = 4$: T7$^{\mathrm{rc}}$($4, k$) is equivalent to local uniformization for all pairs of $\mathcal{C}(4, k)$, and T7($4, k$) follows from it. In this sense Target T7 for $n = 4$ in all cells is as hard as local uniformization in dimension 4 for these valuations. It is open.

**Remark 11.1.9 (what separates T7 from T7$^{\mathrm{rc}}$).** Theorem 11.1.8 does not say that T7 in a cell gives local uniformization in the cell. We explain why the tower does not give this. T7 has a stronger hypothesis than T7$^{\mathrm{rc}}$: it asks local uniformization of $\nu$ on $K$, for all finite sets at once. T7$^{\mathrm{rc}}$ asks one regular center for one finite set. To climb the tower with T7 we need local uniformization of $\nu$ on the field $K_0$ at the bottom. But $K_0 = L^q$ depends on $S$ through the field $L$ of Theorem 11.1.5, and Proposition 11.1.6 gives only one regular center on $K_0$, for the set $S^q$. The map $\varphi$ is an isomorphism of valued fields from $(L, qw)$ onto $(K_0, \nu)$ that maps $k$ onto $k$. So local uniformization of $\nu$ on $K_0$ is equivalent to local uniformization of $w$ on $L$ (Exercise 4). The pair $(L, w)$ lies in the same cell as $(F, \nu)$ (Proposition 11.2.9, part 2). So the hypothesis that the tower needs is again local uniformization for a pair of the same cell. The argument is circular. We do not know a proof that T7 in a cell gives local uniformization in the cell, and this chapter does not claim one. What the chapter proves is this: T7$^{\mathrm{rc}}$ is exactly as hard as local uniformization for the cell, and T7 is at most as hard. Exercise 2 gives a direct proof that T7$^{\mathrm{rc}}$ gives T7.

Status: an explanation of the gap. It proves only the equivalence of Exercise 4, which is elementary.

This statement is not in Lean. `Singularity.IsInT7Class.hasLocalUniformization_of_localUniformizationPthRootStep` (tamnd/singularity-lean#838) shows the gap in Lean. It moves local uniformization with T7 up a finite purely inseparable tower inside the class. But it needs local uniformization of $\nu$ on the bottom field $K_0$ as a hypothesis. For this reason the end theorems of Lean go through T7$^{\mathrm{rc}}$ (Section 11.10).

### A worked example

**Example 11.1.10 (the tower for the weights $(1, \sqrt{2})$).** Let $F = k(x, y)$, and let $\nu$ be the monomial valuation with $\nu(x) = 1$ and $\nu(y) = \sqrt{2}$ (Volume 3, Example 2.1.8). So $\nu\big(\sum c_{ij}x^iy^j\big) = \min\{i + j\sqrt{2} : c_{ij} \ne 0\}$ for a nonzero polynomial with coefficients $c_{ij} \in k$. The numbers $i + j\sqrt{2}$ are distinct for distinct $(i, j)$, so the minimum is attained at one monomial. The value group is $\Gamma_F = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, of rational rank $2$, and $F\nu = k$. So $(F, \nu) \in \mathcal{C}(2, k)$ with $s = 0$. It lies in the cell 1, because $n = 2$. We use it only to show each object of Proposition 11.1.6 with numbers.

Let $S = \{y^2/x\}$. Then $\nu(y^2/x) = 2\sqrt{2} - 1 > 0$, so $S \subseteq \mathcal{O}_\nu$. Here Theorem 11.1.5 holds with $L = F$: let $u = y/x$, with $\nu(u) = \sqrt{2} - 1 > 0$, and let $B = k[x, u]$. The elements $x$ and $u$ are algebraically independent, and $k(x, u) = F$. So $B$ is a polynomial ring in two variables and an affine model of $F/k$. It lies in $\mathcal{O}_\nu$, and $y^2/x = u^2x \in B$. The center of $\nu$ on $B$ is the ideal $(x, u)$, and the local ring $k[x, u]_{(x, u)}$ is regular.

With $L = F$ each power $q$ is allowed in Proposition 11.1.6, and $q = 1$ gives a tower of length $0$. To see a tower, take $q = p$. Then $K_0 = F^p = k(x^p, y^p)$, and $B_0 = \varphi(B) = k[x^p, u^p]$ contains $S^p = \{u^{2p}x^p\}$. The tower $K_0 \subsetneq M_1 \subsetneq M_2 = F$ with $M_1 = K_0(x) = k(x, y^p)$ has $b_1 = x$, $a_1 = x^p$, $b_2 = y$ and $a_2 = y^p$. The restriction of $\nu$ to $k(x^p, y^p)$ and to $k(x, y^p)$ is again monomial, because distinct monomials in $x^p, y^p$, or in $x, y^p$, are distinct monomials in $x, y$. So
$$\Gamma_{K_0} = p\mathbb{Z} + p\mathbb{Z}\sqrt{2}, \qquad \Gamma_{M_1} = \mathbb{Z} + p\mathbb{Z}\sqrt{2}, \qquad \Gamma_F = \mathbb{Z} + \mathbb{Z}\sqrt{2}.$$
Each step has the ramification index $p$. Section 11.3 calls such a step case R (Corollary 11.3.8). Exercise 3 asks for regular centers on $M_1$ and $F$ that contain $S^p$.

### Exercises

1. Let $(F, \nu) \in \mathcal{C}(1, k)$. Show that $s = 0$, that $\Gamma_F \cong \mathbb{Z}$, and that T7($1, k$) and T7$^{\mathrm{rc}}$($1, k$) hold. Hint: $1 \le r \le n = 1$. Use Volume 3, Corollary 2.2.4 for the group, and Volume 3, Proposition 4.1.7 with Theorem 11.1.8, part 2, for the step.
2. Prove directly that T7$^{\mathrm{rc}}$ in a cell $c$ gives T7 in $c$. Hint: let $S' \subseteq \mathcal{O}_w$ be finite. Then $S = \{s^p : s \in S'\}$ lies in $\mathcal{O}_\nu$, because $s^p \in K$. Apply local uniformization of $\nu$ to $S$, then T7$^{\mathrm{rc}}$, then Lemma 11.1.7 with $m = p$. In Lean this is `Singularity.localUniformizationPthRootStep_of_regularCenterPthRootStep` (tamnd/singularity-lean#838).
3. In Example 11.1.10, show that $A_1 = k[x, u^p]$ is an affine model of $M_1/k$ with $S^p \subseteq A_1 \subseteq \mathcal{O}_\nu$ and a regular local ring at the center of $\nu$. Then show that $B$ is such a model for $F$ that contains $S^p$ and $S$. Check that $A_1 \subseteq B$.
4. Let $L$, $w$, $q$, $\varphi$ and $K_0$ be as in Proposition 11.1.6. Show that $w$ has local uniformization on $L/k$ if and only if $\nu$ has local uniformization on $K_0/k$. Hint: $\varphi$ and $\varphi^{-1}$ map affine models to affine models, because $\varphi(k) = k$. A finite set $T \subseteq \mathcal{O}_\nu \cap K_0$ is $\varphi(T')$ for a finite set $T' \subseteq \mathcal{O}_w$.
5. Let $L/F$ be a purely inseparable extension with $y^q \in F$ for each $y \in L$, and let $\nu$ be a valuation of $F$. Show that $w(y) = \nu(y^q)/q$ defines a valuation of $L$ that extends $\nu$, with values in $\frac{1}{q}\Gamma_F$, and that it is the only one. Hint: follow the proof of Lemma 11.3.1, part 2. The map $y \mapsto y^q$ is additive.

### What this section does not prove

- It does not prove the theorem of Temkin (Theorem 11.1.5). We cite it.
- It does not prove T7($n, k$) or T7$^{\mathrm{rc}}$($n, k$) for $n \ge 4$. In the wild part of the cell 4 both follow from Theorem 7.14.1, a result of this project. In the cell 5 both are open.
- It does not prove that T7 in a cell gives local uniformization in the cell (Remark 11.1.9).
- It does not prove the results that the table quotes: [KK05, Theorem 1.1], Theorem 4.1.3, Theorem 5.1.1 and the theorems for $n \le 3$.

### Status

- Definitions 11.1.1 to 11.1.4 are definitions. Definition 11.1.1 is the structure `Singularity.IsInT7Class` in Lean (tamnd/singularity-lean#827). Definitions 11.1.2 and 11.1.3 are in Lean as propositions that are stated and not proved, and so are their forms in the five cells of Definition 11.1.4 (#831, #838, #844). Lean proves Definition 11.1.2 for $n = 1$ (#851), and it proves both statements in the cells 2 and 3 (Section 11.7) and in the cell 4 (#1094, Section 11.10). The tame part and the wild part of the cell 4 are not in Lean.
- Theorem 11.1.5 is a theorem of the literature that we cite.
- Proposition 11.1.6 and Lemma 11.1.7 are proved in full. They are the proof of Volume 5, Theorem 4.3.2, written again. The Lean proof of Volume 5, Theorem 4.3.2, contains them in a general form. Proposition 11.1.6 is in Lean for the pairs of the class, with the theorem of Temkin as a hypothesis (#838).
- Theorem 11.1.8 is proved here from Theorem 11.1.5 and Section 11.2. It is a result of this project in this form. Part 1 for the whole class and part 2 for one pair are in Lean (#838, #831, #844). Part 1 for one cell alone and part 3 are not.
- Remark 11.1.9 and Example 11.1.10 are elementary.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: Theorem 1.3.2, in the affine form of Volume 5, Proposition 4.1.2, as Theorem 11.1.5.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Used: Theorem 1.1, for the cell 2.
- [Abh56s] S. S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956). Used: the cell 1 for $n = 2$.
- [CP08, CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I and II, J. Algebra 320 (2008) and 321 (2009). Used: the cell 1 for $n = 3$, through Volume 3, Theorem 4.1.5.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the theorem of Hölder.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: through Volume 1, Corollary 1.3.13, a regular local ring is integrally closed.
