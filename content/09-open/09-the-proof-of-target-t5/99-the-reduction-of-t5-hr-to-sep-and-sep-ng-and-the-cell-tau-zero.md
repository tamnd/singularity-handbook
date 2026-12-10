---
title: "The reduction of T5-HR to (SEP) and (SEP-NG), and the cell tau = 0"
nodes: []
sources: [ER2, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The reduction of T5-HR to (SEP) and (SEP-NG), and the cell $\tau = 0$

Target T5-HR (Definition 9.1.5) asks that each finite immediate extension $L$ of $N_2 = h(F)$ is henselian rational with $x$ kept. Section 9.24 split this target into statements at the second level (Definition 9.24.17). Theorem 9.51.5 and Proposition 9.24.34, part 3, then reduce (HR-R), the target for the data of T5-R, to two of them: (TERM) on cell 4 and (SEP) on cell 2. But (TERM) is false. It fails at the field $F_{ex}$ (Corollary 9.79.5), so the hypothesis of Theorem 9.51.5, part 2, is never met (the status line of Theorem 9.51.5 and Remark 9.79.10). This section repairs the reduction, and it closes one cell of the target that was left open.

We prove these things.

- The NG bases (Definition 9.99.1 and Lemma 9.99.3). These are the data of T5-R where (C) fails and $h(F)$ has no henselian good pair. They lie in cell 4. For $\tau = 1$ they are exactly the fields of pure Type I. As a side result, each datum of T5-R with $\tau = 1$ where (C) fails lies in cell 4 (Corollary 9.99.4).
- Theorem 9.99.7. For $\tau_0 \in \{1, 2\}$, (HR-R) for all data of T5-R with $\tau = \tau_0$ is equivalent to a separable statement (SEP-NG)$_{\tau_0}$ on the NG bases, together with (SEP) when $\tau_0 = 2$. It is enough to know these statements for minimal separable steps. Neither (TERM) nor (PURE) is used.
- A second proof of Theorem 6.23.8 (Lemma 9.99.11). The closure $\hat K_0$ of $K_0$ has no proper immediate algebraic extension. The proof deduces this from Volume 5, Corollary 4.5.6, with Krasner's lemma and the $p$-basis $x$, and it also covers $m = 1$.
- Theorem 9.99.13. Target T5-HR holds in the cell $\lambda_1 = \lambda_2 = \infty$, for every $m$. This closes item 6 of What stays open of Section 9.51.
- Corollary 9.99.15. Target T5-HR, for all data of Target T5, is equivalent to (SEP) and (SEP-NG), and to their minimal forms.
- What we know about (SEP-NG) (Propositions 9.99.16 and 9.99.17). The method of Section 9.76 cannot reach it if Question 9.59.26 has a positive answer. At $\tau = 2$, henselian rationality of a step is property M of one field $G$, relative to T5-R.

The idea of the reduction is simple. Take a finite separable immediate step $L$ over $N' = h(F')$. Take a minimal step $L_1$ between them. If $L_1$ is henselian rational, then $L_1 = h(F'')$ for new data $F''$, and $L$ is a smaller step over $L_1$. So an induction on the degree reduces everything to minimal steps. The only question is which bases $F'$ occur, and what we know about the minimal steps over them. Section 9.94 answers this. Over a base with a henselian good pair where (C) fails, Theorem 9.94.7 turns the pair into a datum of cell 2 with the same henselization. So the minimal step is a case of (SEP). The bases that stay are the NG bases, and there we need a new statement. This new statement replaces (TERM).

### Setting

We keep the data of Target T5 (Definition 9.1.1). So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ has values that form a basis of $\Gamma$, $K_0 = k(x)$, $E = K_0(t_1)$, $F = k(x, t_1, t_2)$, $\lambda_1 = \operatorname{dist}(t_1, K_0)$, $\lambda_2 = \operatorname{dist}(t_2, E)$, $N_1 = h(E)$ and $N_2 = h(F)$. The field $\tilde\Omega$ is an algebraic closure of $\hat F$ with the unique extension of $\nu$, and $\mathbb{M}$ is its completion, a big field in the sense of Section 9.8. All henselizations are taken in $\tilde\Omega$, and all closures in $\mathbb{M}$. We write $\hat K_0$ for the closure of $K_0$ in $\mathbb{M}$ and $C = h(K_0)$.

We use the cells of Section 9.1, condition (C) of Corollary 9.10.10, part 1, pure Type I (the text after Proposition 9.10.11), the invariant $\tau(F)$ of Definition 9.8.1, and the statements of Definition 9.24.17: henselian good pairs, (TERM), (PURE), (HR-R) and (SEP). As in Definition 9.24.17, a statement holds for $F$ if it holds for the given data, and it holds if it holds for all data of T5-R. (SEP)$_{\tau=1}$ and (TERM)$_{\tau=2}$ are the same statements for the data of T5-R with $\tau = 1$, or with $\tau = 2$ (Definition 9.74.1 and Section 9.76). We write (T5-R data with $\tau = 2$) for the data of T5-R with $\tau(F) = 2$, and so on.

New data. A change of data keeps the setting. Let $F$ be data of T5-R, and let $(x, s_1, s_2)$ be data of Target T5 for a field $F' = k(x, s_1, s_2) \subseteq \tilde\Omega$ such that $F$ is algebraic over $F'$. Then $\tilde\Omega$ is an algebraic closure of $\hat F'$, and $\mathbb{M}$ is its completion (Lemma 9.51.4, part 1). Also $\tau(F') = \tau(F) \in \{1, 2\}$, and at most one of the two distances of $F'$ is infinite (Lemma 9.51.4, parts 2 and 3). If $\tau(F) = 2$, both distances of $F'$ are finite (Lemma 9.24.16). So every result of this chapter applies to $F'$ with the same $\tilde\Omega$ and $\mathbb{M}$.

We use these six tools from Sections 9.11, 9.24, 9.93 and 9.94.

- (T1) For the data of T5-R, $\tau(F) = 2$ if and only if $[\hat F : \hat F^p] = p^{m+2}$ (Theorem 9.93.2, part 2). We use the direction from the full $p$-degree to $\tau = 2$. It rests on Theorem 9.93.1, so on Theorem 7.2.12, and on Lemma 9.8.5. Theorem 9.93.7 gives a second proof of it without Theorem 7.2.12. The other direction is Theorem 9.12.2, part 2.
- (T2) A datum of T5-R in cell 2 with $\lambda_1 < \infty$ has $\tau = 2$ (Proposition 9.94.4, part 5, and Corollary 9.94.11, part 3).
- (T3) Let (C) fail for $F$, and let $(u, v)$ be a henselian good pair for $N_2$. Then $(x, u, v)$ are data of T5-R for $K' = K_0(u, v)$, in cell 2 with $\lambda_1 < \infty$, with $h(K') = N_2$ and $\hat K' = \hat F$, and $[\hat F : \hat F^p] = p^{m+2}$ (Theorem 9.94.7). This needs rank one, and it needs no input on $\tau$.
- (T4) The change of data above (Lemmas 9.51.4 and 9.24.16).
- (T5) If $[\hat F : \hat F^p] = p^{m+2}$, then (C) fails (Lemma 9.11.11, part 3).
- (T6) Goodness and the distance over a field $B$ are the same as over $h(B)$ (Lemma 9.24.15).

### Part A. NG bases and the statement (SEP-NG)

First we name the bases that the reduction cannot avoid. Recall the meaning of "henselian rational with $x$ kept" from Definition 9.1.5.

**Definition 9.99.1 (NG bases and (SEP-NG)).**

1. Let $L$ be a field with $K_0 \subseteq L \subseteq \tilde\Omega$. We say that $L$ is *HR* if there are $t'_1, t'_2 \in L$ with $L = h(k(x, t'_1, t'_2))$.
2. An *NG base* is a field $F' = k(x, s_1, s_2) \subseteq \tilde\Omega$ with data $(x, s_1, s_2)$ of T5-R such that (C) fails for $F'$ and $h(F')$ has no henselian good pair.
3. (SEP-NG) is the statement: for each NG base $F'$, each finite separable immediate extension $L$ of $h(F')$ in $\tilde\Omega$ is HR. For $\tau \in \{1, 2\}$, (SEP-NG)$_\tau$ is the same statement for the NG bases with $\tau(F') = \tau$.
4. The *minimal forms* (SEP)$^{\min}$, (SEP-NG)$^{\min}$ and (SEP-NG)$^{\min}_\tau$ are the same statements, but only for the fields $L$ with $L \ne h(F')$ such that no field lies strictly between $h(F')$ and $L$.

Status: a definition of this project from the hr research notes, checked by the referee report on them. "NG" stands for "no good pair". The letters refer to the second condition. The first condition matters only for $\tau = 1$ (Lemma 9.99.3, part 3).

This statement is not in Lean.

So (SEP-NG) has the same form as (SEP). Only the bases change: (SEP) asks for separable steps over cell 2 with $\lambda_1 < \infty$, and (SEP-NG) asks for them over the NG bases. In both cases we ask for one presentation of $L$. We do not ask for a good pair of $L$.

The first lemma says that cells 1, 2 and 3 never give NG bases. It is the reason why NG bases live in cell 4.

**Lemma 9.99.2 (cells 1, 2 and 3 give a henselian good pair).** Let $F'$ be data of T5-R in cell 1, 2 or 3. Then $h(F')$ has a henselian good pair $(u, v)$ with $u, v \in F'$ and $F' = k(x, u, v)$.

Status: a result of this project from the hr research notes, checked by the referee report on them. It is elementary, given the text after the table of cells in Section 9.1 and Lemma 9.24.15.

This statement is not in Lean.

*Proof.* Write $F' = k(x, t_1, t_2)$ for the data. The elements $x, t_1, t_2$ are algebraically independent over $k$, since $t_1$ is transcendental over $K_0$ and $t_2$ is transcendental over $E$ (Definition 9.1.1, parts 3 and 4). We name a good pair $(u, v)$ in $F'$ with $F' = k(x, u, v)$ in each cell.

- Cell 1: $\lambda_1 = \infty$. Take $(u, v) = (t_2, t_1)$. Then $t_1 \in \hat K_0$, so $t_1$ lies in the closure of $k(x, t_2)$, and $t_1$ is transcendental over $k(x, t_2)$. So $t_1$ is dense over $k(x, t_2)$.
- Cell 2: $t_2$ has the transcendental type over $E$. Take $(u, v) = (t_1, t_2)$.
- Cell 3: the definition of the cell gives the pair.

In each case $v$ is transcendental over $k(x, u)$, because $\operatorname{trdeg}_kF' = m + 2$. Also $v$ is good over $k(x, u)$ in the sense of Section 9.1, and so it is good over $h(k(x, u))$ by (T6). Since $F' = k(x, u, v)$, we have $h(F') = h(k(x, u, v))$. So $(u, v)$ is a henselian good pair for $h(F')$ (Definition 9.24.17, part 1). $\square$

**Lemma 9.99.3 (the NG bases).** Let $F'$ be data of T5-R.

1. If $F'$ is an NG base, then $F'$ lies in cell 4, and $\lambda_1(F') < \infty$.
2. Let $\tau(F') = 1$. Then $F'$ is an NG base if and only if (C) fails for $F'$. So the NG bases with $\tau = 1$ are the fields of pure Type I with $\tau = 1$.
3. Let $\tau(F') = 2$. Then (C) fails for $F'$. So $F'$ is an NG base if and only if $h(F')$ has no henselian good pair. Such a field lies in cell 4, and (TERM) fails for it. Each field of (O2) is an NG base with $\tau = 2$.

Status: a result of this project from the hr research notes, checked by the referee report on them. It rests on Theorem 9.94.7 and on Theorem 9.93.2, part 2, with the status given there.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.99.2, $F'$ does not lie in cell 1, 2 or 3. So $\lambda_1(F') < \infty$, and $t_2$ has the algebraic type over $E$. A field with the algebraic type lies in cell 3 or in cell 4 (Section 9.1). So $F'$ lies in cell 4.

(2) Assume that (C) fails for $F'$, and that $h(F')$ has a henselian good pair. Then (T3) gives $[\hat F' : \hat F'^p] = p^{m+2}$, and (T1) gives $\tau(F') = 2$. This is false. So if (C) fails, $h(F')$ has no henselian good pair, and $F'$ is an NG base. The converse holds by the definition. For $\tau = 1$, the failure of (C) is pure Type I (Theorem 9.51.2, case (iii), and the text after Proposition 9.10.11).

(3) By (T1), $[\hat F' : \hat F'^p] = p^{m+2}$. By (T5), (C) fails for $F'$. So only the second condition of an NG base is left. If $F'$ is an NG base, part 1 puts it in cell 4. Then $\lambda_1 < \infty$ and the type of $t_2$ over $N_1$ is algebraic (Proposition 9.24.18, part 1). So the hypothesis of (TERM) holds, and its conclusion fails. A field of (O2) is a datum of T5-R (Definition 9.10.15) with $\tau = 2$ (Theorem 9.11.17), and it has no henselian good pair (Corollary 9.60.7, part 3). $\square$

Part 2 has a consequence that does not mention NG bases.

**Corollary 9.99.4 ($\tau = 1$ and the failure of (C) force cell 4).** Let $F$ be data of T5-R with $\tau(F) = 1$, and let (C) fail for $F$. Then $F$ lies in cell 4, and $N_2$ has no henselian good pair. Equivalently, each datum of T5-R with $\tau = 1$ in cell 1, 2 or 3 satisfies (C).

Status: a result of this project from the hr research notes, checked by the referee report on them, which points it out as a side result. It extends Exercise 3 of Section 9.94 from cell 3 to cells 1, 2 and 3. For cell 2 with $\lambda_1 < \infty$ the stronger fact (T2) holds: such data never have $\tau = 1$.

This statement is not in Lean.

*Proof.* By Lemma 9.99.3, part 2, $F$ is an NG base. By part 1, it lies in cell 4. $\square$

**Example 9.99.5 (the field $F_{ex}$ is an NG base with $\tau = 1$).** Let $F_{ex}$ be the field of Setting 9.71.6. It is a datum of T5-R with $\tau = 1$ (Theorem 9.71.8, parts 4 and 6). It is of pure Type I, and it lies in cell 4 (Proposition 9.79.13, part 4). So (C) fails for it, and by Lemma 9.99.3, part 2, it is an NG base. Corollary 9.79.3 gives the same conclusion directly: $F_{ex}^h$ has no henselian good pair. So (SEP-NG)$_{\tau=1}$ is not vacuous. Note that M($F_{ex}$) holds (Corollary 9.96.22). This does not decide whether the separable immediate steps over $F_{ex}^h$ are HR. Proposition 9.99.17 shows what M has to give for this: M on the fields $G$ that generate the steps, not M on $F_{ex}$.

Status: an example written for this section. It combines the cited statements.

This statement is not in Lean.

**Remark 9.99.6 ((SEP-NG) in place of (TERM)).** Theorem 9.99.7 below shows that, for T5-HR, (TERM) can be replaced by (SEP-NG). We compare the two.

1. (TERM)$_{\tau=2}$ implies (SEP-NG)$_{\tau=2}$. Indeed, an NG base with $\tau = 2$ lies in cell 4, and (TERM) fails for it (Lemma 9.99.3, part 3). So under (TERM)$_{\tau=2}$ there is no NG base with $\tau = 2$, and (SEP-NG)$_{\tau=2}$ holds because its hypothesis is empty. The converse is not known (Question 9.99.19).
2. At $\tau = 1$ no form of (TERM) helps. Each NG base with $\tau = 1$ lies in cell 4 and has no henselian good pair, so (TERM) fails at each of them, and $F_{ex}$ is one of them. That (TERM) on all of cell 4 is false is known (Proposition 9.24.18, part 3, Corollary 9.79.5, the status line of Theorem 9.51.5, and Remark 9.79.10). (SEP-NG)$_{\tau=1}$ asks for less. It asks for a presentation of each separable step over the base, not for a good pair of the base itself. No instance of it is known to be false.
3. So the form of (TERM) that remains open is (TERM)$_{\tau=2}$ (Corollary 9.79.5, part 2), and for T5-HR it is enough to know the weaker statement (SEP-NG)$_{\tau=2}$.

Status: a remark of this project from the hr research notes, checked by the referee report on them. Part 2 restates known facts, with the sources named.

This statement is not in Lean.

### Part B. The reduction

The proof of Theorem 9.51.5, part 2, runs an induction on the degree of a separable step. At each step it meets a new base. If the base has a henselian good pair, it uses (SEP) or (TERM). We keep this induction, but we split the case of a base where (C) fails into two cases with Theorem 9.94.7. Then (TERM) is never needed.

**Theorem 9.99.7 ((HR-R) is equivalent to (SEP) and (SEP-NG)).** Fix $\tau_0 \in \{1, 2\}$. The following statements are equivalent.

- (a) (HR-R) holds for all data of T5-R with $\tau = \tau_0$.
- (b) (SEP-NG)$_{\tau_0}$ holds, and, if $\tau_0 = 2$, (SEP) holds.
- (c) (SEP-NG)$^{\min}_{\tau_0}$ holds, and, if $\tau_0 = 2$, (SEP)$^{\min}$ holds.

In particular, (HR-R)$_{\tau=1}$ is equivalent to (SEP-NG)$_{\tau=1}$, and (HR-R)$_{\tau=2}$ is equivalent to (SEP) together with (SEP-NG)$_{\tau=2}$. The proof uses neither (TERM) nor (PURE).

Status: a result of this project from the hr research notes, checked by the referee report on them, which found no gap, with its repairs R1 to R3. It is relative to the cited statements, with their status: Theorem 9.51.2 (so to Section 9.10, which has had no outside reading, to Theorem 4.1.2 and to Theorem 3.57.5), Theorem 9.94.7, Theorem 9.93.2, part 2 (so to Theorem 9.93.1 and Theorem 7.2.12, or to Theorem 9.93.7), Proposition 9.94.4, part 5, Proposition 9.24.31, Lemma 9.51.4 and Lemma 9.24.16. For $\tau_0 = 1$ the dependence on Section 9.10 comes through Cases A and B1 of the proof, and this method cannot remove it. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (a) implies (b). An NG base with $\tau = \tau_0$ is a datum of T5-R with $\tau = \tau_0$, so (SEP-NG)$_{\tau_0}$ is a special case of (a). Let $\tau_0 = 2$. A datum of the hypothesis of (SEP) is a datum of T5-R in cell 2 with $\lambda_1 < \infty$, so it has $\tau = 2$ by (T2). So (SEP) is a special case of (a) too.

(b) implies (c). The minimal forms are special cases.

(c) implies (a). Fix data $F$ of T5-R with $\tau(F) = \tau_0$. Let $D(F)$ be the set of the data $(x, s_1, s_2)$ of Target T5 for fields $F' = k(x, s_1, s_2) \subseteq \tilde\Omega$ such that $F$ is algebraic over $F'$. For $F' \in D(F)$ put $N' = h(F')$. By (T4), $\tau(F') = \tau_0$, at most one distance of $F'$ is infinite, and the setting holds for $F'$ with the same $\tilde\Omega$ and $\mathbb{M}$. For $d \ge 1$ consider the claim:

P($d$): for each $F' \in D(F)$ and each finite separable immediate extension $L$ of $N'$ in $\tilde\Omega$ with $[L : N'] \le d$, the field $L$ is HR.

The claim P($d$) is about all of $D(F)$ at once. This is the point of the proof: the induction changes the base.

P(1) holds, since then $L = N' = h(k(x, s_1, s_2))$. Let $d \ge 2$, and assume P($d - 1$). Let $F' \in D(F)$, and let $L$ be as in P($d$) with $[L : N'] = d$. We split into cases.

Case A: one distance of $F'$ is infinite. Then the data of $F'$ are in case (i) or in case (ii) of Theorem 9.51.2, and $m \ge 2$, because $F$ is a datum of T5-R (Section 9.1). Part 3 of that theorem, for the data of $F'$ and the field $L$, says that $L$ is HR. For $\tau_0 = 2$ this case does not occur (Lemma 9.24.16).

Case B: both distances of $F'$ are finite. Then $F'$ is a datum of T5-R with $\lambda_1(F') < \infty$.

- Case B1: (C) holds for $F'$. Then Theorem 9.51.2, case (iii), part 3, says that $L$ is HR. For $\tau_0 = 2$ this case does not occur, by (T1) and (T5).
- Case B2: (C) fails for $F'$, and $N'$ has a henselian good pair $(u, v)$. By (T3) for the data of $F'$, the elements $(x, u, v)$ are data of T5-R for $K' = K_0(u, v)$, in cell 2 with $\lambda_1 < \infty$, and $h(K') = N'$. Also $[\hat F' : \hat F'^p] = p^{m+2}$, so $\tau(F') = 2$ by (T1), and $\tau_0 = 2$. The hypothesis of (SEP) holds for the data of $K'$ (Definition 9.24.17, part 5, with (T6) for the type over $h(K_0(u))$). The field $F$ is algebraic over $F'$, and $F' \subseteq N' = h(K')$ is algebraic over $K'$. So $K' \in D(F)$. Put $B = K'$.
- Case B3: (C) fails for $F'$, and $N'$ has no henselian good pair. Then $F'$ is an NG base with $\tau(F') = \tau_0$. Put $B = F'$.

In Cases B2 and B3 we have $h(B) = N'$. The degree $[L : N']$ is finite and at least 2, so there is a field $L_1$ with $N' \subsetneq L_1 \subseteq L$ such that no field lies strictly between $N'$ and $L_1$. For example, take $L_1 \ne N'$ of least degree over $N'$. The extension $L_1/N'$ is finite, separable and immediate, because $L/N'$ is. In Case B2, (SEP)$^{\min}$ for the data of $K'$ applies, and it is part of (c) since $\tau_0 = 2$. In Case B3, (SEP-NG)$^{\min}_{\tau_0}$ for the NG base $F'$ applies. So there are $s'_1, s'_2 \in L_1$ with $L_1 = h(k(x, s'_1, s'_2))$. Put $F'' = k(x, s'_1, s'_2)$.

We check that $F'' \in D(F)$. The field $L_1$ is a finite immediate extension of $h(F')$ for the data of $F'$, so Lemma 9.6.5, part 1, says that $(x, s'_1, s'_2)$ are data of Target T5 for $F''$. Here is the direct reason. The field $L_1$ has transcendence degree $m + 2$ over $k$ and is algebraic over $F''$, so $x, s'_1, s'_2$ are algebraically independent. Each field between $K_0$ and $L_1$ has the value group $\Gamma$ and the residue field $k$, because $L_1/N'$ and $N'/K_0$ are immediate. So $K_0(s'_1)/K_0$ and $F''/K_0(s'_1)$ are immediate, and the valuation has rank one. Next, $F$ is algebraic over $F'$, $F' \subseteq N' \subseteq L_1$, and $L_1$ is algebraic over $F''$. So $F$ is algebraic over $F''$, and $F'' \in D(F)$.

Now $h(F'') = L_1$, because $L_1$ is henselian and the henselization of $F''$ in $L_1$ is $L_1$ ((R6) of Section 9.60). The extension $L/L_1$ is finite, separable and immediate, and $[L : L_1] = d/[L_1 : N'] < d$. By P($d - 1$) for $F''$, the field $L$ is HR. This proves P($d$) for all $d$.

The end. Let $L$ be a finite immediate extension of $N_2$ in $\tilde\Omega$, separable or not. By Proposition 9.24.31 there are $s_1, s_2 \in L$ such that $(x, s_1, s_2)$ are data of Target T5 for $F' = k(x, s_1, s_2)$, $N' = h(F') \subseteq L$, and $L/N'$ is finite, separable and immediate. The field $F$ lies in $L$, and $L$ is algebraic over $F'$, so $F' \in D(F)$. P($[L : N']$) says that $L$ is HR. So (HR-R) holds for $F$. $\square$

The theorem gives the corrected form of two earlier results.

**Corollary 9.99.8 (the corrected forms of Theorem 9.51.5 and Proposition 9.24.34).**

1. If (SEP-NG)$_{\tau=1}$ holds, then (HR-R) holds for all data of T5-R with $\tau = 1$. This is Theorem 9.51.5, part 2, with (TERM) and (SEP) replaced by (SEP-NG)$_{\tau=1}$. (SEP) is not needed here, because (SEP)$_{\tau=1}$ holds (Corollary 9.94.11, part 3).
2. If (SEP) and (SEP-NG)$_{\tau=2}$ hold, then (HR-R) holds for all data of T5-R with $\tau = 2$. This is Proposition 9.24.34, part 3, with (TERM)$_{\tau=2}$ replaced by (SEP-NG)$_{\tau=2}$.
3. In these forms the hypotheses are also necessary for the conclusion "(HR-R) holds for all data of T5-R with $\tau = \tau_0$". They are not known to be necessary for (HR-R) at one given field $F$.
4. If (SEP) and (SEP-NG) hold, then (HR-R) holds, and in particular (PURE) holds.

Status: a result of this project from the hr research notes, checked by the referee report on them, with its repair R4 on the meaning of "necessary" in part 3. It is relative as Theorem 9.99.7 is.

This statement is not in Lean.

*Proof.* Parts 1 to 3 are Theorem 9.99.7 for $\tau_0 = 1$ and for $\tau_0 = 2$. For part 4, each datum of T5-R has $\tau \in \{1, 2\}$ (Proposition 9.8.6), so parts 1 and 2 cover all of them, and (PURE) is a part of (HR-R). $\square$

**Example 9.99.9 (Case B2 at the field $F_*$).** Let $F_*$ be the field of Example 9.9.10. It is a datum of T5-R with $\tau(F_*) = 2$ (Example 9.9.10, parts 3 and 5), and it lies in cell 3 (Corollary 9.18.2). So (C) fails for it by (T1) and (T5). By Corollary 9.18.2, $t_1$ has the transcendental type over $k(x, t_2)$, so $(t_2, t_1)$ is a good pair that generates $F_*$, and by (T6) it is a henselian good pair of $F_*^h$. In Case B2 of the proof, Theorem 9.94.7 gives the datum $K' = K_0(t_2, t_1) = F_*$ with the data $(x, t_2, t_1)$. For these data the first coordinate is $t_2$, with $\operatorname{dist}(t_2, K_0) < \infty$ (Theorem 9.94.7, part 1), and $F_*$ lies in cell 2. So the same field is in cell 3 for one order of the generators and in cell 2 for the other order. For a separable immediate step over $F_*^h$, the proof of Theorem 9.99.7 calls (SEP) for the data $(x, t_2, t_1)$. It never needs (TERM) at $F_*$. Here (TERM) holds anyway, by Proposition 9.24.18, part 2.

Status: an example written for this section. It combines the cited statements.

This statement is not in Lean.

**Remark 9.99.10 (on the proof of Theorem 9.99.7).**

1. The proof does not compose henselian rationality along a tower. It changes the base. After each minimal step it classifies the new base $F''$ again, in Cases A, B1, B2 and B3. This is why P($d$) is stated for all of $D(F)$.
2. At $\tau_0 = 1$, a tower of special steps can produce data with an infinite distance (Proposition 9.24.34, part 1, and Remark 9.24.35). Case A handles them: Theorem 9.51.2, cases (i) and (ii), covers every finite immediate step over such a base, separable or not. Both distances are never infinite (Lemma 9.51.4, part 3).
3. Case B2 is where Section 9.94 enters. Before Section 9.94, a base where (C) fails and that has a henselian good pair was not known to be a datum of cell 2. Theorem 9.51.5 needed (TERM) there. Now such a base is a datum of cell 2 with the same henselization, and its minimal steps are a case of (SEP). So (SEP-NG) is needed only on the bases where (TERM) fails.
4. Case B2 forces $\tau_0 = 2$. So for $\tau_0 = 1$ only Cases A, B1 and B3 occur, and (SEP) never enters. This is the reason for part 1 of Corollary 9.99.8.

Status: a remark of this project from the hr research notes, checked by the referee report on them.

This statement is not in Lean.

### Part C. The cell $\lambda_1 = \lambda_2 = \infty$

Now we turn to the data with $\lambda_2 = \infty$. Theorem 9.51.2 covers $\lambda_1 < \infty = \lambda_2$. The cell $\lambda_1 = \lambda_2 = \infty$ was open for $m \ge 2$ (Section 9.51, item 6 of What stays open). Its data have $\tau = 0$, since $F \subseteq \hat K_0$ (Proposition 9.60.3, part 1). Only the dense purely inseparable steps of Proposition 3.60.17, part 2, were known to be HR. The key fact for this cell is a statement about the complete field $\hat K_0$.

**Lemma 9.99.11 ($\hat K_0$ is algebraically maximal).** Let $m \ge 1$. Then $\hat K_0$ has no proper immediate algebraic extension. That is, each algebraic extension $L'$ of $\hat K_0$ in $\mathbb{M}$ with the value group $\Gamma$ and the residue field $k$ is equal to $\hat K_0$.

Status: the statement is Theorem 6.23.8 for $m \ge 2$, since the toric base of Section 6.23 is the closure of $k(x)$ in a Hahn field, so it is valued isomorphic to $\hat K_0$ over $K_0$. The proof below is a second proof. It is a result of this project from the hr research notes, checked by the referee report on them, with its repair R5. It deduces the statement from (M1) of Section 3.55, so from Volume 5, Corollary 4.5.6, and so from [Kuh10]. Remark 6.23.9, part 1, says that the handbook does not deduce the statement on the completion from the statement on the henselization. This proof makes that deduction. It also covers $m = 1$. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Write $K = \hat K_0$. It is complete of rank one, so it is henselian ((R1) of Section 9.60), and $\nu$ has a unique extension to each algebraic extension of $K$. The field $K_0$ is dense in $K$, so $K$ has the value group $\Gamma$ and the residue field $k$. The henselization $C = h(K_0)$ lies in $K$ ((R6) of Section 9.60). By (M1) of Section 3.55, which is (R3) of Section 9.60 with $H = K$, the field $C$ is algebraically maximal.

Let $L'$ be an immediate algebraic extension of $K$ in $\mathbb{M}$. Each element $y \in L'$ gives a finite extension $K(y)$, and $K(y)$ is immediate, because its value group and its residue field lie between those of $K$ and of $L'$. So it suffices to treat a finite immediate extension $L'$.

Step 1: each element of $L'$ that is separable over $K$ lies in $K$. Let $\alpha \in L'$ be separable over $K$, with minimal polynomial
$$f = X^n + f_{n-1}X^{n-1} + \dots + f_0 = (X - \alpha_1)\cdots(X - \alpha_n), \qquad \alpha = \alpha_1,$$
and assume that $n \ge 2$. Put $\delta = \max_{i \ne j}\nu(\alpha_i - \alpha_j)$. It is finite, since $f$ is separable. Put
$$c_0 = \min_{0 \le j < n}\frac{\min(\nu(f_j), 0)}{n - j} \le 0,$$
and choose a real number $M_0 \ge 0$ with $(M_0 + nc_0)/n > \delta$. Since $K_0$ is dense in $K$, there is a monic $g = X^n + g_{n-1}X^{n-1} + \dots + g_0 \in K_0[X]$ with $\nu(f_j - g_j) > M_0$ for each $j$. Then $\nu(g_j) \ge \min(\nu(f_j), M_0) \ge \min(\nu(f_j), 0)$.

Let $\beta \in \mathbb{M}$ be a root of $g$. If $\nu(\beta) < \min_j\nu(g_j)/(n - j)$, then $\nu(\beta^n) < \nu(g_j\beta^j)$ for each $j < n$, and $g(\beta) \ne 0$. So $\nu(\beta) \ge \min_j\nu(g_j)/(n - j) \ge c_0$. Since $c_0 \le 0$ and $0 \le j \le n$, we get $j\nu(\beta) \ge nc_0$ for each $j$, whatever the sign of $\nu(\beta)$. So
$$\nu(f(\beta)) = \nu(f(\beta) - g(\beta)) \ge \min_j(\nu(f_j - g_j) + j\nu(\beta)) \ge M_0 + nc_0.$$
The value $\nu(f(\beta))$ is the sum of the $\nu(\beta - \alpha_i)$. So some $i$ has $\nu(\beta - \alpha_i) \ge (M_0 + nc_0)/n > \delta \ge \nu(\alpha_i - \alpha_j)$ for each $j \ne i$. Krasner's lemma over the henselian field $K$ (Theorem 4.2.9) gives $K(\alpha_i) \subseteq K(\beta)$. Since $[K(\beta) : K] \le n = [K(\alpha_i) : K]$, we get $K(\beta) = K(\alpha_i)$.

A $K$-automorphism of $\tilde\Omega$ sends $\alpha$ to $\alpha_i$, and it keeps $\nu$, because the extension of $\nu$ is unique. So $K(\alpha_i)$ is immediate over $K$, like $K(\alpha) \subseteq L'$. The element $\beta$ is algebraic over $K_0$, so $C(\beta)$ is a finite extension of $C$ inside $K(\beta) = K(\alpha_i)$. Its value group lies in $\Gamma$, and its residue field is $k$. The field $C$ has the value group $\Gamma$ and the residue field $k$. So $C(\beta)/C$ is immediate. The field $C$ is algebraically maximal, so $\beta \in C \subseteq K$. Then $n = [K(\beta) : K] = 1$, which is false. So $\alpha \in K$. Note that the proof needs neither that $\beta$ is separable nor that $g$ is irreducible.

So $K$ is separably closed in $L'$, and $L'/K$ is purely inseparable.

Step 2: $K = K^p(x)$. Since $k$ is perfect, $K_0 = K_0^p(x)$, and $K_0$ is the sum of the spaces $K_0^px^e$ for $e \in \{0, \dots, p - 1\}^m$. Here $x^e = x_1^{e_1}\cdots x_m^{e_m}$. Frobenius is an isomorphism of fields from $K$ onto $K^p$ with $\nu(a^p) = p\nu(a)$, so $K^p$ is complete. The ring $V = K^p[x]$ is the sum of the spaces $K^px^e$. It is a domain of finite dimension over the field $K^p$, so it is a field. It is a finite extension of the complete field $K^p$ of rank one, so it is complete [Kuh-book], and it is closed in $\mathbb{M}$. It contains $K_0$, so it contains $K$. Also $V \subseteq K$. So $K = K^p(x)$, and $K$ is the sum of the spaces $K^px^e$.

Step 3: $L' = K$. Assume that $L' \ne K$. Take $y \in L' \setminus K$. By Step 1, $y^{p^e} \in K$ for some $e \ge 1$. Take the least such $e$, and put $z = y^{p^{e-1}}$. Then $z \notin K$, and $a = z^p \in K$. By Step 2,
$$a = \sum_ec_e^px^e, \qquad c_e \in K, \quad e \in \{0, \dots, p - 1\}^m.$$
Put $x^{e/p} = \prod_i(x_i^{1/p})^{e_i}$ in $\mathbb{M}$. The $p$-th root is unique in characteristic $p$, so $z = \sum_ec_ex^{e/p}$. Put $w = z - c_0$, where $c_0$ is the coefficient of $e = 0$. Then $w \in L'$. Since $z \notin K$, some $c_e$ with $e \ne 0$ is not zero, and $w \ne 0$. For $e \ne 0$ with $c_e \ne 0$,
$$\nu(c_ex^{e/p}) = \nu(c_e) + \frac1p\sum_ie_i\nu(x_i), \qquad \nu(c_e) \in \Gamma.$$
The values $\nu(x_i)$ form a basis of $\Gamma$, and $0 \le e_i \le p - 1$. So these values lie in pairwise different classes of $\frac1p\Gamma/\Gamma$, and none of these classes is 0 (Exercise 4). So the terms of $w$ have pairwise different values, $\nu(w)$ is the least of them, and $\nu(w) \notin \Gamma$. This is false, because $L'$ is immediate over $K$. So $L' = K$. $\square$

The two halves of the proof treat the two kinds of defect in characteristic $p$. Step 1 handles separable defect. It moves an element close to $K_0$ with Krasner's lemma, and then it uses that $C$ has no defect. Steps 2 and 3 handle inseparable defect. A purely inseparable step of degree $p$ adds $p$-th roots of the $p$-basis $x$, and these roots have new values.

**Example 9.99.12 (Step 3 for $p = 2$ and $m = 2$).** Let $p = 2$, $m = 2$, $\gamma_i = \nu(x_i)$, and let $z \in \mathbb{M}$ with $z^2 = a \in K = \hat K_0$ and $z \notin K$. Write $a = c_{00}^2 + c_{10}^2x_1 + c_{01}^2x_2 + c_{11}^2x_1x_2$ with $c_{ij} \in K$. Then
$$w = z - c_{00} = c_{10}x_1^{1/2} + c_{01}x_2^{1/2} + c_{11}(x_1x_2)^{1/2}.$$
The three terms have values in the classes of $\gamma_1/2$, $\gamma_2/2$ and $(\gamma_1 + \gamma_2)/2$ in $\frac12\Gamma/\Gamma \cong (\mathbb{Z}/2)^2$. These classes are the three nonzero elements of this group. So the nonzero terms have pairwise different values, and $\nu(w) \notin \Gamma$. For instance, if $a = x_1(1 + x_2)^2$, then $w = z = x_1^{1/2}(1 + x_2)$, and $\nu(w) = \gamma_1/2$. So $K(z)/K$ is never immediate. This is the reason why the cell $\lambda_1 = \lambda_2 = \infty$ has no immediate purely inseparable step outside $\hat K_0$. Proposition 3.60.17, part 2, finds the same thing for one step $N_2(\theta)$: such a step is immediate if and only if $\theta \in \hat K_0$.

Status: an example written for this section, by a direct computation.

This statement is not in Lean.

Now the theorem. Its proof puts each finite immediate extension of $N_2$ inside $\hat K_0$, and then Kuhlmann's theorem on the closure of $C$ gives the presentation.

**Theorem 9.99.13 (T5-HR in the cell $\lambda_1 = \lambda_2 = \infty$).** Let the data of Target T5 have $\lambda_1 = \lambda_2 = \infty$, with any $m \ge 1$. Let $L$ be a field with $N_2 \subseteq L \subseteq \tilde\Omega$ such that $L/N_2$ is finite and immediate. Then:

1. $L \subseteq \hat K_0$, and $\operatorname{dist}(z, C) = \infty$ for each $z \in L$.
2. $L$ is HR: $L = h(k(x, T_1, T_2))$ for some $T_1, T_2 \in L$.
3. If $m \ge 2$, then $L/N_2$ is purely inseparable.

So Target T5-HR holds for these data.

Status: a result of this project from the hr research notes, checked by the referee report on them, with its repairs R5 and R6. It is relative to Theorem 9.50.16, part 2 (so to [ER2, Theorem 2.3], through Theorem 2.6.7), and to Lemma 9.99.11 (so to (M1) of Section 3.55, Volume 5, Corollary 4.5.6, and [Kuh10]); in place of Lemma 9.99.11 one can use Theorem 6.23.8 for $m \ge 2$. What is new: the handbook had T5-HR for each $L$ in the closure of $C$ (Theorem 9.50.16) and the dense steps of Proposition 3.60.17, part 2. This theorem shows that in this cell every finite immediate $L$ lies in the closure of $C$. It closes item 6 of What stays open of Section 9.51, and it corrects the third remark after Theorem 9.51.2, which calls this cell not covered. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Since $\lambda_1 = \infty$, $t_1 \in \hat K_0$. So $E \subseteq \hat K_0$, and since $\hat K_0$ is closed in $\mathbb{M}$, the closure of $E$ lies in $\hat K_0$. Since $\lambda_2 = \infty$, $t_2$ lies in the closure of $E$. So $F \subseteq \hat K_0$, and $\hat F = \hat K_0$. Henselizations are taken in $\tilde\Omega$, and $\hat F$ is henselian, so $C \subseteq N_2 \subseteq \hat K_0$ ((R6) of Section 9.60).

Let $w_1, \dots, w_n$ be a basis of $L$ over $N_2$, and let $L\hat K_0$ be the compositum in $\tilde\Omega$. It is the sum of the spaces $\hat K_0w_j$, so it is a finite extension of $\hat K_0$. The field $L$ is dense in it. Indeed, let $z = \sum_jc_jw_j$ with $c_j \in \hat K_0$. Take $b_j \in K_0$ with $\nu(c_j - b_j)$ large. Then
$$\nu\Big(z - \sum_jb_jw_j\Big) \ge \min_j(\nu(c_j - b_j) + \nu(w_j))$$
is large, and $\sum_jb_jw_j \in L$. So for each $z \ne 0$ in $L\hat K_0$ there is $y \in L$ with $\nu(z - y) > \nu(z)$. Then $\nu(z) = \nu(y) \in \Gamma$. If $\nu(z) = 0$, the residue of $z$ is the residue of $y$, which lies in $k$. So $L\hat K_0$ is immediate over $\hat K_0$. By Lemma 9.99.11, $L\hat K_0 = \hat K_0$, so $L \subseteq \hat K_0$. Since $K_0 \subseteq C$ and $K_0$ is dense in $\hat K_0$, $\operatorname{dist}(z, C) = \infty$ for each $z \in L$.

(2) This is Theorem 9.50.16, part 2, with part 1 as its hypothesis.

(3) This is Theorem 9.50.16, part 3. $\square$

So the hypothesis of Theorem 9.50.16, part 2, which looked like a strong condition on $L$, is automatic in this cell. For $m \ge 2$, part 3 also says something on the shape of $L$: the separable part of $L/N_2$ is trivial. This agrees with Theorem 9.51.2, second remark after it: a separable immediate step over $N_2$ is never dense, and in this cell every immediate step is dense.

**Example 9.99.14 (a datum with $m = 1$).** Let $F$ be the field of Example 9.9.11. It is a datum of Target T5 with $m = 1$ and $\lambda_1 = \lambda_2 = \infty$. By Theorem 9.99.13 each finite immediate extension $L$ of $N_2$ lies in $\hat K_0$, and it is HR. Here part 3 does not apply, and $L/N_2$ may be separable. For $m = 1$ this is not new: Theorem 9.2.4, part 1, gives $\lambda_1 = \lambda_2 = \infty$ for every datum with $m = 1$, and Theorem 9.50.16, part 1, gives part 1 of Theorem 9.99.13 directly. The new content of Theorem 9.99.13 is the case $m \ge 2$, where $\Gamma$ is dense and the inseparable defect of Step 3 of Lemma 9.99.11 can occur over $N_2$.

Status: an example written for this section. It combines the cited statements.

This statement is not in Lean.

### Part D. All of Target T5-HR

The two theorems together reduce all of Target T5-HR to the two separable statements.

**Corollary 9.99.15 (T5-HR is equivalent to (SEP) and (SEP-NG)).** The following statements are equivalent.

- (a) Target T5-HR holds for all data of Target T5, for all $m$.
- (b) (SEP) and (SEP-NG) hold.
- (c) (SEP)$^{\min}$ and (SEP-NG)$^{\min}$ hold.

Status: a result of this project from the hr research notes, checked by the referee report on them. It is relative as Theorems 9.99.7 and 9.99.13 are, and also to Section 9.10 through Theorem 9.51.2, case (i), for the cell $\lambda_1 < \infty = \lambda_2$. The proof has not had an outside reading.

This statement is not in Lean. Lean has a form of the direction from (b) to (a), in which (SEP-NG) at $\tau = 1$ is Theorem 9.112.9 and so is not a hypothesis: `Singularity.T5PerfectDensity.targetT5HR_of_sep_of_closureCoordinateIn` gives Target T5-HR from (SEP), (SEP-NG)$_{\tau=2}$ and the named statement `ClosureCoordinateIn p`, and with the open statements of T5-R `Singularity.T5PerfectDensity.targetT5_of_sep_of_closureCoordinateIn` gives Target T5.

*Proof.* (b) and (c) are equivalent by Theorem 9.99.7, for $\tau_0 = 1$ and $\tau_0 = 2$.

(c) implies (a). Let the data of Target T5 be given. If $m = 1$, T5-HR holds by Theorem 9.50.16, parts 1 and 2. Let $m \ge 2$. If $\lambda_2 < \infty$, the data are data of T5-R, with $\tau \in \{1, 2\}$ (Proposition 9.8.6). So Theorem 9.99.7 for $\tau_0 = \tau$ gives T5-HR. If $\lambda_1 < \infty = \lambda_2$, Theorem 9.51.2, case (i), part 3, gives it. If $\lambda_1 = \lambda_2 = \infty$, Theorem 9.99.13 gives it.

(a) implies (b). (SEP) and (SEP-NG) are special cases of (HR-R), which is a part of Target T5-HR. $\square$

So Target T5-HR has exactly three open parts:

1. (SEP), which is (SEP)$_{\tau=2}$ (Corollary 9.94.11, part 3). It is about the data of cell 2 with $\lambda_1 < \infty$. All of them have full $p$-degree and $\tau = 2$. Status note (Section 9.116): still open. Section 9.116 shows that at $\tau = 2$ HR is a density condition, that a minimal step is an Artin-Schreier step exactly when it is Galois, and that the other minimal steps are $cX^q - X = u$ over $N_2$. For the Galois minimal steps every known sufficient condition reduces to (Alt1') for some presentation (Theorem 9.116.14). For the non-Galois steps of degree $p$ in Setting H the twisted Theorem 9.28.27 holds with no tame descent (Corollary 9.116.54). The open case is Question 9.116.41.
2. (SEP-NG)$_{\tau=2}$. It is about the bases of cell 4 with $\tau = 2$ and no henselian good pair. These bases contain (O2). The statement holds if (TERM)$_{\tau=2}$ holds (Remark 9.99.6, part 1).
3. (SEP-NG)$_{\tau=1}$. It is about the bases of pure Type I with $\tau = 1$, all in cell 4. $F_{ex}$ is one of them.

In each part, only minimal separable steps are needed.

### Part E. What we know about (SEP-NG)

The known route to (SEP) is Section 9.76. It builds a presentation of $L$ on a first coordinate $s_1$ whose first level $E_{s_1} = h(k(x, s_1))$ has condition (i), and it uses Question 9.59.26 for the second coordinate. The first result says that this route cannot reach (SEP-NG).

**Proposition 9.99.16 (the route of Section 9.76 does not reach the NG bases).** Let $F'$ be a datum of T5-R in cell 4 such that $h(F')$ has no henselian good pair. Assume that Question 9.59.26 has a positive answer. Then (S1)$_{F'}$ fails: no $s_1 \in h(F')$, transcendental over $K_0$, has (FD) and (i) with $h(F')/E_{s_1}$ separable. In particular, this holds at every NG base.

Status: a result of this project from the hr research notes, checked by the referee report on them, with its repair R7. It is relative to Theorems 9.70.15 and 9.59.22, so to Theorem 2.6.8 [ER2], and Theorem 9.59.22 is also relative to Proposition 9.59.20. It extends the text after Corollary 9.76.6 from the field $F_{ex}$ to all such fields. The proof uses only that $F'$ lies in cell 4 and has no henselian good pair. It does not use the failure of (C). The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Assume that $s_1$ is such an element. Take a tower of Theorem 9.59.22, part 1, for $s_1$ and the data of $F'$. Its base is algebraically maximal (Corollary 9.70.4, part 2). So the positive answer to Question 9.59.26 gives (DEG-p) for this tower (the status line of Question 9.59.26, as in the proof of Corollary 9.76.6, part 2). The data of $F'$ are data of T5-R in cell 4, and Theorem 9.70.15 holds there for each $\tau$. It gives a henselian good pair $(s_1, s)$ of $h(F')$. This is false. The last claim follows from Lemma 9.99.3, part 1. $\square$

So if Question 9.59.26 has a positive answer, (SEP-NG) needs a first coordinate $s_1$ whose first level is not separable-algebraically maximal, or a method of a different kind. If Question 9.59.26 has a negative answer, the route of Section 9.76 fails for (SEP) too.

The second result translates henselian rationality of a step into property M. It does not need the NG property, so we state it for all data of T5-R with $\tau = 2$.

**Proposition 9.99.17 (HR of a step and property M).** Let $F'$ be data of Target T5 with $m \ge 1$. Let $L$ be a finite immediate extension of $N' = h(F')$ in $\tilde\Omega$. Write $L = N'(\theta_1, \dots, \theta_r)$, and put $G = F'(\theta_1, \dots, \theta_r)$.

1. If M($G$) holds, then $L$ is HR.
2. Let $F'$ be a datum of T5-R with $\tau(F') = 2$. Let $L$ be HR, with $L = h(K_0(t'_1, t'_2))$ for $t'_1, t'_2 \in L$. Then $(x, t'_1, t'_2)$ are data of T5-R with $\tau = 2$, and if M($K_0(t'_1, t'_2)$) holds, then M($G$) holds.
3. So if Target T5-R holds for the data of T5-R with $\tau = 2$, and $\tau(F') = 2$, then $L$ is HR if and only if M($G$) holds. In particular, under T5-R, (SEP-NG)$_{\tau=2}$ is equivalent to M on the fields $G$ that generate the finite separable immediate extensions of $h(F')$, for the NG bases $F'$ with $\tau = 2$.

Status: a result of this project from the hr research notes, checked by the referee report on them, with its repair R8: the condition that $(G, x)$ is in Setting G is not a hypothesis, and the proof is complete. Part 1 is unconditional, relative to Theorem 9.77.2, so to Lemma 11.31.3 and Proposition 11.31.5. Part 2 is relative to Theorem 9.60.4. The equivalence of part 3 is conditional on T5-R, but only at the one datum $(x, t'_1, t'_2)$. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* We first check that $G$ is in $\mathcal{P}_m$ with the value basis $x$, and that $h_L(G) = L$. This is the argument of the proof of Proposition 9.91.13. The field $G$ is finite over $F'$, and the valuation on it has rank one. Also $\Gamma = \Gamma_{F'} \subseteq \Gamma_G \subseteq \Gamma_L = \Gamma$, and the residue field of $G$ is $k$. So $(G, \nu) \in \mathcal{P}_m$ (Definition 11.31.9), and $x$ is a value basis of $G$. The field $L$ is finite over the henselian field $N'$, so it is henselian (Theorem 4.2.11, part 4). The henselization $h_L(G)$ contains $h_L(F') = N'$ and the $\theta_i$, so $h_L(G) = L$. Thus $G^h = L$.

(1) By Theorem 9.77.2, part 1, for $(G, x)$, there are $t'_1, t'_2 \in G$ with $h(k(x, t'_1, t'_2)) = G^h = L$. So $L$ is HR. Theorem 9.77.2 has no hypothesis on $\tau_x(G)$.

(2) Put $F'' = K_0(t'_1, t'_2)$. The field $L$ is a finite immediate extension of $h(F')$ for the data of $F'$, so $(x, t'_1, t'_2)$ are data of Target T5 for $F''$ (Lemma 9.6.5, part 1). The field $F'$ lies in $L$, and $L$ is algebraic over $F''$. So $F'$ is algebraic over $F''$, and Lemma 9.24.16, applied to the data of $F'$ with $\tau(F') = 2$, gives $\tau(F'') = 2$ and both distances of $F''$ finite. So $(x, t'_1, t'_2)$ are data of T5-R with $\tau = 2$.

Now assume M($F''$). The pair $(G, x)$ is in Setting G, because $(G, \nu) \in \mathcal{P}_m$ and $x$ is a value basis (the paragraph after the definition of Setting G in Section 9.60). Also $F'$ is in Setting G with the same $x$, $G/F'$ is algebraic, and $\tau_x(F') = \tau(F') = 2$. So $\tau_x(G) = 2$ by Lemma 9.60.1. We have $t'_1, t'_2 \in G^h = L$ and $G^h = h(K_0(t'_1, t'_2))$. So Theorem 9.60.4, part 3, for $(G, x)$, gives M($G$).

(3) Part 1 gives one direction. For the other, T5-R (Definition 9.1.4) at the data $(x, t'_1, t'_2)$ of part 2 gives M($K_0(t'_1, t'_2)$), and part 2 gives M($G$). The last claim follows, since an NG base with $\tau = 2$ is a datum of T5-R with $\tau = 2$. $\square$

So, under T5-R, (SEP-NG)$_{\tau=2}$ is property M on certain fields $G$ that are finite over the bases. This is a different form of the statement, not a proof of it. The fields $G$ are in general not rational, so the results on rational fields, such as Target T* of Section 9.96, do not apply to them directly.

The two remaining parts of (SEP-NG) are open. We state them as questions.

**Question 9.99.18 ((SEP-NG)$_{\tau=1}$).** Let $F'$ be a datum of T5-R with $\tau(F') = 1$ of pure Type I. Is each finite separable immediate extension of $h(F')$ in $\tilde\Omega$ HR? Equivalently (Theorem 9.99.7), does (HR-R) hold for all data of T5-R with $\tau = 1$?

Status: open. A question of this project from the hr research notes, checked by the referee report on them. The question is not vacuous: $F_{ex}$ is such a base (Example 9.99.5). By Lemma 9.99.3 all such bases lie in cell 4. By Theorem 9.99.7 it is enough to treat the minimal steps. At the bases with $\delta = 1$ the answer is yes: (SEP-NG) and (HR-R) hold with no outside input beyond Theorem 4.1.2, Theorem 9.11.3 and the inputs of Theorem 9.99.7 (Corollary 9.103.14 and Theorem 9.103.15). With no outside input beyond Theorem 4.1.2 and Section 9.10, (SEP-NG) holds on the Krasner class, which contains (O1-K) and $F_{ex}$ (Proposition 9.102.24). The question is open at $\delta = 2$ outside the Krasner class. An earlier positive answer for all bases used [KT18, Lemma 2.4], or Proposition 9.55.7, part 2, equivalently (LOC*) (Corollaries 9.102.26 and 9.102.27). Section 9.104 refutes the direction of [KT18, Lemma 2.4](b) that this answer used, and it shows that (LOC*) and Proposition 9.55.7, part 2, are false. So Corollary 9.102.27 is vacuous. The question is not refuted: for $p \ge 3$ the counterexample $F_\pi$ of Section 9.104 lies in the Krasner class (Proposition 9.80.15, parts 2 and 3, and Corollary 9.80.16, part 4), and for $p = 2$ it is open (Question 9.80.18). Whether $F_{ex}^h$ has a proper finite separable immediate extension is Question 9.102.32. Status note: Section 9.107 settles $F_\pi$ at $p = 2$. For every admissible choice, $t_1$ is Krasner approximable over $L$, M($F_\pi$) holds, and $F_\pi$ is not in R_bi (Theorem 9.107.54 and Corollaries 9.107.55 and 9.107.56). For each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$, (SEP-NG) holds at $F_\pi$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, part 3). So $F_\pi$ does not refute the question for any $p$. The question stays open only on the residual class of Corollary 9.103.20, part 3: $\tau = 1$, $\delta = 2$, outside the Krasner class, with an algebraic part that is dense in neither order. Status note (Section 9.112): the answer is yes, for every $\delta$ and every $p$, also on the residual class named here (Theorem 9.112.9 and Corollary 9.112.11).

This statement is not in Lean.

**Question 9.99.19 ((SEP-NG)$_{\tau=2}$ and (O2)).** Does (SEP-NG)$_{\tau=2}$ hold? A weaker form: is every NG base with $\tau = 2$ a field of (O2)?

Status: open. A question of this project from the hr research notes, checked by the referee report on them. (SEP-NG)$_{\tau=2}$ holds if there is no NG base with $\tau = 2$, and by Lemma 9.99.3, part 3, this is the statement (TERM)$_{\tau=2}$. Each field of (O2) is an NG base with $\tau = 2$ (Lemma 9.99.3, part 3). The difference between the two classes is the class of the fields of cell 4 with $\tau = 2$, with no henselian good pair, that have a datum of Theorem 9.4.6 (Definition 9.10.15, part 3). We do not know whether this class is empty. Property M at $\tau = 2$ gives a presentation inside the field (Theorem 9.77.2), not a henselian good pair, so M does not decide the question.

This statement is not in Lean.

### What stays open

1. (SEP), on the data of cell 2 with $\lambda_1 < \infty$. All of them have $\tau = 2$. Only minimal steps are needed (Theorem 9.99.7). Status note (Section 9.116): still open. Section 9.116 shows that at $\tau = 2$ HR is a density condition, that a minimal step is an Artin-Schreier step exactly when it is Galois, and that the other minimal steps are $cX^q - X = u$ over $N_2$. For the Galois minimal steps every known sufficient condition reduces to (Alt1') for some presentation (Theorem 9.116.14). For the non-Galois steps of degree $p$ in Setting H the twisted Theorem 9.28.27 holds with no tame descent (Corollary 9.116.54). The open case is Question 9.116.41.
2. (SEP-NG)$_{\tau=2}$ (Question 9.99.19), and whether every NG base with $\tau = 2$ lies in (O2).
3. (SEP-NG)$_{\tau=1}$ (Question 9.99.18). A first test is an explicit finite separable immediate step over $F_{ex}^h$ that is not of the kinds of Proposition 9.24.34, part 1. Such a step is either HR, or it gives a counterexample to Target T5-HR. The separable towers over $h(E)$ and $h(K_0(t_2))$ of Theorem 9.71.8, part 1, and Theorem 9.71.9, part 2, do not give such a step: they lie in $F_{ex}^h$ (Theorem 9.71.8, part 5, and Step 8 of its proof). Section 9.102 shows that each such step over $F_{ex}^h$ is HR, relative to Theorem 4.1.2, and descends to $h(K_0(t_2))$ (Corollary 9.102.10 and Proposition 9.102.11). Whether one exists is Question 9.102.32. Status note (Section 9.112): closed by Theorem 9.112.9 and Corollary 9.112.11.
4. A method for (SEP-NG) with a first coordinate whose first level is not separable-algebraically maximal (Proposition 9.99.16).
5. A proof of Theorem 9.99.7 at $\tau_0 = 1$ without Section 9.10, and an outside reading of Section 9.10.
6. The Lean form of this section.

### Exercises

1. Let $F$ be a datum of T5-R in cell 1. Show directly that $(t_2, t_1)$ is a henselian good pair for $N_2$. *Hint:* $t_1 \in \hat K_0$, and $\hat K_0$ lies in the closure of $k(x, t_2)$. Then use Lemma 9.24.15.
2. Show that (TERM)$_{\tau=2}$ implies (SEP-NG)$_{\tau=2}$. *Hint:* Lemma 9.99.3, part 3, and Proposition 9.24.18, part 3.
3. Let $N'$ be a field, and let $L/N'$ be a finite extension with $L \ne N'$. Show that there is a field $L_1$ with $N' \subsetneq L_1 \subseteq L$ such that no field lies strictly between $N'$ and $L_1$. Show also that $[L : L_1] < [L : N']$. *Hint:* take $L_1 \ne N'$ with $[L_1 : N']$ as small as possible, and use the tower law.
4. Let $\gamma_1, \dots, \gamma_m$ be a basis of $\Gamma$, and let $e, e' \in \{0, \dots, p - 1\}^m$. Show that $\frac1p\sum_ie_i\gamma_i - \frac1p\sum_ie'_i\gamma_i \in \Gamma$ only if $e = e'$. Deduce the claim on the classes in Step 3 of Lemma 9.99.11. *Hint:* the difference lies in $\Gamma$ if and only if $p$ divides each $e_i - e'_i$, and $|e_i - e'_i| < p$.
5. In Step 1 of Lemma 9.99.11, take $n = 2$, $f = X^2 - \varepsilon$ with $p \ne 2$ and $\nu(\varepsilon) > 0$. Compute $\delta$ and $c_0$. Show that each $M_0 > 2\nu(\varepsilon)$ works. *Hint:* the roots are $\pm\sqrt\varepsilon$, so $\delta = \nu(\varepsilon)/2$, and $c_0 = 0$.
6. Let $k$ be perfect. Show that $K_0 = k(x)$ is the sum of the spaces $K_0^px^e$, $e \in \{0, \dots, p - 1\}^m$, and that $[K_0 : K_0^p] = p^m$. *Hint:* $K_0^p = k(x_1^p, \dots, x_m^p)$ because $k = k^p$, and $x_i$ has degree $p$ over $K_0^p(x_1, \dots, x_{i-1})$.
7. In the proof of Theorem 9.99.13, show that $L\hat K_0$ is the sum of the spaces $\hat K_0w_j$. *Hint:* the sum is a ring that is finite-dimensional over the field $\hat K_0$ and is a domain, so it is a field, and it contains $L$ and $\hat K_0$.
8. Let $F$ be a datum of T5-R with $\tau(F) = 1$ in cell 2. Show that (C) holds for $F$ in two ways: with Corollary 9.99.4, and with Corollary 9.94.11, part 3. *Hint:* for the second way, show that $\lambda_1 = \infty$, so $F$ lies in cell 1, and apply Lemma 9.99.2 and Lemma 9.99.3, part 2.
9. In Proposition 9.99.17, show that $h_L(G) = L$ without the claim that $G \in \mathcal{P}_m$. *Hint:* $h_L(G)$ is henselian and contains $F'$, so it contains $h_L(F') = N'$. It also contains each $\theta_i$.

### What this section does not prove

1. It does not prove (SEP), (SEP-NG)$_{\tau=1}$ or (SEP-NG)$_{\tau=2}$. So it does not prove Target T5-HR. It reduces it to these statements (Corollary 9.99.15).
2. It does not prove that (SEP-NG)$_{\tau=2}$ implies (TERM)$_{\tau=2}$. Only the other direction holds (Remark 9.99.6).
3. It does not prove (HR-R) at one given field $F$ from the hypotheses of Theorem 9.99.7 restricted to $F$. The proof applies the hypotheses to new data.
4. It does not prove Target T5-R. Proposition 9.99.17 uses T5-R as a hypothesis at one datum.
5. It does not decide whether any separable immediate step over $F_{ex}^h$ is HR.
6. It does not formalize any statement in Lean.

### The next step

The reduction leaves three separable statements on minimal steps. The most concrete test is at $F_{ex}$: find an explicit finite separable immediate step over $F_{ex}^h$ that is not of the kinds of Proposition 9.24.34, part 1, and decide whether it is HR. Artin-Schreier steps are natural candidates, but those of Proposition 9.6.10 are already HR (Proposition 9.24.34, part 1(d)). A step that is not HR would be a counterexample to Target T5-HR. For (SEP), the route of Section 9.76 through (S1) and Question 9.59.26 stays open, and by Proposition 9.99.16 it can serve only cell 2. For (SEP-NG)$_{\tau=2}$ the first question is whether every NG base with $\tau = 2$ lies in (O2). In Lean, the first targets are Lemma 9.99.2 and Lemma 9.99.11, Step 3, which needs only the valuation of a sum of terms with distinct values.

### Status

- Definition 9.99.1, Lemmas 9.99.2 and 9.99.3, Corollary 9.99.4, Theorem 9.99.7, Corollary 9.99.8, Lemma 9.99.11, Theorem 9.99.13, Corollary 9.99.15, Propositions 9.99.16 and 9.99.17, and Questions 9.99.18 and 9.99.19 are a result of this project from the hr research notes, checked by the referee report on them. The report found no false step and no gap. Its repairs concern status lines, citations and wording.
- The repairs. R1: the relative status of Theorem 9.99.7. R2: the attribution of (T1) to the status line of Theorem 9.93.2. R3: the short route to $\tau_0 = 2$ in Case B2, with the remark that $K' \in D(F)$. R4: the meaning of "necessary" in Corollary 9.99.8, part 3. R5: Lemma 9.99.11 is a second proof of Theorem 6.23.8. R6: the relative status of Theorem 9.99.13, and the earlier text that it closes. R7: the relative status of Proposition 9.99.16, and its use of cell 4 alone. R8: Proposition 9.99.17 with a full proof, with no Setting G hypothesis, for all data of T5-R with $\tau = 2$. R9: the facts on (TERM) in Remark 9.99.6, part 2, are known, with sources.
- Changed from the research notes: their lemma on the algebraic closure of $\hat F'$ is replaced by Lemma 9.51.4, part 1, as the report asks. Lemma 9.99.2 is split off from the proof of Lemma 9.99.3. Part 4 of Corollary 9.99.8 and parts 1 and 3 of Proposition 9.99.17 are stated in a more general form, with the same proofs. The notes propose the separable towers of Theorem 9.71.8, part 1, and Theorem 9.71.9, part 2, as test steps over $F_{ex}^h$. These towers lie in $F_{ex}^h$, so What stays open, item 3, asks for other steps.
- Left out: the statement that (TERM) on all of cell 4 is false, which is known (Remark 9.99.6 cites it), the claim on the hypothesis of Theorem 9.51.5, part 2, which is already in its status line, and the heuristic remarks of the research notes.
- Written for this section, not yet refereed separately: Examples 9.99.5, 9.99.9, 9.99.12 and 9.99.14, and Remarks 9.99.6 and 9.99.10 in their present wording.
- Relativity: Theorem 9.99.7 and Corollaries 9.99.8 and 9.99.15 rest on Section 9.10 through Theorem 9.51.2. Theorem 9.99.13 rests on [ER2] through Theorem 9.50.16 and on [Kuh10] through (M1) of Section 3.55. Proposition 9.99.16 rests on [ER2] through Theorems 9.59.22 and 9.70.15. Proposition 9.99.17 rests on Theorems 9.77.2 and 9.60.4.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is to change the base after each minimal step, so that only minimal separable steps over two kinds of bases remain, and to use Theorem 9.94.7 to send each base with a henselian good pair where (C) fails to cell 2. The second is that $\hat K_0$ has no immediate algebraic extension at all. Separable defect dies by Krasner's lemma and the defectless field $C$. Inseparable defect dies because the $p$-th roots of the $p$-basis $x$ have new values. In the cell $\lambda_1 = \lambda_2 = \infty$ this puts every finite immediate extension of $N_2$ in the closure of $C$, where Kuhlmann's theorem applies.

- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Theorem 2.3, through Theorem 2.6.7 and Theorem 9.50.16, in Theorem 9.99.13. Theorem 2.6.8, through Theorems 9.59.22 and 9.70.15, in Proposition 9.99.16.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Volume 5, Corollary 4.5.6, and (M1) of Section 3.55, in Lemma 9.99.11. Through Theorem 4.1.2 and Theorem 9.51.2, in Theorem 9.99.7.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a finite extension of a complete field of rank one is complete, in Lemma 9.99.11.

Cross-references: Section 3.55 ((M1)), Section 3.57 (Theorem 3.57.5), Section 3.60 (Proposition 3.60.17, Remark 3.60.18), Section 4.1 (Theorem 4.1.2), Section 4.2 (Theorems 4.2.9 and 4.2.11), Section 6.23 (Theorem 6.23.8, Remark 6.23.9), Section 7.2 (Theorem 7.2.12), Section 9.1 (Definitions 9.1.1, 9.1.4 and 9.1.5, Lemma 9.1.2, the cells), Section 9.2 (Theorem 9.2.4), Section 9.4 (Theorem 9.4.6), Section 9.6 (Lemma 9.6.5), Section 9.8 (Definition 9.8.1, Lemma 9.8.5, Proposition 9.8.6), Section 9.9 (Examples 9.9.10 and 9.9.11), Section 9.10 (Corollary 9.10.10, Proposition 9.10.11, Definition 9.10.15), Section 9.11 (Theorem 9.11.3, Lemma 9.11.11, Theorem 9.11.17), Section 9.12 (Theorem 9.12.2), Section 9.18 (Corollary 9.18.2), Section 9.24 (Lemmas 9.24.15 and 9.24.16, Definition 9.24.17, Propositions 9.24.18, 9.24.31 and 9.24.34, Remark 9.24.35), Section 9.50 (Theorem 9.50.16), Section 9.51 (Theorems 9.51.2 and 9.51.5, Lemma 9.51.4), Section 9.59 (Proposition 9.59.20, Theorem 9.59.22, Question 9.59.26), Section 9.60 (Setting G, (R1), (R3), (R6), Lemma 9.60.1, Proposition 9.60.3, Theorem 9.60.4, Corollary 9.60.7), Section 9.70 (Corollary 9.70.4, Theorem 9.70.15), Section 9.71 (Setting 9.71.6, Theorems 9.71.8 and 9.71.9), Section 9.74 (Definition 9.74.1), Section 9.76 ((S1), Corollary 9.76.6), Section 9.77 (Theorem 9.77.2), Section 9.79 (Corollaries 9.79.3 and 9.79.5, Remark 9.79.10, Proposition 9.79.13), Section 9.80 (Proposition 9.80.15, Corollary 9.80.16, Question 9.80.18), Section 9.91 (Proposition 9.91.13), Section 9.93 (Theorems 9.93.1, 9.93.2 and 9.93.7), Section 9.94 (Proposition 9.94.4, Theorem 9.94.7, Corollary 9.94.11, Exercise 3), Section 9.96 (Corollary 9.96.22), Section 11.31 (Lemma 11.31.3, Proposition 11.31.5, Definition 11.31.9).
