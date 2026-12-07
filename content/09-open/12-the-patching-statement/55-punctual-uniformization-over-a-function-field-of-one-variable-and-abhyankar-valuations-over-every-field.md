---
title: Punctual uniformization over a function field of one variable, and Abhyankar valuations over every field
nodes: [SG000000BV, SG0000001J, SG0000001H]
sources: [Cut20, KK05, Abh56, Mat, CLS, Kap42, CM17, CP19, Kuh00]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Punctual uniformization over a function field of one variable, and Abhyankar valuations over every field

Section 12.53 reduces the pointwise step for a valuation $v$ of rank at least $2$ with condition (C) to punctual local uniformization $\mathrm{PLU}(A, v_1)$ of its coarsest nontrivial coarsening $v_1$. Two cases stayed open there. The first is the case $d_1 = 1$ with $v_1$ not discrete (Problem 12.53.15). The second is class 6 of Problem 12.46.13 with $d_1 = 1$, an Abhyankar valuation whose residue field is not separable over $k$ (Remark 12.53.14). In both cases $v_1$ is a valuation of rank one of a function field of transcendence degree $3$ over the field $k(y)$, which is never perfect, with a residue field that is algebraic over $k(y)$ and can be a proper and inseparable extension of it. This section treats both cases.

The second case closes completely. Cutkosky proves local uniformization of Abhyankar valuations over every ground field, with no hypothesis of separability [Cut20]. His regular local rings have a regular system of parameters whose values form a basis of the value group, and this is the input of Proposition 14.39.8. So Theorem 14.39.9 holds over every field, without the hypotheses that the field is perfect and algebraically closed in the function field (Theorem 12.55.2). With Theorem 12.53.5 this gives $\mathrm{PLU}(A, v)$ and the pointwise step for every Abhyankar valuation with (C), in every rank and over every field of characteristic $p$ (Corollary 12.55.3). This closes class 6 of Problem 12.46.13 under (C) and item 3 of Problem 12.53.15.

For the first case we make the passage to $k(y)$ exact. Under (C), with $d_1 = 1$, the pointwise step follows from $\mathrm{PLU}$ at one explicit affine model $B_{0,y}$ of $v_1$ over $k(y)$ (Proposition 12.55.4). The valuation $v_1$ is never an Abhyankar valuation in this case (Proposition 12.55.5). Then we extend the methods of Sections 12.48, 12.49 and 12.51 to residue fields that are algebraic over the ground field. The quadratic sequence keeps parameters inside the models and monomial chart denominators, although the parameters are no longer canonical (Lemma 12.55.6 and Corollary 12.55.7), and the theorems on products and on dense extensions hold as before (Theorem 12.55.8). This gives three sufficient conditions for $d_1 = 1$ (Corollary 12.55.9). A new theorem treats a generator whose residue is algebraic of degree $d$ over the residue field of a subfield, when one monic polynomial of degree $d$ in it is dense (Theorem 12.55.11). An explicit valuation with a purely inseparable residue extension over $k(y)$ falls under this theorem (Example 12.55.12), and no result before this section is known to cover it. The section ends with a sorting of one element over a subfield (Lemma 12.55.13), a conjecture for the ramified analogue of Theorem 12.55.11 (Conjecture 12.55.14), and the open class (Problem 12.55.15).

The external inputs are the theorems of Cutkosky [Cut20, Theorems 1.1 and 1.3], the theorem of Abhyankar in dimension $2$ (Volume 5, Theorem 1.2.6, from [Abh56]), local uniformization in transcendence degree $2$ over any field (Volume 5, Proposition 3.1.2), the fundamental inequality (Volume 3, Theorem 3.1.2), the inputs of Theorem 12.53.5 in rank at least $2$, which include local uniformization in transcendence degree at most $3$ over imperfect fields, and standard facts from [Mat]. The results come from a research note of this project and a referee report on it, and the handbook contains only what the referee accepts. No item depends on a computer.

### Conventions

We keep the Conventions of Sections 12.48, 12.51 and 12.53. In particular, affine models, their centers, punctual ideals, punctual local rings, the rings $\mathcal{O}(C, J, \mu)$, $\mu$-minimal elements, fact (A) and the intermediate ring lemma (Lemma 14.13.5, part 2) are as in Section 14.39. $\mathrm{PLU}(C)$ is Definition 14.39.4, part 2, $\mathrm{PMon}(C)$ is Definition 14.41.5, and $\mathrm{PLU}(A, v)$ is Definition 14.42.2. Dense elements are as in Section 12.51, property (★) is as in Section 12.48 after Theorem 12.48.6, and the quadratic sequence and the phrase "reaches $\mathcal{O}_\mu$" are as in Section 14.40. (D1) is Lemma 13.2.8, part 1, also called Lemma 3.43.2 (D1). The fundamental inequality for a finite extension of valued fields is Volume 3, Theorem 3.1.2.

In the general results $K_0$ is an arbitrary field, $F/K_0$ is a function field, and affine models are affine models over $K_0$ in the sense of Section 14.39, with $K_0$ in the role of the field $K$ there. Section 14.39 works over a general base field, so its results apply over $K_0$. A valuation of $F/K_0$ of rank one, rational rank $r$ and residue transcendence degree $d$ is an *Abhyankar valuation* if $r + d = \operatorname{trdeg}_{K_0}F$.

In the applications we use the setting of Section 12.53. So $k$ is a field of characteristic $p > 0$, $X$ is an integral regular quasi-projective 4-fold over $k$ with function field $K$, $s \in X$ is a closed point, $A = \mathcal{O}_{X, s}$, $v$ is a valuation of $K$ centered at $s$ with value group $\Gamma$, rank $r$ and residue field $\kappa_v$, and $\operatorname{Spec} B_0$ is an affine open neighbourhood of $s$. If $r \ge 2$, then $v_1$ is the coarsest nontrivial coarsening of $v$, with residue field $\kappa_1$ and $d_1 = \operatorname{trdeg}_k\kappa_1$, and $\bar v$ is the residue valuation of $v$ on $\kappa_1$. Condition (C) is that of Lemma 12.38.15. The *pointwise step at $v$* is the set of the five equivalent statements of Theorem 14.42.4, part 3.

Let $r \ge 2$ and $d_1 = 1$. We choose an element $y \in \mathcal{O}_{v_1}$ whose residue $\bar y \in \kappa_1$ is transcendental over $k$, and we put $S = k[y] \setminus \{0\}$ and $B_{0,y} = S^{-1}(B_0[y])$. By Proposition 12.53.9, part 3, $v_1$ is then a valuation of the function field $K/k(y)$ of transcendence degree $3$, trivial on $k(y)$, with residue field $\kappa_1$ algebraic over $k(y)$. The field $k(y)$ is not perfect, because $y$ is not a $p$-th power in it.

In the proofs that follow Theorem 12.51.3, the approximation integer is called $M$, because $K$ denotes a field here.

### Abhyankar valuations over every field

**Lemma 12.55.1 (monotonicity of PLU).** Let $\mu$ be a nontrivial valuation of rank one of a function field $F/K_0$, and let $C \subseteq B$ be affine models of $\mu$. If $\mathrm{PLU}(B)$ holds, then $\mathrm{PLU}(C)$ holds.

Status: proved here, given Theorem 14.39.6, part 1, and Lemma 14.13.5.

Lean: none.

*Proof.* Write $B = C[I/h]$ as in Lemma 14.13.5, part 5, and let $P$, $C_P$ and $S_P$ be as in Theorem 14.39.6. Let $Z \subseteq \mathcal{O}_\mu$ be finite. Let $Z'$ be the union of $Z$ and a finite set of generators of the $K_0$-algebra $C_P$. By $\mathrm{PLU}(B)$ there is a punctual ideal $L$ of $B$ such that $R = \mathcal{O}(B, L, \mu)$ is regular and contains $Z'$. Then $C_P \subseteq R$. The ring $R$ is local and dominated by $\mu$, so the elements of $C_P$ outside the center of $\mu$ are units of $R$, and $S_P \subseteq R$. By Theorem 14.39.6, part 1, $R$ is a punctual local ring of $C$. It is regular and contains $Z$. $\square$

This is the step from statement 3 to statement 2 of Theorem 14.39.6, part 3, for one pair of models.

**Theorem 12.55.2 (Theorem 14.39.9 over every field).** Let $K_0$ be a field, let $F/K_0$ be a function field of transcendence degree $n$, and let $\nu$ be a valuation of $F/K_0$ of rank one, rational rank $r$ and residue transcendence degree $d$ with $r + d = n$. Then $\mathrm{PLU}(C)$ holds at each affine model $C$ of $\nu$ over $K_0$. So $\nu$ is punctually uniformized at each affine model $C$, and $(\mathrm{Pt})(C)$ holds for $\nu$ at each affine model $C$.

Status: proved here, given [Cut20, Theorem 1.3], with [Cut20, Theorem 1.1] and the definitions of [Cut20, Section 2], Proposition 14.39.8, Lemma 12.55.1, Theorem 14.39.6, part 4, and Lemma 14.13.5.

Lean: none.

*Proof.* Let $\Gamma_\nu$ be the value group. Let $C$ be an affine model with center $\mathfrak{c}$, and let $S = C_{\mathfrak{c}}$. It is a local domain essentially of finite type over $K_0$ with fraction field $F$, that is, an algebraic local ring of $F$ in the sense of [Cut20, Section 2], and $\nu$ dominates it. By [Cut20, Theorem 1.3] there is a regular algebraic local ring $R$ of $F$ that dominates $S$, is dominated by $\nu$, and satisfies conclusion 1) of [Cut20, Theorem 1.1]. The valuation has rank one, so in the notation of [Cut20] we have $t = 1$, and conclusion 1) says that $R$ has a regular system of parameters $x_1, \dots, x_r$ whose values form a $\mathbb{Z}$-basis of $\Gamma_\nu$. So $\dim R = r$, and the values $\nu(x_1), \dots, \nu(x_r)$ are linearly independent over $\mathbb{Q}$.

The ring $R$ is the localization of a finitely generated $K_0$-algebra $B_1 \subseteq R$ with fraction field $F$ at the prime $\mathfrak{b}_1 = \mathfrak{m}_R \cap B_1$, which is the center of $\nu$ on $B_1$, because $\nu$ dominates $R$. Put $B = B_1[C, x_1, \dots, x_r]$. Then $B_1 \subseteq B \subseteq R = (B_1)_{\mathfrak{b}_1}$, because $C \subseteq S \subseteq R$. So $B$ is an affine model of $\nu$ that contains $C$, and by the intermediate ring lemma its local ring at the center is $R$. Proposition 14.39.8, with $\dim B_{\mathfrak{b}} = r$ and the parameters $x_1, \dots, x_r \in B$, gives $\mathrm{PLU}(B)$. Lemma 12.55.1 gives $\mathrm{PLU}(C)$. With $Z = \emptyset$ this says that $\nu$ is punctually uniformized at $C$.

The model $B$ is a uniformizing model of $\nu$ that contains $C$, so $\nu$ has local uniformization over $K_0$. Statement 2 of Theorem 14.39.6, part 3, holds for every affine model, and Theorem 14.39.6, part 4, gives $(\mathrm{Pt})(C)$ for each $C$. $\square$

When $\kappa_\nu$ is separable over $K_0$, [KK05, Theorem 1.1] gives a model of the same kind, and the proof of Theorem 14.39.9 uses it. So Theorem 12.55.2 adds the case where $\kappa_\nu$ is not separable over $K_0$, which needs an imperfect field $K_0$. It also drops the hypothesis of Theorem 14.39.9 that $K_0$ is algebraically closed in $F$: [Cut20] makes no assumption on the ground field. The auxiliary elements $\zeta_j$ of the proof of Theorem 14.39.9 are not needed here, because the values of the parameters from [Cut20] already form a basis of $\Gamma_\nu$. We use the statements of [Cut20, Theorems 1.1 and 1.3] and the definitions of [Cut20, Section 2], not their proofs.

**Corollary 12.55.3 (Abhyankar valuations with condition (C)).** Let $k$ be a field of characteristic $p > 0$, perfect or not, and let $X$, $s$, $A$ and $B_0$ be as in the Conventions. Let $v$ be an Abhyankar valuation of $K/k$ centered at $s$ that satisfies (C) at $A$. If $v$ has rank one, (C) holds automatically (Lemma 12.38.15). Then:

1. $\mathrm{PLU}(A, v)$ holds.
2. For each input $(X, I, s, f \colon Y \to X_s)$ over $k$ with this $X$ and this $s$, $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form, by one $\mathfrak{m}$-primary blowup (Theorem 14.42.4, part 1).
3. The pointwise step at $v$ holds (Theorem 14.42.4, part 3).

This holds for every rank $r$ and for every residue field $\kappa_v$, separable over $k$ or not.

Status: proved here, given Theorem 12.55.2, Lemmas 14.42.3 and 12.38.15 and Theorem 14.42.4. For $r \ge 2$ it also uses Lemma 12.53.2, part 3, and Theorem 12.53.5, part 2, with the inputs of Theorem 12.53.5: Lemma 13.5.2, a result of this project, and local uniformization in transcendence degree at most $3$ (Lemma 13.6.1, Proposition 13.6.2 and Theorems 13.6.5 and 13.6.6) over the field $k$, which can be imperfect. For $d_1 = 1$ only Lemma 13.6.1 and Proposition 13.6.2 are used (Proposition 12.53.9, part 1). For $d_1 = 2$ Theorem 13.6.6 is not used. For $d_1 = 3$ Theorem 13.6.6, from [CP19], is used.

Lean: none.

*Proof.* By Lemma 14.42.3, $B_0$ is an affine model of $v$ over $k$ with local ring $A$ at its center, and $\mathrm{PLU}(A, \mu) \Leftrightarrow \mathrm{PLU}(B_0)$ for each valuation $\mu$ of $K$ centered at $s$.

Let $r = 1$. Theorem 12.55.2 with $K_0 = k$, $F = K$, $\nu = v$ and $C = B_0$ gives $\mathrm{PLU}(B_0)$, so $\mathrm{PLU}(A, v)$ holds.

Let $r \ge 2$. By Lemma 12.53.2, part 3, $v_1$ is an Abhyankar valuation of $K/k$, and it has rank one. By (C), $v_1$ is centered at $s$, so $B_0 \subseteq A \subseteq \mathcal{O}_{v_1}$, and $B_0$ is an affine model of $v_1$. Theorem 12.55.2 gives $\mathrm{PLU}(B_0)$ for $v_1$, so $\mathrm{PLU}(A, v_1)$ holds. Theorem 12.53.5, part 2, with $v' = v_1$, gives $\mathrm{PLU}(A, v)$.

Parts 2 and 3 follow from part 1 by Theorem 14.42.4, parts 1 and 3, since $v$ satisfies (C). $\square$

So class 6 of Problem 12.46.13 is closed under (C), in every rank, in the form of $\mathrm{PLU}(A, v)$, given Theorem 12.53.5 in rank at least $2$. This answers Problem 12.53.15, item 3. The case split of Remark 12.53.14 by $d_1$ is no longer needed, because Theorem 12.55.2 treats $d_1 = 1$, $2$ and $3$ in the same way. The output is $\mathrm{LU}^{\rm rel}(v, Y)$ in the blowup form of Theorem 14.42.4, part 1. We do not claim the monomial form of Theorem 12.38.16 for these valuations. For $\kappa_v$ separable over $k$, Theorem 12.38.16 and Remark 12.38.20 already give $\mathrm{LU}^{\rm rel}(v, Y)$.

### The case $d_1 = 1$ over the field $k(y)$

**Proposition 12.55.4 (the exact problem over $k(y)$).** Assume (C), $r \ge 2$ and $d_1 = 1$, and let $y$, $S$ and $B_{0,y}$ be as in the Conventions.

1. $y \notin A$.
2. $B_{0,y}$ is an affine model of $v_1$ over $k(y)$, and it lies in each affine model of $v_1$ over $k(y)$ that contains $B_0$. Its local ring at the center has dimension $3$.
3. Let $B'$ be an affine model of $v_1$ over $k(y)$ that contains $B_0$, and assume that $\mathrm{PLU}(B')$ holds over $k(y)$. Then $\mathrm{PLU}(A, v_1)$, $\mathrm{PLU}(A, v)$ and the pointwise step at $v$ hold.
4. A model $B'$ as in part 3 exists if and only if $\mathrm{PLU}(B_{0,y})$ holds over $k(y)$.

Status: proved here, given Proposition 12.53.9, parts 1 and 3, Lemma 12.55.1, Lemmas 14.42.3 and 12.38.15, and (D1).

Lean: none.

*Proof.* 1. Let $\mathfrak{m}$ be the maximal ideal of $A$. By (C) and Lemma 12.38.15, $v_1(g) > 0$ for each nonzero $g \in \mathfrak{m}$, so $A \subseteq \mathcal{O}_{v_1}$ and $\mathfrak{m} \subseteq \mathfrak{m}_{v_1}$. So the residue map of $v_1$ on $A$ factors through $A/\mathfrak{m} = \kappa(s)$, which is finite over $k$ because $s$ is a closed point. The residue of each element of $A$ is therefore algebraic over $k$, and $\bar y$ is not. So $y \notin A$.

2. The elements of $S$ have value $0$ under $v_1$, because $\bar y$ is transcendental over $k$. So $B_{0,y} \subseteq \mathcal{O}_{v_1}$. It is a finitely generated $k(y)$-algebra with fraction field $K$, so it is an affine model of $v_1$ over $k(y)$. Each $k(y)$-algebra that contains $B_0$ contains $B_{0,y}$. The local ring of $B_{0,y}$ at its center is essentially of finite type over $k(y)$, its fraction field has transcendence degree $3$ over $k(y)$, and its residue field lies in $\kappa_1$, which is algebraic over $k(y)$. By (D1) its dimension is $3$.

3. Let $b'_1, \dots, b'_q$ generate the $k(y)$-algebra $B'$, and put $B = B_0[y, b'_1, \dots, b'_q]$. It is a finitely generated $k$-algebra in $\mathcal{O}_{v_1}$ with fraction field $K$ that contains $y$, so it is an affine model of $v_1$ over $k$, and $S^{-1}B = B'$. By Proposition 12.53.9, part 3, $\mathrm{PLU}(B')$ over $k(y)$ gives $\mathrm{PLU}(B)$ over $k$. Lemma 12.55.1 over $k$, applied to $B_0 \subseteq B$, gives $\mathrm{PLU}(B_0)$ for $v_1$. By (C), $v_1$ is centered at $s$, so Lemma 14.42.3 gives $\mathrm{PLU}(A, v_1)$. Proposition 12.53.9, part 1, gives $\mathrm{PLU}(A, v)$ and the pointwise step at $v$.

4. If $\mathrm{PLU}(B_{0,y})$ holds, take $B' = B_{0,y}$. Conversely, $B_{0,y} \subseteq B'$ by part 2, and Lemma 12.55.1 over $k(y)$ gives $\mathrm{PLU}(B_{0,y})$. $\square$

The converse of part 3 is open. By Lemma 14.42.3, $\mathrm{PLU}(A, v_1)$ is $\mathrm{PLU}(B_0)$ over $k$. The ring $B_0[y]$ is not contained in $A$ by part 1, so it is not a punctual local ring of $B_0$, and $\mathrm{PLU}(B_0)$ says nothing directly about models that contain $y$. A positive answer to Problem 12.53.15, item 2, would give the converse: local uniformization of $v_1$ (Corollary 13.5.7) gives an affine model $B \supseteq B_0[y]$ with a regular local ring at its center, Problem 12.53.15, item 2, would give $\mathrm{PLU}(B)$, Proposition 12.53.9, part 3, gives $\mathrm{PLU}(S^{-1}B)$, and Lemma 12.55.1 gives $\mathrm{PLU}(B_{0,y})$. Parts 3 and 4 hold for each choice of $y$, so any one choice that works is enough. Local uniformization of $v_1$ over $k(y)$ holds by Corollary 13.5.7, through Theorem 13.6.6 and [CP19], so regular affine models above $B_{0,y}$ exist. What is missing is $\mathrm{PLU}$ at one of them.

**Proposition 12.55.5 ($v_1$ is not an Abhyankar valuation).** Assume (C), $r \ge 2$, $d_1 = 1$ and $\operatorname{rr}(v_1) \le 2$. This holds in the class of Problem 12.53.15. Then:

1. $v_1$ is not an Abhyankar valuation of $K/k$;
2. $v_1$ is not an Abhyankar valuation of $K/k(y)$, for each $y$ as in the Conventions;
3. $v$ is not an Abhyankar valuation of $K/k$.

Status: proved here, given Lemma 12.53.2, parts 3 and 4, and Proposition 12.53.9, part 3.

Lean: none.

*Proof.* 1. $\operatorname{rr}(v_1) + d_1 \le 2 + 1 < 4$.

2. By Proposition 12.53.9, part 3, $\operatorname{trdeg}_{k(y)}K = 3$ and $\kappa_1$ is algebraic over $k(y)$. So an Abhyankar valuation of $K/k(y)$ with this residue field has rational rank $3$, and $\operatorname{rr}(v_1) \le 2$.

3. This is Lemma 12.53.2, part 4. It also follows from part 1 and Lemma 12.53.2, part 3. $\square$

So in the class of Problem 12.53.15 the results on Abhyankar valuations, Theorem 12.38.16 and Theorem 12.55.2, apply neither to $v$ nor to $v_1$, over $k$ or over $k(y)$. Let $\operatorname{rr}(v_1) = 2$, and choose $u_1, u_2 \in K$ whose values are linearly independent over $\mathbb{Q}$. Then $E = k(y)(u_1, u_2)$ has transcendence degree $2$ over $k(y)$, and $v_1|_E$ is an Abhyankar valuation of $E/k(y)$ of rational rank $2$ with a residue field algebraic over $k(y)$. If $K = E(z)$ for some $z$, then $z$ has one of the types of Lemma 12.55.13 over $E$. The type (D) is Corollary 12.55.9, item 3, and a dense key polynomial is Theorem 12.55.11. A product as in Corollary 12.55.9, item 2, needs a subfield of rational rank $1$, so in rational rank $2$ it uses a different subfield.

### Quadratic sequences with an algebraic residue field

In this subsection we fix the following setting. Let $K_0$ be a field, let $E/K_0$ be a function field of transcendence degree $m \ge 1$, and let $v_E$ be a nontrivial valuation of $E/K_0$ of rank one whose residue field $\kappa_E$ is algebraic over $K_0$. Let $D_0$ be an affine model of $v_E$ over $K_0$ whose local ring $R_0$ at its center $\mathfrak{d}_0$ is regular. By (D1), $\dim R_0 = m$. Choose a regular system of parameters $x_{0,1}, \dots, x_{0,m}$ of $R_0$ that lies in $D_0$.

We define $D_j$, $R_j$ and parameters $x_{j,1}, \dots, x_{j,m} \in D_j$ inductively. Order the parameters of level $j$ so that $x_{j,1}$ has the least value. Put $e_{j,i} = x_{j,i}/x_{j,1}$ for $2 \le i \le m$, $D_{j+1} = D_j[e_{j,2}, \dots, e_{j,m}]$, let $R_{j+1}$ be the local ring of $D_{j+1}$ at its center $\mathfrak{d}_{j+1}$, and let $\kappa_j = R_j/\mathfrak{m}_j$, which is the fraction field of $D_j/\mathfrak{d}_j$. The parameters of level $j + 1$ are chosen in Lemma 12.55.6, part 1.

**Lemma 12.55.6 (parameters along the quadratic sequence).** In this setting, for each $j \ge 0$:

1. $R_{j+1} = \mathcal{O}(R_j, \mathfrak{m}_j, v_E)$, so $(R_j)$ is the quadratic sequence of $R_0$ along $v_E$, and each $R_j$ is regular of dimension $m$. Let $S_j$ be the set of the indices $i \ge 2$ with $v_E(e_{j,i}) > 0$. Then $R_{j+1}$ has a regular system of parameters $x_{j+1,1}, \dots, x_{j+1,m}$ that lies in $D_{j+1}$ and consists of $x_{j,1}$, the elements $e_{j,i}$ with $i \in S_j$, and $m - 1 - |S_j|$ further elements of $D_j[e_{j,2}, \dots, e_{j,m}]$. The elements $e_{j,i}$ with $i \notin S_j$ are units of $R_{j+1}$.
2. Let $g$ be a unit of $R_j$ times a monomial, with exponents in $\mathbb{N}$, in $x_{j,1}, \dots, x_{j,m}$. Then $g$ is a unit of $R_{j+1}$ times a monomial, with exponents in $\mathbb{N}$, in $x_{j+1,1}, \dots, x_{j+1,m}$.
3. Put $H_0 = 1$. Given $H_j$, choose an integer $a_j \ge 1$ with $H_j^{a_j}x_{j,i} \in D_0$ for each $i$, and put $H_{j+1} = H_j^{a_j} \cdot (H_j^{a_j}x_{j,1})$, which is $H_j^{2a_j}x_{j,1}$. Then $H_j \in D_0 \setminus \{0\}$, $H_j\gamma \in D_0$ for each $\gamma = e_{l,i}$ with $l < j$, and $H_j$ is a unit of $R_j$ times a monomial, with exponents in $\mathbb{N}$, in $x_{j,1}, \dots, x_{j,m}$. So $D_j = D_0[I_j/H_j]$ with $I_j = (H_j) + (H_je_{l,i} : l < j,\ 2 \le i \le m)$, in the form of Lemma 14.13.5, part 5, and $D_j \subseteq D_0[1/H_j]$.

Status: proved here, given Lemma 14.13.5, (D1) and [Mat, Theorems 14.2, 19.3 and 19.5].

Lean: none.

*Proof.* 1. Assume that $R_j$ is regular of dimension $m$ with the regular system of parameters $x_{j,*}$. The element $x_{j,1}$ has the least value among the generators of $\mathfrak{m}_j$, so it is $v_E$-minimal in $\mathfrak{m}_j$, and $R_j[\mathfrak{m}_j/x_{j,1}] = R_j[e]$ with $e = (e_{j,2}, \dots, e_{j,m})$. Each $e_{j,i}$ has value at least $0$. Let $P'$ be the center of $v_E$ on $R_j[e]$. It contains $x_{j,1}$.

The ring $R_j[e]$ is a quotient of $R_j[E_2, \dots, E_m]$ by an ideal that contains the elements $x_{j,1}E_i - x_{j,i}$. Modulo $x_{j,1}$ these elements become $x_{j,i}$, so $Q = R_j[e]/x_{j,1}R_j[e]$ is a quotient of $R_j[E]/(x_{j,1}, \dots, x_{j,m}) = \kappa_j[E_2, \dots, E_m]$. The prime $P'$ corresponds to a prime $\bar P$ of $\kappa_j[E]$. The domain $\kappa_j[E]/\bar P$ embeds in $\kappa_E$, which is algebraic over $K_0$ and so over $\kappa_j$. A domain that is algebraic over a field is a field. So $\bar P$ is a maximal ideal. The ring $\kappa_j[E]_{\bar P}$ is regular [Mat, Theorems 19.3 and 19.5], and its dimension is $m - 1$ by (D1) over $\kappa_j$.

For $i \in S_j$ we have $e_{j,i} \in P'$, so $E_i \in \bar P$. The ring $\kappa_j[E]/(E_i : i \in S_j)$ is a polynomial ring in $m - 1 - |S_j|$ variables, so its localization at the image of $\bar P$ is regular of dimension $m - 1 - |S_j|$, by the same two facts. By [Mat, Theorem 14.2], the elements $E_i$ with $i \in S_j$ are part of a regular system of parameters of $\kappa_j[E]_{\bar P}$. Complete them by elements $\varphi_1, \dots, \varphi_{m-1-|S_j|} \in \bar P$. Their coefficients lie in $\kappa_j$, the fraction field of $D_j/\mathfrak{d}_j$. Multiplying $\varphi_l$ by a nonzero element of $D_j/\mathfrak{d}_j$, which is a unit of $\kappa_j$, does not change the ideal that it generates. So we may take its coefficients in $D_j/\mathfrak{d}_j$, lift them to $D_j$, and obtain $\Phi_l \in D_j[E]$. Put $g_l = \Phi_l(e) \in D_j[e] = D_{j+1}$.

The maximal ideal of $R_j[e]_{P'}$ is generated by $x_{j,1}$ and by lifts of generators of the maximal ideal of $Q_{P'}$, which is a quotient of $\kappa_j[E]_{\bar P}$. So it is generated by the $m$ elements $x_{j,1}$, $e_{j,i}$ with $i \in S_j$, and $g_l$. The ring $R_j[e]_{P'}$ is essentially of finite type over $K_0$, with fraction field $E$ and a residue field algebraic over $K_0$, so its dimension is $m$ by (D1). So it is regular, and these $m$ elements form a regular system of parameters. We have $D_{j+1} \subseteq R_j[e] \subseteq R_j[e]_{P'}$, and each element of $R_j$ is a quotient of elements of $D_j \subseteq D_{j+1}$ with a denominator outside $\mathfrak{d}_j$, hence outside $\mathfrak{d}_{j+1}$. So $D_{j+1} \subseteq R_j[e] \subseteq (D_{j+1})_{\mathfrak{d}_{j+1}}$, and by the intermediate ring lemma $R_{j+1} = R_j[e]_{P'} = \mathcal{O}(R_j, \mathfrak{m}_j, v_E)$. For $i \notin S_j$ the element $e_{j,i}$ has value $0$, so it is a unit of $R_{j+1}$.

2. The units of $R_j$ are units of $R_{j+1}$. The element $x_{j,1}$ is a parameter of level $j + 1$. For $i \in S_j$, $x_{j,i} = x_{j,1}e_{j,i}$ is a product of two parameters of level $j + 1$. For $i \notin S_j$, $x_{j,i} = x_{j,1}e_{j,i}$ is a parameter times a unit.

3. By induction on $j$. For $j = 0$ the claims are clear. Assume them for $j$. The ring $D_{j+1}$ is generated over $D_0$ by the elements $e_{l,i}$ with $l \le j$. Each $x_{j,i}$ lies in $D_j$, so it is a polynomial over $D_0$ in the elements $e_{l,i}$ with $l < j$, and $H_j\gamma \in D_0$ for these. So $H_j^ax_{j,i} \in D_0$ for each $a$ at least the degree of that polynomial, and $a_j$ exists. Then
$$H_{j+1}e_{j,i} = H_j^{a_j}\,(H_j^{a_j}x_{j,i}) \in D_0,\qquad H_{j+1}\gamma = (H_j\gamma)\,H_j^{a_j - 1}\,(H_j^{a_j}x_{j,1}) \in D_0 \quad (\gamma = e_{l,i},\ l < j),$$
and $H_{j+1} = H_j^{a_j}(H_j^{a_j}x_{j,1})$ is a nonzero element of $D_0$. Lemma 14.13.5, part 5, gives $D_{j+1} = D_0[I_{j+1}/H_{j+1}]$. By induction $H_j$ is a unit of $R_j$ times a monomial in $x_{j,*}$, so by part 2 it is a unit of $R_{j+1}$ times a monomial in $x_{j+1,*}$, and $x_{j,1}$ is a parameter of level $j + 1$ by part 1. So $H_{j+1} = H_j^{2a_j}x_{j,1}$ is a unit of $R_{j+1}$ times a monomial in $x_{j+1,*}$. $\square$

When $\kappa_E = K_0$, the further parameters of part 1 can be taken as $e_{j,i} - c_{j,i}$ with $c_{j,i} \in K_0$, one can take $a_j = 1$, and the lemma is Lemma 12.48.3. In general the parameters of level $j + 1$ are not canonical, and their degree in $e$ can be as large as $[\kappa_{j+1} : \kappa_j]$. For example, if $\kappa_j = K_0 = k(y)$, $m = 2$ and the residue of $e_{j,2}$ is $y^{1/p}$, then $S_j$ is empty and the new parameter is $e_{j,2}^p - y$. This is the reason for the exponent $a_j$. The later proofs use only three properties of $H_j$: it lies in $D_0$, it is a unit times a monomial, and $D_j \subseteq D_0[1/H_j]$. Where Sections 12.48 and 12.51 use $He_{l,i} \in D_0$, we use $H\gamma \in D_0$ for the generators $\gamma$ of $D_j$ over $D_0$.

**Corollary 12.55.7 (a reaching sequence monomializes).** In this setting, assume that the quadratic sequence of $R_0$ along $v_E$ reaches $\mathcal{O}_{v_E}$. Then for each finite set $\mathcal{C} \subseteq D_0 \setminus \{0\}$ there is a level $\ell$ such that, for each $\ell' \ge \ell$, each element of $\mathcal{C}$ and the element $H_{\ell'}$ are units of $R_{\ell'}$ times monomials, with exponents in $\mathbb{N}$, in $x_{\ell',1}, \dots, x_{\ell',m}$. So $D_0$ has property (★). The sequence reaches $\mathcal{O}_{v_E}$ if $m = 2$ (Volume 5, Theorem 1.2.6), and if $v_E$ is discrete (Lemma 14.40.1, part 3).

Status: proved here, given Lemma 12.55.6, Volume 5, Theorem 1.2.6, Lemma 14.40.1, part 3, and [Mat, Theorems 14.2, 14.3 and 20.3].

Lean: none.

*Proof.* The proof of Lemma 12.48.4 applies word for word, with Lemma 12.55.6, parts 2 and 3, in place of Lemma 12.48.3, parts 2 and 3. It takes $a = x_{0,1}$ and $y = a^M/g \in R_\ell$, and it uses that $R_\ell$ is a unique factorization domain whose parameters are pairwise non-associate prime elements. It uses no property of the residue field. For property (★), take $D = D_\ell$, $H = H_\ell$ and the parameters of level $\ell$, which lie in $D_\ell$ by Lemma 12.55.6, part 1. Volume 5, Theorem 1.2.6, holds for each regular local ring of dimension $2$ essentially of finite type over a field, and Lemma 12.55.6, part 1, shows that $(R_j)$ is the quadratic sequence of $R_0$. $\square$

**Theorem 12.55.8 (products and dense extensions with an algebraic residue field).** Let $K_0$ be a field.

1. Call $v$ a *product valuation over $E$ with an algebraic residue field* if Definition 12.48.1 holds over $K_0$ with condition 2 replaced by: $v_E$ is nontrivial and its residue field $\kappa_E$ is algebraic over $K_0$. For such $v$, Lemma 12.48.2, parts 1 and 2, holds, and part 3 holds with the residue field $\kappa_E$ in place of $k$. Theorem 12.48.6 holds with $C/\mathfrak{c} = D_0/\mathfrak{d}_0$ in part 1, and Theorem 12.49.5 holds, also when $n = m$.
2. In the setting of Theorem 12.51.3 over $K_0$, replace the condition that $v_E$ has residue field $k$ by the condition that its residue field $\kappa_E$ is algebraic over $K_0$. Then $vF = vE$, the residue field of $v$ is $\kappa_E$, $\tilde C/\tilde{\mathfrak{c}} = D_0/\mathfrak{d}_0$, and parts 2 and 3 of Theorem 12.51.3 hold.

In both parts the quadratic sequence and (★) are as in Lemma 12.55.6 and Corollary 12.55.7.

Status: proved here, given Lemmas 12.55.6 and 12.55.7 and the results cited for Theorems 12.48.6, 12.49.5 and 12.51.3.

Lean: none.

*Proof.* We list the places where the proofs of Theorems 12.48.6, 12.49.5 and 12.51.3 use that the residue field is $k$, and we check each over $K_0$.

(a) Part 1 of Theorem 12.48.6 and part 1 of Theorem 12.51.3 identify $C/\mathfrak{c}$ and $\tilde C/\tilde{\mathfrak{c}}$ with $D_0/\mathfrak{d}_0$. This holds as written. The ring $D_0/\mathfrak{d}_0$ lies in $\kappa_E$. Lemma 12.48.2, parts 1 and 2, compare values only. For part 3, let $f/g$ have value $0$ with $f, g \in E[y]$. By part 1 the dominant indices $I_0(f)$ and $I_0(g)$ agree, so $f/g$ is $c_{I_0}/c'_{I_0}$ times an element of residue $1$, and its residue lies in $\kappa_E$. In part 2, Lemma 12.51.1, part 2, gives $vF = vE$ and the residue field $\kappa_E$.

(b) The dimension counts by (D1) in Step 2 of Theorem 12.48.6, Step 2 of Theorem 12.49.5 and Step 4 of Theorem 12.51.3. There the local ring $B_{\mathfrak{b}}$ is the localization of a polynomial ring $R_\ell[y]$, $D_{\mathfrak{d}}[y]$ or $R_n[w]$ at the ideal generated by the parameters and the new variables. Over $K_0$ this ideal is still maximal, because the quotient is the residue field of $R_\ell$, of $D_{\mathfrak{d}}$ or of $R_n$. That residue field lies in $\kappa_E$, so it is algebraic over $K_0$, and (D1) gives the same dimension as before.

(c) The applications of Proposition 14.41.4 in Step 5 of Theorem 12.48.6, Step 3 of Theorem 12.49.5 and Step 7 of Theorem 12.51.3. That proposition needs only a residue field algebraic over the ground field, and by (a) the residue field of $v$ is $\kappa_E$.

(d) The uses of Lemmas 12.48.3 and 12.48.4, through (★). Lemma 12.55.6 and Corollary 12.55.7 replace them, with $H\gamma \in D_0$ for the generators $\gamma$ of $D_n$ over $D_0$ in place of $He_{l,i} \in D_0$. Step 1 of Theorem 12.49.5 writes $t_i = g_i/H^{e_i}$, and this uses only $D \subseteq D_0[1/H]$.

No other step uses the residue field. In particular Step 3 of Theorem 12.51.3, the argument with exponents in $\mathbb{N}$, works in each unique factorization domain $R_n$. Lemma 12.51.1 is valuation theory, Lemma 12.49.2 and Theorem 14.39.6 are stated over any field, and fact (A) needs only rank one. $\square$

**Corollary 12.55.9 (three sufficient conditions for $d_1 = 1$).** Assume (C), $r \ge 2$ and $d_1 = 1$, and let $y$ and $B_{0,y}$ be as in the Conventions. Each of the following conditions implies $\mathrm{PLU}(B_{0,y})$ over $k(y)$, and so $\mathrm{PLU}(A, v_1)$, $\mathrm{PLU}(A, v)$ and the pointwise step at $v$.

1. Some affine model $D$ of $v_1$ over $k(y)$ whose local ring at the center is regular has property (★), for example because its quadratic sequence along $v_1$ reaches $\mathcal{O}_{v_1}$.
2. There are a subfield $E \subseteq K$ that contains $k(y)$ and has transcendence degree $2$ over $k(y)$, and an element $y_3 \in K$ with $K = E(y_3)$, $v_1(y_3) > 0$ and $v_1(y_3) \notin \mathbb{Q}v_1(E^\times)$. If $v_1(y_3) < 0$, replace $y_3$ by $1/y_3$.
3. There are a subfield $E \subseteq K$ that contains $k(y)$ and has transcendence degree $2$ over $k(y)$, an element $z \in K$ with $K = E(z)$, $v_1(z) > 0$ and $z$ dense over $E$ for $v_1$, and a finitely generated $k(y)$-algebra $D \subseteq \mathcal{O}_{v_1} \cap E$ with $B_0 \subseteq D[z]$.

Status: proved here, given Theorem 12.55.8, Corollary 12.55.7, Proposition 12.55.4, part 3, Volume 5, Proposition 3.1.2, and Proposition 12.53.9, part 3.

Lean: none.

*Proof.* In each case we prove $\mathrm{PLU}(B_{0,y})$, and Proposition 12.55.4, part 3, with $B' = B_{0,y}$, gives the rest. By Proposition 12.53.9, part 3, $v_1$ is a valuation of rank one of $K/k(y)$ with residue field $\kappa_1$ algebraic over $k(y)$.

1. Apply Theorem 12.55.8, part 1, over $K_0 = k(y)$ with $E = K$ and $n = m = 3$, so with no product coordinates. Theorem 12.49.5 then gives $\mathrm{PLU}(C)$ at every affine model $C$ of $v_1$ over $k(y)$, in particular at $B_{0,y}$. A reaching quadratic sequence gives (★) by Corollary 12.55.7.

2. The restriction $v_E$ of $v_1$ to $E$ has rank at most one, and its residue field lies in $\kappa_1$, so it is algebraic over $k(y)$. It is nontrivial: the trivial valuation of $E$ has residue field $E$, which has transcendence degree $2$ over $k(y)$. So $v_1$ is a product valuation over $E$ with an algebraic residue field, with the product coordinate $y_3$. By Volume 5, Proposition 3.1.2, $v_E$ has local uniformization over $k(y)$, so it has an affine model $D_0$ over $k(y)$ with a regular local ring at its center, and the quadratic sequence of that ring reaches $\mathcal{O}_{v_E}$ by Corollary 12.55.7 with $m = 2$. Theorem 12.55.8, part 1, with Theorem 12.49.5, gives $\mathrm{PLU}(C)$ at every affine model of $v_1$ over $k(y)$.

3. As in item 2, $v_E$ is nontrivial of rank one with a residue field algebraic over $k(y)$. The element $z$ is transcendental over $E$, because $K$ has transcendence degree $3$ over $k(y)$. By Volume 5, Proposition 3.1.2, there is an affine model $D'$ of $v_E$ over $k(y)$ with a regular local ring at its center that contains the generators of $D$. Put $D_0 = D'[D]$. By the intermediate ring lemma, its local ring at the center is that of $D'$, and by Corollary 12.55.7 with $m = 2$ its quadratic sequence reaches $\mathcal{O}_{v_E}$. Since $k(y) \subseteq D_0$, we get $B_{0,y} = S^{-1}(B_0[y]) \subseteq D_0[z]$. Theorem 12.55.8, part 2, with $r = 1$ and $\tilde C = D_0[z]$, gives $\mathrm{PLU}(B_{0,y})$. $\square$

Condition 1 is a different condition from that of Corollary 12.53.7. There the quadratic sequence of $A$ along $v_1$ lives in dimension $4$, with the residue field $\kappa(s)$ at the start. Here the model $D$ has dimension $3$ over $k(y)$, and it can lie far above $B_{0,y}$. Condition 1 for a regular model of dimension $3$ with a residue field algebraic over the ground field is the open part of Problem 12.48.11, item 4, and Problem 12.49.9, item 2. In condition 2, $\operatorname{rr}(v_1) = \operatorname{rr}(v_E) + 1$, so in the class of Problem 12.53.15 this condition needs $\operatorname{rr}(v_E) = 1$ and $\operatorname{rr}(v_1) = 2$.

### A dense key polynomial

**Lemma 12.55.10 (discrete subfields need a small residue field).** Let $K_0$ be a field, let $E_2$ be a field that contains $K_0$, and let $v_2$ be a discrete valuation of $E_2$ of rank one, trivial on $K_0$, with residue field $\kappa_2$. Let $\tau \in E_2$ have the least positive value.

1. If $\kappa_2 = K_0$, each element of $E_2$ is dense over $K_0(\tau)$.
2. If $\kappa_2 \ne K_0$, let $a \in E_2$ have value $0$ and a residue $\bar a \notin K_0$. Then $a$ is not dense over $K_0(\tau)$. So Lemma 12.51.2 does not apply.
3. In the setting of the Conventions, assume (C), $r \ge 2$ and $d_1 = 1$, and let $x_a, x_b, x_c \in K$ with $K = k(y)(x_a, x_b, x_c)$, $v_1(x_a), v_1(x_b) > 0$, $v_1(x_c) \ge 0$, and $B_{0,y} \subseteq k(y)[x_a, x_b, x_c]$. Assume that the restriction of $v_1$ to $E_2 = k(y)(x_a, x_b)$ is discrete with residue field $k(y)$. Then condition 3 of Corollary 12.55.9 holds, and so $\mathrm{PLU}(A, v)$ and the pointwise step at $v$ hold.

Status: proved here, given Lemma 12.51.2, Lemma 12.48.3, Lemma 14.40.1, part 3, and Corollary 12.55.9.

Lean: none.

*Proof.* 1. This is Lemma 12.51.2 with $k = K_0$.

2. For $\sum_ic_i\tau^i \in K_0[\tau]$ with not all $c_i$ zero, the nonzero terms have the distinct values $iv_2(\tau)$, so the value of the sum is $i_0v_2(\tau)$ with $i_0$ the least index with $c_{i_0} \ne 0$. So a quotient of value $0$ in $K_0(\tau)$ has the residue $c_{i_0}/c'_{i_0} \in K_0$, and the residue field of $K_0(\tau)$ is $K_0$. If $v_2(a - e) > 0$ for some $e \in K_0(\tau)$, then $v_2(e) = 0$ and $\bar a = \bar e \in K_0$, which is false.

3. The ring $k(y)[x_a, x_b]$ is an affine model of the restriction $v_2$ with center $(x_a, x_b)$, and its local ring there is regular of dimension $2$. The residue field is $k(y)$, so Lemma 12.48.3 applies over $k(y)$ as stated, and by Lemma 14.40.1, part 3, the quadratic sequence reaches $\mathcal{O}_{v_2}$. The proof of Corollary 12.51.8, with $E_3$ replaced by $E_2$ and the fourth coordinate by $x_c$, gives a natural parameter $s$ of least positive value and another natural parameter $z$ with $k(y)[x_a, x_b] \subseteq k(y)[s, z]$. Put $E = k(y)(s, x_c)$ and $D = k(y)[s, x_c]$. Then $D \subseteq \mathcal{O}_{v_1}$, $K = E(z)$, $v_1(z) > 0$, $z$ is dense over $k(y)(s) \subseteq E$ by part 1, and $B_{0,y} \subseteq D[z]$. So condition 3 of Corollary 12.55.9 holds, with $B_{0,y}$ in place of $B_0$, which is all that its proof uses. $\square$

When $\kappa_2 \ne K_0$, part 2 blocks the method of Corollary 12.51.8. It says nothing about the result. Theorem 12.55.11 replaces the method when the extra residue comes from one polynomial.

**Theorem 12.55.11 (a dense key polynomial).** Let $K_0$, $E$, $v_E$ and $D_0$ be as in the setting before Lemma 12.55.6, and assume that the quadratic sequence of $R_0$ along $v_E$ reaches $\mathcal{O}_{v_E}$. Let $F = E(w)$ with $w$ transcendental over $E$, let $v$ be a valuation of $F$ of rank one that extends $v_E$, with $v(w) \ge 0$, and let $f \in D_0[W]$ be monic of degree $d \ge 1$. Assume:

- (i) $v(f(w)) > 0$;
- (ii) the residue $\bar w$ has degree exactly $d$ over $\kappa_E$;
- (iii) $f(w)$ is dense over $E$.

Put $\tilde C = D_0[w]$. Then:

1. $vF = vE$, the residue field of $v$ is $\kappa_E(\bar w)$, and $\tilde C$ is an affine model of $v$ over $K_0$.
2. $\mathrm{PLU}(C)$ holds for each affine model $C$ of $v$ with $C \subseteq \tilde C$.
3. $\mathrm{PMon}(C)$ holds for each affine model $C$ of $v$ with $C \subseteq \tilde C$.

For $d = 1$ we have $f = W + c_0$, $\tilde C = D_0[f(w)]$, and the theorem is Theorem 12.55.8, part 2, with $r = 1$ and $z = f(w)$.

Status: proved here, given Lemmas 12.55.6 and 12.55.7, Lemma 12.51.1, Volume 3, Theorem 3.1.2, Proposition 14.41.4, Theorem 14.39.6, part 1, fact (A), Lemma 14.13.5, (D1) and [Mat, Theorems 14.2, 14.3 and 20.3].

Lean: none.

*Proof.* We first prove a fact.

(a) For $c_0, \dots, c_{d-1} \in E$, not all zero, $v(\sum_ic_iw^i) = \min_iv(c_i)$. Indeed, let $c_{i_0}$ have the least value. The residue of $\sum_i(c_i/c_{i_0})w^i$ is $\sum_i\overline{(c_i/c_{i_0})}\,\bar w^i$, a combination of $1, \bar w, \dots, \bar w^{d-1}$ with coefficients in $\kappa_E$, not all zero. It is not zero, because these powers are linearly independent over $\kappa_E$ by (ii).

1. Put $E' = E(f(w))$. The element $f(w)$ is transcendental over $E$, and it is dense over $E$ by (iii). By Lemma 12.51.1, part 2, $vE' = vE$ and the residue field of $E'$ is $\kappa_E$. The element $w$ is a root of $f(W) - f(w) \in E'[W]$, of degree $d$, so $[F : E'] \le d$. The residue field of $F$ contains $\kappa_E(\bar w)$, of degree $d$ over $\kappa_E$ by (ii). By the fundamental inequality (Volume 3, Theorem 3.1.2), the ramification index times the residue degree of $F/E'$ is at most $[F : E'] \le d$. So the ramification index is $1$ and the residue degree is $d$. Hence $vF = vE$ and the residue field of $v$ is $\kappa_E(\bar w)$, which is algebraic over $K_0$. The ring $\tilde C$ is a finitely generated $K_0$-algebra with fraction field $F$, and it lies in $\mathcal{O}_v$ because $v(w) \ge 0$.

2. Let $C \subseteq \tilde C$ be an affine model of $v$ with center $\mathfrak{c}$, and let $Z \subseteq \mathcal{O}_v$ be finite.

*Step 0 (bookkeeping).* As in Step 0 of the proof of Theorem 12.51.3, let $\beta_1, \dots, \beta_s$ be generators of the $K_0$-algebra $D_0$ together with $w$, so $\tilde C = C[\beta]$, choose $h_0 \in C \setminus \{0\}$ with $h_0\beta_l \in C$ for each $l$, nonzero generators $c_1, \dots, c_q$ of $\mathfrak{c}$, and $f_\zeta, g_\zeta \in C \setminus \{0\}$ with $\zeta = f_\zeta/g_\zeta$ for $\zeta \in Z$. Let $\Phi \subseteq \tilde C \setminus \{0\}$ be the finite set of the elements $f_\zeta$, $g_\zeta$, $h_0$ and $c_1, \dots, c_q$.

*Step 1 (approximation).* Put $x = x_{0,1}$. Choose an integer $M \ge 1$ with $Mv(x) > v(h)$ for each $h \in \Phi$ and $Mv(x) > v(f(w))$. By (iii) there is $\eta \in E$ with $v(f(w) - \eta) > Mv(x)$. Then $v(\eta) = v(f(w)) > 0$. Write $\eta = a/b$ with $a, b \in D_0 \setminus \{0\}$, and put
$$w' = \frac{f(w) - \eta}{x^M},\qquad v(w') > 0.$$

*Step 2 (expansion).* Let $h \in \Phi$. Since $f$ is monic, repeated division with remainder in $D_0[W]$ gives $h = \sum_ja_{h,j}(w)f(w)^j$ with $a_{h,j} \in D_0[W]$ of degree less than $d$. Substitute $f(w) = \eta + x^Mw'$. This gives
$$h = h^\eta + x^MG_h,\qquad h^\eta = \sum_ja_{h,j}(w)\eta^j = \sum_{i < d}h_iw^i,$$
with $h_i \in D_0[\eta]$ and $G_h \in D_0[\eta][w, w'] \subseteq \mathcal{O}_v$. So $v(h - h^\eta) \ge Mv(x) > v(h)$, hence $v(h^\eta) = v(h)$ and $h^\eta \ne 0$. By (a) there is an index $i_0 = i_0(h)$ with $v(h) = v(h_{i_0})$. Put
$$U_h = \sum_{i < d}\frac{h_i}{h_{i_0}}w^i,\qquad u_h = \frac{x^M}{h_{i_0}}\cdot\frac{G_h}{U_h}.$$
Then $v(U_h) = 0$ by (a), $h = h_{i_0}U_h(1 + u_h)$, and $v(u_h) \ge Mv(x) - v(h) > 0$.

*Step 3 (the level).* For $h \in \Phi$ choose $e_h \ge 0$ with $b^{e_h}h_{i_0(h)} \in D_0$. Apply Corollary 12.55.7 to the finite set of the elements $a$, $b$, $x$ and $b^{e_h}h_{i_0(h)}$ with $h \in \Phi$. It gives a level $\ell$ such that, for each $n \ge \ell$, these elements are units of $R_n$ times monomials, with exponents in $\mathbb{N}$, in $t = (x_{n,1}, \dots, x_{n,m})$. The element $H_n$ is a unit of $R_n$ times such a monomial by Lemma 12.55.6, part 3, so it need not be among these elements. The following elements of $E$ have values at least $0$: $\eta$; for $h \in \Phi$, the elements $h_{i_0(h)}$, $h_i/h_{i_0(h)}$ and $x^M/h_{i_0(h)}$; for $\zeta \in Z$, the element $(f_\zeta)_{i_0(f_\zeta)}/(g_\zeta)_{i_0(g_\zeta)}$, whose value is $v(\zeta)$. Here $(f_\zeta)_{i}$ is the coefficient $h_i$ for $h = f_\zeta$. The sequence reaches $\mathcal{O}_{v_E}$, so we can choose $n \ge \ell$ such that all these elements lie in $R_n$. Put $H = H_n$. As in Step 3 of the proof of Theorem 12.51.3, $R_n$ is a unique factorization domain whose parameters are pairwise non-associate prime elements, so $\eta = a/b$ and each $h_{i_0(h)} = b^{e_h}h_{i_0(h)}/b^{e_h}$, which lie in $R_n$, are units of $R_n$ times $t^\gamma$ with $\gamma \in \mathbb{N}^m$. Since $v(\eta) > 0$, $\eta$ lies in the maximal ideal $(t)$ of $R_n$.

*Step 4 (the model $B$).* Put $h = Hbx^M \in D_0$ and
$$B = D_n[\eta][w, w'].$$
Since $f(w) = \eta + x^Mw'$, we have $\tilde C \subseteq B$, and $B = \tilde C[\gamma_1, \dots, \gamma_{q'}]$, where the $\gamma_j$ are the elements $e_{l,i}$ with $l < n$, the element $\eta$ and the element $w'$. We have
$$he_{l,i} = (He_{l,i})\,bx^M \in D_0,\qquad h\eta = Hax^M \in D_0,\qquad hw' = H(bf(w) - a) \in \tilde C,$$
using $He_{l,i} \in D_0$ from Lemma 12.55.6, part 3. As in Step 4 of the proof of Theorem 12.51.3, there is $d' \ge 0$ with $h_0^{d'}h \in C$ and $h_0^{d'}h\gamma_j \in C$ for each $j$. Put $h' = h_0^{d'+1}h$. Then $B = C[I/h']$ with $I = (h', h'\beta_l, h'\gamma_j)$, in the form of Lemma 14.13.5, part 5. The ring $B$ is a finitely generated $K_0$-algebra with fraction field $F$, and $B \subseteq \mathcal{O}_v$ because $D_n \subseteq R_n \subseteq \mathcal{O}_{v_E}$, $\eta \in R_n$, $v(w) \ge 0$ and $v(w') > 0$. So $B$ is an affine model of $v$.

Put $T = R_n[w, w']$, and let $P_T$ be the center of $v$ on $T$. Then $B \subseteq T \subseteq B_{\mathfrak{b}}$, so $B_{\mathfrak{b}} = T_{P_T}$ by the intermediate ring lemma. The elements $t_1, \dots, t_m$ and $w'$ have positive values, so $(t, w')T \subseteq P_T$. Since $\eta \in (t)$ and $x \in (t)$, we get $f(w) = \eta + x^Mw' \in (t, w')T$. So $T/(t, w')T$ is a quotient of $\kappa_n[W]/(\bar f_n)$, where $\bar f_n$ is the image of $f$ in $\kappa_n[W]$, and this quotient is not zero because $(t, w')T \subseteq P_T$. The field $\kappa_n$ lies in $\kappa_E$, and the image $\bar f$ of $f$ in $\kappa_E[W]$ is monic of degree $d$ with $\bar f(\bar w) = 0$ by (i). By (ii), $\bar f$ is the minimal polynomial of $\bar w$ over $\kappa_E$. A factorization of $\bar f_n$ over $\kappa_n$ is a factorization of $\bar f$ over $\kappa_E$, so $\bar f_n$ is irreducible, and $\kappa_n[W]/(\bar f_n)$ is a field. So $(t, w')T$ is a maximal ideal, and $P_T = (t, w')T$.

The elements $w$ and $w'$ are not algebraically independent over $D_n[\eta]$, so $B$ is not a polynomial ring, and the count uses only (D1). The ring $B_{\mathfrak{b}}$ is essentially of finite type over $K_0$, its fraction field $F$ has transcendence degree $m + 1$, and its residue field $\kappa_n(\bar w)$ is algebraic over $K_0$. So $\dim B_{\mathfrak{b}} = m + 1$. Its maximal ideal is generated by the $m + 1$ elements $t_1, \dots, t_m, w'$. So $B_{\mathfrak{b}}$ is regular, and $X = (t_1, \dots, t_m, w')$ is a regular system of parameters of $B_{\mathfrak{b}}$ that lies in $B$.

*Step 5 ($Z$ lies in $B_{\mathfrak{b}}$).* Let $h \in \Phi$. The element $U_h$ lies in $R_n[w] \subseteq B_{\mathfrak{b}}$ and has value $0$, and $v$ dominates $B_{\mathfrak{b}}$, so $U_h$ is a unit of $B_{\mathfrak{b}}$. Then $u_h = (x^M/h_{i_0})G_hU_h^{-1}$ lies in $B_{\mathfrak{b}}$ and has positive value, so $1 + u_h$ is a unit of $B_{\mathfrak{b}}$. For $\zeta \in Z$,
$$\zeta = \frac{(f_\zeta)_{i_0(f_\zeta)}}{(g_\zeta)_{i_0(g_\zeta)}}\cdot\frac{U_{f_\zeta}}{U_{g_\zeta}}\cdot\frac{1 + u_{f_\zeta}}{1 + u_{g_\zeta}} \in B_{\mathfrak{b}},$$
because the first factor lies in $R_n$.

*Step 6 (monomial form).* Each $h \in \Phi$ is $h_{i_0}U_h(1 + u_h)$, a unit of $B_{\mathfrak{b}}$ times $t^{\gamma_h}$ with $\gamma_h \in \mathbb{N}^m$, by Steps 3 and 5. This applies to $h_0$ and to $c_1, \dots, c_q$. The element $h = Hbx^M$ is a unit of $R_n$ times a monomial in $t$ by Step 3. So $h' = h_0^{d'+1}h$ is a unit of $B_{\mathfrak{b}}$ times a monomial in $t$.

*Steps 7 and 8.* These are Steps 7 and 8 of the proof of Theorem 12.51.3, with $X = (t, w')$ in place of $(t, w)$ and $m + 1$ in place of $m + r$. Fact (A) gives $N$ with $v(g) \ge v(h')$ for each $g \in \mathfrak{c}^N$. Each $g/h'$ with $g$ a product of $N$ of the $c_i$ is a unit of $B_{\mathfrak{b}}$ times $X^a$ with $a \in \mathbb{Z}^{m+1}$. The valuation $v$ is nontrivial of rank one with the residue field $\kappa_E(\bar w)$, which is algebraic over $K_0$, so Proposition 14.41.4 applies and gives a punctual ideal $L$ of $B$ such that $R' = \mathcal{O}(B, L, v)$ is regular and contains these quotients. Then $B_{\mathfrak{b}} \subseteq R'$ and $Z \subseteq R'$. By Theorem 14.39.6, part 1, $R'$ is a punctual local ring of $C$. So $\mathrm{PLU}(C)$ holds.

3. Run part 2 with $Z = \emptyset$ and with the elements of a finite set $\mathcal{F} \subseteq C \setminus \{0\}$ added to $\Phi$, and add the monomials $t^{\gamma_f}$ with $f \in \mathcal{F}$ to the finite set of Step 7. Proposition 14.41.4, parts 2 and 3, turns each $t^{\gamma_f}$ into a unit of $R'$ times a monomial with exponents in $\mathbb{N}$ in part of a regular system of parameters of $R'$, and $f = h_{i_0}U_f(1 + u_f)$ is a unit times $t^{\gamma_f}$. So $\mathrm{PMon}(C)$ holds, as in part 3 of Theorem 12.51.3. $\square$

The element $w$ itself is never dense over $E$ when $d \ge 2$: if $v(w - e) > 0$ for some $e \in E$, then $\bar w = \bar e \in \kappa_E$. So Theorem 12.55.8, part 2, does not apply to $w$, and the theorem uses the polynomial $f(w)$ in its place. The proof needs reaching only in dimension $m$, as in Theorem 12.51.3.

**Example 12.55.12 (an inseparable residue extension over $k(y)$).** Let $k$ be a countable field of characteristic $p > 0$, for example $\mathbb{F}_p$, and put $K_0 = k(y)$ with $y$ transcendental over $k$.

1. Apply Example 12.38.29 over the field $K_0$ in place of $k$. This gives $E = K_0(t, z, \theta) = K_0(u_1, u_2)$, with $u_1 = 1/\theta$ and $u_2 = z$, and a valuation $v_E$ of $E$, trivial on $K_0$, with value group $\Gamma_p = \frac{1}{p^\infty}\mathbb{Z}$, residue field $K_0$, $v_E(u_1) = 1/p$ and $v_E(u_2) = p - 1/p$. The ring $D_0 = K_0[u_1, u_2]$ is an affine model of $v_E$ with center $(u_1, u_2)$, its local ring there is regular of dimension $2$, and its quadratic sequence reaches $\mathcal{O}_{v_E}$ by Corollary 12.55.7 with $m = 2$.
2. Let $\hat E$ be the completion of $(E, v_E)$. Choose $\xi \in \hat E$ with positive value that is transcendental over $E$. Such $\xi$ exists: $E$ is countable, so its algebraic closure in $\hat E$ is countable, while the series $\sum_{i \in I}u_1^i$, for the subsets $I \subseteq \mathbb{N} \setminus \{0\}$, are uncountably many distinct elements of positive value of $\hat E$.
3. Let $w$ be the root of $W^p = y + \xi$ in an algebraic closure of $\hat E$, and put $F = E(w)$, with the restriction $v_1$ of the unique extension of the valuation of $\hat E$. The element $w$ is transcendental over $E$, since $\xi$ is.
4. Put $f = W^p - y \in D_0[W]$. Then $f(w) = \xi$, so $v_1(f(w)) > 0$, and $f(w)$ is dense over $E$. The element $w^p$ has value $0$ and residue $y$, so $\bar w = y^{1/p}$, which has degree $p$ over $\kappa_E = k(y)$ because $y$ is not a $p$-th power in $k(y)$. So (i), (ii) and (iii) of Theorem 12.55.11 hold with $d = p$.
5. By Theorem 12.55.11, part 1, $v_1F = \Gamma_p$ and the residue field of $v_1$ is $\kappa_1 = k(y^{1/p})$, which is purely inseparable over $k(y)$. So $v_1$ is not discrete, it has rational rank $1$, and $\operatorname{trdeg}_k\kappa_1 = 1$.
6. Put $x_1 = u_1$, $x_2 = u_2$, $x_3 = u_1w$ and $x_4 = u_1y$. Then $F = k(x_1, x_2, x_3, x_4)$, the $x_i$ are algebraically independent over $k$, and $v_1(x_1), \dots, v_1(x_4)$ are $1/p$, $p - 1/p$, $1/p$ and $1/p$.
7. Let $v$ be the valuation of $F$ composed of $v_1$ and the $y^{1/p}$-adic valuation of $\kappa_1 = k(y^{1/p})$. Then $v$ has rank $2$, its coarsest nontrivial coarsening is $v_1$, it is centered at the origin of $\mathbb{A}^4_k = \operatorname{Spec} k[x_1, \dots, x_4]$, and it satisfies (C). Its residue field is $k$ and $\operatorname{rr}(v) = 2$, so it is not an Abhyankar valuation, and $d_1 = 1$.
8. With $B_0 = k[x_1, \dots, x_4]$ and this $y = x_4/x_1$, we have $B_{0,y} = k(y)[u_1, u_2, u_1w] \subseteq D_0[w]$. Theorem 12.55.11, part 2, gives $\mathrm{PLU}(B_{0,y})$ over $k(y)$, and Proposition 12.55.4, part 3, gives $\mathrm{PLU}(A, v_1)$, $\mathrm{PLU}(A, v)$ and the pointwise step at $v$.
9. The element $x_3$ has type $(\mathrm{V}_{\rm res})$ of Lemma 12.55.13 over $E$, with $\gamma = 1/p$.

Status: proved here, given Example 12.38.29 over $k(y)$, from [Kuh00, Example 27], Corollary 12.55.7, Theorem 12.55.11, Proposition 12.55.4, Lemmas 12.38.15 and 12.53.2, and Proposition 12.53.9, part 3. The existence of $\xi$ uses that $k$ is countable.

Lean: none.

*Proof.* 1. Example 12.38.29 is stated over each field of characteristic $p$, so it applies over $K_0$. It gives that $K_0(t, z)$ has value group $\Gamma_p$ and residue field $K_0$, and that $K_0(t, z, \theta)/K_0(t, z)$ is immediate. Since $\theta^p - \theta = 1/t$, we have $t \in K_0(\theta)$, so $E = K_0(\theta, z) = K_0(u_1, u_2)$. Claim 2 of that example gives the values of $u_1$ and $u_2$. The ideal $(u_1, u_2)$ of $D_0$ is maximal and lies in the center, so it is the center, and the local ring there is regular of dimension $2$.

2. The sums converge in $\hat E$, because $v_E(u_1^i) = i/p$ tends to infinity. Two distinct subsets $I$ and $I'$ give elements whose difference has the value $i/p$, where $i$ is the least element of the symmetric difference of $I$ and $I'$. So these elements are distinct.

3 and 4. The field $\hat E$ is complete of rank one, so its valuation has a unique extension to an algebraic closure. The valuation of $F$ is the restriction of that extension, and $\xi$ is a limit of elements of $E$ in $\hat E$. So $f(w) = \xi$ is dense over $E$. Also $v_1(w^p) = v_1(y + \xi) = 0$, and the residue of $w^p$ is that of $y$.

5. This is Theorem 12.55.11, part 1.

6. The field $k(x_1, \dots, x_4)$ contains $u_1$, $u_2$, $w = x_3/x_1$ and $y = x_4/x_1$, so it contains $K_0$, $E$ and $F$. Since $\operatorname{trdeg}_kF = 1 + 2 + 1 = 4$, the four generators are algebraically independent. The values follow from $v_1(w) = v_1(y) = 0$.

7. The composite has rank $2$, with value group $\Gamma_p \times \mathbb{Z}$ ordered lexicographically, and its coarsening $v_1$ is the coarsest nontrivial one. Each $x_i$ has positive value under $v_1$, so $v_1$ and $v$ are centered at the origin, and (C) holds by Lemma 12.38.15. The residue field of the $y^{1/p}$-adic valuation of $k(y^{1/p})$ is $k$, and $\operatorname{rr}(v) = \operatorname{rr}(v_1) + 1 = 2$ by Lemma 12.53.2, part 3. So $\operatorname{rr}(v) + \operatorname{trdeg}_k\kappa_v = 2 < 4$.

8. The element $y = x_4/x_1$ lies in $\mathcal{O}_{v_1}$, and its residue is transcendental over $k$, so it is a choice as in the Conventions. Then $B_{0,y} = k(y)[x_1, x_2, x_3, x_4] = k(y)[u_1, u_2, u_1w]$, since $x_4 = yu_1$. This ring lies in $k(y)[u_1, u_2, w] = D_0[w]$.

9. We have $v_1(x_3) = 1/p \in v_1(E^\times)$. If $v_1(x_3 - e) > 1/p$ for some $e \in E$, then $v_1(e) = 1/p$ and $v_1(w - e/u_1) > 0$, so $\bar w$ is the residue of $e/u_1$, which lies in $\kappa_E = k(y)$. This is false. So $\gamma = v_1(x_3 - 0) = 1/p$ is the largest element of $S(x_3)$, and the residue of $x_3/u_1$ is $y^{1/p} \notin \kappa_E$. $\square$

The valuation $v$ is a member of the class of Problem 12.53.15 that no result before this section is known to cover. Theorem 12.51.3 does not apply to $v_1$ over $E$, because the residue field of $v_1$ is larger than that of $v_E$. For some choices of $\xi$ there is another description. If $\xi$ lies in the completion of $k(u_1, u_2)$, put $E' = k(u_1, u_2, \xi)$. Its residue field is $k$, and $F = E'(w)$ because $y = w^p - \xi$. The residue $\bar w = y^{1/p}$ is transcendental over $k$, so $v_1$ is the Gauss extension of $v_1|_{E'}$ in $w$, as in Proposition 12.53.10. That proposition asks for $\mathrm{PLU}$ at every affine model of $v_1|_{E'}$, a valuation of transcendence degree $3$ in the setting of Theorem 12.51.3, and we do not know whether this holds. The example does not depend on this.

**Lemma 12.55.13 (the types of an element over a subfield).** Let $v$ be a valuation of rank one of a field $F$ that contains $K_0$, trivial on $K_0$, with a residue field algebraic over $K_0$. Let $E \subseteq F$ be a subfield that contains $K_0$, with $v|_E$ nontrivial, and let $z \in F \setminus E$. Put $S(z) = \{v(z - e) : e \in E\} \subseteq \mathbb{R}$. Then exactly one of these holds.

- (D) $S(z)$ is not bounded above. Then $z$ is dense over $E$.
- (V) $S(z)$ has a largest element $\gamma = v(z - e_0)$. Then exactly one of these holds.
  - $(\mathrm{V}_{\rm tr})$ $\gamma \notin \mathbb{Q}vE$. This needs $\operatorname{rr}(vF) > \operatorname{rr}(vE)$. If $F = E(z)$, then $v$ is a product valuation over $E$ with an algebraic residue field (Theorem 12.55.8, part 1), with the product coordinate $z - e_0$ or its inverse.
  - $(\mathrm{V}_{\rm val})$ $\gamma \in \mathbb{Q}vE \setminus vE$.
  - $(\mathrm{V}_{\rm res})$ $\gamma \in vE$. Then for each $e_1 \in E$ with $v(e_1) = \gamma$, the residue $c$ of $(z - e_0)/e_1$ does not lie in the residue field $\kappa_E$ of $v|_E$. It is algebraic over $\kappa_E$ and can be inseparable over $\kappa_E$, and whether $c$ lies in $\kappa_E$ does not depend on $e_1$.
- (I) $S(z)$ is bounded above and has no largest element. Then the conclusions of Lemma 12.51.14 in case (I) hold: $z$ is a pseudo limit of a pseudo Cauchy sequence in $E$ in the sense of [Kap42] that has no pseudo limit in $E$.

Status: proved here.

Lean: none.

*Proof.* The cases (D), (V) and (I) are exclusive and exhaustive, and the three subcases of (V) are exclusive and exhaustive. Case (I) is as in the proof of Lemma 12.51.14, which does not use the residue field.

$(\mathrm{V}_{\rm res})$. Let $e_1 \in E$ with $v(e_1) = \gamma$, and let $c$ be the residue of $(z - e_0)/e_1$, which has value $0$. If $c \in \kappa_E$, lift it to $\tilde c \in E$. Then $v(z - e_0 - \tilde ce_1) > \gamma$, against the maximality of $\gamma$. Another choice $e'_1$ multiplies $c$ by the residue of $e_1/e'_1$, an element of $\kappa_E^\times$. The residue field of $v$ is algebraic over $K_0$, so $c$ is algebraic over $\kappa_E$.

$(\mathrm{V}_{\rm tr})$. Here $\gamma \in vF \setminus \mathbb{Q}vE$, so $\operatorname{rr}(vF) > \operatorname{rr}(vE)$. Let $F = E(z)$ and put $y = z - e_0$, or $y = 1/(z - e_0)$ if $\gamma < 0$. For $c_i \in E$ the values $v(c_iy^i) = v(c_i) \pm i\gamma$ are pairwise distinct for distinct $i$, so $v(\sum_ic_iy^i) = \min_iv(c_iy^i)$. So $y$ is transcendental over $E$, condition 3 of Definition 12.48.1 holds, and $v|_E$ is nontrivial with a residue field algebraic over $K_0$. $\square$

If the residue field of $v$ is $K_0$, then $c \in K_0 \subseteq \kappa_E$, so type $(\mathrm{V}_{\rm res})$ does not occur. If also $\operatorname{rr}(vF) = 1$, then type $(\mathrm{V}_{\rm tr})$ does not occur, and the lemma is Lemma 12.51.14 with $k = K_0$. In Theorem 12.55.11 with $d \ge 2$, the element $w$ has type $(\mathrm{V}_{\rm res})$ over $E$ with $e_0 = 0$ and $\gamma = 0$: if $v(w) > 0$ then $\bar w = 0$, so $v(w) = 0$, and $v(w - e) \le 0$ for each $e \in E$ by the remark after that theorem. So Theorem 12.55.11 covers the elements of type $(\mathrm{V}_{\rm res})$ for which one monic polynomial of degree $[\kappa_E(\bar w) : \kappa_E]$ in them is dense over $E$.

### What stays open

**Conjecture 12.55.14 (a dense key polynomial with ramification).** Let $K_0$, $E$, $v_E$ and $D_0$ be as in Theorem 12.55.11, with a reaching quadratic sequence. Let $F = E(z)$ with $z$ transcendental over $E$, and let $v$ be a valuation of $F$ of rank one that extends $v_E$, with $v(z) > 0$. Assume:

- (i) $z$ has type $(\mathrm{V}_{\rm val})$ over $E$ in the sense of Lemma 12.55.13, with $\gamma = v(z - e_0)$, and $e \ge 2$ is the order of $\gamma$ modulo $vE$;
- (ii) $c \in E$ has $v(c) = e\gamma$, and the residue $\rho$ of $(z - e_0)^e/c$ has degree $d_0$ over $\kappa_E$;
- (iii) $f \in D_0[Z]$ is monic of degree $ed_0$, $v(f(z)) > 0$, and $f(z)$ is dense over $E$.

Then $\mathrm{PLU}(C)$ holds for each affine model $C$ of $v$ with $C \subseteq D_0[z]$.

Status: open.

Lean: none.

Part of the expected structure is proved. By the argument of Theorem 12.55.11, part 1, $E' = E(f(z))$ is immediate over $E$, $[F : E'] \le ed_0$, the ramification index of $F/E'$ is at least $e$ because $\gamma$ has order $e$ modulo $vE'$, and its residue degree is at least $d_0$ because of $\rho$. So $vF = vE + \mathbb{Z}\gamma$ and the residue field of $v$ is $\kappa_E(\rho)$. The point to prove is Step 4. With $w' = (f(z) - \eta)/x^M$, the center of $R_n[z, w']$ contains $t_1, \dots, t_m$, $z - e_0$ and $w'$, which is $m + 2$ generators in dimension $m + 1$. So the local ring at the center is not regular in these parameters, and a toric chart as in Proposition 14.41.4, in the parameters $t$ and $z - e_0$ whose values span a space of dimension $\dim_{\mathbb{Q}}\mathbb{Q}vE$, is needed first. In that chart $(z - e_0)^e/c$ becomes a unit with the residue $\rho$, and the remaining case is that of Theorem 12.55.11. What has to be checked is that the toric chart and the approximation $\eta$ can be chosen compatibly.

**Problem 12.55.15 (the class $\mathcal{V}_K$).** Let $k$ be a field of characteristic $p > 0$. Assume (C), $r \ge 2$, $d_1 = 1$ and that $v_1$ is not discrete, as in Problem 12.53.15. Let $\mathcal{V}_K$ be the class of these $v$ such that, for each $y$ as in the Conventions, none of these holds: condition 1, 2 or 3 of Corollary 12.55.9, and the hypotheses of Theorem 12.55.11 over $k(y)$ for some $E$, $w$ with $K = E(w)$ and $D_0$ with $B_{0,y} \subseteq D_0[w]$.

1. Prove property (★) for some regular affine model of a valuation of rank one of a function field of transcendence degree $3$ over a field $K_0$, with residue field algebraic over $K_0$. This is Problem 12.48.11, item 4, and Problem 12.49.9, item 2, with the residue field $k$ replaced by a residue field algebraic over the ground field. By Corollary 12.55.9, item 1, a positive answer over $K_0 = k(y)$ gives the pointwise step at each $v$ of $\mathcal{V}_K$.
2. Prove $\mathrm{PLU}(D)$ over $k(y)$ at one affine model $D \supseteq B_{0,y}$ of $v_1$ with a regular local ring at the center. By Lemma 12.55.1 and Proposition 12.55.4, this is equivalent to the pointwise step through $B_{0,y}$.
3. Prove Conjecture 12.55.14.
4. Answer Problem 12.53.15, item 2. A positive answer makes Proposition 12.55.4, part 3, an equivalence.

Status: open.

Lean: none.

The class $\mathcal{V}$ of Problem 12.51.15 and the class $\mathcal{V}_K$ differ in these ways. The ground field of $\mathcal{V}_K$ is $k(y)$, which is never perfect, and its transcendence degree is $3$ in place of $4$. Its residue fields are algebraic over the ground field and can be infinite and inseparable over it, while $\mathcal{V}$ has residue field $k$. The field $K$ need not be generated over a subfield of transcendence degree $2$ by one element, and we do not know whether such a subfield exists for every choice of $y$; the proofs of Corollary 12.55.9, items 2 and 3, and of Theorem 12.55.11 need one. The types of Lemma 12.55.13 include $(\mathrm{V}_{\rm tr})$ and $(\mathrm{V}_{\rm res})$, which do not occur for $\mathcal{V}$. Neither class contains the other: $\mathcal{V}$ lives in dimension $4$ with residue field $k$, and the members of $\mathcal{V}_K$ come from valuations of rank $2$ of a 4-fold, read over $k(y)$. In one respect $\mathcal{V}_K$ is easier. Local uniformization of $v_1$ over $k(y)$ is known (Corollary 13.5.7, through [CP19]), so $(\mathrm{Pt})$ over $k(y)$ is $\mathrm{PLU}$ at the uniformizing models (Theorem 14.39.6, part 4). The difficulty of type (I) is the same in both classes: it contains the defect phenomena of [CM17]. Item 1 of Problem 12.51.15, on chains of value-algebraic steps, has the analogue for $\mathcal{V}_K$ of chains of steps of the types $(\mathrm{V}_{\rm val})$ and $(\mathrm{V}_{\rm res})$. Theorem 12.55.11 settles the chains of length one of type $(\mathrm{V}_{\rm res})$ that end in a dense element, and Conjecture 12.55.14 is the first step beyond.

### Exercises

1. In Example 12.55.12, check that $v_1(x_3) = v_1(x_4) = 1/p$ and that $B_{0,y} = k(y)[u_1, u_2, u_1w]$. Hint: $w = x_3/x_1$, $y = x_4/x_1$, and $v_1(w) = 0$.
2. Show that Theorem 12.55.11 with $d = 1$ and $f = W + c_0$ is Theorem 12.55.8, part 2, with $r = 1$ and $z = w + c_0$. Hint: $D_0[w] = D_0[z]$, and $f(w) = z$.
3. Let $K_0 = k(y)$, let $R_0 = K_0[a, b]_{(a, b)}$, and let $v_E$ be a valuation of $K_0(a, b)$ of rank one, trivial on $K_0$, with $v_E(a) = v_E(b) = 1$ and with $y^{1/p}$ as the residue of $b/a$. Show that $a$ and $(b/a)^p - y$ form a regular system of parameters of $R_1$, and that $R_1$ has the residue field $k(y^{1/p})$. Hint: in the proof of Lemma 12.55.6, part 1, $S_0$ is empty and $\bar P = (E_2^p - y)$.
4. In Example 12.55.12, show that $x_3$ has type $(\mathrm{V}_{\rm res})$ over $E$, and compute the residue $c$ of Lemma 12.55.13 for $e_1 = u_1$. Hint: $c = y^{1/p}$.
5. In Corollary 12.55.9, item 2, show that the restriction of $v_1$ to $E$ is nontrivial of rank one, and that $\operatorname{rr}(v_1) = \operatorname{rr}(v_1|_E) + 1$. Hint: the trivial valuation of $E$ has residue field $E$; and use Lemma 12.48.2, part 3, as extended in Theorem 12.55.8, part 1.
6. In Lemma 12.55.10, part 2, let $K_0 = k(y)$, $E_2 = K_0(x_1, x_2)$, and let $v_2$ be discrete with $v_2(x_1) = 1$, $v_2(x_2) = 0$ and residue of $x_2$ equal to $y^{1/p}$. Show that $x_2$ is not dense over $K_0(x_1)$. Hint: the residue field of $K_0(x_1)$ is $K_0$.

### What this section does not prove

- It does not prove $\mathrm{PLU}(A, v)$ for the class of Problem 12.53.15 outside the cases of Corollary 12.55.9, Lemma 12.55.10, part 3, and Theorem 12.55.11. The rest is Problem 12.55.15.
- It does not prove the converse of Proposition 12.55.4, part 3 (Problem 12.53.15, item 2).
- It does not prove Conjecture 12.55.14.
- In Theorem 12.55.11 it proves $\mathrm{PLU}(C)$ only for the affine models $C \subseteq D_0[w]$, as Theorem 12.51.3 does for $D_0[z]$ (Problem 12.51.15, item 4).
- For the Abhyankar valuations with (C) and $\kappa_v$ not separable over $k$, it gives $\mathrm{LU}^{\rm rel}(v, Y)$ in blowup form, and not the monomial form of Theorem 12.38.16.
- It does not treat the Abhyankar valuations without (C), classes 3 and 4 of Problem 12.46.13.
- Corollary 12.55.3 in rank at least $2$ depends on Theorem 12.53.5, on Lemma 13.5.2, a result of this project that an outside expert has not read, and on local uniformization in transcendence degree at most $3$ over a possibly imperfect field. For $d_1 = 3$ this includes Theorem 13.6.6, which cites [CP19]. Proposition 12.55.4 and Corollary 12.55.9 use local uniformization over $k(y)$ only in the remarks, through Corollary 13.5.7.
- Nothing in this section is in Lean.

### Status

- Lemma 12.55.1: proved here, given Theorem 14.39.6, part 1, and Lemma 14.13.5.
- Theorem 12.55.2: proved here, given [Cut20, Theorem 1.3], with [Cut20, Theorem 1.1] and [Cut20, Section 2], Proposition 14.39.8, Lemma 12.55.1, Theorem 14.39.6, part 4, and Lemma 14.13.5.
- Corollary 12.55.3: proved here, given Theorem 12.55.2, Lemmas 14.42.3 and 12.38.15 and Theorem 14.42.4. In rank at least $2$ it also uses Lemma 12.53.2, part 3, and Theorem 12.53.5, part 2, with its inputs: Lemma 13.5.2, and Lemma 13.6.1, Proposition 13.6.2 and Theorems 13.6.5 and 13.6.6 over a possibly imperfect field. For $d_1 = 1$ only Lemma 13.6.1 and Proposition 13.6.2 enter, for $d_1 = 2$ Theorem 13.6.6 does not enter, and for $d_1 = 3$ Theorem 13.6.6, from [CP19], enters.
- Proposition 12.55.4: proved here, given Proposition 12.53.9, parts 1 and 3, Lemma 12.55.1, Lemmas 14.42.3 and 12.38.15, and (D1).
- Proposition 12.55.5: proved here, given Lemma 12.53.2, parts 3 and 4, and Proposition 12.53.9, part 3.
- Lemma 12.55.6: proved here, given Lemma 14.13.5, (D1) and [Mat, Theorems 14.2, 19.3 and 19.5].
- Corollary 12.55.7: proved here, given Lemma 12.55.6, Volume 5, Theorem 1.2.6, Lemma 14.40.1, part 3, and [Mat, Theorems 14.2, 14.3 and 20.3].
- Theorem 12.55.8: proved here, given Lemmas 12.55.6 and 12.55.7 and the results cited for Theorems 12.48.6, 12.49.5 and 12.51.3.
- Corollary 12.55.9: proved here, given Theorem 12.55.8, Corollary 12.55.7, Proposition 12.55.4, Volume 5, Proposition 3.1.2, and Proposition 12.53.9, part 3.
- Lemma 12.55.10: proved here, given Lemmas 12.51.2 and 12.48.3, Lemma 14.40.1, part 3, the proof of Corollary 12.51.8 and Corollary 12.55.9.
- Theorem 12.55.11: proved here, given Lemmas 12.55.6, 12.55.7 and 12.51.1, Volume 3, Theorem 3.1.2, Proposition 14.41.4, Theorem 14.39.6, part 1, fact (A), Lemma 14.13.5, (D1) and [Mat, Theorems 14.2, 14.3 and 20.3].
- Example 12.55.12: proved here, given Example 12.38.29 over $k(y)$, Corollary 12.55.7, Theorem 12.55.11, Proposition 12.55.4, Lemmas 12.38.15 and 12.53.2 and Proposition 12.53.9, part 3. The existence of $\xi$ uses a countable field $k$.
- Lemma 12.55.13: proved here.
- Conjecture 12.55.14: open. The claims on the value group and the residue field in the paragraph after it are proved here.
- Problem 12.55.15: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections. (1) The note labelled Proposition 12.55.5 as a counterexample. It proves a true negative statement, and we label it proved here. (2) The note said that Corollary 12.55.3 closes the rank one part of class 6. It holds in every rank under (C), given Theorem 12.53.5, and we say once that its output is the blowup form of Theorem 14.42.4, part 1. (3) The status of Corollary 12.55.3 lists the inputs of Theorem 12.53.5, among them Lemma 13.6.1, Proposition 13.6.2 and Theorems 13.6.5 and 13.6.6 over an imperfect field. (4) The note said that Example 12.55.12 lies outside every known sufficient condition. For some $\xi$ the valuation $v_1$ is a Gauss extension, and whether Proposition 12.53.10 then applies is not known. We say only that no result before this section is known to cover the example. (5) The note cited [Cut20] in its arXiv version. We cite the journal version, and Theorem 12.55.2 drops the hypothesis that the ground field is algebraically closed in $F$, since [Cut20] has no such hypothesis. (6) Corollary 12.55.9, item 2, asks for $v_1(y_3) > 0$, and replaces $y_3$ by $1/y_3$ otherwise. (7) The note wrote the case $d = 1$ of Theorem 12.55.11 with $z = w - c$. It is $z = f(w)$. In Step 3, $H_n$ is a monomial by Lemma 12.55.6, part 3, so it is not among the inputs of Corollary 12.55.7. (8) The note said that Lemma 12.51.2 fails when the residue field is larger than the ground field. Its hypothesis asks for the residue field $k$, so we say that it does not apply (Lemma 12.55.10, part 2). (9) The note used the associated graded ring of $R_j$ in the proof of Lemma 12.55.6. The chart gives the quotient directly, and we drop this citation. (10) The note said that Theorem 12.55.11 is exactly the case of one step of type $(\mathrm{V}_{\rm res})$ followed by a dense element. The theorem needs a monic polynomial of degree $[\kappa_E(\bar w) : \kappa_E]$ with a dense value, so we say that it covers this case. (11) The note stated Conjecture 12.55.14 as a sketch. It now has an explicit list of hypotheses in the style of Theorem 12.55.11, and the point to prove is named. The referee read [Cut20, Theorems 1.1 to 1.3, Section 2 and Definition 4.1] and confirmed that they carry no hypothesis on the ground field and that the paper is published.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section has two parts. The first replaces [KK05] by [Cut20] in Theorem 14.39.9. Since [Cut20] gives regular parameters whose values form a basis of the value group over every field, Theorem 14.39.9 holds over every field, and with Theorem 12.53.5 the Abhyankar valuations with condition (C) are settled in the form of $\mathrm{PLU}(A, v)$ in every rank. The second part extends the punctual methods of Sections 12.48, 12.49 and 12.51 to residue fields algebraic over the ground field, which the passage from $k$ to $k(y)$ makes necessary, and adds one theorem for a residue extension given by a single key polynomial. The phrase "key polynomial" follows MacLane; we use only the explicit hypotheses of Theorem 12.55.11. These are results of this project, and a referee of this project checked them.

- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), no. 4, 859 to 891, doi 10.1307/mmj/20205888, arXiv:2003.06374. Used: Theorem 1.3, with conclusion 1) of Theorem 1.1 and the definitions of Section 2, in Theorem 12.55.2.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Not used in a proof here. Cited for the comparison after Theorem 12.55.2.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956), 321-348. Used: Theorem 1, through Proposition 14.39.8, in Theorem 12.55.2, and the theorem on quadratic sequences in dimension $2$, through Volume 5, Theorem 1.2.6, in Corollary 12.55.7.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press (1986). Used: Theorem 14.2 (regular systems of parameters), in Lemma 12.55.6 and Corollary 12.55.7, Theorems 19.3 and 19.5 (localizations of regular rings and polynomial rings over them), in Lemma 12.55.6, and Theorems 14.3 and 20.3 (regular local rings are factorial domains), in Corollary 12.55.7 and Theorem 12.55.11.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Theorem 11.1.9 (regular refinements of fans), through Propositions 14.39.8 and 14.41.4.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303 to 321. Used: pseudo Cauchy sequences, in Lemma 12.55.13, case (I).
- [CM17] S. D. Cutkosky and H. Mourtada, Defect and local uniformization, arXiv:1711.02726. Not used in a proof. Cited after Problem 12.55.15.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: local uniformization in transcendence degree $3$, through Theorem 13.6.6, in Corollary 12.55.3 for $d_1 = 3$, and through Corollary 13.5.7 in the remarks after Proposition 12.55.4 and Problem 12.55.15.
- [Kuh00] F.-V. Kuhlmann, Valuation theoretic and model theoretic aspects of local uniformization, in: Resolution of Singularities (Obergurgl 1997), Progress in Mathematics 181, Birkhäuser (2000), 381-456, arXiv:1003.5689. Used: Example 27, through Example 12.38.29, in Example 12.55.12.
