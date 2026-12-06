---
title: "The class D3 and G6.1(c'')"
nodes: [SG00000010]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## The class D3 and G6.1(c'')

Remark 6.4.5 left two questions. The first is the statement G6.1(c''), which lets the base of a step change. The second is the dichotomy at the perfect hull, which the plan of target G6 uses to refute G6.1(c'). This section treats both. Proposition 6.7.1 shows that, in dimension 4, the class $\mathcal{D}_3$ of Volume 9, Definition 14.9.3, is the class of the pairs with a step whose letter is $\mathrm{X}$ or $\mathrm{C}$, and that the witnesses of $\mathcal{D}_3$ are exactly these steps. Theorem 6.7.3 combines this with the Frobenius level move: a step of a finite extension $F'$ of $F$ inside $h(F)$ with the letter $\mathrm{X}$ or $\mathrm{C}$ at a level $j$ reduces local uniformization on $F$ to $j$ special ascents and to the descent HD($F'/F$). Definition 6.7.4 states three forms of G6.1(c''), and Proposition 6.7.5 compares them. All three are open. The second half of the section defines the letter of a step at the top of the perfection tower (Definition 6.7.8). For a step with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, the letter $\mathrm{I}$ at the top gives G6.1(c') at all large levels (Proposition 6.7.9). If the base field $K_\infty$ is relatively algebraically closed in $h(F_\infty)$, G6.1(c') fails at every level (Lemma 6.7.10). Proposition 6.7.11 partly settles the letter $\mathrm{H}$ at the top. The claim of the plan that the letters $\mathrm{X}$ and $\mathrm{C}$ at the top make $K_\infty$ relatively algebraically closed is not proved here (Problem 6.7.14).

### Setting

We keep the Settings of Sections 6.1, 6.3 and 6.4. So $(F, \nu) \in \mathcal{C}(m, k)$, all fields lie in $\Omega_F$, $h(L)$ is the henselization of $L$ inside $\Omega_F$, and for a step $(E, t)$ of $(F, \nu)$ we have the levels $E_j = E^{1/p^j}$, $F_j = FE_j$, $K_j = h(E_j)$, the distances $\lambda_j$, the letters $\ell_j$ and the fields $E_\infty = \bigcup_jE_j$ and $K_\infty = \bigcup_jK_j$. We also put

$$F_\infty = \bigcup_jF_j, \qquad \lambda_\infty = \sup_j\lambda_j \in \mathbb{R} \cup \{\infty\}.$$

A pair *of $\mathrm{K3}_m(k)$* is a pair $(F, \nu) \in \mathcal{C}(m, k)$ in the hypotheses of $\mathrm{K3}_m(k)$ of Definition 4.2.1, part 2: the rational rank $r$ of $\Gamma$ satisfies $1 \le r \le m - 2$, and the pair is not in the complete case. HD($F'/F$) is the descent statement of Volume 9, Definition 14.15.8, part 1, for a finite extension $F'$ of $F$ with $F \subseteq F' \subseteq h(F)$: if $\nu$ has local uniformization on $F'$, then it has local uniformization on $F$. This is target G6.4. Statement G6.1(c') is as in Remark 6.4.5: for a step of degree $p$ with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, some level $j$ has a separable first witness with a root in $h(F_j)$.

Let $F'$ be finite over $F$ with $F \subseteq F' \subseteq h(F)$. The extension $h(F)/F$ is immediate (Volume 9, Theorem 4.2.11, part 2), so $F'$ has the value group $\Gamma$ and the residue field $k$. It is a function field of dimension $m$ over $k$. So $(F', \nu) \in \mathcal{C}(m, k)$, in the same cell as $(F, \nu)$, and $h(F') = h(F)$. If $(F, \nu)$ is a pair of $\mathrm{K3}_m(k)$, then so is $(F', \nu)$, since the complete case depends only on the completion, and $F$ is dense in $F'$ (Volume 9, Theorem 4.2.11, part 3).

### The class D3 and the letter at level 0

**Proposition 6.7.1 ($\mathcal{D}_3$ is the letter at level $0$).** Let $(F, \nu) \in \mathcal{C}(4, k)$. Then $(F, \nu)$ lies in the class $\mathcal{D}_3$ of Volume 9, Definition 14.9.3, if and only if $(F, \nu)$ has a step (Definition 6.1.1) whose letter (Definition 6.1.3) is $\mathrm{X}$ or $\mathrm{C}$. The witnesses of $\mathcal{D}_3$ are exactly these steps.

Status: proved here, given Volume 9, Lemma 14.9.4, part 2, and Lemmas 3.58.4 and 3.58.5. It is Proposition 4.1 of the plan of target G6. A review in the plan added the hypothesis that the residue field is $k$, which is part of $\mathcal{C}(4, k)$, and the citations of Lemmas 3.58.4 and 3.58.5.

Lean: not in Lean.

*Proof.* The henselization of $E(t)$ is unique up to a unique isomorphism over $E(t)$ (Volume 9, Theorem 4.2.11), so the condition $F \subseteq h(E(t))$ does not depend on the field in which we take the henselization. Let $(E, t)$ be a witness of $\mathcal{D}_3$. By Volume 9, Lemma 14.9.4, part 2, $\Gamma_E = \Gamma$. With $\operatorname{trdeg}_kE = 3$, $t$ transcendental over $E$ and $F \subseteq h(E(t))$, this shows that $(E, t)$ is a step. If $t$ lies in the closure of $E$, then $\lambda = \infty$, and the letter is $\mathrm{C}$. Otherwise $\lambda < \infty$, and $t$ is a limit of a pCs in $E$ of transcendental type. By Volume 9, Lemma 3.58.4, part 1, the approximation type of $t$ over $E$ is transcendental, and the letter is $\mathrm{X}$.

Conversely, let $(E, t)$ be a step with the letter $\mathrm{C}$ or $\mathrm{X}$. The field $E$ has transcendence degree 3, $t$ is transcendental over $E$, and $F \subseteq h(E(t))$, which is property 2 of Volume 9, Definition 14.9.3. If the letter is $\mathrm{C}$, then $\lambda = \infty$, so $t$ lies in the closure of $E$. If the letter is $\mathrm{X}$, the approximation type of $t$ over $E$ is transcendental, and by Volume 9, Lemma 3.58.4, part 2, there is a pCs in $E$ with the limit $t$, cofinal in $\nu(t - E)$, and each such pCs is of transcendental type. So property 1 of Definition 14.9.3 holds, and $(E, t)$ is a witness. By Volume 9, Lemma 3.58.5, part 3, the letter $\mathrm{X}$ can be read over $E^h$ in the same way, so the two readings of Lemma 6.1.2, part 2, and of Definition 14.9.3 agree. $\square$

**Example 6.7.2 (two pairs).** (1) The pair of Example 6.5.2 has the step $(E', \varphi)$ of letter $\mathrm{C}$. So it lies in $\mathcal{D}_3$, with the witness $(E', \varphi)$, while its step $(E, t)$ of letter $\mathrm{D}$ is not a witness. (2) The pair of Proposition 6.6.6 has the step $(E, t)$ of letter $\mathrm{D}$ (Proposition 6.6.6, part 2), and for the data of Theorem 6.6.10 each step $(E', w')$ with $E' = k(u, v, t)$ and $F = E'(w')$ has the letter $\mathrm{D}$ (Corollary 6.6.12). In the excluded case $(p + 1)g_1 = pg_2$ these steps have the letter $\mathrm{H}$ (Corollary 6.8.8). None of these steps is a witness. Whether the pair lies in $\mathcal{D}_3$ is Problem 6.6.19.

Status: proved here, given Examples 6.5.2 and Proposition 6.6.6, Corollaries 6.6.12 and 6.8.8 and Proposition 6.7.1.

Lean: not in Lean.

### A reduction through a changed base

**Theorem 6.7.3 (a reduction through a changed base).** Let $(F, \nu) \in \mathcal{C}(4, k)$. Let $F'$ be a finite extension of $F$ with $F \subseteq F' \subseteq h(F)$, let $(E', t')$ be a step of $(F', \nu)$, and let $j \ge 0$ be such that the letter $\ell'_j$ of the level $(E'_j, t')$ is $\mathrm{X}$ or $\mathrm{C}$. Put $M'_j = F'^{p^j}E'$. Then:

1. $(M'_j, \nu) \in \mathcal{D}_3$, with the witness $(E', t'^{p^j})$, and $\nu$ has local uniformization on $M'_j$.
2. If the instances of $\mathrm{Asc}^{\mathrm{ff}}$ for the pairs $(M'_i, \nu)$ and the steps $M'_i \subset M'_i\big((t'^{p^i})^{1/p}\big) = M'_{i-1}$ of degree $p$ hold for $i = j, j - 1, \dots, 1$, then $\nu$ has local uniformization on $F'$.
3. If also HD($F'/F$) holds, then $\nu$ has local uniformization on $F$.

Status: proved here as a reduction, given Theorem 6.4.1, Proposition 6.7.1 and Volume 9, Lemma 14.9.4, part 1. Parts 2 and 3 are conditional on the ascents and on HD($F'/F$), which are cases of targets G5 and G6.4 and are open. It is Theorem 4.2 of the plan of target G6, with the fixes of a review in the plan.

Lean: not in Lean.

*Proof.* By the Setting, $(F', \nu) \in \mathcal{C}(4, k)$. Lemma 6.3.1 and Theorem 6.4.1 hold for each step of each pair of $\mathcal{C}(m, k)$: their proofs do not use the degree of the step or its letter. So Theorem 6.4.1, part 3, applied to $(F', \nu)$ and $(E', t')$, shows that $(E', t'^{p^j})$ is a step of $(M'_j, \nu) \in \mathcal{C}(4, k)$ with the letter $\ell'_j$ and the distance $p^j\lambda'_j$. We check the case $\ell'_j = \mathrm{C}$ directly. Then $p^j\lambda'_j = \infty$, so $t'^{p^j}$ lies in the closure of $E'$. The element $t'^{p^j}$ is transcendental over $E'$. By Lemma 6.3.1, part 4, $F'E'_j \subseteq h(E'_j(t'))$, and the automorphism $\varphi^j$ of $\Omega_F$ maps $F'E'_j$ onto $M'_j$ and $h(E'_j(t'))$ onto $h(E'(t'^{p^j}))$, so $M'_j \subseteq h(E'(t'^{p^j}))$. The group of $M'_j$ is $p^j \cdot p^{-j}\Gamma = \Gamma = \Gamma_{E'}$, by Lemma 6.3.1, part 2. Proposition 6.7.1 gives $(M'_j, \nu) \in \mathcal{D}_3$ with the witness $(E', t'^{p^j})$, and Volume 9, Lemma 14.9.4, part 1, gives local uniformization on $M'_j$. This is part 1. Part 2 is Theorem 6.4.1, part 5, for the pair $(F', \nu)$ and the step $(E', t')$. Part 3 is the definition of HD($F'/F$). $\square$

For a level of letter $\mathrm{I}$ the same argument gives a step of letter $\mathrm{I}$ of $(M'_j, \nu)$. Local uniformization on $M'_j$ then needs the hypothesis $(\mathrm{H}_{\mathrm{ind}})$ of Theorem 6.4.3, that is, the end of the chain of moves of Volume 9, Corollary 14.26.11 (target G6.2), and the descent HD along that chain. So for $m = 4$ a step of a finite extension $F' \subseteq h(F)$ whose perfection word reaches $\mathrm{X}$ or $\mathrm{C}$ reduces local uniformization on $F$ to $j$ special ascents and to HD($F'/F$). Theorem 6.7.3 is Theorem 6.4.3 with the base allowed to change, and with Proposition 6.7.1 in the place of $(\mathrm{H}_{\mathrm{ind}})$ for the letters $\mathrm{X}$ and $\mathrm{C}$.

### Three forms of G6.1(c'')

**Definition 6.7.4 (the forms of G6.1(c'')).** Let $m \ge 3$, and let $(F, \nu)$ be a pair of $\mathrm{K3}_m(k)$ that has a step of degree $p$. We say that $(F, \nu)$ has:

- property (A) if some step $(E', t')$ of $(F, \nu)$ itself has a perfection word that contains $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$;
- property (B) if there are a finite extension $F'$ of $F$ with $F \subseteq F' \subseteq h(F)$ and a step $(E', t')$ of $(F', \nu)$ whose perfection word contains $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$;
- property (0) if there are $F'$ and $(E', t')$ as in (B) such that the letter of $(E', t')$ at level $0$ is $\mathrm{X}$ or $\mathrm{C}$.

The form (A), (B) or (0) of G6.1(c'') for $m$ is the statement that each pair of $\mathrm{K3}_m(k)$ with a step of degree $p$ has the property (A), (B) or (0).

Status: a definition. It is Definition 5.1 of the plan of target G6. The three forms are open.

Lean: not in Lean.

We read the letters in the whole word, and not only at level $0$, because a letter $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$ at the level $j$ costs $j$ special ascents (Theorems 6.4.1 and 6.7.3). A finite number of letters $\mathrm{D}$ is acceptable. Part (c) of target G6.1 failed because the number can be infinite (Example 6.5.3).

**Proposition 6.7.5 (the forms compared).** Let $m \ge 3$, and let $(F, \nu)$ be a pair of $\mathrm{K3}_m(k)$ with a step of degree $p$.

1. Property (A) implies property (B), and property (0) implies property (B).
2. Let $m = 4$. Property (0) with $F' = F$ holds if and only if $(F, \nu) \in \mathcal{D}_3$. Property (0) holds if and only if some finite extension $F'$ of $F$ with $F \subseteq F' \subseteq h(F)$ has $(F', \nu) \in \mathcal{D}_3$.
3. The wording of Remark 6.4.5, a step $(E', t')$ with $E' \subseteq F$, or with $E' \subseteq h(F)$ finite over a subfield of $F$, implies property (B).

Status: proved here, given Proposition 6.7.1. Part 2 shows that the form (0) of G6.1(c'') with $F' = F$, for $m = 4$, is a restatement of the membership of each such pair in $\mathcal{D}_3$, and not a stronger statement. The converse of part 3 is not known. A review in the plan found that the plan stated part 3 as an equivalence.

Lean: not in Lean.

*Proof.* (1) For (A) take $F' = F$. A step with the letter $\mathrm{X}$ or $\mathrm{C}$ at level $0$ has a word that contains $\mathrm{X}$ or $\mathrm{C}$.

(2) By the Setting, each $F'$ as in (B) gives a pair $(F', \nu) \in \mathcal{C}(4, k)$. Apply Proposition 6.7.1 to it.

(3) If $E' \subseteq F$, the step is a step of $(F, \nu)$, and (A) holds. Let $E' \subseteq h(F)$ be finite over a subfield $E''$ of $F$, and let $(E', t')$ be a step of the pair $(FE', \nu)$. Then $E' = E''(b_1, \dots, b_r)$ with $b_i \in h(F)$ algebraic over $E''$, so $F' = FE' = F(b_1, \dots, b_r)$ is finite over $F$ and lies in $h(F)$. So (B) holds. $\square$

Property (B) allows a base $E' \subseteq F'$ that is not finite over a subfield of $F$. For example, for $z \in h(F) \setminus F$, a base generated by elements $x_i + zy_i$ with $x_i, y_i \in F$ can meet $F$ in a field of smaller transcendence degree. We do not know whether such a step can always be replaced by a step of the old wording.

**Remark 6.7.6 (what is known).** (1) None of the forms (A), (B) and (0) is proved or refuted for any $m \ge 3$. We know no construction that gives, for a general pair, a base whose word reaches $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$, and no invariant that is kept by each change of base and forces the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$. (2) For $m = 3$, local uniformization is known (Section 3.1). So for $m = 3$ the forms are questions about the method, not about local uniformization. (3) The pair of Example 6.5.3 has the properties (B) and (0): the step $(E(s), t)$ of $(F(s), \nu)$ has the letter $\mathrm{C}$ at level $0$, and $F(s) \subseteq h(F)$ (Example 6.5.3, part 4). (4) For the pair of Proposition 6.6.6, the base $E$ gives the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ for all admissible data (Proposition 6.6.6). The plan of target G6 also claims that, for all but countably many choices of the data, no generator $t' \in h(F)$ over the base $E$ gives the letter $\mathrm{I}$ or $\mathrm{C}$ at a finite level; this is a claim of the plan, not checked here. The base $E' = k(u, v, t)$ gives the letter $\mathrm{D}$ at level $0$ for each generator of $F$ over $E'$, for all admissible data with $(p + 1)g_1 \ne pg_2$ (Theorem 6.6.10 and Corollary 6.6.12), and the letter $\mathrm{H}$ at level $0$ in the excluded case $(p + 1)g_1 = pg_2$ (Theorem 6.8.7 and Corollary 6.8.8). In both cases no generator gives a witness of $\mathcal{D}_3$. There is no generic choice in these results. So the two natural bases fail at level $0$. The pair lies in $\mathrm{Z}(2, 2)$, and so it is a pair of $\mathrm{K3}_4(k)$, if the claim of the plan that it is not in the complete case holds. For this pair, property (0) with $F' = F$ is the open question whether the pair lies in $\mathcal{D}_3$ (Problem 6.6.19), and the properties (A) and (B) are open.

### The letter at infinity

For the rest of the section, $(E, t)$ is a step of $(F, \nu) \in \mathcal{C}(m, k)$ with $m \ge 2$, and we use the notation of the Setting.

**Lemma 6.7.7 (the top of the tower).**

1. $\nu(t - E_\infty) = \nu(t - K_\infty) = \bigcup_j\nu(t - E_j)$. This set has the supremum $\lambda_\infty$ and no largest element.
2. $K_\infty$ is henselian and perfect. Its value group is $\bigcup_jp^{-j}\Gamma$, and its residue field is $k$.
3. For each $j$, $h(F_j) = h(E_j(t)) = h(F)E_j$, and $\Gamma_{h(F_j)} = p^{-j}\Gamma$. The union $\bigcup_jh(F_j)$ is the henselization $h(F_\infty)$ of $F_\infty$, and the extension $h(F_\infty)/K_\infty$ is immediate.
4. Let $\lambda_\infty < \infty$. Then Lemma 6.1.2, parts 2 to 4, holds with $E_\infty$, $K_\infty$ and $\lambda_\infty$ in the place of $E$, $E^h$ and $\lambda$. In particular, the approximation type of $t$ over $E_\infty$ is transcendental or algebraic, and in the algebraic case a pCs $(c_n)$ in $E_\infty$ with the limit $t$ and cofinal in $\nu(t - E_\infty)$ satisfies the hypotheses of Volume 9, Definition 14.26.1, over $K_\infty$, with the least degree $d_\infty = p^e$, $e \ge 1$.
5. In the algebraic case of part 4, no limit of $(c_n)$ lies in $K_\infty$, and no limit $\eta$ has $\eta^p \in K_\infty$. So, if $d_\infty = p$, the pCs $(c_n)$ is independent in the sense of Volume 9, Definition 14.26.1, part 3.

Status: proved here, given Lemmas 6.1.2 and 6.3.1, the inputs of Lemma 6.1.2 and Volume 9, Theorem 4.2.11. It collects the facts that the plan of target G6 uses at the top of the tower; the plan states part 3 for both definitions $F_j = FE_j$ and $F_j = E_j(t)$, and part 3 shows that the two give the same henselization.

Lean: not in Lean.

*Proof.* (1) The first and the last equalities are clear from $E_\infty = \bigcup_jE_j$ and $K_\infty = \bigcup_jK_j$, together with $\nu(t - E_j) = \nu(t - K_j)$, which is Lemma 6.1.2, part 1, at level $j$ (Lemma 6.3.1, part 4). The supremum is $\lambda_\infty$. A largest element of the union would lie in some $\nu(t - E_j)$ and be the largest element there, against Lemma 6.1.2, part 1.

(2) $K_\infty$ is algebraic over $E^h$, so it is henselian (Volume 9, Theorem 4.2.11, part 4). By Lemma 6.3.1, part 3, $K_\infty = \bigcup_j(E^h)^{1/p^j}$, which is perfect. The extension $K_j/E_j$ is immediate (Volume 9, Theorem 4.2.11, part 2), and $\Gamma_{E_j} = p^{-j}\Gamma$ (Lemma 6.3.1, part 2). So $\Gamma_{K_\infty} = \bigcup_jp^{-j}\Gamma$. The residue field lies between $k$ and the residue field $k$ of $\Omega_F$.

(3) By Lemma 6.3.1, part 4, $E_j(t) \subseteq FE_j = F_j \subseteq h(E_j(t))$. So $h(E_j(t))$ is a henselian field that contains $F_j$, and it contains $h(F_j)$ (Volume 9, Theorem 4.2.11, part 1). Conversely $h(F_j)$ contains $E_j(t)$, so it contains $h(E_j(t))$. The field $h(F)E_j$ is algebraic over $h(F)$, so it is henselian, and it contains $F_j$; so it contains $h(F_j)$. Conversely $h(F_j)$ contains $h(F)$ and $E_j$. So $h(F_j) = h(E_j(t)) = h(F)E_j$. Its group is $\Gamma_{F_j} = p^{-j}\Gamma$ (Lemma 6.3.1, part 2, and Volume 9, Theorem 4.2.11, part 2), and its residue field is $k$. The union $U = \bigcup_jh(F_j)$ is algebraic over $h(F)$, so it is henselian, and it contains $F_\infty$. Each henselian field that contains $F_\infty$ contains each $h(F_j)$. So $U = h(F_\infty)$. Its group is $\bigcup_jp^{-j}\Gamma = \Gamma_{K_\infty}$ and its residue field is $k$, so $U/K_\infty$ is immediate.

(4) We check the inputs of the proofs of Lemma 6.1.2, parts 2 to 4. They use part 1 of that lemma, which holds here by part 1; the fact that $E^h$ is a henselian field of rank one with residue field $k$, which holds for $K_\infty$ by part 2; Volume 9, Lemmas 3.58.4 and 3.58.5, which are stated for a subfield of a rank one valued field, here $E_\infty \subseteq F_\infty$ with $t \notin K_\infty$; and Volume 9, Theorem 4.2.11, Lemma 14.26.7 and Theorem 14.25.1, which are statements on a henselian field and a pCs in it. No step uses that $E$ is finitely generated. The element $t$ does not lie in $K_\infty$, because it is transcendental over $E$ and $K_\infty$ is algebraic over $E$.

(5) A limit $y$ of $(c_n)$ has $\nu(t - y) \ge \lambda_\infty$ by part 4 (Lemma 6.1.2, part 3). By part 1 no element of $K_\infty$ has this property. If $\eta$ is a limit with $\eta^p \in K_\infty$, then $\eta \in K_\infty$, since $K_\infty$ is perfect, and this is excluded. $\square$

**Definition 6.7.8 (the letter at infinity).** The *letter at infinity* $\ell_\infty$ of the step $(E, t)$ is:

- $\mathrm{C}$ if $\lambda_\infty = \infty$;
- $\mathrm{X}$ if $\lambda_\infty < \infty$ and the approximation type of $t$ over $E_\infty$ is transcendental;
- $\mathrm{I}$ if the approximation type is algebraic and $d_\infty = p$;
- $\mathrm{H}$ if the approximation type is algebraic and $d_\infty \ge p^2$.

Status: a definition. By Lemma 6.7.7, parts 4 and 5, each step has exactly one letter at infinity, and the letter $\mathrm{D}$ does not occur there. It follows the plan of target G6.

Lean: not in Lean.

If some level has the letter $\mathrm{C}$, then $\ell_\infty = \mathrm{C}$. If the perfection word is $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, then $\lambda_j < \lambda_{j+1}$ for each $j$ (Corollary 6.3.3), so $\lambda_j < \lambda_\infty$ for each $j$.

**Proposition 6.7.9 (the letter $\mathrm{I}$ at infinity).** Assume that $\lambda_j < \lambda_\infty$ for each $j$ and that $\ell_\infty = \mathrm{I}$. Then there are a separable monic $P \in K_\infty[X]$ of degree $p$ and an integer $N \ge 0$ such that for each $j \ge N$:

1. the level $j$ has the degree $p$ and the letter $\mathrm{D}$;
2. $P \in K_j[X]$, and $P$ is a separable first witness at the level $j$;
3. $P$ has a root in $h(F_j)$.

So, for a step of degree $p$ with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ and the letter $\mathrm{I}$ at infinity, G6.1(c') holds at all large levels.

Status: proved here, given Lemma 6.7.7, Lemma 6.1.2, Theorem 6.3.2 and Volume 9, Lemmas 14.26.2 and 14.26.4 and Theorem 14.26.5. It is part 2 of the dichotomy at the perfect hull in the plan of target G6 (Remark 6.4.5).

Lean: not in Lean.

*Proof.* Let $(c_n)$ be as in Lemma 6.7.7, part 4. It has the degree $p$ over $K_\infty$ in the sense of Volume 9, Definition 14.26.1, part 2, and it is independent by Lemma 6.7.7, part 5. By Volume 9, Lemma 14.26.2, part 7, it has a separable first witness $P$, and by Volume 9, Theorem 14.26.5, $\mu(P) = \lambda_\infty$. The field $h(F_\infty)$ is a henselian subfield of $\Omega_F$ that contains $K_\infty$, its residue field $k$ is algebraically closed, and it contains the limit $t$ of $(c_n)$ (Lemma 6.7.7, part 3). By Volume 9, Lemma 14.26.4, it contains a root $a$ of $P$. By Lemma 6.7.7, part 3, $a \in h(F_{j_0})$ for some $j_0$. The coefficients of $P$ lie in $K_{j_1}$ for some $j_1$. Put $N = \max(j_0, j_1)$, and let $j \ge N$. Then $P \in K_j[X]$ and $a \in h(F_j)$. By Volume 9, Lemma 14.26.2, part 3, the root $a$ is a limit of $(c_n)$, so $\nu(t - a) \ge \lambda_\infty > \lambda_j$. The element $a$ is algebraic over $E_j$, so the approximation type at the level $j$ is algebraic (Lemma 6.1.2, part 4, at the level $j$). By Lemma 6.1.2, part 3, the degree $d_j$ at the level $j$ is at most $[K_j(a) : K_j] \le p$, and it is a power $p^e$ with $e \ge 1$, so $d_j = p$. The polynomial $P$ is monic of degree $p$ with the root $a$, and $\nu(t - a) \ge \lambda_j$, so it is a first witness at the level $j$ (Lemma 6.1.2, part 3). Since $\lambda_{j+1} > \lambda_j$, Theorem 6.3.2, part 1, gives the letter $\mathrm{D}$. $\square$

The step of Example 6.5.3 has the letter $\mathrm{I}$ at infinity: $\lambda_\infty = 1/(p - 1)$, the element $s$ is algebraic over $E$ with $\nu(t - s) \ge 2 > \lambda_\infty$, and $[K_\infty(s) : K_\infty] \le p$. Proposition 6.7.9 applies with $P = X^p - uX - u^{-1}$ and $N = 0$, and the root $s$ lies in $h(F)$ (Example 6.5.3, part 4).

For the next two results let $S$ be the relative algebraic closure of $K_\infty$ in $h(F_\infty)$. Since $K_\infty$ is perfect, each element of $S$ is separable over $K_\infty$.

**Lemma 6.7.10 (no algebraic element at the top).** Let the perfection word of $(E, t)$ be $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, and assume $S = K_\infty$. Then for each $j$ the field $K_j$ is separably algebraically closed in $h(F_j)$, and no separable first witness at the level $j$ has a root in $h(F_j)$. So G6.1(c') fails at every level.

Status: proved here, given Lemma 6.3.1 and Volume 9, Lemma 14.26.2. The plan of target G6 claims that $S = K_\infty$ when $\ell_\infty$ is $\mathrm{X}$ or $\mathrm{C}$, which is part 1 of its dichotomy at the perfect hull. That claim uses a result of Kuhlmann type on henselian fields and transcendental types, which this handbook does not include, and it is not checked here (Problem 6.7.14).

Lean: not in Lean.

*Proof.* Let $y \in h(F_j)$ be separable algebraic over $K_j$. Then $y \in h(F_\infty)$ is algebraic over $K_\infty$, so $y \in S = K_\infty$, and $y \in K_{j'}$ for some $j' \ge j$. By Lemma 6.3.1, part 3, $K_{j'} = K_j^{1/p^{j' - j}}$ is purely inseparable over $K_j$. Since $y$ is separable over $K_j$, $y \in K_j$. A separable first witness $P$ at the level $j$ is irreducible over $K_j$ of degree $p \ge 2$ (Volume 9, Lemma 14.26.2, part 3), so it has no root in $K_j$. Its roots are separable over $K_j$, so none of them lies in $h(F_j)$. $\square$

**Proposition 6.7.11 (the letter $\mathrm{H}$ at infinity).** Let the perfection word of $(E, t)$ be $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, and let $\ell_\infty = \mathrm{H}$, with $d_\infty = p^b$ and $b \ge 2$.

1. If $S = K_\infty$, then G6.1(c') fails at every level.
2. Each $a \in \Omega_F$ algebraic over $K_\infty$ with $[K_\infty(a) : K_\infty] < p^b$ has $\nu(t - a) < \lambda_\infty$. If G6.1(c') holds at some level $j$, with a separable first witness $P$ and a root $a \in h(F_j)$ of $P$, then $a \in S$, $[K_\infty(a) : K_\infty] = p$, and $K_\infty(a)/K_\infty$ is immediate of degree $p$.
3. Let $b_1, \dots, b_r \in h(F)$ be separable algebraic over $E$, and put $E' = E(b_1, \dots, b_r)$ and $F' = F(b_1, \dots, b_r)$. Then $F'$ is finite over $F$, $F' \subseteq h(F)$, and $(E', t)$ is a step of $(F', \nu)$ with the levels $E'_j = E_j(b_1, \dots, b_r)$, $K'_j = K_j(b_1, \dots, b_r)$ and $K'_\infty = K_\infty(b_1, \dots, b_r)$. If the letter at infinity of $(E', t)$ is $\mathrm{I}$, then the perfection word of $(E', t)$ contains $\mathrm{I}$, or G6.1(c') holds for $(E', t)$ at all large levels.
4. Each finite extension $L$ of $K_\infty$ inside $S$ is $K_\infty(b_1, \dots, b_r)$ for some $b_1, \dots, b_r \in h(F)$ separable algebraic over $E$. So if the approximation type of $t$ over some such $L$ is algebraic of degree $p$, part 3 applies with $K'_\infty = L$.

Status: proved here, given Lemmas 6.3.1, 6.7.7 and 6.7.10, Proposition 6.7.9, Lemma 6.1.2, Theorem 6.3.2, Volume 9, Lemma 14.26.2 and Theorem 4.2.11. It is Proposition 6.1 of the plan of target G6, with the fixes of a review in the plan: the reason for the irreducibility in part 2, the proof of $E'_j = E_j(b_1, \dots, b_r)$ in part 3, and the removal of the letter $\mathrm{C}$ from the conclusion of part 3, which cannot occur there.

Lean: not in Lean.

*Proof.* (1) This is Lemma 6.7.10.

(2) If $\nu(t - a) \ge \lambda_\infty$, then $a$ is a limit (Lemma 6.7.7, part 4, with Lemma 6.1.2, part 3), and $[K_\infty(a) : K_\infty] \ge d_\infty = p^b$. Now let $P$ and $a$ be as stated. The polynomial $P$ is irreducible over $K_j$ (Volume 9, Lemma 14.26.2, part 3): a factor of degree less than $p$ would have values at the pCs of the level that are eventually constant, and so would the other factor, so $P$ would not be a first witness. Let $Q$ be the minimal polynomial of $a$ over $K_\infty$. It divides $P$, so its coefficients are polynomials in some roots of $P$, which are separable over $K_j$. They also lie in $K_\infty$, which is purely inseparable over $K_j$. So they lie in $K_j$, and $Q = P$. So $[K_\infty(a) : K_\infty] = p$. The element $a$ lies in $h(F_j) \subseteq h(F_\infty)$ and is algebraic over $K_\infty$, so $a \in S$. The extension $h(F_\infty)/K_\infty$ is immediate (Lemma 6.7.7, part 3), so $K_\infty(a)/K_\infty$ is immediate.

(3) Each $b_i$ is algebraic over $E \subseteq F$, so $F'$ is finite over $F$, and $F' \subseteq h(F)$. The field $E'$ has transcendence degree $m - 1$, and $t$ is transcendental over $E'$. Since $E(t) \subseteq F \subseteq h(E(t))$, we have $h(F) = h(E(t)) \subseteq h(E'(t))$, so $F' \subseteq h(E'(t))$. Also $\Gamma = \Gamma_E \subseteq \Gamma_{E'} \subseteq \Gamma_{h(F)} = \Gamma$. So $(E', t)$ is a step of $(F', \nu) \in \mathcal{C}(m, k)$. The automorphism $\varphi^{-j}$ of $\Omega_F$ gives $E'_j = E_j(b_1^{1/p^j}, \dots, b_r^{1/p^j})$. The element $b_i^{1/p^j}$ is separable over $E_j$, since $b_i$ is separable over $E$, and it is purely inseparable over $E_j(b_i)$. So $b_i^{1/p^j} \in E_j(b_i)$, and $E'_j = E_j(b_1, \dots, b_r)$. The field $K_j(b_1, \dots, b_r)$ is algebraic over $K_j$, so it is henselian, and it contains $E'_j$. Conversely $h(E'_j)$ contains $K_j$ and the $b_i$. So $K'_j = K_j(b_1, \dots, b_r)$, and $K'_\infty = K_\infty(b_1, \dots, b_r)$.

Let the letter at infinity of $(E', t)$ be $\mathrm{I}$. Then $\lambda'_\infty < \infty$. If $\lambda'_j < \lambda'_\infty$ for each $j$, Proposition 6.7.9 applied to $(E', t)$ shows that G6.1(c') holds for $(E', t)$ at all large levels. Otherwise $\lambda'_j = \lambda'_\infty$ for some $j$. Let $P$ be a first witness over $K'_\infty$ of the pCs of Lemma 6.7.7, part 4, for $(E', t)$. Its coefficients lie in $K'_N$ for some $N \ge j$, and $\lambda'_N = \lambda'_\infty$, since the distances do not decrease. A root $y$ of $P$ is a limit, so $\nu(t - y) \ge \lambda'_\infty = \lambda'_N$. By Lemma 6.1.2, parts 3 and 4, at the level $N$ of $(E', t)$, the type at the level $N$ is algebraic, and its degree is at most $p$, so it is $p$. Since $\lambda'_{N+1} = \lambda'_N$, Theorem 6.3.2, part 1, gives the letter $\mathrm{I}$ at the level $N$.

(4) Let $L = K_\infty(a_1, \dots, a_r)$ with $a_i \in S$. By Lemma 6.7.7, part 3, $a_i \in h(F_{j_i}) = h(F)E_{j_i}$ for some $j_i$. Let $n \ge \max_ij_i$. Each element of $h(F)E_n$ is a sum of products of elements of $h(F)$ and of $E_n$, so its $p^n$-th power lies in $h(F)$. So $a'_i = a_i^{p^n} \in h(F)$. The element $a_i$ is separable over $K_\infty$, so over $K_\infty(a'_i)$, and it is purely inseparable over $K_\infty(a'_i)$. So $a_i \in K_\infty(a'_i)$, and $L = K_\infty(a'_1, \dots, a'_r)$. The minimal polynomial of $a'_i$ over $K_\infty$ is separable, with coefficients in some $K_q$. Raising its coefficients to the power $p^q$ gives a separable polynomial over $K_0 = E^h$ with the root $b_i = a_i'^{p^q} \in h(F)$. So $b_i$ is separable algebraic over $E^h$, and over $E$, since $E^h/E$ is separable. As before, $a'_i \in K_\infty(b_i)$, so $L = K_\infty(b_1, \dots, b_r)$. By part 3, $K'_\infty = L$, and by Lemma 6.7.7, part 4, the letter at infinity of $(E', t)$ is read over $L$. $\square$

So, for a step with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ and the letter $\mathrm{H}$ at infinity, the situation is the following. If $S = K_\infty$, G6.1(c') fails with the base $E$, as the plan claims for the letter $\mathrm{X}$ at infinity. If some finite extension $L \subseteq S$ of $K_\infty$ lowers the degree of the type to $p$, a finite separable change of base inside $h(F)$ gives a step whose word contains $\mathrm{I}$, or which satisfies G6.1(c'); local uniformization then still needs HD (target G6.4). Two cases stay open: whether the letter $\mathrm{H}$ at infinity occurs at all after the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, and whether $S \ne K_\infty$ can hold with no finite extension $L \subseteq S$ that lowers the degree to $p$. The plan of target G6 proposes a test case, a series $s$ with $s^{p^2} = us + u^{-1}$ in the place of the series of Example 6.5.3. Its letters are not computed.

### Open problems

**Problem 6.7.12 (the forms of G6.1(c'')).** Decide the forms (B) and (0) of G6.1(c'') for $m = 4$. In particular, for the pair of Proposition 6.6.6, find a finite extension $F' \subseteq h(F)$ of $F$ and a step of $(F', \nu)$ whose perfection word contains $\mathrm{I}$, $\mathrm{X}$ or $\mathrm{C}$, or show that there is none.

**Problem 6.7.13 (the letter $\mathrm{H}$ at infinity).** Is there a step with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ and the letter $\mathrm{H}$ at infinity? For such a step, can $S \ne K_\infty$ hold while no finite extension $L \subseteq S$ of $K_\infty$ makes the approximation type of $t$ over $L$ algebraic of degree $p$? Compute the letters of the step built from $s^{p^2} = us + u^{-1}$.

**Problem 6.7.14 (the letters $\mathrm{X}$ and $\mathrm{C}$ at infinity).** Let $(E, t)$ be a step with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ and the letter $\mathrm{X}$ or $\mathrm{C}$ at infinity. Prove that $K_\infty$ is relatively algebraically closed in $h(F_\infty)$. Together with Lemma 6.7.10 and the claim of the plan that the pair of Proposition 6.6.6 has the letter $\mathrm{X}$ at infinity for all but countably many choices of the data, this would prove that G6.1(c') is false.

### Exercises

1. Let $(F, \nu) \in \mathcal{C}(4, k)$ and let $(E, t)$ be a witness of $\mathcal{D}_3$. Use Volume 9, Lemma 14.9.4, part 2, to show that the residue field of $E$ is $k$.
2. Show that property (A) of Definition 6.7.4 gives property (B) with $F' = F$, and that a step of letter $\mathrm{I}$ at level $0$ gives property (B) but not, by the definition, property (0).
3. Show that $h(E_j(t)) = h(FE_j)$ without Lemma 6.7.7, from $E_j(t) \subseteq FE_j \subseteq h(E_j(t))$.
4. Show that a separable irreducible polynomial over a field $K$ of characteristic $p$ stays irreducible over each purely inseparable extension of $K$.
5. For the step of Example 6.5.3, check the claims after Proposition 6.7.9: $\lambda_\infty = 1/(p - 1)$, $\ell_\infty = \mathrm{I}$, and $N = 0$ works.
6. In the proof of Proposition 6.7.11, part 4, show that $(xy)^{p^n} \in h(F)$ for $x \in h(F)$ and $y \in E_n$, and conclude that $z^{p^n} \in h(F)$ for each $z \in h(F)E_n$.

### What this section does not prove

- It proves no form of G6.1(c'') for a pair of $\mathrm{K3}_m(k)$ with $m \ge 4$. For the pair of Proposition 6.6.6 the forms (A), (B) and (0) are open (Problem 6.7.12).
- It does not prove that the letters $\mathrm{X}$ and $\mathrm{C}$ at infinity give $S = K_\infty$ (Problem 6.7.14), and it does not prove that the approximation type of $t$ over $K_\infty$ is transcendental for the pair of Proposition 6.6.6. Both are claims of the plan of target G6. So this edition does not prove that G6.1(c') is false.
- It does not decide whether the letter $\mathrm{H}$ at infinity occurs after the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ (Problem 6.7.13).
- Theorem 6.7.3 is a reduction, conditional on special ascents and on HD. The section proves no new case of local uniformization.

### Status

- Proposition 6.7.1 is proved here, given Volume 9, Lemmas 3.58.4, 3.58.5 and 14.9.4. Example 6.7.2 is proved here.
- Theorem 6.7.3 is proved here as a reduction. Its hypotheses, the special ascents and HD($F'/F$), are open.
- Definition 6.7.4 is a definition, and the forms of G6.1(c'') are open. Proposition 6.7.5 is proved here; the converse of its part 3 is not known. Remark 6.7.6 records the known cases; its claim on the base $E$ for generic data is a claim of the plan, not checked here.
- Lemma 6.7.7, Proposition 6.7.9, Lemma 6.7.10 and Proposition 6.7.11 are proved here, given Volume 9, Section 14.26 and Theorem 4.2.11.
- The claim of the plan that the letters $\mathrm{X}$ and $\mathrm{C}$ at infinity give $S = K_\infty$ is not checked here. Problems 6.7.12 to 6.7.14 are open.

### Notes and references

- Proposition 6.7.1, Theorem 6.7.3, Definition 6.7.4 and Proposition 6.7.11 are from the plan of target G6. Proposition 6.7.9 and Lemma 6.7.10 are the proved parts of the dichotomy at the perfect hull of the plan. A review in the plan checked these results, and its fixes are in this text: the residue field and the citations in Proposition 6.7.1, the case of the letter $\mathrm{C}$ and the status words in Theorem 6.7.3, the one-way comparison in Proposition 6.7.5, part 3, the scope of Remark 6.7.6, item 4, and the fixes of Proposition 6.7.11.
- The device of passing to the relative algebraic closure of $K$ in $h(K(x))$ is from F.-V. Kuhlmann, The defect, arXiv 1004.2135. Lemma 6.7.10 and Proposition 6.7.11 use it along the perfection tower. For Problem 6.7.14, F.-V. Kuhlmann, Elementary properties of power series fields over finite fields, arXiv math/9807186, Lemma 24, shows that a henselian field $K$ is existentially closed in $h(K(x))$ when $x$ is a limit of a pCs in $K$ of transcendental type with no limit in $K$. The claim of the plan rests on a result of this kind.
- The other inputs are sections of this handbook: Volume 9, Theorem 4.2.11, Lemmas 3.58.4 and 3.58.5, Definitions 14.9.3 and 14.15.8, Lemma 14.9.4, Section 14.26 and Corollary 14.26.11; Definition 4.2.1 and Sections 3.1 and 6.1 to 6.6 of this volume.
