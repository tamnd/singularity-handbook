---
title: "Logarithmic extensions, dimension three and the open cases"
nodes: [SG000000BR, SG000000A7]
sources: [Pos24, Jac, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Logarithmic extensions, dimension three and the open cases

The tie lemma of Section 5.3 ends every nondegenerate logarithmic field. A degenerate logarithmic field can have bad tie branches, and the new points there are nilpotent. This section shows what such a point looks like when the logarithmic field is homogeneous: after one point blowup it is a *logarithmic extension* of a field in one dimension less (Proposition 5.6.1). We prove a lemma that controls logarithmic extensions under blowups of product centres (Lemma 5.6.4), and in dimension $3$ we reduce every homogeneous degenerate logarithmic field to one residual normal form, with the theorem of Posva on surfaces as the only outside input (Theorem 5.6.6). Then we compare the results of Sections 5.2 to 5.6 with the literature, collect what is proved for target G5.2 in the nilpotent order one case (Theorem 5.6.8), and give a precise list of what is open. This section is part of item G5.2-9 of the plan (tamnd/singularity-handbook#1399).

As in Sections 5.4 and 5.5, a claim is proved here, cited, open, or computed. A cited result carries the exact number of the statement in the source. We mark a number "not checked" when we could not compare it with the source. We did not run Lean for this section.

### Setting

We keep the Setting of Section 5.3. So $k$ is algebraically closed of characteristic $p$, $D_R$ is the saturated $p$-closed field on a regular local ring $R$, and $\nu$ is a valuation centred at $\mathfrak{m}$ with residue field $k$. The results on logarithmic fields of Section 5.3 hold in every dimension $n \ge 2$ (Lemma 5.3.9), and here we use them for $n = 3$ and $n = 4$. A logarithmic field $G = \sum_vf_v\theta_v$ is *homogeneous* if every $f_v = \ell_v(u) = (mu)_v$ is a linear form in the parameters. The linear fields of Theorem 5.3.12 give homogeneous logarithmic fields, and the test fields of the computed searches of Section 5.3 are of this kind.

### Homogeneous logarithmic fields after one point blowup

**Proposition 5.6.1 (the product structure).** Let $G = \sum_v\ell_v(u)\theta_v$ be a homogeneous logarithmic field in $n$ parameters, and assume $G = D_R$. Blow up the origin along $\nu$, with chart $x = u_{i_0}$ and residue vector $\tau$, and put $Y_j = y_j + \tau_j$ for $j \ne i_0$ and $Y_{i_0} = 1$. Then $G = xH$ with
$$H = \ell_{i_0}(Y)\,\theta_x + P, \qquad P = \sum_{j \ne i_0}Y_j\,(\ell_j - \ell_{i_0})(Y)\,\partial_{y_j}.$$
Here $P$ is a derivation of $k[y]$, in the $n - 1$ variables $y_j$, with coefficients of degree at most $2$, and $\ell_{i_0}(Y) \in k[y]$. The field $H$ is a multiple of the saturation, and if $P \ne 0$, then $P^p = \bar gP$ with $\bar g \in k[[y]]$.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* This is Lemma 5.3.9, part 2, with $B$ equal to all indices. Since $\ell_v$ is linear, $f_v = \ell_v(u) = x\,\ell_v(Y)$, so $\varphi_v = \ell_v(Y)$, which does not involve $x$. By the argument of Proposition 5.5.1, part 3, $H^p = gH$ with $g \in A$, where $A$ is the completed local ring of the blowup at the centre of $\nu$. The field $H$ maps $k[[y]]$ into itself and acts there as $P$. So $P^p(y_j) = gP(y_j)$ for all $j$. Write $g = \sum_ig_ix^i$ with $g_i \in k[[y]]$, and choose $j$ with $P(y_j) \ne 0$. The coefficients of $x^i$ for $i \ge 1$ give $g_iP(y_j) = 0$, so $g_i = 0$, and $g = g_0 \in k[[y]]$. $\square$

So after one point blowup a homogeneous logarithmic field in dimension $n$ is a logarithmic extension, in the sense of Definition 5.6.3, of a field $P$ of degree at most $2$ in dimension $n - 1$. In dimension $3$ this gives a precise picture of the bad tie branches.

**Corollary 5.6.2 (bad ties in dimension $3$).** In Proposition 5.6.1 let $n = 3$, and let the branch be bad with $T = \{j\}$, in the notation of Lemma 5.3.9. Let $k_0$ be the third index. Then the linear part of $H$ is
$$\bar y_j \mapsto \beta\,\bar y_{k_0}, \qquad \bar x \mapsto 0, \qquad \bar y_{k_0} \mapsto 0, \qquad \beta = \tau_j\,(m_{jk_0} - m_{i_0k_0}).$$
If $\beta \ne 0$, then $H$ is flag adapted of type $(2, 1)$ for the chain $y_j \mapsto \beta y_{k_0}$ and the singleton $x$, so Theorem 5.3.7 applies. If $\beta = 0$, then $e(H) \ge 2$.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* The branch is bad, so $m\tau = 0$ by Lemma 5.3.9, part 5. The coefficient of $\partial_x$ is $x\ell_{i_0}(Y)$, and $\ell_{i_0}(Y)$ has the constant term $(m\tau)_{i_0} = 0$. The coefficient of $\partial_{y_{k_0}}$ is $y_{k_0}(\ell_{k_0} - \ell_{i_0})(Y)$, because $\tau_{k_0} = 0$. So $V(x)$ and $V(y_{k_0})$ are invariant, and these rows of the linear part are $0$. The coefficient of $\partial_{y_j}$ is $Y_j(\ell_j - \ell_{i_0})(Y)$. Since $Y_{i_0} = 1$ is constant, $(\ell_j - \ell_{i_0})(Y)$ is the constant $(m\tau)_j - (m\tau)_{i_0} = 0$ plus the linear form $(m_{jj} - m_{i_0j})y_j + (m_{jk_0} - m_{i_0k_0})y_{k_0}$. So this coefficient lies in $(y_j, y_{k_0})$, and its linear part is $\tau_j(m_{jj} - m_{i_0j})\bar y_j + \beta\bar y_{k_0}$. The first term is $B(\tau)\bar y_j$, and $B(\tau) = 0$ because the $1 \times 1$ matrix $B(\tau)$ is nilpotent. This gives the linear part. If $\beta \ne 0$, then $H(y_j) \in (y_j, y_{k_0})$, $H(y_{k_0}) \in (y_{k_0})$ and $H(x) \in (x)$, which are the conditions of Definition 5.3.1. By Lemma 5.3.4, $H$ is a unit times $D_{R'}$, or $D_{R'}$ is smooth. If $\beta = 0$, the linear part of $H$ is $0$. $\square$

The important point is the absence of an $\bar x$ term in the linear part. For a logarithmic field that is not homogeneous, $\varphi_v$ depends on $x$ through the quadratic part of $f_v$. Then the linear part of the coefficient of $\partial_{y_j}$ becomes $\alpha\bar x + \beta\bar y_{k_0}$, and if $\alpha\beta \ne 0$, the tail $\alpha x + \beta y_{k_0}$ mixes two logarithmic parameters, and its hypersurface need not be invariant. In dimension $4$ the same happens even for homogeneous fields, with a tail $\beta y_{k_0} + \beta'y_{k_1}$. This is how points that are not flag adapted arise inside the logarithmic half. Example 5.3.19 comes from a homogeneous field in dimension $4$ in this way.

### Logarithmic extensions

**Definition 5.6.3 (logarithmic extension).** Let $R_0$ be a complete regular local ring of dimension $n - 1$ and $R = R_0[[w]]$. A *logarithmic extension* is a derivation $D = P + h\,\theta_w$ of $R$ with $P \in \operatorname{Der}(R_0)$, $h \in R_0$ and $\theta_w = w\partial_w$. We call $P$ the *base* of $D$.

Status: a definition. By Proposition 5.6.1, every bad branch of a point blowup of a homogeneous logarithmic field gives a logarithmic extension, with $w = x$, the base $P$ and $h = \ell_{i_0}(Y)$. The field of Example 5.3.19 is a logarithmic extension $D_3 + h\theta_{u_3}$ (Proposition 5.4.8, part 1).

**Lemma 5.6.4 (logarithmic extensions under blowups).** Let $D = P + h\theta_w$ be a saturated logarithmic extension with $P \ne 0$.

1. $D^p = cD$ with $c \in R$ if and only if $c \in R_0$, $P^p = cP$ and $h^p + P^{p-1}(h) = ch$.
2. Let $C_0 \subset \operatorname{Spec}R_0$ be a regular centre and $C = C_0 \times \operatorname{Spec}k[[w]]$, defined by the ideal $I_{C_0}R$. Let $\epsilon$ be the exceptional equation in a chart of the blowup of $C$. Write $P = \epsilon^aP_1$ with $a \in \mathbb{Z}$ and $\epsilon$ not dividing all coefficients of $P_1$. Then the saturated transform is
$$D_{R'} = \epsilon^{a - b}P_1 + (h/\epsilon^b)\,\theta_w, \qquad b = \min(a, \operatorname{ord}_\epsilon h),$$
again a logarithmic extension.
3. If $b = a$, and $P_1$ is a unit times a field that is smooth or multiplicative at the closed point, then $D_{R'}$ is smooth or multiplicative.
4. If $(h/\epsilon^b)(0) \ne 0$, then $D_{R'}$ is smooth or multiplicative.

Node: SG000000BR · Lean: none

Status: proved here. Part 2 is in the form of fix F2 of note 43a: research note 43 asked $P_1$ to be saturated, which is wrong in general, because $P$ itself need not be saturated, and $a$ can be negative.

*Proof.* 1. The derivation $D$ maps $R_0$ into $R_0$ and acts there as $P$. So $D^p = cD$ on $R_0$ means $P^p = cP$. Choose $f \in R_0$ with $P(f) \ne 0$. Then $cP(f) = P^p(f) \in R_0$, and comparing the coefficients of $w^i$ gives $c \in R_0$. On $w$, put $D^i(w) = wq_i$. Then $q_1 = h$ and $q_{i+1} = D(q_i) + hq_i = (P + h)(q_i)$, where $P + h$ is the operator $f \mapsto P(f) + hf$ on $R_0$. So $q_p = (P + h)^{p-1}(h) = (P + h)^p(1)$. In the ring of differential operators the commutator of $P$ and the multiplication by $f$ is the multiplication by $P(f)$, and multiplications commute. Jacobson's formula for $p$-th powers [Jac] then gives $(P + h)^p = P^p + h^p + P^{p-1}(h)$, because all commutators with two or more factors $h$ vanish. Hence $D^p(w) = w(h^p + P^{p-1}(h))$, and $D^p(w) = cD(w) = chw$ if and only if $h^p + P^{p-1}(h) = ch$. Both $D^p$ and $cD$ are derivations of $R$, so they are equal if they agree on $R_0$ and on $w$.

2. The blowup of $C$ is the base change of the blowup of $C_0$, so $w$ stays a parameter and $\theta_w$ does not change. The base $P$ extends to a rational derivation of the blowup of $\operatorname{Spec}R_0$, and $P = \epsilon^aP_1$ in the chart. The saturation divides $D = \epsilon^aP_1 + h\theta_w$ by a generator of the smallest principal ideal that contains all coefficients. Let $\pi$ be a prime of the new ring, other than $\epsilon$, that divides all coefficients. The coefficient of $\partial_w$ is $hw$, and $w$ does not divide the coefficients of $P_1$, which do not involve $w$, so $\pi$ divides $h$ and the coefficients of $P_1$. Since $\pi \ne \epsilon$, the local ring at $\pi$ is the local ring of $R$ at the height one prime $\pi \cap R$, by the isomorphism outside the exceptional divisor. So a generator of $\pi \cap R$ divides $h$ and all coefficients of $P$, which contradicts the saturation of $D$. Hence only $\epsilon$ can divide all coefficients. The smallest order of a coefficient of $\epsilon^aP_1$ along $\epsilon$ is $a$, and the order of $hw$ is $\operatorname{ord}_\epsilon h$. This gives $b$ and the formula.

3. Now $D_{R'} = P_1 + h_1\theta_w$ with $h_1 = h/\epsilon^a$. If $P_1$ is smooth, then $D_{R'}(s) = P_1(s)$ is a unit for some $s$. Otherwise $P_1$ is singular and its linear part $L_1$ is semisimple and not zero, by Lemma 5.2.7, part 4. The field $D_{R'}$ maps the parameters $s$ of the base to $P_1(s)$, which does not involve $w$, and maps $w$ to $h_1w$. So its linear part is $L_1 \oplus h_1(0)$ on $\mathfrak{m}_0/\mathfrak{m}_0^2 \oplus k\bar w$. This is semisimple and not zero, and $D_{R'}$ is multiplicative by Lemma 5.2.7, part 4.

4. Put $h_1 = h/\epsilon^b$. If $D_{R'}$ is smooth, there is nothing to prove. Otherwise $D_{R'}$ is singular, and its linear part maps $\bar w$ to $h_1(0)\bar w$ and maps the parameters of the base into the span of their own classes. So the linear part is block triangular with the eigenvalue $h_1(0) \ne 0$. It is not nilpotent, so $e(R') = 1$. By Lemma 5.2.7, parts 2 and 4, $c_{R'}(0) \ne 0$, so $D_{R'}$ is multiplicative. $\square$

So a logarithmic extension ends if its base ends with no mismatch $b < a$, or if the mismatch comes with $h_1(0) \ne 0$. The field of Example 5.3.19 shows the remaining case. There $P = D_3$, $C_0 = \Gamma$, and $D_3$ becomes $\epsilon P_1$ with $P_1$ smooth after one blowup (Proposition 5.4.8, part 3), so $a = 1$. But $h = u_0 - 2u_1 + 2u_2$ is not divisible by $\epsilon$, so $b = 0$ (Proposition 5.4.8, part 4), and $h$ vanishes at every point over the origin. Section 5.4 ends this field by other centres.

**Remark 5.6.5 (the exceptional divisor is not a first integral).** Let $D = \epsilon^cP_1 + h_1\theta_w$ be a saturated $p$-closed logarithmic extension, where $c \ge 1$, $\epsilon \in R_0$ is a prime element, $\epsilon \nmid h_1$, and $P_1$ is smooth with $P_1^p = c_0P_1$. Then $P_1(\epsilon) \ne 0$. So the exceptional divisor is not a first integral of $P_1$.

Node: SG000000BR · Lean: none

Status: proved here. This is Remark 4.5 of research note 43 with fix F3 of note 43a: the note asked for parameters with $\epsilon \in k[[b]]$, which does not follow, and it needs $\epsilon$ prime (or a condition on the multiplicities). After one blowup the exceptional equation is a prime, so the condition holds in the residual case.

*Proof.* Assume $P_1(\epsilon) = 0$. Then $\epsilon^c$ commutes with $P_1$ as an operator, so $(\epsilon^cP_1)^j = \epsilon^{cj}P_1^j$ for all $j$, and $(\epsilon^cP_1)^p = \epsilon^{c(p-1)}c_0\,(\epsilon^cP_1)$. So the multiplier of $D$ is $\epsilon^{c(p-1)}c_0$, and Lemma 5.6.4, part 1, reads $h_1^p + \epsilon^{c(p-1)}P_1^{p-1}(h_1) = \epsilon^{c(p-1)}c_0h_1$. Hence $\epsilon$ divides $h_1^p$, and since $\epsilon$ is prime, $\epsilon$ divides $h_1$. This is a contradiction. $\square$

In Example 5.3.19 the exceptional parameter $u_2$ of the chart $u_2$ is indeed not a first integral of the smooth field $P_1$.

### Dimension three: the reduction to the residual form

The base of a logarithmic extension in dimension $3$ is a plane field. For plane fields we use the theorem of Posva [Pos24, Theorem 4.0.1]. We state it in the form that we use. Let $S$ be a normal surface over an algebraically closed field of characteristic $p$, and let $\mathcal{F}$ be a 1-foliation of rank one on $S$, that is, a saturated subsheaf of $T_S$ of rank one that is closed under brackets and $p$-th powers. Then there is a projective birational morphism $f : S' \to S$ such that $S'$ is regular, $f$ is an isomorphism over the locus where $\mathcal{F}$ is at worst multiplicative, and $f^*\mathcal{F}$ is at worst multiplicative. Here a point is at worst multiplicative if $\mathcal{F}$ is regular there, or formally generated there by $x\partial_x + \lambda y\partial_y$ with $\lambda \in \mathbb{F}_p^\times$. This is the scheme level result for surfaces in Theorem 3.6.1, part 1, and the referee of note 43 checked it against version 2 of [Pos24]. A field formally generated by $x\partial_x + \lambda y\partial_y$ with $\lambda \ne 0$ has a semisimple nonzero linear part, so it is multiplicative in the sense of Definition 5.2.6.

**Theorem 5.6.6 (the reduction in dimension $3$).** Let $n = 3$, let $G$ be a homogeneous degenerate logarithmic field with $G = D_R$, and let $\nu$ be a valuation centred at the origin with residue field $k$. Blow up the origin along $\nu$. Then either the new point is smooth or multiplicative, or after finitely many further blowups of regular invariant curves through the centre of $\nu$, the field is smooth or multiplicative or it is a *residual logarithmic extension*: a field
$$D = g'P_1 + h'\theta_x,$$
where $P_1$ is a saturated plane field that is smooth or multiplicative, $g', h' \in \mathfrak{m}$ are elements of the base with no common factor, and $x$ is the exceptional parameter of the point blowup.

Node: SG000000BR · Lean: none

Status: proved here, as a reduction. It cites [Pos24, Theorem 4.0.1] (verified by the referee of note 43, against version 2 of the paper) and the theorem of Zariski that a birational morphism of regular surfaces factors into point blowups [Har, Chapter V, Section 5]. The proof is the one of fix F4 of note 43a. Research note 43 applied Posva's theorem to the saturation of $P$ and Lemma 5.6.4 to $P$, did not say which point blowups the threefold follows, and could blow up a curve that is not invariant. Whether residual logarithmic extensions end is open (open case 3 below).

*Proof.* By Proposition 5.6.1, at the centre of $\nu$ on the blowup either the transform is smooth or multiplicative, or the field is $H = \ell_{i_0}(Y)\theta_x + P$, a logarithmic extension with the base $P$ on $\mathbb{A}^2 = \operatorname{Spec}k[y]$ and $h = \ell_{i_0}(Y)$. If $P = 0$, then the saturation of $H$ is $\theta_x$, which is multiplicative. Let $P \ne 0$, and write $P = gP_s$ with $g \in k[y]$ and $P_s$ a polynomial field whose two coefficients have no common factor in $k[y]$. They have no common factor in $k[[y]]$ either: two coprime polynomials in two variables have finitely many common zeros, so $k[[y]]$ modulo the two coefficients has finite dimension, which is false if they have a common prime factor. A prime that divides all coefficients of $H$ is not $x$, because $x$ does not divide the coefficients of $P$. So it divides elements of $k[[y]]$, and its reduction modulo $x$ shows that the greatest common divisor of the coefficients of $H$ is a greatest common divisor $\delta \in k[[y]]$ of $h$ and $g$. Hence the saturated field at the centre of $\nu$ is $D_0 = g_0P_s + h_0\theta_x$ with $g_0 = g/\delta$ and $h_0 = h/\delta$, which have no common factor.

The sheaf $\mathcal{F} = \mathcal{O}P_s$ is a 1-foliation of rank one on $\mathbb{A}^2$. It is saturated because the coefficients of $P_s$ have no common factor, and it is closed under brackets because $[aP_s, bP_s] = (aP_s(b) - bP_s(a))P_s$. It is closed under $p$-th powers: by Hochschild's formula [Jac], $(gP_s)^p = g^pP_s^p + (gP_s)^{p-1}(g)P_s$, and $P^p = \bar gP$ by Proposition 5.6.1, so $P_s^p$ is a rational multiple of $P_s$. Since $P_s^p$ has polynomial coefficients and the coefficients of $P_s$ have no common factor, the multiple is a polynomial. The same formula shows that $(aP_s)^p \in \mathcal{O}P_s$ for every $a$.

Apply [Pos24, Theorem 4.0.1] to $\mathcal{F}$ and factor $f = \pi_1 \circ \cdots \circ \pi_N$ into point blowups, $\pi_i : S_i \to S_{i-1}$ with $S_0 = \mathbb{A}^2$. The restriction of $\nu$ to $k(y)$ is centred at the origin $q_0$ of $\mathbb{A}^2$ and has residue field $k$, so its centre $q_i$ on $S_i$ is a closed point. Let $P_i$ be the saturated transform of $P_s$ at $q_i$. Let $i_0$ be the first index such that $P_{i_0}$ is smooth or multiplicative at $q_{i_0}$. It exists, because $f^*\mathcal{F}$ is at worst multiplicative at $q_N$.

We follow the surfaces by the threefolds $S_i \times \mathbb{A}^1_x$ near the centre of $\nu$. For $i < i_0$: if $q_i$ is the centre of $\pi_{i+1}$, blow up the curve $\{q_i\} \times \mathbb{A}^1_x$; if not, do nothing, because $\pi_{i+1}$ is an isomorphism near $q_i$. Each curve is regular and passes through the centre of $\nu$. By induction, near the centre of $\nu$ the field has the form $D_i = g_iP_i + h_i\theta_x$, with $g_i, h_i$ in the completed local ring of $S_i$ at $q_i$ and with no common factor. This holds for $i = 0$, with $P_0 = P_s$. At step $i < i_0$ the field $P_i$ is singular at $q_i$, so $P_i(\mathfrak{m}_{q_i}) \subseteq \mathfrak{m}_{q_i}$, and $D_i$ maps the ideal $\mathfrak{m}_{q_i}$ of the curve into itself. So the curve is invariant. A derivation that maps $\mathfrak{m}_{q_i}$ into itself extends to a regular derivation of the blowup, so $P_i = \epsilon^aP_{i+1}$ with $a \ge 0$. Lemma 5.6.4, part 2, applied to the base $g_iP_i = (g_i\epsilon^a)P_{i+1}$, gives $D_{i+1} = g_{i+1}P_{i+1} + h_{i+1}\theta_x$ with $g_{i+1} = g_i\epsilon^{a - b}$ and $h_{i+1} = h_i/\epsilon^b$, where $g_i$ now means the total transform, and by its proof $g_{i+1}$ and $h_{i+1}$ have no common factor.

At $q_{i_0}$ the field is $D = g'P_1 + h'\theta_x$ with $P_1 = P_{i_0}$ smooth or multiplicative, and $g', h'$ with no common factor. If $g'(q_{i_0}) \ne 0$, then the base $g'P_1$ is a unit times $P_1$, and the proof of Lemma 5.6.4, part 3, shows that $D$ is smooth or multiplicative. If $h'(q_{i_0}) \ne 0$, the proof of Lemma 5.6.4, part 4, shows the same. The remaining case is $g', h' \in \mathfrak{m}$, which is the residual form. $\square$

Two remarks on this reduction.

1. Posva's theorem is global and gives no control of the centres in terms of the foliation. We use it only for existence. For a base of degree at most $2$ with nilpotent linear part a direct proof, in the style of the cusp field (Theorem 5.4.7), seems likely, but we do not give one.
2. Point blowups keep the property "smooth or multiplicative" for plane fields: the blowup of a smooth point gives a field of the form $y\partial_y - v\partial_v$ or $\partial_u$, and the blowup of $\lambda_1y_1\partial_{y_1} + \lambda_2y_2\partial_{y_2}$ gives a diagonal field again, or a smooth field after saturation when $\lambda_1 = \lambda_2$. So in dimension $3$ one can first make the curve $g'h' = 0$ a normal crossings curve by more point blowups of the base, and then the residual case becomes $D = \epsilon^cP_1 + \epsilon'^d\eta\,\theta_x$ with $\eta$ a unit, coordinates $\epsilon, \epsilon'$ of the base and exponent vectors $c, d$ with $\min(c_i, d_i) = 0$. This normal form has finitely many discrete parameters, and it is the natural next target. We do not prove that the normal crossings step keeps the curve centres invariant.

### Comparison with the literature

We list what we use from the literature, and what we checked. Only [Pos24] is a record of the map; the other papers are named here for comparison.

- Surfaces. In characteristic $0$, Seidenberg proved that point blowups reduce every plane vector field to simple singularities (A. Seidenberg, Amer. J. Math. 90 (1968)). In characteristic $p$, Posva proves the scheme level result for rank one 1-foliations on normal surfaces [Pos24, Theorem 4.0.1], and with weighted blowups a full resolution on tame Deligne-Mumford stacks [Pos24, Theorem 4.0.3, number not checked]. Posva states that there is no such result for fields that are not $p$-closed [Pos24, Remark 1.0.3, number not checked].
- Threefolds. Posva proves the scheme level result for corank one 1-foliations on normal threefolds [Pos24, Theorem 5.1.1, verified by the referee of note 43]. A vector field on a threefold gives a foliation of rank one, so of corank two. For these, Posva gets a resolution on tame Deligne-Mumford stacks for $p > 2$ [Pos24, Theorem 5.2.1, number not checked], and he leaves the scheme case open [Pos24, Remark 5.2.2, number not checked]. So the scheme level case of target G5.2 for $n = 3$ is not in the literature. Theorem 3.6.1 of this volume states this scope.
- Characteristic $0$ in dimension $3$. Cano proves the reduction of singularities of codimension one foliations on threefolds (F. Cano, Ann. of Math. 160 (2004)). Cano, Roche and Spivakovsky prove local uniformization for line foliations on threefolds, with log-elementary points as the end state (F. Cano, C. Roche, M. Spivakovsky, RACSAM 108 (2014)). Their end state is weaker than ours (Remark 5.4.3). Panazzolo proves that real analytic vector fields in dimension $3$ become elementary after weighted blowups (D. Panazzolo, Acta Math. 197 (2006)), and McQuillan and Panazzolo give the version on stacks (M. McQuillan, D. Panazzolo, J. Differential Geom. 95 (2013)). The example of Sancho and Sanz shows that weighted blowups are necessary in characteristic $0$ for elementary end states. We have not checked the statement numbers of these papers, except the definition of log-elementary of Cano, Roche and Spivakovsky, which we cite through research note 43 (Remark 5.4.3).
- What transfers. The end state "smooth or multiplicative" of target G5.2 is Posva's "at worst multiplicative" (Lemma 5.2.7, part 4). Weighted blowups are excluded in G5.2, so Posva's stack results, Panazzolo's theorem and the work of McQuillan and Panazzolo are not usable as they stand. The $p$-closed members of the Sancho and Sanz family end with ordinary blowups of regular invariant centres (Proposition 5.4.16), and so does the point of Example 5.5.11, which shows the same mechanism. So the characteristic $0$ obstruction does not refute G5.2.

### The assembly

**Theorem 5.6.7 (dimension three, homogeneous).** Let $n = 3$, let $G = D_R$ be a homogeneous logarithmic field, and let $\nu$ be a valuation centred at the origin with residue field $k$. If $G$ is nondegenerate, then $D$ ends along $\nu$ after one blowup of $V(u_A)$. If $G$ is degenerate, then $D$ ends along $\nu$ after finitely many blowups of regular invariant centres, or reaches a residual logarithmic extension.

Node: SG000000BR · Lean: none

Status: proved here, from Corollary 5.3.10 and Theorem 5.6.6. The second part depends on [Pos24, Theorem 4.0.1].

*Proof.* If $G$ is nondegenerate, Corollary 5.3.10 applies; the lemmas of Section 5.3 that it uses hold in every dimension. If $G$ is degenerate, Theorem 5.6.6 applies. $\square$

**Theorem 5.6.8 (what is proved for G5.2 in the nilpotent order one case).** Let $D_R$ be saturated and $p$-closed with $e(R) = 1$ and nonzero nilpotent linear part, in dimension $4$, and let $\nu$ be a valuation centred at $\mathfrak{m}$ with residue field $k$. Then $D$ ends along $\nu$ after finitely many blowups of regular invariant centres in the cases of Theorem 5.3.20 and in each of the following cases.

1. $D_R$ is flag adapted of type $(4)$ with $p \ge 5$, and $(K, c)$ is not one of the patterns of case 1 or case 2 of Theorem 5.3.16, part 2. Case 3 does not occur (Theorem 5.5.3).
2. $D_R$ is a $p$-closed member $D_d$ of the case 1 family of Section 5.5 ($p = 5$, $K = 4$), with at most $9$ blowups (Corollary 5.5.9).
3. $D_R$ is the cusp field of Example 5.2.21, with $3$ blowups (Theorem 5.4.7), or the field of Example 5.3.19, with at most $8$ blowups (Corollary 5.4.12). Neither is flag adapted.
4. $D_R$ is a field $X$ of the Sancho and Sanz family of Proposition 5.4.16 with $a_0 = 0$ and $\beta = -\alpha$, with a fourth parameter, after $3$ blowups (Proposition 5.4.16, part 3). These are $p$-closed, and the point is not flag adapted when $\alpha \ne 0$.
5. The process meets a point where Lemma 5.4.2 (log-elementary points), Lemma 5.4.6 (monomial pencils) or Corollary 5.4.14 (no common zero of the initial forms) applies.

Node: SG000000BR · Lean: none

Status: proved here, from the results named. The scope is the scope of each result: Theorem 5.3.16, part 1, needs rank one, and the other results hold for every valuation centred at the origin with residue field $k$. Theorem 5.4.11, and so Corollary 5.4.12, rests in its last step on a hand computation that the referee of note 43 did not redo (Section 5.4).

*Proof.* Part 1 is Theorem 5.3.16 with Theorem 5.5.3. The other parts are the results named. $\square$

So Conjecture 5.2.11 holds for these fields. In all of them the centres are regular, invariant, pass through the centre of $\nu$, and are not weighted.

### Open cases

Each item is open. The plan files them as research issues of milestone G5. This list replaces the list of Section 5.3 for the nilpotent order one case in dimension $4$.

1. Case 1 tie points outside the family $D_d$ (part of tamnd/singularity-handbook#1301). For every flag adapted field of type $(4)$ in case 1 the line $\Gamma_a$ lies in the singular locus of the tie field (Remark 5.5.14). A precise question: does one blowup of $\Gamma_a$, followed by the tools of Sections 5.3 and 5.4, end every case 1 tie point, for every $p \ge 5$ and every $K \equiv -1$? The proof of Theorem 5.5.8 uses the triangular form of the family, which is lost in general. Theorem 5.7.3 answers this in part: one blowup of $\Gamma_a$ leaves at most an (S1) point of type $(4)$ and an (S2) point of type $(3, 1)$, for every case 1 tie point and in every characteristic. Sections 5.7 and 5.9 end these points in two larger families at $p = 5$ (Corollaries 5.7.13 and 5.9.11). The (S1) and (S2) points of general fields remain open.
2. Case 2 tie points with perturbations (part of #1301). The tie point is of type $(3, 1)$ (Corollary 5.5.5), and it is flag adapted in the pure family (Proposition 5.5.6), where the computed checks `t30.py` and `c10.py` find that it ends. With terms of higher order in $x$ the point need not be flag adapted, and no proof is known. Section 5.8 finds a line of good points in the singular locus of every case 2 tie point (Proposition 5.8.1) and ends a perturbed family at $p = 5$ by a non linear change of parameters (Proposition 5.8.5); the general case remains open (Remark 5.8.6).
3. Residual logarithmic extensions (part of #1301). In dimension $3$ these are the fields $g'P_1 + h'\theta_x$ of Theorem 5.6.6. Remark 5.6.5 shows that $p$-closedness forces strong conditions on $h'$, which suggests an induction on the order of $h'$. In dimension $4$ the base $P$ is a field of degree at most $2$ on a threefold, and no scheme level resolution of rank one foliations on threefolds is known (Theorem 3.6.1). The computed searches of Section 5.3 in dimension $3$ ended every field they met; they do not prove this case.
4. E-fields whose free coefficients have order exactly $d$ along the candidate centre (Remark 5.4.15). The natural centres $V(u_B, w_C)$ mix the divisor and the free parameters, and one needs a Newton polyhedron for the pair. This case contains the points that are not flag adapted, and it contains open case 3 of Section 5.3.
5. Points that are not flag adapted, in general (tamnd/singularity-handbook#1300 and #1302). The cusp field, Example 5.3.19, Example 5.5.11 and the Sancho and Sanz fields suggest a conjecture: at a nilpotent $p$-closed point that is not flag adapted, either a regular component of the singular locus through the point is the right centre (after a change of parameters that makes it a coordinate subspace, and possibly without being a chain centre, as for $\Gamma_a$ in Theorem 5.5.8), or the degree $2$ obstruction of the linear chain is a nonzero product of kernel parameters, and the blowup of the regular invariant curve on which the chain and the obstruction vanish lowers the type of the obstruction. In all examples of Sections 5.4 and 5.5 the right first centre is a regular invariant curve or surface inside the singular locus or inside the zero set of the degree $2$ obstruction. At a tie point the natural candidates are the lines on which $P_{K,t}$ vanishes. This conjecture is false as stated. Research note 51 gives the counterexample, and its referee report, note 51a, confirms it: the point $D_7$ of Example 5.9.18 at $p = 7$ is nilpotent, saturated, $p$-closed and of type $(4)$, it has no flag, algebraic or formal, its singular locus is the point alone, and its degree $2$ obstruction $-3[z_1z_3]$ is not a product of kernel parameters. Two point blowups make it flag adapted at all its points of type $(4)$, and they leave one point $Q$ of type $(2, 1, 1)$ with no flag (Remark 5.9.20). The point $Q$ ends after the blowups of $Q$ and of a surface in the singular locus, which resolve a weighted blowup, and the chain sequence of a flag at the one point that is left, so $D_7$ ends after at most $7$ blowups along each valuation with residue field $k$ (Section 5.10, Theorem 5.10.17 and Corollary 5.10.18). Points with no flag in general stay open (Problem 5.10.34). At $p = 5$ the degree $2$ obstruction vanishes at every point of type $(4)$ (Proposition 5.9.19). Whether the pair $\operatorname{inv}$ of Definition 5.9.13 drops at the end points of every block is open (Remark 5.9.15, Problem 5.9.16).
6. The general monomial ideal $F$ of Section 5.3, open case 4, is unchanged.

With these open cases, target G5.2 in dimension $4$ for nilpotent linear part is not yet a theorem. No counterexample is known. Every example studied in Sections 5.2 to 5.6 ends by blowups of regular invariant centres along every valuation centred at the origin with residue field $k$.

### Exercises

1. In Proposition 5.6.1, take $n = 3$ and the linear part matrix $m$ with the rows $(1, 0, 0)$, $(-1, 1, 0)$, $(0, -1, 1)$. Compute $P$ in the chart $u_1$ with $\tau = (1, 0, 0)$.
2. Prove Jacobson's formula $(P + h)^p = P^p + h^p + P^{p-1}(h)$ for $p = 3$ by direct expansion.
3. Let $P = y_2\partial_{y_1}$ and $h = y_1$. Blow up the origin of the base and show that in the chart $y_1$ we get $a = 0$ and a field $P_1$ that is not saturated. This is the example of fix F2.
4. Let $P = \partial_{y_1}$. Blow up the origin of the base and show that $a = -1$ in the chart $y_1$. Explain why the proof of Theorem 5.6.6 never blows up such a point.
5. Show that $\theta_x = x\partial_x$ is multiplicative in dimension $3$.
6. Check Remark 2 after Theorem 5.6.6 for the blowup of $y_1\partial_{y_1} + 2y_2\partial_{y_2}$ at the origin.

### What this section does not prove

- It does not prove that residual logarithmic extensions end, in dimension $3$ or $4$.
- It does not give a version of Theorem 5.6.6 in dimension $4$, or for logarithmic fields that are not homogeneous.
- It does not prove the conjecture of open case 5.
- It gives no Lean proof.

### Status

- Proposition 5.6.1, Corollary 5.6.2, Lemma 5.6.4 and Remark 5.6.5 are proved here.
- Theorem 5.6.6 is proved here as a reduction. It cites [Pos24, Theorem 4.0.1] and the factorization of birational morphisms of regular surfaces.
- Theorems 5.6.7 and 5.6.8 are proved here from the results named, with the dependence on Theorem 5.4.11 stated there.
- The open cases are open.

### Notes and references

- [Pos24] Q. Posva, arXiv:2405.05735, version 2 (2025). Used: Theorem 4.0.1 (rank one 1-foliations on normal surfaces), checked against version 2 by the referee of note 43, and Theorem 5.1.1 (corank one on threefolds), also checked. The numbers Theorem 4.0.3, Theorem 5.2.1, Remark 5.2.2 and Remark 1.0.3 are not checked.
- [Jac] N. Jacobson, Lectures in Abstract Algebra III. Used: Jacobson's formula for $p$-th powers of a sum, and Hochschild's formula for $(hD)^p$.
- [Har] R. Hartshorne, Algebraic Geometry, Chapter V, Section 5: the theorem of Zariski that a birational morphism of regular projective surfaces factors into point blowups. We use it for the projective birational morphism $f$, after a compactification of $\mathbb{A}^2$. We did not check the statement number.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: completions and factorial regular local rings.
- The results come from research note 43 (Section 4 and Sections 7 and 8) with fixes F2, F3, F4 and F5 of its referee report, note 43a, and from research note 46 (Remark 2.4, Remark 2.5 and Section 6) with its referee report, note 46a. The open list joins the lists of notes 43 and 46.
