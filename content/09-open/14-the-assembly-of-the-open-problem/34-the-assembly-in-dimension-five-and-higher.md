---
title: "What the assembly gives in dimension five and higher"
nodes: []
sources: [Lip78, CP08, CP09, CP19, KK09, Cut20, Tem13, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---

## What the assembly gives in dimension five and higher

Sections 14.7 and 14.11 run the assembly in each dimension $n \ge 4$. Theorem 14.7.5 needs the kernels $\mathrm{K2}_m(p)$, $\mathrm{K3}_m(p)$ and $\mathrm{G}_m(p)$ for each $m$ from 4 to $n$, and $\mathrm{Patch}(p, n)$. This section asks three questions on dimension $n \ge 5$. Where do the proofs use the number 4? Is there a one-step form "dimension $n - 1$ and the kernels of dimension $n$ give dimension $n$"? Which valuations of a function field of transcendence degree 5 does the written text not reach? We find the following.

1. Each valuation of a function field of transcendence degree $n$ over each field of characteristic $p$ has local uniformization with no open input if $r + d = n$, if $d \ge n - 3$, or if its rank is at least $n - 2$ (Proposition 14.34.3). The last class is new in this text: for $n = 5$ it contains each valuation of rank at least 3. It uses only the theorems of Lipman and of Cossart and Piltant in dimension at most 3, through the one-valuation form of the two arrows (Lemma 14.34.2).
2. In dimension 5 the Abhyankar inequality allows 36 types $(\rho, r, d)$. Exactly 10 of them are not reached with no open input: $(1, r, 0)$ for $1 \le r \le 4$, $(1, r, 1)$ for $1 \le r \le 3$, and $(2, r, 0)$ for $2 \le r \le 4$ (Theorem 14.34.5). In dimension 4 the same count gives 3 types of 21. The types $(1, r, 1)$, and the types $(2, r, 0)$ with $d(\nu_1) = 1$, need a cell of dimension 4 over the field $k(y_1)$, which is not perfect. So they need more than $\mathrm{LU}^{\mathrm{ac}}(p, 4)$.
3. Given Layer I in dimension $n - 1$, the statement $\mathrm{Res}(p, n)$ is equivalent to $\mathrm{K2}_n(p)$, $\mathrm{K3}_n(p)$, $\mathrm{G}_n(p)$ and $\mathrm{Patch}(p, n)$ together (Theorem 14.34.7). So $\mathrm{Res}(p, n)$ is equivalent to $\mathrm{Res}(p, n - 1)$ and these four statements (Corollary 14.34.8). This is the exact one-step form. It is not an induction that runs by itself, because no statement of dimension $n$ in it is known to follow from dimension $n - 1$ (Remark 14.34.11).
4. The audit of Remark 14.34.9 lists each target and kernel with the place where it uses $n = 4$. The open part that grows with $n$ is $\mathrm{K3}_n$, with $2n - 5$ parts, and the lower levels $\mathrm{LU}(p, j)$ with $4 \le j < n$.

### The setting

We keep the setting of Sections 14.7 and 14.11. $\mathrm{Res}(p, n)$ is Definition 2.5.1. Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$ are those of Definition 14.1.2. $\mathrm{LU}(p, m)$ is Definition 13.1.1, and $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and the cells are those of Definition 14.3.1. The kernels $\mathrm{K2}_m$ and $\mathrm{K3}_m$ are Definition 14.7.1, $\mathrm{G}_m(p)$ is Definition 14.5.2, and the parts of a cell are Definition 14.11.1. For a valuation $\nu$ of a function field $F/k$ we write $\rho$ for its rank, $\Gamma$ for its value group, $r = \operatorname{rr}\Gamma$, $\kappa_\nu$ for its residue field and $d = \operatorname{trdeg}_k \kappa_\nu$. If $\rho \ge 2$, then $\Delta$ is the smallest nonzero convex subgroup of $\Gamma$, $\nu_1$ is the coarsening along $\Delta$ with residue field $\kappa_1$, $\bar\nu$ is the residue valuation of $\kappa_1$, and $d_1 = d(\nu_1) = \operatorname{trdeg}_k \kappa_1$ (Section 13.3). By Theorem 13.3.9, $\nu_1$ has rank $\rho - 1$ and value group $\Gamma/\Delta$, $\bar\nu$ has rank one, value group $\Delta$ and residue field $\kappa_\nu$, $r = \operatorname{rr}\Delta + \operatorname{rr}(\Gamma/\Delta)$, and $1 \le \operatorname{rr}\Delta + d \le d_1 \le n - 1$.

The status words are those of the chapter. "Elementary, given X" means a short argument from the cited statements. "A result of this project with cited input" means a proof written here that rests on cited theorems. No statement of this section proves $\mathrm{Res}(p, 4)$, $\mathrm{K3}$, $\mathrm{G}$, $\mathrm{P}$, Target T0, or any case of $\mathrm{Res}(p, n)$ with $n \ge 4$.

### The types of a valuation

**Definition 14.34.1 (the type of a valuation).** Let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$. The *type* of $\nu$ is the triple $(\rho, r, d)$. A triple is *allowed in dimension $n$* if it is $(0, 0, n)$, or if $1 \le \rho \le r$ and $0 \le d \le n - r$.

Status: a definition. By the Abhyankar inequality (Proposition 13.1.3), the type of each valuation is allowed. The trivial valuation has the type $(0, 0, n)$, and a nontrivial valuation has $\rho \ge 1$, so $r \ge 1$. We do not claim that each allowed triple is the type of a valuation. The number of allowed triples is $1 + \sum_{r=1}^{n} r(n + 1 - r)$. It is 21 for $n = 4$ and 36 for $n = 5$.

Lean: this definition is not in Lean.

### The two arrows for one valuation

Propositions 14.3.3 and 14.3.4 assume $\mathrm{LU}(p, m)$ for each $m < n$. Their proofs use this hypothesis for a few valuations only. The lemma names them.

**Lemma 14.34.2 (the one-valuation form of the two arrows).** Let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$.

1. Arrow (b). Let $d \ge 1$. Let $y_1, \dots, y_d \in \mathcal{O}_\nu$ have residues that form a transcendence basis of $\kappa_\nu$ over $k$, and let $k' = k(y_1, \dots, y_d)$. Then $\nu$ is a valuation of $F/k'$ of the type $(\rho, r, 0)$ in transcendence degree $n - d$. If $\nu$ has local uniformization as a valuation of $F/k'$, then $\nu$ has local uniformization.
2. Arrow (a). Let $\rho \ge 2$. Assume that $\nu_1$ has local uniformization, and that for each field $L$ with $k \subseteq L \subseteq \kappa_1$ and $L$ finitely generated over $k$, the restriction of $\bar\nu$ to $L$ has local uniformization as a valuation of $L/k$. Then $\nu$ has local uniformization.
3. In part 2, apply part 1 to $\nu_1$, with $d_1$ in place of $d$ and a field $k_1 = k(y_1, \dots, y_{d_1})$. Then $\nu_1$ is a valuation of $F/k_1$ of the type $(\rho - 1, \operatorname{rr}(\Gamma/\Delta), 0)$ in transcendence degree $n - d_1$. Each field $L$ of part 2 has $\operatorname{trdeg}_k L \le d_1$. If $\operatorname{trdeg}_k L = d_1$, then the restriction of $\bar\nu$ to $L$ has the type $(1, \operatorname{rr}\Delta, d)$ in transcendence degree $d_1$.

Status: elementary, given the proofs of Corollary 13.4.6 and Proposition 13.5.5, Proposition 13.4.4, Lemma 13.4.2, Theorem 13.3.9 and Volume 3, Corollary 2.1.3.

Lean: this statement is not in Lean in this form. The step of part 1 is the change of the ground field in `Singularity.hasLocalUniformization_of_trdeg_le_trdeg_residueField_add`, and the steps of part 2 are `Singularity.T6RankReduction.exists_isRegularLocalRing_center_coarsening` and `Singularity.T6RankReduction.exists_regular_quotient`.

*Proof.* Part 1. Proposition 13.4.4 gives the invariants over $k'$: the rank and the rational rank do not change, the transcendence degree is $n - d$, and $d' = 0$. Lemma 13.4.2 with $k'' = k'$ moves local uniformization from $k'$ to $k$. This is the proof of Theorem 13.4.5, where the hypothesis on $\mathrm{LU}(p, n - d)$ is used only for $\nu$ over $k'$.

Part 2. The proof of Proposition 13.5.5 has three steps. Step (i) uses only local uniformization of $\nu_1$. Step (ii) uses local uniformization of the restriction of $\bar\nu$ to the field $L = \operatorname{Frac}(A_1/\mathfrak{q}_1)$. This field lies in $\kappa_1$, contains $k$, and is finitely generated over $k$. Step (iii) is the gluing of Lemma 13.5.2, and it uses no local uniformization. So the proof gives local uniformization of $\nu$ under the assumptions of part 2.

Part 3. By Theorem 13.3.9, part 1, $\nu_1$ has rank $\rho - 1$ and value group $\Gamma/\Delta$, and $d_1 \ge 1$ by part 4. Part 1 applied to $\nu_1$ gives the type over $k_1$. Each $L$ lies in $\kappa_1$, so $\operatorname{trdeg}_k L \le d_1$. Let $\operatorname{trdeg}_k L = d_1$. Then $\kappa_1$ is algebraic over $L$. Write $w$ for the restriction of $\bar\nu$ to $L$. By Volume 3, Corollary 2.1.3, $\Delta/\Gamma_w$ is a torsion group and $\kappa_\nu$ is algebraic over $\kappa_w$. So $\operatorname{rr}\Gamma_w = \operatorname{rr}\Delta$ and $\operatorname{trdeg}_k \kappa_w = d$. The group $\Delta$ is archimedean and nonzero, so $\operatorname{rr}\Delta \ge 1$, and $\Gamma_w$ is a nonzero subgroup of $\Delta$. So $w$ has rank one. $\square$

### What holds in each dimension with no open input

**Proposition 14.34.3 (three classes with no open input).** Let $p$ be a prime, let $n \ge 0$, let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/k$. Then $\nu$ has local uniformization in each of these cases.

1. $r + d = n$.
2. $d \ge n - 3$.
3. $\rho \ge n - 2$.

Status: a result of this project with cited input. Part 1 is the theorem of Cutkosky on Abhyankar valuations, [Cut20, Theorem 1.1] (Volume 3, Theorem 4.2.1, and Remark 14.7.11, part 1). Parts 2 and 3 use (C1) and (C2), that is $\mathrm{LU}(p, m)$ for $m \le 3$ over each field (Proposition 14.3.5), and the arrows (R1) and (R2) in the form of Lemma 14.34.2. For $n = 4$, parts 2 and 3 are the cases $d \ge 1$ and $\rho \ge 2$ of Proposition 13.6.8. For $n \ge 5$, part 3 is new in this text.

Lean: this statement is not in Lean.

*Proof.* Part 1. A valuation with $r + d = n$ is an Abhyankar valuation, and [Cut20, Theorem 1.1] gives local uniformization over each field.

Part 2. Theorem 13.4.5 with $e = 3$ applies, because $n \le d + 3$, and its hypothesis $\mathrm{LU}(p, m)$ for $m \le 3$ is Proposition 14.3.5.

Part 3. We use induction on $n$, over all fields of characteristic $p$ at the same time. For $n \le 3$, Proposition 14.3.5 gives the claim. Let $n \ge 4$ and $\rho \ge n - 2$, and assume part 3 for each transcendence degree less than $n$. Then $\rho \ge 2$. The valuation $\nu_1$ has rank $\rho - 1$, so $\operatorname{rr}(\Gamma/\Delta) \ge \rho - 1 \ge n - 3$ by the Abhyankar inequality for $\nu_1$. The same inequality gives $\operatorname{rr}(\Gamma/\Delta) + d_1 \le n$, so $d_1 \le 3$. By Lemma 14.34.2, part 3, $\nu_1$ is a valuation of $F/k_1$ of rank $\rho - 1$ in transcendence degree $n' = n - d_1 < n$. Since $d_1 \ge 1$, we have $\rho - 1 \ge n - 3 \ge n' - 2$. By the induction hypothesis over $k_1$, $\nu_1$ has local uniformization over $k_1$, and by Lemma 14.34.2, part 1, it has local uniformization over $k$. Each field $L$ of Lemma 14.34.2, part 2, has $\operatorname{trdeg}_k L \le d_1 \le 3$, so Proposition 14.3.5 gives local uniformization of the restriction of $\bar\nu$ to $L$. Lemma 14.34.2, part 2, gives local uniformization of $\nu$. $\square$

### Dimension five

**Proposition 14.34.4 (the valuations of rank two in dimension five).** Let $p$ be a prime, let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree 5, and let $\nu$ be a valuation of $F/k$ of rank 2.

1. If $d \ge 1$, then $\nu$ has local uniformization.
2. Let $d = 0$ and $r \le 4$. Then $2 \le r$, and $1 \le d_1 \le 4$.
    - If $d_1 \in \{2, 3\}$, then $\nu$ has local uniformization.
    - If $d_1 = 1$, then $\operatorname{rr}\Delta = 1$, and $\nu_1$ is a valuation in the cell $(r - 1, 5 - r)$ of $F/k_1$, of transcendence degree 4. If $\nu_1$ has local uniformization as a valuation of $F/k_1$, then $\nu$ has local uniformization.
    - If $d_1 = 4$, then $\operatorname{rr}(\Gamma/\Delta) = 1$ and $\operatorname{rr}\Delta = r - 1$. For each field $L$ of Lemma 14.34.2, part 2, with $\operatorname{trdeg}_k L = 4$, the restriction of $\bar\nu$ to $L$ is a valuation in the cell $(r - 1, 5 - r)$ of $L/k$. If each such restriction has local uniformization, then $\nu$ has local uniformization.

Status: a result of this project with cited input: (C1), (C2) and [Cut20, Theorem 1.1] through Proposition 14.34.3, and Lemma 14.34.2.

Lean: this statement is not in Lean.

*Proof.* Part 1. If $d \ge 2$, Proposition 14.34.3, part 2, applies. Let $d = 1$. If $r = 4$, then $r + d = 5$ and Proposition 14.34.3, part 1, applies. So let $r \le 3$. By Theorem 13.3.9, part 4, $d_1 \ge \operatorname{rr}\Delta + d \ge 2$. If $d_1 \le 3$, then $\nu_1$ over $k_1$ has transcendence degree $5 - d_1 \le 3$, so it has local uniformization by Proposition 14.3.5 and Lemma 14.34.2, part 1. Each field $L$ has $\operatorname{trdeg}_k L \le 3$, so Proposition 14.3.5 applies to it. Lemma 14.34.2, part 2, gives the claim. If $d_1 = 4$, then $\nu_1$ over $k_1$ has transcendence degree 1, and $\mathrm{LU}(p, 1)$ (Proposition 13.6.2) gives its local uniformization. A field $L$ with $\operatorname{trdeg}_k L \le 3$ is handled by Proposition 14.3.5. If $\operatorname{trdeg}_k L = 4$, then by Lemma 14.34.2, part 3, the restriction of $\bar\nu$ to $L$ has residue transcendence degree $d = 1$ in transcendence degree 4. Theorem 13.4.5 with $e = 3$ applies to it, since $4 \le 1 + 3$. Lemma 14.34.2, part 2, gives the claim.

Part 2. Here $r \ge \rho = 2$, and $1 \le d_1 \le 4$ by Theorem 13.3.9, part 4. If $d_1 \in \{2, 3\}$, the argument of part 1 for $d_1 \le 3$ applies word for word. Let $d_1 = 1$. Then $\operatorname{rr}\Delta + 0 \le 1$ and $\operatorname{rr}\Delta \ge 1$, so $\operatorname{rr}\Delta = 1$ and $\operatorname{rr}(\Gamma/\Delta) = r - 1$. By Lemma 14.34.2, part 3, $\nu_1$ over $k_1$ has the type $(1, r - 1, 0)$ in transcendence degree 4. This is the cell $(r - 1, 5 - r)$ (Proposition 13.4.4). Each field $L$ has $\operatorname{trdeg}_k L \le 1$, so Proposition 14.3.5 applies to it. So Lemma 14.34.2, parts 1 and 2, give the claim. Let $d_1 = 4$. The Abhyankar inequality for $\nu_1$ gives $\operatorname{rr}(\Gamma/\Delta) \le 5 - 4 = 1$, so $\operatorname{rr}(\Gamma/\Delta) = 1$ and $\operatorname{rr}\Delta = r - 1$. The valuation $\nu_1$ over $k_1$ has transcendence degree 1, so it has local uniformization. A field $L$ with $\operatorname{trdeg}_k L \le 3$ is handled by Proposition 14.3.5. If $\operatorname{trdeg}_k L = 4$, Lemma 14.34.2, part 3, gives the type $(1, r - 1, 0)$ in transcendence degree 4, which is the cell $(r - 1, 5 - r)$ of $L/k$. Lemma 14.34.2, part 2, gives the claim. $\square$

**Theorem 14.34.5 (the types of dimension five that need open input).** Let $p$ be a prime, let $k$ be a field of characteristic $p$, let $F/k$ be a function field of transcendence degree 5, and let $\nu$ be a valuation of $F/k$. If the type of $\nu$ is not in the following list, then $\nu$ has local uniformization with no open input.

1. $(1, r, 0)$ with $1 \le r \le 4$. These are the cells $(r, 5 - r)$ over $k$.
2. $(1, r, 1)$ with $1 \le r \le 3$. Arrow (b) reduces $\nu$ to a valuation in the cell $(r, 4 - r)$ of $F/k(y_1)$, of transcendence degree 4.
3. $(2, r, 0)$ with $2 \le r \le 4$. If $d_1 \in \{2, 3\}$, then $\nu$ has local uniformization with no open input. If $d_1 = 1$, arrow (a) reduces $\nu$ to a valuation in the cell $(r - 1, 5 - r)$ of transcendence degree 4 over the field $k(y_1)$. If $d_1 = 4$, it reduces $\nu$ to valuations in the cell $(r - 1, 5 - r)$ of transcendence degree 4 over $k$.

So 10 of the 36 allowed types of dimension 5 are in the list. In dimension 4 the list is $(1, r, 0)$ with $1 \le r \le 3$: 3 of the 21 allowed types.

Status: a result of this project with cited input. "No open input" means: (C1), (C2), [Cut20, Theorem 1.1], and the arrows in the form of Lemma 14.34.2. The theorem speaks about the written proofs of this text. It does not claim that each listed type is the type of a valuation, and it does not claim that the listed types are out of reach of other methods. Inside a listed type some valuations have local uniformization by other cited results, for example the finitely generated part of the cell $(4, 1)$ (Target T1) and the complete parts (Theorem 13.8.2), over an algebraically closed field.

Lean: this statement is not in Lean.

*Proof.* Let $(\rho, r, d)$ be the type of $\nu$. If $\rho \ge 3$, Proposition 14.34.3, part 3, applies. If $r + d = 5$ or $d \ge 2$, parts 1 and 2 of Proposition 14.34.3 apply. If $\rho = 2$ and $d = 1$, Proposition 14.34.4, part 1, applies. The types that remain have $\rho \in \{1, 2\}$, $d \le 1$, $r + d \le 4$, and not both $\rho = 2$ and $d = 1$. For $\rho = 1$ and $d = 0$ they are $(1, r, 0)$ with $1 \le r \le 4$. For $\rho = 1$ and $d = 1$ they are $(1, r, 1)$ with $1 \le r \le 3$, and Lemma 14.34.2, part 1, with Proposition 13.4.4 gives the cell $(r, 4 - r)$ over $k(y_1)$. For $\rho = 2$ and $d = 0$ they are $(2, r, 0)$ with $2 \le r \le 4$, and Proposition 14.34.4, part 2, gives the rest of item 3. The count is $4 + 3 + 3 = 10$. In dimension 4, Proposition 14.34.3 covers $r + d = 4$, $d \ge 1$ and $\rho \ge 2$, and leaves $(1, r, 0)$ with $1 \le r \le 3$. $\square$

Over an algebraically closed field $k$ the three items need different open input. Item 1 is the cells of dimension 5 over $k$: the cell $(4, 1)$ outside its finitely generated part is $\mathrm{K2}_5(k)$, and the cells $(r, 5 - r)$ with $1 \le r \le 3$ outside the complete part are the five parts $\mathrm{N}(3, 2)$, $\mathrm{Z}(3, 2)$, $\mathrm{N}(2, 3)$, $\mathrm{Z}(2, 3)$ and $\mathrm{N}(1, 4)$ of $\mathrm{K3}_5(k)$ (Remark 14.11.6). Item 3 with $d_1 = 4$ is the cells of dimension 4 over $k$, so $\mathrm{K2}_4(k)$ and $\mathrm{K3}_4(k)$ suffice for it. Item 2 and item 3 with $d_1 = 1$ need cells of dimension 4 over the field $k(y_1)$. This field is not perfect (Lemma 13.1.9), so $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ does not give them. $\mathrm{LU}(p, 4)$ gives them, so $\mathrm{K2}_4$, $\mathrm{K3}_4$ and $\mathrm{G}_4$ suffice (Proposition 14.5.4). This makes Remark 14.11.12, part 1, precise: in dimension 5 the step $\mathrm{G}_4(p)$ enters $\mathrm{LU}^{\mathrm{ac}}(p, 5)$ through the types $(1, r, 1)$ and through the types $(2, r, 0)$ with $d_1 = 1$, and only there.

**Example 14.34.6 (a valuation of the type $(2, 2, 0)$ with $d_1 = 4$).** Let $k$ be algebraically closed of characteristic $p$, and let $F = k(x_1, \dots, x_5)$. Let $\nu_1$ be the order of vanishing along $x_1 = 0$. It has value group $\mathbb{Z}$ and residue field $\kappa_1 = k(x_2, \dots, x_5)$, so $d_1 = 4$. Choose $\varphi_3, \varphi_4, \varphi_5 \in t k[[t]]$ such that $t, \varphi_3, \varphi_4, \varphi_5$ are algebraically independent over $k$, and let $\bar\nu(f) = \operatorname{ord}_t f(t, \varphi_3, \varphi_4, \varphi_5)$ for $f \in k[x_2, \dots, x_5] \setminus \{0\}$. Then $\bar\nu$ is a valuation of $\kappa_1/k$ with value group $\mathbb{Z}$ and residue field $k$. Let $\nu$ be the composite valuation, with $\mathcal{O}_\nu = \{f \in \mathcal{O}_{\nu_1} : \bar f \in \mathcal{O}_{\bar\nu}\}$. Its value group is an extension of $\mathbb{Z}$ by $\mathbb{Z}$, so $\rho = r = 2$, and $\kappa_\nu = k$, so $d = 0$. Its smallest nonzero convex subgroup is the value group of $\bar\nu$, and the coarsening along it is $\nu_1$. For a field $L$ with $k \subseteq L \subseteq \kappa_1$ and $\operatorname{trdeg}_k L = 4$, the restriction of $\bar\nu$ to $L$ has a nonzero value group inside $\mathbb{Z}$ and residue field $k$. So it lies in the cell $(1, 3)$ of $L/k$, with a finitely generated group. By Lemma 14.11.2, parts 1 and 2, it lies in the complete part, and Theorem 13.8.2 gives its local uniformization. So $\nu$ has local uniformization by Proposition 14.34.4, part 2. If $\bar\nu$ is replaced by a valuation of $\kappa_1/k$ in the part $\mathrm{N}(1, 3)$, the same reduction needs a valuation of $\mathrm{N}(1, 3)$, a part of $\mathrm{K3}_4$.

Status: elementary, given the construction of composite valuations in Section 13.3, Lemma 14.11.2 and Proposition 14.34.4. The last claim uses that $\kappa_1/L$ is finite, so that the value group of the restriction has finite index in the value group of $\bar\nu$ (Volume 3, Corollary 2.1.3), and a subgroup of finite index of a group that is not finitely generated is not finitely generated. The local uniformization of $\nu$ uses [KK09, Theorem 1.5].

Lean: this example is not in Lean.

### The one-step form

**Theorem 14.34.7 (one step of the induction).** Let $p$ be a prime and let $n \ge 4$. Assume Layer I in dimension $n - 1$, that is $\mathrm{LU}(p, m)$ for each $m \le n - 1$. Then:

1. $\mathrm{LU}^{\mathrm{ac}}(p, n)$ holds if and only if $\mathrm{K2}_n(p)$ and $\mathrm{K3}_n(p)$ hold.
2. $\mathrm{LU}(p, n)$ holds, that is Layer I in dimension $n$ holds, if and only if $\mathrm{K2}_n(p)$, $\mathrm{K3}_n(p)$ and $\mathrm{G}_n(p)$ hold.
3. $\mathrm{Res}(p, n)$ holds if and only if $\mathrm{K2}_n(p)$, $\mathrm{K3}_n(p)$, $\mathrm{G}_n(p)$ and $\mathrm{Patch}(p, n)$ hold.

Status: a result of this project with cited input. It uses Proposition 14.7.4, which rests on (C3), (C4) and (R3) through Proposition 14.7.3, Theorem 14.3.6, which rests on (R1) and (R2), Proposition 14.5.4 and Proposition 14.2.5. For $n = 4$ the hypothesis is (C1) and (C2), and part 3 is the case $n = 4$ of Theorem 14.7.5 together with Proposition 14.7.6. For $n \ge 5$ the hypothesis is open, because it contains $\mathrm{LU}(p, 4)$. The four statements of part 3 are open for each prime $p$ and each $n \ge 4$.

Lean: this statement is not in Lean in this form. The nearest statements are `Singularity.localUniformizationAlgClosedInDim_of_cells`, the step for one $m$ over the algebraically closed fields with (C5) as a named hypothesis, and `Singularity.T0GroundField.localUniformizationInDim_iff_algClosed_and_ground`, which is Proposition 14.5.4 for each $n$. The direction "if" of part 1, with the complete case added to $\mathrm{K3}_n(p)$, is `Singularity.T0OpenInDim.localUniformizationAlgClosedInDim_of_lt_of_cells_two_le`, proved for each prime $p$ (tamnd/singularity-lean#1113). It needs no hypothesis for (C5).

*Proof.* Part 1. Assume $\mathrm{K2}_n(p)$ and $\mathrm{K3}_n(p)$, and let $k$ be an algebraically closed field of characteristic $p$. By Proposition 14.7.4, each valuation in each cell $(r, n - r)$ with $1 \le r \le n$ of each function field over $k$ has local uniformization. Theorem 14.3.6 applies to $k$, because its hypothesis $\mathrm{LU}(p, m)$ for $m < n$ is Layer I in dimension $n - 1$. So $\mathrm{LU}^{\mathrm{ac}}(p, n)$ holds. Conversely, by Lemma 14.7.2 the valuations of $\mathrm{K2}_n(k)$ and $\mathrm{K3}_n(k)$ are valuations of function fields of transcendence degree $n$ over $k$, so $\mathrm{LU}^{\mathrm{ac}}(p, n)$ gives both kernels.

Part 2. By Proposition 14.5.4, part 1, $\mathrm{LU}(p, n)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, n)$ and $\mathrm{G}_n(p)$ hold. Part 1 gives the claim. With the hypothesis, $\mathrm{LU}(p, n)$ is Layer I in dimension $n$.

Part 3. By Proposition 14.2.5, $\mathrm{Res}(p, n)$ holds if and only if Layer I in dimension $n$ and $\mathrm{Patch}(p, n)$ hold. Part 2 gives the claim. $\square$

**Corollary 14.34.8 (the conditional induction).** Let $p$ be a prime and let $n \ge 5$.

1. $\mathrm{Res}(p, n)$ holds if and only if $\mathrm{Res}(p, n - 1)$, $\mathrm{K2}_n(p)$, $\mathrm{K3}_n(p)$, $\mathrm{G}_n(p)$ and $\mathrm{Patch}(p, n)$ hold.
2. In the direction "if", $\mathrm{Res}(p, n - 1)$ can be replaced by Layer I in dimension $n - 1$, and $\mathrm{Patch}(p, n - 1)$ is not used.
3. Relative to Theorems 5.1.1 and 7.14.1, $\mathrm{K2}_n(p)$ holds, so $\mathrm{Res}(p, n - 1)$, $\mathrm{K3}_n(p)$, $\mathrm{G}_n(p)$ and $\mathrm{Patch}(p, n)$ give $\mathrm{Res}(p, n)$.

Status: a result of this project with cited input, from Theorem 14.34.7, Proposition 14.2.4 and Proposition 14.11.5. Part 3 has the status of Theorems 5.1.1 and 7.14.1 (Theorem 14.11.10): no outside expert has read their proofs. Each hypothesis is open for each prime $p$ and each $n \ge 5$. So the corollary proves no case of $\mathrm{Res}(p, n)$.

Lean: this statement is not in Lean in this form.

*Proof.* Part 1, "if". By Proposition 14.2.4, $\mathrm{Res}(p, n - 1)$ gives $\mathrm{LU}(p, m)$ for each $m \le n - 1$, which is Layer I in dimension $n - 1$. Theorem 14.34.7, part 3, gives $\mathrm{Res}(p, n)$. This proves part 2 as well. Part 1, "only if". By Definition 2.5.1, $\mathrm{Res}(p, n)$ asks for a resolution of each variety of dimension at most $n$, so it contains $\mathrm{Res}(p, n - 1)$. Then Layer I in dimension $n - 1$ holds, and Theorem 14.34.7, part 3, gives the four statements. Part 3. Proposition 14.11.5 gives $\mathrm{K2}_n(p)$ from Targets T1, T2 and T3, relative to Theorems 5.1.1 and 7.14.1. Part 1 gives the claim. $\square$

The hypothesis of Corollary 14.34.8 is "$\mathrm{Res}(p, n - 1)$", or "Layer I in dimension $n - 1$". The form "$\mathrm{LU}(p, n - 1)$ alone" is not enough for the proof: the arrows use $\mathrm{LU}(p, j)$ for each $j < n$ (Lemma 14.34.2 and Theorem 14.34.5), and this text does not prove that $\mathrm{LU}(p, n - 1)$ gives $\mathrm{LU}(p, j)$ for $j < n - 1$. For $n = 5$ the corollary reads: $\mathrm{Res}(p, 5)$ holds if and only if $\mathrm{Res}(p, 4)$, $\mathrm{K2}_5$, $\mathrm{K3}_5$, $\mathrm{G}_5$ and $\mathrm{Patch}(p, 5)$ hold. By Theorem 14.34.5, a part of the hypothesis $\mathrm{Res}(p, 4)$ is used only on the types $(1, r, 1)$ and $(2, r, 0)$.

### The audit and the growth of the kernels

**Remark 14.34.9 (where the proofs use $n = 4$).** The table lists each input of the assembly. The second column says where it uses the number 4, and the third says what changes for $n \ge 5$.

| Input | Use of $n = 4$ | For $n \ge 5$ |
|---|---|---|
| (C1), (C2): Lipman and Cossart and Piltant, $\mathrm{LU}(p, m)$ for $m \le 3$ | the lower levels of the arrows are $j \le 3$ (Proposition 13.6.8) | the lower levels are $j \le n - 1$; the levels $4 \le j \le n - 1$ are open; (C1) and (C2), with [Cut20] for the class $r + d = n$, still give the three classes of Proposition 14.34.3 |
| Abhyankar inequality (Proposition 13.1.3) | none | uniform |
| the cells and their parts (Definitions 13.1.4 and 14.11.1) | none | uniform; the number of cells and parts grows |
| arrows (a) and (b), (R1) and (R2) | none in the proofs | uniform; the inputs they need grow (Lemma 14.34.2) |
| (C3) [Cut20], (C4) [KK09, Theorem 1.5], (C5) [NS14] | none | uniform (Remark 14.7.11) |
| Target T1, (R3) | none | each $n$ (Theorem 4.1.1) |
| Targets T2, T3 | none | each $m$, with their status (Proposition 14.11.5) |
| Target T4 | none | each $m$ and $s$ (Theorem 8.1.2) |
| Target T5 | $s = 2$ | speaks only to the cell $(n - 2, 2)$ |
| Target T6 | the table of the four cells of dimension 4 | Theorem 14.34.5 is the analogue of Proposition 13.6.8 for $n = 5$; no table of cells for $n \ge 6$ |
| Target T7 | none | each $n$ (Theorem 11.1.8); in cell 5 it is equivalent to local uniformization there, so it restates $\mathrm{K3}_n$ |
| Target T8, Chapter 12 | $\mathrm{Fund}_4$, kernels K1, K2, K4 of Chapter 12, Theorem 12.18.106 with $n \le 4$ | no route and no named kernels |
| Target T9 | none | no dimension (Theorem 10.1.1) |
| $\mathrm{K2}$ | none beyond T2 and T3 | $\mathrm{K2}_n$, one cell $(n - 1, 1)$ |
| $\mathrm{K3}$ | three parts $\mathrm{N}(1, 3)$, $\mathrm{N}(2, 2)$, $\mathrm{Z}(2, 2)$, the last with $\Gamma \cong \mathbb{Z}^2$ | $2n - 5$ parts; $\mathrm{Z}(r, n - r)$ has $\Gamma \cong \mathbb{Z}^r$ for $2 \le r \le n - 2$ |
| the class $\mathcal{D}_3$ and Sections 14.9 to 14.32 | transcendence degree 4; Lemma 14.9.4 uses M in transcendence degree 3 (Theorem 3.48.7) | Theorem 3.48.7 stops at transcendence degree 3; this text has no M in transcendence degree 4 |
| $\mathrm{G}$ | Proposition 14.5.18 | $\mathrm{G}_m$ for $4 \le m \le n$; the obstacles do not use $m$ |
| $\mathrm{P}$ | Temkin: none; [CJS20] through Hypotheses 12.18.70 and 12.18.86 in Theorem 12.18.106 with $n \le 4$ | Temkin's theorem holds and gives no patching; no analogue of Theorem 12.18.106; Section 12.35 stops at dimension 3 |

Notes on the rows.

1. The parts of $\mathrm{K3}$. In dimension 4, part 3 of $\mathrm{K3}$ is $\mathrm{Z}(2, 2)$, with $\Gamma \cong \mathbb{Z}^2$ and two immediate levels, the shape of Target T5. In dimension 5 the parts are $\mathrm{N}(3, 2)$, $\mathrm{Z}(3, 2)$, $\mathrm{N}(2, 3)$, $\mathrm{Z}(2, 3)$ and $\mathrm{N}(1, 4)$. The part $\mathrm{Z}(3, 2)$ has $\Gamma \cong \mathbb{Z}^3$ and two levels, and Target T5 speaks to it. The part $\mathrm{Z}(2, 3)$ has $\Gamma \cong \mathbb{Z}^2$ and three levels, and no target of this volume speaks to it (Remark 14.11.12, part 2).
2. Temkin. Theorem 11.1.5 is [Tem13, Theorem 1.3.2]. It holds for each function field and each valuation, so it does not use $n = 4$. It gives local uniformization only after a finite purely inseparable extension of the function field, and no known argument descends it (Remark 14.7.11, part 3). It gives no statement on patching. Temkin writes that the reduction of global desingularization to local uniformization is unknown in higher dimensions [Tem13, Section 1.2] (quoted in Remark 14.11.12, part 4). The abstract of the arXiv version, arXiv 0804.1554, says that local uniformization is open in positive characteristic and dimension above three.
3. Cossart, Jannsen and Saito. In this text [CJS20, Theorems 0.2 and 0.3] enter only as Hypotheses 12.18.70 and 12.18.86, embedded resolution of excellent schemes of dimension at most 2. Theorem 12.18.106 assumes $n \le 4$ together with them. This text states no analogue of these hypotheses for schemes of dimension 3, and for $n \ge 5$ it has no analogue of Theorem 12.18.106. Section 12.35 gives a projective resolution of excellent schemes of dimension at most 3, from [CP19, Theorem 1.1]. A reduction of the kernel K2 of Chapter 12, which is not part of this text, needs it in dimension $3 = n - 1$ (Section 12.35). For $n \ge 5$ the same step would need a projective resolution of excellent schemes of dimension $n - 1 \ge 4$, which is open. $\mathrm{Res}(p, n - 1)$ speaks only of varieties over fields, so Corollary 14.34.8 does not supply it.
4. This section does not check which arguments of Sections 14.9 to 14.32 extend to transcendence degree 5. The table records only that they are written for transcendence degree 4.

Status: a summary of the cited statements and of Remarks 14.11.8, 14.11.9 and 14.11.12, with the row for Target T6 from Theorem 14.34.5. It adds no claim.

Lean: this remark is not in Lean.

**Remark 14.34.10 (the kernels that grow with $n$).** One step of Theorem 14.34.7 has four open statements, and three relative to Theorems 5.1.1 and 7.14.1.

1. $\mathrm{K3}_n$ grows. It has $n - 2$ cells and $2n - 5$ parts (Lemma 14.11.2, part 3): $\mathrm{N}(r, n - r)$ for $1 \le r \le n - 2$, and $\mathrm{Z}(r, n - r)$ for $2 \le r \le n - 2$. The parts $\mathrm{Z}$ with three or more immediate levels are $n - 4$. For $4 \le m \le n$ the parts of $\mathrm{K3}_m$ are $(n - 3)(n - 1)$ in total (Lemma 14.11.2, part 4).
2. $\mathrm{K2}_n$ does not grow. It is one cell $(n - 1, 1)$ in each dimension, and Targets T2 and T3 hold for each $m$ with their status.
3. $\mathrm{G}_n$ does not grow in shape. It is one statement in each dimension, and its four obstacles do not use $n$ (Remark 14.11.9, part 3). Dimension $n$ needs $n - 3$ of them.
4. $\mathrm{Patch}(p, n)$ is one statement, in the top dimension only (Remark 14.7.10). Its route through Chapter 12 exists only for $n = 4$.
5. The lower levels grow. For $n = 4$ they are cited. For $n = 5$, Theorem 14.34.5 names the 6 types that use $\mathrm{LU}(p, 4)$ through the arrows.

So the list of Theorem 14.11.10 has $2(n - 3) + 1$ statements, and the full list of Theorem 14.7.5 has $3(n - 3) + 1$.

Status: a summary of Lemma 14.11.2, Remarks 14.7.9, 14.7.10 and 14.11.9, and Theorem 14.34.5. It adds no claim.

Lean: this remark is not in Lean.

**Remark 14.34.11 (why no induction follows).** By Corollary 14.34.8, part 1, the implication "$\mathrm{Res}(p, n - 1)$ gives $\mathrm{Res}(p, n)$" holds if and only if $\mathrm{Res}(p, n - 1)$ gives $\mathrm{K2}_n(p)$, $\mathrm{K3}_n(p)$, $\mathrm{G}_n(p)$ and $\mathrm{Patch}(p, n)$. This text proves none of these four implications, for any $n \ge 4$.

1. $\mathrm{K3}_n$ is about the cells $(r, n - r)$ with $s \ge 2$ over algebraically closed fields. Lemma 14.11.3 moves a valuation from dimension $m$ to dimension $m + 1$, but it does not move local uniformization in either direction (Remark 14.11.12). Resolution in dimension $n - 1$ gives local uniformization in transcendence degree at most $n - 1$ only.
2. $\mathrm{G}_n$ is open for each $n \ge 4$, and no known argument derives it from statements of lower dimension.
3. $\mathrm{Patch}(p, n)$ has the premise Layer I in dimension $n$, and $\mathrm{Res}(p, n - 1)$ says nothing on varieties of dimension $n$. $\mathrm{Patch}(p, n - 1)$ and $\mathrm{Patch}(p, n)$ are not known to imply each other (Remark 14.7.10).

So the assembly gives a conditional induction with four open hypotheses at each step, and no unconditional induction on $n$.

Status: a remark on the state of the text. It adds no claim.

Lean: this remark is not in Lean.

### Exercises

1. Let $n = 6$. Show with Proposition 14.34.3 that each valuation of rank at least 4 has local uniformization with no open input. Find the transcendence degrees and the fields at which the proof uses $\mathrm{LU}(p, 3)$.
2. Let $n = 5$, and let $\nu$ have the type $(1, 2, 1)$. Show that the proof of Proposition 14.3.4 uses local uniformization of one valuation in the cell $(2, 2)$ of transcendence degree 4 over $k(y_1)$, and no other input.
3. Let $n = 5$, and let $\nu$ have the type $(2, 3, 1)$. Show that $d_1 \in \{2, 3, 4\}$, and find the input of each step of Lemma 14.34.2 for each value of $d_1$.
4. Show that Theorem 14.34.7 for each $m$ from 4 to $n$ gives Theorem 14.7.5 back.

### What this section does not prove

- It does not prove $\mathrm{Res}(p, n)$, $\mathrm{LU}(p, n)$ or $\mathrm{LU}^{\mathrm{ac}}(p, n)$ for any prime $p$ and any $n \ge 4$.
- It does not prove kernel K2 in the sense of the policy of Theorem 13.9.7, kernel K3, kernel G, kernel P, $\mathrm{K3}_n$, $\mathrm{G}_n$, $\mathrm{Patch}(p, n)$ or Target T0.
- It does not prove that $\mathrm{Res}(p, n - 1)$ gives $\mathrm{Res}(p, n)$ for any $n \ge 4$.
- It does not claim that each type of Theorem 14.34.5 is the type of a valuation, and it does not claim that the listed types are out of reach of other methods.
- It does not check the arguments of Sections 14.9 to 14.32 in transcendence degree 5.
- Nothing in this section is in Lean.

### Status

- Definition 14.34.1: a definition.
- Lemma 14.34.2: elementary, given the proofs of Corollary 13.4.6 and Proposition 13.5.5, Proposition 13.4.4, Lemma 13.4.2, Theorem 13.3.9 and Volume 3, Corollary 2.1.3.
- Proposition 14.34.3: a result of this project with cited input, (C1), (C2) and [Cut20, Theorem 1.1].
- Proposition 14.34.4 and Theorem 14.34.5: results of this project with the same cited input.
- Example 14.34.6: elementary, given Lemma 14.11.2, Proposition 14.34.4 and [KK09, Theorem 1.5].
- Theorem 14.34.7: a result of this project with cited input. Its hypothesis is open for $n \ge 5$, and its four statements are open for $n \ge 4$.
- Corollary 14.34.8: a result of this project with cited input; part 3 is relative to Theorems 5.1.1 and 7.14.1. All its hypotheses are open.
- Remarks 14.34.9 to 14.34.11: summaries. They add no claim.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The one-valuation form of the arrows reads the proofs of Corollary 13.4.6 and Proposition 13.5.5 for the valuations at which they use their hypothesis. Proposition 13.6.8 does this for $n = 4$, and Theorem 14.34.5 does it for $n = 5$. The induction of Proposition 14.34.3, part 3, uses that the coarsening $\nu_1$ loses one rank and at least one transcendence degree over the field $k_1$.

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: (C1), through Theorem 13.6.5 and Proposition 14.3.5.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Used: (C2), through Theorem 13.6.6.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Used: (C2), through Theorem 13.6.6.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Theorem 1.1, for (C2) over each field, through Theorem 13.6.6 and Proposition 14.3.5. Mentioned: Theorem 1.1, through Section 12.35, in Remark 14.34.9.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Used: Theorem 1.1, for Proposition 14.34.3, part 1, through Volume 3, Theorem 4.2.1, and Remark 14.7.11, part 1.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, through Theorem 13.8.2, in Example 14.34.6.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Mentioned: Theorem 1.3.2, through Theorem 11.1.5, and Section 1.2, as quoted in Remark 14.11.12, in Remark 14.34.9. The statement on dimension above three is from the abstract of the arXiv version.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, Lecture Notes in Math. 2270. Mentioned: Theorems 0.2 and 0.3, through Hypotheses 12.18.70 and 12.18.86, in Remark 14.34.9.
