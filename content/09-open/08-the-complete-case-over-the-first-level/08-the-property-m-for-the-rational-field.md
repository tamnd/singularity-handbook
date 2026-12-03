---
title: The property M for the rational field
nodes: []
sources: [Kap42, Kuh10, Ful93, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The property M for the rational field

Let $z \in F$ be transcendental over $K_0$, and let $E' = k(x, z) = k(x_1, \dots, x_m, z)$. In the proof of Theorem 8.1.2, $z$ is the element of Proposition 8.5.4 and Corollary 8.7.5 when $\lambda < \infty$, and of Proposition 8.7.6 when $\lambda = \infty$. The proof of Theorem 8.1.2 moves the property M from $E'$ to $F$ with the completion principle. This section proves M($E'$). First we check the properties of $E'$ one by one (Proposition 8.8.1). Then we name the theorem of Volume 9 that gives M($E'$), and we check each of its hypotheses (Theorem 8.8.2). The theorem is Theorem 5.14.4, part 2, of Part 5. Remark 8.8.3 compares the other theorems that also give M($E'$): Theorem 3.47.2, part 3, which Corollary 3.57.6 uses, Target T1 (Theorem 4.1.1) and its form Theorem 4.1.3, and Theorem 5.1.1. Last, we give a second proof of M($E'$) that uses the Taylor bound of Section 8.6 and the rational chart of Section 4.6 (Proposition 8.8.4 and Theorem 8.8.5). This second proof is the one that is nearest to the Lean proof of Target T1.

The property M is the property of Definition 8.3.5: the field has a state, and for each state and each finite set $\Sigma$ of nonzero elements there is a later state in which each element of $\Sigma$ is a monomial and $\Sigma$ is totally ordered by divisibility.

### Setting

We use the setting of Target T4 (Definition 8.1.1), as in Section 8.7. So $k$ is algebraically closed of characteristic $p > 0$, $(F, \nu)$ is a valued function field over $k$ of rank one with $\operatorname{trdeg}_kF = m + s$ and $s \ge 1$, the elements $x_1, \dots, x_m \in F$ have values that are linearly independent over $\mathbb{Q}$, $K_0 = k(x)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, $t_1 \in \hat F$ is immediate over $K_0$, $E_1 = K_0(t_1)$, $\lambda = \Lambda(t_1)$, and $F \subseteq \bar E_1$. By Theorem 8.5.3, parts 1 and 2, $\hat F = \bar E_1$, $\Gamma_F = \Gamma$, and the residue field of $F$ is $k$.

Let $z \in F$ be transcendental over $K_0$, and let $E' = k(x, z)$ with the restriction of $\nu$. Proposition 8.8.1 and Theorem 8.8.2 use nothing more on $z$. Proposition 8.8.4 and Theorem 8.8.5 ask also $\nu(z - t_1) > \lambda$ when $\lambda < \infty$. The element $z$ of the proof of Theorem 8.1.2 has these properties: if $\lambda < \infty$, it is an element with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$ (Proposition 8.5.4 with $B = \lambda$, and Corollary 8.7.5), and if $\lambda = \infty$, it is the element $b_1$ of a $p$-basis $(x, b_1, \dots, b_s)$ of $F$ (Proposition 8.7.6). In both cases $k(x, z)$ is dense in $\hat F$, but this section does not use the density.

The section uses Definition 8.1.1, Definitions 8.3.1 and 8.3.5, Lemma 8.3.6, Theorem 8.5.3, Lemma 8.6.3, Theorem 8.6.7 and Corollary 8.7.5, part 2. From Part 5 it uses Theorem 5.14.4, part 2, and from Part 4 it uses Lemmas 4.6.10 to 4.6.12 and Proposition 4.6.13. It uses Setting RF, Definition 3.46.1. Remark 8.8.3 compares Theorems 3.47.2, 4.1.1, 4.1.3 and 5.1.1, and the proofs do not use them.

### The field E'

**Proposition 8.8.1 (the field $E'$).** In the setting above:

1. The elements $x_1, \dots, x_m, z$ are algebraically independent over $k$. The pair $(E', \nu)$ is a valued function field over $k$ (Definition 8.3.1) with $\operatorname{trdeg}_kE' = m + 1$.
2. The value group of $E'$ is $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$. It is free of rank $m$, of rational rank $m$, and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$. The valuation has rank one.
3. The residue field of $E'$ is $k$.
4. The extension $E'/K_0$ is immediate.
5. $E'$ is in Setting RF (Definition 3.46.1) with $u_i = x_i$ and $y = z$, and in the notation of that setting $\Gamma = \Gamma_0$.

Status: elementary, given Theorem 8.5.3. We give the proof.

Lean: `Singularity.T4RationalField.hypotheses_of_rationalField` (tamnd/singularity-lean#696). It proves parts 1 to 3 in the form of the six hypotheses of Target T1, with the hypothesis that $k(x, z)$ is immediate over $K_0$ in place of Theorem 8.5.3.

*Proof.* (1) Let $P = \sum_nc_nx^n$ be a nonzero polynomial in $x$ over $k$. Distinct monomials $x^n$ have distinct values, because the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. So $\nu(P) = \min\{w(n) : c_n \ne 0\}$ is finite, and $P \ne 0$. So $x_1, \dots, x_m$ are algebraically independent over $k$. The element $z$ is transcendental over $K_0$ by the setting. So $x_1, \dots, x_m, z$ are algebraically independent, and $\operatorname{trdeg}_kE' = m + 1$. The field $E'$ is finitely generated over $k$, and $\nu$ is trivial on $k$, because it is trivial on $k$ as a valuation of $F$. So $(E', \nu)$ is a valued function field over $k$.

(2) The value group of $K_0$ contains $\Gamma$, and the value group of $E'$ lies in $\Gamma_F = \Gamma$. So $\Gamma \subseteq \nu(K_0^\times) \subseteq \nu(E'^\times) \subseteq \Gamma$, and all are equal. The map $\mathbb{Z}^m \to \Gamma$, $n \mapsto w(n)$, is a bijection, because the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. So $\Gamma \cong \mathbb{Z}^m$, its rational rank is $m$, and $\Gamma/p\Gamma \cong (\mathbb{Z}/p\mathbb{Z})^m$. The group $\Gamma$ is a nonzero subgroup of $\mathbb{R}$, because $m \ge 1$. So it is archimedean, and $\nu$ has rank one on $E'$.

(3) The residue field of $E'$ contains $k$ and lies in the residue field $k$ of $F$.

(4) By part 2 and part 3, $K_0$ and $E'$ have the same value group $\Gamma$ and the same residue field $k$. For $K_0$ the residue field is $k$ by the same argument as in part 3.

(5) We check the items of Definition 3.46.1. The field $k$ is algebraically closed of characteristic $p > 0$, and $m \ge 1$. The field $K_0 = k(x_1, \dots, x_m)$ is a rational function field by part 1. The element $y = z$ is transcendental over $K_0$, and $E' = K_0(z)$. The valuation $\nu$ of $E'$ is trivial on $k$, it has rank one (part 2), and its residue field is $k$ (part 3). The values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. The group $\Gamma_0$ of Definition 3.46.1 is $\bigoplus_i\mathbb{Z}\nu(u_i) = \bigoplus_i\mathbb{Z}\nu(x_i)$, and the group $\nu(E'^\times)$ is the same group by part 2. $\square$

In Definition 3.46.1 the letter $\Gamma$ stands for $\nu(E^\times)$. Here this group is $\nu(E'^\times)$, and part 2 shows that it is the group $\Gamma$ of the setting. So the two uses of the letter agree.

### The theorem that gives M

**Theorem 8.8.2 (the property M for $E'$).** In the setting above, M($E'$) holds, and $\nu$ has local uniformization on $E'$.

Status: a result of this project, through Theorem 5.14.4, part 2. The inputs of Theorem 5.14.4 are Theorem 5.14.3, Lemma 5.9.3 and Lemma 3.45.6 (Lemma 8.3.6). The proof does not use Section 3.47, Proposition 3.50.7 or the cited input of Section 3.47. We do not claim that it is new. No outside expert has read it.

Lean: the named statement `Singularity.T4Assembly.RationalFieldM` (tamnd/singularity-lean#689), for $k(x, z)$ immediate over $K_0$. `Singularity.T4RationalField.rationalFieldM_of_propertyM` (tamnd/singularity-lean#696) reduces it to the M form of Target T1, for $p$ prime. The M form of Target T1 is the statement `Singularity.PropertyMDefectOneFinitelyGenerated p r`, and `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#712, Theorem 4.8.24) proves it for each prime $p$. `Singularity.T4Final.rationalFieldM_holds` (tamnd/singularity-lean#PRNUM) joins the two, so the named statement is proved for each prime $p$ (box F2 of tamnd/singularity-lean#676).

*Proof.* We apply Theorem 5.14.4, part 2, to $E = E'$. The theorem has one hypothesis: $E$ is in Setting RF with $\Gamma = \Gamma_0$. We check the items one by one, with the reference to Proposition 8.8.1.

- $k$ is algebraically closed of characteristic $p > 0$: by the setting of Target T4.
- $m \ge 1$: by the setting of Target T4.
- $K_0 = k(u_1, \dots, u_m)$ is a rational function field, with $u_i = x_i$: part 1.
- $E = K_0(y)$ with $y = z$ transcendental over $K_0$: part 1.
- $\nu$ is trivial on $k$: part 1.
- $\nu$ has rank one: part 2.
- The residue field is $k$: part 3.
- $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$: by the setting of Target T4.
- $\Gamma = \Gamma_0$, that is, $\nu(E'^\times) = \bigoplus_i\mathbb{Z}\nu(x_i)$: part 2.

Setting RF and Theorem 5.14.4 have no separate condition that the value group is finitely generated or of rational rank $m$. Both follow from $\Gamma = \Gamma_0$: the group $\Gamma_0$ is free with the basis $\nu(x_1), \dots, \nu(x_m)$ (part 2). Theorem 4.1.3 asks for these two conditions explicitly (Remark 8.8.3, item 2).

So Theorem 5.14.4, part 2, gives M($E'$) and local uniformization of $\nu$ on $E'$. The second claim is also Lemma 8.3.6 (Lemma 3.45.6), applied to M($E'$). $\square$

The theorem does not use the density of $E'$ in $F$, and it does not use the choice of $z$ beyond the transcendence of $z$ over $K_0$. Each field $k(x, z)$ with $z \in F$ transcendental over $K_0$ has M. The choice of $z$ in Proposition 8.5.4 and Corollary 8.7.5 matters for the next step: the completion principle needs a dense subfield $E'$ over which $F$ is separably generated.

**Remark 8.8.3 (the other theorems that give M($E'$)).** Four other statements of Volume 9 apply to $E'$. We list them with their hypotheses and their inputs.

1. Theorem 3.47.2, part 3 (Theorem RF). Its hypothesis is Setting RF, with no condition on $\Gamma$. Proposition 8.8.1, part 5, checks it. This is the theorem that the proof of Corollary 3.57.6 uses. In the case $\Gamma = \Gamma_0$ (case (b) at the level $0$, by Lemmas 5.14.1 and 5.14.9) the proof of Theorem 3.47.2 goes through Section 3.46 and has the cited input of Section 3.47: [Ful93, Section 2.6], [Har, Chapter I, Theorem 1.8A], and the two further sources that the introduction of Section 5.14 names, through Proposition 3.46.16 and Theorem 3.46.5. Theorem 5.14.4 replaces it in this case and has none of this input. So we prefer Theorem 5.14.4.
2. Target T1, Theorem 4.1.1, with $n = m + 1$. Its hypotheses are: $k$ algebraically closed of characteristic $p$; $E'/k$ a function field of transcendence degree $n$; $\nu$ of rank one with residue field $k$; the value group isomorphic to $\mathbb{Z}^{n - 1}$. Proposition 8.8.1, parts 1 to 3, checks them. Theorem 4.1.3 is the same statement with "finitely generated of rational rank $m$" for the value group. Their proofs go through the tame descent of Section 4.6 and have the cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1] (Status of Theorem 4.1.1). For the field $E'$ this route is long: $E'$ is already a rational field $k(x, z)$ with $z$ immediate over $K_0$, and the descent of Part 4 only finds such a field.
3. Theorem 5.1.1. Its hypotheses are: $\operatorname{trdeg}_kE' = m + 1$, rank one, residue field $k$, a value group $G$ of rational rank $m$ with $\dim_{\mathbb{F}_p}G/pG = m$. Proposition 8.8.1, parts 1 to 3, checks them. For a finitely generated $G$ its proof ends in Corollary 5.14.6, so in Theorem 5.14.4 again, after steps (i) to (v) of Section 5.5 that rebuild a field of the form $k(x, W)$. For $E'$ these steps are not needed.
4. Corollaries 5.14.5 and 5.14.6. Corollary 5.14.5 with $F = E'$ and $t = z$ is Theorem 8.8.2 with one more step (Corollary 5.10.4) that is empty here.

In the Lean project, Target T1 is proved in the form of local uniformization (Theorem 4.8.1, Lean `Singularity.LocalUniformizationDefectOneFinitelyGenerated`, with the proof `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`, tamnd/singularity-lean#667) and in the M form (Theorem 4.8.24, Lean `Singularity.PropertyMDefectOneFinitelyGenerated`, with the proof `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds`, tamnd/singularity-lean#712), for each prime $p$. The completion principle (Theorem 8.4.9) needs M($E'$), and not only local uniformization of $E'$: its Step 1 (Proposition 8.4.7) moves M along the purely transcendental extension $E'(s_2, \dots, s_s)/E'$. So the Lean proof of Target T4 has a separate box for M($E'$) (tamnd/singularity-lean#676, box F2).

### A second proof through Taylor points

The second proof uses the rational chart of Proposition 4.6.13. That proposition is stated for a coordinate $W$ over a henselian monomial base, in the setting of Section 4.5. Its proof uses about $W$ only three facts: $W$ is transcendental over $k(z)$; the extension $k(z, W)/k(z)$ is immediate; and the conclusion of Lemma 4.6.12, the Taylor points. For our element $z$ the first two facts are Proposition 8.8.1. The next proposition gives the third one from the Taylor bound of Section 8.6.

**Proposition 8.8.4 (Taylor points for $z$).** In the setting above, let $\lambda < \infty$ and $\nu(z - t_1) > \lambda$. Then $z$ is immediate over $K_0$ and $\Lambda(z) = \lambda$. Let $\mathcal{P} \subseteq K_0[X]$ be a finite set of nonconstant polynomials. Then there is $c \in K_0$ with $\gamma = \nu(z - c) < \lambda$ such that for each $P \in \mathcal{P}$:

1. $\nu(P(c)) = \nu(P(z)) < \infty$;
2. for each $j \ge 1$ with $P^{[j]} \ne 0$, $\nu(P^{[j]}(c)) = \nu(P^{[j]}(z)) < \infty$ and $\nu(P^{[j]}(c)) + j\gamma > \nu(P(z))$.

Status: a result of this project, from Theorem 8.6.7. It is Lemma 4.6.12 for the element $z$ in place of a coordinate $W$. We do not claim that it is new.

This statement is not in Lean.

*Proof.* By Corollary 8.7.5, part 2, $\Lambda(z) = \lambda$. The extension $E'/K_0$ is immediate by Proposition 8.8.1, part 4, so $z$ is immediate over $K_0$. So Theorem 8.6.7 and Lemma 8.6.3 apply to $t = z$ in $\Omega = \hat F$, with the same $\lambda$.

Let $\mathcal{Q}$ be the finite set of the nonconstant polynomials among the $P^{[j]}$ with $P \in \mathcal{P}$ and $j \ge 0$. It contains $\mathcal{P}$. Each $g \in \mathcal{Q}$ is a nonzero element of $K_0[X] \subseteq h(K_0)[X]$. By Theorem 8.6.7, part 1, $g(z) \ne 0$, and
$$\nu(g^{[i]}(z)) + i\lambda > \nu(g(z)) \quad \text{for each } i \ge 1. \qquad (*)$$
If $g^{[i]} \ne 0$, then $g^{[i]}(z) \ne 0$, because $z$ is transcendental over $K_0$, so the left side of $(*)$ is a real number. Only finitely many pairs $(g, i)$ with $g^{[i]} \ne 0$ occur. Each strict inequality $(*)$ with a finite left side stays true if we replace $\lambda$ by a real number $\gamma_0 < \lambda$ near $\lambda$. Choose $\gamma_0 < \lambda$ such that
$$\nu(g^{[i]}(z)) + i\gamma_0 > \nu(g(z)) \quad \text{for each } g \in \mathcal{Q} \text{ and each } i \ge 1 \text{ with } g^{[i]} \ne 0. \qquad (**)$$
Since $\Lambda(z) = \lambda > \gamma_0$, there is $c \in K_0$ with $\gamma = \nu(z - c) > \gamma_0$. By Lemma 8.6.3, part 2, for $z$, we have $\gamma < \lambda$.

Let $g \in \mathcal{Q}$. The Taylor formula of Section 8.6 at $z$ gives
$$g(c) - g(z) = \sum_{i \ge 1}g^{[i]}(z)(c - z)^i.$$
Each term with $g^{[i]} \ne 0$ has the value $\nu(g^{[i]}(z)) + i\gamma > \nu(g(z))$ by $(**)$, because $\gamma > \gamma_0$. So $\nu(g(c) - g(z)) > \nu(g(z))$, and $\nu(g(c)) = \nu(g(z)) < \infty$.

Now let $P \in \mathcal{P}$. Then $P \in \mathcal{Q}$, and this gives part 1. Let $j \ge 1$ with $P^{[j]} \ne 0$. If $P^{[j]}$ is nonconstant, then $P^{[j]} \in \mathcal{Q}$, and $\nu(P^{[j]}(c)) = \nu(P^{[j]}(z))$. If $P^{[j]}$ is a nonzero constant, this equality is clear. In both cases the value is finite. Last, $(**)$ for $g = P$ and $i = j$ gives $\nu(P^{[j]}(c)) + j\gamma = \nu(P^{[j]}(z)) + j\gamma > \nu(P(z))$. $\square$

**Theorem 8.8.5 (a second proof of M($E'$)).** In the setting above, let $\lambda < \infty$ and $\nu(z - t_1) > \lambda$. Let $\Sigma \subseteq E'^\times$ be finite. Then there are Laurent monomials $u_1, \dots, u_m$ in $x$ as in Lemma 4.6.10, parts 1 and 2, and $w \in E'$ with $\nu(w) > 0$, such that $E' = k(u, w)$, the ring $S = k[u, w]_{(u, w)}$ is a regular local ring with the regular system of parameters $(u, w)$, dominated by $\nu$, each $s \in \Sigma$ is $s = v_su^{a(s)}$ with $v_s \in S^\times$ and $a(s) \in \mathbb{Z}^m$, and $\Sigma$ is totally ordered by divisibility in $S$. So M($E'$) holds.

Status: a result of this project. It is Proposition 4.6.13, parts 2 and 3, for the field $E'$, with Proposition 8.8.4 in place of Lemma 4.6.12. Its inputs are Lemma 4.6.10 (Volume 5, Lemma 2.1.4), Lemma 4.6.11 and Theorem 8.6.7. So it rests on Lemma 5.11.1 through Lemma 8.6.5, and it uses neither Theorem 5.14.4 nor [Kuh10, Theorem 1.1]. We do not claim that it is new. No outside expert has read it.

Lean: `Singularity.T1RationalChart.hasLocalUniformization` gives local uniformization of $E'$ from rational chart data (`Singularity.T1RationalChart.IsRationalChartData`), whose last field is the hypothesis `Singularity.T1RationalChart.HasTaylorPoints`. That hypothesis is the conclusion of Proposition 8.8.4 in the strict form $\nu(P^{[j]}(c)(z - c)^j) > \nu(P(z))$. The monomials and M($E'$) are not in Lean, and Proposition 8.8.4 is not in Lean.

*Proof.* We follow Steps 1 to 5 of the proof of Proposition 4.6.13, part 2, with $k(z)$ there replaced by $K_0 = k(x)$ and $W$ replaced by $z$. We say at each step what replaces the input of Section 4.5.

Step 1. Each $s \in \Sigma$ is $s = P_s(z)/Q_s(z)$ with nonzero $P_s, Q_s \in K_0[X]$. Let $\mathcal{P}$ be the set of the nonconstant ones among them. Proposition 8.8.4 gives $c \in K_0$ with $\gamma = \nu(z - c)$ and the properties 1 and 2. This replaces Lemma 4.6.12.

Step 2. The element $z - c$ is not $0$, and $E'/K_0$ is immediate (Proposition 8.8.1, part 4). So $\gamma \in \Gamma$, and there is a Laurent monomial $b$ in $x$ with $\nu(b) = \gamma$. The residue field of $E'$ is $k$, so $(z - c)/b$ has a residue $c_0 \in k^\times$. Put $w = (z - c)/b - c_0$. Then $\nu(w) > 0$, $z = c + b(c_0 + w)$, $E' = k(x, w)$, and $w$ is transcendental over $K_0$. This replaces the immediate extension $L/B$ of Section 4.5.

Steps 3 to 5 are word for word those of the proof of Proposition 4.6.13, with $\beta_j(P) = \nu(P^{[j]}(z))$. Step 3 writes $P(z) = P(c)(1 + \sum_{j \ge 1}c_{P, j}(c_0 + w)^j)$ with $c_{P, j} = P^{[j]}(c)b^j/P(c) \in K_0$, and property 2 gives $\nu(c_{P, j}) > 0$. Step 4 applies Lemma 4.6.10 to the finite set of $1$, the nonzero $c_{P, j}$ and the quotients $r_s = P_s(c)/Q_s(c)$ (with the convention of Step 3 for constant polynomials). Lemma 4.6.10 needs only that $x_1, \dots, x_m$ are algebraically independent over $k$ and that $\nu$ is trivial on $k$ with values $\nu(x_i)$ linearly independent over $\mathbb{Q}$. This holds by Proposition 8.8.1, part 1. Step 5 is a computation in $S$. These steps give the ring $S$ and the monomials. Last, the conclusion holds for each finite $\Sigma$, so Lemma 4.6.11 gives M($E'$). $\square$

If $\lambda = \infty$, then $z$ lies in the closure of $K_0$, because $\hat F = \bar K_0$ (Proposition 8.7.6). Then $\nu(P(c)) = \nu(P(z))$ and $\nu(P^{[j]}(c)) = \nu(P^{[j]}(z))$ for each $c \in K_0$ near enough to $z$, by continuity, and part 2 of Proposition 8.8.4 holds for each such $c$ with $\gamma$ large. So Theorem 8.8.5 holds in this case too, with the same proof. The Lean lemma `Singularity.T1DescentAssembly.hasTaylorPoints_of_dense` is this remark in Lean, in the form of `HasTaylorPoints`.

### Examples

**Example 8.8.6 (the field $E'$ of Example 8.7.7).** Let $H$, $x_1 = x^1$, $x_2 = x^{\sqrt{2}}$ and $t$ be as in Example 8.6.13, and let $z = t + x_1^2t^p$ as in Example 8.7.7. Let $E' = k(x_1, x_2, z)$ with the valuation of $H$. Then $z$ is transcendental over $K_0$, the value group of $E'$ lies in $\Gamma_H = \mathbb{Z} + \mathbb{Z}\sqrt{2} = \Gamma$ and contains it, and the residue field is $k$, because $E' \subseteq H$. So $E'$ is in Setting RF with $\Gamma = \Gamma_0$, and Theorem 5.14.4, part 2, gives M($E'$). For the set $\mathcal{P} = \{X\}$ and $\Sigma = \{z\}$, Here $\lambda = 1$, $P(c) = c$, and the only nonzero Hasse derivative of positive order is $P^{[1]} = 1$. So Proposition 8.8.4 asks for $c \in K_0$ with $\nu(z - c) < 1$, $\nu(c) = \nu(z)$ (part 1) and $0 + \nu(z - c) > \nu(z)$ (part 2 with $j = 1$). The element $c = a_1 = x^{n_1} = x_1^2x_2^{-1}$ works: $\nu(z) = \nu(t) = 2 - \sqrt{2} = \nu(c)$, and $\nu(z - c) = \min(\nu(t - a_1), \nu(x_1^2t^p)) = 2\sqrt{2} - 2$. This value is about $0.83$, so it is less than $1$ and larger than $\nu(z) \approx 0.59$. Then $b = x^{n_2} = x_1^{-2}x_2^2$, $c_0 = 1$ and $w = (z - c)/b - 1$, with $\nu(w) > 0$.

This statement is not in Lean.

### What this section does not prove

- It does not prove M($F$). Section 8.9 gets M($F$) from Theorem 8.8.2 and the completion principle.
- It does not give the Lean proofs of M($E'$) and of Target T1 in the form of M. They are in tamnd/singularity-lean#712 and tamnd/singularity-lean#PRNUM, and Section 8.10 describes them.
- It does not use the density of $E'$ in $F$. That density is the work of Section 8.7.
- It says nothing on resolution of singularities in characteristic $p$ in dimension 4 or more, which stays open.

### Exercises

1. Show that the field $k(x, z)$ has M for each $z \in F$ that is transcendental over $K_0$, in the setting of Target T4. Hint: the proof of Theorem 8.8.2 uses only this property of $z$.
2. Let $m = 1$ and let $E = k(x_1, y)$ be in Setting RF with $\Gamma = \Gamma_0 = \mathbb{Z}\nu(x_1)$. Show that $\Lambda(y) = \infty$. Hint: Lemma 8.6.3, part 2.
3. Find the place in the proof of Proposition 8.8.4 where the finiteness of $\mathcal{P}$ is used. Hint: the choice of $\gamma_0$.
4. In Example 8.8.6, compute $c_{X, 1}$ of Step 3 of the proof of Theorem 8.8.5 for $P = X$, and check that $\nu(c_{X, 1}) > 0$. Hint: $c_{X, 1} = b/c$, with the value $(2\sqrt{2} - 2) - (2 - \sqrt{2}) = 3\sqrt{2} - 4$.
5. Show that Theorem 8.4.9 cannot be applied with $E = K_0$ in place of $E'$ when $\lambda < \infty$. Hint: $K_0$ is not dense in $\hat F$, by Lemma 8.2.7, part 3.

### Status

- Proposition 8.8.1 is elementary, given Theorem 8.5.3.
- A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) checked each hypothesis of Theorem 5.14.4, part 2, in the proof of Theorem 8.8.2. It made the setting of this section ask only for the transcendence of $z$, and it added the condition $\nu(z - t_1) > \lambda$ to Proposition 8.8.4 and Theorem 8.8.5, which use it.
- Theorem 8.8.2 is Theorem 5.14.4, part 2, with its hypotheses checked. Theorem 5.14.4 is a result of this project with a written proof in Part 5, and it is not in Lean (tamnd/singularity-lean#580). The Lean proof gets Theorem 8.8.2 from the M form of Target T1 instead (Section 8.10). That form is proved in Lean for each prime $p$ (Theorem 4.8.24, tamnd/singularity-lean#712).
- Proposition 8.8.4 and Theorem 8.8.5 are results of this project. We did not search the literature for them, and we do not claim that they are new. No second person has checked them, and no outside expert has read them.
- Proposition 8.8.1 is in Lean (`Singularity.T4RationalField.hypotheses_of_rationalField`, tamnd/singularity-lean#696). Theorem 8.8.2, for $k(x, z)$ immediate over $K_0$, is the named statement `Singularity.T4Assembly.RationalFieldM`. Its reduction `Singularity.T4RationalField.rationalFieldM_of_propertyM` takes as a hypothesis the statement that `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` proves, and `Singularity.T4Final.rationalFieldM_holds` (tamnd/singularity-lean#PRNUM) joins them. So Theorem 8.8.2 is proved in Lean in this form. The rational chart for local uniformization in Theorem 8.8.5 is `Singularity.T1RationalChart.hasLocalUniformization`. M($E'$) is box F2 of tamnd/singularity-lean#676. Proposition 8.8.4 and the other steps of Theorem 8.8.5 are not in Lean.

### Notes and references

The rational chart is the case of one immediate variable of the monomialization of Volume 5, Theorem 2.1.5, with one more parameter $w$. The Taylor points replace the analytic bound of Section 3.52 in that proof.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Used: through Theorem 4.1.1 in Remark 8.8.3.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Used: through Theorem 4.1.1 in Remark 8.8.3. Theorems 8.8.2 and 8.8.5 do not use it.
- [Ful93] W. Fulton, Introduction to Toric Varieties. Used: only through Theorem 3.47.2 in Remark 8.8.3.
- [Har] R. Hartshorne, Algebraic Geometry. Used: only through Theorem 3.47.2 in Remark 8.8.3.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: regular local rings, through Lemma 4.6.10 and Theorem 5.14.3.
