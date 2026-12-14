---
title: The induction
nodes: [SG0V10140E, SG0V10140F, SG0V10140G]
sources: [Abh56, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The induction

The pieces of the previous sections now fit into one induction on transcendence degree. A function field of corank $0$ is a leaf: Chapter 13 handles it directly. A function field of positive corank is reduced, through a terminal pair, to a one variable problem over a base of one less transcendence degree, and the one variable property turns LM for all fields of that smaller transcendence degree into LM for the field itself. The theorem below is an implication. It does not prove any of its three hypotheses; it says that they are all that is needed, and the remark after it says where each is proved.

### The theorem

**Theorem 14.4.1 (induction on transcendence degree).** Fix $n \ge 1$. Assume:

(i) every function field in $\Omega$ of corank $0$ and transcendence degree at most $n$ has LM;

(ii) $\mathrm{OV}_d$ holds for $1 \le d \le n - 1$ (Definition 14.3.2);

(iii) every function field in $\Omega$ of positive corank and transcendence degree at most $n$ has a terminal pair (Definition 14.2.1).

Then $\mathrm{LM}_d(\Omega)$ holds for $1 \le d \le n$, and every field $K$ finitely generated over $k$ of transcendence degree at most $n$, with a real absolute value trivial on $k$, has LM.

Node: SG0V10140E · Lean: `Singularity.Monomialization.lm_of_corankZero_oneVariable_terminal`, `Singularity.Monomialization.exists_hasLM_of_lmInDim`

Lean: the conclusion in the big field, `Singularity.Monomialization.lm_of_corankZero_oneVariable_terminal`; the last sentence, read through an isometric embedding into $\Omega$ whose image has LM, with Proposition 13.1.10(a) as a hypothesis, `Singularity.Monomialization.exists_hasLM_of_lmInDim`. For $k$ of characteristic $p$, Lean proves the first sentence of Proposition 13.1.10(a), in the form `Singularity.Monomialization.HasIsometricEmbeddings`, as `Singularity.Monomialization.IsBigFieldConstants.hasIsometricEmbeddings`, from Kaplansky's uniqueness theorem (Appendix A.4.15), which Lean also proves, `Singularity.Monomialization.kaplanskyUniqueness`.

*Proof.* We prove $\mathrm{LM}_d(\Omega)$ by induction on $d$, for $1 \le d \le n$.

*Base, $d = 1$.* Let $K$ be a function field in $\Omega$ of transcendence degree $1$. The absolute value is nontrivial on $K$, so $\lvert K^\times\rvert$ is a nontrivial subgroup of $\mathbb R_{>0}$ and $\operatorname{rr}(K) \ge 1$. Hence $\operatorname{cork}(K) = 1 - \operatorname{rr}(K) - s(K) \le 0$, and $\operatorname{cork}(K) = 0$ by Abhyankar's inequality. By (i), $K$ has LM.

*Step.* Let $2 \le d \le n$, assume $\mathrm{LM}_{d-1}(\Omega)$, and let $K$ be a function field in $\Omega$ of transcendence degree $d$. If $\operatorname{cork}(K) = 0$, then $K$ has LM by (i). Otherwise $\operatorname{cork}(K) \ge 1$, and (iii) gives a terminal pair $(l, T)$ for $K$, with $\operatorname{trdeg}_kl = d - 1$; note $1 \le d - 1 \le n - 1$. By (ii), $\mathrm{OV}_{d-1}$ holds, and its hypothesis $\mathrm{LM}_{d-1}(\Omega)$ is the induction hypothesis. So $K$ has LM. This proves $\mathrm{LM}_d(\Omega)$.

*The last sentence.* Let $K$ be finitely generated over $k$ with $\operatorname{trdeg}_kK \le n$ and a real absolute value $\lvert\cdot\rvert$ trivial on $k$. If $\lvert\cdot\rvert$ is trivial on $K$, then $K$ has LM by Proposition 13.1.9; this is where the perfectness of $k$ is used, through a separating transcendence basis. This case includes $\operatorname{trdeg}_kK = 0$, since then $K$ is finite over $k$ and the absolute value is trivial on $K$ by Lemma 14.1.2(a). If $\lvert\cdot\rvert$ is nontrivial on $K$, Proposition 14.1.1(b) gives an isometric $k$-embedding $\sigma\colon K \to \Omega$ whose image is a function field in $\Omega$ of the same transcendence degree, which is between $1$ and $n$. The image has LM by the first part, and LM passes from $\sigma(K)$ to $K$ along the isometric isomorphism $\sigma\colon K \to \sigma(K)$ by Proposition 13.1.10(b). $\square$

The induction is on the transcendence degree alone, not on the corank, and the step uses LM for every function field in $\Omega$ of transcendence degree $d - 1$, not only for the base $l$ of the chosen terminal pair. This is the reason for working in a single field $\Omega$ (Remark 14.1.6). The hypothesis (iii) is needed only for fields of positive corank; Lemma 14.2.2 shows that it cannot hold for any other.

**Corollary 14.4.2 (the induction with Chapter 13).** Fix $n \ge 1$. If $\mathrm{OV}_d$ holds for $1 \le d \le n - 1$ and every function field in $\Omega$ of positive corank and transcendence degree at most $n$ has a terminal pair, then $\mathrm{LM}_d(\Omega)$ holds for $1 \le d \le n$, and every field finitely generated over $k$ of transcendence degree at most $n$ with a real absolute value trivial on $k$ has LM.

Node: SG0V10140F · Lean: `Singularity.Monomialization.lm_and_exists_hasLM_of_oneVariable_terminal`

Lean: both conclusions, with Proposition 14.1.1(b) as a hypothesis, the second read through an isometric embedding into $\Omega$ whose image has LM. The conclusion in the big field alone is `Singularity.Monomialization.lm_of_oneVariable_terminal`. For $k$ of characteristic $p$, Lean proves Proposition 14.1.1(b), in the form `Singularity.Monomialization.HasIsometricEmbeddings`, as `Singularity.Monomialization.IsBigFieldConstants.hasIsometricEmbeddings`, from Kaplansky's uniqueness theorem (Appendix A.4.15), which Lean also proves, `Singularity.Monomialization.kaplanskyUniqueness`.

*Proof.* Hypothesis (i) of Theorem 14.4.1 holds for every $n$ by Theorem 13.4.5. $\square$

**Corollary 14.4.3 (transcendence degree one).** Every function field in $\Omega$ of transcendence degree $1$ has LM, and so does every field of transcendence degree at most $1$ over $k$ with a real absolute value trivial on $k$.

Node: SG0V10140G · Lean: `Singularity.Monomialization.lmInDim_one`, `Singularity.Monomialization.exists_hasLM_of_trdeg_le_one`

Lean: the first sentence is `Singularity.Monomialization.lmInDim_one`. The second sentence, read through an isometric embedding into $\Omega$ whose image has LM, with Proposition 13.1.10(a) as a further hypothesis, is `Singularity.Monomialization.exists_hasLM_of_trdeg_le_one`. For $k$ of characteristic $p$, Lean proves the first sentence of Proposition 13.1.10(a), in the form `Singularity.Monomialization.HasIsometricEmbeddings`, as `Singularity.Monomialization.IsBigFieldConstants.hasIsometricEmbeddings`, from Kaplansky's uniqueness theorem (Appendix A.4.15), which Lean also proves, `Singularity.Monomialization.kaplanskyUniqueness`.

*Proof.* Take $n = 1$ in Corollary 14.4.2. Hypothesis (ii) is empty. Hypothesis (iii) is empty as well: by the base step of Theorem 14.4.1 a function field in $\Omega$ of transcendence degree $1$ has corank $0$. $\square$

Corollary 14.4.3 goes no further than corank $0$, since in transcendence degree $1$ every function field in $\Omega$ has corank $0$. The first field for which the one variable property is needed is a function field of transcendence degree $2$ and corank $1$, such as the arc valuation of $k(x, y)$. Over a perfect field [these fields have LM by Proposition 22.3.4, which cites the resolution of surfaces]{.unproved latex-cmd="hbwarn"}; the one variable property gives a second route under Statement X in transcendence degree $1$, which is proved in Lean (Section 16.6), and [Corollary 22.3.5 deduces those from Proposition 22.3.4]{.unproved latex-cmd="hbwarn"}.

### Where the hypotheses are proved

**Remark 14.4.4 (the three hypotheses).** The three hypotheses of Theorem 14.4.1 are of different status.

(a) Hypothesis (i) is Theorem 13.4.5, proved in Chapter 13 in every transcendence degree.

(b) Hypothesis (ii) is Theorem 17.4.1, which proves $\mathrm{OV}_d$ under Statement O (Statement 16.5.6), which is proved in Lean, and Statement X (Statement 16.6.4), which is proved in Lean over perfect fields, for states of transcendence degree $d$. The proof goes through Proposition 14.3.5(b): it constructs charts for $l(U)$, with $(l, U)$ a state, by the measure induction of Section 17.3, which runs over the tame step of Chapter 15 and the wild steps of Chapter 16.

(c) Hypothesis (iii) is split in Section 17.2 by derivations. If some derivation of the field is unbounded along the valuation, Theorem 17.2.3 constructs a terminal pair whose base lies in $K^h$ (Proposition 17.2.2). If all derivations are bounded and the corank is positive, [a terminal pair is assumed: this is Statement T (Statement 17.2.9)]{.unproved latex-cmd="hbwarn"}. A monomial chart gives a terminal pair (Proposition 17.2.12), and [Corollary 17.2.14 proves Statement T in transcendence degree at most $3$ with charts from cited resolution theorems]{.unproved latex-cmd="hbwarn"}. Inside the present induction the charts cannot be taken from its conclusion $\mathrm{LM}_n$ (Remark 17.2.15).

Corollary 17.4.2 combines the three, and Theorem 17.5.1 deduces Statement M over perfect fields under [Statement T]{.unproved latex-cmd="hbwarn"}, with Statement X, which is proved in Lean over perfect fields, using the last sentence of Theorem 14.4.1. So Theorem 14.4.1 is proved, and LM in every transcendence degree is proved only under Statement X, which is proved in Lean over perfect fields, and [Statement T]{.unproved latex-cmd="hbwarn"}. In transcendence degree at most $1$ it is unconditional (Corollary 14.4.3), [in transcendence degree $2$ it holds by Proposition 22.3.4, which cites the resolution of surfaces and does not use Theorem 14.4.1]{.unproved latex-cmd="hbwarn"}, and in every transcendence degree it is unconditional in corank $0$ (Theorem 13.4.5).

**Remark 14.4.5 (chains of terminal pairs).** Let $K$ be a function field in $\Omega$ of corank $c \ge 1$, and suppose that terminal pairs exist where needed. A terminal pair $(l_1, T_1)$ for $K$ has a base of corank $c - 1$ (Lemma 14.2.2); if $c - 1 \ge 1$, a terminal pair $(l_2, T_2)$ for $l_1$ has a base of corank $c - 2$; and so on. Since corank $0$ fields have no terminal pairs, every such chain has exactly $c$ terminal pairs and ends at a field $l_c$ of corank $0$ and transcendence degree $\operatorname{trdeg}_kK - c = \operatorname{rr}(K) + s(K)$. The proof of Theorem 14.4.1 does not follow a single chain, however. Its step at $K$ uses $\mathrm{LM}_{d-1}(\Omega)$, a statement about all fields of transcendence degree $d - 1$, and the one variable step of Chapters 15 and 16 applies it to fields other than $l_1$ (Remark 14.3.3). The picture of the proof is the induction tree of Figure 14.4.1, whose levels are transcendence degrees and not fields.

**Figure 14.4.1 (the induction tree).** The proof of $\mathrm{LM}_n(\Omega)$, read from the top.

- Level $n$. A field $K$ of transcendence degree $n$. If $\operatorname{cork}(K) = 0$: a leaf, settled by (i). Otherwise: a terminal pair $(l, T)$ by (iii), and LM for $K$ follows from $\mathrm{OV}_{n-1}$ and level $n - 1$.
- Level $n - 1$. Every field of transcendence degree $n - 1$, not only $l$. Each is a leaf if its corank is $0$, and otherwise uses a terminal pair, $\mathrm{OV}_{n-2}$ and level $n - 2$.
- Levels $n - 2$ down to $2$: the same.
- Level $1$. Every field of transcendence degree $1$. All have corank $0$; all are leaves.

For the arc valuation of $k(x, y)$ the tree has two levels: the root $k(x, y)$, of corank $1$, with the terminal pair $(k(x), y)$ and the edge labelled $\mathrm{OV}_1$; and level $1$, all leaves, among them $k(x)$ and the finite extensions $k(x)(a)$ that the one variable step may meet.

**Remark 14.4.6 (the hypothesis on the base cannot be weakened).** In the step of Theorem 14.4.1 it is tempting to use only LM for the base $l$, which is a single field of smaller transcendence degree. This is not enough for the proof given in Chapters 15 to 17, which adjoins to $l$ elements of $l(U)^h$ and works over the larger base (Remark 14.1.6 and Remark 14.3.3). Nor can the terminal pair be dropped in favour of an arbitrary subfield of smaller transcendence degree. For E4, the subfield $k(x)$ has LM by Corollary 14.4.3, yet $(k(x), y)$ is not a terminal pair and not a state, and the one variable step does not apply: the new variable $y$ carries a value $e^{-\sqrt2}$ independent of the values of $k(x)$. For E4 the right tool is (i), since its corank is $0$. Terminal pairs are exactly the one variable extensions in which the new variable adds no value and no residue, up to finite index and algebraic extension, and these are the ones the one variable step treats.

### The arc valuation by hand

We run the induction on the arc valuation of $k(x, y)$, as far as this chapter can go, and show what the one variable step must provide in the simplest case.

**Example 14.4.7 (the arc valuation).** Let $h_0 \in x\mathbb F_p[[x]]$ be transcendental over $k(x)$ (Remark 14.1.7), put $h = x^4h_0 \in x^5k[[x]]$, and let $K = k(x, y)$ with
$$y \mapsto f = x + x^3 + h.$$
Then $f$ is transcendental over $k(x)$, since $h_0 = (f - x - x^3)/x^4$ is.

*Step 1: invariants.* The field $K$ lies in $k((x))$, whose value group is $\lvert x\rvert^{\mathbb Z}$ and whose residue field is $k$, and it contains $x$. So $\lvert K^\times\rvert = \lvert x\rvert^{\mathbb Z}$, $\kappa_K = k$, $\operatorname{rr}(K) = 1$, $s(K) = 0$ and $\operatorname{cork}(K) = 2 - 1 - 0 = 1$. The root of the induction tree is not a leaf.

*Step 2: a terminal pair and a state.* As in the example after Definition 14.2.1, $(k(x), y)$ is a terminal pair for $K$, with $l(T) = K$. Since $\lvert y\rvert = \lvert x\rvert < 1$, Lemma 14.3.4 applies with $U = y$ (Lemma 14.2.4 with the exponent $0$): $(k(x), y)$ is a state. Its distance is $\delta = 0$, because the polynomials $x + x^3 + \sum_{j \le N}b_jx^j$, with $h = \sum_jb_jx^j$, lie in $k(x)$ and are within $\lvert x\rvert^{N+1}$ of $y$ (Example 14.3.6(a)).

*Step 3: the base.* The base $k(x)$ has transcendence degree $1$ and corank $0$. It has LM by Theorem 13.4.5, or by Corollary 14.4.3. In fact $\mathrm{LM}_1(\Omega)$ holds, and the hypothesis of $\mathrm{OV}_1$ is satisfied.

*Step 4: what remains.* Theorem 14.4.1 with $n = 2$ reduces LM for $K$ to $\mathrm{OV}_1$, and Proposition 14.3.5(b) reduces it further to charts for the state $(k(x), y)$. Take the affine model $A = k[x, y]$ and $\Psi = \{\psi\}$ with $\psi = y^2 - x^2$. Put
$$\zeta = \frac{y - x}{x^3} = 1 + \frac{h}{x^3}, \qquad \lvert\zeta - 1\rvert = \frac{\lvert h\rvert}{\lvert x\rvert^3} \le \lvert x\rvert^2 < 1.$$
The new element $\zeta$ has the monomial denominator $x^3$, and $y = x + x^3\zeta$, so $B = k[x, \zeta]$ contains $A$, is a polynomial ring in $x$ and $\zeta$ (since $\operatorname{trdeg}_kK = 2$) and has fraction field $K$. The elements $x$ and $\zeta - 1$ have absolute value less than $1$, so the centre of the valuation on $B$ is the maximal ideal $\mathfrak p = (x, \zeta - 1)$, and $B_{\mathfrak p}$ is a regular local ring of dimension $2$ with regular system of parameters $x, \zeta - 1$. Now
$$y - x = x^3\zeta, \qquad y + x = x(2 + x^2\zeta).$$
If $p \ne 2$, then $\psi = x^4\,\zeta(2 + x^2\zeta)$, and $\zeta(2 + x^2\zeta)$ is a unit of $B_{\mathfrak p}$, since its value at the centre is $2 \ne 0$. If $p = 2$, then $\psi = (y - x)^2 = x^6\zeta^2$, and $\zeta^2$ is a unit of $B_{\mathfrak p}$. In both cases $\psi$ is a unit of $B_{\mathfrak p}$ times a monomial in the parameter $x$, and $\lvert\psi\rvert = \lvert x\rvert^4$ or $\lvert x\rvert^6$.

This is the conclusion of Statement M for $A$ and $\Psi$. The chart was found by hand because $\psi$ has the two simple zeros $\pm x$ in $k(x)$ (one double zero if $p = 2$), and $y$ is close to the zero $x$. For $p \ne 2$, Section 15.2 takes up the same example (Example 15.2.5) and shows that $B_{\mathfrak p}$ is a resolving chart in the sense of Definition 15.2.1. For other elements of $K$, such as $\psi(y)$ with zeros that are not in $k(x)$ or that are closer to $y$ than any element of $k(x)$, the chart cannot be read off, and the machinery of Chapters 15 and 16 is needed. The tree for this field is the two level tree described after Figure 14.4.1, and the induction stops here: the remaining edge $\mathrm{OV}_1$ is the content of Chapters 15 to 17.

The parameter $\zeta - 1 = h/x^3$ of the chart is not a power of $x$ times a unit of $B_{\mathfrak p}$: the elements $x$ and $\zeta - 1$ form a regular system of parameters, so $\zeta - 1 \notin xB_{\mathfrak p}$. The value group has rank $1$ while $B_{\mathfrak p}$ has dimension $2$, and the second parameter is not needed to write $\psi$. This is the trace of the corank in the chart: one direction of $K$ is not seen by the values.

Lean: for any $h_0 \in k((x))$ of order at least $1$ that is transcendental over $k(x)$. Step 1 is `Singularity.Monomialization.valueSet_eq_range_zpow`, `Singularity.Monomialization.adjoin_residueSet_eq_bot`, `Singularity.Monomialization.isMonomialChart_arc` and `Singularity.Monomialization.corank_arc`. Step 2 is `Singularity.Monomialization.arc_terminalPair`, `Singularity.Monomialization.isState_arc` and `Singularity.Monomialization.distance_arc`. In Step 3, the corank of $k(x)$ is `Singularity.Monomialization.corank_base`, and LM for $k(x)$, for $k$ perfect, is `Singularity.Monomialization.hasLM_base`. Step 4 is `Singularity.Monomialization.transcendental_arcPoint`, `Singularity.Monomialization.absVal_zeta_sub_one_le`, `Singularity.Monomialization.isMonomialChart_arcPoint` and `Singularity.Monomialization.adjoin_le_model_arcPoint`, with `Singularity.Monomialization.isMonomial_psi_of_two_ne_zero` for $p \ne 2$ and `Singularity.Monomialization.isMonomial_psi_of_two_eq_zero` for $p = 2$. The last remark is `Singularity.Monomialization.not_isMonomial_zeta_sub_one`.
