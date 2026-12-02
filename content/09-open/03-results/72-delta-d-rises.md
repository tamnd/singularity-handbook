---
title: Rises from every integer delta
nodes: [SG0000009T]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Rises from every integer delta

This section reports the seventy-second research result. It is from the track M2 (tamnd/singularity#287), and it works on the task R1 of tamnd/singularity#362: find a germ with three or more $(1,1,1)$ rises of $\omega$ on one branch of Rule 61.9', or a family where the number of rises is not bounded by $\delta(\xi_0)$ and $|E(\xi_0)|$, or prove a bound (Conjecture 4.4.6 of Volume 7). The section reaches none of the three. It closes a gap that Sections 3.56 and 3.68 leave open: before this section no rise from $\delta \ge 3$ was known, and every rise that a rise follows started at $\delta = 2$.

The results are of two kinds. First, the proofs [P]. For every odd $p$ and every integer $d \ge 2$, the germ $\Phi_{p,d}$ of Theorem 3.72.3 has a $(1,1,1)$ point rise from $\delta = d$ to $\delta' = 2d - 2 + \frac1p$, with $\omega$ going from $d - 1 + \frac1{2p}$ to $d - 1 + \frac1p$. Proposition 3.72.2 gives the same rise for a larger family, with the choice of the center as a hypothesis. After the rise the branch takes $d - 1$ divisorial steps and reaches a point $\eta$ with $\delta(\eta) = \omega(\eta) = d - 1 + \frac1p$ and $\mu(\eta) = 0$ (Proposition 3.72.5). So a third rise on such a branch must start below $\eta$ at an integer $\delta \ge 2$ with $\omega \le d - 1 + \frac1p$, or the branch has a rise before (Corollary 3.72.6). Second, the computations [C], partly with two independent programs: $15$ germs with a rise from $\delta = 3$ in $800\,000$ random germs for $p = 3$, and the full trees of these $15$ germs and of six germs $\Phi_{p,d}$, without a depth cut, have at most one rise on a branch.

The results come from research note 133 and from its referee check, research note 133a. This section applies the fixes of the check (see the Status).

### Motivation

Theorem 3.63.6 says that a rise that is not the last one starts at an integer $\delta \ge 2$ and raises $\delta$. All known rises of this kind start at $\delta = 2$ and end in $(2, 3)$ (Proposition 3.68.11 and Section 3.56). Under the cap $\delta < 3$ there are proved bounds (Theorem 3.63.6 (2) and (3)), and Section 3.68 proves that a third rise after a second rise from $\delta = 2$ needs a long climb (Proposition 3.68.13). Section 3.56 lists the rises from $\delta \ge 3$ as not done: no computed tree had one. So it was not known whether the rises from $\delta \ge 3$ must be handled at all. This section shows that they exist for every integer $\delta \ge 2$, and it describes the branch after them. It does not show a rise from $\delta \ge 3$ that is not the last rise: in all computed trees these rises are the last rises.

### Setting

We keep the setting of Sections 3.44, 3.56 and 3.68. So $p$ is an odd prime, $k$ is a perfect field of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, and $f = z^{2p} + \sum_{i=1}^{2p} a_i z^{2p-i}$ with $\operatorname{ord} a_i \ge i$ and a boundary $E \subseteq \{0, 1, 2\}$. The seven weights, $\delta_z(w)$, $\delta(w)$, $\delta$, $\mu_k$, $\omega$, the solvable vertices and the simultaneously prepared coordinates are as in Definition 4.4.1 of Volume 7, and Rule 61.9' is Definition 4.4.5. A rise and a $(1,1,1)$ rise are as in Definition 3.30.16. A branch is a sequence of the rule through $k$-rational points of multiplicity $2p$. For a monomial $x^e$ we write $|e| = e_0 + e_1 + e_2$.

We use the vertex criterion and the invariance of Remark 4.4.2 (1) and (3), the test of permissibility of Remark 4.4.2 (4), Theorem 3.63.6 (1), and (F6) (Proposition 3.38.3). We also use that $a_1$ does not change under $z \mapsto z + c$, since $\binom{2p}1 \equiv 0$.

**Lemma 3.72.1 (the tests for maximality).** Let $w$ be one of the seven weights and $t = \delta_z(w)$. Then $\delta(w) = t$ in each of these cases: $t$ is not an integer; $t$ is an integer and a rigid $a_i$ has $v_w(a_i) = it$; $\operatorname{in}_w a_p$ has a monomial with an exponent that is not in $p\mathbb Z^3$; or $v_w(a_1) = 0$, and then $t = 0$. [P]

*Proof.* The first three cases are the negation of a solvable vertex in Definition 4.4.1, with Remark 4.4.2 (1); a $p$-th power $\sum c_\alpha^p x^{p\alpha}$ has only exponents in $p\mathbb Z^3$ since $k$ is perfect. In the last case $\delta(w) \le v_w(a_1^{(c)}) = v_w(a_1) = 0$ for every $c$. $\square$

### A point rise from delta = d

**Proposition 3.72.2 (a point rise from $\delta = d$).** Let $d \ge 2$, $1 \le a \le p - 1$, $\gamma = p - a$, $F = x_0^a x_1^{(d-1)p} x_2^\gamma$, and $f = (z^p + F)^2 + \sum_{i=1}^{2p} b_i z^{2p-i}$ with polynomials $b_i$ such that every monomial $x^e$ of $b_i$ has (i) $|e| \ge di + 1$ and (ii) $|e| + e_1 \ge (2d - 1)i + 2$, and (iii) $b_1$ has a monomial with $e_1 = 0$, and among these exactly one has the least degree. Let $E$ be any boundary. Then:

1. $\delta(\xi) = d$, and $\omega(\xi) \le d - \sum_{k \in E} \delta_z(e_k)$.
2. Let $\lambda \in k^*$ and let $\xi'$ be the point $x_1/x_0 = 0$, $x_2/x_0 = \lambda$, $z/x_0 = 0$ of the blowup of $\xi$. Then $\xi'$ has multiplicity $2p$, $\delta(\xi') = 2d - 2 + \frac1p$, $\mu(\xi') = (d - 1, 0, 0)$, $E(\xi') = \{0\} \cup (E \cap \{1\})$ and $\omega(\xi') = d - 1 + \frac1p$, and the vertex of $z/x_0$ for $(1,1,1)$ at $\xi'$ is solvable.
3. So if Rule 61.9' blows up the point $\xi$, the step $\xi \to \xi'$ is a rise if and only if $\omega(\xi) < d - 1 + \frac1p$, and it is a $(1,1,1)$ rise if in addition $z$ is simultaneously prepared.

[P]

*Proof.* (1) The initial form at the vertex of $z$ is $(Z^p + F)^2$, since $|F| = dp$ and the monomials of $b_i$ have degree at least $di + 1$. The exponent $a$ is not divisible by $p$, so $\delta = d$ by Lemma 3.72.1. The bound on $\omega$ holds since $\mu_k \ge \delta_z(e_k)$.

(2) In the chart $x_0 = y_0$, $x_1 = y_0y_1$, $x_2 = y_0(y_2 + \lambda)$, $z = y_0z'$, a monomial $x^e$ of $a_i$ goes to $y_0^{|e| - i}y_1^{e_1}(y_2 + \lambda)^{e_2}$, and $F$ goes to $F' = y_0^{(d-1)p}y_1^{(d-1)p}(y_2 + \lambda)^\gamma$. Let $\mu^p = \lambda^\gamma$, $c = \mu y_0^{d-1}y_1^{d-1}$ and $w = z' + c$. Then $z'^p + F' = w^p + F''$ with $F'' = y_0^{(d-1)p}y_1^{(d-1)p}((y_2 + \lambda)^\gamma - \lambda^\gamma)$, whose lowest term is $\gamma\lambda^{\gamma - 1}y_0^{(d-1)p}y_1^{(d-1)p}y_2 \ne 0$. In $w$ the coefficients are $A_p = 2F'' + T_p$, $A_{2p} = F''^2 + T_{2p}$ and $A_j = T_j$ otherwise, with $T_j = \sum_{i + k = j}\binom{2p - i}k(-c)^kb_i'$ and $b_i' = b_i/y_0^i$ in the chart. A monomial of $b_i$ gives in $(-c)^kb_i'$ terms of order at least $|e| + e_1 - i + 2(d-1)k \ge (2d-2)j + 2$ by (ii), and of degree in $y_0$ at least $(d-1)j + 1$ by (i). Since $j \le 2p$, $(2d - 2)j + 2 \ge (2d - 2 + \frac1p)j$, with strict inequality for $j < 2p$. So $\operatorname{ord} A_p = (2d-2)p + 1$, and $\delta_w(1,1,1) = 2d - 2 + \frac1p$, which is not an integer. The $y_0$-degree gives $\delta_w(e_0) = d - 1$ with $\operatorname{in}_{e_0}A_p = 2F''$, which has the exponent $1$ in $y_2$. The term of $b_1' = A_1$ that comes from the monomial of (iii) has $y_1$ and $y_2$ of degree $0$. Lemma 3.72.1 gives the values. The strict transforms of $V(x_1)$ and $V(x_2)$ are $V(y_1)$, through $\xi'$, and $V(y_2 + \lambda)$, not through $\xi'$. In $z'$ the initial form is $(Z^p + C^p)^2$ with $C = \mu y_0^{d-1}y_1^{d-1}$, so the vertex is solvable.

(3) follows from (1) and (2). Part (1) shows only that $z$ is prepared for $(1,1,1)$. If the rule uses another simultaneously prepared coordinate $z + c$, the vertex of $(z + c)/x_0$ can fail to be solvable, so the last claim needs that $z$ is simultaneously prepared. $\square$

Lean: the translation $(w - c\,y_0^my_1^m)^p + y_0^{mp}y_1^{mp}G = w^p + y_0^{mp}y_1^{mp}(G - c^p)$ in characteristic $p$, the bounds on the orders and the arithmetic are checked in the Lean file of research note 133 (`R1Delta3.lean`, declarations `family_translation_d`, `slope_bound_d`, `slope_bound_d_strict`, `window`). They are not yet in tamnd/singularity-lean.

**Theorem 3.72.3 (the germs $\Phi_{p,d}$).** Let $p$ be an odd prime, $d \ge 2$, $a = \frac{p-1}2$, $\gamma = \frac{p+1}2$, and
$$\Phi_{p,d} = \big(z^p + x_0^ax_1^{(d-1)p}x_2^\gamma\big)^2 + x_0^{d+1}x_2^d\,z^{2p-1} + x_0^{2d+1}x_1^{d-1}x_2\,z^{2p-2}, \qquad E = \{0, 2\}.$$
Then $z$ is simultaneously prepared, $\delta = d$, $\mu = (\frac{p-1}{2p}, 0, \frac12)$ and $\omega = d - 1 + \frac1{2p}$. With the base coordinates $x_0, x_1, x_2$, Rule 61.9' blows up the point, and at each point $\xi'$ of Proposition 3.72.2 (2), $\delta' = 2d - 2 + \frac1p$, $\mu' = (d-1, 0, 0)$, $E' = \{0\}$ and $\omega' = d - 1 + \frac1p$. So each of these steps is a $(1,1,1)$ rise with $\omega' - \omega = \frac1{2p}$. [P]

*Proof.* The hypotheses (i), (ii), (iii) hold, with equality in (ii). The values of $\delta_z(w)$ for the six other weights are in the table, with the reason why each vertex is not solvable (Lemma 3.72.1).

| weight | from $a_p$, $a_{2p}$ | from $a_1$ | from $a_2$ | $\delta(w)$ | reason |
|---|---|---|---|---|---|
| $e_0$ | $\frac ap$ | $d + 1$ | $\frac{2d+1}2$ | $\frac{p-1}{2p}$ | not an integer |
| $e_1$ | $d - 1$ | $0$ | $\frac{d-1}2$ | $0$ | $v_{e_1}(a_1) = 0$ |
| $e_2$ | $\frac{p+1}{2p}$ | $d$ | $\frac12$ | $\frac12$ | not an integer |
| $\mathbb 1_{01}$ | $d - 1 + \frac ap$ | $d + 1$ | $\frac{3d}2$ | $d - 1 + \frac{p-1}{2p}$ | not an integer |
| $\mathbb 1_{02}$ | $1$ | $2d + 1$ | $d + 1$ | $1$ | $\operatorname{in}a_p = 2F$ |
| $\mathbb 1_{12}$ | $d - 1 + \frac\gamma p$ | $d$ | $\frac d2$ | $\frac d2$ | rigid $a_2$, or not an integer |

All $\mu_k < 1$ and $\omega > 0$, so the rule takes a main step. No surface is permissible, and the three curves are permissible. Their residual slopes are $\omega(\eta_{01}) = d - 1$, $\omega(\eta_{02}) = \frac1{2p}$ and $\omega(\eta_{12}) = \frac{d-1}2$, and none of them is $d - 1 + \frac1{2p}$. So no curve is $\omega$-constant, and the rule blows up the point. The rest is Proposition 3.72.2 (2). The step is a $(1,1,1)$ rise for each simultaneously prepared coordinate: by Corollary 3.44.2 (2) another one is $z + c$ with $x_0x_2 \mid c$ and $\operatorname{ord} c \ge d$, and a monomial $x_0x_2x^\beta$ of $c$ gives in $c/x_0$ a power $y_0^{1 + |\beta|}y_1^{\beta_1}$ with $1 + |\beta| > \beta_1$, so $c/x_0$ has no term $y_0^{d-1}y_1^{d-1}$ that could cancel the initial form $C$ of Proposition 3.72.2 (2). $\square$

Lean: the arithmetic of the proof (`recipe_numbers`), and the strict transform of $\Phi_{3,3}$ at the point $\lambda = 1$ after the translation, as an identity in characteristic $3$ (`h4_child`), are checked in the Lean file of research note 133. They are not yet in tamnd/singularity-lean.

**Remark 3.72.4 (the exponent $a$ and the free coordinate).** Keep $b_1$, $b_2$ and $E$, and let $a$ be any value in $[1, p-1]$. If $a < \frac{p-1}2$, the rule blows up the point but $\omega' - \omega = \frac{2a + 2 - p}{2p} < 0$. If $a \ge \frac{p+1}2$, then $\omega = d - 1 = \omega(\eta_{01})$, so the curve $V(z, x_0, x_1)$ is $\omega$-constant and the rule blows up this curve, not the point. In the second case no step along the curve is a rise, by Proposition 3.63.2 (the third index is $2 \in E$ and $\mu_2 = \frac\gamma p > 0$). So in this family the rise happens exactly for $a = \frac{p-1}2$ [P]. Both programs confirm Theorem 3.72.3 and the case $a = \frac{p+1}2$ for $p \in \{3, 5, 7\}$ and $d \in \{2, 3, 4, 5\}$ [C]. The rule depends on the free coordinate $x_1$, and Theorem 3.72.3 is for the base coordinates $x_0, x_1, x_2$ [O for the other free coordinates]. For the strong form of Conjecture 4.4.6 this is enough, since the strong form allows each choice.

For $p = 3$ and $d = 2$ the polynomial $F$ is that of the germ $W$ of Theorem 3.44.6, and the first rise of $W$ has the values $\delta'$ and $\omega'$ of Proposition 3.72.2 (2), but $\mu_1 = \frac12$ at its target, and $W$ has $a_1 = 0$, so it is not in the family.

### After the rise

**Proposition 3.72.5 (the descent).** In the setting of Proposition 3.72.2 (2), the next $d - 1$ steps of the rule after $\xi'$ are divisorial steps along the exceptional divisor $V(y_0)$, with one point of multiplicity $2p$ over each center. At the point $\eta_m$ after $m$ of them, $\delta = 2d - 2 - m + \frac1p$, $\mu = (d - 1 - m, 0, 0)$, $E = E(\xi')$ and $\omega = d - 1 + \frac1p$. In particular the last point $\eta = \eta_{d-1}$ has $\delta(\eta) = \omega(\eta) = d - 1 + \frac1p$ and $\mu(\eta) = 0$. [P]

*Proof.* The divisorial step along $V(w_m, y_0)$, with $w_m = w/y_0^m$, divides the coefficient of $w^{2p-j}$ by $y_0^j$. The other chart has no point of the strict transform over $\eta_m$, since $\mu_0 \ge 1$ there, and on the fiber of the chart $w_m = y_0w_{m+1}$ the strict transform is $w_{m+1}^{2p}$. So the only point is $w_{m+1} = 0$. The estimates of the proof of Proposition 3.72.2, with $y_0^{jm}$ divided out, give $\delta_{w_m}(1,1,1) = 2d - 2 - m + \frac1p$, $\delta_{w_m}(e_0) = d - 1 - m$ with initial form $2y_0^{(d-1-m)p}y_1^{(d-1)p}((y_2 + \lambda)^\gamma - \lambda^\gamma)$, and the term of $A_1/y_0^m$ from (iii) has $y_1$ and $y_2$ of degree $0$. Lemma 3.72.1 gives the values. For $m \le d - 2$, $\mu_0 \ge 1$ is the only $\mu_k \ge 1$ and $0 \in E$, so the rule takes the divisorial step. $\square$

**Corollary 3.72.6 (where a third rise must start).** Let $B$ be a branch of the rule through $k$-rational points with a step $\xi \to \xi'$ as in Proposition 3.72.2 (2) that is a rise. Then the next $d - 1$ steps are not rises, and the first rise $\zeta \to \zeta'$ after $\xi \to \xi'$ starts at $\eta$ or after it, with $\omega(\zeta) \le d - 1 + \frac1p$. Then $\delta(\zeta) \in \mathbb Z_{\ge 2}$ by Proposition 3.56.1, so $\zeta \ne \eta$. So $B$ has three or more rises only if $B$ has a rise before $\xi$, or $B$ has two rises after $\eta$ and the first of them starts at a point $\zeta$ with $\delta(\zeta) \in \mathbb Z_{\ge 2}$ and $\omega(\zeta) \le d - 1 + \frac1p$. [P]

*Proof.* Proposition 3.72.5, the fact that $\omega$ does not go up between rises, and Proposition 3.56.1, since $\delta(\eta) \notin \mathbb Z$. $\square$

**Remark 3.72.7 (no forced climb).** After a second rise from $\delta = 2$, a third rise needs a climb of at least $\log_2\frac1\epsilon$ steps (Proposition 3.68.13). After a rise from $\delta = d \ge 3$ the point $\eta$ has $\delta(\eta) > 2$ and $\omega(\eta) = d - 1 + \frac1p$. The start of the two rises of $W$ has $\delta = 2$ and $\omega = \frac{13}{10} < d - 1 + \frac1p$. So the slope data do not exclude the case of Corollary 3.72.6 with a $W$-type pair below $\eta$.

**Remark 3.72.8 (the shadow).** In Proposition 3.72.2 (2) the shadow plane of Definition 3.44.3 is $V(y_2)$, and $F''$ vanishes on it. The estimates give $\sigma \ge \delta'$, and the threshold is $\tau = \omega(\xi) + d - 1$, so the step passes the shadow test exactly when it is a rise, as Proposition 3.44.4 and Corollary 3.44.5 require. The shadow was not used to build a second rise below $\eta$.

### The computations

The computations are exact over $\mathbb F_p$, with the two back ends of the tree program of Section 3.68 (method 1 and method 2, written independently). The count of the trees is exact by Lemma 3.68.1. The random searches, the lifts and the backward search use method 2 only. The hits, their full trees, the trees of $\Phi_{p,d}$ and the checks of Remark 3.72.4 use both methods. The node counts depend on the memo of the program.

**Proposition 3.72.9 (rises from $\delta = 3$ in random germs).** For $p = 3$, among $800\,000$ random germs $(z^3 + x_0^ax_1^bx_2^c)^2$ with $a + b + c = 9$, plus one to three monomials of slope at least $3$ and a random boundary, $590\,668$ have $\delta = 3$, $335\,392$ of them have a main step, and $15$ have a rise. All $15$ have $F = x_0x_1^6x_2^2$ or $x_0^2x_1^6x_2$ and a point rise in the chart of $x_0$ at $\lambda_1 = 0$, $\lambda_2 \ne 0$, to $(\delta', \omega') = (\frac{13}3, \frac73)$ ($5$ germs), $(\frac{25}6, \frac{13}6)$ ($8$ germs), $(\frac{13}3, \frac53)$ and $(\frac{13}3, \frac{23}{15})$. Four of them satisfy the hypotheses of Proposition 3.72.2; one of these is $\Phi_{3,3}$. The others still rise, so the proposition is a sufficient condition only. Without a depth cut the full trees of all $15$ end, and both methods give $\beta = 1$ with the same node counts. A family without the square gave no rise in $100\,000$ germs. For $p = 5$, among $240\,000$ germs of the same kind, $200\,582$ have $\delta = 3$, $123\,083$ of them have a main step, and $7$ have a rise from $\delta = 3$, all at the same kind of point. For $p = 7$, among $60\,000$ germs, $52\,834$ have $\delta = 3$, $33\,524$ of them have a main step, and none has a rise. [C]

**Proposition 3.72.10 (the trees of $\Phi_{p,d}$ and of lifts).** Without a depth cut, the full trees of $\Phi_{p,d}$ for $p \in \{3, 5\}$ and $d \in \{2, 3, 4\}$ end with $\beta = 1$, with the same node counts in both methods ($140, 291, 1358$ for $p = 3$ and $305, 657, 2339$ for $p = 5$). The germs $W$, $V$, $U$ and three variants, lifted to $\delta = 3$ with a monomial added to $a_1$, give $84$ germs; with the depth cut $14$, $79$ trees end, $67$ with $v = 1$ and $12$ with $v = 0$. A search backward from $W$ found no point with an integer $\delta \ge 2$ and a smaller $\omega$ one step above $W$, and at two steps $27$ candidates whose forward trees have no rise ($8$ complete, $19$ stopped). A random search by additions to the $15$ germs of Proposition 3.72.9 gave $900$ germs, all with $\delta = 2$ at the root, so it does not test rises from $\delta = 3$; no tree in it has two rises. [C]

### The place on the map

The section belongs to the track M2 of Section 2.5, as Sections 3.44, 3.56 and 3.61 to 3.68 do. The main statement of the track is Conjecture 4.4.6 of Volume 7 (node SG0000009T), which is open. The open entry is the bound on the rises of Remark 3.30.21. The section proves rises from every integer $\delta \ge 2$ for every odd $p$ (Theorem 3.72.3), and the shape of the branch after them (Proposition 3.72.5 and Corollary 3.72.6) [P]. It finds no third rise [C]. It does not change the status of Remark 3.30.21 or of Conjecture 4.4.6. It shows that a proof of a bound must handle rises from every integer $\delta \ge 2$, with $\delta' - \delta = \delta - 2 + \frac1p$, or prove that the rises from $\delta \ge 3$ are last rises. No rise from $\delta \ge 3$ that is not the last rise is known. The new statements have no nodes yet.

### What is open

1. The question of Remark 3.30.21 and the task R1 of tamnd/singularity#362 [O]. No germ with three rises, no unbounded family and no bound is known.
2. The case of Corollary 3.72.6 [O]: two rises below the point $\eta$ after a rise from $\delta \ge 3$. Is there a germ of Proposition 3.72.2 with two rises on a branch below $\eta$? More weakly, is there any rise from $\delta \ge 3$ that is not the last rise?
3. The other free coordinates in Theorem 3.72.3 [O].
4. The targets $\frac{25}6$ of Proposition 3.72.9 and the germs outside the hypotheses of Proposition 3.72.2 have no proof [O].
5. The backward search stopped at two steps, and $5$ lifted trees did not end [O]. All trees are over $\mathbb F_p$.

### Status

The results are new in research note 133. Research note 133a checked note 133 as a referee, with its own code. It confirms the proofs of Lemma 3.72.1, Proposition 3.72.2 (1) and (2), Theorem 3.72.3, Proposition 3.72.5, Corollary 3.72.6 and Remark 3.72.8, and its own full trees confirm $\beta = 1$ for the $15$ germs and for nine germs $\Phi_{p,d}$, with $p \le 7$. It found one major error: note 133 said that a proof cannot assume that the rises that are not the last start at $\delta = 2$, but no such rise from $\delta \ge 3$ is known. It also found eleven minor errors. Part (3) of Proposition 3.72.2 needs a simultaneously prepared $z$ for a $(1,1,1)$ rise. Corollary 3.72.6 needs only Proposition 3.56.1. Remark 3.72.4 needs Proposition 3.63.2. Only four of the $15$ germs satisfy the hypotheses of Proposition 3.72.2. The runs for $p = 5$ ended and found $7$ germs. (The runs for $p = 7$ ended after the check, with no rise.) Some searches used one method only, and the node counts depend on the memo. This section applies all the fixes.

None of the statements has a Lean proof in tamnd/singularity-lean. The algebraic identities and the arithmetic of the proofs are checked in the Lean file of research note 133. An outside expert has not yet read the result. Remark 3.30.21 stays open.

### Notes and references

The results are in research notes 133 and 133a, which continue Sections 3.44, 3.56, 3.63 and 3.68, Volume 7, Section 4.4, and research notes 116, 122 and 123. The slopes are slopes of the characteristic polyhedron of Hironaka for monomial weights, and the preparation removes the solvable vertices.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

We do not know a published source for the germs $\Phi_{p,d}$ or for Proposition 3.72.5.
