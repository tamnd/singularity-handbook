---
title: "The descent route and the walls G5 and G6"
nodes: []
sources: [dJ97, BR19, Pos24, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The descent route and the walls G5 and G6

Target G9 proposes a second path to resolution over a perfect field: a regular Galois alteration of de Jong, followed by descent along the group (Sections 9.1 and 9.2). The path is attractive because it replaces the local problems of Layer I by global problems on a regular scheme with a group action. This section asks whether the path goes around the two walls of the tree: G5, the degree $p$ step, and G6, defect. The answer is no (Theorem 9.3.11). Every resolution theorem implies G5 and local uniformization in the defect cells, so no route avoids them as statements (Proposition 9.3.10). The real question is whether the open inputs of the route contain the local problems of G5 and G6 in the same form. They do: the foliation input $\mathrm{FolRed}(p, n)$ of G9.5(b) gives G5.2 by localization (Proposition 9.3.2), and the valuations that stop point blowups in Section 5.2 also stop every global algorithm with point centres (Corollary 9.3.3). On the way we set up a dictionary between the $\mathbb{Z}/p$ problem of Section 9.2 and the foliation problem of Chapter 5 (Lemmas 9.3.4 and 9.3.6), and we solve the linear action $\exp(J_4)$ (Theorem 9.3.9). The route is a reformulation of the wall that is good for computation. The source is project note 41, Sections 4 and 5. We did not run Lean for this section.

### The foliation input and localization

Throughout this section $k$ is an algebraically closed field of characteristic $p > 0$, unless we say otherwise. We use the notions of Section 5.2 in dimension $n$: a $p$-closed derivation (Definition 5.2.1), its saturation $D_R$ on a regular local ring $R$ (Definition 5.2.4), and the conditions smooth and multiplicative (Definition 5.2.6). The definitions of Section 5.2 are written for $n = 4$, but they make sense word for word in every dimension.

**Definition 9.3.1 (the statement $\mathrm{FolRed}(p, n)$).** $\mathrm{FolRed}(p, n)$ is the statement: for every regular variety $W$ of dimension $n$ over $k$ and every saturated $p$-closed foliation $\mathcal{F}$ of rank one on $W$, there is a finite sequence of blowups $W_r \to \dots \to W_0 = W$ in regular centres such that the saturated transform of $\mathcal{F}$ is smooth or multiplicative at every point of $W_r$.

Status: definition. This is sub-target G9.5(b) of the target tree. It is known for $n \le 3$ in the forms of Theorem 3.6.1 [Pos24], and it is open for $n \ge 4$. We know no paper on the reduction of $p$-closed foliations in dimension at least 4. In characteristic 0 the analogue for vector fields is known only in dimension 3 (Panazzolo, Acta Math. 197 (2006); McQuillan and Panazzolo, J. Differential Geom. 95 (2013)).

Lean: not in Lean.

**Proposition 9.3.2 (G9.5(b) gives G5.2).** $\mathrm{FolRed}(p, n)$ implies G5.2 in dimension $n$ for every regular local ring $R$ essentially of finite type over $k$. That is: let $(M, \nu) \in \mathcal{C}(n, k)$, let $D$ be a $p$-closed derivation of $M$, and let $R$ be a regular local ring essentially of finite type over $k$ with fraction field $M$ and residue field $k$, dominated by $\mathcal{O}_\nu$. Then there is a finite sequence of blowups along $\nu$ in regular centres that ends with a ring $R_r$ on which $D_{R_r}$ is smooth or multiplicative.

Status: proved here. For complete local rings $R$ with formal derivations the statement is open: it needs $\mathrm{FolRed}$ for quasi-excellent schemes, or an algebraization of $D_R$, and neither was checked. For $n = 4$ the conclusion is Conjecture 5.2.11.

Lean: not in Lean. Project note 41, Section 6.4, proposes `valFol_of_folRed` for a file `Localize.lean`.

*Proof.* Write $R = \mathcal{O}_{W, w}$ with $W$ affine and regular. After a shrinking of $W$, the derivation $D_R$ extends to a derivation $D$ of $\mathcal{O}(W)$ with $D^p = cD$, and the divisorial part of the zero scheme of $D$ does not meet $w$, because $D_R$ is saturated. So $D$ generates a saturated $p$-closed foliation of rank one on $W$. Apply $\mathrm{FolRed}(p, n)$. Each map $W_j \to W$ is proper, so $\nu$ has a centre $w_j$ on $W_j$. It is a closed point, because the residue field of $\nu$ is $k$. Put $R_j = \mathcal{O}_{W_j, w_j}$. If $w_{j-1}$ lies in the centre $C_{j-1}$ of the $j$-th blowup, then $R_j$ is a local ring of the blowup of $R_{j-1}$ along the ideal of $C_{j-1}$, which is regular at $w_{j-1}$. This is a blowup along $\nu$ in a regular centre. Otherwise $R_j = R_{j-1}$. Remove the trivial steps. Saturation commutes with localization, so $D_{R_r}$ is the stalk at $w_r$ of the saturated transform, which is smooth or multiplicative. $\square$

The converse direction needs a patching step. G5.2 for all $\nu$ and the compactness of the Zariski-Riemann space give finitely many local reductions, but they glue only if the centres are chosen by a rule that does not depend on $\nu$. Problem 9.3.12, at the end of the section, states this patching step.

**Corollary 9.3.3 (global point blowups fail for $J_4$).** Let $p \ge 5$, and let $\mathcal{F}$ be the foliation of $J_4 = z_2\partial_1 + z_3\partial_2 + z_4\partial_3$ on $\mathbb{A}^4$. No finite sequence of blowups in closed points makes the saturated transform of $\mathcal{F}$ smooth or multiplicative at every point.

Status: proved here, given Proposition 5.2.25 and the existence of valuations with its value data (project note 30, Section 6.1).

Lean: not in Lean.

*Proof.* Take $\nu$ as in Proposition 5.2.25. A global sequence of blowups in closed points localizes along $\nu$, as in the proof of Proposition 9.3.2, to an initial segment of the quadratic sequence along $\nu$: at each step the centre is either the centre of $\nu$, and then the step is the quadratic transform, or it is another point, and then the local ring does not change. By Proposition 5.2.25 no ring of the quadratic sequence is smooth or multiplicative for $D$. $\square$

The same argument with Example 5.3.14 shows that point blowups also fail globally for the logarithmic field of $J_{3,1}$. Compare Theorem 9.2.13. Both results say that point blowups fail, but for different reasons.

- Theorem 9.2.13 ($\mathbb{Z}/p$, $n = 2$, $p \ge 5$) is an obstruction of the end state. It holds at monomial data, for all paths at once, and the end state (E1) is the problem. The fix is the weaker end state (T). No new centres are needed.
- Proposition 5.2.25 ($\alpha_p$, $n = 4$, $p \ge 5$) is an obstruction of the centres. It holds along valuations of rational rank 2, while the end state (smooth or multiplicative) is already the right one. The fix is a new kind of centre: the Jordan chain surfaces of Proposition 5.2.27 and Theorem 5.3.7.

### The dictionary between $\mathbb{Z}/p$ and $\alpha_p$

Let $B$ be a regular local ring with residue field $k$, so a unique factorization domain, let $\sigma$ be a $k$-automorphism of $B$ of order $p$, and let $u_1, \dots, u_n$ be a regular system of parameters. We use the notation of Section 9.2. Assume that the closed point is a fixed point. Let $g$ be a greatest common divisor of $I(u_1), \dots, I(u_n)$, and put
$$\delta(f) = I(f)/g, \qquad J = (\delta(u_1), \dots, \delta(u_n)).$$
By Lemma 9.2.2, $I_\sigma = gJ$, so $g$ divides $I(f)$ for every $f$, and $\delta$ is a map $B \to B$.

**Lemma 9.3.4 (the saturated leading operator).**

1. $\delta(fh) = f\delta(h) + h\delta(f) + g\,\delta(f)\delta(h)$. So $\delta$ is a derivation modulo $gJ^2$.
2. The point is (E1) if and only if $J = B$, that is, if and only if $\delta(\mathfrak{m}) \not\subseteq \mathfrak{m}$. We then say that $\delta$ is smooth.
3. If (E1) fails, $\delta$ induces a linear map $L_\sigma$ on $\mathfrak{m}/\mathfrak{m}^2$. In state (E2') we have $g = \mu$ and $L_\sigma = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$, which is semisimple and not zero. We then say that $\delta$ is multiplicative. In state (T) with $e = g$, Theorem 9.2.5 says that $L_\sigma$ is diagonalizable with eigenvalues in $c\,\mathbb{F}_p$ for some $c \in k$.

Status: proved here. This is Lemma 2.8 of project note 04, written as a dictionary.

Lean: not in Lean. Project note 41, Section 6.4, proposes `saturatedLeading_isSmooth_iff_E1` for part 2.

*Proof.* Part 1. Divide $I(fh) = I(f)\sigma(h) + fI(h)$ by $g$, and use $\sigma(h) = h + g\delta(h)$. Part 2. By the choice of $g$, the generators $\delta(u_i)$ of $J$ have no common prime factor, so $J$ lies in no proper principal ideal. If $I_\sigma = gJ$ is principal, say $gJ = (c)$, then $c = gc'$ and $J = (c')$, so $c'$ is a unit and $J = B$. The converse is clear. By part 1, $\delta(\mathfrak{m}) \subseteq \mathfrak{m}$ if and only if every $\delta(u_i)$ lies in $\mathfrak{m}$, that is, $J \ne B$. Part 3. If $J \subseteq \mathfrak{m}$, then $\delta(\mathfrak{m}) \subseteq \mathfrak{m}$, and by part 1 $\delta(\mathfrak{m}^2) \subseteq \mathfrak{m}^2$. In state (E2') with $n \ge 2$, $I(u_i) = \mu u_i \cdot (\text{unit})$, so the greatest common divisor is $\mu$ and $\delta(u_i) \in u_i(\lambda_i + \mathfrak{m})$. The last claim is Theorem 9.2.5. $\square$

So division by the greatest common divisor plays the role of saturation. The state (E1) is the $\mathbb{Z}/p$ form of "smooth", and the states (E2') and (T) are the $\mathbb{Z}/p$ form of "multiplicative".

**Remark 9.3.5 (the fan obstruction is the same for foliations).** Let $D = \lambda_1 u\partial_u + \lambda_2 v\partial_v$ with $\lambda \in (\mathbb{F}_p^\ast)^2$ on a regular surface. In the chart of the cone $\langle r, r' \rangle$ of Section 9.2 we get $D(s)/s = \omega(r')$ and $D(t)/t = -\omega(r)$. So at the corner the field is $\omega(r') s\partial_s - \omega(r) t\partial_t$. If both coefficients are non-zero it is multiplicative and not smooth. If one vanishes, its saturation is $\partial_s$ or $\partial_t$, which is smooth. Every point that is not a corner is smooth, by the computation of Lemma 9.2.7, part 1. So the proof of Theorem 9.2.9 applies word for word: for $p \ge 5$ and $\rho = \lambda_2/\lambda_1 \ne 1$, no sequence of point blowups makes $\lambda_1 u\partial_u + \lambda_2 v\partial_v$ smooth at every point. Nobody asks for this, because foliation reduction accepts multiplicative points. G9.5(a) of the first edition asked for the $\mathbb{Z}/p$ form of "every foliation becomes smooth", which is false already in the toric case. G9.5(a)' is the exact $\mathbb{Z}/p$ analogue of $\mathrm{FolRed}$.

**Lemma 9.3.6 (the tangent rank obstruction).** Let $\sigma_T$ be the action of $\sigma$ on $\mathfrak{m}/\mathfrak{m}^2$, and let $r = \mathrm{rank}(\sigma_T - 1)$. If the closed point is a fixed point in state (E1) or (T), then $r \le 1$.

Status: proved here.

Lean: not in Lean. Project note 41, Section 6.4, proposes `tangentRank_le_one_of_E1_or_T`.

*Proof.* The image of $I_\sigma$ in $\mathfrak{m}/\mathfrak{m}^2$ contains the image of $\sigma_T - 1$, because $I(u_i) \equiv (\sigma_T - 1)(\bar u_i)$ modulo $\mathfrak{m}^2$. This image has dimension $r$. At a fixed point $I_\sigma \subseteq \mathfrak{m}$. If $I_\sigma = (g)$ with $g \in \mathfrak{m}$, or $I_\sigma \subseteq (e)$ with $e \in \mathfrak{m}$, then every element of $I_\sigma$ is $gh$ or $eh$, with image $h(0)\bar g$ or $h(0)\bar e$ in $\mathfrak{m}/\mathfrak{m}^2$. So the image has dimension at most 1. $\square$

When $g$ is a unit, $L_\sigma = \sigma_T - 1$ is nilpotent. So a fixed point with $r \ge 2$ is the $\mathbb{Z}/p$ form of a nilpotent singular point of Section 5.2, and Lemma 9.3.6 shows that such a point is never an end point, in the same way as a nilpotent field is never smooth or multiplicative.

### Linear unipotent actions

Let $N$ be a nilpotent endomorphism of the space $\langle z_1, \dots, z_n \rangle$ of linear forms with $N^p = 0$. Put $\sigma = \exp(N) = \sum_{i < p} N^i/i!$, acting on $k[z_1, \dots, z_n]$.

**Lemma 9.3.7 (one additive group for both actions).** The map $t \mapsto \exp(tN)$ is a homomorphism $\mathbb{G}_a \to \mathrm{GL}_n$. Its subgroup $\mathbb{Z}/p = \mathbb{G}_a(\mathbb{F}_p)$ gives $\sigma$, and its subgroup scheme $\alpha_p$ gives the linear field $D_N$ of the same Jordan type. The ideal $(z_{c, r-1}, z_{c, r})$ of the last two members of a Jordan chain $z_{c,1}, \dots, z_{c,r}$ of $N$ is $N$-stable, so both actions lift through the chain blowups of Theorem 5.3.7.

Status: proved here.

Lean: not in Lean.

*Proof.* In $\exp(sN)\exp(tN)$ the terms $N^{i+j}$ with $i + j \ge p$ vanish, and the others give $\exp((s + t)N)$ by the binomial formula. The tangent map at $t = 0$ is $N$. A chain blowup is the blowup of an ideal stable under $N$, so under $\exp(tN)$ for every $t$. $\square$

**Proposition 9.3.8 (the deep chart).** After the chain blowups, consider the chart with coordinates $u_{c,1} = z_{c,1}$ and $u_{c,i} = z_{c,i}/z_{c,i-1}$ for $i \ge 2$. Put $A_{c,j} = \sum_{l \ge 0} u_{c,j+1} \cdots u_{c,j+l}/l!$. Then $\sigma(z_{c,j})/z_{c,j} = A_{c,j}$, $\sigma(u_{c,1})/u_{c,1} = A_{c,1}$ and $\sigma(u_{c,i})/u_{c,i} = A_{c,i}/A_{c,i-1}$. These are units. Modulo $\mathfrak{m}^2$ they are $1 + u_{c,2}$ and $1 + u_{c,i+1} - u_{c,i}$, which are $1 + f_v$ for the coefficients $f_v$ of the logarithmic field of Theorem 5.3.7. So the $\mathbb{Z}/p$ action reaches a logarithmic state with the same linear data as the foliation.

Status: proved here.

Lean: not in Lean.

*Proof.* Direct substitution of $z_{c,j} = u_{c,1} \cdots u_{c,j}$ in $\sigma(z_{c,j}) = \sum_l N^l(z_{c,j})/l! = \sum_l z_{c,j+l}/l!$. $\square$

**Theorem 9.3.9 (the linear action $\exp(J_4)$).** Let $p \ge 5$ and let $\sigma = \exp(J_4)$ on $\mathbb{A}^4$, so $\sigma(z_j) = \sum_{l \ge 0} z_{j+l}/l!$ with $z_5 = z_6 = \dots = 0$. Then $I_\sigma = (z_2, z_3, z_4)$, and the fixed locus is the $z_1$-axis $C$. Blow up $V(z_3, z_4)$, then the strict transform of $V(z_2, z_3)$, then the strict transform of $V(z_1, z_2)$, and then the strict transform $C'$ of $C$. Then every fixed point is (E1) or (T). So the quotient has only regular and toric $\mu_p$-quotient singularities (Theorem 9.2.5), and $\mathbb{A}^4/\sigma$ has a resolution by four equivariant blowups followed by a toric resolution.

Status: computed, with one step checked by hand. Step 2 of the proof below is an exact computation by the script `j4zp.py` (sympy) on server1 (project note 41, Section 4.3). Step 1 was checked by hand only. The Jordan types $(3, 1)$ and $(2, 2)$ are not done; handbook issue tamnd/singularity-handbook#1350 tracks them.

Lean: not in Lean.

*Proof.* We have $I(z_1) = z_2 + z_3/2 + z_4/6$, $I(z_2) = z_3 + z_4/2$, $I(z_3) = z_4$ and $I(z_4) = 0$, so $I_\sigma = (z_2, z_3, z_4)$.

Step 1. After each chain blowup, the fixed points over the centre lie only in the deep chart. On the fibres of the exceptional $\mathbb{P}^1$-bundle, $\sigma$ acts by a unipotent $2 \times 2$ block, which has one fixed point. In the other chart a coordinate $v$ with $I(v)$ a unit appears. For the first step, $z_3 = z_4 v$ and $\sigma(v) = (z_3 + z_4)/z_4 = v + 1$.

Step 2. In the deep chart, Proposition 9.3.8 gives $\sigma(u_4)/u_4 = A_4/A_3 = 1/(1 + u_4)$, so $I(u_4) = -u_4^2/(1 + u_4)$, and the fixed locus is $C' = V(u_2, u_3, u_4)$. Blow up $C'$. In each of the three charts, with exceptional coordinate $e \in \{u_2, u_3, u_4\}$, every $I(x)$ for a coordinate $x$ is divisible by $e$. In the $u_4$-chart $I(u_4)/u_4^2 = -1/(1 + u_4)$ is a unit, so (T) holds with $e = s = u_4$ at every point. This is the special case $e = s$ of Theorem 9.2.5, as for the diagonal translation. In the $u_2$-chart, with the other coordinates $b = u_3/u_2$ and $c = u_4/u_2$, we have $I(u_2)/u_2^2 \equiv b - 1$ on the exceptional divisor, and the points where $J = I_\sigma/e$ is not the unit ideal are the points with $u_1 = 0$ and $(b, c) \in \{(0, 0), (0, 1), (1/2, 0), (2/3, 1/3)\}$. At all of them $b \ne 1$, so (T) holds with $e = s = u_2$. In the $u_3$-chart, with $a = u_2/u_3$ and $c = u_4/u_3$, we have $I(u_3)/u_3^2 \equiv c - 1$, and the bad points are $(a, c) \in \{(0, 0), (0, 1/2)\}$ for all $u_1$, and $(a, c) \in \{(3/2, 1/2), (2, 0)\}$ with $u_1 = 0$. At all of them $c \ne 1$, so (T) holds with $e = s = u_3$. At all other fixed points (E1) holds. The zero sets are the same over $\mathbb{Q}$ and modulo $p \ge 5$, because the equations are products of linear factors with coefficients $1$, $2$ and $3$. $\square$

So for $J_4$ the $\mathbb{Z}/p$ problem ends after the same four blowups as the foliation problem of Theorem 5.3.12 (the chain blowups, then the strict transform of the singular locus), and its end state is (T). Section 5.3 needs point blowups after the chain to handle residues and ties, and these depend on $\nu$. In the $\mathbb{Z}/p$ case the fourth blowup ends every branch, and no valuation enters.

What transfers between the two problems, and what does not:

- Transfers: localization (Proposition 9.3.2); the failure of global point blowups (Corollary 9.3.3); the dictionary of smooth with (E1), of multiplicative with (E2') or (T), and of nilpotent with tangent rank $r \ge 2$ (Lemmas 9.3.4 and 9.3.6); the chain centres for linear unipotent actions (Proposition 9.3.8 and Theorem 9.3.9).
- Transfers only at leading order: the tie lemma (Lemma 5.3.9). For $\mathbb{Z}/p$ the operator $\delta$ is a derivation only modulo $gJ^2$, and the higher terms of $\sigma$ are not determined by $\delta$ (Remark 9.2.21).
- Open: a $\mathbb{Z}/p$ analogue of Proposition 5.2.25, that is, a $\mathbb{Z}/p$ action and a rank one $\nu$ of rational rank 2 such that point blowups along $\nu$ never reach (E1) or (T). Lemma 9.3.6 gives the test: the tangent rank must stay at least 2 along $\nu$. Handbook issue tamnd/singularity-handbook#1351 tracks it.

### Does the route go around the walls?

The question needs a precise form, because every route to resolution proves G5 and G6 as consequences. Let $\mathrm{Res}^{\mathrm{perf}}(p, n)$ be resolution of varieties of dimension $n$ over perfect fields of characteristic $p$ (Chapter 2).

**Proposition 9.3.10 (there is no logical bypass).** $\mathrm{Res}^{\mathrm{perf}}(p, n)$ implies $\mathrm{Asc}(\mathcal{C}(n, k))$, that is, target G5 in dimension $n$ in the model form of Definition 5.1.5. It also implies local uniformization of every $(M, \nu) \in \mathcal{C}(n, k)$, in particular in the defect cells of target G6.

Status: proved here.

Lean: not in Lean.

*Proof.* Let $(K, \nu)$, the step $K \subseteq L$ of degree $p$, the extension $w$ and the affine model $A$ be as in Definition 5.1.5, part 1. Let $B_0$ be the normalization of $A$ in $L$. It is finite over $A$, because $A$ is of finite type over a field, so $B_0$ is an affine model of $L/k$, and $B_0 \subseteq \mathcal{O}_w$ because $\mathcal{O}_w$ is integrally closed and contains $A$. Let $X \to \operatorname{Spec} B_0$ be a resolution. It is proper, so $w$ has a centre $x$ on $X$, and $\mathcal{O}_{X, x}$ is regular. Let $U$ be an affine open neighbourhood of $x$, and put $B = \mathcal{O}(U)$. Then $B$ is an affine model of $L/k$ with $A \subseteq B_0 \subseteq B \subseteq \mathcal{O}_{X, x} \subseteq \mathcal{O}_w$, and its local ring at the centre of $w$ is $\mathcal{O}_{X, x}$, which is regular. For local uniformization, resolve $\operatorname{Spec} A$ for any affine model $A \subseteq \mathcal{O}_\nu$ of $M/k$ and take the centre of $\nu$ in the same way. $\square$

So "bypass" cannot mean "avoid G5 and G6 as statements". The useful question is whether the open inputs of the route contain the local problems of G5 and G6 in the same form, or whether the global form makes them disappear. The route has three steps. First, a regular Galois alteration $(X', G) \to X$ exists by de Jong (Theorem 3.5.3) [dJ97]. Second, $\mathrm{QRes}(p, n)$ follows from $\mathrm{NpS}(p, n)$ and $\mathrm{FWQ}^{\mathrm{st}}(p, n)$ (Corollary 9.1.13). Third, the purely inseparable part of the alteration needs $\mathrm{FQ}(p, n)$: the quotient of a regular variety of dimension $n$ over a perfect field by a saturated $p$-closed foliation has a resolution (project note 04, G_alt1). Sub-target G9.5(b) gives $\mathrm{FQ}(p, n)$, because smooth and multiplicative points have regular or toric quotients. The implication $\mathrm{QRes} \wedge \mathrm{FQ} \Rightarrow \mathrm{Res}^{\mathrm{perf}}$ is sub-target G9.1, which is Problem 2.5.9, part 1. It is open in this handbook with a resolution as conclusion, and it is proved in birational form (Corollary 2.5.7).

**Theorem 9.3.11 (the route does not bypass G5 and G6).**

1. The input $\mathrm{FolRed}(p, n)$ of the route implies G5.2 in dimension $n$ for rings essentially of finite type (Proposition 9.3.2). The tree reduces $\mathrm{FQ}(p, n)$ to $\mathrm{FolRed}(p, n)$ (project note 04, G_alt6). A proof of $\mathrm{FQ}$ by another method, for example through $\mathrm{PIRes}_n$, still gives G5 in dimension $n$ together with the other inputs, by Proposition 9.3.10. So the route moves G5 into the global input $\mathrm{FolRed}(p, n)$.
2. For $n = 4$ and $p \ge 5$, no proof of $\mathrm{FolRed}(p, 4)$ can use only point centres (Corollary 9.3.3). Its centres must be adapted to the nilpotent structure, as in Section 5.3, and its termination argument must work at the valuations of rational rank 2 of Proposition 5.2.25. This is the G6 wall in global form.
3. At $n = 4$ the route needs $\mathrm{NpS}(p, 4)$, $\mathrm{FWQ}^{\mathrm{st}}(p, 4)$ and $\mathrm{FolRed}(p, 4)$. The second contains G9.5(a)' in dimension 4 and the conjecture $\mathrm{KL}(P)$. The third contains G5.2 in dimension 4.

Status: parts 1 and 2 are proved here, given the cited results. Part 3 is a description of the inputs of Corollary 9.1.13 and sub-target G9.1. This is the verdict of project note 41, Section 5. Handbook issue tamnd/singularity-handbook#1345 asked to record it.

Lean: not in Lean.

*Proof.* Part 1 is Proposition 9.3.2 and Proposition 9.3.10. Part 2 is Corollary 9.3.3: a global algorithm with point centres localizes along each $\nu$ to the quadratic sequence along $\nu$. Part 3 collects the hypotheses of Corollary 9.1.13 and of G9.1 for $n = 4$. $\square$

We add one more observation, which is not proved. By the argument of Proposition 9.3.2, Conjecture 9.2.14 for $\mathbb{Z}/p$ actions on varieties gives: for every rank one $\nu$ on $K = k(X')$ with residue field $k$, blowups along $\nu$ reach a centre at which the action is free, (E1) or (T). With toric local uniformization at the $\mu_p$-quotient points, this gives local uniformization of $K^\sigma$ at the restriction of $\nu$. When $(K, \nu)/(K^\sigma, \nu)$ is an Artin-Schreier defect extension, this is local uniformization across a defect step in the descent direction. We expect that this covers the Artin-Schreier part of the defect cells, but we did not match the definitions of the cells. If it does, then G9.5(a)' and $\mathrm{FWQ}^{\mathrm{st}}$ meet G6 at the same valuations as G5, but in the descent direction, from a regular top down, and not in the ascent direction of G5.

What the route gains:

1. Patching is replaced by global centres and functoriality (sub-target G9.6). The wild part becomes a statement about a regular scheme with an explicit operator, $\delta$ of Lemma 9.3.4 or $D$, which can be computed (Theorem 9.3.9 and the scripts of Section 9.2).
2. The $\mathbb{Z}/p$ end state is toric: by Theorem 9.2.5, (T) points give $\mu_p$-quotients, which tame methods resolve.
3. For linear unipotent actions the $\mathbb{Z}/p$ problem is easier than the $\alpha_p$ problem: Theorem 9.3.9 needs no valuation and no analysis of ties.
4. (NpS) is automatic at a valuation (Abbes and Saito, arXiv 1007.3873, Lemma 2.10), and globally it costs only an embedded resolution one dimension down (sub-target G9.2).

For $n \le 3$ all inputs are known: $\mathrm{Res}(p, 3)$ by Cossart and Piltant [CP08, CP09], and $\mathrm{FolRed}(p, 3)$ in the forms of Theorem 3.6.1 [Pos24].

The verdict. The route does not bypass the G5 wall: its input $\mathrm{FolRed}(p, n)$ contains G5.2 in dimension $n$, and any proof of $\mathrm{FQ}(p, n)$ gives G5 together with the other inputs. It does not bypass the G6 wall either: the defect valuations come back as the termination problem of $\mathrm{FolRed}$ (Corollary 9.3.3) and, in the descent direction, of G9.5(a)'. What changes is the form. The problem becomes global, with adapted centres and a toric end state, and in some test cases the $\mathbb{Z}/p$ half is easier than its $\alpha_p$ twin. So the route is a reformulation of the wall that is good for computation, and it is no way around it.

### Open problems

**Problem 9.3.12 (foliated patching, $\mathrm{Patch}_{\mathrm{Fol}}$).** Let $W$ be a regular variety of dimension $n$ over $k$ with a saturated $p$-closed foliation of rank one. Assume that G5.2 holds for every valuation of $k(W)/k$ centred on $W$. Find a rule that assigns to each point of $W$ a regular centre, independent of the valuation, such that the local reductions glue to a global sequence of blowups as in Definition 9.3.1. Together with G5.2, such a rule gives $\mathrm{FolRed}(p, n)$.

Status: open. The centres of Theorem 5.3.7, the surfaces $V(z_{c,i}, z_{c,i+1})$ of a flag adapted Jordan basis, depend on $D$ and on a choice of lift, and on $\nu$ only through the strict inequalities $\nu(z_{c,i+1}) > \nu(z_{c,i})$. Whether they glue to global centres is the first test. Handbook issue tamnd/singularity-handbook#1352 tracks this problem and the complete case of Proposition 9.3.2.

**Problem 9.3.13 (the open inputs of G9 in dimension 4).** Prove, for $p \ge 5$:

1. $\mathrm{NpS}(p, 4)$ (sub-target G9.2), for example through functorial embedded resolution of threefolds, the statement $\mathrm{FEmb}^{\mathrm{st}}(p, 3, 4)$ (tamnd/singularity-handbook#1354);
2. $\mathrm{FWQ}^{\mathrm{st}}(p, 4)$ (sub-target G9.6), including G9.5(a)' in dimension 4, the conjecture $\mathrm{KL}(P)$ for $(\mathbb{Z}/p)^2$, and the toroidal gluing along curves of (T) points (Remark 9.2.19; tamnd/singularity-handbook#1353);
3. $\mathrm{FolRed}(p, 4)$ (sub-target G9.5(b)), which contains G5.2 in dimension 4 (Proposition 9.3.2).

Status: open. These are the dimension 4 kernels of target G9 in the target tree.

### Exercises

1. In the proof of Proposition 9.3.2, show that the stalk of the saturated transform at $w_j$ is the saturation of the transform of $D_{R_{j-1}}$ on $R_j$.
2. Prove Lemma 9.3.4, part 1, and show that $\delta(\mathfrak{m}^2) \subseteq \mathfrak{m}^2$ when $J \subseteq \mathfrak{m}$.
3. For the diagonal translation of Section 9.2 at the origin, compute $g$, $J$ and the tangent rank $r$. Do the same at the points $q_0$ and $q_1$ of Proposition 9.2.10.
4. Let $\sigma = \exp(J_2)$ on $\mathbb{A}^2$, that is, $\sigma(z_1) = z_1 + z_2$ and $\sigma(z_2) = z_2$. Compare with Example 3.6.3, and show that one blowup of the origin gives only (E1) and (T) points (use Example 9.2.6).
5. Check the formulas of Proposition 9.3.8 for a single chain of length 3.
6. Show that $\mathrm{Res}^{\mathrm{perf}}(p, n)$ implies $\mathrm{Desc}(\mathcal{C}(n, k))$ of Definition 5.1.5, part 2.

### What this section does not prove

- It does not prove $\mathrm{FolRed}(p, 4)$, $\mathrm{Patch}_{\mathrm{Fol}}$, or any input of Problem 9.3.13.
- It does not prove Proposition 9.3.2 for complete local rings.
- It does not match the descent direction of G9.5(a)' with the defect cells; that observation is not proved.
- It does not treat $\exp(J)$ for the Jordan types $(3, 1)$ and $(2, 2)$.

### Status

- Definition 9.3.1 is a definition. $\mathrm{FolRed}(p, n)$ is known for $n \le 3$ and open for $n \ge 4$.
- Proposition 9.3.2 is proved here for rings essentially of finite type. The complete case is open.
- Corollary 9.3.3 is proved here, given Proposition 5.2.25.
- Lemmas 9.3.4, 9.3.6 and 9.3.7, Remark 9.3.5 and Proposition 9.3.8 are proved here.
- Theorem 9.3.9 is computed, with step 1 checked by hand.
- Proposition 9.3.10 and Theorem 9.3.11 are proved here, given the cited results. The verdict: the route does not bypass G5 or G6.
- Problems 9.3.12 and 9.3.13 are open.
- The proofs come from project note 41, Sections 4 and 5. No outside reader has checked them. None of these results is in Lean.

### Notes and references

- [dJ97] A. J. de Jong, Families of curves and alterations, Ann. Inst. Fourier 47 (1997). Used: the regular Galois alteration at the start of the route.
- [BR19] D. Bergh, D. Rydh, Functorial destackification and weak factorization of orbifolds, arXiv:1905.00872. Used: the tame step of the route, through Theorem 9.1.12.
- [Pos24] Q. Posva, arXiv:2405.05735. Used: $\mathrm{FolRed}(p, n)$ for $n \le 3$, in the forms of Theorem 3.6.1.
- [CP08], [CP09] V. Cossart, O. Piltant, J. Algebra 320 (2008) and 321 (2009), Resolution of singularities of threefolds in positive characteristic I and II. Used: $\mathrm{Res}(p, 3)$, for the case $n \le 3$.
- D. Panazzolo, Acta Math. 197 (2006); F. McQuillan, D. Panazzolo, J. Differential Geom. 95 (2013); A. Abbes, T. Saito, arXiv 1007.3873. These are not in the map.
- The localization, the dictionary, the computation for $\exp(J_4)$ and the verdict are from project note 41, Sections 4 and 5.
