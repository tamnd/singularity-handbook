---
title: "The open core in transcendence degree 4: rank one and an algebraic residue field"
nodes: [SG0000001H, SG0000001F, SG0000001V, SG0000004F]
sources: [NS14, Tem23, CP08, CP09, CP19, Har, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The open core in transcendence degree 4: rank one and an algebraic residue field

This section reports the forty-third research result. It finds the part of Conjecture 2.3.1, local uniformization in transcendence degree 4, that is still open after the theorems of the handbook. Each valuation of rank at least 2 of a function field of transcendence degree 4 has local uniformization, over each field of characteristic $p$ (Corollary 3.43.10). With the known case of a transcendental residue field, the open valuations are those of rank one with a residue field that is algebraic over $k$. The same argument reduces local uniformization in each transcendence degree $n$ to these valuations, if local uniformization holds in the transcendence degrees less than $n$ (Theorem 3.43.9). As a consequence, Conjecture 3.23.8 is true (Corollary 3.43.12). The section does not prove a new case of local uniformization of rank one, and local uniformization in transcendence degree 4 stays open.

### Motivation

A valuation $\nu$ of a function field $F/k$ of transcendence degree $n$ has three numbers: its rank, its rational rank $r$, and its residue transcendence degree $t = \operatorname{trdeg}_k \kappa_\nu$. By Volume 3, Proposition 1.2.5 and Theorem 2.1.5, the rank is at most $r$, and $r + t \le n$. In transcendence degree 3 the theorem of Cossart and Piltant gives local uniformization of each valuation, with no condition on the three numbers (Volume 3, Theorem 4.1.5). One step up, in transcendence degree 4, the handbook had three partial answers. If $t \ge 1$, the valuation has local uniformization (Theorem 3.35.2, item 3). Section 3.23 proves it for rank 2 and value group $\mathbb{Z}^2$ when the coarsening has a finitely generated residue field (Theorem 3.23.5), and it leaves the other valuations of this kind as Conjecture 3.23.8. Table 1 of Section 3.35 lists the valuations of rank 2 or 3 with $t = 0$ as rows with no method.

This section joins the first two answers. The coarsening $\nu_1$ of a valuation of rank at least 2 has a residue field of positive transcendence degree, so the first answer applies to $\nu_1$ with no condition of finite generation. A gluing lemma then passes from $\nu_1$ to $\nu$. The result is that rank at least 2 is never the obstruction in transcendence degree 4. What remains open is rank one with $t = 0$. If $k$ is algebraically closed, these are the valuations of rank one with residue field $k$.

The reduction to rank one is a theorem of Novacoski and Spivakovsky [NS14], and Temkin proves a height reduction theorem [Tem23] (Volume 5, Section 5.1, the part "Reduction to rank one"). The proof below is for function fields only. It works with local domains essentially of finite type over $k$, and it is direct. It shows which transcendence degrees and which ground fields each step uses.

### Setting

In this section $p$ is a prime number and $k$ is a field of characteristic $p$. We do not assume that $k$ is perfect. A function field $F/k$ is a finitely generated field extension of $k$, and $n = \operatorname{trdeg}_k F$. A valuation of $F/k$ is a valuation ring $\mathcal{O}_\nu$ of $F$ with $k \subseteq \mathcal{O}_\nu$. We write $\mathfrak{m}_\nu$ for its maximal ideal, $\kappa_\nu$ for its residue field, $\Gamma_\nu$ for its value group, and $t(\nu) = \operatorname{trdeg}_k \kappa_\nu$. By Volume 3, Corollary 2.1.6, the rank and the rational rank of $\nu$ are at most $n$, and $t(\nu) \le n$. The trivial valuation is $\mathcal{O}_\nu = F$. It has rank 0 and $t = n$.

An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $A \subseteq F$ with $\operatorname{Frac} A = F$. If $A \subseteq \mathcal{O}_\nu$, the center of $\nu$ on $A$ is the prime $\mathfrak{m}_\nu \cap A$. A local ring is *essentially of finite type* over $k$ if it is the localization of a finitely generated $k$-algebra at a prime ideal. If $R$ is a local domain with $R \subseteq \mathcal{O}_\nu$, then $\nu$ *dominates* $R$ if $\mathfrak{m}_\nu \cap R = \mathfrak{m}_R$.

We use local uniformization only in its affine form. By Volume 3, Proposition 4.1.6, the valuation $\nu$ has local uniformization if and only if for each finite set $Z \subseteq \mathcal{O}_\nu$ there is an affine model $A$ of $F/k$ with $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that the local ring $A_{\mathfrak{m}_\nu \cap A}$ is regular. This is also the form of the Lean library, `Singularity.HasLocalUniformization`. A valuation can have local uniformization over $k$ and over a larger field $k' \subseteq \mathcal{O}_\nu$, and these are two statements. We say "over $k'$" when we mean the second one.

The trivial valuation has local uniformization: for a finite set $Z \subseteq F$, take $A = k[Z, f_1, \dots, f_s]$ for generators $f_1, \dots, f_s$ of $F/k$. Then $\mathfrak{m}_\nu \cap A = 0$, and $A_0 = F$ is a field. If $n = 0$, then $F/k$ is finite, each valuation of $F/k$ is trivial (Volume 3, Corollary 2.1.6), and so each valuation has local uniformization.

**Definition 3.43.1 (the statements $\mathrm{LU}(p, m)$ and $\mathrm{Core}(p, m)$).** For $m \ge 0$, $\mathrm{LU}(p, m)$ is the statement: for each field $k$ of characteristic $p$ and each function field $F/k$ of transcendence degree $m$, each valuation of $F/k$ has local uniformization. $\mathrm{Core}(p, m)$ is the statement: for each such $k$ and $F/k$, each valuation $\nu$ of $F/k$ of rank one with $\kappa_\nu$ algebraic over $k$ has local uniformization.

Lean: `Singularity.LocalUniformizationInDim` (the statement $\mathrm{LU}(p, m)$). The statement $\mathrm{Core}(p, m)$ is not in Lean.

The field $k$ in $\mathrm{LU}(p, m)$ is each field of characteristic $p$, and it need not be perfect. This matters below, because Lemma 3.43.4 changes $k$ to a field $k(y_1, \dots, y_t)$, which is never perfect when $t \ge 1$. The statement $\mathrm{LU}(p, 0)$ is true, by the paragraph before the definition.

We use two dimension formulas.

**Lemma 3.43.2 (two dimension formulas).** Let $R$ be a local domain essentially of finite type over $k$ with fraction field $F$, and let $n = \operatorname{trdeg}_k F$.

1. (D1) $\dim R + \operatorname{trdeg}_k \kappa(R) = n$, where $\kappa(R)$ is the residue field of $R$.
2. (D2) For each prime ideal $P$ of $R$, $\operatorname{ht} P + \dim R/P = \dim R$.

This statement is not in Lean.

*Proof.* Write $R = C_Q$, where $C$ is a finitely generated $k$-domain with $\operatorname{Frac} C = F$ and $Q$ is a prime of $C$. By [Har, Chapter I, Theorem 1.8A], for a finitely generated $k$-domain $D$ we have $\dim D = \operatorname{trdeg}_k \operatorname{Frac} D$ and $\operatorname{ht} P_0 + \dim D/P_0 = \dim D$ for each prime $P_0$ of $D$. So $\dim R = \operatorname{ht} Q = n - \dim C/Q = n - \operatorname{trdeg}_k \kappa(Q)$, and $\kappa(Q) = \kappa(R)$. This is (D1), and it is the argument in the proof of Volume 3, Corollary 2.3.4. For (D2), write $P = P_0 R$ with $P_0 \subseteq Q$ a prime of $C$. Then $\operatorname{ht} P = \operatorname{ht} P_0 = n - \dim C/P_0$. The ring $R/P = (C/P_0)_{Q/P_0}$ is a local domain essentially of finite type over $k$ with fraction field $\kappa(P_0)$, so (D1) for it gives $\dim R/P = \dim C/P_0 - \dim C/Q$. The sum is $n - \dim C/Q = \dim R$. $\square$

We also use the theorem of Cossart and Piltant in the affine form. The book states it as Volume 3, Theorem 4.1.5, and explains the deduction from [CP19] in the text after that theorem. We write the deduction in full, because the proofs below need the affine form over fields that are not perfect.

**Lemma 3.43.3 (the affine form in transcendence degree at most 3).** Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $m \le 3$, and let $\nu$ be a valuation of $F/k$. Then $\nu$ has local uniformization. So $\mathrm{LU}(p, m)$ holds for $m \le 3$.

This statement is not in Lean. The Lean library states the case $m = 3$ as `Singularity.localUniformization_three` (the statement only), and it proves the cases $m \le 1$ as `Singularity.localUniformizationInDim_zero` and `Singularity.localUniformizationInDim_one`.

*Proof.* We use [CP19, Theorem 1.1] (Volume 6, Theorem 1.1.3): a reduced, separated, quasi-excellent Noetherian scheme $X$ of dimension at most 3 has a proper birational morphism $\pi \colon X' \to X$ with $X'$ regular that induces an isomorphism $\pi^{-1}(\operatorname{Reg} X) \to \operatorname{Reg} X$.

Let $Z \subseteq \mathcal{O}_\nu$ be finite. Choose generators $f_1, \dots, f_s$ of $F/k$ in $\mathcal{O}_\nu$; if $f \notin \mathcal{O}_\nu$, replace $f$ by $1/f$. Let $C = k[Z, f_1, \dots, f_s]$. Then $C$ is a finitely generated $k$-domain with $Z \subseteq C \subseteq \mathcal{O}_\nu$ and $\operatorname{Frac} C = F$. The scheme $X = \operatorname{Spec} C$ is integral and affine, so it is separated. It is of finite type over a field, so it is excellent, and $\dim X = m \le 3$. Let $\pi \colon X' \to X$ be as in the theorem.

Step 1: an integral component. The set $\operatorname{Reg} X$ is open, and it contains the generic point, so it is a nonempty open subset of an irreducible space. So $\operatorname{Reg} X$ and $\pi^{-1}(\operatorname{Reg} X)$ are irreducible. Let $X'_0$ be the connected component of $X'$ that contains $\pi^{-1}(\operatorname{Reg} X)$. It is open and closed in $X'$, because $X'$ is Noetherian. The local rings of $X'_0$ are regular, so they are domains, and a connected Noetherian scheme with this property is integral. The generic point of $X'_0$ lies in $\pi^{-1}(\operatorname{Reg} X)$, so it maps to the generic point of $X$, and the isomorphism over $\operatorname{Reg} X$ identifies the function field of $X'_0$ with $F$, compatibly with $C \subseteq F$. The restriction $\pi_0 \colon X'_0 \to X$ is proper, because it is a closed immersion followed by a proper morphism.

Step 2: the center. The inclusion $C \subseteq \mathcal{O}_\nu$ gives a morphism $\operatorname{Spec} \mathcal{O}_\nu \to X$, and the generic point gives a morphism $\operatorname{Spec} F \to X'_0$. Both composites $\operatorname{Spec} F \to X$ come from $C \subseteq F$, so the square commutes. By the valuative criterion of properness [Har, Chapter II, Theorem 4.7] there is a morphism $\operatorname{Spec} \mathcal{O}_\nu \to X'_0$ that makes both triangles commute. Let $\xi$ be the image of the closed point. This gives a local homomorphism $\mathcal{O}_{X'_0, \xi} \to \mathcal{O}_\nu$ that is compatible with the inclusions into $F$. So $\mathcal{O}_{X'_0, \xi} \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\xi = \mathfrak{m}_\nu \cap \mathcal{O}_{X'_0, \xi}$.

Step 3: the affine model. Choose an affine open set $U = \operatorname{Spec} A$ of $X'_0$ with $\xi \in U$. The morphism $\pi_0$ is of finite type and $X$ is of finite type over $k$, so $A$ is a finitely generated $k$-algebra. The scheme $X'_0$ is integral with function field $F$, so $A$ is a domain with $\operatorname{Frac} A = F$. Since $\xi \in U$, we have $A \subseteq \mathcal{O}_{X'_0, \xi} \subseteq \mathcal{O}_\nu$. The morphism $U \to X$ is given by a ring map $C \to A$, and this map is the inclusion inside $F$, because $\pi_0$ induces the identity on function fields. So $Z \subseteq C \subseteq A$. Finally $\mathfrak{m}_\nu \cap A = \mathfrak{m}_\xi \cap A$ is the prime of $\xi$ in $A$, so $A_{\mathfrak{m}_\nu \cap A} = \mathcal{O}_{X'_0, \xi}$, and this ring is regular because $X'_0$ is regular. $\square$

If $k$ is differentially finite over a perfect subfield, for example if $k$ is perfect or finitely generated over a perfect field, then [CP08, CP09] are enough for $m = 3$ (Volume 3, the text after Theorem 4.1.5). For an arbitrary field of characteristic $p$ we need [CP19]. In the proofs below, the ground fields are finitely generated over $k$. So if $k$ is perfect, each use of Lemma 3.43.3 can use [CP08, CP09] in place of [CP19].

### A transcendental residue field

**Lemma 3.43.4 (a transcendental residue field).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ with $t = t(\nu) \ge 1$. Then $\nu$ has local uniformization.

Status: a result of this project. The proof is new, and it is not yet in a journal.

Lean: `Singularity.hasLocalUniformization_of_trdeg_le_trdeg_residueField_add` (the form with a number $d$: if $\mathrm{LU}(p, m)$ holds for each $m \le d$, then each valuation with $n \le t + d$ has local uniformization; the lemma is the case $d = n - 1$). The change of the ground field in the proof is Volume 5, Lemma 1.4.2, which is in Lean as `Singularity.HasLocalUniformization.of_intermediateField`.

*Proof.* Since $t \le n$, the number $t$ is finite. Choose $y_1, \dots, y_t \in \mathcal{O}_\nu$ whose residues form a transcendence basis of $\kappa_\nu$ over $k$. The map $k \to \kappa_\nu$ is injective, and the residues are algebraically independent over $k$. So each nonzero polynomial $g \in k[y_1, \dots, y_t]$ has a nonzero residue, and $g$ is a unit of $\mathcal{O}_\nu$. Thus $y_1, \dots, y_t$ are algebraically independent over $k$, and the field $k' = k(y_1, \dots, y_t)$ lies in $\mathcal{O}_\nu$. The field $F$ is finitely generated over $k'$, and $\operatorname{trdeg}_{k'} F = n - t < n$. The field $k'$ has characteristic $p$, and $\nu$ is a valuation of $F/k'$. By $\mathrm{LU}(p, n - t)$, $\nu$ has local uniformization over $k'$. (Volume 5, Lemma 1.4.2, gives the same facts.)

Let $Z \subseteq \mathcal{O}_\nu$ be finite. Local uniformization over $k'$ gives an affine model $A'$ of $F/k'$ with $Z \subseteq A' \subseteq \mathcal{O}_\nu$ such that $A'_{\mathfrak{q}'}$ is regular, where $\mathfrak{q}' = \mathfrak{m}_\nu \cap A'$. Write $A' = k'[a_1, \dots, a_s]$ with $Z \subseteq \{a_1, \dots, a_s\}$. This is possible because $Z \subseteq A'$. Let $A = k[y_1, \dots, y_t, a_1, \dots, a_s]$ and $\mathfrak{q} = \mathfrak{m}_\nu \cap A$. Then $A$ is a finitely generated $k$-algebra, and $Z \subseteq A \subseteq \mathcal{O}_\nu$. Its fraction field contains $k'$ and the $a_i$, so $\operatorname{Frac} A = \operatorname{Frac} A' = F$. Let $S = k[y_1, \dots, y_t] \setminus \{0\}$. The elements of $S$ are units of $\mathcal{O}_\nu$, so $S \subseteq A \setminus \mathfrak{q}$. Also $S^{-1} A = k'[a_1, \dots, a_s] = A'$, and $S^{-1} \mathfrak{q} = \mathfrak{q}'$. So $A_{\mathfrak{q}} = (S^{-1} A)_{S^{-1}\mathfrak{q}} = A'_{\mathfrak{q}'}$, and this ring is regular. $\square$

The proof uses the hypothesis only for $m = n - t$. For $t \ge n - 2$ the lemma is Volume 5, Corollary 3.1.3, and for $n = 4$ it is the Remark after that corollary, which is Theorem 3.35.2, item 3. The field $k'$ is not perfect, even if $k$ is algebraically closed (Volume 5, the Remark after Lemma 1.4.2). So the lemma needs local uniformization in lower transcendence degree over fields that are not perfect. For $n = 4$ Lemma 3.43.3 gives this over each field.

### The gluing lemma

A valuation $\nu_1$ is a *coarsening* of $\nu$ if $\mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_1}$. Then $\mathfrak{m}_{\nu_1} \subseteq \mathfrak{m}_\nu$. Indeed, let $x \in \mathfrak{m}_{\nu_1}$. If $x \notin \mathcal{O}_\nu$, then $x^{-1} \in \mathfrak{m}_\nu \subseteq \mathcal{O}_{\nu_1}$, and $1 = x \cdot x^{-1} \in \mathfrak{m}_{\nu_1}$, which is false. If $x$ is a unit of $\mathcal{O}_\nu$, then it is a unit of $\mathcal{O}_{\nu_1}$, which is also false. So $x \in \mathfrak{m}_\nu$.

**Lemma 3.43.5 (gluing).** Let $R$ be a local domain essentially of finite type over $k$ with fraction field $F$, let $\nu$ be a valuation of $F/k$ that dominates $R$, let $\nu_1$ be a coarsening of $\nu$, and let $\mathfrak{p} = \mathfrak{m}_{\nu_1} \cap R$. Assume that $R_\mathfrak{p}$ and $R/\mathfrak{p}$ are regular. Then there are $y_1, \dots, y_r \in \mathfrak{p}$ and $a \in R \setminus \mathfrak{p}$ with $y_i/a \in \mathfrak{m}_\nu$ for each $i$, such that the ring
$$R' = B_{\mathfrak{m}_\nu \cap B}, \qquad B = R[y_1/a, \dots, y_r/a],$$
is regular. Also $R'_{\mathfrak{p}'} = R_\mathfrak{p}$ for $\mathfrak{p}' = \mathfrak{m}_{\nu_1} \cap R'$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

Lean: `Singularity.Algebra.isRegularLocalRing_of_gluing` (a weaker form: the commutative algebra of Steps 2 to 4 of the proof. Let $R \to S$ be a ring homomorphism to a Noetherian local ring $S$, and let $J$ be an ideal of $S$ in the maximal ideal with at most $r$ generators. If $R/\mathfrak{p}$ is regular, $\mathfrak{p}S \subset J$, the map $R \to S/J$ is surjective, and $\dim R/\mathfrak{p} + r \le \dim S$, then $J \cap R = \mathfrak{p}$, the ring $S$ is regular, and $\dim S = \dim R/\mathfrak{p} + r$). The construction of the ring $R'$, Step 1, the equality $\dim R' = \dim R$ of Step 3 and Step 5 are not in Lean.

*Proof.* Since $R \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_1}$, the set $\mathfrak{p}$ is a prime ideal of $R$. Let $r = \operatorname{ht} \mathfrak{p}$. If $r = 0$, then $\mathfrak{p} = 0$ and $R = R/\mathfrak{p}$ is regular, and the lemma holds with no $y_i$, with $a = 1$ and $R' = R$. Let $r \ge 1$. The ring $R_\mathfrak{p}$ is regular of dimension $r$, so its maximal ideal has $r$ generators. After multiplication by units we can take them in $\mathfrak{p}$. Call them $y_1, \dots, y_r$. Let $z_1, \dots, z_m$ generate the ideal $\mathfrak{p}$ of $R$. For each $j$ there are $c_{ji} \in R$ and $d_j \in R \setminus \mathfrak{p}$ with
$$d_j z_j = \sum_{i=1}^r c_{ji} y_i.$$
This equation holds in $R_\mathfrak{p}$, so it holds in $R$, because $R$ is a domain. Let $a = d_1 \cdots d_m$. Then $a \notin \mathfrak{p}$, because $\mathfrak{p}$ is prime.

Step 1: $y_i/a \in \mathfrak{m}_\nu$. We have $a \in \mathcal{O}_{\nu_1} \setminus \mathfrak{m}_{\nu_1}$, so $a$ is a unit of $\mathcal{O}_{\nu_1}$, and $y_i \in \mathfrak{m}_{\nu_1}$. So $y_i/a \in \mathfrak{m}_{\nu_1} \subseteq \mathfrak{m}_\nu$.

Step 2: the quotient by the new parameters. Let $y'_i = y_i/a$. We have $z_j = \sum_i c_{ji} (a/d_j) y'_i$, and $a/d_j = \prod_{l \ne j} d_l \in R$. So $\mathfrak{p} B \subseteq (y'_1, \dots, y'_r) B$. Write $(y')$ for this ideal. The map $R \to B/(y')B$ is onto, because $B = R[y']$ and each $y'_i$ maps to 0. Its kernel $I = (y')B \cap R$ contains $\mathfrak{p}$. Since $(y')B \subseteq \mathfrak{m}_\nu \cap B$, we have $I \subseteq \mathfrak{m}_\nu \cap R = \mathfrak{m}_R$. So $B/(y')B \cong R/I$ is a local ring. The prime $N = \mathfrak{m}_\nu \cap B$ contains $(y')B$, and $N \cap R = \mathfrak{m}_R$, so $N/(y')B$ is the maximal ideal of $R/I$. Localization is exact, so
$$R'/(y')R' = (B/(y')B)_N = R/I.$$
In particular $\mathfrak{p} \subseteq I \subseteq \mathfrak{m}_R$, and the residue field of $R'$ is the residue field of $R$.

Step 3: $I = \mathfrak{p}$. If $R = C_Q$ as in Lemma 3.43.2, then $B$ is a localization of $C[y_1/a, \dots, y_r/a]$, so $R'$ is a local domain essentially of finite type over $k$. Also $R \subseteq R' \subseteq F$, so $\operatorname{Frac} R' = F$. By (D1) for $R$ and for $R'$, and because the residue fields are equal, $\dim R' = \dim R$. The ideal $(y')R'$ has $r$ generators, so Volume 1, Lemma 1.1.4, applied $r$ times, gives $\dim R/I = \dim R'/(y')R' \ge \dim R' - r = \dim R - r$. By (D2), $\dim R - r = \dim R/\mathfrak{p}$. If $I \ne \mathfrak{p}$, then $I/\mathfrak{p}$ is a nonzero ideal of the Noetherian local domain $R/\mathfrak{p}$. Each prime that contains it is nonzero, so a chain of primes of $R/I$ extends by the prime $0$ of $R/\mathfrak{p}$, and $\dim R/I < \dim R/\mathfrak{p}$. This is a contradiction. So $I = \mathfrak{p}$.

Step 4: regularity. By Step 3, $R'/(y')R' = R/\mathfrak{p}$, and this ring is regular of dimension $e = \dim R - r$. Lift a regular system of parameters of $R/\mathfrak{p}$ to elements $w_1, \dots, w_e$ of $R$. The ideal $\mathfrak{m}_{R'}$ contains $(y')R'$, and $\mathfrak{m}_{R'}/(y')R'$ is the maximal ideal of $R/\mathfrak{p}$, which the images of the $w_j$ generate. So
$$\mathfrak{m}_{R'} = (y'_1, \dots, y'_r, w_1, \dots, w_e),$$
with $r + e = \dim R = \dim R'$ generators. By Volume 1, Definition 1.2.1, $R'$ is regular.

Step 5: the localization at the center of $\nu_1$. Let $P_B = \mathfrak{m}_{\nu_1} \cap B$. Since $\mathfrak{m}_{\nu_1} \subseteq \mathfrak{m}_\nu$, we have $P_B \subseteq N$, and $R'_{\mathfrak{p}'} = B_{P_B}$. Since $a \notin \mathfrak{p}$, we have $R \subseteq B \subseteq R_\mathfrak{p}$. The ring $R_\mathfrak{p}$ lies in $\mathcal{O}_{\nu_1}$, and $\mathfrak{m}_{\nu_1} \cap R_\mathfrak{p} = \mathfrak{p} R_\mathfrak{p}$. So an element of $B \setminus P_B$ is an element of $R_\mathfrak{p}$ that is not in $\mathfrak{p} R_\mathfrak{p}$, and it is a unit of $R_\mathfrak{p}$. This gives $B_{P_B} \subseteq R_\mathfrak{p}$. Conversely $R \setminus \mathfrak{p} \subseteq B \setminus P_B$, so $R_\mathfrak{p} \subseteq B_{P_B}$. Thus $R'_{\mathfrak{p}'} = R_\mathfrak{p}$. $\square$

The ring $B$ is a chart of the blowing up of $\operatorname{Spec} R$ with center $(a, y_1, \dots, y_r)$, and $R'$ is a local blowup in the sense that Section 3.23 uses before Theorem 3.23.5. The ring $R'$ need not be a subring of $R_\mathfrak{p}$: it inverts the elements of $B \setminus N$, and some of them can lie in $\mathfrak{p} R_\mathfrak{p}$. This is why Step 5 works with $B$ and not with $R'$. The proof does not use the rank of $\nu$ or of $\nu_1$, and it does not use that $k$ is perfect. Both hypotheses on $R$ are needed. Exercise 1 gives a ring where $R/\mathfrak{p}$ is regular and $R_\mathfrak{p}$ is not.

**Example 3.43.6 (the cone).** Let $R = (k[x, y, w]/(xy - w^2))_{(x, y, w)}$. This ring has dimension 2 and embedding dimension 3, so it is not regular. Its fraction field is $F = k(y, w)$, with $x = w^2/y$. Let $\nu$ be the monomial valuation of $F$ with values in $\mathbb{Z}^2$ with the lexicographic order and
$$\nu(w) = (1, 0), \qquad \nu(y) = (0, 1), \qquad \text{so } \nu(x) = (2, -1).$$
The values of the monomials $y^i w^j$ are $(j, i)$, and they are distinct, so $\nu$ is the minimum of the values of the terms. The elements $x$, $y$ and $w$ have positive values, so $\nu$ dominates $R$. Let $\nu_1$ be the coarsening given by the first coordinate. Then $\nu_1(w) = 1$, $\nu_1(y) = 0$ and $\nu_1(x) = 2$. An element of $R$ outside $(x, w)$ is $g + h$ with $g \in k[y]_{(y)}$ nonzero and $h \in (x, w)$, so it has $\nu_1$-value 0. So $\mathfrak{p} = \mathfrak{m}_{\nu_1} \cap R = (x, w)$.

1. $R/\mathfrak{p} = k[y]_{(y)}$ is regular of dimension 1. In $R_\mathfrak{p}$ the element $y$ is a unit and $x = w^2/y$, so $\mathfrak{p} R_\mathfrak{p} = (w)$, and $R_\mathfrak{p}$ is a discrete valuation ring. Here $r = 1$ and $y_1 = w$.
2. The generators of $\mathfrak{p}$ are $z_1 = x$ and $z_2 = w$, with $y \cdot x = w \cdot w$ and $1 \cdot w = 1 \cdot w$. So $d_1 = y$, $d_2 = 1$ and $a = y$. Step 1 holds: $\nu(w/y) = (1, -1) > 0$.
3. Let $w' = w/y$. Then $w = yw'$ and $x = w^2/y = yw'^2$, and $xy - w^2 = y^2 w'^2 - y^2 w'^2 = 0$. So $B = R[w'] = k[y, w']$ localized at the elements $g$ of $k[x, y, w]$ outside $(x, y, w)$. This is a localization of the polynomial ring $k[y, w']$.
4. In the variables $y, w'$ the monomials $y^i w'^j$ have the values $(j, i - j)$, and they are distinct. So $\nu$ is monomial in $y$ and $w'$, both values are positive, and the center of $\nu$ is $(y, w')$. So $R' = k[y, w']_{(y, w')}$. It is regular of dimension 2, with the regular system of parameters $(w', y)$, as in Step 4: $y'_1 = w'$ and $w_1 = y$.
5. $R'/(w') = k[y]_{(y)} = R/\mathfrak{p}$, as Step 3 says. The center of $\nu_1$ on $R'$ is $\mathfrak{p}' = (w')$, because $\nu_1(w') = 1$ and $\nu_1(y) = 0$. The ring $R'_{(w')}$ is the discrete valuation ring of $\nu_1$ on $k(y, w')$, and so is $R_\mathfrak{p}$. So $R'_{\mathfrak{p}'} = R_\mathfrak{p}$, as Step 5 says.

**Example 3.43.7 (dimension 3, with $r = 2$).** Let $R = (k[x, y, z, w]/(xy - zw))_{(x, y, z, w)}$. This ring has dimension 3. The element $xy - zw$ lies in the square of the maximal ideal, so the embedding dimension is 4, and $R$ is not regular at the closed point. Its fraction field is $F = k(y, z, w)$, with $x = zw/y$. Let $\mathfrak{p} = (x, z, w)$.

1. $R/\mathfrak{p} = k[y]_{(y)}$ is regular of dimension 1, so $\mathfrak{p}$ is prime, and $\operatorname{ht} \mathfrak{p} = 3 - 1 = 2$ by (D2). In $R_\mathfrak{p}$ the element $y$ is a unit and $x = zw/y$, so $\mathfrak{p} R_\mathfrak{p} = (z, w)$. This ideal has 2 generators and $\dim R_\mathfrak{p} = 2$, so $R_\mathfrak{p}$ is regular. Here $r = 2$, $y_1 = z$ and $y_2 = w$.
2. The valuation. Let $G = (\mathbb{Z} + \mathbb{Z}\sqrt 2) \times \mathbb{Z}$ with the lexicographic order, and let $\nu$ be the monomial valuation of $F$ with
$$\nu(z) = (1, 0), \qquad \nu(w) = (\sqrt 2, 0), \qquad \nu(y) = (0, 1), \qquad \text{so } \nu(x) = (1 + \sqrt 2, -1).$$
The monomials $y^i z^j w^l$ have the values $(j + l\sqrt 2, i)$, and these are distinct, so $\nu$ is a valuation of rank 2. The elements $x, y, z, w$ have positive values, so $\nu$ dominates $R$. Let $\nu_1$ be the coarsening given by the first coordinate. It has $\nu_1(y) = 0$ and positive values on $x$, $z$ and $w$. As in Example 3.43.6, an element of $R$ outside $\mathfrak{p}$ has $\nu_1$-value 0. So $\mathfrak{m}_{\nu_1} \cap R = \mathfrak{p}$.
3. The data of the proof. The generators of $\mathfrak{p}$ are $z_1 = x$, $z_2 = z$ and $z_3 = w$, with $y \cdot x = w \cdot z$. So $d_1 = y$, $d_2 = d_3 = 1$ and $a = y$. Step 1 holds: $\nu(z/y) = (1, -1) > 0$ and $\nu(w/y) = (\sqrt 2, -1) > 0$.
4. The blowing up. The center is $(a, y_1, y_2) = (y, z, w)$, and we use the chart of $y$. Let $z' = z/y$ and $w' = w/y$. Then
$$z = yz', \qquad w = yw', \qquad x = zw/y = yz'w',$$
and $xy - zw = y^2 z'w' - y^2 z'w' = 0$. So $B$ is a localization of the polynomial ring $k[y, z', w']$.
5. The monomials $y^i z'^j w'^l$ have the values $(j + l\sqrt 2, i - j - l)$, and they are distinct. So $\nu$ is monomial in $y, z', w'$, and all three values are positive. The center of $\nu$ is $(y, z', w')$, and
$$R' = k[y, z', w']_{(y, z', w')}.$$
This ring is regular of dimension $3 = \dim R$. Its regular system of parameters is $(z', w', y)$: the new parameters $y'_1 = z'$ and $y'_2 = w'$, and the lift $w_1 = y$ of the parameter of $R/\mathfrak{p}$.
6. $R'/(z', w') = k[y]_{(y)} = R/\mathfrak{p}$, as Step 3 says. The center of $\nu_1$ on $R'$ is $\mathfrak{p}' = (z', w')$. In $R'_{\mathfrak{p}'}$ the element $y$ is a unit, so $R'_{\mathfrak{p}'} = k[y, y^{-1}, z', w']_{(z', w')}$. Also $R[1/y] = k[y, y^{-1}, z, w]$, so $R_\mathfrak{p} = k[y, y^{-1}, z, w]_{(z, w)}$. Since $k[y, y^{-1}, z', w'] = k[y, y^{-1}, z, w]$ and $(z', w') = (z, w)$ in this ring, $R'_{\mathfrak{p}'} = R_\mathfrak{p}$, as Step 5 says.

### Rank at least two

**Proposition 3.43.8 (rank at least 2).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$ of rank at least 2. Then $\nu$ has local uniformization.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The preparation. By Volume 3, Corollary 2.1.6, the rank of $\nu$ is finite. So $\Gamma = \Gamma_\nu$ has finitely many convex subgroups, and it has a smallest nonzero convex subgroup $\Delta$. Each convex subgroup of $\Delta$ is convex in $\Gamma$, so $\Delta$ has rank 1, and $\Delta$ is archimedean by Volume 3, Lemma 1.2.6. Since the rank of $\nu$ is at least 2, $\Delta \ne \Gamma$. Let $\mathcal{O}_{\nu_1} = \{x \in F : \nu(x) \ge \delta \text{ for some } \delta \in \Delta\}$. By Volume 3, Lemma 2.3.2, this is a valuation ring of $F$ with $\mathcal{O}_\nu \subseteq \mathcal{O}_{\nu_1}$, its value group is $\Gamma/\Delta \ne 0$, and $\nu_1(x) = 0$ if and only if $\nu(x) \in \Delta$. Its residue field $\kappa_1$ carries the valuation $\bar\nu$ with valuation ring $\mathcal{O}_\nu/\mathfrak{m}_{\nu_1}$, value group $\Delta \ne 0$ and residue field $\kappa_\nu$. So $\mathcal{O}_\nu$ is the inverse image of $\mathcal{O}_{\bar\nu}$ in $\mathcal{O}_{\nu_1}$, and $\mathfrak{m}_\nu$ is the inverse image of $\mathfrak{m}_{\bar\nu}$. The image of $k^\times$ in $\kappa_1$ consists of units of $\mathcal{O}_{\bar\nu}$, so $\bar\nu$ is trivial on $k$. A valuation that is trivial on $k$ is trivial on each element that is algebraic over $k$. Since $\bar\nu$ is not trivial, $\kappa_1$ is not algebraic over $k$, and $t(\nu_1) \ge 1$. By Lemma 3.43.4, $\nu_1$ has local uniformization over $k$.

Let $Z \subseteq \mathcal{O}_\nu$ be finite. Choose $w \in \mathcal{O}_{\nu_1}$ whose residue in $\kappa_1$ has positive $\bar\nu$-value. Then $\nu_1(w) = 0$ and $\nu(w) = \bar\nu(\bar w) > 0$, so $w \in \mathfrak{m}_\nu \setminus \mathfrak{m}_{\nu_1}$ and $\nu(w) \in \Delta$. Choose a finite set $s_0 \subseteq \mathcal{O}_\nu$ that contains $Z$, $w$ and generators of $F/k$. Each $k$-algebra that contains $s_0$ has fraction field $F$.

Step (i): the ring at the center of $\nu_1$. Local uniformization of $\nu_1$ gives an affine model $A \subseteq \mathcal{O}_{\nu_1}$ with $s_0 \subseteq A$ such that $A_\mathfrak{q}$ is regular, where $\mathfrak{q} = \mathfrak{m}_{\nu_1} \cap A$. Write $A = k[s_0, c_1, \dots, c_l]$. The elements $c_i$ need not lie in $\mathcal{O}_\nu$. If $\nu_1(c_i) > 0$, then $c_i \in \mathfrak{m}_{\nu_1} \subseteq \mathfrak{m}_\nu$, and $c_i w^N \in \mathcal{O}_\nu$ for each $N \ge 0$. If $\nu_1(c_i) = 0$, then $\nu(c_i) \in \Delta$. Since $\Delta$ is archimedean and $\nu(w) > 0$ lies in $\Delta$, there is $N$ with $N \nu(w) \ge -\nu(c_i)$. Choose one $N$ for all $i$, and let $A_1 = k[s_0, c_1 w^N, \dots, c_l w^N]$. Then $A_1 \subseteq \mathcal{O}_\nu$ and $A_1 \subseteq A \subseteq A_1[1/w]$. Let $\mathfrak{q}_1 = \mathfrak{m}_{\nu_1} \cap A_1$. Since $w \notin \mathfrak{q}_1$, we have $A \subseteq (A_1)_{\mathfrak{q}_1}$. The maximal ideal of $(A_1)_{\mathfrak{q}_1}$ is $\mathfrak{m}_{\nu_1} \cap (A_1)_{\mathfrak{q}_1}$: if $x = b/u$ with $u \in A_1 \setminus \mathfrak{q}_1$ and $\nu_1(x) > 0$, then $\nu_1(b) > 0$ and $b \in \mathfrak{q}_1$. So an element of $A \setminus \mathfrak{q}$ lies in $(A_1)_{\mathfrak{q}_1}$, has $\nu_1$-value 0, and is a unit there. This gives $A_\mathfrak{q} \subseteq (A_1)_{\mathfrak{q}_1}$. Conversely $A_1 \subseteq A$ and $\mathfrak{q} \cap A_1 = \mathfrak{q}_1$, so $(A_1)_{\mathfrak{q}_1} \subseteq A_\mathfrak{q}$. Thus $(A_1)_{\mathfrak{q}_1} = A_\mathfrak{q}$, and this ring is regular. Let $R_1$ be the localization of $A_1$ at $\mathfrak{m}_\nu \cap A_1$, and let $\mathfrak{p}_1 = \mathfrak{m}_{\nu_1} \cap R_1$. Since $\mathfrak{q}_1 \subseteq \mathfrak{m}_\nu \cap A_1$, we have $(R_1)_{\mathfrak{p}_1} = (A_1)_{\mathfrak{q}_1}$, which is regular.

Step (ii): the ring $R_1/\mathfrak{p}_1$. Write $A_1 = k[s_1]$ with $s_1$ finite. The ideal $\mathfrak{q}_1$ is the kernel of the map $A_1 \to \kappa_1$, so $A_1/\mathfrak{q}_1 = k[\bar s_1]$, and $\kappa(\mathfrak{p}_1) = \operatorname{Frac} k[\bar s_1]$ is a function field over $k$. The ideal $\mathfrak{p}_1$ is not 0. Indeed, choose $f \in F$ with $\nu_1(f) > 0$, and write $f = g/h$ with $g, h \in A_1$; then $\nu_1(g) = \nu_1(f) + \nu_1(h) > 0$, so $0 \ne g \in \mathfrak{q}_1$. By (D1) for the local domain $(R_1)_{\mathfrak{p}_1}$, whose residue field is $\kappa(\mathfrak{p}_1)$, we get $\operatorname{trdeg}_k \kappa(\mathfrak{p}_1) = n - \operatorname{ht} \mathfrak{p}_1 \le n - 1$. The restriction of $\bar\nu$ to $\kappa(\mathfrak{p}_1)$ is a valuation of $\kappa(\mathfrak{p}_1)/k$. By the hypothesis $\mathrm{LU}(p, m)$ with $m = \operatorname{trdeg}_k \kappa(\mathfrak{p}_1)$, it has local uniformization over $k$. If $m = 0$, this is the true statement $\mathrm{LU}(p, 0)$. The set $\bar s_1$ lies in $\mathcal{O}_{\bar\nu}$, because $s_1 \subseteq \mathcal{O}_\nu$. So there is an affine model $\bar A$ of $\kappa(\mathfrak{p}_1)/k$ with $\bar s_1 \subseteq \bar A \subseteq \mathcal{O}_{\bar\nu}$ whose localization at $\mathfrak{m}_{\bar\nu} \cap \bar A$ is regular. Write $\bar A = k[\bar s_1, \bar c_1, \dots, \bar c_e]$, and write $\bar c_i = \bar g_i/\bar h$ with $g_i, h \in A_1$ and $h \notin \mathfrak{q}_1$. The element $g_i/h$ lies in $\mathcal{O}_{\nu_1}$, and its residue is $\bar c_i \in \mathcal{O}_{\bar\nu}$. So $g_i/h \in \mathcal{O}_\nu$. Let $A_2 = A_1[g_1/h, \dots, g_e/h]$, let $\mathfrak{q}_2 = \mathfrak{m}_{\nu_1} \cap A_2$, let $R_2$ be the localization of $A_2$ at $\mathfrak{m}_\nu \cap A_2$, and let $\mathfrak{p}_2 = \mathfrak{m}_{\nu_1} \cap R_2$. Since $h \notin \mathfrak{q}_1$, we have $A_1 \subseteq A_2 \subseteq (A_1)_{\mathfrak{q}_1}$. The argument of Step (i) gives $(A_2)_{\mathfrak{q}_2} = (A_1)_{\mathfrak{q}_1}$, so $(R_2)_{\mathfrak{p}_2} = (R_1)_{\mathfrak{p}_1}$, and this ring is regular. The image of $A_2$ in $\kappa_1$ is $\bar A$, and the kernel is $\mathfrak{q}_2$, so $A_2/\mathfrak{q}_2 = \bar A$. For $x \in A_2$ we have $x \in \mathfrak{m}_\nu$ if and only if its residue lies in $\mathfrak{m}_{\bar\nu}$: if $\nu_1(x) > 0$, the residue is 0, and if $\nu_1(x) = 0$, then $\nu(x) = \bar\nu(\bar x)$. So the image of $\mathfrak{m}_\nu \cap A_2$ in $\bar A$ is $\mathfrak{m}_{\bar\nu} \cap \bar A$, and $R_2/\mathfrak{p}_2 = \bar A_{\mathfrak{m}_{\bar\nu} \cap \bar A}$. This ring is regular.

Step (iii): the gluing. The ring $R_2$ is a local domain essentially of finite type over $k$ with fraction field $F$, the valuation $\nu$ dominates it, $\mathfrak{p}_2$ is the center of $\nu_1$ on it, and $(R_2)_{\mathfrak{p}_2}$ and $R_2/\mathfrak{p}_2$ are regular. Lemma 3.43.5 gives $y_1, \dots, y_r, a \in R_2$ with $y_i/a \in \mathfrak{m}_\nu$ and the regular ring $R' = B_{\mathfrak{m}_\nu \cap B}$, with $B = R_2[y_1/a, \dots, y_r/a]$. Write $y_i = y_i^0/u$ and $a = a^0/u$ with $y_i^0, a^0, u \in A_2$ and $u \notin \mathfrak{m}_\nu$. Let $A' = A_2[y_1^0/a^0, \dots, y_r^0/a^0]$. Then $A'$ is a finitely generated $k$-algebra, $\operatorname{Frac} A' = F$, and $Z \subseteq A_2 \subseteq A' \subseteq \mathcal{O}_\nu$, because $y_i^0/a^0 = y_i/a \in \mathfrak{m}_\nu$. Let $T = A_2 \setminus \mathfrak{m}_\nu$. Then $T^{-1} A' = R_2[y_1/a, \dots, y_r/a] = B$, and $T$ does not meet $\mathfrak{m}_\nu \cap A'$. So $A'_{\mathfrak{m}_\nu \cap A'} = B_{\mathfrak{m}_\nu \cap B} = R'$, and this ring is regular. So $A'$ is the affine model for $Z$. $\square$

The proof uses the hypothesis twice. Lemma 3.43.4 for $\nu_1$ uses $\mathrm{LU}(p, n - t(\nu_1))$ over the field $k(y_1, \dots, y_{t(\nu_1)})$, and Step (ii) uses $\mathrm{LU}(p, m)$ with $m \le n - 1$ over $k$. It does not use that $\bar\nu$ has rank one, except to find $w$ and $N$ in Step (i).

The relation to Theorem 3.23.5 is as follows. Theorem 3.23.5 is the case $n = 4$, $k$ algebraically closed and $\Gamma \cong \mathbb{Z}^2$ with residue field $k$, and it assumes that $v_1$ has local uniformization. Its proof follows the proof of Novacoski and Spivakovsky [NS14, Theorem 1.1] through local blowups. Proposition 3.43.8 has no hypothesis on the coarsening, because Lemma 3.43.4 gives local uniformization of $\nu_1$, and no hypothesis on the value group, the rank or the field $k$. The reduction of local uniformization to rank one is the theorem of Novacoski and Spivakovsky [NS14], and also follows from the height reduction of Temkin [Tem23]. The proof here is only for function fields. It works with local domains essentially of finite type over $k$, and it is direct.

### The reduction theorem

**Theorem 3.43.9 (the reduction to rank one with an algebraic residue field).** Let $n \ge 1$, and assume $\mathrm{LU}(p, m)$ for each $m < n$. Then $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{Core}(p, n)$ holds.

Status: a result of this project. The proof is new, and it is not yet in a journal.

Lean: `Singularity.localUniformizationInDim_iff_zeroDimensional` (a weaker form: the right side is local uniformization of each valuation with $t = 0$, of each rank). The step from rank at least 2 to rank one, Proposition 3.43.8, is not in Lean.

*Proof.* $\mathrm{LU}(p, n)$ implies $\mathrm{Core}(p, n)$, because $\mathrm{Core}(p, n)$ is a special case. Conversely, assume $\mathrm{Core}(p, n)$, and let $\nu$ be a valuation of a function field $F/k$ of transcendence degree $n$ over a field $k$ of characteristic $p$. There are three cases.

1. The rank of $\nu$ is at least 2. Then Proposition 3.43.8 applies.
2. $t(\nu) \ge 1$. Then Lemma 3.43.4 applies. This case contains the trivial valuation, which has rank 0 and $t = n \ge 1$.
3. Otherwise $\nu$ has rank one and $t(\nu) = 0$, that is, $\kappa_\nu$ is algebraic over $k$. Then $\mathrm{Core}(p, n)$ applies.

So $\nu$ has local uniformization. $\square$

**Corollary 3.43.10 (transcendence degree 4).** Let $k$ be a field of characteristic $p$, and let $F/k$ be a function field of transcendence degree 4. Each valuation $\nu$ of $F/k$ of rank at least 2, and each valuation with $t(\nu) \ge 1$, has local uniformization. So $\mathrm{LU}(p, 4)$ is equivalent to $\mathrm{Core}(p, 4)$.

Lean: `Singularity.localUniformizationFour_iff_zeroDimensional` (the equivalence in the weaker form of the Lean line of Theorem 3.43.9, for all primes $p$ together, with local uniformization in transcendence degrees 2 and 3 as hypotheses). The statement on rank at least 2 is not in Lean.

*Proof.* By Lemma 3.43.3, $\mathrm{LU}(p, m)$ holds for each $m \le 3$. Apply Proposition 3.43.8 and Lemma 3.43.4 with $n = 4$, and Theorem 3.43.9 with $n = 4$. $\square$

The proof uses Lemma 3.43.3 over $k$ and over the fields $k(y_1, \dots, y_t)$ with $t \le 3$. These fields are finitely generated over $k$. If $k$ is perfect, they are differentially finite over $k$, and [CP08, CP09] are enough. If $k$ is not perfect, and not differentially finite over a perfect subfield, the proof needs [CP19, Theorem 1.1].

**Corollary 3.43.11 (all transcendence degrees).** $\mathrm{LU}(p, n)$ holds for all $n \ge 0$ if and only if $\mathrm{Core}(p, n)$ holds for all $n \ge 1$.

This statement is not in Lean.

*Proof.* One direction is clear. For the other, we show $\mathrm{LU}(p, n)$ by induction on $n$. The case $n = 0$ is true, by the paragraph before Definition 3.43.1. If $n \ge 1$ and $\mathrm{LU}(p, m)$ holds for each $m < n$, then $\mathrm{Core}(p, n)$ and Theorem 3.43.9 give $\mathrm{LU}(p, n)$. $\square$

In both directions the statements are over all fields of characteristic $p$. Corollary 3.43.11 is the reduction to rank one of [NS14, Tem23] (Theorem 3.35.2, item 7), for function fields, with the extra condition that the residue field is algebraic.

### Consequence for Section 3.23

**Corollary 3.43.12 (Conjecture 3.23.8 is true).** In the setting of Section 3.23, let $\nu = v_1 \circ \bar v$ have rank 2, and let $d = \operatorname{trdeg}_k \kappa \in \{1, 2, 3\}$, with no condition on $\kappa$. Then $v_1$ has local uniformization, and so has $\nu$.

This statement is not in Lean.

*Proof.* The valuation $v_1$ is a valuation of the function field $F/k$ of transcendence degree 4 with $t(v_1) = d \ge 1$. So it has local uniformization by Lemma 3.43.4 with $n = 4$ and Lemma 3.43.3. Then $\nu$ has local uniformization by Theorem 3.23.5, or directly by Corollary 3.43.10. $\square$

Theorem 3.35.2, item 3, has no hypothesis of finite generation on the residue field. So Corollary 3.43.12 also follows from that item and Theorem 3.23.5. The step that Section 3.23 did not take is the remark that the coarsening $v_1$ has a transcendental residue field.

### The ground field

**Remark 3.43.13 (the ground field).** Lemma 3.43.4 changes the ground field to $k(y_1, \dots, y_t)$, and Proposition 3.43.8 uses Lemma 3.43.4 for the coarsening. The valuations that remain in Theorem 3.43.9, of rank one with $t = 0$, stay over the given field $k$. So for function fields over an algebraically closed field $k$ the open part of Conjecture 2.3.1 is the class of valuations of rank one with residue field $k$. In Corollary 3.43.11 the fields are all fields of characteristic $p$. We do not claim a reduction from a perfect field to its algebraic closure. A finite extension of the constants is a finite extension of $F$, and we know no argument that moves local uniformization down along a finite extension of $F$. Such a descent would prove local uniformization in general, because local uniformization holds after a finite extension of $F$ [KK09] (Theorem 3.35.2, item 5).

### What this section does not prove

- It does not prove local uniformization or resolution of singularities in characteristic $p$ and transcendence degree 4 or more. Conjecture 2.3.1 is open, and patching in dimension 4 (Conjecture 2.3.2) is open.
- It does not prove $\mathrm{Core}(p, 4)$ or any new case of it. The valuations of rank one with an algebraic residue field are open, apart from the classes of Theorem 3.35.2, items 1 and 5, and the classes in Table 1 of Section 3.35.
- In transcendence degree $n \ge 5$ it proves local uniformization only for $t \ge n - 3$ (Exercise 3). Theorem 3.43.9 in degree $n$ needs $\mathrm{LU}(p, m)$ for each $m < n$, and $\mathrm{LU}(p, 4)$ is open.
- It does not reduce the problem over a perfect field to the problem over its algebraic closure (Remark 3.43.13).
- It does not give local monomialization or an embedded form of local uniformization.
- Proposition 3.43.8 is not in Lean, and the gluing lemma is in Lean only in the form of its Lean line, without the valuation. The Lean library has only the forms that the Lean lines of Lemmas 3.43.4 and 3.43.5, Theorem 3.43.9 and Corollary 3.43.10 name.

### Exercises

1. Let $R = (k[x, y, z, w]/(xy - zw))_{(x, y, z, w)}$ and $\mathfrak{p} = (x, z)$. Show that $R/\mathfrak{p} = k[y, w]_{(y, w)}$, that $R_\mathfrak{p}$ is a discrete valuation ring with parameter $z$, and that $\operatorname{ht}\mathfrak{p} = 1$. Let $\nu$ be the monomial valuation of $k(y, z, w)$ with values in $\mathbb{Z} \times (\mathbb{Z} + \mathbb{Z}\sqrt 2)$, lexicographic, and $\nu(z) = (1, 0)$, $\nu(y) = (0, 1)$, $\nu(w) = (0, \sqrt 2)$. Show that the center of the first coordinate on $R$ is $\mathfrak{p}$, follow Lemma 3.43.5 with $a = y$, and show that $R' = k[y, w, z']_{(y, w, z')}$ with $z' = z/y$. Then let $R$ be the Whitney umbrella $(k[x, y, z]/(z^2 - x^2 y))_{(x, y, z)}$ and $\mathfrak{p} = (x, z)$, and show that $R/\mathfrak{p}$ is regular but $R_\mathfrak{p}$ is not, since $z/x$ is integral over $R_\mathfrak{p}$ and not in it.
2. Let $F/k$ be a finite extension. Show that each valuation of $F/k$ is trivial, and that the ring $k[Z, f_1, \dots, f_s]$ of the paragraph before Definition 3.43.1 is a field. Deduce $\mathrm{LU}(p, 0)$.
3. Show that the proof of Lemma 3.43.4 uses $\mathrm{LU}(p, m)$ only for $m = n - t$. Deduce from Lemma 3.43.3 that each valuation of a function field of transcendence degree $n$ with $t \ge n - 3$ has local uniformization, over each field of characteristic $p$.
4. Let $F/k$ have transcendence degree 2, and let $\nu$ be a valuation of rank 2. Show with Volume 3, Theorem 2.1.5, that $\nu$ has rational rank 2 and $t(\nu) = 0$, and that its coarsening $\nu_1$ of Proposition 3.43.8 has value group $\mathbb{Z}$ and $t(\nu_1) = 1$. Use Volume 3, Corollary 2.2.4, to show that $\kappa_{\nu_1}$ is finitely generated over $k$.

### Status

Lemmas 3.43.4 and 3.43.5, Proposition 3.43.8 and Theorem 3.43.9 are proved here, from the cited theorems and from the handbook. Corollaries 3.43.10 to 3.43.12 follow from them. Lemma 3.43.2 is the dimension theory of [Har], and Lemma 3.43.3 is the deduction of the affine form from [CP19, Theorem 1.1], which the handbook already states after Volume 3, Theorem 4.1.5; we write it in full. Examples 3.43.6 and 3.43.7 are computed by hand. Conjecture 3.23.8 is now proved (Corollary 3.43.12), and Section 3.23 says so. Lemma 3.43.4 is in Lean, the commutative algebra of Lemma 3.43.5 is in Lean, and Theorem 3.43.9 and Corollary 3.43.10 are in Lean in a weaker form, without the condition of rank one. The other new statements are not in Lean, and the map has no nodes for the new statements yet. An outside expert has not yet read the result.

### Notes and references

The reduction of local uniformization to valuations of rank one is due to Novacoski and Spivakovsky [NS14]. The statement in transcendence degree 4, Corollary 3.43.10, is possibly known to experts, but we found no published statement of it. We do not claim that Proposition 3.43.8 is a new theorem: it is a form of the theorem of [NS14] for function fields. The status label on it refers to the direct proof. The case $t \ge 1$ in transcendence degree 4 is the Remark after Volume 5, Corollary 3.1.3, and the change of the ground field is Volume 5, Lemma 1.4.2.

- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used for the comparison with Theorem 3.23.5, which uses the proof of [NS14, Theorem 1.1]. No proof of this section uses it.
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160. Used only for the comparison after Proposition 3.43.8 and Corollary 3.43.11.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868. Used: Theorem 1.1 (Volume 6, Theorem 1.1.3), for a reduced, separated, quasi-excellent Noetherian scheme of dimension at most 3, in the proof of Lemma 3.43.3.
- [CP08, CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I and II, J. Algebra 320 (2008), 1051-1082, and 321 (2009), 1836-1976. Enough in place of [CP19] when the ground field is differentially finite over a perfect subfield.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 1.8A, for Lemma 3.43.2, and Chapter II, Theorem 4.7, the valuative criterion, in Lemma 3.43.3.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used only in Remark 3.43.13.
