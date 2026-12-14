---
title: The one variable step
nodes: [SG0V10170K, SG0V10170M]
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The one variable step

Theorem 17.3.2 makes one polynomial at a time into a monomial. Local monomialization asks for a finite set $\Psi$ of elements of $l(U)$, and for every affine model. Both are cheap. A finite set of rational functions in $U$ is put into one polynomial, the product of all numerators and denominators; in a regular local ring the factors of a monomial are monomials. And Lemma 13.2.5 says that one affine model suffices. This gives the one variable property $\mathrm{OV}_d$ of Definition 14.3.2, under Statements O and X in transcendence degree $d$, which are proved in Lean over perfect fields, and with it the induction of Chapter 14 runs.

### The one variable property

**Theorem 17.4.1 (the one variable property).** Fix $d \ge 1$, and assume Statements O and X in transcendence degree $d$. Then $\mathrm{OV}_d$ holds.

Node: SG0V10170K · Lean: `Singularity.Monomialization.oneVariableProperty_of_statementO_X`

Lean: in one big field $\Omega$, with Theorem 13.3.7 from `Singularity.Monomialization.henselizationInvariance`. The formal statement takes Statement O as a hypothesis, `Singularity.Monomialization.StatementOIn`, which Lean proves for $k$ of characteristic $p$ and $\Omega$ algebraically closed, as `Singularity.Monomialization.statementOIn_of_isAlgClosed`; so Statement O stays among the hypotheses of the theorem. The formal statement also takes Statement X as a hypothesis, `Singularity.Monomialization.StatementXIn`. For $k$ perfect of characteristic $p$ Lean proves Statement X as `Singularity.Monomialization.statementX_of_perfect`, which gives it in every big field, but the formal statement still takes it, so Statement X stays among the hypotheses of the theorem.

*Proof.* By Definition 14.3.2, $\mathrm{OV}_d$ is an implication whose hypothesis is $\mathrm{LM}_d(\Omega)$; so assume $\mathrm{LM}_d(\Omega)$. By Proposition 14.3.5(b) it is enough to show that $l(U)$ has LM for every state $(l, U)$ with $\operatorname{trdeg}_kl = d$ and $|U| < 1$. Fix such a state.

*Step 1: one model.* Write $l = k(b_1, \dots, b_s)$ with $b_i \ne 0$, and replace $b_i$ by $b_i^{-1}$ when $|b_i| > 1$. Then $A = k[b_1, \dots, b_s]$ is a finitely generated $k$-algebra with fraction field $l$ and $|b| \le 1$ for all $b \in A$, so it is an affine model of $l$. Since $|U| < 1$, the ring $A_0 = A[U]$ is an affine model of $l(U)$. By Lemma 13.2.5 it suffices to show: for every finite $\Psi \subseteq l(U)^\times$ there is a monomial chart of $l(U)$ with monomial denominators over $A_0$ of which every element of $\Psi$ is a monomial.

*Step 2: one polynomial.* Let $\Psi \subseteq l(U)^\times$ be finite. Each $g \in \Psi$ is a quotient $G_g(U)/H_g(U)$ with $G_g, H_g \in l[Y]$ nonzero; multiplying both by a common denominator of their coefficients, taken in $A \setminus \{0\}$, we may assume $G_g, H_g \in A[Y]$. Put
$$P = \prod_{g \in \Psi}G_gH_g \in A[Y],$$
a nonzero polynomial. Its value $P(U)$ is nonzero because $U$ is transcendental over $l$.

*Step 3: a chart.* By Theorem 17.3.2, whose hypotheses are $\mathrm{LM}_d(\Omega)$ and Statements O and X in transcendence degree $d$, the property $\mathrm{RC}(l, U, P)$ holds. Apply it with the small integral polynomial $h = 0$, the affine model $A$ and the empty set: there is a resolving chart $C = (R; x_1, \dots, x_r; y; W)$ for $(l, U, P; A, \emptyset)$. By Definition 15.2.1, $C$ is a monomial chart of $l(U)$ with monomial denominators over $A[U] = A_0$, and $P(U)$ is a monomial of $C$, say $P(U) = e\,x^a$ with $e \in R^\times$ and $a \in \mathbb Z^r$.

*Step 4: the factors.* The ring $R$ is factorial, and $x_1, \dots, x_r$ are pairwise non-associate primes of $R$ (Lemma 13.1.8(a) and (c)). Since $A_0 \subseteq R$, we have $P(U) \in R$. Write $a = a^+ - a^-$ with $a^+, a^- \in \mathbb N^r$ of disjoint supports. Then $x^{a^-}P(U) = e\,x^{a^+}$, so if $a^-_i > 0$, the prime $x_i$ divides $e\,x^{a^+}$, in which it does not occur; this is impossible, so $a^- = 0$ and $a \in \mathbb N^r$. Each $G_g(U)$ and each $H_g(U)$ lies in $A_0 \subseteq R$ and divides $P(U)$ in $R$. By Lemma 13.1.8(d), each of them is a monomial of $C$. A quotient of two monomials $e\,x^b$ and $e'\,x^{b'}$ is the monomial $(e/e')\,x^{b - b'}$. So every $g = G_g(U)/H_g(U) \in \Psi$ is a monomial of $C$.

Steps 1 to 4 and Lemma 13.2.5 show that $l(U)$ has LM, and Proposition 14.3.5(b) gives $\mathrm{OV}_d$. $\square$

Two of the reductions behind Proposition 14.3.5 deserve a word, since they are where the terminal pair of Chapter 14 is used. Given a function field $K$ with a terminal pair $(l, T)$, Lemma 14.3.4 replaces $T$ by $U = c^NT$ with $|U| < 1$, so that $(l, U)$ is a state with $l(U) = l(T)$. And $K$ and $l(T)$ have the same henselization, so Theorem 13.3.7 transfers LM from $l(T)$ to $K$. Neither step sees the polynomial $P$; the whole difficulty is in Theorem 17.3.2.

The chart in Step 3 makes the elements of $\Psi$ monomials, but not necessarily adapted ones, and it has monomial denominators over the one model $A_0$ only. Lemma 13.2.5 repairs both by a toric refinement. The hypothesis $\mathrm{LM}_d(\Omega)$ is used in Theorem 17.3.2 for fields other than $l$: for the fields $l(a)$ of the steps, and for the exchanged fields of Statements O and X (Remark 14.3.3).

### The arc valuation

We run the proof of Theorem 17.4.1 for the arc valuation, where every step can be done by hand. Let $p \ne 2$, let $h_0 \in x^5k[[x]]$ be transcendental over $k(x)$, and let $K = k(x, y)$ with the arc valuation $y \mapsto x + x^3 + h_0$, so that $|y - x - x^3| \le |x|^5$ with $|x| = e^{-1}$. Take
$$\Psi = \{y,\ y^2 - x^2,\ y - x\}.$$

*The state.* As in Example 14.4.7, $(k(x), y)$ is a terminal pair for $K$, and since $|y| = |x| < 1$ it is a state with $U = y$ (Lemma 14.3.4 with $N = 0$). Its distance is $0$, because the truncations of the series of $y$ lie in $k(x)$.

*The model and the polynomial.* Take $A = k[x]$, so $A_0 = k[x, y]$. All elements of $\Psi$ lie in $A_0$, so $H_g = 1$ and
$$P = Y(Y^2 - x^2)(Y - x) = Y(Y - x)^2(Y + x) \in k[x][Y].$$
The zeros of $P$ are $0$, $x$ (twice) and $-x$; they lie in $l = k(x)$, so none of them is in the disc $B_l(y) = \{y\}$, and $\mathrm{pot}(l, y, P) = 0$. The first measure entry is $0$, and Step 1 of the proof of Theorem 17.3.2 applies: Theorem 15.2.3 gives the chart. Here we can write it down.

*The chart.* The zero of $P$ closest to $y$ is $x$, with $|y - x| = |x|^3$; the others have $|y - 0| = |y + x| = |x|$. As in Example 15.2.5, put
$$\zeta = \frac{y - x}{x^3} = 1 + \frac{h_0}{x^3}, \qquad C = (k[x, \zeta]_{(x, \zeta - 1)};\ x;\ \zeta - 1;\ ).$$
Example 15.2.5 shows that $C$ is a monomial chart of $K$ with monomial denominators over $k[x, y]$ and that $y/x = 1 + x^2\zeta \in R_C$. In $C$,
$$y = x(1 + x^2\zeta), \qquad y - x = x^3\zeta, \qquad y + x = x(2 + x^2\zeta),$$
and $\zeta$, $1 + x^2\zeta$ and $2 + x^2\zeta$ are units of $R_C$, with residues $1$, $1$ and $2$. Hence
$$P(y) = x^8\,\zeta^2(1 + x^2\zeta)(2 + x^2\zeta)$$
is a monomial, and $C$ is a resolving chart for $(k(x), y, P; k[x], \emptyset)$.

*The factors.* The factors of $P(y)$ in $R_C$ are monomials, as Step 4 predicts:
$$y = x\cdot(1 + x^2\zeta), \qquad y - x = x^3\cdot\zeta, \qquad y^2 - x^2 = x^4\cdot\zeta(2 + x^2\zeta).$$
Here the rank is $1$ and the full monomial is $x$, so each of these elements, of absolute value less than $1$ and with a positive power of $x$, is already adapted, and no refinement is needed. This is the conclusion of Statement M for $A_0 = k[x, y]$ and $\Psi$, in the chart that Example 14.4.7 found by hand. Exercise 17.8.12 runs the same computation for the cusp $y^2 - x^3$ along a different arc.

### Local monomialization in transcendence degree n

With Theorem 17.4.1, the three inputs of Theorem 14.4.1 are accounted for: corank $0$ by Theorem 13.4.5, the one variable property by Theorem 17.4.1 under Statement X, which is proved in Lean over perfect fields, since Statement O is proved in Lean, and terminal pairs by Theorem 17.2.3 when some derivation is unbounded and by Statement T otherwise.

**Corollary 17.4.2 (local monomialization in transcendence degree $n$).** Fix $n \ge 1$. Assume Statements O and X in transcendence degree $d$ for $1 \le d \le n - 1$, and Statement $\mathrm T_n$. Then $\mathrm{LM}_m(\Omega)$ holds for $1 \le m \le n$, and every field finitely generated over $k$ of transcendence degree at most $n$, with a real absolute value trivial on $k$, has LM.

Node: SG0V10170M · Lean: `Singularity.Monomialization.lm_and_exists_hasLM_of_statements`

Lean: both conclusions, the second read through an isometric embedding into $\Omega$ whose image has LM, with Statement O as a hypothesis, `Singularity.Monomialization.StatementOIn`. Lean proves that hypothesis as `Singularity.Monomialization.statementOIn_of_isAlgClosed`, but the formal statement still takes it, so Statement O stays among the hypotheses of the corollary. The formal statement also takes Statement X as a hypothesis, `Singularity.Monomialization.StatementXIn`. For $k$ perfect of characteristic $p$ Lean proves Statement X as `Singularity.Monomialization.statementX_of_perfect`, which gives it in every big field, but the formal statement still takes it, so Statement X stays among the hypotheses of the corollary. The conclusion in the big field alone is `Singularity.Monomialization.lm_of_statements`, which takes Statements O, X and T as hypotheses; its hypothesis on Statement O is discharged by `Singularity.Monomialization.statementOIn_of_isAlgClosed`. The second conclusion, with a field of constants chosen in the proof, is `Singularity.Monomialization.exists_hasLM_of_statements`, which takes Statement $\mathrm T_n$ alone and obtains Statements O and X over a perfect field of characteristic $p$ from `Singularity.Monomialization.statementO_of_perfect` and `Singularity.Monomialization.statementX_of_perfect` (tamnd/singularity-lean#3378, tamnd/singularity-lean#3504). Lean proves Proposition 14.1.1(b), in the form `Singularity.Monomialization.HasIsometricEmbeddings`, as `Singularity.Monomialization.IsBigFieldConstants.hasIsometricEmbeddings`, from Kaplansky's uniqueness theorem (Appendix A.4.15), which Lean proves as `Singularity.Monomialization.kaplanskyUniqueness`. The conclusion for fields finitely generated over $k$, as LM at all embeddings, is `Singularity.Charts.hasLMAtAllEmbeddings_of_statements`, whose hypothesis on Statement O is discharged by `Singularity.Monomialization.statementOIn_of_isAlgClosed`. For $n = 3$ and $p > 0$, $\mathrm{LM}_m(\Omega)$ for $m \le 3$, with $\mathrm T_3$ from Corollary 17.2.14(b) and Statements O and X in transcendence degree $2$ from `Singularity.Monomialization.statementOIn_of_isAlgClosed` and `Singularity.Monomialization.statementX_of_perfect`, is `Singularity.Monomialization.lmInDim_le_three_of_statementOIn_two`, whose only hypotheses are the cited resolution theorems (tamnd/singularity-lean#3504).

*Proof.* We check the hypotheses of Corollary 14.4.2. By Theorem 17.4.1, $\mathrm{OV}_d$ holds for $1 \le d \le n - 1$. Let $L$ be a function field in $\Omega$ of positive corank and transcendence degree at most $n$. If $L$ does not have bounded derivations, it has a terminal pair by Theorem 17.2.3. If it has bounded derivations, it has a terminal pair by Statement $\mathrm T_n$ (Statement 17.2.9). So every function field in $\Omega$ of positive corank and transcendence degree at most $n$ has a terminal pair, and Corollary 14.4.2 gives the conclusion. $\square$

For $n = 1$ the corollary assumes nothing, since there are no $d$ with $1 \le d \le 0$ and every function field in $\Omega$ of transcendence degree $1$ has corank $0$; it is Corollary 14.4.3. For $n = 2$ it uses Statements O and X over bases of transcendence degree $1$, which are proved in Lean over perfect fields, and Statement T for fields of transcendence degree $2$ and corank $1$, the fields of Question 17.2.11. [Both are proved over a perfect field, by Corollary 22.3.5 and Corollary 17.2.14, which cite the resolution of surfaces; for $n = 2$ the conclusion is also Proposition 22.3.4]{.unproved latex-cmd="hbwarn"}.

**Figure 17.4.1 (the logical chart).** The proof of Corollary 17.4.2, with the result that supplies each arrow. Statements, which this book does not prove, are marked as such.

| input | supplied by | used in |
|---|---|---|
| LM in corank $0$ | Theorem 13.4.5 | Theorem 14.4.1(i) |
| $\mathrm{RC}$ for all states of transcendence degree $d$ | Theorem 17.3.2, from $\mathrm{LM}_d(\Omega)$, Statement O and Statement X | Theorem 17.4.1 |
| tame step | Theorem 15.5.3 | Theorem 17.3.2 |
| step in case W-out | Statement O (Statement 16.5.6), proved in Lean | Theorem 17.3.2 |
| step in case W-in | Statement X (Statement 16.6.4) | Theorem 17.3.2 |
| $\mathrm{OV}_d$ | Theorem 17.4.1, with Proposition 14.3.5 and Lemma 13.2.5 | Theorem 14.4.1(ii) |
| terminal pairs, some derivation unbounded | Theorem 17.2.3 | Theorem 14.4.1(iii) |
| terminal pairs, all derivations bounded | Statement T (Statement 17.2.9); Corollary 17.2.14 in transcendence degree $\le 3$ | Theorem 14.4.1(iii) |
| $\mathrm{LM}_m(\Omega)$, $m \le n$ | Theorem 14.4.1, Corollary 14.4.2 | Theorem 17.5.1 |

The chart refines the induction tree of Figure 14.4.1: each edge of the tree is labelled with the result that supplies it. Three rows are Statements; every other row is a result proved in Chapters 13 to 17.
