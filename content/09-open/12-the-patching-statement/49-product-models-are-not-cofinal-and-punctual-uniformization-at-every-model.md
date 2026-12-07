---
title: Product models are not cofinal, and punctual uniformization at every model
nodes: [SG000000BV, SG0000001J, SG0000001H]
sources: [Kuh00, Mat, Abh56, CLS]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Product models are not cofinal, and punctual uniformization at every model

Section 12.48 proves punctual local uniformization for the defect valuation $v$ of Example 12.38.29 at its product models, that is, at the models $D[y]$ with $D$ a model of the surface factor $E = k(u_1, u_2)$ and $y$ a pair of product coordinates. Kernel G (Corollary 14.38.7, part 2) and the statement $(\mathrm{PT1})$ of Section 12.46 ask for more: punctual uniformization at every affine model of $v$. By Theorem 14.39.6, part 3, this would follow if every affine model above $A_0 = k[u_1, \dots, u_4]$ lay inside a product model, up to the local ring at the center. Problem 12.48.11, item 1, asks whether this is true. This section answers the question and then proves the stronger statement by another route.

The answer to the question is no. The element $u_1^{2p}/u_3$ has positive value, and no product local ring with two directions contains both $u_3$ and this element. With $u_1^{2p}/u_4$ added, the affine model lies in no product local ring at all (Proposition 12.49.1). The proof uses a homomorphism from $F^\times$ to $\mathbb{Z}^r$ that is nonnegative on every product local ring. The statement that cofinality was meant to give still holds: $\mathrm{PLU}(C)$ holds at every affine model $C$ of $v$ (Theorem 12.49.4), and more generally at every affine model of each product valuation to which the method of Section 12.48 applies (Theorem 12.49.5). The tool is a test for punctuality (Lemma 12.49.2). A local ring of a finitely generated algebra between $C$ and $C[1/h]$ is a punctual local ring of $C$ as soon as the center of $C$ lies in the radical of $h$. The toric charts of Proposition 14.41.4 in all four parameters pass this test, because each chart parameter of positive value divides both $h$ and every element of the center. These charts are not product local rings, but they are punctual for every affine model that they contain. Example 12.49.6 computes one of them for $p = 2$. Corollary 12.49.7 collects the consequences for $v$: $(\mathrm{Pt})(C)$ at every affine model, the input $(\mathrm{Pt})$ of kernel G when $k$ is perfect, and the pointwise step at every regular closed center.

The valuations of rational rank $1$ with a value group that is not discrete, the products whose factor has transcendence degree $3$ and lacks property (★), the valuations of reduced type that are not products, and the patching step stay open (Problem 12.49.9).

All proofs are by hand. The results come from a research note of this project and a referee report on it, and the handbook contains only what the referee accepts. The integer data of Example 12.49.6 were also checked by machine, and no result depends on that check.

### Conventions

We keep the Conventions of Section 12.48. In particular, punctual ideals, punctual local rings, $\mathcal{O}(C, J, \mu)$, $\mu$-minimal elements, fact (A) and the intermediate ring lemma are as in Section 14.39, $\mathrm{PLU}(C)$ is Definition 14.39.4, part 2, product valuations and product models are as in Definition 12.48.1, and the natural parameters and the chart denominators $H_j$ are as in Lemma 12.48.3. Property (★) is the property stated after the proof of Theorem 12.48.6. For the valuation of Example 12.38.29 we use the notation of Corollary 12.48.7: $k$ has characteristic $p > 0$, $\Gamma_p = \frac{1}{p^\infty}\mathbb{Z}$, $E = k(u_1, u_2)$, $D_0 = k[u_1, u_2]$, $x_3 = u_3$, $x_4 = u_4$, $A_0 = k[u_1, \dots, u_4] = D_0[x_3, x_4]$, and $v(u_1) = 1/p$, $v(u_2) = p - 1/p$, $v(x_3) = \sqrt 2$, $v(x_4) = \sqrt 3$. For an ideal $\mathfrak{a}$ of a ring we write $\sqrt{\mathfrak{a}}$ for its radical. The elements of the toric charts of Proposition 14.41.4 are written $y'_1, \dots, y'_n$, because $y$ denotes product coordinates.

### Product local rings are not cofinal

Let $v$ be a valuation of rank one of a function field $F/k$ of transcendence degree $n$. A *product decomposition* of $v$ with $r$ *directions* is a subfield $E'$ of $F$ that contains $k$, together with elements $y_{m+1}, \dots, y_n \in F$, where $r = n - m \ge 1$, such that conditions 1 and 3 of Definition 12.48.1 hold with $E'$ in place of $E$. A *product local ring* for it is the local ring, at the center of $v$, of a ring $D'[y_{m+1}, \dots, y_n]$, where $D'$ is any subring of $\mathcal{O}_{v_{E'}}$ and $v_{E'} = v|_{E'}$. Each product valuation with at least one product coordinate gives a product decomposition, and the local ring of each product model with at least one product coordinate at its center is a product local ring. We require $r \ge 1$: with $r = 0$ we would have $E' = F$, and the local ring of every affine model would be a product local ring.

**Proposition 12.49.1 (product local rings are not cofinal).** Let $k$ be a field of characteristic $p > 0$, let $v$ and $A_0$ be as in Corollary 12.48.7, and put $z = u_1^{2p}/x_3$ and $z' = u_1^{2p}/x_4$. Then $v(z) = 2 - \sqrt 2 > 0$ and $v(z') = 2 - \sqrt 3 > 0$.

1. Every product decomposition of $v$ has $r \le 2$ directions.
2. For a product decomposition with $2$ directions, no product local ring contains both $x_3$ and $z$. In particular, no such ring contains $A_0[z]$.
3. For a product decomposition with $1$ direction, no product local ring contains $x_3$, $x_4$, $z$ and $z'$.

So the affine model $A_0[z, z']$ of $v$, which contains $A_0$, lies in no product local ring of any product decomposition of $v$. The answer to Problem 12.48.11, item 1, is no.

Status: proved here, given Lemma 12.48.2 and Claims 2 and 3 of Example 12.38.29.

Lean: none.

*Proof.* The values of $z$ and $z'$ follow from $v(u_1^{2p}) = 2p \cdot (1/p) = 2$. Fix a product decomposition with subfield $E'$, coordinates $y = (y_{m+1}, \dots, y_n)$, values $\alpha_i = v(y_i)$ and $r = n - m \ge 1$. The proofs of parts 1 and 2 of Lemma 12.48.2, and of the first claim of its part 3, use only conditions 1 and 3 of Definition 12.48.1. So these statements hold for $E'$ and $y$.

*The map $\pi$.* By Lemma 12.48.2, part 3, $vF = vE' + \sum_i \mathbb{Z}\alpha_i$. If $\sum_i n_i\alpha_i \in vE'$ with $n_i \in \mathbb{Z}$, then each $n_i = 0$ by condition 3. So $vF/vE'$ is a free abelian group with basis the classes of $\alpha_{m+1}, \dots, \alpha_n$, and we identify it with $\mathbb{Z}^r$. Let $\pi \colon F^\times \to \mathbb{Z}^r$ be $v$ followed by the quotient map. It is a homomorphism of groups, and $\pi(c) = 0$ for each $c \in E'^\times$.

*The sign of $\pi$.* Let $D'$ be a subring of $\mathcal{O}_{v_{E'}}$, let $\mathfrak{q}$ be the center of $v$ on $D'[y]$, and let $R = D'[y]_{\mathfrak{q}}$. Let $a = \sum_I c_Iy^I \in D'[y]$ be nonzero. By Lemma 12.48.2, part 2, $v(a) = v(c_{I_0}) + \langle I_0, \alpha \rangle$ with $I_0 = I_0(a) \in \mathbb{N}^r$, so $\pi(a) = I_0 \in \mathbb{N}^r$. If $g \in D'[y] \setminus \mathfrak{q}$, then $v(g) = 0$, so $\pi(g) = 0$. Each nonzero element of $R$ is such a quotient $a/g$, so $\pi(R \setminus \{0\}) \subseteq \mathbb{N}^r$.

*The group $\Gamma_p$ lies in $vE'$.* By Claim 3 of Example 12.38.29, $vF = \Gamma_p + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$. Let $\gamma \in \Gamma_p$. For each $j \ge 0$ we have $\gamma/p^j \in \Gamma_p \subseteq vF$, so the image of $\gamma$ in $\mathbb{Z}^r$ is $p^j$ times the image of $\gamma/p^j$. An element of $\mathbb{Z}^r$ that is divisible by every power of $p$ is $0$. So $\gamma \in vE'$. In particular $2 = v(u_1^{2p})$ lies in $vE'$, and $\pi(u_1^{2p}) = 0$.

1. The numbers $1, \sqrt 2, \sqrt 3$ are linearly independent over $\mathbb{Q}$, so $vF$ has rational rank $3$. Since $vF/vE' \cong \mathbb{Z}^r$, the group $vE'$ has rational rank $3 - r$. It contains $\Gamma_p \ne 0$, so its rational rank is at least $1$, and $r \le 2$.

2. Let $r = 2$. Then $vE'$ has rational rank $1$ and contains $1$, so each element of $vE'$ is a rational number, and $vE' \subseteq vF \cap \mathbb{Q}$. An element $\gamma + a\sqrt 2 + b\sqrt 3$ of $vF$, with $\gamma \in \Gamma_p$ and $a, b \in \mathbb{Z}$, is rational only if $a = b = 0$. So $vF \cap \mathbb{Q} = \Gamma_p$, and with the previous step $vE' = \Gamma_p$. Let $R$ be a product local ring with $x_3, z \in R$. Then $\pi(x_3) + \pi(z) = \pi(x_3z) = \pi(u_1^{2p}) = 0$, and both terms lie in $\mathbb{N}^2$. So $\pi(x_3) = 0$, that is, $\sqrt 2 = v(x_3) \in vE' = \Gamma_p$. This is false.

3. Let $r = 1$, and let $R$ be a product local ring that contains $x_3$, $x_4$, $z$ and $z'$. As in part 2, $\pi(x_3) = 0$ and $\pi(x_4) = 0$, so $\sqrt 2, \sqrt 3 \in vE'$. Then $vE'$ contains $\Gamma_p + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$ and has rational rank $3$. But its rational rank is $3 - 1 = 2$. This is a contradiction.

The ring $A_0[z, z']$ is a finitely generated $k$-subalgebra of $\mathcal{O}_v$ with fraction field $F$, so it is an affine model of $v$. A product local ring that contains it contains $x_3$, $x_4$, $z$ and $z'$, and parts 1 to 3 exclude this. If $A_0[z, z']$ lay in an affine model $B$ whose local ring at the center is the local ring of a product model at its center, then it would lie in a product local ring. $\square$

The obstruction is the homomorphism $\pi$. Each element of a product local ring has its dominant exponent in $\mathbb{N}^r$, while $x_3z = u_1^{2p}$ has dominant exponent $0$. For $r = 2$, the element $x_3$ has a nonzero dominant exponent in every decomposition, because $\sqrt 2 \notin \Gamma_p = vE'$. For $r = 1$ this can fail. For $E' = k(u_1, u_2, x_3)$ and the coordinate $x_4$ we get $\pi(x_3) = 0$, and $A_0[z]$ lies in a product local ring with one direction (Exercise 1). This is why part 3 needs $z'$. The proof allows every subring $D'$ of $\mathcal{O}_{v_{E'}}$ and every choice of coordinates. So neither the largest ring $\mathcal{O}_{v_{E'}}[y]$ nor a change of product coordinates helps. Remark 12.48.10 shows that the element $x_3/u_1$ does lie in a product model, so a change of coordinates can help for other elements.

### A test for punctuality

**Lemma 12.49.2 (a radical test for punctuality).** Let $\mu$ be a valuation of a function field $E/K$, let $C$ be an affine model of $\mu$ over $K$ with center $\mathfrak{c}$, and let $R^*$ be a local ring. Then $R^*$ is a punctual local ring of $C$ if and only if there are a nonzero $h \in C$ and a finitely generated $C$-algebra $B^*$ with $C \subseteq B^* \subseteq C[1/h]$ and $B^* \subseteq \mathcal{O}_\mu$, such that $R^*$ is the local ring of $B^*$ at the center of $\mu$ and $\mathfrak{c}R^* \subseteq \sqrt{hR^*}$. In more detail:

1. Let $h$ and $B^*$ be as above. Write $B^* = C[g_1/h^e, \dots, g_a/h^e]$ with $g_i \in C$ and $e \ge 1$, and choose $M \ge 1$ with $\mathfrak{c}^MR^* \subseteq hR^*$. Then $J = (h^e, g_1, \dots, g_a) + \mathfrak{c}^{Me}$ is a punctual ideal of $C$, $h^e$ is $\mu$-minimal in $J$, and $R^* = \mathcal{O}(C, J, \mu)$.
2. Let $J$ be a punctual ideal of $C$, let $f \in J$ be $\mu$-minimal, and put $R^* = \mathcal{O}(C, J, \mu)$. Then $h = f$ and $B^* = C[J/f]$ have the properties above. In particular $\mathfrak{c}R^* \subseteq \sqrt{fR^*}$.

The lemma uses no hypothesis on the rank of $\mu$.

Status: proved here, given Lemma 14.13.5 and Lemma 14.39.1.

Lean: none.

*Proof.* 1. The ideal $\mathfrak{c}$ is finitely generated and each generator has a power in $hR^*$, so an $M$ as in the statement exists. Since $B^* \subseteq C[1/h]$ is finitely generated over $C$, it has the stated form for a common exponent $e$. Then $\mathfrak{c}^{Me}R^* \subseteq (hR^*)^e = h^eR^*$, so $g/h^e \in R^*$ for each $g \in \mathfrak{c}^{Me}$. The ideal $J$ is nonzero, because $h \ne 0$, and it is punctual, because it contains $\mathfrak{c}^{Me}$. The elements $g_i/h^e$ lie in $B^* \subseteq R^*$, and the elements $g/h^e$ with $g \in \mathfrak{c}^{Me}$ lie in $R^*$. So $J/h^e \subseteq R^* \subseteq \mathcal{O}_\mu$, and $h^e$ is $\mu$-minimal in $J$. The chart is $C[J/h^e] = B^*[\mathfrak{c}^{Me}/h^e]$, so $B^* \subseteq C[J/h^e] \subseteq R^*$. The ring $R^*$ is the local ring of $B^*$ at its center, so by the intermediate ring lemma (Lemma 14.13.5, part 2) it is also the local ring of $C[J/h^e]$ at its center. By Lemma 14.13.5, part 3, this ring is $\mathcal{O}(C, J, \mu)$.

2. The element $f$ is nonzero, because $J \ne 0$. The ring $B^* = C[J/f]$ is finitely generated over $C$, because $J$ is finitely generated, and $C \subseteq B^* \subseteq C[1/f]$. It lies in $\mathcal{O}_\mu$ by Lemma 14.13.5, part 1, and $R^*$ is its local ring at the center. Let $\mathfrak{q}$ be a prime of $R^*$ with $f \in \mathfrak{q}$, and put $\mathfrak{p} = \mathfrak{q} \cap C$. By Lemma 14.39.1, $\mathfrak{p} \subseteq \mathfrak{c}$, and if $\mathfrak{p} \ne \mathfrak{c}$, then $f \notin \mathfrak{q}$. So $\mathfrak{p} = \mathfrak{c}$, and $\mathfrak{c}R^* \subseteq \mathfrak{q}$. Hence $\mathfrak{c}R^*$ lies in every prime that contains $fR^*$, that is, in $\sqrt{fR^*}$.

The two parts together give the equivalence. $\square$

The test has a geometric meaning. Near the center, the exceptional locus $V(h)$ of the chart must lie over the closed point $V(\mathfrak{c})$ of $\operatorname{Spec} C$. Lemma 14.39.1 is the same statement read from the other side.

**Remark 12.49.3 (the choice of $h$, and a chart that fails).**

1. *The test asks for some $h$.* Part 2 of Lemma 12.49.2 uses a punctual ideal $J$. If $J$ is not punctual, the ring $\mathcal{O}(C, J, \mu)$ can still be a punctual local ring of $C$ while its own $\mu$-minimal element fails the test. Take $C = A_0$, $J = u_1A_0$ and $f = u_1$. Then $C[J/f] = A_0$, and $\mathcal{O}(A_0, J, v) = (A_0)_{\mathfrak{c}} = \mathcal{O}(A_0, A_0, v)$ is a punctual local ring of $A_0$. But $u_2 \notin \sqrt{u_1(A_0)_{\mathfrak{c}}}$, because $(A_0)_{\mathfrak{c}}/u_1(A_0)_{\mathfrak{c}}$ is a localization of the domain $k[u_2, u_3, u_4]$ in which $u_2 \ne 0$.
2. *A chart in two parameters.* Let $p = 2$, so that $z = u_1^4/x_3$, and put $y'_1 = x_3/u_1^2$ and $y'_2 = u_1^3/x_3$. In the coordinates $(u_1, x_3)$ their exponents are $(-2, 1)$ and $(3, -1)$, and the dual basis is $(1, 3)$, $(1, 2)$. So $u_1 = y'_1y'_2$, $x_3 = y_1'^3y_2'^2$ and $z = y'_1y_2'^2$. The values are $v(y'_1) = \sqrt 2 - 1$ and $v(y'_2) = 3/2 - \sqrt 2$, both positive, and $(1/2, \sqrt 2) = (\sqrt 2 - 1)(1, 3) + (3/2 - \sqrt 2)(1, 2)$. The elements $y'_1, y'_2, u_2, x_4$ are algebraically independent, because $k(y'_1, y'_2) = k(u_1, x_3)$. Let $R_2$ be the local ring of the polynomial ring $B_2 = k[y'_1, y'_2, u_2, x_4]$ at its center $(y'_1, y'_2, u_2, x_4)$. It is regular, and it contains $A_0[z]$. It is not a punctual local ring of $A_0$. Indeed, $\mathfrak{q} = y'_1R_2$ is a prime of height $1$, because $R_2/y'_1R_2$ is regular [Mat, Theorem 13.5]. Its contraction $\mathfrak{p}$ to $A_0$ contains $u_1$ and $x_3$ but not $u_2$, so $\mathfrak{p} \ne \mathfrak{c}$, and the chain $0 \subsetneq (u_1) \subsetneq (u_1, x_3) \subseteq \mathfrak{p}$ shows that $\mathfrak{p}$ has height at least $2$. If $R_2$ were a punctual local ring of $A_0$, Lemma 14.39.1 would give $(R_2)_{\mathfrak{q}} = (A_0)_{\mathfrak{p}}$, a ring of dimension $1$ equal to a ring of dimension at least $2$. The divisor $y'_1 = 0$ of this chart maps onto the surface $u_1 = x_3 = 0$ and not to the closed point. Example 12.49.6 repairs this with a chart in all four parameters.

Status: proved here, given Lemma 14.39.1 and [Mat, Theorem 13.5].

Lean: none.

The failure in item 2 is proved by Lemma 14.39.1. Failing the test of Lemma 12.49.2 for one $h$ would not prove it, by item 1.

### Punctual uniformization at every affine model

**Theorem 12.49.4 (PLU at every affine model of Example 12.38.29).** Let $k$ be a field of characteristic $p > 0$, and let $v$ and $A_0$ be as in Corollary 12.48.7. Then $\mathrm{PLU}(C)$ holds for every affine model $C$ of $v$ over $k$.

Status: proved here, given Lemmas 12.48.3 and 12.48.4, Volume 5, Theorem 1.2.6, Steps 2 and 3 of the proof of Theorem 12.48.6, Proposition 14.41.4 and Step 1 of its proof, Lemma 12.49.2, Theorem 14.39.6, part 3, Lemma 14.13.5 and Corollary 12.48.7, part 1.

Lean: none.

*Proof.* First let $C$ be an affine model with $A_0 \subseteq C$, and let $\mathfrak{c}$ be its center. Let $Z \subseteq \mathcal{O}_v$ be finite. We may assume $0 \notin Z$. We find a regular punctual local ring of $C$ that contains $Z$.

*Step 0 (one set of numerators and denominators).* Choose $q_1, \dots, q_a \in C$ with $C = A_0[q_1, \dots, q_a]$, and nonzero generators $c_1, \dots, c_b$ of $\mathfrak{c}$. The ideal $\mathfrak{c}$ is not zero, because $v$ is not trivial. Write each $q_i$, each $c_i$ and each element of $Z$ as a quotient $f/f'$ of two nonzero elements of $A_0$, and let $P$ be the finite set of all these numerators and denominators. Each element of $P$ is a polynomial in $x_3, x_4$ with coefficients in $D_0$.

*Step 1 (monomial coefficients).* Let $\mathcal{C} \subseteq D_0 \setminus \{0\}$ be the finite set of all nonzero coefficients of the elements of $P$. By Corollary 12.48.7, part 1, $D_0$ is an affine model of $v_E$ whose local ring at the center $(u_1, u_2)$ is regular of dimension $2$, and by Volume 5, Theorem 1.2.6, its quadratic sequence reaches $\mathcal{O}_{v_E}$. By Lemma 12.48.4 there is a level $\ell$ at which each element of $\mathcal{C}$, and the element $H = H_\ell$, is a unit of $R_\ell$ times a monomial in the natural parameters $t_1, t_2$ of level $\ell$. By Lemma 12.48.3, part 3, $H \in D_0$, $Ht_1, Ht_2 \in D_0$ and $D_\ell = D_0[I_\ell/H] \subseteq D_0[1/H]$.

*Step 2 (the model $B$ and the monomial form).* Put $B = D_\ell[x_3, x_4]$ with center $\mathfrak{b}$. By Step 2 of the proof of Theorem 12.48.6, $B_{\mathfrak{b}}$ is regular of dimension $4$, and $X = (t_1, t_2, x_3, x_4)$ is a regular system of parameters of $B_{\mathfrak{b}}$ that lies in $B$. Put $w = (v(t_1), v(t_2), \sqrt 2, \sqrt 3)$. By Step 3 of the same proof, each $f \in P$ can be written in $B_{\mathfrak{b}}$ as
$$f = \epsilon_fX^{A(f)}(1 + r_f),$$
where $\epsilon_f$ is a unit of $B_{\mathfrak{b}}$, $A(f) \in \mathbb{N}^4$, and $r_f$ is a finite sum of terms (a unit of $B_{\mathfrak{b}}$) times $X^d$, with $d \in \mathbb{Z}^4$ and $\langle d, w \rangle > 0$. So each quotient $g = f/f'$ of Step 0 is
$$g = \frac{\epsilon_f}{\epsilon_{f'}}X^{A(f) - A(f')}\frac{1 + r_f}{1 + r_{f'}}.$$

*Step 3 (the toric chart).* Let $Z''$ be the finite set of all the monomials $X^d$ that occur in the $r_f$ with $f \in P$, and of the monomials $X^{A(f) - A(f')}$ for the quotients $g = f/f'$ of Step 0. Each element of $Z''$ lies in $\mathcal{O}_v$: the $X^d$ have positive value, and $X^{A(f) - A(f')}$ has the value $v(g) \ge 0$, because units of $B_{\mathfrak{b}}$ and the elements $1 + r$ have value $0$. The valuation $v$ is nontrivial of rank one, and its residue field $k$ is algebraic over $k$. The values $v(t_1), v(t_2)$ are positive rational numbers, and $\sqrt 2, \sqrt 3$ are linearly independent over $\mathbb{Q}$ modulo $\mathbb{Q}$. So the number $s$ of Proposition 14.41.4 is $3$. Apply Proposition 14.41.4 to $B$, $X$ and $Z''$. Let $b_1, \dots, b_4$ be the basis of $\mathbb{Z}^4$ constructed in Step 1 of its proof (it is called $v_1, \dots, v_n$ there), let $y'_1, \dots, y'_4$ be the Laurent monomials in $X$ that it gives, let $B' = B[y'_1, \dots, y'_4, y_4'^{-1}]$, and let $R'$ be the local ring of $B'$ at its center. We use these facts.

- $R'$ is regular of dimension $4$, the elements $y'_1, y'_2, y'_3$ are part of a regular system of parameters, and $y'_4$ is a unit of $R'$ (part 2).
- $X^d = \prod_{j \le 4} y_j'^{\langle d, b_j \rangle}$ for each $d \in \mathbb{Z}^4$, and $b_1, b_2, b_3$ have positive integer coordinates (Step 1 of the proof).
- Each element of $Z''$ of positive value is a unit of $R'$ times $y_1'^{c_1}y_2'^{c_2}y_3'^{c_3}$ with $c_1, c_2, c_3 \ge 1$, and each element of $Z''$ of value $0$ is a unit of $R'$ (part 3).

The ring $R'$ is local, contains $B$ and is dominated by $v$, so the elements of $B \setminus \mathfrak{b}$ are units of $R'$, and $B_{\mathfrak{b}} \subseteq R'$. So each $\epsilon_f$ is a unit of $R'$, each $r_f$ lies in the maximal ideal of $R'$, and each $1 + r_f$ is a unit of $R'$. By the formula for $g$ in Step 2, every quotient $g$ of Step 0 lies in $R'$. Hence $q_1, \dots, q_a \in R'$, and since $A_0 \subseteq B \subseteq R'$, we get $C \subseteq R'$ and $Z \subseteq R'$. Each $c_i$ has positive value, so the monomial $X^{A(f) - A(f')}$ in its formula is an element of $Z''$ of positive value, and $c_i \in y'_1y'_2y'_3R'$. So
$$\mathfrak{c}R' \subseteq y'_1y'_2y'_3R'.$$

*Step 4 (the denominator).* Put
$$h = H \cdot (Ht_1) \cdot (Ht_2) \cdot x_3x_4.$$
It is a nonzero element of $A_0$, hence of $C$. We check that $B' \subseteq A_0[1/h]$. First, $D_\ell \subseteq D_0[1/H]$, and $H$ divides $h$. Next, $t_i \in D_\ell$ and $t_i^{-1} = H/(Ht_i)$, where $Ht_i \in D_0$ divides $h$. Also $x_3^{-1}$ and $x_4^{-1}$ lie in $A_0[1/h]$. The elements $y'_j$ and $y_4'^{-1}$ are Laurent monomials in $t_1, t_2, x_3, x_4$, all of which are units of $A_0[1/h]$. Let $B^* = C[B']$ be the $C$-algebra generated by the finitely many generators of $B'$ over $A_0$. Then $B^*$ is finitely generated over $C$ and $B^* \subseteq C[1/h]$. Since $C \subseteq R'$, we have $B' \subseteq B^* \subseteq R'$, so $B^* \subseteq \mathcal{O}_v$, and by the intermediate ring lemma $R'$ is the local ring of $B^*$ at its center.

By Step 1, $H$ is a unit of $R_\ell$ times $t^a$ with $a \in \mathbb{N}^2$. So $h = H^3t_1t_2x_3x_4$ is a unit of $B_{\mathfrak{b}}$ times $X^\gamma$ with $\gamma = (3a_1 + 1, 3a_2 + 1, 1, 1)$, and every coordinate of $\gamma$ is at least $1$. In $R'$, $h$ is a unit times $y_1'^{m_1}y_2'^{m_2}y_3'^{m_3}$ with $m_j = \langle \gamma, b_j \rangle \ge 1$, because $b_j$ has positive coordinates and $y'_4$ is a unit. With $m = \max_j m_j$ we get $(y'_1y'_2y'_3)^m \in hR'$. So $y'_1y'_2y'_3 \in \sqrt{hR'}$, and by Step 3, $\mathfrak{c}R' \subseteq \sqrt{hR'}$.

*Step 5 (punctual for $C$).* Lemma 12.49.2, part 1, applied to $C$, $h$, $B^*$ and $R^* = R'$, shows that $R'$ is a punctual local ring of $C$. It is regular and contains $Z$. So $\mathrm{PLU}(C)$ holds for every affine model $C \supseteq A_0$.

*Step 6 (every affine model).* Let $C$ be any affine model of $v$ over $k$. Each affine model $C' \supseteq C$ lies in $C'[A_0]$, which is an affine model that contains $A_0$, and $\mathrm{PLU}(C'[A_0])$ holds by Step 5. So statement 3 of Theorem 14.39.6, part 3, holds with $C$ in place of $C_0$. By that part, statement 2 holds, and in particular $\mathrm{PLU}(C)$ holds. $\square$

Step 4 is the place where the positivity of the coordinates of $b_1, b_2, b_3$ matters. Every parameter $t_1, t_2, x_3, x_4$ occurs in every $b_j$ with $j \le 3$, so each chart parameter $y'_j$ of positive value divides both $h$ and every element of $\mathfrak{c}R'$. The chart in two parameters of Remark 12.49.3, item 2, has no such property. With $C = A_0$, Theorem 12.49.4 gives Corollary 12.48.7, part 2, again, with Lemma 12.49.2 in place of Theorem 14.39.6, part 1, and fact (A). The proof shows that $R'$ is punctual for $C$ by Lemma 12.49.2 alone, and it never uses that $R'$ is punctual for $B$. The ring $R'$ need not be a product local ring, and by Proposition 12.49.1 it cannot be one for $C = A_0[z, z']$.

**Theorem 12.49.5 (PLU at every affine model of a product valuation).** Let $k$ be a field, let $F/k$ be a function field of transcendence degree $n$, and let $v$ be a product valuation of $F/k$ over $E$ with product coordinates $y_{m+1}, \dots, y_n$, where $0 \le n - m$. In particular $v_E$ has rank one and residue field $k$ (Definition 12.48.1, condition 2). Let $D_0$ be an affine model of $v_E$ whose local ring $R_0$ at its center is regular. Assume that the quadratic sequence of $R_0$ along $v_E$ reaches $\mathcal{O}_{v_E}$, or, more generally, that $D_0$ has property (★). Then $\mathrm{PLU}(C)$ holds for every affine model $C$ of $v$ over $k$.

Status: proved here, given the results cited for Theorem 12.49.4, with Volume 5, Theorem 1.2.6, replaced by the hypothesis on $D_0$.

Lean: none.

*Proof.* The proof of Theorem 12.49.4 works with these changes.

- $C_0 = D_0[y_{m+1}, \dots, y_n]$ replaces $A_0$, and the elements of $P$ are polynomials in $y_{m+1}, \dots, y_n$ with coefficients in $D_0$.
- *Step 1.* Property (★) for the set $\mathcal{C}$ gives an affine model $D = D_0[J/H]$ of $v_E$, with $H \in D_0$ nonzero, whose local ring $D_{\mathfrak{d}}$ at the center is regular, and a regular system of parameters $t_1, \dots, t_m$ of $D_{\mathfrak{d}}$ lying in $D$, such that $H$ and the elements of $\mathcal{C}$ are units of $D_{\mathfrak{d}}$ times monomials in $t$. Since $D \subseteq D_0[1/H]$, we can write $t_i = g_i/H^{e_i}$ with $g_i \in D_0$ and $e_i \ge 0$. Then $g_i = t_iH^{e_i}$ is a unit of $D_{\mathfrak{d}}$ times a monomial in $t$ in which $t_i$ occurs. If the quadratic sequence reaches $\mathcal{O}_{v_E}$, Lemmas 12.48.3 and 12.48.4 give this with $D = D_\ell$, $H = H_\ell$, the natural parameters of level $\ell$, and $g_i = Ht_i$, $e_i = 1$.
- *Step 2.* Put $B = D[y_{m+1}, \dots, y_n]$. By Step 2 of the proof of Theorem 12.48.6 with $D$ in place of $D_\ell$, which uses that the residue field of $v_E$ is $k$, $B_{\mathfrak{b}}$ is regular of dimension $n$ with the regular system of parameters $X = (t_1, \dots, t_m, y_{m+1}, \dots, y_n)$ lying in $B$. Step 3 of the same proof gives the monomial form.
- *Step 3.* The number $s$ of Proposition 14.41.4 for these parameters is
$$s = \dim_{\mathbb{Q}}\bigl(\mathbb{Q}v(t_1) + \dots + \mathbb{Q}v(t_m)\bigr) + (n - m),$$
because the values $v(t_i)$ lie in $vE$ and the values of the product coordinates are linearly independent over $\mathbb{Q}$ modulo $\mathbb{Q}vE$. The proof does not use the value of $s$. The chart parameters $y'_1, \dots, y'_s$ play the role of $y'_1, y'_2, y'_3$, and $y'_{s+1}, \dots, y'_n$ are units of $R'$. We get $\mathfrak{c}R' \subseteq y'_1 \cdots y'_sR'$.
- *Step 4.* Put $h = H g_1 \cdots g_m y_{m+1} \cdots y_n$. It lies in $C_0$. We have $D \subseteq D_0[1/H]$, $t_i = g_i/H^{e_i}$ and $t_i^{-1} = H^{e_i}/g_i$, so $B' \subseteq C_0[1/h]$. In $B_{\mathfrak{b}}$, $h$ is a unit times $X^\gamma$, and every coordinate of $\gamma$ is at least $1$, because $t_i$ occurs in $g_i$ and each $y_i$ occurs once. So $h$ is a unit of $R'$ times $y_1'^{m_1} \cdots y_s'^{m_s}$ with each $m_j \ge 1$, and $\mathfrak{c}R' \subseteq \sqrt{hR'}$.
- *Step 6.* Each affine model $C' \supseteq C$ lies in $C'[C_0]$.

Steps 0 and 5 do not change. If $n = m$, there are no product coordinates, and the factors $g_i$ alone make every coordinate of $\gamma$ at least $1$. $\square$

The formula for $s$ uses the values of the chosen parameters, and these can span a smaller space than $\mathbb{Q}vE$ (Exercise 3). For the valuation of Example 12.38.29 we have $n = 4$, $m = 2$ and $s = 3$, and Theorem 12.49.5 contains Theorem 12.49.4. By Remark 12.48.9, item 1, it applies to every product of a valuation of rank one of a surface with residue field $k$ and any number of monomial directions. For a factor of transcendence degree $3$ whose value group is not discrete, the hypothesis (★) is open (Remark 12.48.9, item 3).

### A worked chart

**Example 12.49.6 (a chart in four parameters for $p = 2$).** Let $p = 2$, and let $z = u_1^4/x_3$, the element $u_1^{2p}/u_3$ of Proposition 12.49.1. Take $X = (u_1, u_2, x_3, x_4)$, with the values $w = (1/2, 3/2, \sqrt 2, \sqrt 3)$ (Claim 2 of Example 12.38.29). Every element below is already a monomial in $X$, so no quadratic transform is needed: we follow the proof of Theorem 12.49.4 with $\ell = 0$, $H = 1$ and $B = A_0$, and we choose the cone by hand.

1. *The cone.* The smallest subspace $W$ defined over $\mathbb{Q}$ that contains $w$ is the set of vectors $(a, 3a, b, c)$, and the lattice $W \cap \mathbb{Z}^4$ has the basis $(1, 3, 0, 0)$, $e_3$, $e_4$. Take
$$b_1 = (1, 3, 3, 3),\quad b_2 = (1, 3, 3, 4),\quad b_3 = (1, 3, 2, 3),\quad b_4 = (0, 1, 0, 0).$$
In the basis of $W \cap \mathbb{Z}^4$, the vectors $b_1, b_2, b_3$ have the coordinates $(1, 3, 3)$, $(1, 3, 4)$, $(1, 2, 3)$, with determinant $1$. So they span a regular cone in $W$, and $b_1, \dots, b_4$ is a basis of $\mathbb{Z}^4$. The exponent $(4, 0, -1, 0)$ of $z$ pairs to $1$, $1$ and $2$ with $b_1$, $b_2$ and $b_3$.
2. *The chart parameters.* The dual basis gives
$$y'_1 = \frac{u_1x_3}{x_4},\quad y'_2 = \frac{x_4}{u_1^3},\quad y'_3 = \frac{u_1^3}{x_3},\quad y'_4 = \frac{u_2}{u_1^3},$$
with the values $1/2 + \sqrt 2 - \sqrt 3 \approx 0.182$, $\sqrt 3 - 3/2 \approx 0.232$, $3/2 - \sqrt 2 \approx 0.086$ and $0$. Then $w = \sum_{j \le 3} v(y'_j)b_j$ with positive coefficients, so $w$ lies in the interior of the cone.
3. *The inverse formulas.* From $X^d = \prod_j y_j'^{\langle d, b_j \rangle}$:
$$u_1 = y'_1y'_2y'_3,\quad u_2 = y_1'^3y_2'^3y_3'^3y'_4,\quad x_3 = y_1'^3y_2'^3y_3'^2,\quad x_4 = y_1'^3y_2'^4y_3'^3,\quad z = y'_1y'_2y_3'^2.$$
4. *The chart.* Since $u_1, \dots, u_4$ are monomials in $y'$ with exponents in $\mathbb{N}$, the ring $B' = A_0[y'_1, \dots, y'_4, y_4'^{-1}]$ is $k[y'_1, y'_2, y'_3, y_4'^{\pm 1}]$, a Laurent polynomial ring, because the change of exponents is unimodular. By Example 12.48.5, part 2, with $p = 2$, the element $y'_4 = u_2/u_1^3$ has residue $1$. So the center of $B'$ contains $(y'_1, y'_2, y'_3, y'_4 - 1)$, which is the maximal ideal of a $k$-rational point, and the two ideals are equal. So $R'$ is the local ring of a Laurent polynomial ring at a rational point, and it is regular of dimension $4$.
5. *Punctuality.* Let $C = A_0[z]$. Its center is $(u_1, u_2, x_3, x_4, z)$, because the quotient by this ideal is $k$. Put $h = u_1u_2x_3x_4 = y_1'^{10}y_2'^{11}y_3'^9y'_4$. Then $C \subseteq B' \subseteq A_0[1/h]$, so we can take $B^* = B'$. Each generator of the center is $y'_1y'_2y'_3$ times an element of $B'$, so $\mathfrak{c}^{11}R' \subseteq (y'_1y'_2y'_3)^{11}R' \subseteq hR'$. By Lemma 12.49.2, part 1, $R'$ is a regular punctual local ring of $A_0[z]$. The same argument with the center $(u_1, \dots, u_4)$ shows that it is also a punctual local ring of $A_0$.

The ring $R'$ contains $z$. By Proposition 12.49.1, part 2, no product local ring with two directions contains $A_0[z]$.

Status: computed here by hand. The determinant, the dual basis and the exponents were also checked by machine, in the research note and by the referee. No result depends on this example.

Lean: none.

### Consequences for the valuation of Example 12.38.29

**Corollary 12.49.7 (the valuation of Example 12.38.29).** Let $k$ be a field of characteristic $p > 0$, and let $v$ and $A_0$ be as in Corollary 12.48.7.

1. $v$ is punctually uniformized at every affine model $C$ of $v$ over $k$. So $(\mathrm{Pt})(C)$ (Definition 12.46.1, part 6) holds at every affine model $C$, with no hypothesis of local uniformization.
2. Let $k$ be perfect. Then $k_s = k$, $F_s = F$ and $\nu_s = v$ for $\nu = v$, and $A[k_s] = A$ for each affine model $A$. So the hypothesis "$(\mathrm{Pt})(A[k_s])$ for each affine model $A \supseteq A_0$" of Corollary 14.38.7, parts 2 and 3, holds for $v$, for every choice of the model $A_0$ there.
3. Let $X$ be an integral regular quasi-projective $4$-fold over $k$ with function field $F$, let $v$ be centered at a point $s$ of $X$, and put $A = \mathcal{O}_{X, s}$. Then $\mathrm{PLU}(A, v)$ holds. For each input $(X, I, s, f \colon Y \to X_s)$ over $k$ with this $X$ and this $s$, $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form, and one $\mathfrak{m}$-primary ideal works for finitely many inputs at the same time. The five statements of Theorem 14.42.4, part 3, hold. So $\mathrm{PS}(v)$ holds in blowup form, and the six statements of Theorem 12.46.6 hold for $v$.
4. $v$ has local uniformization over $k$.

Status: proved here, given Theorem 12.49.4, Corollary 14.38.7, Lemma 14.20.5, Lemma 14.42.3, Theorem 14.42.4, Lemma 12.38.15, Theorem 12.46.6, Corollary 12.48.7 and Claims 1 and 3 of Example 12.38.29.

Lean: none.

*Proof.* 1. Theorem 12.49.4 with $Z = \emptyset$ gives a regular punctual local ring of $C$.

2. By Claim 1 of Example 12.38.29, $F = k(u_1, \dots, u_4)$ is purely transcendental over $k$, so $k$ is algebraically closed in $F$, and with $k$ perfect we are in the setting of Sections 14.20 and 14.38. By Claim 3, $\kappa_v = k$, so the algebraic closure $k_\nu$ of $k$ in $\kappa_v$ is $k$, and it is finite over $k$. By Lemma 14.20.5, part 1, the residue map sends $k_s$ isomorphically onto $k_\nu = k$, so $k_s = k$. Part 3 of the same lemma says the same thing: $v$ has exactly one extension to $F[\bar k]$. Then $F_s = F[k_s] = F$, $\nu_s = v$ and $A[k_s] = A$. Item 1 gives the conclusion of $(\mathrm{Pt})(A)$ for every affine model $A$, so the hypothesis holds.

3. The residue field of $v$ is $k$, so $s$ is a closed point. Let $\operatorname{Spec} B$ be an affine open neighbourhood of $s$. By Lemma 14.42.3, $B$ is an affine model of $v$ with $B_{\mathfrak{b}} = A$, and $\mathrm{PLU}(A, v)$ is equivalent to $\mathrm{PLU}(B)$. Theorem 12.49.4 gives $\mathrm{PLU}(B)$. Theorem 14.42.4, part 1, gives $\mathrm{LU}^{\rm rel}(v, Y)$ in blowup form, with one ideal for finitely many inputs. Since $v$ has rank one, it satisfies (C) by Lemma 12.38.15, and Theorem 14.42.4, part 3, gives the five statements. The valuation $v$ is closed of rank one, and Theorem 12.49.4 is statement 3 of Theorem 12.46.6. That theorem shows, with no hypothesis of local uniformization, that statement 3 implies statements 2 and 4, that statements 3, 5 and 6 are equivalent, and that statements 1 and 2 are equivalent, with $\mathrm{PS}(v)$ in blowup form.

4. This is Corollary 12.48.7, part 4. It also follows from Theorem 12.49.4: a regular punctual local ring of $A_0$ that contains a finite set $Z$ is the local ring of the affine model $A_0[L/l]$ at its center. $\square$

For $k$ perfect, $v$ is of reduced type (Remark 12.48.8, item 1). Remark 12.48.8, item 1, records that no case of $\mathrm{PMon}$ for a valuation of reduced type with $n = 4$ was known before Section 12.48, and Section 12.48 gave $\mathrm{PLU}$ only at the product models. So Corollary 12.49.7 gives the first valuation of reduced type in this handbook with $(\mathrm{Pt})$ at every affine model and with the pointwise step at every regular closed center. For this $v$ the split descent of kernel G is trivial, because $k_s = k$, and item 2 shows that its input $(\mathrm{Pt})$ holds. Items 1, 3 and 4 hold with the same proofs for every product valuation of Theorem 12.49.5 with $n = 4$, with Theorem 12.49.5 in place of Theorem 12.49.4. This includes the valuations of Remark 12.48.9, item 1.

**Remark 12.49.8 (PLU at regular models gives $(\mathrm{Pt})$ everywhere, in rank one).** Let $\mu$ be a nontrivial valuation of rank one of a function field $E/K$, and let $C_0$ be an affine model. Assume:

- (LU) every affine model $C \supseteq C_0$ lies in an affine model $B \supseteq C_0$ whose local ring at the center is regular;
- $\mathrm{PLU}(B)$ holds for every affine model $B \supseteq C_0$ whose local ring at the center is regular.

Then $\mathrm{PLU}(C)$ holds for every affine model $C$ of $\mu$, not only for those that contain $C_0$. So $\mu$ is punctually uniformized at every affine model, and $(\mathrm{Pt})(C)$ holds for every $C$. Indeed, let $C$ be an affine model, and let $C' \supseteq C$ be an affine model. Then $C'[C_0]$ is an affine model that contains $C_0$. By (LU) it lies in an affine model $B \supseteq C_0$ that is regular at its center, and $\mathrm{PLU}(B)$ holds. So statement 3 of Theorem 14.39.6, part 3, holds with $C$ in place of $C_0$, and statement 2 of that part gives $\mathrm{PLU}(C)$. Part 2 of Theorem 14.39.6 alone would give only that $\mu$ is punctually uniformized at $C$, which is why the argument uses part 3. By Lemma 14.42.3, the second assumption is punctual local uniformization at the regular local rings $B_{\mathfrak{b}}$ that occur above $C_0$. So the remark is Theorem 14.39.6, part 3, read again. It is close to the implication from statement 2 to statement 4 of Theorem 12.46.6, and to Remark 12.46.8, item 2. In all these forms, the work is to prove $\mathrm{PLU}$ at the regular models. For the valuation of Example 12.38.29, Theorem 12.49.4 proves $\mathrm{PLU}$ at every affine model directly, so the remark is not needed there.

Status: proved here, given Theorem 14.39.6, part 3.

Lean: none.

### What stays open

**Problem 12.49.9 (beyond the product valuations).** Let $k$ be a field of characteristic $p > 0$.

1. *Rational rank $1$, not discrete.* Decide $\mathrm{PLU}(A, v)$, or $(\mathrm{Pt})(C)$ at every affine model $C$, for one valuation $v$ of rank one and rational rank $1$ at a closed point of $\mathbb{A}^4_k$, with residue field $k$ and a value group that is not discrete (Problem 12.48.11, item 5). Such a valuation has no product decomposition with $r \ge 1$ directions. Indeed, $vF/vE' \cong \mathbb{Z}^r$ as in the proof of Proposition 12.49.1, so $r \ge 1$ would force $vE' = 0$ and $vF \cong \mathbb{Z}$. So Theorem 12.49.5 does not apply. Section 12.51 proves $\mathrm{PLU}(A, v)$ and the pointwise step when $F$ is generated over a subfield of transcendence degree $2$ by two dense elements as in Corollary 12.51.5, in particular when a coordinate plane is dense (Corollary 12.51.6) or the restriction to a coordinate $3$-space is discrete (Corollary 12.51.8). The remaining valuations of rank one with residue field $k$ are Problem 12.51.15, and $(\mathrm{Pt})(C)$ at every affine model is Problem 12.51.15, item 4.
2. *Products with a factor of transcendence degree $3$ without (★).* Let $n = 4$ and $m = 3$, and let $v_E$ have a value group that is not discrete. Theorem 12.49.5 gives $\mathrm{PLU}$ at every affine model as soon as the factor has property (★), and (★) is open here (Remark 12.48.9, item 3, and Problem 12.48.11, item 4). Prove (★) for such a factor, or decide $\mathrm{PLU}$ at every affine model for one such product by another route.
3. *Reduced type without a product structure.* Decide $(\mathrm{Pt})(C)$ at every affine model for one valuation of reduced type with $n = 4$, of rational rank $2$ or $3$, that has no product decomposition with $r \ge 1$ directions (Problem 12.48.11, item 6).
4. *Patching.* Theorem 12.49.4 and Corollary 12.49.7 are statements about one valuation at a time. Prove the patching step for the inputs over $\mathbb{A}^4_k$ (Problem 12.38.30, part 3, Remark 14.42.8 and Problem 12.46.13, item 7).

Status: open. Item 1 is answered in Section 12.51 for the valuations of Corollary 12.51.5.

Lean: none.

Item 1 is the real test for kernel P and kernel G in dimension $4$. Section 12.51 answers it for the valuations of Corollary 12.51.5, and the rest of item 1 is Problem 12.51.15. Item 2 of Problem 12.48.11, on the quadratic sequence of $A$, also stays open, but Corollary 12.49.7 does not need it. Item 3 of Problem 12.48.11 asked for an iteration of Theorem 12.48.6 above the charts. Theorem 12.49.4 covers every affine model, so this iteration is no longer needed for $\mathrm{PLU}$.

### Exercises

1. Let $E' = k(u_1, u_2, x_3)$. Show that $E'$ and the coordinate $x_4$ form a product decomposition of the valuation of Example 12.38.29 with one direction, that $D' = k[u_1, u_2, x_3, z]$ lies in $\mathcal{O}_{v_{E'}}$, and that $A_0[z] \subseteq D'[x_4]$. Conclude that part 3 of Proposition 12.49.1 needs the element $z'$. Hint: $vE' = \Gamma_p + \mathbb{Z}\sqrt 2$ by Lemma 12.48.2, part 3, and $\sqrt 3 \notin \mathbb{Q} + \mathbb{Q}\sqrt 2$.
2. In Example 12.49.6, check the inverse formulas of item 3 and the exponent of $h$. Then show that $R'$ is a punctual local ring of $A_0$ and write down the punctual ideal $J$ of Lemma 12.49.2, part 1. Hint: here $B^* = B'$, and $B'$ is generated over $A_0$ by $y'_1, \dots, y'_4$ and $y_4'^{-1}$.
3. Let $E = k(a, b)$, and let $v_E$ be the monomial valuation with $v(a) = 1$ and $v(b) = \sqrt 2$ (Lemma 12.48.2, part 4, over $k(a)$ with the $a$-adic valuation). Put $c = b - a$ and $D_0 = k[a, c]$. Show that $v(c) = 1$, that the center of $D_0$ is $(a, c)$ with a regular local ring, and that the values of the parameters $a, c$ span a space of dimension $1$ over $\mathbb{Q}$, while $vE$ has rational rank $2$. Conclude that the number $s$ in the proof of Theorem 12.49.5 can be smaller than $\operatorname{rr}(vE) + (n - m)$. Hint: $v(b - a) = \min(v(a), v(b))$, because the two values differ.

### What this section does not prove

- It proves nothing for valuations of rank one in dimension $4$ that are not product valuations, in particular for those of rational rank $1$ (Problem 12.49.9, items 1 and 3).
- It does not prove (★) for any factor of transcendence degree $3$ whose value group is not discrete.
- It does not decide whether the quadratic sequence of $A$ along the valuation of Example 12.38.29 reaches $\mathcal{O}_v$, and it does not use Corollary 14.42.6.
- It does not treat residue fields larger than $k$. For the valuations here $k_s = k$, so the residue condition and the split descent of kernel G are not tested.
- It does not touch the patching step (Problem 12.38.30, part 3, and Remark 14.42.8), $\mathrm{RelPrinc}_{4, \rm closed}(k)$, kernel P or Target T8 beyond the pointwise statements of Corollary 12.49.7.
- Nothing in this section is in Lean.

### Status

- Proposition 12.49.1: proved here, given Lemma 12.48.2 and Claims 2 and 3 of Example 12.38.29.
- Lemma 12.49.2: proved here, given Lemma 14.13.5 and Lemma 14.39.1.
- Remark 12.49.3: proved here, given Lemma 14.39.1 and [Mat, Theorem 13.5].
- Theorem 12.49.4: proved here, given Lemmas 12.48.3 and 12.48.4, Volume 5, Theorem 1.2.6, Steps 2 and 3 of the proof of Theorem 12.48.6, Proposition 14.41.4 and Step 1 of its proof, Lemma 12.49.2, Theorem 14.39.6, part 3, Lemma 14.13.5 and Corollary 12.48.7, part 1.
- Theorem 12.49.5: proved here, given the same results, with Volume 5, Theorem 1.2.6, replaced by the reaching hypothesis or by (★).
- Example 12.49.6: computed here by hand, and checked by machine. No result depends on it.
- Corollary 12.49.7: proved here, given Theorem 12.49.4, Corollary 14.38.7, Lemma 14.20.5, Lemma 14.42.3, Theorem 14.42.4, Lemma 12.38.15, Theorem 12.46.6, Corollary 12.48.7 and Claims 1 and 3 of Example 12.38.29. Item 2 assumes $k$ perfect.
- Remark 12.49.8: proved here, given Theorem 14.39.6, part 3.
- Problem 12.49.9: open.
- Problem 12.48.11, item 1, is answered: the product models are not cofinal (Proposition 12.49.1), and the statement that a positive answer would have given holds (Theorem 12.49.4 and Corollary 12.49.7).
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) A product decomposition must have at least one direction. Without this, the last claim of Proposition 12.49.1 is false. (2) In part 2 of Proposition 12.49.1, the equality $vE' = \Gamma_p$ needs $vF \cap \mathbb{Q} = \Gamma_p$, and we prove it. (3) The note said that $x_3$ has a nonzero dominant exponent in every decomposition. This holds for two directions only, and Exercise 1 gives the case of one direction. (4) The note stated, after Lemma 12.49.2, that the local ring of a chart $C[J/f]$ is a punctual local ring if and only if $f$ passes the test. This is false for $J$ not punctual (Remark 12.49.3, item 1), and Lemma 12.49.2 states the correct equivalence. (5) The note gave the wrong cone generators for the chart in two parameters, and it read the failure of that chart from the test. Remark 12.49.3, item 2, gives the generators $(1, 3)$ and $(1, 2)$ and proves the failure by Lemma 14.39.1. (6) The note said that every element of the center of $C$ is a unit times a monomial in the chart parameters. This is false for elements that are not among the chosen generators. The proof uses only $\mathfrak{c}R' \subseteq y'_1y'_2y'_3R'$. (7) The note gave $s$ in Theorem 12.49.5 as the rational rank of $vE$ plus $n - m$. The correct value uses the span of the values of the chosen parameters (Exercise 3). (8) Corollary 12.49.7, item 2, needs $k$ perfect, and the equality $k_s = k$ is Lemma 14.20.5, parts 1 and 3. (9) The note proved the last clause of Remark 12.49.8 by Theorem 14.39.6, part 2, which gives only punctual uniformization. We use part 3. (10) Example 12.49.6, item 4, now says why $R'$ is regular. We also dropped $0$ from the finite set $Z$ and an unused element from the set $P$ of the proof of Theorem 12.49.4.
- An outside expert has not read this section.

### Notes and references

The section answers Problem 12.48.11, item 1, and it goes around the negative answer. The product structure of the valuation of Example 12.38.29 is used once, to make the coefficients monomial on the surface factor. After that, a single toric chart in all the parameters is punctual for every affine model that it contains, by a radical test. The punctual toric charts of Proposition 14.41.4 and the reduction to good models of Theorem 14.39.6 are results of this project. The results of this section are results of this project, not in a journal. A referee of this project checked them.

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956), 321-348. Used: the theorem on quadratic sequences in dimension $2$, through Volume 5, Theorem 1.2.6, in Theorem 12.49.4.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Theorem 11.1.9, through Proposition 14.41.4, in Theorems 12.49.4 and 12.49.5.
- [Kuh00] F.-V. Kuhlmann, Valuation theoretic and model theoretic aspects of local uniformization, in: Resolution of Singularities (Obergurgl 1997), Progress in Mathematics 181, Birkhäuser (2000), 381-456, arXiv:1003.5689. Used: Example 27, through Example 12.38.29 and Corollary 12.48.7, in Proposition 12.49.1, Theorem 12.49.4 and Corollary 12.49.7.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press (1986). Used: Theorem 13.5 (the height of an ideal generated by $r$ elements is at most $r$), in Remark 12.49.3, and through Proposition 14.41.4. Theorems 14.2, 14.3 and 20.3 are used through Lemma 12.48.4.
