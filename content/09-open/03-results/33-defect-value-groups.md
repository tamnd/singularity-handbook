---
title: The statement (D) for value groups other than Z
nodes: [SG000000BR, SG0000003E, SG0000003F]
sources: [Kuh10, KK05, KKMS, Spi90, CJS20, Abh56s, Tem13, HW14, HP19a, HP24, Cut15, CP04, Cut24, CM17, CP08, CP09, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The statement (D) for value groups other than Z

This section reports the thirty-third research result. It is from the track FP (tamnd/singularity#320), and it works on Problem 3.31.21: the statement (D) of Definition 3.29.21 for the instances with defect whose value group on $L$ is not $\mathbb{Z}$. Section 3.31 proved (D) when $\nu|_L$ is discrete of rank one (Proposition 3.31.19). This section proves (D) in rank one and each rational rank when the valuation is formally monomial on some model (Theorem 3.33.4). It shows why the same proof stops in rank at least 2, and it proves a reduction for rank 2 valuations that are composite with a divisor (Proposition 3.33.9). For the value group $\mathbb{Z}[1/p]$ it shows that the formally monomial hypothesis fails on each model and that each instance has defect, and it reduces (D) to a statement (T) in dimension 2 when the implicit locus is a surface (Theorem 3.33.15). The statement (T) does not follow from the known results on surfaces, and Section 3.37 proves it (Corollary 3.37.22). Finally it reports computations along explicit defect valuations, which reach (D) in each finished case. The section does not solve Problem 3.31.21.

The results come from research note 100, from its referee report, research note 103, and from a check of both, research note 103a. The referee report found one wrong step and one unclear step in the proof of Proposition 3.33.9, an unproved claim on the rank 2 case, and a wrong step in Example 3.33.12, and it settled the open computations of note 100 with a new chart rule. This section applies the eleven fixes of the referee report (see the Status).

We keep the conventions of Section 3.31. So $k$ is algebraically closed of characteristic $p$, $(A, a, \nu)$ is an instance of $\mathrm{PILU}_4$ with $n = \dim A = 4$, $L$ is the fraction field of $A$, $b = a^{1/p} \notin L$, and $\nu$ is a zero dimensional valuation of $L(b)$ with residue field $k$ that dominates $A$. A *model* is a regular local ring $A_1 \subset L$, essentially of finite type over $k$, with fraction field $L$, that contains $A$ and is dominated by $\nu$. For a regular system of parameters $x$ of a model and a boundary $E$, $\Theta_{x,E}(g) = (\theta_i g\ (i \in E),\ \partial_j g\ (j \notin E))$ with $\theta_i = x_i \partial_i$, as in Section 3.31. We say that *$\Theta$ is good* on $(A_1, x, E)$ if $\Theta_{x,E}(a) = (x^\gamma)$ with $\operatorname{supp} \gamma \subseteq E$. By Theorem 3.31.2(3), (D) holds if and only if $\Theta$ is good on some model, for some $x$ and $E$. A parameter $x_j$ with $j \notin E$ is called *free*.

### Motivation

Proposition 3.31.19 proves (D) when $\nu|_L$ has value group $\mathbb{Z}$. Its proof has three steps. First, it finds formal coordinates in which the formal arc of $\nu$ is the line $X' = 0$. Second, it divides the equations $X'_j$ of the arc by a high power of an exceptional parameter, by blowups on an algebraic model. Third, it compares $\Theta$ with the derivatives of $a$ along the arc. The open cases of Problem 3.31.21 are the value groups of rank at least 2, of rational rank at least 2, and the subgroups of $\mathbb{Q}$ that are not discrete, such as $\mathbb{Z}[1/p]$. These are also the classical sources of defect.

This section asks which of the three steps survives in each case. In rank one and rational rank $r$, the arc becomes a formal $r$-dimensional locus, and the second step needs a truncation of power series in $r$ variables. A toric chart with all entries positive makes the truncation work, and the result is Theorem 3.33.4. In rank at least 2 no such chart exists (Lemma 3.33.7). For $\mathbb{Z}[1/p]$ the valuation on the formal locus is never monomial (Proposition 3.33.10), and the second step needs a different tool. When the locus is a surface, point blowups make the maximal ideal principal, and the second step works again. Then the third step needs (T), a form of (D) in dimension 2 for formal power series. This was the open point, and Section 3.37 proves (T).

A reader needs Section 3.31, Sections 3.29 from Definition 3.29.13 on, and the basic facts on toric charts of Volume 7, Section 3.1.

### Two lemmas on coordinates

**Lemma 3.33.1 (formal change of free coordinates).** Let $A_1$ be a model with a regular system of parameters $(y_1, \dots, y_r, X_{r+1}, \dots, X_n)$, let $E = \{1, \dots, r\}$, and let $Z_j = X_j - \varepsilon_j$ with $\varepsilon_j \in (y) k[[y]] \subseteq \widehat{A_1}$. Then $(y, Z)$ is a regular system of parameters of $\widehat{A_1}$, and $\Theta_{(y,Z),E}(a) = \Theta_{(y,X),E}(a) \widehat{A_1}$. If this ideal is $(y^\gamma)$, then $\Theta_{(y,X),E}(a) = y^\gamma A_1$, so $\Theta$ is good on $A_1$.

Lean: none yet

*Proof.* Since $\varepsilon_j \in (y)$, the $Z_j$ together with the $y_l$ generate the maximal ideal of $\widehat{A_1}$, so they are a regular system of parameters. The log module has the basis $dy_l / y_l$ ($l \in E$) and $dX_j$ ($j \notin E$). Since $dZ_j = dX_j - \sum_l \theta_l(\varepsilon_j)\, dy_l / y_l$ with $\theta_l(\varepsilon_j) \in k[[y]]$, the elements $dy_l / y_l$ and $dZ_j$ are also a basis, by a triangular matrix with $1$ on the diagonal. $\Theta_E(a)$ is generated by the coefficients of $da$ in a basis of the log module, and this ideal does not depend on the basis. For the last claim let $I = \Theta_{(y,X),E}(a)$. Since $A_1 \to \widehat{A_1}$ is faithfully flat, $I \widehat{A_1} \cap A_1 = I$ and $y^\gamma \widehat{A_1} \cap A_1 = y^\gamma A_1$. So $y^\gamma \in I$ and $I \subseteq y^\gamma A_1$. $\square$

**Lemma 3.33.2 (positive toric charts).** Let $\gamma \in \mathbb{R}_{>0}^r$ have $\mathbb{Q}$-independent entries, and let $S \subset \mathbb{Z}^r$ be finite with $\gamma \cdot s > 0$ for all $s \in S$. Then there is $M \in GL_r(\mathbb{Z})$ with all entries at least $1$ such that $\gamma' = M^{-1} \gamma$ has positive entries and $M^T s \ge 0$ (entrywise) for all $s \in S$.

Lean: none yet

*Proof.* Cut the positive orthant of $\mathbb{R}^r$ by the hyperplanes $s^\perp$ with $s \in S$, and take a unimodular refinement of this fan [KKMS, Chapter I]. The point $\gamma$ lies in no rational hyperplane, so it lies in the interior of a unique maximal cone $\sigma$. Let $M_0$ be the matrix whose columns are the primitive generators of $\sigma$. Then $\gamma = M_0 \gamma'$ with $\gamma' > 0$, $\det M_0 = \pm 1$, and $M_0^T s \ge 0$, because $\sigma$ lies on the positive side of each $s^\perp$. For the positivity of the entries, choose rational vectors $v_1, \dots, v_r$ in the open positive orthant and in $\sigma$, so close to $\gamma$ that $\gamma$ lies in the interior of $\tau = \operatorname{cone}(v_1, \dots, v_r)$. Cut $\sigma$ by the hyperplanes spanned by the facets of $\tau$, and take a unimodular refinement. Its maximal cone $\sigma'$ that contains $\gamma$ in its interior lies in $\tau$, so its primitive generators are integer vectors in the open positive orthant, and the matrix $M$ of $\sigma'$ has all entries at least $1$. Since $\sigma' \subseteq \sigma$ and $\sigma$ is unimodular, $M = M_0 B$ with $B$ a nonnegative integer matrix, $\det B = \pm 1$. So $M^T s = B^T (M_0^T s) \ge 0$. $\square$

The *toric chart* of $M$ on a model $A_1$ with a regular system of parameters $(x_1, \dots, x_r, X_{r+1}, \dots, X_n)$ is given by $x_i = \prod_l y_l^{M_{il}}$, with the $X_j$ unchanged, localized at the center of $\nu$. Since $M$ is invertible over $\mathbb{Z}$, each $y_l$ is a Laurent monomial in the $x_i$, so the chart is a localization of $A_1[y]$ with fraction field $L$. When $\nu(y_l) = \gamma'_l > 0$ for all $l$, the center is the torus fixed point, and the chart is a model with the regular system of parameters $(y, X)$, as for the charts of Lemma 3.29.15 with $\alpha = 0$. Since $\theta_y = M^T \theta_x$ and $\det M = \pm 1$, $\Theta^{\log}$ of an element of $k[[x]]$ in the coordinates $y$ is the extension of $\Theta^{\log}$ in the coordinates $x$ (Lemma 3.31.9(2)).

### Rank one, each rational rank

**Definition 3.33.3 (formally monomial valuations).** The instance satisfies *(H1)* if there are a model $A_1$ with a regular system of parameters $(x_1, \dots, x_r, X_{r+1}, \dots, X_n)$, $1 \le r \le n$, and a continuous $k$-algebra map $\psi \colon \widehat{A_1} \to k[[x_1, \dots, x_r]]$ with $\psi(x_i) = x_i$, injective on $A_1$, such that $\nu(f) = \mu(\psi(f))$ for $f \in A_1$. Here $\mu$ is the monomial valuation of $k[[x]]$ with weights $\gamma_i = \mu(x_i) \in \mathbb{R}_{>0}$ that are $\mathbb{Q}$-independent: $\mu(\sum_e c_e x^e) = \min\{\gamma \cdot e : c_e \ne 0\}$.

Under (H1) put $\psi_j = \psi(X_j) \in (x) k[[x]]$, $G = \psi(a)$ and $h_j = \psi(\partial_{X_j} a)$, where $\partial$ are the derivations of $A_1$ dual to $dx_i, dX_j$. Then $\Gamma_L = \bigoplus_i \mathbb{Z} \gamma_i$, of rank one and rational rank $r$. The kernel of $\psi$ is the formal locus $X_j = \psi_j(x)$, the *implicit locus* of $\nu$ on $A_1$.

**Theorem 3.33.4 ((D) for formally monomial valuations).** Under (H1), (D) holds. More precisely, there is a model $A_3$ with a regular system of parameters $(y, X'')$, obtained from $A_1$ by a toric chart and blowups in regular centers of codimension 2, such that $\Theta$ is good for $E = \{1, \dots, r\}$, and:

1. if $G \notin k[[x]]^p$, then $\Theta_E(a) = (y^g)$, where $(y^g) = \Theta^{\log}_y(G)$;
2. if $G \in k[[x]]^p$, then $\Theta_E(a) = (\pi^m y^h)$ with $\pi = y_1 \cdots y_r$, where $(y^h)$ is the ideal of the $h_j$, and the generator is $\partial_{X''_{j_0}} a$ for some $j_0$. Then Theorem 3.31.2(2) gives $a - a_0^p = \pi^m y^h w$, where $w$ is a new free parameter that replaces $X''_{j_0}$.

Lean: none yet

*Proof.* *Step 0.* Either $dG \ne 0$ or some $h_j \ne 0$. Indeed, $G(x) = a(x, \psi(x))$, so by the chain rule $\partial_{x_i} G = \psi(\partial_{x_i} a) + \sum_j (\partial_{x_i} \psi_j) h_j$. If all $h_j = 0$ and $dG = 0$, then $\psi(\partial_{x_i} a) = 0$, so $\partial_{x_i} a = 0$ by injectivity, and also $\partial_{X_j} a = 0$. Then $da = 0$ and $a \in L^p$, which is false. In $k[[x]]$, $dG = 0$ if and only if $G \in k[[x]]^p$, since $k$ is perfect.

*Step 1 (the chart).* Let $F$ be the set of the nonzero elements among $\theta_1 G, \dots, \theta_r G, h_{r+1}, \dots, h_n$. For $f = \sum c_e x^e \in F$ the set of exponents has finitely many minimal elements for the product order (Dickson's lemma), and $\mu(f)$ is attained at exactly one exponent $e_f$, since distinct exponents have distinct values. Let $S$ consist of the vectors $e - e_f$ for $e$ minimal and $e \ne e_f$, and of the vectors $\pm(e_{f'} - e_f)$ that have positive value. Take $M$ as in Lemma 3.33.2 and the toric chart $A_2$. In $k[[y]]$, $f = y^{M^T e_f} \sum_e c_e y^{M^T(e - e_f)}$. Each exponent $e$ of $f$ dominates a minimal one, so $M^T(e - e_f) \ge 0$. The map $e \mapsto M^T e$ is injective, and since the entries of $M$ are positive, each exponent in $y$ has finitely many preimages. So the sum is a power series with the constant term $c_{e_f} \ne 0$, and each $f \in F$ is a unit times a monomial. These monomials are totally ordered by divisibility, by the choice of $S$. Hence $\Theta^{\log}_y(G) = (y^g)$ if $dG \ne 0$, and $(h_j)_j = (y^h)$ if some $h_j \ne 0$. The map $\psi$ extends to $\widehat{A_2} = k[[y, X]] \to k[[y]]$, it is injective on $A_2 \subseteq L$, and $\nu = \mu' \circ \psi$ with $\mu'$ monomial of weights $\gamma' = M^{-1} \gamma$, since distinct monomials in $x$ stay distinct monomials in $y$. Put $\pi = y_1 \cdots y_r$. Since all entries of $M$ are at least $1$, $x_i \in \pi k[[y]]$, and $x^e \in \pi^{|e|} k[[y]]$.

*Step 2 (truncation and division).* Fix $m \ge 1$. Let $P_j$ be the sum of the terms of $\psi_j \in k[[x]]$ of total degree at most $m$. It is a polynomial in $x$, so $P_j \in A_2$, and $\psi_j - P_j \in \pi^{m+1} k[[y]]$. Also $X_j - P_j \ne 0$. Blow up $mr$ times the centers $(y_l, \cdot)$, each time in the chart of $y_l$, to reach $X_j - P_j = \pi^m X''_j$. Each step is the blowup of a regular center of codimension 2, and $\nu$ has its center in the chart, because the value of the intermediate quotient is at least $\mu'(\psi_j - P_j) - \mu'(\pi^m) \ge \mu'(\pi) > 0$. Doing this for each $j$ gives a model $A_3$ with the regular system of parameters $(y, X'')$. Let $\varepsilon_j = (\psi_j - P_j) / \pi^m \in \pi k[[y]]$ and $Z_j = X''_j - \varepsilon_j$. Then $X_j - \psi_j = \pi^m Z_j$. By Lemma 3.33.1 it suffices to show that $\Theta_{(y,Z),E}(a)$ is a principal monomial ideal in $y$.

*Step 3 (expansion).* In $\widehat{A_1} = k[[x, X']]$ with $X'_j = X_j - \psi_j$, write $a = \sum_\beta a_\beta(x) X'^\beta$. Then $a_0 = G$, and $a_{e_j} = h_j$, because $\partial / \partial X'_j$ at fixed $x$ is $\partial_{X_j}$. In $\widehat{A_3} = k[[y, Z]]$,
$$a = \sum_\beta a_\beta\, \pi^{m|\beta|} Z^\beta,$$
$$\theta_l a = \theta_l G + \sum_{\beta \ne 0} \pi^{m|\beta|} \bigl(\theta_l a_\beta + m |\beta| a_\beta\bigr) Z^\beta, \qquad \partial_{Z_j} a = \pi^m \Bigl(h_j + \sum_{|\beta| \ge 2} \beta_j a_\beta\, \pi^{m(|\beta| - 1)} Z^{\beta - e_j}\Bigr),$$
with $\theta_l = y_l \partial_{y_l}$ at fixed $Z$. We used $\theta_l \pi = \pi$.

*Case 1: $dG \ne 0$.* Choose $m > \max_l g_l$, so that $\pi^m \in y^g \mathfrak{m}$. Each $\theta_l a$ is $\theta_l G$ plus an element of $\pi^m \widehat{A_3} \subseteq y^g \mathfrak{m}$, and each $\partial_{Z_j} a$ lies in $\pi^m \widehat{A_3}$. Some $\theta_{l_0} G$ is a unit times $y^g$, so $\theta_{l_0} a$ is a unit times $y^g$, and $\Theta = (y^g)$.

*Case 2: $dG = 0$.* Then some $h_{j_0}$ is a unit times $y^h$, and we choose $m > \max_l h_l$. Then $\partial_{Z_{j_0}} a = \pi^m (h_{j_0} + \pi^m \cdot (\dots))$ is a unit times $\pi^m y^h$, and each $\partial_{Z_j} a$ lies in $\pi^m y^h \widehat{A_3}$. Now $\theta_l G = 0$. The terms of $\theta_l a$ with $|\beta| = 1$ are $\pi^m (\theta_l h_j + m h_j) Z_j \in \pi^m y^h \widehat{A_3}$, because $\theta_l$ maps the monomial ideal $(y^h)$ into itself. The terms with $|\beta| \ge 2$ lie in $\pi^{2m} \widehat{A_3} \subseteq \pi^m y^h \widehat{A_3}$. So $\Theta = (\pi^m y^h)$. The generators in the coordinates $(y, X'')$ differ from those in $(y, Z)$ by $\sum_j \theta_l(\varepsilon_j) \partial_{Z_j} a \in \pi^m y^h \widehat{A_3}$, so the generator is $\partial_{X''_{j_0}} a$, a free derivative.

In both cases $\Theta$ is principal and monomial in $y$, with support in $E$. Lemma 3.33.1 and Theorem 3.31.2(2) and (3) give (D). In Case 2 the element $g$ of the proof of Theorem 3.31.2 lies in $\mathfrak{m}$, since the generator comes from a free derivative, and the proof of that theorem gives $a - a_0^p = \pi^m y^h w$ with $w = g$ in place of $X''_{j_0}$. $\square$

**Remark 3.33.5 (special cases).**

1. For $r = 1$, (H1) holds for each $\nu$ with $\nu|_L$ discrete of rank one, by Step 1 of the proof of Proposition 3.31.19. Then $M = (1)$, $\pi = x_1$, and the proof above is the proof of Proposition 3.31.19.
2. For $r = n$ there are no $X_j$, and (H1) says that $\nu$ is monomial in a regular system of parameters of a model. Then only Case 1 occurs, $E$ is the full set, and $a - a_0^p$ is a unit times $y^g$ by Theorem 3.31.2(1). In this case $\nu|_L$ has rational rank $n = \dim A$, so it is an Abhyankar valuation, and by Kuhlmann's generalized stability theorem [Kuh10] it is defectless. So for $r = n$ the instance has no defect, and it is already covered by Theorem 3.29.19, given $\mathrm{ELU}_3$, or directly by Knaf and Kuhlmann [KK05].
3. For $1 < r < n$ the group $\Gamma_L$ is free of rank $r$ and not $p$-divisible, and the extension $L(b) \mid L$ can have defect. The example R0 of Proposition 3.33.17 has $r = 2 < n = 4$ and defect. So Theorem 3.33.4 has content for defect exactly when $r < n$.
4. The proof does not use $\mathrm{ELU}_3$, and the defect plays no role in it.

### Where the proof stops in rank at least 2

The proof of Theorem 3.33.4 needs, in Step 2, an element $P_j$ of a model with $\psi_j - P_j \in \pi^N k[[y]]$. In rank one this comes from the $x$-adic truncation and the inclusion $(x)^N \subseteq (\pi^N)$. The next lemma says that one cannot truncate by polynomials in $y$ instead.

**Lemma 3.33.6 (polynomial truncation).** Let $r \ge 2$ and let $\pi \in k[[y_1, \dots, y_r]]$ be a monomial that is not a unit. Then $k[y] + \pi k[[y]] \ne k[[y]]$.

Lean: none yet

*Proof.* Say $y_1 \mid \pi$. Then $\pi k[[y]] \subseteq y_1 k[[y]]$, and reduction modulo $y_1$ maps $k[y] + \pi k[[y]]$ onto $k[y_2, \dots, y_r]$. This is not all of $k[[y_2, \dots, y_r]]$, since $r \ge 2$. $\square$

So polynomial truncation in $y$ is not available. The lemma does not show that each truncation fails: the image $\psi(A_2)$ is much larger than $k[y]$, since it contains the $\psi_j$ and the inverses of the elements that are units. In the proof the truncation is taken in the $x$-adic sense, and this needs $(x)^N \subseteq (\pi^N)$.

**Lemma 3.33.7 (no positive chart in rank at least 2).** Let $\mu$ be a monomial valuation on $k[[x_1, \dots, x_r]]$ whose weights $\gamma_i$ are $\mathbb{Z}$-independent in an ordered abelian group, and let $x = y^M$ be a toric chart along $\mu$, with $M \ge 0$, $\det M = \pm 1$ and $\gamma' = M^{-1} \gamma > 0$. If $\gamma'_l > N \gamma_i$ for all $N \in \mathbb{N}$, then $M_{il} = 0$. In particular, if some $\gamma_i$ and $\gamma_{i'}$ lie in different archimedean classes, then no chart along $\mu$ has all entries of $M$ positive.

Lean: none yet

*Proof.* $\gamma_i = \sum_l M_{il} \gamma'_l \ge M_{il} \gamma'_l$, since all terms are nonnegative. If $M_{il} \ge 1$, then $\gamma_i \ge \gamma'_l$. For the second claim, say $\gamma_{i'} > N \gamma_i$ for all $N$, and let $S = \sum_l M_{i'l} \ge 1$. Let $l$ be an index with $M_{i'l} \ge 1$ and $\gamma'_l$ largest among these. Then $S \gamma'_l \ge \gamma_{i'} > N S \gamma_i$ for all $N$, so $\gamma'_l > N \gamma_i$ for all $N$, and the first claim gives $M_{il} = 0$. $\square$

Let $M$ be a chart along $\mu$ as in the lemma, let $C = \{l : M_{il} \ge 1 \text{ for all } i\}$ and $\pi_C = \prod_{l \in C} y_l$. Then $(x)^N \subseteq (\pi_C^N)$. Assume that on this chart the elements of $F$ of Step 1 are units times monomials, totally ordered by divisibility. Then Steps 2 and 3 work with $\pi_C$ in place of $\pi$, provided $C \ne \emptyset$ and $\operatorname{supp} g \subseteq C$ in Case 1, or $\operatorname{supp} h \subseteq C$ in Case 2. By Lemma 3.33.7, $C$ contains no parameter of infinitely large value. Note 100 claimed that the argument therefore proves (D) in each rank, except when the generator involves a parameter of infinitely large value. The referee report shows that this claim is not proved, for two reasons. First, it needs the converse of Lemma 3.33.7 in a strong form, a block refinement of Lemma 3.33.2. Second, the case $C = \emptyset$ is not treated, and then $\pi_C = 1$ and the choice $\pi_C^m \in y^g \mathfrak{m}$ is impossible.

**Problem 3.33.8 (block refinement).** Let $\mu$ be as in Lemma 3.33.7, with weights in an ordered group of rank at least 2, and let $S \subset \mathbb{Z}^r$ be finite with $\mu(x^s) > 0$ for $s \in S$. Is there a toric chart along $\mu$ with $M^T s \ge 0$ for $s \in S$ such that $C$ contains each $l$ for which $\gamma'_l$ lies in the least archimedean class? If so, does (D) hold under (H1) with weights of higher rank whenever the generator of $\Theta^{\log}_y(G)$, or of $(h_j)$, involves only parameters of the least class?

Status: open. The difficulty is that the columns of $M$ for the least class must have positive entries in every row, also in the rows of the large weights, and the proof of Lemma 3.33.2 does not give this.

For rank 2 the next proposition takes a different route, along the divisor of the coarsening.

**Proposition 3.33.9 (rank 2, composite with a divisor).** Let $A_1 = k[x_1, \dots, x_4]_{(x)}$ be a model, $a$ a polynomial, and assume that $\nu|_L$ has rank 2 with the rank one coarsening $\nu_1 = \operatorname{ord}_{x_1}$. Let $\bar\nu$ be the induced valuation of $k(x_2, x_3, x_4)$, the residue field of $\nu_1$. Write $a = \sum_i a_i x_1^i$ with $a_i \in k[x_2, x_3, x_4]$, and let $i_0$ be the least $i$ such that ($p \nmid i$ and $a_i \ne 0$) or $d a_i \ne 0$.

1. If $p \nmid i_0$, then (D) holds if $a_{i_0}$ becomes a unit times a monomial on some model of $k(x_2, x_3, x_4)$ along $\bar\nu$. This hypothesis holds, by embedded resolution of surfaces [CJS20, Corollary 0.4].
2. If $p \mid i_0$, then (D) holds if the instance $(k[x_2, x_3, x_4]_{(x)}, a_{i_0}, \bar\nu)$ satisfies (D) in dimension 3.

Lean: none yet

*Proof.* The index $i_0$ exists: otherwise $a = \sum a_{pi} x_1^{pi}$ with $d a_{pi} = 0$, so $a \in L^p$. For $i < i_0$ the summand $a_i x_1^i$ has $p \mid i$ and $d a_i = 0$, so it is the $p$-th power of a polynomial, since $k$ is perfect. Since $\Theta$ does not see $p$-th powers, we may assume $a = x_1^{i_0} (a_{i_0} + x_1 R)$ with $R$ a polynomial. The residue field of $\nu$ is $k$, and it is the residue field of $\bar\nu$, so $\bar\nu$ is zero dimensional.

Let $B'$ be a model of $k(x_2, x_3, x_4)$ along $\bar\nu$ that contains $k[x_2, x_3, x_4]_{(x)}$, with a regular system of parameters $y$ and a boundary $E'$, given by the hypothesis. Let $A' = B'[x_1]_{(\mathfrak{m}_{B'}, x_1)}$. It is a regular local ring, essentially of finite type over $k$, with the regular system of parameters $(y, x_1)$ and fraction field $L$, and it contains $A_1$. The valuation $\nu$ dominates it: an element of $B'$ does not involve $x_1$, so its value under $\nu_1$ is $0$ and its value under $\nu$ is its value under $\bar\nu$, which is nonnegative and positive on $\mathfrak{m}_{B'}$. Also $\nu(x_1) > 0$. So $A'$ is a model. Let $\pi = \prod_{l \in \operatorname{supp} \alpha \cup E'} y_l$, with $\alpha$ as below, and make the chart $x_1 = \pi^N x_1''$. It is a composite of blowups of the regular centers $(y_l, x_1)$ of codimension 2, each in the chart of $y_l$, and $\nu$ has its center there, because $x_1$ and its transforms have values that are infinitely larger than those of the $y_l$. The result is the model $A'' = B'[x_1'']_{(\mathfrak{m}_{B'}, x_1'')}$, and
$$a = x_1''^{\,i_0} \pi^{N i_0} \bigl(a_{i_0} + \pi^N x_1'' R\bigr).$$

(1) Here $a_{i_0} = u y^\alpha$ on $B'$, and we may assume $\operatorname{supp} \alpha \subseteq E'$. Take $E = E' \cup \{x_1''\}$ and $N > \max_l \alpha_l$, so that $\pi^N \in y^\alpha \mathfrak{m}$. The generator $\theta_{x_1''} a = x_1''^{\,i_0} \pi^{N i_0} (i_0 a_{i_0} + \pi^N (\dots))$ is a unit times $x_1''^{\,i_0} \pi^{N i_0} y^\alpha$, since $p \nmid i_0$. The other generators lie in the same ideal, because the $\theta_l$ with $l \in E'$ and the free derivatives map $(y^\alpha)$ and $\pi^N \mathfrak{m}$ into $(y^\alpha)$, and the factor $x_1''^{\,i_0} \pi^{N i_0}$ only adds multiples of the element itself. So $\Theta$ is good. For the last claim of (1), take an embedded resolution of the surface $a_{i_0} = 0$ in $\mathbb{A}^3$ by blowups in regular centers with simple normal crossings total transform [CJS20, Corollary 0.4], as in the proof of Lemma 3.31.14. The local ring at the center of $\bar\nu$ is a model of $k(x_2, x_3, x_4)$ on which $a_{i_0}$ is a unit times a monomial.

(2) Here $i_0 = p i_1$, and (D) in dimension 3 gives $a_{i_0} = \bar c^p + \bar u y^\alpha$ with $\alpha \not\equiv 0$ on some $B'$. Theorem 3.31.2(2) does not give $\operatorname{supp} \alpha \subseteq E'$, so replace $E'$ by $E' \cup \operatorname{supp} \alpha$ (Section 3.36, proof of Corollary 3.36.10). Then $\operatorname{supp} \alpha \subseteq E'$. Put $c = \bar c x_1^{i_1} \in A''$. Then $a - c^p = x_1^{i_0} (\bar u y^\alpha + x_1 R)$, and $x_1^{i_0}$ is a $p$-th power of a monomial, which passes through each $\theta_l$ and each $\partial_j$. By the converse in Theorem 3.31.2(2), $\Theta_E(\bar u y^\alpha) = (y^\alpha)$, and the term $\pi^N x_1'' R$ adds only elements of $y^\alpha \mathfrak{m}$. So $\Theta_E(a) = \Theta_E(a - c^p) = (x_1^{i_0} y^\alpha)$, principal and monomial with support in $E$, and $\Theta$ is good. $\square$

So in the rank 2 case with a divisorial coarsening, only part (2) is conditional, and it needs (D) in dimension 3. Section 3.36 proves (D) in dimension 3 for each valuation with residue field $k$, given the theorem of Cossart's thesis (Theorem 3.36.6). So Proposition 3.33.9 holds without the hypotheses in (1) and (2), and case (2) uses no form of $\mathrm{ELU}_3$ (Corollary 3.36.10). Rank 2 valuations whose coarsening is not divisorial, for example of rational rank 2 or with a value group that is not discrete, are not covered.

### The value group Z[1/p]

**Proposition 3.33.10 (formally monomial valuations have finitely generated value groups).** If (H1) holds on some model, with the weights in any ordered abelian group, then $\Gamma_L = \bigoplus_i \mathbb{Z} \gamma_i$ is finitely generated. So if $\Gamma_L$ is not finitely generated, for example $\Gamma_L = \mathbb{Z}[1/p]$, then (H1) fails on each model.

Lean: none yet

*Proof.* $\nu(A_1 \setminus 0) = \mu(\psi(A_1 \setminus 0)) \subseteq \bigoplus_i \mathbb{Z}_{\ge 0} \gamma_i$, and $\Gamma_L$ is generated by $\nu(A_1 \setminus 0)$. It contains each $\gamma_i = \nu(x_i)$. $\square$

**Proposition 3.33.11 ($p$-divisible value groups give defect).** Let $\Gamma_L$ be $p$-divisible, for example $\mathbb{Z}[1/p]$, and let the residue field of $\nu|_L$ be $k$. Then for each $a \in A$ with $a \notin L^p$, the extension of $\nu|_L$ to $L(a^{1/p})$ is immediate and has defect $p$.

Lean: none yet

*Proof.* The extension is unique, since $L(b) \mid L$ is purely inseparable. $\Gamma_{L(b)} \subseteq \frac{1}{p} \Gamma_L = \Gamma_L$, since $p \nu(f) = \nu(f^p)$ and $f^p \in L$. The residue field is $k$, which is algebraically closed. So $e = f = 1$, and the defect is $[L(b) : L] = p$. $\square$

The hypothesis on the residue field is needed: a valuation centered at a closed point of a model can have a residue field of positive transcendence degree, and if that field is not perfect, then $f = p$ is possible and there is no defect. In this section $\nu$ is zero dimensional with residue field $k$, so the hypothesis holds.

So for $\mathbb{Z}[1/p]$ each instance has defect, and Problem 3.31.21 is the full statement (D) there. A Hahn series embedding makes this explicit. Let $K = k((t^{\mathbb{Z}[1/p]}))$ be the field of Hahn series with exponents in $\mathbb{Z}[1/p]$ [Kap42]. It is perfect, since $(\sum c_e t^e)^{1/p} = \sum c_e^{1/p} t^{e/p}$. So each $k$-embedding $\varphi \colon L \to K$ extends to $L(b)$ by $b \mapsto \varphi(a)^{1/p}$, and $\nu = \operatorname{ord}_t \circ \varphi$ is the unique extension. Unlike the examples of Proposition 3.31.20(5), no special choice of $w$ is needed to make $\varphi(a)$ a $p$-th power.

**Example 3.33.12 (a base valuation with value group $\mathbb{Z}[1/p]$).** Put $\varphi(x) = t$ and $\varphi(y) = Y = \sum_{i \ge 1} t^{i + p^{-i}}$.

1. $Y$ is transcendental over $k((t))$. Kedlaya (Proc. Amer. Math. Soc. 129 (2001), Theorems 6 and 8) shows that the support of a series that is algebraic over $k((t))$ lies in a set
$$S_{a,b,c} = \Bigl\{\tfrac{1}{a}\bigl(n - \textstyle\sum_{j \ge 1} b_j p^{-j}\bigr) : n \ge -b,\ b_j \in \{0, \dots, p-1\},\ \textstyle\sum_j b_j \le c\Bigr\}.$$
Write $a = a' p^e$ with $p \nmid a'$ and $a' < p^{\ell}$. If $a(i + p^{-i}) = n - \sum_j b_j p^{-j}$, then $\sum_j b_j p^{-j}$ is the fractional part of $-a' p^{e-i}$. For $s = i - e > \ell$ this is $(p^s - a') p^{-s}$. Since $p^s - a' > p^s - p^\ell$, the top $s - \ell$ digits of $p^s - a'$ in base $p$ are all $p - 1$, so the digit sum is at least $(i - e - \ell)(p - 1)$. So for each $(a, b, c)$ only finitely many exponents of $Y$ lie in $S_{a,b,c}$, and $Y$ is not algebraic.
2. $\Gamma_{k(x,y)} = \mathbb{Z}[1/p]$. The values lie in $\mathbb{Z}[1/p]$ and contain $1$. If the group were discrete, the completion of $k(x, y)$ would be a field $k((s))$, finite over $k((t))$, and $Y$ would be algebraic over $k((t))$. The groups between $\mathbb{Z}$ and $\mathbb{Z}[1/p]$ correspond to the subgroups of the Prüfer group $\mathbb{Z}[1/p] / \mathbb{Z}$, so they are the groups $p^{-j} \mathbb{Z}$ and $\mathbb{Z}[1/p]$ itself. A group that is not discrete is $\mathbb{Z}[1/p]$.
3. Choose $Z, W \in \mathbb{F}_p[[t]]$ that are algebraically independent over the countable field $\mathbb{F}_p(t, Y)$, and put $\varphi(z) = Z$ and $\varphi(w) = W$. The fields $k$ and $\mathbb{F}_p((t^{\mathbb{Z}[1/p]}))$ are linearly disjoint over $\mathbb{F}_p$ inside $K$, as one sees by comparing coefficients. So $Z$ and $W$ stay algebraically independent over $k(t, Y)$, and $\varphi$ is injective on $L = k(x, y, z, w)$. Then $\Gamma_L = \mathbb{Z}[1/p]$, and by Proposition 3.33.11 each $a \in k[x, y, z, w] \setminus L^p$ gives an instance with defect.

The argument of note 100 for the choice of $Z$ and $W$ counted the field generated by $t$, $Y$ and the coefficients. That field is not countable when $k$ is not, and part (3) is the repair.

### The implicit locus of dimension 2

**Definition 3.33.13 ((H2), implicit locus of dimension 2).** The instance satisfies *(H2)* if there are a model $A_1$ with a regular system of parameters $(x_1, x_2, X_3, X_4)$ and a continuous map $\psi \colon \widehat{A_1} \to k[[x_1, x_2]]$ with $\psi(x_i) = x_i$, injective on $A_1$, such that $\nu = \hat\mu \circ \psi$ on $A_1$. Here $\hat\mu$ is a valuation of $\operatorname{Frac} k[[x_1, x_2]]$ with residue field $k$, centered at the maximal ideal, that is not composite with a formal curve.

In the classification of valuations on $k[[x_1, x_2]]$ [Spi90], the valuations with residue field $k$ that remain are of three kinds: the irrational ones (rank one, rational rank 2), the infinitely singular ones (rank one, value group a subgroup of $\mathbb{Q}$ that is not finitely generated), and the exceptional curve valuations (rank 2, composite with an exceptional divisor, value group $\mathbb{Z}^2$ with the lexicographic order). A valuation of the fraction field that is discrete of rank one has a residue field of transcendence degree 1, so none occurs. In Example 3.33.12, (H2) holds on $A = k[x, y, z, w]_{(x,y,z,w)}$ itself, with $\psi_3 = Z(x)$ and $\psi_4 = W(x)$, and $\hat\mu$ is infinitely singular. Indeed, $k[[x, y]] \to K$, $x \mapsto t$, $y \mapsto Y$ is injective: otherwise its image would be a complete local domain of dimension one, with a fraction field finite over $k((t))$, and $Y$ would be algebraic.

We use the following standard fact.

(S2) Along a valuation $\hat\mu$ as in (H2), each nonzero $f \in k[[x_1, x_2]]$ becomes a unit times a monomial in the exceptional parameters at the center after finitely many point blowups [Spi90]. Reason: the strict transform of each branch of $f = 0$ leaves the center after finitely many steps, since $\hat\mu$ is not composite with that branch.

Let $B_0 = k[x_1, x_2]_{(x)}$, and let $B_0 \subset B_1 \subset \dots$ be the local rings of the point blowups along $\hat\mu|_{k(x_1, x_2)}$. Let $E_n$ be the set of exceptional parameters at the center (one or two), and let $u$ be a regular system of parameters of $B_n$ that contains $E_n$. Then $\mathfrak{m}_{B_0} B_n = (\pi)$ with $\pi = u^c$ a monomial in $E_n$, and $c_l \ge 1$ for each $l \in E_n$, since each exceptional curve lies over the origin. Let $A_{1,n}$ be the local ring at the center of $\nu$ of the corresponding blowups of $A_1$, with the centers $V(x_1, x_2)$ and their transforms, regular of codimension 2. It has the regular system of parameters $(u, X_3, X_4)$, and $\psi$ extends with $X_j \mapsto \psi_j$.

**Problem 3.33.14 (the statement (T)).** Let $\hat\mu$ be as in (H2), and let $G \in k[[x_1, x_2]]$ with $dG \ne 0$. Is there an $n$ with $\Theta_{u, E_n}(G) = (u^g)$ and $\operatorname{supp} g \subseteq E_n$ on $\widehat{B_n}$?

Status: solved, with a positive answer (Section 3.37, Corollary 3.37.22). Theorem 3.33.15(3) gives (T) for the irrational and the exceptional curve valuations. The open case was an infinitely singular $\hat\mu$, which is the case of the value group $\mathbb{Z}[1/p]$, and Section 3.37 proves (T) for each $\hat\mu$ of rank one, irrational and infinitely singular alike (Theorem 3.37.21). By Theorem 3.31.2(2) in dimension 2, (T) says that $G$ becomes, modulo $p$-th powers, a unit times a monomial in the exceptional parameters, or such a monomial times a free parameter, after point blowups only. The computations of Proposition 3.33.17 (family Q1) are of this kind, and there (T) and (D) always held [C]. Section 3.37 does not use this normal form, and it proves (T) by the foliation $\ker dG$ and the normal form theorem of Giraud.

**Theorem 3.33.15 ((D) when the implicit locus is a surface).** Assume (H2), and let $G = \psi(a)$.

1. If $G \in k[[x_1, x_2]]^p$, then (D) holds.
2. If $G \notin k[[x_1, x_2]]^p$ and (T) holds for $G$, then (D) holds.
3. (T) holds if $\hat\mu$ is irrational or an exceptional curve valuation. So in these cases (D) holds.

Lean: none yet

*Proof.* The proof is that of Theorem 3.33.4, with the point blowups $B_n$ in place of the positive toric chart and $\pi = u^c$ in place of $y_1 \cdots y_r$. Step 0 is the same. For the truncation, let $P_j$ be the part of degree at most $m$ of $\psi_j \in k[[x_1, x_2]]$. Then $\psi_j - P_j \in \mathfrak{m}_{B_0}^{m+1} k[[x]] \subseteq \pi^{m+1} \widehat{B_n}$. This is the point where dimension 2 matters: $\mathfrak{m}_{B_0} B_n$ is principal on each point blowup, so the $x$-adic truncation is a $\pi$-adic one. The division $X_j - P_j = \pi^m X''_j$, the formal coordinates $Z_j$ and the expansion are as before, with $E = E_n$. For a parameter $u_l \notin E_n$ one has $\partial_{u_l} \pi = 0$, so $\partial_{u_l} a = \partial_{u_l} G + \pi^m (\dots)$, and for $l \in E_n$, $\theta_l a = \theta_l G + \pi^m (\dots)$.

(1) Here the ideal $(h_3, h_4)$ of $k[[x_1, x_2]]$ is not zero, by Step 0. By (S2), on some $B_n$ each nonzero $h_j$ is a unit times a monomial in $E_n$. If $E_n$ has two elements and the two monomials are not comparable, further point blowups at the corner are toric, and they make the monomials comparable when their values differ. When the values are equal, the Euclid algorithm on the values of $u_1, u_2$ ends at a free point, where $E$ has one element and all monomials in $E$ are comparable. So $(h_j) = (u^h)$ with $\operatorname{supp} h \subseteq E_n$, and Case 2 of Theorem 3.33.4, with $\pi^m \in u^h \mathfrak{m}$, gives $\Theta = (\pi^m u^h)$.

(2) Case 1 of Theorem 3.33.4, with $\Theta_{E_n}(G) = (u^g)$ and $\pi^m \in u^g \mathfrak{m}$, gives $\Theta = (u^g)$.

(3) After finitely many point blowups along an irrational or an exceptional curve valuation, the center stays at the corner of two exceptional curves, and $\hat\mu$ is monomial in $(u_1, u_2)$ with $\mathbb{Z}$-independent weights [Spi90]. All further point blowups are toric charts whose centers are strata of $E$, and they keep $\Theta^{\log}$ (Lemma 3.31.9(3)). Step 1 of Theorem 3.33.4 with $r = 2$ makes $\Theta^{\log}(G)$ principal and monomial. In the rank 2 case the chart of Step 1 has nonnegative entries and is a composite of point blowups at the corner; positive entries are not needed, since $\pi$ comes from the point blowups. $\square$

For infinitely singular $\hat\mu$ the obstacle is the residual ideal of Proposition 3.31.15, one dimension lower. At a free point the boundary has one element, and the next point blowup has a center that is not a stratum of $E$, so $\Theta$ changes by the factor of Lemma 3.31.9(3). Section 3.37 removes this obstacle: the residual ideal is the singular ideal of the foliation $\ker dG$ for the boundary, and it becomes $(1)$ along each valuation of rank one (Theorem 3.37.21). So (D) holds under (H2) (Corollary 3.37.22).

When the implicit locus has dimension 3 or 4 (family Q2 below), neither theorem applies. In dimension 3 the same proof works if $\mathfrak{m}_{B_0} B_n$ is principal and the formal forms of (D) and of $\mathrm{ELU}$ hold in dimension 3, which is open. Section 3.36 proves the algebraic form of (D) in dimension 3, given Cossart's thesis, but the formal form over $k[[x_1, x_2, x_3]]$ stays open. When the implicit prime ideal is $0$ on each model, the problem is the full problem. In the language of the implicit prime ideals of Herrera Govantes, Olalla Acosta, Spivakovsky and Teissier (Proc. London Math. Soc. 105 (2012)), (H1) and (H2) say that the implicit prime ideal of rank one has dimension $r$, and that $\hat\mu$ is monomial on the quotient (H1) or lives on a surface (H2).

### Why the results on surfaces do not give (T)

Let $X = V(z^p - G)$ over $k[[x_1, x_2]]$. A point blowup of the base at a point of order $p$ of $X$ is the blowup of $X$ at that point, since the origin of the $z$-chart is not on the strict transform. A curve center $V(z - c, \ell)$ of $X$ corresponds on the base to the move $G \mapsto (G - c^p) / \ell^p$. $\Theta$ is compatible with this move: $\Theta(G - c^p) = \Theta(G)$, and $\theta_\ell(\ell^{-p} f) = \ell^{-p} \theta_\ell f$ in characteristic $p$. So (T) is a log form of a monomialization of $X$ along $\hat\mu$ modulo $p$-th powers, with base point blowups only. The referee report checked the following sources, and none of them gives (T).

- Abhyankar [Abh56s] and Cossart, Jannsen and Saito [CJS20] resolve surfaces, the latter for excellent schemes of dimension at most 2. A resolution of $X$ gives a regular model of $L(b)$, which is weaker than (D) (see the remark after Problem 3.33.19). Their centers include curves that are not of the form above, and they do not give the monomial form of $G$ in exceptional parameters. Temkin [Tem13] gives inseparable local uniformization, also without the monomial form.
- Hauser and Wagner [HW14], Theorems 1(ii) and 2(ii): for $x^p + F(y, z) = 0$ with $F$ a polynomial, finitely many point blowups make $F$ monomial modulo $p$-th powers at each point of order $p$. This is the closest positive result. But "monomial" means a unit times $y^\alpha z^\beta$ in some coordinates, not in exceptional parameters, and $F$ is a polynomial, not a power series.
- Hauser and Perlega [HP19a] give an example in 5 variables in which point blowups make the residual order go to infinity. It is not in dimension 2. A later account [HP24] lists the terminal cases in dimension 2: the monomial case and the small residual case $F = y^{k p^e} g$ with $0 < \operatorname{ord} g < p^e$. The final form of these statements was not checked [U].
- Cutkosky [Cut15] gives an extension with value group $\mathbb{Z}[1/p]$ of rank one and defect $p^2$ for which local and weak local monomialization fail. The extension is finite and separable, so it is not a counterexample to (T). It shows that a proof of (T) must use that our extension is purely inseparable.
- Cutkosky and Piltant [CP04, Theorem 7.38] show that strong monomialization fails for a tower of two Artin-Schreier defect extensions. The paper arXiv:1508.06983 shows that the first of them is dependent, and [Cut24] treats a tower of independent ones. Cutkosky (Comm. Algebra 44 (2016), arXiv:1508.03362) proves monomialization for defectless extensions of two dimensional excellent local rings, which does not apply, since each instance here has defect (Proposition 3.33.11). Cutkosky (Algebra Number Theory 11 (2017), arXiv:1701.01074) has a purely inseparable example, but about the graded rings along the valuation. Cutkosky and Mourtada [CM17] show that defect is the only obstruction to their argument, so again our case is the excluded one.

No paper on local monomialization of purely inseparable defect extensions in dimension 2 was found. The referee report also gives a sketch: if along $\hat\mu$ the centers stay at points of order $p$ of $X$ and the monomial case of Hauser and Wagner is reached, then (T) follows, because later log blowups keep $\Theta^{\log}$ good, a coordinate curve that is not exceptional leaves the center after finitely many blowups, and the jump of the exponent at a free point gives the case "$g \in \mathfrak{m}$" of Theorem 3.31.2(2). This sketch is not written out [C], and it does not cover the points of order less than $p$ along $\hat\mu$ or the small residual case, where the resolution of $X$ uses curve centers that are not vertical and the valuation can follow the $z$-chart. Section 3.37 does not use this sketch. It proves (T) by the foliation $\ker dG$ and the normal form theorem of Giraud (Theorem 3.37.21).

### A wild coordinate in rational rank 2

**Example 3.33.16 (toric charts cannot make a coordinate formal).** Let $p = 2$, $\varphi(x) = t$ and $\varphi(y) = t^{\sqrt{2}}$, so $\Gamma \supseteq \mathbb{Z} + \mathbb{Z}\sqrt{2}$. Let $\varphi(z) = \sum_n t^{a_n + b_n \sqrt{2}}$ for the lattice vectors $e_n = (a_n, b_n) = (2, -1), (5, -2), (10, -5), (21, -12), (46, -29), \dots$, whose directions come from the convergents of $\sqrt{2}$ and converge to the irrational ray of $(\sqrt{2}, -1)$, with positive values $a_n + b_n \sqrt{2}$. Then for no toric chart $(x, y) = u^M$ along $\nu$ is $\varphi(z)$ a power series in $u$. Indeed, that would need $M^T e_n \ge 0$ for all $n$, so all $e_n$ would lie in the dual cone $\sigma^\vee$ of the chart, a closed rational cone inside the half plane $\{e : e_1 + e_2 \sqrt{2} \ge 0\}$. Being closed, $\sigma^\vee$ contains the limit ray of $(\sqrt{2}, -1)$, which lies on the boundary line of the half plane. A ray of a cone that lies on the boundary line of a half plane containing the cone is an edge of the cone. The edges of a rational cone are rational, and this ray is not. Whether (H1) fails on each model in this example is open, since a model can use changes of $x$ and $y$ that are not monomial.

### Computations

**Proposition 3.33.17 (checks by computation).** The following are exact computations [C]. The programs of note 100 are in `lab100/` and those of the referee report in `lab103/`. All use fixed seeds and plain Python. A valuation is given as $\nu = \operatorname{ord}_t \circ \varphi$ with $\varphi$ into a field of Hahn series over $\mathbb{F}_p$, truncated with a tracked precision, with exact exponents in $\mathbb{Q}$ or in $\mathbb{Z} + \mathbb{Z}\sqrt{2}$. At each model the programs compute $\Theta_E(a)$, $\rho$, and all sets $E'$ of parameters for which $\Theta_{E'}$ is good. When one exists, they build $c$ and $y$ by the proof of Theorem 3.31.2(2) and check the identity $a - c^p = u y^\alpha$ exactly.

1. *The chart rule of note 100.* Let $i$ be the parameter of least value. For each other parameter put $x_j = x_i^{q} (x'_j + \lambda)$, with $q = \lfloor \nu(x_j) / \nu(x_i) \rfloor$ and $\lambda$ the constant term of $\varphi(x_j) / \varphi(x_i)^q$. This is a toric chart of determinant 1 followed by a translation. The boundary is updated as in Lemma 3.31.9(3). For rank 2 the parameter $w$ is kept at an infinitely large value. The table gives the models along which $\rho$ was computed for the exceptional boundary, and the end form. In all examples $p = 2$ unless stated.

| Example | $\Gamma$ and setting | $a$ | $\rho$ along the models | $\Theta$ good at | end form |
|---|---|---|---|---|---|
| Z1 | $\mathbb{Z}[1/2]$, $z, w \in k[[t]]$ | $x y^2 + z^2 w$ | 2, 0 | $m = 1$, $E' = \{x\}$ | unit, $\alpha = (3,0,0,0)$ |
| Z2 ($p = 3$) | $\mathbb{Z}[1/3]$, $z, w \in k[[t]]$ | $x y^3 + z^3 w$ | 3, 0 | $m = 1$ | unit, $\alpha = (4,0,0,0)$ |
| Z3 | $\mathbb{Z}[1/2]$, supports of $z, w$ in $\frac14\mathbb{Z}$, $\frac12\mathbb{Z}$ | $x y^2 + z^2 w$ | 2, 0 | $m = 1$ | unit, $\alpha = (3,0,0,0)$ |
| Z4 | as Z3 | random, 5 terms | 1, 0 | $m = 1$ | $\alpha = (2,1,0,0)$ |
| Z5 ($p = 3$) | as Z2 | $x y^3 + z^3 w + x y z w$ | 3, 0 | $m = 1$ | unit, $\alpha = (4,0,0,0)$ |
| Z6 | $\mathbb{Z}[1/2]$, $\varphi(a) = R^2$, $\nu(w) = 4$ | $x y^2 + z^2 w$ | 2, 2, 0 | $m = 2$, $E' = \{y'\}$ | $\alpha = (1,8,0,0)$ |
| Z7 ($p = 3$) | $\mathbb{Z}[1/3]$, $\nu(w) = 14/3$ | $x y^3 + z^3 w$ | 3, 3, 0 | $m = 2$ | $\alpha = (1,15,0,0)$ |
| R0 | $\mathbb{Z} + \mathbb{Z}\sqrt2$, (H1) holds | $x y^2 + z^2 w$ | 2, 2, 2, 2, 0 | $m = 4$, $E' = \{x', y'\}$ | $\alpha = (24,69,0,1)$ |
| R1 | $\mathbb{Z} + \mathbb{Z}\sqrt2$, $z, w$ random | $x y^2 + z^2 w$ | 2, 0 | $m = 1$ | $\alpha = (3,0,0,1)$ |
| R2 | $\mathbb{Z} + \mathbb{Z}\sqrt2$, $z$ of Example 3.33.16 | $x y^2 + z^2 w$ | 2, 1, 0 | $m = 2$, $E' = \{y', z'\}$ | $\alpha = (1,13,5,0)$ |
| L1 A | rank 2, $w$ infinitely large | $x y^2 + z^2 w + y w$ | 1, 1, 1 | $m = 2$, $E' = \{y'\}$ | $\alpha = (0,6,0,1)$ |
| L1 B | rank 2 | $x y^2 + z^2 + y^2 z w^2 + x w^2$ | 2, 2, 0 | $m = 2$ | $\alpha = (1,8,0,0)$ |
| L1 C | rank 2 | $y^2 z + x + x^3 w^2$ | 0 | $m = 0$ | $\alpha = (1,0,0,0)$ |

In R0 the values at $m = 4$ are $17 - 12\sqrt2$, $5\sqrt2 - 7$ and so on: the charts follow the continued fraction of $\sqrt2$, as in the proof of Theorem 3.33.4. In L1 A, $\rho$ stays $1$ for the exceptional boundary, but $\Theta_{E'}$ is good for a smaller set $E'$.

2. *Random instances.* The families are Q1 ($\mathbb{Z}[1/p]$, $z, w \in k[[t]]$ random, implicit locus of dimension 2, so Theorem 3.33.15 applies), Q2 (supports of $z, w$ in $p^{-2}\mathbb{Z}$, implicit locus of dimension at least 3), S1 ($\mathbb{Z} + \mathbb{Z}\sqrt2$, $z, w$ random with lattice supports) and S2 ($z$ as in Example 3.33.16, $w$ random), with $p \in \{2, 3\}$. The parameter $K = 0$ gives a random $a$ with 2 to 6 terms of degree at most $2p$, and $K > 0$ gives a deep instance $a = A_0(x, y, z) + z^p w$ in which $\varphi(a)$ agrees with a $p$-th power on its first $K$ terms. The limits were 40 charts, 20000 terms, precision 7 in $t$, and 60 s of total time per instance. Note 100 described the time limit as 60 s between charts, which was wrong.

| Family | $p$ | $K$ | instances | (D) at $m = 0, 1, 2, 3$ | stopped by precision | stopped by a limit |
|---|---|---|---|---|---|---|
| Q1 | 2 | 0 | 25 | 6, 10, 8, 0 | 1 | 0 |
| Q1 | 2 | 2 | 22 | 10, 8, 4, 0 | 0 | 0 |
| Q1 | 2 | 4 | 25 | 10, 12, 2, 0 | 1 | 0 |
| Q1 | 3 | 0 | 25 | 3, 10, 11, 0 | 1 | 0 |
| Q1 | 3 | 2 | 5 | 1, 2, 1, 1 | 0 | 0 |
| Q2 | 2 | 0 | 10 | 1, 4, 5, 0 | 0 | 0 |
| Q2 | 2 | 2 | 10 | 1, 4, 5, 0 | 0 | 0 |
| Q2 | 3 | 0 | 5 | 0, 1, 2, 2 | 0 | 0 |
| S1 | 2 | 0 | 10 | 4, 1, 2, 0 | 0 | 3 |
| S1 | 3 | 0 | 7 | 2, 2, 0, 0 | 0 | 3 |
| S2 | 2 | 0 | 7 | 3, 0, 3, 0 | 0 | 1 |
| S2 | 3 | 0 | 10 | 2, 2, 2, 1 | 0 | 3 |
| total | | | 161 | 148 | 3 | 10 |

3. *Rule B and the 13 reruns.* The referee report reran the 13 stopped instances. In rank 2 the old rule only divides by the parameter of least value, so it never compares two other parameters of equal value. The referee report first tried a rule A, which computes the integer relations among the values by an exact LLL reduction and makes a chart for a relation of least norm. It reached (D) on the three precision stops, with the same $m$ at precision 7 and at precision 20, but in rank 2 it is again a Jacobi and Perron step and fails in general (in S1, $p = 2$, seed 0, the values went to 0 along the continued fraction of $\sqrt2$, with degree 19087 at $m = 11$). *Rule B* (basis pair) fixes two coordinates $x_a, x_b$ with $\mathbb{Q}$-independent values; in the families S these are $x_0 = t$ and $x_1 = t^{\sqrt2}$. One step is the following. If some other $x_j$ has value $m' \nu(x_a) + n' \nu(x_b)$ with integers $m', n' \ge 0$, make the *direct chart* $x_j = x_a^{m'} x_b^{n'} (x'_j + \lambda)$, where $\lambda \ne 0$ is the leading coefficient of the quotient. Otherwise make one *Euclid step* on the pair: divide the larger of $x_a, x_b$ by the $q$-th power of the smaller, with $q = \lfloor \nu(x_{\rm large}) / \nu(x_{\rm small}) \rfloor$. Both moves are toric charts of determinant 1, composites of blowups of regular centers of codimension 2 along $\nu$, followed by a translation, and the boundary is updated as in Lemma 3.31.9(3). The Q1 rows use rule A and the S rows rule B.

| Instance | stop in note 100 | rule | (D) at | $E'$ | case, $\alpha$ | time |
|---|---|---|---|---|---|---|
| Q1 $p=2$ seed 9 $K=0$ | precision | A | $m = 3$ | $\{0, 1\}$ | unit, $(6,3,0,0)$ | 23 s |
| Q1 $p=2$ seed 10 $K=4$ | precision | A | $m = 1$ | $\{0\}$ | $g \in \mathfrak{m}$, $(2,0,0,1)$ | 7 s |
| Q1 $p=3$ seed 12 $K=0$ | precision | A | $m = 4$ | $\{1\}$ | $g \in \mathfrak{m}$, $(0,48,0,1)$ | 133 s |
| S1 $p=2$ seed 0 | limit | B | $m = 4$ | $\{0, 1\}$ | unit, $(11,28,0,0)$ | 0.2 s |
| S1 $p=2$ seed 4 | limit | B | $m = 4$ | $\{0, 1\}$ | unit, $(10,21,0,0)$ | 0.4 s |
| S1 $p=2$ seed 5 | limit | B | $m = 3$ | $\{0, 1\}$ | $g \in \mathfrak{m}$, $(4,2,1,0)$ | 0.1 s |
| S1 $p=3$ seed 2 | limit | B | $m = 4$ | $\{0, 1\}$ | unit, $(11,23,0,0)$ | 0.6 s |
| S1 $p=3$ seed 4 | limit | B | $m = 4$ | $\{0, 1\}$ | $g \in \mathfrak{m}$, $(9,18,1,0)$ | 1.3 s |
| S1 $p=3$ seed 6 | limit | B | $m = 3$ | $\{0, 1\}$ | unit, $(11,8,0,0)$ | 0.2 s |
| S2 $p=2$ seed 0 | limit | B | $m = 4$ | $\{0, 1\}$ | unit, $(5,7,0,0)$ | 0.6 s |
| S2 $p=3$ seed 2 | limit | B | $m = 3$ | $\{0, 1\}$ | unit, $(8,22,0,0)$ | 0.3 s |
| S2 $p=3$ seed 6 | limit | B | $m = 4$ | $\{0, 1\}$ | unit, $(12,29,0,0)$ | 0.4 s |
| S2 $p=3$ seed 7 | limit | B | $m = 8$ | $\{0, 1\}$ | unit, $(33,13,0,0)$ | 0.4 s |

Lean: none yet

In all 13 instances (D) is reached, with $E'$ inside the exceptional boundary, and the identity $a - c^p = u y^\alpha$ was checked exactly. In the S cases the end form is a monomial in the two basis coordinates. In S2, $p = 3$, seed 7 the wild coordinate $z$ is translated four times, at the values $\nu(x_0) + \nu(x_1)$, $2\nu(x_0) + 3\nu(x_1)$, $2\nu(x_0) + \nu(x_1)$ and $4\nu(x_0) + \nu(x_1)$, before (D) at $m = 8$. So the stops of note 100 came from its chart rule and from its time limit. With the 13 reruns, (D) is reached in all 161 random instances and in all 13 named examples. The examples do not separate the proved cases (Theorems 3.33.4 and 3.33.15(1), (3)) from the open ones: generic $a$ are easy, and a counterexample, if it exists, must be arranged so that the residual ideal of Proposition 3.31.15 never becomes $(1)$.

**Lemma 3.33.18 (Euclid steps on a basis pair).** Let $v_a, v_b > 0$ be $\mathbb{Q}$-independent real numbers, and let $g > 0$ be an element of $\mathbb{Z} v_a + \mathbb{Z} v_b$. After finitely many Euclid steps on the pair, with the new values $v'_a, v'_b$, we have $g \in \mathbb{N} v'_a + \mathbb{N} v'_b$.

Lean: none yet

*Proof.* Identify $\mathbb{Z} v_a + \mathbb{Z} v_b$ with $\mathbb{Z}^2$, let $\varphi \colon \mathbb{R}^2 \to \mathbb{R}$ be the linear map with $\varphi(e_1) = v_a$ and $\varphi(e_2) = v_b$, and let $H = \{\varphi > 0\}$. A Euclid step replaces the basis $(w_{\rm large}, w_{\rm small})$ of $\mathbb{Z}^2$ by $(w_{\rm large} - q w_{\rm small}, w_{\rm small})$. The new value lies in $(0, \varphi(w_{\rm small}))$, since the ratio is irrational, so the new basis lies in $H$. The cones $C_n = \mathbb{R}_{\ge 0} w_1 + \mathbb{R}_{\ge 0} w_2$ increase, since the old vector is $q w_{\rm small} + w_{\rm new}$. The values tend to $0$, as in the continued fraction algorithm, so the vectors are distinct lattice vectors, their norms tend to infinity, and their directions accumulate on the boundary line of $H$. The two directions cannot both be near the same boundary ray, because then $C_n$ would be a thin cone near that ray and could not contain $C_0$. So the union of the $C_n$ is $H$. Hence $g$ lies in some $C_n$, and its coordinates in the basis $(w_1, w_2)$ of $\mathbb{Z}^2$ are integers, so they are nonnegative integers. $\square$

So each coordinate needs only finitely many Euclid steps before its direct chart. After the translation of a direct chart, the new coordinate $x'_j$ has a new value, and the lemma says nothing about it.

**Problem 3.33.19 (does rule B stop?).** Let $\nu$ have rank one and rational rank 2, and let $x_a, x_b$ be coordinates whose values generate $\Gamma_L$. Does rule B, applied to an instance $(A, a, \nu)$, reach a model on which $\Theta$ is good after finitely many steps?

Status: open. A positive answer for all instances of rational rank 2 would give (D) for them. The question is (D) itself for these valuations, with a fixed rule, and Lemma 3.33.18 controls only one coordinate at a time.

A counterexample to (D) would have the following consequences. The loop of Section 3.29 would never stop for that instance, Problem 3.29.23 would have a negative answer, and by Theorem 3.31.2, $\rho > 0$ at the center of $\nu$ on each model and for each boundary. It would not disprove $\mathrm{PILU}_4$ or resolution in dimension 4, since (D) is sufficient for $\mathrm{PILU}_4$ (Proposition 3.29.22) and is not known to be necessary. By the results of this section and of Section 3.31, such a counterexample must have a value group that is not $\mathbb{Z}$, no formally monomial model if it has rank one, an instance that does not satisfy (H2), by Corollary 3.37.22, and in rank 2 with a divisorial coarsening, a failure of (D) in dimension 3, which Theorem 3.36.6 excludes given Cossart's thesis.

### What is open

1. Problem 3.33.14, the statement (T) for infinitely singular valuations on $k[[x_1, x_2]]$. By Theorem 3.33.15 it gives (D) for the value group $\mathbb{Z}[1/p]$ when the implicit locus is a surface. Section 3.37 proves it (Theorem 3.37.21 and Corollary 3.37.22), so this item is closed.
2. (D) for the value group $\mathbb{Z}[1/p]$ when the implicit locus has dimension 3 or 4.
3. Problem 3.33.8, the block refinement, and the rank 2 cases with a coarsening that is not divisorial.
4. (D) in dimension 3 for the valuations whose center leaves the locus of multiplicity $p$. Section 3.36 proves it for each valuation, given the theorem of Cossart's thesis (Theorem 3.36.6), and so gives (D) in rank 2 with a divisorial coarsening (Corollary 3.36.10). What stays open is a check of the proof of the thesis and the formal form over $k[[x_1, x_2, x_3]]$.
5. Problem 3.33.19, whether rule B always stops.
6. Whether (H1) fails on each model in Example 3.33.16.

### Exercises

1. Let $\gamma = (1, \sqrt2)$ and $S = \{(-1, 1)\}$. Find a matrix $M$ with all entries at least $1$ as in Lemma 3.33.2.
2. In the proof of Theorem 3.33.4, let $r = 1$, $n = 2$ and $a = x_1^p X_2 + X_2^p$ with $\psi_2 = 0$. Compute $h_2$, the integer $m$, and the end form $a - a_0^p = \pi^m y^h w$ of Case 2.
3. Show that $\Gamma_L = \mathbb{Z}[1/p]$ is $p$-divisible, and that a subgroup of $\mathbb{Q}$ that is $p$-divisible and contains $1$ contains $\mathbb{Z}[1/p]$.
4. Let $p = 2$. Write the fractional part of $-3 \cdot 2^{-5}$ in base $2$ and compute its digit sum. Compare with the bound of Example 3.33.12.
5. Let $v_a = 1$ and $v_b = \sqrt2$. Do the Euclid steps of Lemma 3.33.18 until $g = 3 - \sqrt2$ lies in $\mathbb{N} v'_a + \mathbb{N} v'_b$.
6. In Proposition 3.33.9(1), let $p = 2$, $a = x_1 (x_2^2 x_3 + x_1 x_4)$ and $E' = \{2, 3\}$. Find $N$ and the generator of $\Theta$ on $A''$.
7. Show that the point blowup of $B_0 = k[x_1, x_2]_{(x)}$ in the chart of $x_1$ gives $\mathfrak{m}_{B_0} B_1 = (x_1)$, and compute $\pi$ after two point blowups at the corner.

### Status

The results come from research note 100, from its referee report, research note 103, and from the check of both, research note 103a. Lemmas 3.33.1, 3.33.2, 3.33.6, 3.33.7 and 3.33.18, Theorem 3.33.4, Propositions 3.33.9, 3.33.10 and 3.33.11, Example 3.33.12 and Theorem 3.33.15 are proved here. They use cited results: unimodular refinements of fans [KKMS] in Lemma 3.33.2, Kedlaya's description of the algebraic closure of $k((t))$ in Example 3.33.12, the classification of valuations on $k[[x_1, x_2]]$ and the fact (S2) [Spi90] in Theorem 3.33.15, and embedded resolution of surfaces [CJS20] in Proposition 3.33.9(1). Remark 3.33.5(2) cites Kuhlmann's generalized stability theorem [Kuh10], whose proof was not checked [U]. The computations of Proposition 3.33.17 were run for notes 100 and 103. This section applies the eleven fixes of the referee report. (1) The proof of Proposition 3.33.9 uses the chart $x_1 = \pi^N x_1''$ with $\pi$ the product over $\operatorname{supp} \alpha \cup E'$, not a single parameter, and the model $A' = B'[x_1]_{(\mathfrak{m}_{B'}, x_1)}$ instead of lifted blowups. (2) The claim of note 100 on each rank is not proved: it needs a block refinement lemma and the case $C = \emptyset$, and Problem 3.33.8 states it as open. (3) Example 3.33.12 chooses $Z, W \in \mathbb{F}_p[[t]]$ and uses linear disjointness, and the transcendence of $Y$ is proved from Kedlaya's Theorems 6 and 8 by the digit sum bound. (4) Remark 3.33.5 says that for $r = n$ the valuation is Abhyankar and so defectless, and that defect is possible only for $r < n$. (5) The text after Lemma 3.33.6 says that polynomial truncation is not available, and not that each truncation fails. (6) Lemma 3.33.1 assumes $\varepsilon_j \in (y) k[[y]]$. (7) Proposition 3.33.11 assumes that the residue field is $k$. (8) Definition 3.33.13 drops the empty exclusion of discrete valuations of rank one and adds the exceptional curve valuations, for which Theorem 3.33.15(3) proves (T). (9) Theorem 3.33.4 states the end form of Case 2 with the generator $\pi^m y^h$ and the free parameter that it changes. (10) Proposition 3.33.17 states the time limit as 60 s per instance, and the open computations of note 100 are settled by the reruns. (11) The section on surfaces states that (T) does not follow from the literature, with the sources that the referee report checked. Research note 107a found that the proof of Proposition 3.33.9(2) assumes $\operatorname{supp} \alpha \subseteq E'$, which Theorem 3.31.2(2) does not give, and the proof now enlarges the boundary to $E' \cup \operatorname{supp} \alpha$ (Section 3.36, Corollary 3.36.10). The check of note 103a found no new error. It added the end form of Case 2, the proof without a division in Lemma 3.33.7, the values of the three Q1 rows of the rerun table from the logs, and the remark that the hypothesis of Proposition 3.33.9(1) holds by [CJS20]. Problems 3.33.8 and 3.33.19 are open. Problem 3.33.14 is solved in Section 3.37 (Corollary 3.37.22). The map has nodes for the log-Jacobian ideal, for $\rho$ and for $\mathrm{PILU}_4$, which this section uses, and no nodes yet for its new statements. None of the statements has a Lean proof. An outside expert has not yet read the result.

### Notes and references

The results are in research notes 100, 103 and 103a, which continue notes 96, 97 and 99 and Sections 3.29 and 3.31. We list the items that this section uses.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Abhyankar valuations are defectless. Used in Remark 3.33.5 [U for the proof].
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Background for Remark 3.33.5.
- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal embeddings I, Lecture Notes in Math. 339. Unimodular refinements, in Lemma 3.33.2.
- [Spi90] M. Spivakovsky, Valuations in function fields of surfaces, Amer. J. Math. 112 (1990). The classification of valuations on $k[[x_1, x_2]]$ and the fact (S2). The same classification is in the book of Favre and Jonsson, The valuative tree.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv:0905.2191, Lecture Notes in Math. 2270. Corollary 0.4 is used in Proposition 3.33.9(1).
- K. S. Kedlaya, The algebraic closure of the power series field in positive characteristic, Proc. Amer. Math. Soc. 129 (2001), 3461-3470, arXiv:math/9810142. Theorems 6 and 8, in Example 3.33.12. This paper is not yet in the map.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Hahn fields, as background.
- [Abh56s], [Tem13], [HW14], [HP19a], [HP24], [Cut15], [CP04], [Cut24], [CM17]: the results on surfaces and on monomialization, discussed in the section on surfaces. The statements were read in the papers by the referee of note 100, and none of them gives (T).
- [CP08, CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I and II. Used only through Section 3.31 for the statements in dimension 3 [U].
- F. J. Herrera Govantes, M. A. Olalla Acosta, M. Spivakovsky and B. Teissier, Extending a valuation centred in a local domain to the formal completion, Proc. London Math. Soc. 105 (2012), 571-621. The implicit prime ideals, read in the abstract. This is the 2012 paper, not the later preprint of the same authors.
