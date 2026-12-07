---
title: Punctual uniformization through the second coarsening
nodes: [SG000000BV, SG0000001J, SG0000001E]
sources: [AM69, Har, KK05, CP19, Lip78, Cut20, CLS]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Punctual uniformization through the second coarsening

Remark 12.47.12, item 1, leaves open the valuations of rank 3 and 4 that fail (C) and whose coarsening $w$ has a local ring of dimension $d = 1$ on the input. In rank 2, Theorem 12.47.10 settles this case by Theorem 12.18.61 on one projective model, and Theorem 12.18.61 is a statement about rank 2. In this section we treat ranks 3 and 4 with one idea: we pass through the second coarsening $v_2$, the coarsening of $v$ next finer than $w$. It has rank 2, it is centered at the point, and its own coarsening $w$ has a divisor as center. So Theorem 12.18.61 applies to $v_2$, and the rank reduction of Section 12.53 lifts the result from $v_2$ to $v$. Condition (C) enters that reduction only to make the coarsening centered at the point, and $v_2$ is centered there without (C). The cases split by the height of $\mathfrak{p}_w$. If $\operatorname{ht}\mathfrak{p}_w = 1$, the argument runs at $A$, and it gives punctual local uniformization and the pointwise step for every input. If $\operatorname{ht}\mathfrak{p}_w \ge 2$, it runs at the center of $v$ on a normal projective model, and it works exactly when $v_2$ is centered at that point.

The results are these.

1. *The two cases.* If $d = 1$, then $w$ is the coarsening $v_1$ of rank 1. If $\operatorname{ht}\mathfrak{p}_w = 1$, then $d = 1$ on every input. If $v$ is an Abhyankar valuation, so is $v_2$, and the residue field of $v_2$ has transcendence degree at most 2 in all cases (Lemma 12.57.1).
2. *The exponent without (C).* The exponent $N$ in the proof of Theorem 14.42.4, part 2, exists whenever $A_{\mathfrak{p}_w} = \mathcal{O}_w$ (Lemma 12.57.2). So Theorem 14.42.4, parts 2 and 3, hold over every field for the valuations with $\operatorname{ht}\mathfrak{p}_w = 1$, and among the valuations that fail (C), the rings $S_J$ exhaust $\mathcal{O}_v$ if and only if $\operatorname{ht}\mathfrak{p}_w = 1$ (Corollary 12.57.3). This answers the question of Remark 14.42.5 for these valuations.
3. *Rank reduction at any model.* Theorem 12.53.5, part 2, holds at every affine model $C$ of $v$, over every field, for every coarsening centered at the center of $C$, with no condition (C) (Theorem 12.57.4).
4. *Height one.* Let $k$ be algebraically closed, and let $v$ be an Abhyankar valuation of rank 2, 3 or 4 that fails (C), with $\operatorname{ht}\mathfrak{p}_w = 1$. Then $\mathrm{PLU}(A, v)$ holds, and $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form for every input $Y$. Among the Abhyankar valuations that fail (C), $\mathrm{PLU}(A, v)$ holds if and only if $\operatorname{ht}\mathfrak{p}_w = 1$ (Theorems 12.57.5 and 12.57.6). The same holds for some valuations that are not Abhyankar (Corollary 12.57.7).
5. *Punctual rings over a normal local ring.* A normalized blowup of a primary ideal gives a punctual local ring, and punctual local rings compose (Lemma 12.57.10). So the construction in the proof of Theorem 12.18.61 is punctual (Lemma 12.57.11). The layer index $\ell$ of Definition 12.57.9 cannot be lowered by a modification (Lemma 12.57.12).
6. *Height at least two.* Let $k$ be algebraically closed, let $v$ have rank 3 or 4 and $\operatorname{rr}(v) = 4$, and let $Y$ be an input with $d = 1$. If $\ell = 2$, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds (Theorem 12.57.13).
7. *The obstruction.* If $\ell \ge 3$, then punctual local uniformization fails at every affine model above the center of $v$ (Proposition 12.57.15). So the method of this section cannot reach these cases. Remark 12.57.16 lists what Theorem 12.47.11 covers, and Problem 12.57.19 states the rest.
8. *The field.* Lemmas 12.57.1, 12.57.2, 12.57.10, 12.57.12, Corollary 12.57.3 and Theorem 12.57.4 hold over every field. The results that use Theorem 12.18.61 are proved for $k$ algebraically closed. The case of an imperfect field is open (Remark 12.57.18).
9. *Examples.* Examples 12.57.8, 12.57.14 and 12.57.17 show the cases. They are illustrations only. The first two are toric inputs, so the method of Proposition 12.38.26 also repairs them.

The external inputs are Theorem 12.18.61, through its proof and Proposition 12.18.58, and so [KK05] through Lemma 12.18.54; local uniformization in transcendence degree at most 2 (Lemma 13.6.1, Proposition 13.6.2 and Theorem 13.6.5, from [Lip78]); and, in Theorem 12.57.4 when the coarsening has rank 1, Theorem 13.6.6 from [CP19] or the theorem of Zariski. We also use standard facts from [AM69] and [Har], and we cite [Cut20] and [CLS] in remarks. The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts, with the corrections listed in the Status subsection. Nothing here is in Lean.

### Conventions

We keep the Conventions of Sections 12.38 and 12.47, and those of Section 12.53 except its standing hypothesis on the characteristic. So $k$ is a field, and we say when we need more. $X$ is an integral regular quasi-projective 4-fold over $k$ with function field $K$, $s \in X$ is a closed point, $A = \mathcal{O}_{X, s}$ with maximal ideal $\mathfrak{m}$, and $X_s = \operatorname{Spec} A$. Inputs $(X, I, s, f \colon Y \to X_s)$, $Y^*$, $\mathrm{LU}^{\rm rel}(v, Y)$ and its blowup form are as in Sections 12.38 and 14.42. We fix an affine open neighbourhood $\operatorname{Spec} B_0$ of $s$. For a valuation centered at $s$, $B_0$ is an affine model with center $\mathfrak{b} = \mathfrak{m} \cap B_0$ and $(B_0)_{\mathfrak{b}} = A$ (Lemma 14.42.3).

Affine models, their centers, punctual ideals, punctual local rings, the rings $\mathcal{O}(C, J, \mu)$ and $\mu$-minimal elements are as in Sections 14.38 and 14.39. The intermediate ring lemma is Lemma 14.13.5, part 2. For a subring $C \subseteq \mathcal{O}_\mu$ we write $C_\mu$ for the localization of $C$ at its center. For a valuation $\mu$ centered at $s$ we write $S_J = \mathcal{O}(A, J, \mu)$. $\mathrm{PLU}(C)$ is Definition 14.39.4, part 2, and $\mathrm{PLU}(A, \mu)$ is Definition 14.42.2. Coarsenings are as in Section 12.53. A coarsening $v''$ is *finer* than a coarsening $v'$ if $\mathcal{O}_{v''} \subseteq \mathcal{O}_{v'}$.

Let $v$ be a valuation of $K$ centered at $s$, with value group $\Gamma$, residue field $\kappa_v$ and rank $r$. Its rank is at most its rational rank, which is at most 4 (Volume 3, Theorem 2.1.5). We call a valuation $\mu$ of a function field $L/k$ an *Abhyankar valuation* if $\operatorname{rr}(\mu) + \operatorname{trdeg}_k \kappa_\mu = \operatorname{trdeg}_k L$, as in Section 12.53. Sections 12.38 and 12.47 use the word for the case $\operatorname{rr}(v) = 4$. Over an algebraically closed field this is the case $\kappa_v = k$, and by Lemma 12.38.2 it is the case that decides whether an input is good.

Assume that $v$ fails (C). Then $w$ is the finest coarsening of $v$ that is not centered at $s$, and $\mathfrak{p}_w = \mathfrak{m}_w \cap A$, as before Proposition 12.38.22. The valuation $w$ is not trivial, because a nontrivial coarsening is not centered at $s$. So $\mathfrak{p}_w \ne 0$, and $\operatorname{ht}\mathfrak{p}_w \ge 1$. If a coarsening is centered at $s$, then so is every finer coarsening, because its maximal ideal is larger. So every coarsening finer than $w$ is centered at $s$. The rank of $v$ is finite and $w \ne v$, so there is a coarsening next finer than $w$. Let $H_1 = v(\mathcal{O}_w^\times)$, a convex subgroup of $\Gamma$ with $\Gamma/H_1 = wK$, and let $H_2$ be the largest convex subgroup of $\Gamma$ properly contained in $H_1$. We write $v_2$ for the coarsening along $H_2$. It is the coarsening next finer than $w$, and it is centered at $s$. The group $H_1/H_2$ has rank 1, so it is archimedean. For $x \in K^\times$ with $w(x) = 0$ we have $v_2(x) \in H_1/H_2$. In all the main results $w$ has rank 1, and then $v_2$ is the coarsening of rank 2. In that case we write $v_i$ for the coarsening of rank $i$, so $v_1 = w$.

For an input $Y$, $y_w = c_Y(w)$, $R_w = \mathcal{O}_{Y, y_w}$ and $d = \dim R_w$ are as in Section 12.47. So are $Y_1$ (Lemma 12.47.6), and, when $\kappa_v$ is algebraic over $k$, $\bar M$, $V$, $j \colon Y_1 \to V$ and $\bar x = j(c_{Y_1}(v))$ (Proposition 12.47.7). The letter $j$ always means this morphism.

### The two cases

The first lemma says what $d = 1$ means, and it shows that the second coarsening has a small residue field.

**Lemma 12.57.1 (the two cases).** Let $v$ be centered at $s$ and fail (C).

1. Let $Y$ be an input with $d = 1$. Then $R_w = \mathcal{O}_w$, and $w = v_1$ has rank 1.
2. If $\operatorname{ht}\mathfrak{p}_w = 1$, then $A_{\mathfrak{p}_w} = \mathcal{O}_w$, and $d = 1$ on every input.
3. If $v$ is an Abhyankar valuation of $K/k$, then so is $v_2$.
4. $\operatorname{trdeg}_k \kappa(v_2) \le 2$.

Status: proved here, given Proposition 12.38.22, Proposition 13.3.7 and Volume 3, Theorem 2.1.5.

Lean: none.

*Proof.* We use one fact twice. Let $V \subseteq W$ be valuation rings of $K$ such that $W$ dominates $V$. Then $V = W$. Indeed, if $x \in W \setminus V$, then $1/x \in \mathfrak{m}_V \subseteq \mathfrak{m}_W$, so $1 = x \cdot (1/x) \in \mathfrak{m}_W$, which is false.

1. By Proposition 12.38.22, part 5, $R_w = \mathcal{O}_w$. The ring $R_w$ is regular of dimension 1 (Proposition 12.38.22, part 1), so $\mathcal{O}_w$ is a discrete valuation ring, and $w$ has rank 1. A coarsening of rank 1 is the coarsest nontrivial coarsening, so $w = v_1$.

2. The ring $A$ is regular, so $A_{\mathfrak{p}_w}$ is a discrete valuation ring. It is dominated by $\mathcal{O}_w$, because $\mathfrak{p}_w = \mathfrak{m}_w \cap A$. By the fact above, $A_{\mathfrak{p}_w} = \mathcal{O}_w$. Let $Y$ be an input. The morphism $Y \to X_s$ maps $y_w$ to the center $\mathfrak{p}_w$ of $w$, so the map $A_{\mathfrak{p}_w} \to R_w$ is local and injective. So $\mathcal{O}_w = A_{\mathfrak{p}_w} \subseteq R_w$. Also $R_w \subseteq \mathcal{O}_w$, because $w$ is centered at $y_w$. So $R_w = \mathcal{O}_w$, and $d = 1$.

3. Let $\bar\nu$ be the residue valuation of $v$ on $\kappa(v_2)$ (Proposition 13.3.7). It is trivial on $k$, its value group is $H_2$, and its residue field is $\kappa_v$. The sequence $0 \to H_2 \to \Gamma \to \Gamma/H_2 \to 0$ stays exact after tensoring with $\mathbb{Q}$, so $\operatorname{rr}(v) = \operatorname{rr}(v_2) + \operatorname{rr}(\bar\nu)$. The Abhyankar inequality for $\bar\nu$ on $\kappa(v_2)/k$ gives $\operatorname{rr}(\bar\nu) + \operatorname{trdeg}_k \kappa_v \le \operatorname{trdeg}_k \kappa(v_2)$ (Volume 3, Theorem 2.1.5). So
$$4 = \operatorname{rr}(v) + \operatorname{trdeg}_k \kappa_v \le \operatorname{rr}(v_2) + \operatorname{trdeg}_k \kappa(v_2) \le 4,$$
where the last step is the Abhyankar inequality for $v_2$. So equality holds, and $v_2$ is an Abhyankar valuation.

4. The rank of $v_2$ is the rank of $w$ plus 1, so it is at least 2. The rational rank is at least the rank. So the Abhyankar inequality for $v_2$ gives $\operatorname{trdeg}_k \kappa(v_2) \le 4 - \operatorname{rr}(v_2) \le 2$. $\square$

Let $v$ fail (C), and let $Y$ be an input with $d = 1$. By part 1, $w = v_1$ has rank 1. There are two cases:

- (a) $\operatorname{ht}\mathfrak{p}_w = 1$. Then $d = 1$ on every input, by part 2.
- (b) $\operatorname{ht}\mathfrak{p}_w \ge 2$, and $d = 1$ on the given input $Y$.

Case (b) occurs. In Example 12.38.23, $\operatorname{ht}\mathfrak{p}_w = 2$, so $d = 2$ on $X_s$, but $d = 1$ on $\operatorname{Bl}_{(x_3, x_4)} X_s$. Example 12.57.14 gives a case of rank 3.

### The exponent without condition (C)

Condition (C) enters the proof of Theorem 14.42.4, part 2, only to find an exponent $N$ such that a power of the maximal ideal has larger value than a given denominator. The next lemma finds $N$ without (C). It uses that $v_2$ is centered at the point, and that the values of $v_2$ on the units of $\mathcal{O}_w$ lie in an archimedean group.

**Lemma 12.57.2 (the exponent $N$ without (C)).** Let $v$ fail (C). Let $(R, \mathfrak{m}_R)$ be a Noetherian local domain with fraction field $K$, dominated by $v$. Put $P_w = \mathfrak{m}_w \cap R$, and assume that $R_{P_w} = \mathcal{O}_w$, that $P_w \ne \mathfrak{m}_R$, and that $\mathfrak{m}_{v_2} \cap R = \mathfrak{m}_R$. Let $\mathcal{F} \subseteq \mathcal{O}_{v_2}$ be finite. Then there are an $\mathfrak{m}_R$-primary ideal $J$ of $R$ and a $v_2$-minimal element $h \in J$ with $\mathcal{F} \subseteq R[J/h] \subseteq \mathcal{O}_{v_2}$. If also $\mathcal{F} \subseteq \mathcal{O}_v$, then $h$ is $v$-minimal in $J$, $R[J/h] \subseteq \mathcal{O}_v$, and $\mathcal{F} \subseteq \mathcal{O}(R, J, v)$.

Status: proved here, given Lemma 12.53.1, part 1.

Lean: none.

*Proof.* 1. Each $z \in \mathcal{F}$ lies in $\mathcal{O}_{v_2} \subseteq \mathcal{O}_w = R_{P_w}$. Take a common denominator: $z = g_z/h$ with $g_z \in R$ and $h \in R \setminus P_w$.

2. Let $y_1, \dots, y_n$ generate $\mathfrak{m}_R$. Since $P_w \ne \mathfrak{m}_R$, some $y_{i_0}$ lies outside $P_w$. Multiply $h$ and all $g_z$ by $y_{i_0}$. Now $h \in \mathfrak{m}_R \setminus P_w$, so $w(h) = 0$, and $v_2(h)$ is a positive element of $H_1/H_2$.

3. Let $y_i \in P_w$. Then $w(y_i) > 0 = w(h)$, so $v_2(y_i) > v_2(h)$ by Lemma 12.53.1, part 1, applied to the coarsening $w$ of $v_2$.

4. Let $y_i \notin P_w$. Then $w(y_i) = 0$, and $v_2(y_i) > 0$ because $v_2$ is centered at $\mathfrak{m}_R$. So $v_2(y_i)$ is a positive element of the archimedean group $H_1/H_2$, and there is $N_i \ge 1$ with $N_i v_2(y_i) > v_2(h)$.

5. Let $N \ge 1$ be at least each $N_i$, and put
$$J = (h, g_z : z \in \mathcal{F}) + \mathfrak{m}_R^{nN}.$$
A monomial of degree $nN$ in $y_1, \dots, y_n$ has some exponent at least $N$. So by steps 3 and 4 every element of $\mathfrak{m}_R^{nN}$ has $v_2$-value greater than $v_2(h)$. Also $v_2(g_z) = v_2(z) + v_2(h) \ge v_2(h) > 0$, so $g_z \in \mathfrak{m}_{v_2} \cap R = \mathfrak{m}_R$. So $J \subseteq \mathfrak{m}_R$, $J$ contains $\mathfrak{m}_R^{nN}$, and $J$ is $\mathfrak{m}_R$-primary. The element $h$ is $v_2$-minimal in $J$, so $R[J/h] \subseteq \mathcal{O}_{v_2}$, and $z = g_z/h \in R[J/h]$.

6. Let $\mathcal{F} \subseteq \mathcal{O}_v$. For $a \in \mathfrak{m}_R^{nN}$ we have $v_2(a) > v_2(h)$, so $v(a) > v(h)$ by Lemma 12.53.1, part 1. For each $z$, $v(g_z/h) = v(z) \ge 0$. So $h$ is $v$-minimal in $J$, $R[J/h] \subseteq \mathcal{O}_v$, and $\mathcal{F} \subseteq R[J/h] \subseteq \mathcal{O}(R, J, v)$. $\square$

**Corollary 12.57.3 (Theorem 14.42.4, part 2, without (C)).** Let $k$ be any field, and let $v$ be centered at $s$.

1. If $v$ satisfies (C), or if $v$ fails (C) with $\operatorname{ht}\mathfrak{p}_w = 1$, then Theorem 14.42.4, part 2, holds for $v$, and the five statements of Theorem 14.42.4, part 3, are equivalent for $v$.
2. Let $v$ fail (C). Then every element of $\mathcal{O}_v$ lies in a ring $S_J$ with $J$ a punctual ideal of $A$ if and only if $\operatorname{ht}\mathfrak{p}_w = 1$.

Status: proved here, given Theorem 14.42.4, Lemmas 12.57.1 and 12.57.2, and Proposition 12.38.22, part 4.

Lean: none.

*Proof.* 1. Under (C) this is Theorem 14.42.4. Let $v$ fail (C) with $\operatorname{ht}\mathfrak{p}_w = 1$. The proof of Theorem 14.42.4, part 2, uses (C) only to find $N$, as the text after that theorem says. It needs an $\mathfrak{m}$-primary ideal $J$ of $A$ and a $v$-minimal $h \in J$ with $\mathcal{F} \subseteq A[J/h]$. Lemma 12.57.2 with $R = A$ gives them. Its hypotheses hold: $A_{\mathfrak{p}_w} = \mathcal{O}_w$ by Lemma 12.57.1, part 2, $\mathfrak{p}_w \ne \mathfrak{m}$ because $w$ is not centered at $s$, and $v_2$ is centered at $s$. The rest of the proof of part 2 does not use (C). In part 3, statement 3 implies statement 4 by part 2, and the other implications do not use (C).

2. "If": let $z \in \mathcal{O}_v$. Lemma 12.57.2 with $R = A$ and $\mathcal{F} = \{z\}$ gives $z \in S_J$ for an $\mathfrak{m}$-primary $J$. "Only if": if $\operatorname{ht}\mathfrak{p}_w \ge 2$, then the rings $S_J$ never exhaust $\mathcal{O}_v$, by Proposition 12.38.22, part 4, applied to the input $X_s$. $\square$

Example 12.38.24 is a special case of part 2: there $\operatorname{ht}\mathfrak{p}_w = 1$, and its proof finds the exponent $N$ by hand.

### Rank reduction at any model

Theorem 12.53.5, part 2, reduces $\mathrm{PLU}(A, v)$ to $\mathrm{PLU}(A, v')$ for a coarsening $v'$, under (C). Its proof uses (C) in two places, as the text after it says. Both uses need only that $v'$ is centered at the point. The proof also never uses that the base ring is regular. So it works at any affine model.

**Theorem 12.57.4 (rank reduction at any model).** Let $k$ be any field. Let $C$ be an affine model of $v$ over $k$ with center $\mathfrak{c}$, and let $v'$ be a nontrivial proper coarsening of $v$ with $\mathfrak{m}_{v'} \cap C = \mathfrak{c}$. Then the punctual ideals of $C$ for $v'$ and for $v$ are the same. If $\mathrm{PLU}(C)$ holds for $v'$, then $\mathrm{PLU}(C)$ holds for $v$.

Status: proved here, given the proof of Theorem 12.53.5, part 2, with Lemmas 12.53.1, 12.53.3 and 12.53.4, Lemma 13.5.2 (a result of this project), Lemmas 13.5.1, 14.13.5 and 12.49.2, Proposition 13.3.7, (D1), and local uniformization in transcendence degree at most 3. If $v'$ has rank at least 2, only Lemma 13.6.1, Proposition 13.6.2 and Theorem 13.6.5 are used for the last input. If $v'$ has rank 1, Theorem 13.6.6, from [CP19], is used in characteristic $p > 0$, and Volume 3, Theorem 4.1.3 (Zariski) in characteristic 0.

Lean: none.

*Proof.* A punctual ideal is defined by the center, and $v$ and $v'$ have the same center $\mathfrak{c}$ on $C$. So they have the same punctual ideals. We run the proof of Theorem 12.53.5, part 2, with $B_0$ replaced by $C$ and $\mathfrak{b}$ by $\mathfrak{c}$. Let $Z \subseteq \mathcal{O}_v$ be finite. We check each step.

1. Step 1 reads $\mathrm{PLU}(A, v')$ on $B_0$, and it uses (C) to know that $v'$ is centered at $s$. Here we read $\mathrm{PLU}(C)$ for $v'$ directly. It gives a punctual ideal $J_0$ of $C$ with $T = \mathcal{O}(C, J_0, v')$ regular and $Z \subseteq T$. For $f \in J_0$ that is $v$-minimal and $C' = C[J_0/f]$, Lemma 12.53.1, part 2, gives $T = C'_{\mathfrak{q}}$ with $\mathfrak{q} = \mathfrak{m}_{v'} \cap C'$. Then $L = \kappa(\mathfrak{q})$ is a subfield of $\kappa(v')$, and $\operatorname{trdeg}_k L = 4 - \operatorname{ht}\mathfrak{q} \le 3$ by (D1).
2. Step 2 uses Proposition 13.3.7, Lemma 13.5.1 and local uniformization of the residue valuation of $v$ on $\kappa(v')$, restricted to $L$. This needs no property of $C$. If $v'$ has rank at least 2, then $\operatorname{trdeg}_k \kappa(v') \le 4 - \operatorname{rr}(v') \le 2$, so $\operatorname{trdeg}_k L \le 2$, and Lemma 13.6.1, Proposition 13.6.2 and Theorem 13.6.5 suffice. They hold over every field. If $v'$ has rank 1, then $L$ may have transcendence degree 3, and we use Theorem 13.6.6 in characteristic $p > 0$ and Volume 3, Theorem 4.1.3, in characteristic 0.
3. Step 3 uses Lemma 13.5.2 for the ring $R_2$ that Steps 1 and 2 build. That lemma holds for every local domain essentially of finite type over $k$, and it does not use that $k$ is perfect.
4. Step 4 uses Lemma 12.53.3, which needs only the regular ring $R'$ of Step 3, and Lemma 12.53.4. The proof of Lemma 12.53.4 uses (C) only to get $\mathfrak{b} \subseteq \mathfrak{m}_{v'}$. Here this is the hypothesis $\mathfrak{c} = \mathfrak{m}_{v'} \cap C$. Lemma 12.53.4, read for $C$, gives a regular punctual local ring $R^\#$ of $C$ that contains $Z$. Lemma 12.49.2, part 1, holds for every affine model over every field, and it gives $R^\# = \mathcal{O}(C, J, v)$ with $J$ a punctual ideal of $C$.

The convention of Section 12.53 that $k$ has characteristic $p > 0$, and the regularity of $X$, are not used in these steps. So $\mathrm{PLU}(C)$ holds for $v$. $\square$

Let $v$ fail (C). For $C = B_0$ and $v' = v_2$ the theorem says: $\mathrm{PLU}(A, v_2)$ implies $\mathrm{PLU}(A, v)$, by Lemma 14.42.3 for $v_2$ and for $v$. Here $v'$ has rank at least 2, so only Lemma 13.6.1, Proposition 13.6.2 and Theorem 13.6.5 enter.

### The case of height one

In case (a) the coarsening $w$ is already a divisor on $X$. So Theorem 12.18.61 applies to $v_2$ on a projective model of $X$, after a blowup that puts a given finite set into the local ring. Lemma 12.7.6 brings the result back to a punctual local ring of $A$.

**Theorem 12.57.5 ($\mathrm{PLU}(A, v_2)$ in height one).** Let $k$ be algebraically closed. Let $v$ be centered at $s$ and fail (C), with $\operatorname{ht}\mathfrak{p}_w = 1$, and assume that $v_2$ is an Abhyankar valuation of $K/k$. Then $\mathrm{PLU}(A, v_2)$ holds.

Status: proved here, given Theorem 12.18.61 (one referee), Lemma 12.18.40, Proposition 12.18.8, Lemma 12.7.6, Lemmas 14.13.5 and 14.21.4, Lemmas 12.57.1 and 12.57.2, and [Har, Chapter I, Theorem 3.9A].

Lean: none.

*Proof.* By Lemma 12.57.1, part 2, $A_{\mathfrak{p}_w} = \mathcal{O}_w$ is a discrete valuation ring. So $w$ has rank 1, and $v_2$ has rank 2. Let $\mathcal{F} \subseteq \mathcal{O}_{v_2}$ be finite.

Step 1: a model whose local ring contains $\mathcal{F}$.

- Lemma 12.57.2 with $R = A$ gives an $\mathfrak{m}$-primary ideal $J = (h, g_z : z \in \mathcal{F}) + \mathfrak{m}^{nN}$ with $h$ $v_2$-minimal and $z = g_z/h$. Choose $u \in B_0 \setminus \mathfrak{b}$ such that $uh$ and all $ug_z$ lie in $B_0$. Replace $h$ and $g_z$ by $uh$ and $ug_z$. This changes neither $J$ nor the fractions $g_z/h$. Put $J_0 = (h, g_z : z \in \mathcal{F})B_0 + \mathfrak{b}^{nN}$. Then $J_0 A = J$, and $V(J_0) \subseteq V(\mathfrak{b}) = \{\mathfrak{b}\}$.
- Let $\bar X$ be the closure of $X$ in a projective space over $k$, and let $M_0$ be the normalization of $\bar X$. It is a normal projective variety [Har, Chapter I, Theorem 3.9A]. The open set $X$ of $\bar X$ is normal, so the normalization is an isomorphism over it, and $X$ is an open set of $M_0$. The point $s$ is closed in $M_0$.
- Lemma 12.18.40, with the closed set $\{s\}$, $U = \operatorname{Spec} B_0$ and the ideal $J_0$, gives a normal projective model $M_1$ and a birational morphism $M_1 \to M_0$ that is an isomorphism over $M_0 \setminus \{s\}$. Every generator of $J_0$ has $v_2$-value at least $v_2(h)$, so by part 3 of that lemma the local ring $R_1$ of $M_1$ at $c_{M_1}(v_2)$ contains $B_0[J_0/h]$, and so it contains $\mathcal{F}$.
- The center of $w$ on $M_0$ is the point $\mathfrak{p}_w$ of $X$, which is not $s$. So $M_1 \to M_0$ is an isomorphism near it, and the center of $w$ on $M_1$ has the local ring $A_{\mathfrak{p}_w} = \mathcal{O}_w$. Put $P_1 = \mathfrak{m}_w \cap R_1$. By Proposition 12.18.8, $(R_1)_{P_1}$ is the local ring at the center of $w$, so $(R_1)_{P_1} = \mathcal{O}_w$ and $\operatorname{ht} P_1 = 1$.

Step 2: Theorem 12.18.61. The valuation $v_2$ is an Abhyankar valuation of $K/k$ of rank 2, and its coarsening of rank 1 is $w$. So the Setting before Lemma 12.18.51 holds with $\nu = v_2$ and $\eta = w$. On $M_1$, the prime $P$ of that Setting is $P_1$, of height 1. Theorem 12.18.61 gives a normal projective model $W$ and a projective birational $W \to M_1$, an isomorphism over $M_1 \setminus Z_{M_1}(v_2)$, with $c_W(v_2)$ regular. The point $c_{M_1}(v_2)$ maps to $c_{M_0}(v_2) = s$, so its closure $Z_{M_1}(v_2)$ lies in the fibre over $s$. So $W \to M_0$ is an isomorphism over $M_0 \setminus \{s\}$.

Step 3: back to $A$. Let $W_X$ be the preimage of $X$ in $W$. It is a variety, and $W_X \to X$ is projective, birational, and an isomorphism over $X \setminus \{s\}$. The set $\{s\}$ has codimension 4. Lemma 12.7.6 gives $W_X \cong \mathrm{Bl}_{\mathcal{J}} X$ over $X$ for a coherent ideal $\mathcal{J}$ with $V(\mathcal{J}) \subseteq \{s\}$. Put $L = \mathcal{J}(B_0)$. It is a nonzero ideal of $B_0$ with $\mathfrak{b} \subseteq \sqrt{L}$, so $LA$ is a punctual ideal of $A$. The point $c_W(v_2)$ lies over $s$, so it lies in $W_X$. By Lemma 14.13.5, part 3, its local ring is $\mathcal{O}(B_0, L, v_2)$, and by Lemma 14.21.4 this is $\mathcal{O}(A, LA, v_2)$. This ring is regular. It contains $R_1$, because $W \to M_1$ maps $c_W(v_2)$ to $c_{M_1}(v_2)$, and so it contains $\mathcal{F}$. So $\mathrm{PLU}(A, v_2)$ holds. $\square$

**Theorem 12.57.6 (height one).** Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of $K/k$ of rank 2, 3 or 4, centered at $s$, that fails (C), with $\operatorname{ht}\mathfrak{p}_w = 1$.

1. $\mathrm{PLU}(A, v)$ holds.
2. For every input $(X, I, s, f \colon Y \to X_s)$ with this $X$ and this $s$, $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form, with $Y' = \mathrm{Bl}_{J\mathcal{O}_Y} Y$ for an $\mathfrak{m}$-primary ideal $J$ of $A$. The five statements of Theorem 14.42.4, part 3, hold for $v$.
3. Let $v$ be an Abhyankar valuation of $K/k$ centered at $s$ that fails (C). Then $\mathrm{PLU}(A, v)$ holds if and only if $\operatorname{ht}\mathfrak{p}_w = 1$.

Status: proved here, given Theorems 12.57.4 and 12.57.5, and so given Theorem 12.18.61 (one referee) and Theorem 13.6.5 (from [Lip78]), and given Lemma 12.7.6, Theorem 14.42.4, Corollary 12.57.3 and Proposition 12.38.22, part 4.

Lean: none.

*Proof.* 1. By Lemma 12.57.1, part 3, $v_2$ is an Abhyankar valuation, so Theorem 12.57.5 gives $\mathrm{PLU}(A, v_2)$. If $v$ has rank 2, then $v_2 = v$. Otherwise Theorem 12.57.4, with $C = B_0$ and $v' = v_2$, which is centered at $s$, gives $\mathrm{PLU}(B_0)$ for $v$. This is $\mathrm{PLU}(A, v)$ by Lemma 14.42.3.

2. The first claim is Theorem 14.42.4, part 1, which needs no hypothesis on the rank and no condition (C). By Corollary 12.57.3, part 1, the five statements of Theorem 14.42.4, part 3, are equivalent for $v$, and statement 4 holds by part 1.

3. "If" is part 1. "Only if": if $\operatorname{ht}\mathfrak{p}_w \ge 2$, then the rings $S_J$ do not exhaust $\mathcal{O}_v$ (Proposition 12.38.22, part 4), so $\mathrm{PLU}(A, v)$ fails. This argument works over every field. In characteristic $p > 0$, Proposition 12.53.11, part 4, gives the same conclusion. $\square$

The proof of part 1 uses that $v$ is an Abhyankar valuation only to make $v_2$ one. Theorem 12.57.4 needs only $\operatorname{trdeg}_k \kappa(v_2) \le 2$, and this holds always (Lemma 12.57.1, part 4). So the theorem extends.

**Corollary 12.57.7 (beyond Abhyankar valuations).** Let $k$ be algebraically closed. Let $v$ be centered at $s$ and fail (C), with $\operatorname{ht}\mathfrak{p}_w = 1$, and assume that $v_2$ is an Abhyankar valuation of $K/k$. Then parts 1 and 2 of Theorem 12.57.6 hold for $v$.

Status: proved here, given Theorems 12.57.4 and 12.57.5, Theorem 14.42.4, Corollary 12.57.3 and Lemma 12.57.1, part 4.

Lean: none.

*Proof.* Theorem 12.57.5 gives $\mathrm{PLU}(A, v_2)$. If $v \ne v_2$, Theorem 12.57.4 with $C = B_0$ and $v' = v_2$ gives $\mathrm{PLU}(A, v)$. Part 2 follows as in the proof of Theorem 12.57.6. $\square$

For example, let $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$ and $w = \operatorname{ord}_{x_4}$. Then $\mathfrak{p}_w = (x_4)$ and $\kappa_w = k(x_1, x_2, x_3)$. Let $\bar u$ be the order function of the maximal ideal of $k[x_1, x_2, x_3]_{(x_1, x_2, x_3)}$. It is a divisorial valuation of $\kappa_w$, centered at the image of $s$ on $V(x_4)$, with residue field $k(a, b)$, $a = x_2/x_1$ and $b = x_3/x_1$. Let $v_2$ be the composite of $w$ and $\bar u$. It has rank 2, rational rank 2, and a residue field of transcendence degree 2, so it is an Abhyankar valuation, and it is centered at $s$. Let $\varphi \in t\,k[[t]]$ be transcendental over $k(t)$, and let $\mu$ be the arc valuation $g \mapsto \operatorname{ord}_t g(t, \varphi(t))$ of $k(a, b)$. It has rank 1, value group $\mathbb{Z}$ and residue field $k$. Let $v$ be the composite of $v_2$ and $\mu$. Then $v$ has rank 3 and rational rank 3, and $\kappa_v = k$. So $\operatorname{rr}(v) + \operatorname{trdeg}_k \kappa_v = 3 < 4$, and $v$ is not an Abhyankar valuation. Its coarsenings are $v$, $v_2$, $w$ and the trivial valuation. The first two are centered at $s$, and $w$ is not. So $v$ fails (C), $w$ is the coarsening of the Conventions, and $\operatorname{ht}\mathfrak{p}_w = 1$. Corollary 12.57.7 gives $\mathrm{PLU}(A, v)$. It is essential here that $\bar u$ is centered at the image of $s$. Otherwise $v_2$ is not centered at $s$, and $w$ is not the finest coarsening that is not centered at $s$.

**Example 12.57.8 (height one, rank 3).** Let $k$ be algebraically closed and $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$. Let $f = x_4^2 - x_3^3$ and $w = \operatorname{ord}_f$. Then $\mathfrak{p}_w = (f)$ has height 1. Put $t = x_4/x_3$ and $y = x_2/x_1^2$. In $\kappa_w$ we have $x_3 = t^2$ and $x_4 = t^3$, and $\kappa_w = k(y)(x_1, t)$. Let $\bar u_1$ be the monomial valuation of $\kappa_w$ over $k(y)$ with the weights $1$ and $\sqrt 2$ on $x_1$ and $t$. Its residue field is $k(y)$, and we compose with $\operatorname{ord}_y$. Let $v$ be the composite of $w$, $\bar u_1$ and $\operatorname{ord}_y$, with values in $\mathbb{Z} \oplus (\mathbb{Z} + \mathbb{Z}\sqrt 2) \oplus \mathbb{Z}$ with the lexicographic order. Then
$$v(x_1) = (0, 1, 0), \quad v(x_2) = (0, 2, 1), \quad v(x_3) = (0, 2\sqrt 2, 0), \quad v(x_4) = (0, 3\sqrt 2, 0).$$
The valuation $v$ has rank 3 and rational rank 4, so it is an Abhyankar valuation with $\kappa_v = k$. Its coarsening $v_2$ is the composite of $w$ and $\bar u_1$, and it is positive on each $x_i$, so it is centered at $s$. The coarsening $w$ is not centered at $s$, so $v$ fails (C).

*The input.* Let $I = \mathfrak{m}$ and $Y = \mathrm{Bl}_{(x_1^3, x_2, x_3, x_4)} X_s$. The generator $x_2$ has the least value. The chart is
$$k[x_1, x_2, a, b, c]/(x_2 a - x_1^3), \qquad a = x_1^3/x_2, \quad b = x_3/x_2, \quad c = x_4/x_2,$$
localized, with $v(a) = (0, 1, -1)$, $v(b) = (0, 2\sqrt 2 - 2, -1)$ and $v(c) = (0, 3\sqrt 2 - 2, -1)$. These are positive, so the center of $v$ is the origin of the chart. The singular locus of the chart is $V(x_1, x_2, a)$, so $Y$ is singular at the center.

*The model $Y_1$.* On this chart $I\mathcal{O}_Y = (x_1, x_2)$. We blow it up. The generator $x_1$ has the least value, and $e = x_2/x_1$ has $v(e) = (0, 1, 1)$. The chart is $k[x_1, e, a, b, c]/(ea - x_1^2)$, localized. It is normal, so it is a chart of $Y_1$, and it is singular along $V(x_1, e, a)$, which contains the center of $v$.

*Which results apply.* The values of $v_2$ on $x_1$, $e$, $a$, $b$ and $c$ are positive, so $c_{Y_1}(v_2) = c_{Y_1}(v)$. Here the finest proper coarsening of $v$ is $v_2$, so the hypothesis $y' \ne c_{Y_1}(v)$ of Theorem 12.47.11 fails, and that theorem does not apply. Theorem 12.57.6 applies and gives $\mathrm{LU}^{\rm rel}(v, Y)$ in blowup form. The input $Y$ is toric, with $I = \mathfrak{m}$, so Proposition 12.38.26 also repairs it. The example illustrates Theorem 12.57.6. It is not a case that no earlier result covers.

Status: computed here by hand. The chart computations were also checked by machine (sympy) in characteristics 0, 2, 3 and 5. No proof depends on the checks.

Lean: none.

### Punctual local rings over a normal local ring

In case (b) the rings $S_J$ do not exhaust $\mathcal{O}_v$ (Corollary 12.57.3, part 2). So we work at the center $\bar x$ of $v$ on the model $\bar M$ of Proposition 12.47.7, and we need punctual local rings over the normal local ring $\mathcal{O}_{\bar M, \bar x}$. We first name the layer of $v$ at which the centers on $Y_1$ meet.

**Definition 12.57.9 (the layer index, and punctual rings over a local ring).**

1. Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of $K/k$ of rank $r \ge 2$, centered at $s$, that fails (C), with $\kappa_v = k$. Let $Y$ be an input with $d = 1$, so that $w = v_1$ (Lemma 12.57.1, part 1). Let $Y_1$, $\bar M$, $j$ and $\bar x$ be as in Proposition 12.47.7, and put $\bar R = \mathcal{O}_{\bar M, \bar x} = \mathcal{O}_{Y_1, c_{Y_1}(v)}$. The *layer index* $\ell$ of $Y$ is the least $i \ge 2$ with $c_{Y_1}(v_i) = c_{Y_1}(v)$. Since $v_r = v$, we have $2 \le \ell \le r$.
2. Let $R$ be a local domain, essentially of finite type over $k$, with fraction field $K$, and let $\mu$ be a valuation of $K/k$ that dominates $R$. A local ring $R^*$ is *punctual over $R$* for $\mu$ if $R^* = \mathcal{O}(R, J, \mu)$ for a nonzero ideal $J$ of $R$ with $\mathfrak{m}_R^N \subseteq J$ for some $N \ge 1$.

Status: definition.

Lean: none.

The ring $\bar R$ is normal of dimension 4 (Proposition 12.47.7, parts 1 and 2). By Proposition 12.18.8, $c_{Y_1}(v_i)$ is the generization of $c_{Y_1}(v)$ that corresponds to $\mathfrak{m}_{v_i} \cap \bar R$. So $\ell$ is the least $i \ge 2$ with $\mathfrak{m}_{v_i} \cap \bar R = \mathfrak{m}_{\bar R}$, and it depends only on $\bar R$. Since $j$ is injective and preserves local rings, the same index is read off on $\bar M$: $\ell$ is the least $i \ge 2$ such that $v_i$ is centered at $\bar x$. In particular $\ell = 2$ means that $v_2$ is centered at $\bar x$.

Let $C$ be an affine model of $\mu$ over $k$ with center $\mathfrak{c}$ and $C_{\mathfrak{c}} = R$. The rings punctual over $R$ are exactly the punctual local rings of $C$. Indeed, for a nonzero ideal $L$ of $C$, Lemma 14.21.4 gives $\mathcal{O}(C, L, \mu) = \mathcal{O}(R, LR, \mu)$, and $L$ is punctual if and only if $\mathfrak{m}_R^N \subseteq LR$ for some $N$. Conversely, for $J$ as in part 2, put $L = J \cap C$. Then $LR = J$ [AM69, Proposition 3.11]. This is the proof of Lemma 14.42.3. So $\mathrm{PLU}(C)$ for $\mu$ says that every finite subset of $\mathcal{O}_\mu$ lies in a regular ring punctual over $R$, and it depends only on $R$.

The next lemma has two parts. A normalized blowup of an ideal that is primary at the point gives a ring punctual over the point. Rings punctual over rings punctual over $R$ are punctual over $R$.

**Lemma 12.57.10 (normalized blowups and composition).** Let $R$ and $\mu$ be as in Definition 12.57.9, part 2.

1. Assume that $R$ is normal. Let $J$ be a nonzero ideal of $R$ with $\mathfrak{m}_R^N \subseteq J$, let $h \in J$ be $\mu$-minimal, put $D = R[J/h]$, let $\bar D$ be the integral closure of $D$ in $K$, and let $D^*$ be the local ring of $\bar D$ at the center of $\mu$. Then $D^*$ is punctual over $R$.
2. Let $R^*$ be punctual over $R$, and let $R^{**}$ be punctual over $R^*$, both for $\mu$. Then $R^{**}$ is punctual over $R$.

Status: proved here, given Lemmas 12.49.2, 14.13.5 and 14.21.4, [Har, Chapter I, Theorem 3.9A] and [AM69, Propositions 3.11 and 5.12].

Lean: none.

*Proof.* 1. Choose an affine model $C$ of $\mu$ over $k$ with center $\mathfrak{c}$ and $C_{\mathfrak{c}} = R$.

- *Generators in $C$.* Let $h = g_0, g_1, \dots, g_t$ generate $J$. Choose $u_0 \in C \setminus \mathfrak{c}$ with $u_0 g_i \in C$ for each $i$, and replace each $g_i$ by $u_0 g_i$. This changes neither $J$ nor $D$, and $h$ stays $\mu$-minimal. Put $J_C = (g_0, \dots, g_t)C + \mathfrak{c}^N$. Then $J_C R = J$, because $\mathfrak{c}^N R = \mathfrak{m}_R^N \subseteq J$.
- *The integral closure is finite.* We have $D[1/h] = R[1/h]$. This ring is normal, because $R$ is normal. So $\bar D \subseteq R[1/h]$. The ring $C[J_C/h]$ is a finitely generated $k$-algebra and a domain, so its integral closure in $K$ is finite over it [Har, Chapter I, Theorem 3.9A]. The ring $D$ is the localization of $C[J_C/h]$ at $C \setminus \mathfrak{c}$, and integral closure commutes with localization [AM69, Proposition 5.12]. So $\bar D$ is finite over $D$, and $\bar D = D[d_1, \dots, d_m]$ with $d_i \in R[1/h]$. Write $d_i = c_i/h^e$ with $c_i \in R$, and $c_i = c_i^\circ/u_i$ with $c_i^\circ \in C$ and $u_i \in C \setminus \mathfrak{c}$.
- *A ring over $C$.* Put $u = u_1 \cdots u_m$ and
$$B^* = C[J_C/h][d_1, \dots, d_m], \qquad d_i = \frac{c_i^\circ}{u_i h^e}.$$
Then $C \subseteq B^* \subseteq C[1/(hu)]$, and $B^* \subseteq \bar D \subseteq \mathcal{O}_\mu$. Conversely $D \subseteq (B^*)_\mu$: the elements of $C \setminus \mathfrak{c}$ are units there, and $g/h = \sum_l r_l (g_l/h)$ for $g = \sum_l r_l g_l \in J$ with $g_l \in J_C$ and $r_l \in R$. So $\bar D = D[d_1, \dots, d_m] \subseteq (B^*)_\mu$. By Lemma 14.13.5, part 2, $D^* = (B^*)_\mu$.
- *The radical condition.* The element $u$ has value 0, so it is a unit of $D^*$, and $\sqrt{hu D^*} = \sqrt{hD^*}$. Let $Q$ be a prime of $D^*$ with $h \in Q$. Then $J \subseteq hD \subseteq Q$, so $Q \cap R$ is a prime that contains $\mathfrak{m}_R^N$. So $Q \cap R = \mathfrak{m}_R$, and $\mathfrak{c} \subseteq Q$. So $\mathfrak{c}D^* \subseteq \sqrt{hu D^*}$.

Lemma 12.49.2, part 1, for $C$, $hu$ and $B^*$, shows that $D^*$ is a punctual local ring of $C$, that is, punctual over $R$.

2. Choose $C$ as in part 1. By Definition 12.57.9 and the remark after it, $R^* = \mathcal{O}(C, L_1, \mu)$ for a punctual ideal $L_1$ of $C$. Let $h_1 \in L_1$ be $\mu$-minimal and put $B^* = C[L_1/h_1]$. By Lemma 12.49.2, part 2, $B^* \subseteq C[1/h_1]$, $R^*$ is the local ring of $B^*$ at its center $\mathfrak{c}^*$, and $\mathfrak{c}R^* \subseteq \sqrt{h_1 R^*}$. Now $B^*$ is an affine model with $(B^*)_{\mathfrak{c}^*} = R^*$, so $R^{**} = \mathcal{O}(B^*, L_2, \mu)$ for a punctual ideal $L_2$ of $B^*$. Let $h_2 \in L_2$ be $\mu$-minimal and put
$$B^\circ = B^*[L_2/h_2] = C[L_1/h_1][L_2/h_2].$$
Again by Lemma 12.49.2, part 2, $B^\circ \subseteq B^*[1/h_2]$, $R^{**}$ is the local ring of $B^\circ$ at the center of $\mu$, and $\mathfrak{c}^*R^{**} \subseteq \sqrt{h_2 R^{**}}$. Since $h_2 \in B^* \subseteq C[1/h_1]$, we can write $h_2 = b^\circ/h_1^m$ with $b^\circ \in C$ and $m \ge 0$. Put $H = h_1 b^\circ \in C$. Then $1/h_2 = h_1^m/b^\circ$, so
$$C \subseteq B^\circ \subseteq C[1/H], \qquad B^\circ \subseteq \mathcal{O}_\mu,$$
and $B^\circ$ is a finitely generated $C$-algebra. Let $Q$ be a prime of $R^{**}$ with $H \in Q$. Then $h_1 \in Q$ or $b^\circ = h_2 h_1^m \in Q$, so $h_1 \in Q$ or $h_2 \in Q$. If $h_1 \in Q$, then $Q \cap R^*$ is a prime of $R^*$ that contains $h_1$, so it contains $\mathfrak{c}$. If $h_2 \in Q$, then $Q$ contains $\mathfrak{c}^*$, and $\mathfrak{c} \subseteq \mathfrak{c}^*$ because $C \subseteq B^*$ and both centers are cut out by $\mathfrak{m}_\mu$. So $\mathfrak{c}R^{**} \subseteq \sqrt{HR^{**}}$. Lemma 12.49.2, part 1, for $C$, $H$ and $B^\circ$, shows that $R^{**}$ is a punctual local ring of $C$, that is, punctual over $R$. $\square$

Part 2 does not use that $R$ or $R^*$ is normal.

**Lemma 12.57.11 (the construction of Theorem 12.18.61 is punctual).** Let $k$ be algebraically closed. Let $\nu$ be an Abhyankar valuation of $K/k$ of rank 2, let $M$ be a normal projective model, and let $x = c_M(\nu)$, $R = \mathcal{O}_{M, x}$ and $P$ be as in the Setting before Lemma 12.18.51, with $\operatorname{ht} P = 1$. Let $W$ be the model that the proof of Theorem 12.18.61 builds. Then $\mathcal{O}_{W, c_W(\nu)}$ is punctual over $R$ for $\nu$. The point $x$ need not be closed.

Status: proved here, given the proof of Theorem 12.18.61, Step 3 of the proof of Proposition 12.18.58, Lemma 12.18.40, part 3, Lemma 12.57.10 and [AM69, Proposition 5.12]. The lemma is about the construction in the proof of Theorem 12.18.61, not about its statement.

Lean: none.

*Proof.* The proof of Theorem 12.18.61 builds $W$ from $M$ by two normalized blowups, and nothing else.

1. *Step 0 of that proof.* It takes an affine open $U = \operatorname{Spec} C$ that contains $x$, the prime $I = \mathfrak{m}_\nu \cap C$ of $x$, and the ideal $J$ generated by $b$, the elements $a_i$ and $a'_i$ of that step, and $I^N$, with $b$ of least value. Then $W_0$ is the normalization of the blowup of a coherent ideal that equals $J$ on $U$ (Lemma 12.18.40). We have $JR \supseteq I^N R = \mathfrak{m}_R^N$. By Lemma 12.18.40, part 3, the local ring $R_0$ of $W_0$ at $c_{W_0}(\nu)$ is the local ring at the center of the integral closure of $C[J/b]_Q$, with $Q = \mathfrak{m}_\nu \cap C[J/b]$. Integral closure commutes with localization [AM69, Proposition 5.12], and $R[JR/b]$ is the localization of $C[J/b]$ at $C \setminus I$. So $R_0$ is the ring $D^*$ of Lemma 12.57.10, part 1, for $R$, $JR$ and $b$. The ring $R$ is normal, so $R_0$ is punctual over $R$.
2. *Steps 2 to 5 of that proof.* They apply Proposition 12.18.58 to $W_0$. Step 3 of its proof takes an affine open $\operatorname{Spec} C_0$ that contains $x_0 = c_{W_0}(\nu)$ and an ideal $J_0$ of $C_0$ that contains $T_1^N, \dots, T_r^N$, where $T_1, \dots, T_r$ is a system of parameters of $R_0$. Step 4 shows that $T^m$ has the least value among the generators of $J_0$. Then $W$ is the normalization of the blowup of a coherent ideal that equals $J_0$ on $\operatorname{Spec} C_0$. The ideal $(T_1^N, \dots, T_r^N)R_0$ is primary to the maximal ideal, so $\mathfrak{m}_{R_0}^{N'} \subseteq J_0 R_0$ for some $N'$. As in item 1, $\mathcal{O}_{W, c_W(\nu)}$ is the ring $D^*$ of Lemma 12.57.10, part 1, for $R_0$, $J_0 R_0$ and $T^m$. The ring $R_0$ is normal, because $W_0$ is normal. So $\mathcal{O}_{W, c_W(\nu)}$ is punctual over $R_0$.

By the proof of Theorem 12.18.61, $W$ comes from $M$ by these two normalized blowups. Lemma 12.57.10, part 2, composes them. $\square$

The next lemma says that the layer index cannot be lowered. If a coarsening is not centered at the center of $v$ on one model, it is not centered there on any model above it.

**Lemma 12.57.12 (the layer index cannot be lowered).** Let $R$ be a local domain dominated by $v$, let $v'$ be a coarsening of $v$, and assume that $\mathfrak{q} = \mathfrak{m}_{v'} \cap R$ is not $\mathfrak{m}_R$. Let $R''$ be a local domain with $R \subseteq R'' \subseteq \mathcal{O}_v$, dominated by $v$. Then $\mathfrak{m}_{v'} \cap R'' \ne \mathfrak{m}_{R''}$.

Status: proved here, given Proposition 12.18.8.

Lean: none.

*Proof.* Choose $a \in \mathfrak{m}_R \setminus \mathfrak{q}$. Then $v(a) > 0$, and $v'(a) = 0$ because $a \in \mathcal{O}_{v'} \setminus \mathfrak{m}_{v'}$. In $R''$ the element $a$ lies in $\mathfrak{m}_v \cap R'' = \mathfrak{m}_{R''}$, but not in $\mathfrak{m}_{v'}$. $\square$

In geometric form: let $Y''$ be an integral scheme with function field $K$ and a morphism $Y'' \to Y_1$ that induces the identity of $K$, or a morphism to an open set of $\bar M$ that contains $\bar x$. Then $\mathcal{O}_{Y'', c_{Y''}(v)}$ contains $\bar R$ and is dominated by $v$. So if $c_{Y_1}(v_i) \ne c_{Y_1}(v)$, then $c_{Y''}(v_i) \ne c_{Y''}(v)$, by Proposition 12.18.8. In particular, no modification of $Y_1$ lowers $\ell$.

### Height at least two with layer index two

In case (b) with $\ell = 2$, the coarsening $v_2$ is centered at $\bar x$. So the argument of Theorem 12.57.5 runs at $\bar R$ in place of $A$. Lemmas 12.57.10 and 12.57.11 keep the rings punctual over $\bar R$, and Proposition 12.47.7 turns the result into $\mathrm{LU}^{\rm rel}(v, Y)$.

**Theorem 12.57.13 (height at least two, $\ell = 2$).** Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of $K/k$ of rank 3 or 4, centered at $s$, that fails (C), with $\kappa_v = k$, that is, with $\operatorname{rr}(v) = 4$. Let $Y$ be an input with $d = 1$ and $\ell = 2$. Then $\mathrm{LU}^{\rm rel}(v, Y)$ holds.

Status: proved here, given Proposition 12.47.7, Lemma 12.47.9, Lemmas 12.57.1, 12.57.2, 12.57.10 and 12.57.11, Theorem 12.57.4, Lemma 12.18.40, Proposition 12.18.8, Lemma 14.21.4, and the proof of Theorem 12.18.61 (one referee) with Proposition 12.18.58.

Lean: none.

*Proof.* Let $\bar M$, $j$, $\bar x$ and $\bar R$ be as in Definition 12.57.9, and put $P_w = \mathfrak{m}_w \cap \bar R$.

1. By Lemma 12.47.9, part 2, $\bar R_{P_w} = R_w$ and $P_w \ne \mathfrak{m}_{\bar R}$. By Lemma 12.57.1, part 1, $R_w = \mathcal{O}_w$, so $w = v_1$ has rank 1 and $v_2$ has rank 2.
2. Since $\ell = 2$, $v_2$ is centered at $\bar x$. So Lemma 12.57.2 applies at $R = \bar R$. For a finite set $\mathcal{F} \subseteq \mathcal{O}_{v_2}$ it gives an $\mathfrak{m}_{\bar R}$-primary ideal $J$ and a $v_2$-minimal $h \in J$ with $\mathcal{F} \subseteq \bar R[J/h]$.
3. The point $\bar x$ is closed (Proposition 12.47.7, part 2). Choose an affine open $U = \operatorname{Spec} C$ of $\bar M$ that contains $\bar x$, and let $\mathfrak{c}$ be the maximal ideal of $\bar x$ in $C$. As in Theorem 12.57.5, Step 1, multiply the generators of $J$ by a unit $u_0 \in C \setminus \mathfrak{c}$ so that they lie in $C$, and put $J_C = (h, g_z : z \in \mathcal{F})C + \mathfrak{c}^{N}$ with $\mathfrak{m}_{\bar R}^N \subseteq J$. Then $V(J_C) \subseteq \{\bar x\}$. Lemma 12.18.40, with the closed set $\{\bar x\}$, gives a normal projective model $M_1$ and a birational morphism $M_1 \to \bar M$ that is an isomorphism over $\bar M \setminus \{\bar x\}$. Let $R_1$ be its local ring at $c_{M_1}(v_2)$. As in item 1 of the proof of Lemma 12.57.11, $R_1$ is the ring $D^*$ of Lemma 12.57.10, part 1, for $\bar R$, $J$ and $h$. So $R_1$ is punctual over $\bar R$ for $v_2$, and $\mathcal{F} \subseteq \bar R[J/h] \subseteq R_1$. The center of $w$ on $\bar M$ is the point of $P_w$, and it is not $\bar x$ because $P_w \ne \mathfrak{m}_{\bar R}$ (item 1). So $M_1 \to \bar M$ is an isomorphism near it, and its local ring on $M_1$ is $\bar R_{P_w} = \mathcal{O}_w$. By Proposition 12.18.8, $P_1 = \mathfrak{m}_w \cap R_1$ satisfies $(R_1)_{P_1} = \mathcal{O}_w$, so $\operatorname{ht} P_1 = 1$.
4. The valuation $v_2$ is an Abhyankar valuation of rank 2 (Lemma 12.57.1, part 3), with coarsening $w$ of rank 1. Theorem 12.18.61, for $\nu = v_2$ on $M_1$, builds $W$ with $c_W(v_2)$ regular. By Lemma 12.57.11, $\mathcal{O}_{W, c_W(v_2)}$ is punctual over $R_1$ for $v_2$, so it is punctual over $\bar R$ by Lemma 12.57.10, part 2. It contains $R_1$, and so $\mathcal{F}$. The center of $v_2$ on $C$ is $\mathfrak{c}$, so by the remark after Definition 12.57.9 this proves $\mathrm{PLU}(C)$ for $v_2$.
5. Theorem 12.57.4, with this $C$ and $v' = v_2$, gives $\mathrm{PLU}(C)$ for $v$.
6. Apply $\mathrm{PLU}(C)$ for $v$ to $\mathcal{F} = \emptyset$. It gives a punctual ideal $L$ of $C$ with $S = \mathcal{O}(C, L, v)$ regular. Put $L'' = L + \mathfrak{c}^{N''}$ with $\mathfrak{c}^{N''}C_{\mathfrak{c}} \subseteq LC_{\mathfrak{c}}$. Then $L''C_{\mathfrak{c}} = LC_{\mathfrak{c}}$, so $\mathcal{O}(C, L'', v) = S$ by Lemma 14.21.4, and $V(L'') \subseteq \{\bar x\}$. Lemma 12.18.40, with the closed set $\{\bar x\}$, gives a normal projective model $W'$ and a projective birational $W' \to \bar M$ that is an isomorphism over $\bar M \setminus \{\bar x\}$. By part 3 of that lemma, the local ring of $W'$ at $c_{W'}(v)$ is the localization of the integral closure $\bar S$ of $S$ at its center. The ring $S$ is regular, hence normal, so $\bar S = S$, and this local ring is $S$. So $c_{W'}(v)$ is regular. Since $Z_{\bar M}(v) = \{\bar x\}$ (Proposition 12.47.7, part 2), this is $\mathrm{LU}^{\rm iso}(v; \bar M)$.
7. Proposition 12.47.7, part 3, which needs $\kappa_v$ algebraic over $k$, gives $\mathrm{LU}^{\rm rel}(v, Y)$. $\square$

In rank 2, $v_2 = v$, so $\ell = 2$ always holds, and the theorem is Theorem 12.47.10 for $d = 1$. In case (a), Theorem 12.57.6 is stronger: it needs neither $\ell = 2$ nor $\kappa_v = k$, and it gives the blowup form. The hypothesis $\kappa_v = k$ costs nothing for repairs. By Lemma 12.38.2, an input is good as soon as it is good at the centers of the valuations centered at $s$ with $\kappa_v = k$.

**Example 12.57.14 (height two, rank 3, $\ell = 2$).** Let $k$ be algebraically closed and $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$. Let $v$ be the monomial valuation with
$$v(x_3) = (1, 0, 0), \quad v(x_4) = (1, \sqrt 2, 0), \quad v(x_1) = (0, 1, 0), \quad v(x_2) = (0, 1, 1)$$
in $\mathbb{Z} \oplus (\mathbb{Z} + \mathbb{Z}\sqrt 2) \oplus \mathbb{Z}$ with the lexicographic order. These four values form a basis of the group, so $v$ has rank 3 and rational rank 4, and $\kappa_v = k$. The coarsening $w = v_1$ is the first coordinate. It is the order along $(x_3, x_4)$, so $\mathfrak{p}_w = (x_3, x_4)$ has height 2, and $v$ fails (C). The coarsening $v_2$ is given by the first two coordinates. It is positive on each $x_i$, so it is centered at $s$.

*The input.* Let $I = (x_3, x_4)$ and $Y = \mathrm{Bl}_{(x_3, x_4)} X_s$, an input by Example 12.38.23. The center of $v$ lies in the chart with $u = x_4/x_3$, and $v(u) = (0, \sqrt 2, 0)$. There the center of $w$ is $(x_3)$, so $d = 1$. Let $Y' = \mathrm{Bl}_{(x_1^3, x_2, x_3, u)} Y$. This blows up one point of the fibre over $s$, so $Y'$ is again an input with the same $I$. The generator $x_2$ has the least value. The chart is
$$k[x_1, x_2, a, b, c]/(x_2 a - x_1^3), \qquad a = x_1^3/x_2, \quad b = x_3/x_2, \quad c = u/x_2,$$
localized. It is an $A_2$ surface singularity times a plane, normal, with singular locus $V(x_1, x_2, a)$. The values are $v(a) = (0, 2, -1)$, $v(b) = (1, -1, -1)$ and $v(c) = (0, \sqrt 2 - 1, -1)$. They are positive, so the center of $v$ is the origin, a singular point.

*The model $Y_1$.* Here $I\mathcal{O}_Y = (x_3)$ is already invertible on the chart of $u$. So near the center $Y_1$ is the normalization of $Y'$, which is $Y'$.

*The layer index.* The values of $v_2$ on $x_1$, $x_2$, $a$, $b$ and $c$ are $(0, 1)$, $(0, 1)$, $(0, 2)$, $(1, -1)$ and $(0, \sqrt 2 - 1)$. They are positive, so $c_{Y_1}(v_2) = c_{Y_1}(v)$, and $\ell = 2$. The value $w(b) = 1$, and $w$ is 0 on the other coordinates. So the center of $w$ on $Y_1$ is the divisor $(b)$, and $d = 1$, while $\operatorname{ht}\mathfrak{p}_w = 2$.

*Which results apply.* Theorem 12.57.6 does not apply, because $\operatorname{ht}\mathfrak{p}_w = 2$. Theorem 12.47.11 does not apply, because $c_{Y_1}(v_2) = c_{Y_1}(v)$. Lemma 12.47.6, part 3, does not apply, because $Y_1$ is singular at $c_{Y_1}(v)$. Theorem 12.57.13 applies and gives $\mathrm{LU}^{\rm rel}(v, Y')$. The inputs $Y$ and $Y'$ are toric. Proposition 12.38.26 does not apply as stated, because $IA$ is not of the form $x^c \mathfrak{a}$ with $\mathfrak{a}$ an $\mathfrak{m}$-primary monomial ideal. But its method extends: $I\mathcal{O}_Y$ is invertible and $Y^*$ is regular, so the star subdivisions of the non-regular cones that Step 4 of its proof uses [CLS, Theorem 11.1.9] repair $Y'$. So this example illustrates Theorem 12.57.13. It is not a case that only Theorem 12.57.13 reaches.

Status: computed here by hand. The chart computations were also checked by machine (sympy) in characteristics 0, 2, 3 and 5. No proof depends on the checks.

Lean: none.

### The obstruction when the layer index is at least three

**Proposition 12.57.15 (the obstruction for $\ell \ge 3$).** Let $k$, $v$ and $Y$ be as in Theorem 12.57.13, except that $\ell \ge 3$. Let $C$ be an affine model of $v$ over $k$ with center $\mathfrak{c}$ and $\bar R \subseteq C_{\mathfrak{c}}$. Then $\mathrm{PLU}(C)$ fails for $v$.

Status: proved here, given Lemma 12.57.12 and Proposition 12.53.11, part 2.

Lean: none.

*Proof.* Since $\ell \ge 3$, $\mathfrak{m}_{v_2} \cap \bar R \ne \mathfrak{m}_{\bar R}$. The ring $C_{\mathfrak{c}}$ contains $\bar R$ and is dominated by $v$. By Lemma 12.57.12, $\mathfrak{m}_{v_2} \cap C_{\mathfrak{c}}$ is not the maximal ideal, so the center of $v_2$ on $C$ is not $\mathfrak{c}$. If $\mathrm{PLU}(C)$ held for $v$, then Proposition 12.53.11, part 2, for $v' = v_2$ would make $\mathcal{O}_{v_2}$ a discrete valuation ring. But $v_2$ has rank 2. The proof of parts 1 and 2 of Proposition 12.53.11 uses only Proposition 14.39.3, Volume 3, Lemma 1.1.8, and (D1), so it holds over every field. $\square$

So for $\ell \ge 3$ the method of this section, which always passes through $\mathrm{PLU}$ at some model, is closed. In this case $\mathrm{LU}^{\rm rel}(v, Y)$ would follow from $\mathrm{LU}^{\rm iso}(v; \bar M)$, by Proposition 12.47.7, part 3. The statement $\mathrm{LU}^{\rm iso}(v; \bar M)$ is strictly weaker than $\mathrm{PLU}$ at $\bar R$: $\mathrm{PLU}$ at $\bar R$ gives it (Step 6 of the proof of Theorem 12.57.13), and in Example 12.57.17 it holds while $\mathrm{PLU}$ fails. $\mathrm{LU}^{\rm iso}(v; \bar M)$ suffices. It is not known to be necessary. The obstruction is to the methods that pass through $\mathrm{PLU}$ at a model. It is not an obstruction to $\mathrm{LU}^{\rm rel}(v, Y)$.

**Remark 12.57.16 (what is covered when $\ell \ge 3$).** Keep the setting of Proposition 12.57.15, with $\operatorname{ht}\mathfrak{p}_w \ge 2$. Let $\eta'$ be the finest proper coarsening of $v$, as in Theorem 12.47.11.

1. Rank 3 and $\ell = 3$. Then $\eta' = v_2$, and $\ell = 3$ says that $c_{Y_1}(v_2) \ne c_{Y_1}(v)$, which is the hypothesis $y' \ne c_{Y_1}(v)$ of Theorem 12.47.11. So $\mathrm{LU}^{\rm rel}(v, Y)$ holds when $\mathcal{O}_{Y_1, c_{Y_1}(v_2)}$ satisfies (H$^+_{v_2}$).
2. Rank 4 and $\ell = 4$. Then $\eta' = v_3$ and $c_{Y_1}(v_3) \ne c_{Y_1}(v)$. Theorem 12.47.11 applies under (H$^+_{v_3}$).
3. Rank 4 and $\ell = 3$. Then $c_{Y_1}(v_3) = c_{Y_1}(v)$, so Theorem 12.47.11 does not apply. Theorem 12.57.13 needs $\ell = 2$, so it does not apply either.
4. If $Y_1$ is regular at $c_{Y_1}(v)$, then $\mathrm{LU}^{\rm rel}(v, Y)$ holds by Lemma 12.47.6, part 3, with $M = Y_1$.

Status: items 1 and 2 are proved here, given Theorem 12.47.11; items 3 and 4 are elementary.

Lean: none.

**Example 12.57.17 (the layer index can be 3).** Let $k$ be algebraically closed and $A = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$. Let $v$ be the monomial valuation with
$$v(x_3) = (1, 0, 0), \quad v(x_4) = (1, 0, 1), \quad v(x_1) = (0, 1, 0), \quad v(x_2) = (0, \sqrt 2, 0)$$
in $\mathbb{Z} \oplus (\mathbb{Z} + \mathbb{Z}\sqrt 2) \oplus \mathbb{Z}$ with the lexicographic order. It has rank 3 and rational rank 4. The coarsening $w$ is the order along $(x_3, x_4)$, so $\operatorname{ht}\mathfrak{p}_w = 2$, and $v_2$ is centered at $s$. Let $I = (x_3, x_4)$ and $Y = \mathrm{Bl}_{(x_3, x_4)} X_s$. The center of $v$ lies in the chart with $u = x_4/x_3$, and $v(u) = (0, 0, 1)$, so $v_2(u) = 0$. So $c_Y(v)$ is the origin of the chart, and $c_Y(v_2)$ is the prime $(x_1, x_2, x_3)$. The center of $w$ is $(x_3)$, so $d = 1$. The ideal $I\mathcal{O}_Y = (x_3)$ is invertible, so $Y_1 = Y$, and $\ell = 3$. By Proposition 12.57.15, $\mathrm{PLU}(C)$ fails for $v$ at every affine model $C$ with $\bar R \subseteq C_{\mathfrak{c}}$. Here this does no harm: $Y$ is regular, so $Y$ is good at $c_Y(v)$, and $\mathrm{LU}^{\rm iso}(v; \bar M)$ holds with $W = \bar M$. So the example shows that $\ell = 3$ occurs, and that $\mathrm{LU}^{\rm iso}$ can hold where $\mathrm{PLU}$ fails.

Status: computed here by hand.

Lean: none.

### The field

**Remark 12.57.18 (the ground field).**

1. Lemmas 12.57.1, 12.57.2, 12.57.10 and 12.57.12, Corollary 12.57.3, Theorem 12.57.4 and Proposition 12.57.15 hold over every field. In Proposition 12.57.15 the field enters only through the setting of Theorem 12.57.13.
2. Theorems 12.57.5, 12.57.6 and 12.57.13, Corollary 12.57.7 and Lemma 12.57.11 use Theorem 12.18.61, or its proof. The Setting of Section 12.18 takes $k$ algebraically closed, and its proofs use that $k$ is perfect and infinite, through [KK05, Corollary 2.2] in Step 0 and through Lemma 12.18.54. We expect the same proofs to work over a perfect infinite field once the conventions of Section 12.18 are checked. We have not checked this.
3. Over an imperfect field the question is open. Example 13.6.9 shows that the conclusion of [KK05] can fail there. Section 12.55 uses the theorem of Cutkosky [Cut20] over every field for valuations of rank 1. [Cut20, Theorems 1.1 and 1.3] hold in every rank and over every field, but they are local statements: they give no $\mathrm{LU}^{\rm iso}$ off a given closed set, so they do not replace Theorem 12.18.61 here (Remark 12.61.14). An earlier version of this item said that [Cut20] is a result of rank 1 only. That was wrong. So the route of this section is blocked at Theorem 12.18.61. The layers below $v_2$ are not the problem: they enter only through Theorem 12.57.4, which holds over every field.

Status: a summary of the dependencies; item 3 is a claim about the literature as cited here.

Lean: none.

### What remains

**Problem 12.57.19 (the rest of the case $d = 1$).** Let $k$ be algebraically closed. Let $v$ be an Abhyankar valuation of $K/k$ of rank 3 or 4, centered at $s$, that fails (C), with $\kappa_v = k$ and $\operatorname{ht}\mathfrak{p}_w \ge 2$. Let $Y$ be an input with $d = 1$ such that $Y_1$ is singular at $c_{Y_1}(v)$. Prove $\mathrm{LU}^{\rm rel}(v, Y)$ in each of these cases.

1. Rank 3, $\ell = 3$, and (H$^+_{v_2}$) fails at $c_{Y_1}(v_2)$.
2. Rank 4 and $\ell = 3$.
3. Rank 4, $\ell = 4$, and (H$^+_{v_3}$) fails at $c_{Y_1}(v_3)$.

Also prove Theorems 12.57.5, 12.57.6 and 12.57.13 over an imperfect field, and settle every case of the problem there. Problem 12.47.18 asks for these cases over an algebraically closed field of characteristic $p > 0$.

Status: cases 1 to 3 are solved over an algebraically closed field by Corollary 12.61.6, part 1, given Theorems 12.18.61 and 12.18.102. The imperfect case is open.

Lean: none.

By Proposition 12.57.15 a solution must avoid $\mathrm{PLU}$ at every model above $c_{Y_1}(v)$. A natural next step is a relative form of Theorem 12.57.4: a rank reduction from $v$ to $v_2$ that uses $\mathrm{LU}^{\rm iso}$ of $v_2$ at its own center $c_{Y_1}(v_2)$, not $\mathrm{PLU}$ at $c_{Y_1}(v)$. The proof of Theorem 12.18.102 is the template. Section 12.61 carries out this step. Theorem 12.61.5 repairs $v_2, \dots, v_h$ one layer at a time, each by $\mathrm{LU}^{\rm iso}$ on a projective model, and Examples 12.61.9 and 12.61.12 are inputs outside toric methods.

### Exercises

1. Let $v'$ be a coarsening of $v$ centered at $s$, and let $v''$ be a coarsening finer than $v'$. Show that $v''$ is centered at $s$. Hint: $\mathcal{O}_{v''} \subseteq \mathcal{O}_{v'}$ gives $\mathfrak{m}_{v'} \subseteq \mathfrak{m}_{v''}$, so $\mathfrak{m}_{v''} \cap A \supseteq \mathfrak{m}$.
2. Show that a monomial of degree $nN$ in $n$ variables has an exponent at least $N$. Hint: if every exponent is at most $N - 1$, the degree is at most $n(N - 1)$.
3. Deduce the conclusion of Example 12.38.24 from Corollary 12.57.3, part 2. Hint: there $w = \operatorname{ord}_{x_1}$, so $\operatorname{ht}\mathfrak{p}_w = 1$, and $v_2 = v$ because $v$ has rank 2.
4. In Example 12.57.8, check the values of $a$, $b$, $c$ and $e$, and check that $x_2 a = x_1^3$ becomes $ea = x_1^2$ after the second blowup. Hint: $x_2 = e x_1$, so $e x_1 a = x_1^3$, and divide by $x_1$.
5. In Corollary 12.57.7, let $\bar u$ be the order along a curve through the image of $s$ on $V(x_4)$ in place of the order function of the maximal ideal. Assume that $v$ is still centered at $s$. Show that $v_2$ is then not centered at $s$, and find the coarsening $w$ of the Conventions. Hint: the center of $v_2$ on $A$ is the prime of the curve in $A$, and the finest coarsening that is not centered at $s$ is now $v_2$.
6. In Example 12.57.14, show that $d = 2$ on $X_s$ and $d = 1$ on $Y$. Hint: on $X_s$, $R_w = A_{(x_3, x_4)}$; on $Y$, $R_w$ is the local ring of the chart at the prime $(x_3)$.
7. In Example 12.57.17, compute $c_Y(v_2)$ and $c_Y(v)$ on the chart $k[x_1, x_2, x_3, u]$, and show that $\ell = 3$. Hint: $v_2$ is positive on $x_1$, $x_2$ and $x_3$ and zero on $u$; and $v_3 = v$ is positive on all four.
8. Show that the valuation $v$ in the example after Corollary 12.57.7 is not an Abhyankar valuation, while $v_2$ is. Hint: add the rational ranks along the composite, $1 + 1 + 1 = 3$, and note $\kappa_v = k$; for $v_2$, $2 + 2 = 4$.

### What this section does not prove

- It does not prove $\mathrm{LU}^{\rm rel}(v, Y)$ in the cases of Problem 12.57.19. Corollary 12.61.6, part 1, proves them over an algebraically closed field.
- It does not prove Theorems 12.57.5, 12.57.6 and 12.57.13 or Corollary 12.57.7 over a field that is not algebraically closed. Over a perfect infinite field we expect them, but we have not checked the conventions of Section 12.18. Over an imperfect field the question is open.
- It does not show that $\mathrm{LU}^{\rm iso}(v; \bar M)$ is necessary for $\mathrm{LU}^{\rm rel}(v, Y)$. Proposition 12.57.15 is an obstruction to a method only.
- It gives no example outside toric methods. Examples 12.57.8 and 12.57.14 are toric inputs, and the method of Proposition 12.38.26 repairs them. Examples 12.61.9 and 12.61.12 are not toric: $v$ and the blown up ideal are not monomial in common coordinates (Example 12.61.9, part 4).
- It does not treat the inputs with $d \ge 2$ (Problem 12.47.18, parts 1 and 3), or the valuations that are not Abhyankar beyond Corollary 12.57.7.
- It does not remove the dependence on Theorem 12.18.61, which has one internal referee and no outside reader.
- Nothing in this section is in Lean.

### Status

- Lemma 12.57.1: proved here.
- Lemma 12.57.2: proved here.
- Corollary 12.57.3: proved here, given Theorem 14.42.4 and Proposition 12.38.22.
- Theorem 12.57.4: proved here, given the proof of Theorem 12.53.5, part 2, and local uniformization in transcendence degree at most 3.
- Theorem 12.57.5: proved here, given Theorem 12.18.61, Lemma 12.18.40 and Lemma 12.7.6.
- Theorem 12.57.6: proved here, given Theorems 12.57.4 and 12.57.5, and so Theorems 12.18.61 and 13.6.5, and given Theorem 14.42.4.
- Corollary 12.57.7: proved here, given the same results as Theorem 12.57.6.
- Example 12.57.8: computed here; also checked by machine; an illustration.
- Definition 12.57.9: definition.
- Lemma 12.57.10: proved here, given Lemma 12.49.2.
- Lemma 12.57.11: proved here, given the proof of Theorem 12.18.61 and Proposition 12.18.58.
- Lemma 12.57.12: proved here.
- Theorem 12.57.13: proved here, given Proposition 12.47.7, Theorem 12.57.4 and the proof of Theorem 12.18.61.
- Example 12.57.14: computed here; also checked by machine; an illustration.
- Proposition 12.57.15: proved here, given Proposition 12.53.11, part 2.
- Remark 12.57.16: items 1 and 2 given Theorem 12.47.11; items 3 and 4 elementary.
- Example 12.57.17: computed here.
- Remark 12.57.18: a summary of the dependencies.
- Problem 12.57.19: cases 1 to 3 solved over an algebraically closed field by Corollary 12.61.6, part 1; the imperfect case is open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) The note read as if the field did not matter. Theorems 12.57.5, 12.57.6 and 12.57.13, Corollary 12.57.7 and Lemma 12.57.11 are proved only for $k$ algebraically closed, through Theorem 12.18.61, and the imperfect case is open (Remark 12.57.18). (2) The note said that only its main theorem for height at least two reaches its second example. That example is a toric input, like the first, and the method of Proposition 12.38.26 extends to it. Both examples are illustrations only. (3) The note said that $\mathrm{LU}^{\rm rel}(v, Y)$ needs $\mathrm{LU}^{\rm iso}(v; \bar M)$ when $\ell \ge 3$. Only "suffices" is proved, and we say so after Proposition 12.57.15. (4) The note named the layer index $j$, the letter of the morphism of Proposition 12.47.7. We call it $\ell$. (5) In Lemma 12.57.10, part 1, the note applied the radical test without an affine model over the right base. We clear the denominators by a unit outside the center, which does not change the radical. (6) In Lemma 12.57.10, part 2, the note did not write out the ring over $C$. We write out $B^\circ = C[L_1/h_1][L_2/h_2]$ and the element $H$, and we drop the hypothesis that $R^*$ is normal, which the proof does not use. (7) Lemma 12.57.11 does not assume that the center is a closed point. In Theorem 12.57.13 it is applied at $c_{M_1}(v_2)$, which need not be closed. (8) The bound $\operatorname{trdeg}_k \kappa(v_2) \le 2$ holds for every $v$, not only for Abhyankar valuations, and the proof of Lemma 12.57.1, part 3, uses the residue valuation of $v$ on $\kappa(v_2)$, not a valuation of $\kappa_w$. (9) The note proposed to update Problem 12.47.18, part 1. The case $d = 1$ in ranks 3 and 4 is part 2, and we update part 2. (10) In the example after Corollary 12.57.7, $\bar u$ must be centered at the image of $s$. (11) "Only if" in Theorem 12.57.6, part 3, is proved through Proposition 12.38.22, part 4, which holds over every field, and not only through Proposition 12.53.11, part 4, which Section 12.53 states in characteristic $p > 0$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section treats an Abhyankar valuation one layer at a time. The layer of rank 2 is Theorem 12.18.61, which rests on [KK05] through Lemma 12.18.54. The deeper layers enter through the reduction of Section 12.53, where they need local uniformization only in transcendence degree at most 2, from [Lip78]. Condition (C) is replaced by a weaker condition on one layer: the second coarsening is centered at the point where we work. When that fails, Proposition 12.57.15 shows that no method through punctual local uniformization can work. The results are results of this project, not in a journal. A referee of this project checked them.

- [AM69] M. F. Atiyah and I. G. Macdonald, Introduction to Commutative Algebra, Addison-Wesley, 1969. Used: Proposition 3.11 (primes and ideals of a localization), in the remark after Definition 12.57.9, and Proposition 5.12 (integral closure commutes with localization), in Lemmas 12.57.10 and 12.57.11.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter I, Theorem 3.9A (finiteness of integral closure), in Theorem 12.57.5 and Lemma 12.57.10.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833 to 846, arXiv math/0304159. Used: Corollary 2.2, through Step 0 of the proof of Theorem 12.18.61 and through Lemma 12.18.54, in Theorems 12.57.5, 12.57.6 and 12.57.13.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. Used: through Theorem 13.6.6, in Theorem 12.57.4 only when the coarsening has rank 1 and the characteristic is positive. Not used in Theorems 12.57.6 and 12.57.13.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151 to 207. Used: through Theorem 13.6.5, in Theorem 12.57.4.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859 to 891, arXiv:2003.06374. Not used in a proof. Cited in Remark 12.57.18.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Theorem 11.1.9, through the method of Proposition 12.38.26, in Example 12.57.14.
