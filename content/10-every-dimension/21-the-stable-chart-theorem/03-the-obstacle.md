---
title: The obstacle
nodes: [SG0V102108, SG0V102109, SG0V10210A]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## The obstacle

This section describes how a proof of Statement C is meant to go, which of its steps are proved and which are not. We prove the steps that are short. Everything else is described in prose or asked as a Question, and nothing in the section is stated as a result unless it is proved. Two examples recur: the point of corank one of Example 18.3.9, with the solutions of Example 21.2.3 and Worked example 20.4.6, and the Abhyankar point E4 of Example 21.1.9.

The plan has four layers. A translation is realized as an embedding by evaluating its parameter at a Gauss element, which needs control of radii. At a point of corank $0$ a chart exists and the task is to make it stable. At a point of positive corank the translations and flows are assembled into one action, new Gauss variables are adjoined, and the field $K_0$ is replaced by an image of smaller corank; this is the push, and the induction runs on the corank. The action itself comes from an additive cover of the flows. We take the layers in this order, in Parts 1 to 5, and Part 6 lists what is missing. Two last subsections explain why the perfect form of Statement C is not known to give the F-finite form, and state the question of stable refinements raised in Part 3.

### Part 1: translations as flows, and realization

A coordinate translation is formal: it is a ring map $K \to K[[X]]$. A flow in Section 20.2 is an automorphism of $\hat\Omega$, obtained from a formal object by evaluating its parameter. The first step of a proof turns translations into embeddings in the same way, and below the radius this step is proved.

Let $\alpha$ be a coordinate translation along $\xi_l$ of a regular local chart of $K$, so that $\alpha(\xi_l) = \xi_l + n_lX$ and $\alpha$ fixes the other coordinates, and suppose $r(\alpha) > 0$. Let $0 < \rho < r(\alpha)$ and let $b$ be a Gauss element of radius $\rho$ over $K$ (Theorem 5.2.6). For $f \in K$ put
$$Q_b(f) = \sum_{e \ge 0}\operatorname{coeff}_e\alpha(f)\,b^e.$$
We claim that $Q_b$ is an isometric $k$-embedding of $K$ into $\hat\Omega$, with $Q_b(\xi_l) = \xi_l + n_lb$, $Q_b(\xi_m) = \xi_m$ for $m \ne l$, and $|Q_b(f) - f| \le (\rho/r(\alpha))\,|f|$ for all $f$.

By Remark 21.1.6 (a), $\alpha$ is norm-nonincreasing at $r(\alpha)$, so $|\operatorname{coeff}_e\alpha(f)|\,\rho^e \le |f|\,(\rho/r(\alpha))^e$, which tends to $0$; since $\hat\Omega$ is complete, the series converges. Let $\mathcal A_\rho$ be the set of series $G = \sum_eG_eX^e \in K[[X]]$ with $|G_e|\rho^e \to 0$. It is a ring, since $\|GG'\|_\rho \le \|G\|_\rho\|G'\|_\rho$ and the same estimate applied to the tails shows that the coefficients of $GG'$ again satisfy $|(GG')_e|\rho^e \to 0$; and evaluation $G \mapsto G(b)$ is a ring map on $\mathcal A_\rho$, because the Cauchy product of two convergent series in a complete non-Archimedean field converges to the product of their sums. For $G \in \mathcal A_\rho$ we have $|G(b)| = \|G\|_\rho$. Indeed, if $G \ne 0$ the maximum $\mu = \max_e|G_e|\rho^e$ is attained, and some $E$ has $|G_e|\rho^e < \mu$ for $e > E$; the truncation $\sum_{e \le E}G_eb^e$ has absolute value $\mu$ by the Gauss property, and the tail has absolute value less than $\mu$. Now $\alpha$ is a ring map into $\mathcal A_\rho$, so $Q_b$ is a ring map, it fixes $k$ because $\alpha$ does, and $|Q_b(f)| = \|\alpha(f)\|_\rho = |f|$, since the term $e = 0$ is $f$ and the others are at most $|f|$. The terms with $e \ge 1$ give $|Q_b(f) - f| \le \max_{e \ge 1}|f|(\rho/r(\alpha))^e = (\rho/r(\alpha))|f|$. $\square$

So below its radius a translation is realized by an isometric embedding that moves every element by less than its size. A proof of Statement C works with all translations at once, at their working radii $\varrho_l = \min(\operatorname{cap}(\alpha_l), r(\alpha_l))$. It adjoins auxiliary Gauss variables $b_0, b_1, \dots, b_m$: one variable $b_l$ for each translation $\alpha_l$, with radius just below $\varrho_l$, and one more, $b_0$, through which the flows are compared; by Lemma 21.1.7 (a) they can be chosen to form a Gauss tuple over $K(a)$. Two points of this step are open. The first is that $K(b)$ is again full; fullness is not known to pass to Gauss extensions. The second is that the realization of a formal flow at a Gauss parameter is unique among bounded algebraic series.

The second point needs care already in the simplest case. Consider the equation $h^p - h = X$ over $\mathbb F_p[[X]]$, and put $h_0 = -\sum_{e \ge 0}X^{p^e}$. Since the $p$-th power map is additive,
$$h_0^p - h_0 = -\sum_{e \ge 1}X^{p^e} + \sum_{e \ge 0}X^{p^e} = X.$$
For $\epsilon \in \mathbb F_p$ we have $(h_0 + \epsilon)^p - (h_0 + \epsilon) = h_0^p - h_0 + \epsilon^p - \epsilon = X$, so the $p$ series $h_0 + \epsilon$ are all the roots of $Z^p - Z - X$, all of them in $\mathbb F_p[[X]]$ and algebraic over $\mathbb F_p(X)$. Exactly one, $h_0$, lies in $X\mathbb F_p[[X]]$. For $0 < \rho < 1$ the Gauss norms are $\|h_0\|_\rho = \rho$ and $\|h_0 + \epsilon\|_\rho = 1$ for $\epsilon \ne 0$. Now evaluate at $b \in \hat\Omega$ with $|b| = \rho$. The roots of $Y^p - Y = b$ in $\hat\Omega$ are $h_0(b) + \epsilon$. The terms of $h_0(b)$ have absolute values $\rho^{p^e}$, of which the first is the largest, so $|h_0(b)| = \rho < 1$, while $|h_0(b) + \epsilon| = 1$ for $\epsilon \ne 0$. So the equation alone does not determine the series, nor the realization: each of the $p$ roots is an algebraic series, and each of their values is a root in $\hat\Omega$. What singles out $h_0$ is a bound, $\|h_0\|_\rho < 1$, and what singles out $h_0(b)$ is the bound $|h_0(b)| < 1$.

This is the situation of Example 18.5.3. A Hasse-Schmidt map $\theta$ of $K$ extends to $L = K(z)$, $z^p - z = h$, by $\Theta(z) = z + \Lambda$ with $\Lambda = -\sum_{j \ge 0}\delta^{p^j}$ and $\delta = \theta(h) - h$ (Proposition 18.5.4). If $\|\delta\|_\rho < 1$, then $\|\delta^{p^j}\|_\rho \le \|\delta\|_\rho^{p^j}$, the series $\Lambda$ converges for $\|\cdot\|_\rho$, and $\Lambda(b) = -\sum_j\delta(b)^{p^j}$ satisfies $|\Lambda(b)| < 1$. The realization must send $z$ to a root of $Y^p - Y = Q_b(h)$, and among these roots $z + \Lambda(b) + \epsilon$ only $z + \Lambda(b)$ is at distance less than $1$ from $z$ (Exercise 21.5.6 has the details). For an Artin-Schreier extension the bound therefore decides. For a general finite extension there is no such closed formula, and the uniqueness of realizations among bounded algebraic series is not proved.

### Part 2: radii

Two facts about radii are proved. At its radius a translation is norm-nonincreasing (Lemma 18.3.3 and Remark 21.1.6 (a)). And radii and tightness are invariant under transport by isometries: if $\tau$ is an isometric $k$-isomorphism from $K$ onto a subfield $K'$ and $\alpha^\tau = \tau\circ\alpha\circ\tau^{-1}$, with $\tau$ applied to the coefficients, then $\operatorname{coeff}_e\alpha^\tau(\tau f) = \tau(\operatorname{coeff}_e\alpha(f))$ has the absolute value of $\operatorname{coeff}_e\alpha(f)$, so the inequalities that define norm-nonincreasing at $s$, and the equalities that define tightness, are the same for $\alpha$ and $\alpha^\tau$.

The open steps concern the radius as a function of the field and of the embedding.

- *Positivity.* For a full field with local monomialization at all embeddings, every coordinate translation should have positive radius. This is Question 21.3.1 below. By Corollary 21.1.5 it follows from Statement C, so any proof of Statement C contains a proof of it.
- *Semicontinuity.* Along the induction a translation is transported by embeddings that are near one another but not isometric. What is needed is that the radius is upper semicontinuous under such transport: it does not jump up in the limit.
- *Tightness in corank $0$.* At a point of corank $0$ every translation should be tight at its working radius or cut by its cap. Example 21.1.9 and Example 18.5.1 are tight. In corank $1$ this fails: at the point of Example 18.3.9 the translation along $y$ has radius $|x|$ and is not tight there (Lemma 18.3.5 and Example 20.1.10).
- *Non-tight translations.* A translation that is not tight at its working radius should be realized there by a graded-trivial flow, that is, one that moves every nonzero element $f$ by less than $|f|$, so that it induces the identity on the graded ring of the valuation. Below the radius the realization $Q_b$ of Part 1 is graded-trivial, since $|Q_b(f) - f| < |f|$; at the radius the series need not converge, and only an outline of this step exists.

**Question 21.3.1 (positive radii).** Let $k$ be F-finite and let $K \subseteq \hat\Omega$ be a subfield finitely generated over $k$, full, with local monomialization at all embeddings. Does every coordinate translation of a regular local chart of $K$ have positive radius?

Node: SG0V102108 · Lean: `Singularity.QuestionRadiusPos`

The field of Example 18.4.6 shows that the radius can be $0$ (Section 21.1). Whether that field is full is not decided in this book, so it is not known to be a counterexample.

### Part 3: corank zero

At a point of corank $0$ the five steps of Section 21.2 are needed: tightness at the working radius, the model step, local monomialization of $K(u)$, a toric refinement at which the flows are stable, and integrality and visibility of the rescaled translations. The model step is Proposition 20.4.4 and local monomialization of $K(u)$ is Theorem 20.4.1; both are proved. The refinement is Question 21.3.3 at the end of the section, and integrality and visibility in the refined chart are not proved.

The model step gives a chart whose ring is essentially étale over $k[z, w]_{(z)}$, and this reduces stability to the action of a flow on the monomial coordinates, on the residue coordinates and on the residue field. We prove the reduction. Let $k$ be perfect, $L$ a subfield of corank $0$, $a$ a Gauss tuple of radius $1$ over $L$ and $C = (R; z;\,; w)$ a monomial chart of $L$ (there are no non-monomial coordinates, by Lemma 20.1.3), and put $H = H(C, a)$. Suppose that $R$ is the localization of $D = k[z, w, \theta]$ at $D \cap \mathfrak m_R$, where $\theta \in R$ is a root of a monic polynomial $G$ with coefficients in $k[z, w]_{(z)}$ and $|G'(\theta)| = 1$; Proposition 20.4.4 (b) gives charts of this form. Let $g$ be an isometric automorphism of $\hat\Omega$ that fixes $k$ and every $a_i$, and suppose that for $h = g$ and for $h = g^{-1}$:

- (i) $h(z_i)/z_i \in H$ for every monomial coordinate $z_i$;
- (ii) $h(w_l) \in H$ for every residue coordinate $w_l$;
- (iii) $|h(\theta) - \theta_0| < 1$ for some $\theta_0 \in H$.

Then $g$ is stable at $C$. Indeed, by (i) and (ii), $h$ maps $k[z, w]$ into $H$. An element $q$ of $k[z, w]$ outside the ideal $(z)$ has $|q| = 1$: write $q = q_0(w) + q_1$ with $0 \ne q_0 \in k[W]$ and $q_1 \in (z)$; then $|q_0(w)| = 1$ because the residues $\bar w$ are algebraically independent over $k$ (C3), and $|q_1| < 1$. So $|h(q)| = 1$, and $h(q)^{-1} \in H$, since $H$ is closed under inverses of elements of absolute value $1$. Hence $h$ maps the coefficients of $G$ into $H$, and the polynomial $G^h$ obtained by applying $h$ to them is monic over $H$. It has the root $h(\theta)$, with $|(G^h)'(h(\theta))| = |h(G'(\theta))| = 1$. By (iii), $h(\theta)$ is a Hensel root over $H$ (Definition 20.2.5), and $H$ is Hensel closed (Lemma 20.2.6 (c)), so $h(\theta) \in H$. Thus $h(D) \subseteq H$ for $h = g^{\pm 1}$, Lemma 21.1.7 (d) gives $g(H) = H$, and with (i) the flow $g$ is stable at $C$. $\square$

In Example 21.1.9 and in Proposition 21.2.1 there are no residue coordinates and no $\theta$, and (i) is the whole computation. Condition (i) is where the choice of chart enters. Remark 20.3.4 gives, at E4, a flow $z'_1 \mapsto z'_1(1 + \mu)$, $z'_2 \mapsto z'_2$ for any toric refinement $C'$ of the standard chart, where $\mu$ is a Laurent monomial with $|\mu| < 1$ outside the cone of $C'$; then $1 + \mu \notin H(C', a)$ and (i) fails, so no chart chosen before the flow is stable under all such flows. A refinement in which $\mu$ becomes a monomial of the chart makes this flow stable, and Exercise 21.5.13 does the same for two flows that are not torus flows. The refinement must therefore depend on the flows. For a general generic flow the quotients $g(z_i)/z_i$ are elements of a henselization and are not controlled by finitely many exponents, and it is not known that one toric refinement, or any dominating chart, serves all the given flows at once.

The refinement question is stated as Question 21.3.3 at the end of the section, after the comparison of the two forms of Statement C.

### Part 4: the corank step

Let $\operatorname{cork}(K_0) > 0$. The plan has five moves. We describe them in order, each with the point of Example 21.2.3, where $K = k(x, y)$ with $x = t$, $y = \sum_{m \ge 1}t^{q_m}$, there are no flows and one translation $\alpha$ along $y$, of radius $|x|$ and not tight.

*1. An equivariant action.* From the given flows and the translations that are not tight, one builds a single action $\Theta$ of a product of additive groups and tori, with $e$ parameters, on a Gauss extension of $K$, compatible with the group laws of the flows, with the tori of the $T_i$ and with the rescalings of the translations. This is the main gap of the whole proof, and Part 5 describes how it is meant to be built. The number $e$ is not bounded in terms of $n$. In Example 21.2.3 the action is that of one additive group by the translation itself, and $e = 1$.

*2. Towers.* A translation that is not tight is replaced by a tower of translations whose radii decrease to its radius. In Example 21.2.3 the tower is visible. Let $c_m = \sum_{i \le m}t^{q_i}$, with $c_0 = 0$, and let $G_m$ be the minimal polynomial of $c_m$ over $k(x)$ (so $G_1 = Y^{\ell_1} - x^{\ell_1 - 1}$, the key polynomial $P_1$). Step 4 of the proof of Example 18.3.9 shows $|\operatorname{coeff}_1\alpha(G_m(y))| = |G_m'(y)| = |G_m(y)|/\rho_{m+1}$, so $G_m(y)$ witnesses with $e = 1$ the bound $r(\alpha) \le \rho_{m+1}$, and the bounds $\rho_{m+1}$ decrease to $r(\alpha) = |x|$ without reaching it. The construction of towers in general is not written.

*3. The push.* New Gauss variables $u$ are adjoined, and the field $K_0$ is replaced by $K_0' = Q(K_0) \subseteq K(u)$ for a $k$-embedding $Q$ attached to $\Theta$. By Proposition 20.4.3, $K_0'$ again has local monomialization at all embeddings, and $\operatorname{trdeg}_kK_0' = \operatorname{trdeg}_kK_0$. The step that is open is that the corank drops: $\operatorname{cork}(K_0') < \operatorname{cork}(K_0)$. It cannot come from $K(u)$ itself, which has the corank of $K$ (Lemma 20.2.9 (a)). It must come from $Q$, and $Q$ must not be isometric (Remark 21.1.4).

In Example 21.2.3 the push is computed, and the corank drops. Let $c > |x| = r(\alpha)$ with $\log c/\log|x| \notin \mathbb Q$, let $u$ be a Gauss element of radius $c$ over $K$ (Theorem 5.2.6), and let $Q$ be the $k$-embedding of $K$ with $Q(x) = x$ and $Q(y) = y + u$, which exists because $x$ and $y + u$ are algebraically independent over $k$. We show $\operatorname{cork}(Q(K)) = 0$. Since $\rho_m \to |x| < c$, there is $m \ge 0$ with $\rho_{m+1} < c$. With $c_m$ as in move 2, put $M = \ell_1\cdots\ell_m$. Each $q_i$ lies in $\frac1M\mathbb Z$, so $c_m \in k(t^{1/M})$, a finite extension of $k(x)$. Then $|y - c_m| = |\sum_{i > m}t^{q_i}| = \rho_{m+1} < c = |u|$, so $|y + u - c_m| = c$. The field $L' = k(t^{1/M}, y + u)$ is a finite extension of $Q(K) = k(x, y + u)$ and contains $t^{1/M}$ and $y + u - c_m$, of absolute values $e^{-1/M}$ and $c$, whose logarithms are linearly independent over $\mathbb Q$. So $\operatorname{rr}(L') \ge 2$. The rational rank does not change under finite extensions, since the value group of a finite extension contains the original one with finite index, so $\operatorname{rr}(Q(K)) = 2$; by Abhyankar's inequality (Theorem 4.3.2) the residue field of $Q(K)$ is algebraic over $k$, and $\operatorname{cork}(Q(K)) = 2 - 2 - 0 = 0 < 1 = \operatorname{cork}(K)$. $\square$

If instead $c < |x| = r(\alpha)$, then $Q$ agrees on $k[x, y]$ with the realization $Q_u$ of Part 1, since $\alpha(f) = f(x, y + X)$ for a polynomial $f$, hence $Q = Q_u$ on $K$, and $Q$ is isometric. Then $Q(K)$ has the value group and residue field of $K$, and its corank is still $1$. So the push needs $c > r(\alpha)$, and this is why clause (3a) allows $c_b$ up to $\gamma\,r(\alpha_l)$ and not only up to $r(\alpha_l)$. In the disc picture of Figure 18.3.1, $y$ lies in the discs of radius $\rho_{m+1}$ around the algebraic centres $c_m$, whose radii do not tend to $0$, and the push replaces $y$ by the generic element $y + u$ of the disc of radius $c$ around it, which is the disc of radius $c$ around $c_m$: the point acquires a new value, and with $\log c/\log|x| \in \mathbb Q$ and a residue-transcendental $u$ it would acquire a new residue instead (Exercise 21.5.12). Worked example 20.4.6 at levels $0$ and $1$ is the case of one chain of key polynomials and one variable.

The radii of the new variables are chosen as follows. With $\gamma_1 = \min(\gamma, \rho_A)$, where [$\rho_A > 1$ is a radius attached to the model $A$, which this book does not define]{.unproved latex-cmd="hbwarn"}, and $\gamma' = \sqrt{\gamma_1}$, the radius $c_b$ of the variable for $\alpha_l$ satisfies $c_b < \gamma'^2\varrho_l$, and since $\gamma'^2 = \gamma_1 \le \gamma$ this gives $c_b < \gamma\varrho_l$, which is what clause (3a) asks. The condition $\rho_A > 1$ is needed: it gives $\gamma_1 > 1$, so that radii $c_b$ above $\varrho_l$ remain allowed, and the push needs $c > r(\alpha)$. With $\rho_A \le 1$ the bound would force $c_b < \varrho_l \le r(\alpha_l)$, which the push excludes.

*4. Descent.* The chart obtained over $K_0'$ must be brought back to $K(u)$, by embeddings centred at the point, and the clauses must be checked there: the model of clause (1) must be transferred, and so must the translations. None of this is written. In Example 21.2.3 nothing has to be brought back: the chart of level $0$ is a chart of $K(u) = k(x, u, y/u)$ directly.

*5. Tightness at the end.* The new radii satisfy $c_b < \gamma'^2\varrho_l \le \gamma\varrho_l$, as computed in move 3. That the translations that were tight before the push stay tight after it is not proved. In Example 21.2.3 the only translation becomes $w \mapsto w + X$ with $w = y/u$ after rescaling, and it is visible.

The induction is on the corank alone. Along it, $\operatorname{trdeg}_kK$ grows without bound, since each push adjoins Gauss variables, and the number of torus flows grows with it, since each new variable comes with its torus; only $\operatorname{trdeg}_kK_0' \le n$ stays fixed. A reader who expects an induction on dimension should note that no bound in terms of $\operatorname{trdeg}_kK$ survives the induction (Exercise 21.5.10 explains why the corank of $K$ itself cannot serve).

### Part 5: the additive cover

The action $\Theta$ of move 1 is to be obtained in two steps. First, an additive cover: the given flows, which are evaluations of formal flows at the generic parameters, are covered by an action of a power $\mathbb G_a^e$ of the additive group, one factor for each parameter of each flow and each rescaled translation. Second, a graph component: the graph of this action is replaced by the smallest connected closed subgroup of a power of $\mathbb G_a$ that contains it, and $\Theta$ is the action of that subgroup together with the tori.

The second step rests on the structure of closed subgroups of $\mathbb G_a^e$ in characteristic $p$. [Over an algebraically closed field they are the common zero sets of additive polynomials, that is of polynomials $\sum_{i, j}c_{ij}X_i^{p^j}$]{.unproved latex-cmd="hbwarn"} (Demazure and Gabriel, *Groupes algébriques*, Tome I, Chapter IV, §3). A connected closed subgroup of $\mathbb G_a$ is $0$ or $\mathbb G_a$, but a closed subgroup of $\mathbb G_a$ can be finite and nonzero, such as the zero set of $X^p - \lambda X$, and a translate of a subgroup is cut out by an additive polynomial plus a constant (Exercise 21.5.11). Neither step is written. Both are needed already in corank $1$ as soon as some flow is not a torus flow: torus flows commute with the push, as in the second case at the end of Section 21.2, while a flow with an additive law has to be combined with the translation into one action before the push can be made equivariant.

### Part 6: what is missing

In the order in which a proof needs them, the missing results are:

1. the equivariant action, with the additive cover and the graph component;
2. towers of translations that are not tight;
3. descent through embeddings centred at the point, and the transfer of the model;
4. the stable toric refinement in corank $0$ (Question 21.3.3), and integrality and visibility there;
5. positivity of radii for full fields (Question 21.3.1), their semicontinuity under transport, and tightness in corank $0$;
6. the drop of the corank under the push;
7. fullness of the auxiliary extension $K(b)$, and uniqueness of realizations among bounded algebraic series;
8. tightness after the push.

A proof along these lines needs local monomialization and the eight results listed, none of which is proved in general. Items 1 to 5 are the essential inputs; items 6 to 8 are steps inside the same proof. Local monomialization enters through (H1), by Proposition 20.4.5, and through Theorem 20.4.1 for the fields $K(u)$.

### The perfect form and the F-finite form

Proposition 21.1.3 shows that Statement C implies its perfect form. The converse direction is open, and it is not obtained by the device that works for Statement F. Let $F$ be perfect and $k \supseteq F$ finitely generated with $r = \operatorname{trdeg}_Fk \ge 1$. Theorem 19.2.5 deduces $\mathrm F_m(k)$ from $\mathrm F_{m + r}(F)$ by reading a function field over $k$ as a function field over $F$; this works because thickness and the other notions of Statement F do not depend on the ground field. Reading a datum of Statement C over $k$ as a datum over $F$ goes wrong in two places.

The first is (H1). Over $F$ it asks for local monomialization at every $F$-embedding of $K_0$, and an $F$-embedding may move $k$, even onto a subfield on which the absolute value is not trivial: for $k = F(s)$, the $F$-embedding with $s \mapsto t$ sends $k$ onto $F(t)$. Over $k$ only $k$-embeddings are asked for. So (H1) over $F$ is stronger, and a datum over $k$ need not be a datum over $F$. Local monomialization over $F$, as in Proposition 20.4.5, would remove this difficulty.

The second is the charts. An affine model over $k$ is not an affine model over $F$: if a nonzero $k$-algebra $B$ were finitely generated over $F$, then for a maximal ideal $\mathfrak n$ of $B$ the field $B/\mathfrak n \supseteq k$ would be finitely generated as an $F$-algebra, hence finite over $F$ by Zariski's lemma, which contradicts $r \ge 1$. One can replace the model by a finitely generated $F$-subalgebra that contains generators of $k$. But a monomial chart over $F$ has $r + c + s = \operatorname{trdeg}_FK = \operatorname{trdeg}_kK + r$, so it carries $r$ residue coordinates more than a chart over $k$, and its residue field is separable over the field generated by all of them. To get a chart over $k$ one must find residue coordinates over $k$ for which (C3) holds, and since $k$ is not perfect this is not known to be possible.

The flows cause no difficulty in this direction. A generic flow over $k$ is near the identity on $k$, hence on $F$, and fixes $F$ by the argument of Proposition 21.1.3; so the flows of a datum over $k$ are generic flows over $F$. In a solution over $F$, each $g'_t$ agrees with $g_t$ on $K \supseteq k$ and each $\theta_b$ fixes $K$, so these flows are near the identity on $k$ as Statement C over $k$ requires.

**Question 21.3.2 (from perfect to F-finite).** Let $k$ be finitely generated of transcendence degree $r$ over a perfect field $F$. Does $\mathrm C^{\mathrm{perf}}_{n + r}$ imply $\mathrm C_n(k)$? Does $\mathrm C^{\mathrm{perf}}_n$ imply $\mathrm C_n$?

Node: SG0V102109 · Lean: `Singularity.QuestionShift`

Lean: stated as `Singularity.QuestionShift` and `Singularity.QuestionPerfectToFFinite`.

For this reason Chapter 22 assumes $\mathrm C_n(k)$ for the given F-finite field $k$ and not for its perfect subfield.

### Stable refinements

The question raised in Part 3, about the refinement step in corank $0$, is the following.

**Question 21.3.3 (stable refinement at an Abhyankar point).** Let $K \subseteq \hat\Omega$ be a subfield finitely generated over $k$ of corank $0$, let $a$ be a Gauss tuple of radius $1$ over $K$, let $C$ be a monomial chart of $K$, and let $g_1, \dots, g_q$ be generic flows over $(K, a)$, each with a group law. Is there a monomial chart $C'$ of $K$ dominating $C$ at which every $g_t$ is stable?

Node: SG0V10210A · Lean: `Singularity.QuestionStableRefinement`

For torus flows Proposition 21.2.1 gives a weaker answer, under its hypotheses: $k$ is perfect, $K = K_0(T)$ with $K_0$ finitely generated over $k$ with local monomialization and $T_1, \dots, T_j$ algebraically independent over $K_0$, and every $g_t$ is a torus flow for some $T_i$ over $K_0$, with a torus flow for every $T_i$. Then for every affine model $A$ of $K$ there is a monomial chart of $K$ with monomial denominators over $A$, given by Theorem 20.4.1, at which every $g_t$ is stable. The proposition does not say that this chart dominates the given chart $C$, so it does not answer Question 21.3.3 as stated. For perfect $k$, the fourth step of the corank $0$ case in Section 21.2 reduces the question, without the group laws, to the claim that $\operatorname{Hens}(F \cap \mathcal O) = F^h \cap \mathcal O$ for $F = K(a)$, which is not proved in this book.

The chapter leaves the reader with Statement C, its two proved consequences (Proposition 21.1.3 and Corollary 21.1.5), one proved case (Proposition 21.2.1), computed solutions at a point of corank $0$ and at a point of corank $1$, and the list of what a proof must still do.
