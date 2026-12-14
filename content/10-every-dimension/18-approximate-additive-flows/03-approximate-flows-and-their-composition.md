---
title: Approximate flows and their composition
nodes: [SG0V101807, SG0V101808, SG0V101809, SG0V10180A, SG0V10080E, SG0V10180B, SG0V10180C, SG0V10180D, SG0V10180E, SG0V10180F, SG0V10180G]
sources: [EP, HSDer, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Approximate flows and their composition

The Hasse-Schmidt maps of Section 18.2 know nothing about a valuation. This section measures them by one. The tool is the Gauss norm on power series at a radius $\Lambda$, and the basic invariant is the radius of a Hasse-Schmidt map, the largest $\Lambda$ at which the map does not increase absolute values. Exactness of the group law is then too much to ask. The translation along a coordinate of a monomial chart is exactly additive, but its radius is attained (Example 18.5.1), and at the points where Statement F is needed the maps that a general construction produces are built by successive approximation, and an approximation of an iterative map is not iterative. So the axioms of an approximate additive flow require the group law only up to an error smaller than the functions themselves, and require that the radius be sharp and not attained. We show that the axioms say exactly that $\theta$ is an isometric action of the closed disc of radius $\Lambda$, additive up to a uniform error, and we prove the composition and perturbation estimates that Chapter 19 uses. The section ends with the main example of Part V, a flow at a point of corank one.

Throughout, $K$ is a field of characteristic $p$ with a nontrivial rank one absolute value $|\cdot|$. Since $K$ has characteristic $p$, $|n\cdot 1| \le 1$ for every integer $n$. In the examples $K$ is a function field over an F-finite field $k$ and $|\cdot|$ is trivial on $k$.

### The Gauss norm and the radius

**Definition 18.3.1 (Gauss norm).** For $\Lambda > 0$ and $h = \sum_{m \ge 0}h_mt^m \in K[[t]]$ put
$$\lVert h\rVert_\Lambda = \sup_m|h_m|\Lambda^m \in [0, \infty].$$
In several variables, $\lVert\sum_Ih_It^I\rVert_\Lambda = \sup_I|h_I|\Lambda^{|I|}$, with $|I| = I_1 + \dots + I_r$. We write $K[[t]]_\Lambda$ for the set of series with $\lVert h\rVert_\Lambda < \infty$.

Node: SG0V101807 · Lean: none

Lean: only one variable, products `Singularity.PowerSeries.gaussNorm_mul_le` and multiplicativity `Singularity.PowerSeries.gaussNorm_mul`.

For a polynomial this is the Gauss norm of Definition 5.3.1. The properties we use are the following.

(i) $K[[t]]_\Lambda$ is a subring of $K[[t]]$, and $\lVert\cdot\rVert_\Lambda$ is an ultrametric norm on it: $\lVert h + h'\rVert_\Lambda \le \max(\lVert h\rVert_\Lambda, \lVert h'\rVert_\Lambda)$, $\lVert ch\rVert_\Lambda = |c|\lVert h\rVert_\Lambda$ for $c \in K$, and $\lVert h\rVert_\Lambda = 0$ only for $h = 0$. It is submultiplicative: the coefficient of $t^n$ in $hh'$ is $\sum_{i+j=n}h_ih'_j$, and $|h_ih'_j|\Lambda^n = |h_i|\Lambda^i\cdot|h'_j|\Lambda^j \le \lVert h\rVert_\Lambda\lVert h'\rVert_\Lambda$. The same holds in several variables.

(ii) It is multiplicative: $\lVert hh'\rVert_\Lambda = \lVert h\rVert_\Lambda\lVert h'\rVert_\Lambda$ for $h, h' \in K[[t]]_\Lambda$. First suppose that both suprema are attained, as they are for polynomials and for series with $|h_m|\Lambda^m \to 0$. Let $i_0$ be the smallest index with $|h_{i_0}|\Lambda^{i_0} = \lVert h\rVert_\Lambda$ and $j_0$ the smallest with $|h'_{j_0}|\Lambda^{j_0} = \lVert h'\rVert_\Lambda$. In the coefficient of $t^{i_0 + j_0}$ in $hh'$, the term $h_{i_0}h'_{j_0}$ has $|h_{i_0}h'_{j_0}|\Lambda^{i_0+j_0} = \lVert h\rVert_\Lambda\lVert h'\rVert_\Lambda$, and every other term $h_ih'_j$ has $i < i_0$ or $j < j_0$, so it is strictly smaller. Hence that coefficient has the size of its largest term, and with (i) we get equality. In general, for $0 < \rho < \Lambda$ we have $|h_m|\rho^m \le \lVert h\rVert_\Lambda(\rho/\Lambda)^m \to 0$, so the first case applies at $\rho$; and $\lVert h\rVert_\Lambda = \sup_{\rho < \Lambda}\lVert h\rVert_\rho$, the supremum of an increasing function of $\rho$, because both sides are $\sup_{m, \rho}|h_m|\rho^m$. Letting $\rho \to \Lambda$ in $\lVert hh'\rVert_\rho = \lVert h\rVert_\rho\lVert h'\rVert_\rho$ gives the claim.

(iii) Substitutions of the form $s_i \mapsto L_i(t)$, where each $L_i$ is a linear form in $t_1, \dots, t_r$ with integer coefficients, do not increase Gauss norms. Indeed $s^I$ goes to a homogeneous polynomial of degree $|I|$ in $t$ with integer coefficients, whose coefficients have absolute value at most $1$; and the coefficient of $t^J$ in the image of $h$ is a finite sum over the $I$ with $|I| = |J|$. The substitutions used below are $s \mapsto s + t$, $s \mapsto t_1 + \dots + t_j$ and $t_i \mapsto t$.

*Example.* $\lVert x + t\rVert_\Lambda = \max(|x|, \Lambda)$.

*Non-example.* The norm is not defined on all of $K[[t]]$. If $|x| < 1$, the series $\sum_mx^{-m}t^m = (1 - t/x)^{-1}$ has $\lVert\cdot\rVert_\Lambda = \sup_m(\Lambda/|x|)^m = \infty$ for every $\Lambda > |x|$. This is the series that the translation $x \mapsto x + t$ produces on $x^{-1}$, up to a factor (Example 18.5.1).

A Hasse-Schmidt map $\theta$ does not change the valuation at radius $\Lambda$ if $\theta(g)$, measured by $\lVert\cdot\rVert_\Lambda$, has the size of $g$. Since the coefficient of $t^0$ in $\theta(g)$ is $g$, this means that the higher coefficients satisfy $|\theta_mg|\Lambda^m \le |g|$.

**Definition 18.3.2 (radius).** The *radius* of a Hasse-Schmidt map $\theta$ of $K$ is
$$r(\theta) = \sup\{\Lambda > 0 : |\theta_mg|\,\Lambda^m \le |g| \text{ for all } g \in K \text{ and } m \ge 0\},$$
with $\sup\emptyset = 0$.

Node: SG0V101808 · Lean: `Singularity.HasseSchmidtMap.radius`

So $\Lambda$ belongs to the set in the definition exactly when $\lVert\theta(g)\rVert_\Lambda = |g|$ for every $g$, that is, when $\theta$ is an isometry of $K$ into $K[[t]]_\Lambda$.

**Lemma 18.3.3 (the radius).** Let $\theta$ be a Hasse-Schmidt map of $K$, let $S$ be the set in Definition 18.3.2, and put
$$\sigma(\theta) = \sup_{g \ne 0,\ m \ge 1}\Bigl(\frac{|\theta_mg|}{|g|}\Bigr)^{1/m} \in [0, \infty].$$
Then $S$ is empty if $\sigma(\theta) = \infty$, $S = (0, \infty)$ if $\sigma(\theta) = 0$, and $S = (0, \sigma(\theta)^{-1}]$ otherwise. The case $S = (0, \infty)$ occurs exactly when $\theta$ is the identity. In particular, if $0 < r(\theta) < \infty$, then $r(\theta)^{-1} = \sigma(\theta)$ and $r(\theta) \in S$.

Node: SG0V101809 · Lean: `Singularity.HasseSchmidtMap.isIsometricAt_iff`

*Proof.* The condition for $m = 0$ is an equality, and for $g = 0$ it is empty. For $g \ne 0$ and $m \ge 1$, $|\theta_mg|\Lambda^m \le |g|$ is equivalent to $(|\theta_mg|/|g|)^{1/m} \le \Lambda^{-1}$. So $\Lambda \in S$ if and only if $\sigma(\theta) \le \Lambda^{-1}$, which gives the three cases. Finally $\sigma(\theta) = 0$ means $\theta_m = 0$ for all $m \ge 1$, that is $\theta(g) = g$ for all $g$. $\square$

So the radius is $\sigma(\theta)^{-1}$, with the conventions $0^{-1} = \infty$ and $\infty^{-1} = 0$, and when it is positive and finite it is attained in the sense that the inequalities hold at $\Lambda = r(\theta)$. A different question is whether the supremum $\sigma(\theta)$ is attained by some pair $(g, m)$, that is, whether some inequality is an equality at $\Lambda = r(\theta)$. For the translation $\tau$ on $(k(x), \operatorname{ord}_x)$ it is: $r(\tau) = |x|$ and $|\tau_1x|\,|x| = |x|$ (Section 8.3 and Example 18.5.1). For the translation $\theta_{s,1}$ of Example 18.2.7, $r(\theta_{s,1}) = 1$, attained at $g = s$. We now come to maps for which it is not attained.

### Approximate flows

The method needs a Hasse-Schmidt map that moves every function by less than its size on a closed disc of radius $\Lambda$, whose radius is exactly $\Lambda$ and not attained, and that satisfies the group law of the additive group up to an error smaller than the functions themselves. Statement F asks for such a map at points of positive corank where all derivations are bounded, and [its existence there is open in general]{.unproved latex-cmd="hbwarn"}; the corank one example at the end of this section is a case where it is written down. A small perturbation of the coefficients keeps the strict radius and the approximate group law (Lemma 18.3.8(b)), and the sharpness of the radius survives only when its witnesses are large compared with the perturbation (the remark after Lemma 18.3.8).

**Definition 18.3.4 (approximate flow, approximate additive flow).** Let $\Lambda > 0$. A Hasse-Schmidt map $\theta$ of $K$ is an *approximate flow of radius $\Lambda$* if:

- (F1) $|\theta_mg|\,\Lambda^m < |g|$ for all $g \in K^\times$ and $m \ge 1$;
- (F2) there is $c_0 < 1$ such that $\bigl|\theta_m\theta_lg - \binom{m+l}{l}\theta_{m+l}g\bigr|\,\Lambda^{m+l} \le c_0|g|$ for all $g \in K$ and $m, l \ge 0$;
- (F3) for every $\Lambda_1 > \Lambda$ there are $g \in K^\times$ and $m \ge 1$ with $|\theta_mg|\,\Lambda_1^m \ge |g|$.

It is an *approximate additive flow of radius $\Lambda$* if in addition:

- (F4) $|\theta_mg|\,\Lambda^m \to 0$ as $m \to \infty$, for each $g \in K$;
- (F5) there is a $p$-basis $B$ of $K$ with $\theta(b) \in K[t]$ for every $b \in B$.

Node: SG0V10180A · Lean: `Singularity.IsApproximateFlow`

Node: SG0V10080E · Lean: `Singularity.IsApproximateAdditiveFlow`

For a function field $K/k$ with a valuation trivial on $k$, an approximate additive flow is the object of Definition 8.3.3, where the axioms were first stated. The word "additive" refers to the binomial coefficients in (F2): the group law is that of the additive group $\mathbb G_a$, not that of $\mathbb G_m$. The constant $c_0$ is chosen once, before $g$, $m$ and $l$; a constant that depends on $g$ would make (F2) empty, since by (F1) the left side is always less than $|g|$ for $m, l \ge 1$. Condition (F4) says that each $\theta(g)$ converges on the closed disc of radius $\Lambda$, not only that it is bounded there. Condition (F5) ties $\theta$ to the algebraic structure of $K$: the values on a $p$-basis, which determine $\theta$ by Theorem 18.2.4, are polynomials. An iterative map satisfies (F2) with $c_0 = 0$.

*Example.* The translation along $y$ at the corank one point of Example 18.3.9 is an approximate additive flow of radius $e^{-1}$.

*Non-examples.* (1) The identity satisfies (F1), (F2), (F4) and (F5) for every $\Lambda$, and fails (F3) (Exercise 18.7.13). (2) The translation $\tau$, $x \mapsto x + t$, on $(k(x), \operatorname{ord}_x)$ with $k$ perfect is iterative and satisfies (F4) and (F5), but its radius $|x|$ is attained: (F1) fails at $\Lambda = |x|$ and (F3) fails at every $\Lambda < |x|$ (Section 8.3 and Example 18.5.1). (3) The multiplicative map $\theta(x) = x(1 + t)$ on the same field maps the valuation ring $k[x]_{(x)}$ into $k[x]_{(x)}[[t]]$, so $|\theta_mg| \le |g|$ for all $g$ and $m$, and $|\theta_1x| = |x|$; so $r(\theta) = 1$, attained. At its radius it also fails (F2): $\theta_1\theta_1x = \theta_1(x) = x$ while $\theta_2x = 0$, so $|\theta_1\theta_1x - 2\theta_2x|\cdot 1^2 = |x|$ (Exercise 18.7.5).

The next lemma says that (F1) and (F3) together are a statement about the radius alone.

**Lemma 18.3.5 ((F1) and (F3) say: the radius is $\Lambda$ and it is not attained).** For a Hasse-Schmidt map $\theta$ of $K$ and $\Lambda > 0$, conditions (F1) and (F3) hold if and only if $r(\theta) = \Lambda$ and no pair $(g, m)$ with $g \ne 0$ and $m \ge 1$ attains the supremum $\sigma(\theta)$ of Lemma 18.3.3.

Node: SG0V10180B · Lean: `Singularity.HasseSchmidtMap.isApproxFlow_radius_iff`

*Proof.* Write $\sigma = \sigma(\theta)$ and $\sigma_{g,m} = (|\theta_mg|/|g|)^{1/m}$ for $g \ne 0$, $m \ge 1$. Condition (F1) says $\sigma_{g,m} < \Lambda^{-1}$ for all $(g, m)$. Condition (F3) says that for every $\Lambda_1 > \Lambda$ some $\sigma_{g,m} \ge \Lambda_1^{-1}$, that is, $\sigma \ge \Lambda^{-1}$. If both hold, then $\sigma = \Lambda^{-1}$ and no $\sigma_{g,m}$ equals $\sigma$; by Lemma 18.3.3, $r(\theta) = \Lambda$. Conversely, if $r(\theta) = \Lambda$ then $\sigma = \Lambda^{-1}$ by Lemma 18.3.3; non-attainment gives $\sigma_{g,m} < \Lambda^{-1}$, which is (F1), and $\sigma = \Lambda^{-1}$ gives, for each $\Lambda_1 > \Lambda$, some $\sigma_{g,m} > \Lambda_1^{-1}$, which is (F3). $\square$

So the radius of an approximate flow is determined by $\theta$, and the disc on which it acts isometrically is closed while the condition that defines the radius is never reached. This separates flows from the exact translations along coordinates of monomial charts, whose radius is attained (Example 18.5.1 and Chapter 20). In Example 18.3.9 non-attainment comes from a sequence of algebraic elements $c_N$ whose distances to $y$ decrease to the radius without reaching it. Such sequences are the pseudo-Cauchy sequences without limit of Chapter 5, and they are where immediate extensions, and with them defect, come from.

### The axioms as a group law

Write $\theta^{(s)}\theta^{(t)}(g)$ for the series obtained by applying $\theta^{(s)}$ coefficientwise to $\theta^{(t)}(g)$, as in Definition 18.2.2. The axioms translate into statements about Gauss norms.

**Proposition 18.3.6 (the axioms as a group law).** Let $\theta$ be a Hasse-Schmidt map of $K$ satisfying (F1) at $\Lambda$.

(a) $\lVert\theta(g)\rVert_\Lambda = |g|$ for all $g \in K$, so $\theta$ is an isometry of $K$ into $K[[t]]_\Lambda$. Its coefficientwise extension $K[[s]] \to K[[s, t]]$ satisfies $\lVert\theta(h)\rVert_\Lambda = \lVert h\rVert_\Lambda$ for all $h$.

(b) If $\theta$ also satisfies (F4), then $\lVert\theta(g) - g\rVert_\Lambda < |g|$ for all $g \ne 0$.

(c) Condition (F2) holds with the constant $c_0$ if and only if $\lVert\theta^{(s)}\theta^{(t)}(g) - \theta^{(s+t)}(g)\rVert_\Lambda \le c_0|g|$ for all $g \in K$, the norm taken in the two variables $s, t$.

Node: SG0V10180C · Lean: in parts, below

Lean: the first claim of (a) is `Singularity.HasseSchmidtMap.IsIsometricAt.gaussNorm_eq`, and the second is `Singularity.HasseSchmidtMap.IsIsometricAt.gaussNorm_extendCoeffwise_eq` for every series, with `Singularity.HasseSchmidtMap.IsIsometricAt.hasGaussNorm_extendCoeffwise_iff` for finiteness; (b) is `Singularity.HasseSchmidtMap.gaussNorm_sub_C_lt` and (c) is `Singularity.HasseSchmidtMap.IsIsometricAt.approxFlow_groupLaw_iff`. For (a) and (c) Lean assumes only $|\theta_mg|\,\Lambda^m \le |g|$, which (F1) implies.

*Proof.* (a) The coefficient of $t^0$ in $\theta(g)$ is $g$, and by (F1) the others satisfy $|\theta_mg|\Lambda^m < |g|$; so the supremum is $|g|$. For $h = \sum_Ih_Is^I$, the coefficient of $s^It^m$ in $\theta(h)$ is $\theta_m(h_I)$, and $|\theta_m(h_I)|\Lambda^{|I| + m} \le |h_I|\Lambda^{|I|}$, with equality for $m = 0$; so $\lVert\theta(h)\rVert_\Lambda = \sup_I|h_I|\Lambda^{|I|} = \lVert h\rVert_\Lambda$.

(b) $\lVert\theta(g) - g\rVert_\Lambda = \sup_{m \ge 1}|\theta_mg|\Lambda^m$. By (F4) the terms tend to $0$, so the supremum is a maximum, or $0$, and by (F1) each term is less than $|g|$.

(c) As in Definition 18.2.2,
$$\theta^{(s)}\theta^{(t)}(g) - \theta^{(s+t)}(g) = \sum_{m, l \ge 0}\Bigl(\theta_m\theta_lg - \binom{m+l}{l}\theta_{m+l}g\Bigr)s^mt^l,$$
and the Gauss norm of the right side is the supremum over $m, l$ of the left sides of (F2). $\square$

In words: under (F1) and (F2), $\theta$ is an isometric action of the closed disc of radius $\Lambda$ that satisfies the group law of $\mathbb G_a$ up to a uniform relative error $c_0 < 1$. The error does not accumulate when the action is composed.

**Lemma 18.3.7 (iterated composites).** Let $\theta$ satisfy (F1) and (F2) at $\Lambda$ with constant $c_0$, for instance an approximate flow of radius $\Lambda$. For $j \ge 1$ and $g \in K$ let $\Phi_j(g) = \theta^{(t_1)}\circ\cdots\circ\theta^{(t_j)}(g) \in K[[t_1, \dots, t_j]]$, where $\theta^{(t_j)}$ is applied first and each later map coefficientwise. Then
$$\bigl\lVert\Phi_j(g) - \theta^{(t_1 + \dots + t_j)}(g)\bigr\rVert_\Lambda \le c_0|g| \qquad \text{for all } g \in K.$$
In particular the $p$-fold composite $\theta^{(t)}\circ\cdots\circ\theta^{(t)}$ satisfies $\lVert\theta^{(t)}\circ\cdots\circ\theta^{(t)}(g) - g\rVert_\Lambda \le c_0|g|$.

Node: SG0V10180D · Lean: `Singularity.HasseSchmidtMap.IsIsometricAt.approxFlow_iterate`

Lean: the p-fold form is `Singularity.IsApproximateFlow.gaussNorm_iterate_sub_C_le`.

*Proof.* For $j = 1$ there is nothing to prove. Suppose the claim holds for $j$, and put $u = t_1 + \dots + t_j$. By definition $\Phi_{j+1}(g) = \sum_l\Phi_j(\theta_lg)\,t_{j+1}^l$. By the induction hypothesis $\Phi_j(\theta_lg) = \theta^{(u)}(\theta_lg) + E_l$ with $\lVert E_l\rVert_\Lambda \le c_0|\theta_lg|$, so
$$\Phi_{j+1}(g) = \sum_l\theta^{(u)}(\theta_lg)\,t_{j+1}^l + \sum_lE_l\,t_{j+1}^l.$$
The second sum has Gauss norm at most $\sup_lc_0|\theta_lg|\Lambda^l \le c_0|g|$, by (F1). The first sum is the series $\theta^{(s)}\theta^{(t)}(g)$ with $s$ replaced by $u$ and $t$ by $t_{j+1}$. By Proposition 18.3.6(c), $\theta^{(s)}\theta^{(t)}(g) = \theta^{(s+t)}(g) + F$ with $\lVert F\rVert_\Lambda \le c_0|g|$, and the substitution $s \mapsto u$, $t \mapsto t_{j+1}$ does not increase Gauss norms (property (iii) of the Gauss norm). It sends $\theta^{(s+t)}(g)$ to $\theta^{(t_1 + \dots + t_{j+1})}(g)$. By the ultrametric inequality,
$$\bigl\lVert\Phi_{j+1}(g) - \theta^{(t_1 + \dots + t_{j+1})}(g)\bigr\rVert_\Lambda \le c_0|g|.$$
For the last claim take $j = p$ and substitute $t_i \mapsto t$ for all $i$, which again does not increase Gauss norms. It sends $\theta^{(t_1 + \dots + t_p)}(g)$ to $\theta^{(pt)}(g) = \sum_m\theta_m(g)(pt)^m = g$. $\square$

So an approximate additive flow is an approximate action of a group killed by $p$: going around $p$ times returns every function to within $c_0|g|$ of itself. For an iterative map the $p$-fold composite is the identity (Exercise 18.7.8). This is the opposite of a torus flow such as $x \mapsto x(1 + t)$, whose $p$-fold composite sends $x$ to $x(1 + t)^p = x(1 + t^p)$.

### Frobenius twist and perturbation

Two operations produce new flows from old ones. Substituting $t^p$ for $t$ keeps all the axioms and changes the radius to its $p$-th root. A small perturbation keeps (F1) and (F2), and this is what makes the axioms usable for maps constructed by approximation.

**Lemma 18.3.8 (Frobenius twist and perturbation).** (a) Let $\theta$ be an approximate flow of radius $\Lambda$, and let $\theta^{[p]}$ be the Hasse-Schmidt map $\theta^{[p]}(g)(t) = \theta(g)(t^p)$. Then $\theta^{[p]}$ is an approximate flow of radius $\Lambda^{1/p}$ with the same constant $c_0$, and $\theta^{[p]}_1 = 0$. If $\theta$ is an approximate additive flow, so is $\theta^{[p]}$.

(b) Let $\theta$ satisfy (F1) and (F2) at $\Lambda$ with constant $c_0$, and let $\theta'$ be a Hasse-Schmidt map with $|\theta'_mg - \theta_mg|\,\Lambda^m \le \varepsilon|g|$ for all $g \in K$ and $m \ge 0$, where $\varepsilon < 1$. Then $\theta'$ satisfies (F1) and (F2) at $\Lambda$, with constant $\max(c_0, \varepsilon)$.

Node: SG0V10180E · Lean: `Singularity.IsApproximateFlow.frobeniusTwist`

Lean: the additive case is `Singularity.IsApproximateAdditiveFlow.frobeniusTwist`.

Node: SG0V10180F · Lean: `Singularity.approximateFlow_of_near`

*Proof.* (a) The map $\theta^{[p]}$ is $\theta$ followed by the ring map $t \mapsto t^p$ of $K[[t]]$, so it is a Hasse-Schmidt map. Its coefficients are $\theta^{[p]}_{pm} = \theta_m$ and $\theta^{[p]}_n = 0$ for $p \nmid n$; in particular $\theta^{[p]}_1 = 0$. Put $\Lambda' = \Lambda^{1/p}$. (F1): for $m \ge 1$, $|\theta^{[p]}_{pm}g|\Lambda'^{pm} = |\theta_mg|\Lambda^m < |g|$, and the other coefficients vanish. (F3): if $\Lambda_1 > \Lambda'$, then $\Lambda_1^p > \Lambda$, and (F3) for $\theta$ at $\Lambda_1^p$ gives $g$ and $m$ with $|\theta^{[p]}_{pm}g|\Lambda_1^{pm} = |\theta_mg|(\Lambda_1^p)^m \ge |g|$. (F2): let $a, c \ge 0$. If $a = pm$ and $c = pl$, then by Lucas' theorem $\binom{pm + pl}{pl} \equiv \binom{m+l}{l} \pmod p$, so
$$\Bigl|\theta^{[p]}_a\theta^{[p]}_cg - \binom{a+c}{c}\theta^{[p]}_{a+c}g\Bigr|\Lambda'^{a+c} = \Bigl|\theta_m\theta_lg - \binom{m+l}{l}\theta_{m+l}g\Bigr|\Lambda^{m+l} \le c_0|g|.$$
If $p \nmid a$ or $p \nmid c$, then $\theta^{[p]}_a\theta^{[p]}_c = 0$, and also $\binom{a+c}{c}\theta^{[p]}_{a+c} = 0$: either $p \nmid a + c$, and then $\theta^{[p]}_{a+c} = 0$; or $p \mid a + c$, and then neither $a$ nor $c$ is divisible by $p$, so the last base $p$ digit of $c$ is nonzero while that of $a + c$ is $0$, and $\binom{a+c}{c} \equiv 0$ by Lucas' theorem. (F4) for $\theta^{[p]}$ at $\Lambda'$ is (F4) for $\theta$ at $\Lambda$, and (F5) holds with the same $p$-basis, since $\theta(b)(t^p)$ is a polynomial when $\theta(b)$ is.

(b) (F1): for $g \ne 0$ and $m \ge 1$, $|\theta'_mg|\Lambda^m \le \max(|\theta_mg|\Lambda^m, |\theta'_mg - \theta_mg|\Lambda^m)$, and the first term is less than $|g|$ by (F1) for $\theta$, the second at most $\varepsilon|g| < |g|$. In particular $|\theta'_mh|\Lambda^m \le |h|$ for all $h$ and $m$. (F2): write
$$\theta'_m\theta'_l - \binom{m+l}{l}\theta'_{m+l} = \Bigl(\theta_m\theta_l - \binom{m+l}{l}\theta_{m+l}\Bigr) + \theta'_m(\theta'_l - \theta_l) + (\theta'_m - \theta_m)\theta_l - \binom{m+l}{l}(\theta'_{m+l} - \theta_{m+l}),$$
apply it to $g$ and multiply by $\Lambda^{m+l}$. The first term is at most $c_0|g|$. The second is at most $\Lambda^l|(\theta'_l - \theta_l)g| \le \varepsilon|g|$, by the bound for $\theta'_m$ just proved. The third is at most $\varepsilon\Lambda^l|\theta_lg| \le \varepsilon|g|$, by (F1) for $\theta$. The fourth is at most $\varepsilon|g|$, since $|\binom{m+l}{l}| \le 1$. The ultrametric inequality gives the bound $\max(c_0, \varepsilon)|g|$. $\square$

Part (b) does not claim (F3), and (F3) does not follow in general: the hypothesis bounds $\theta' - \theta$ from above, so it cannot prevent $\theta'_mg$ from being much smaller than $\theta_mg$. What survives is this: if for every $\Lambda_1 > \Lambda$ condition (F3) for $\theta$ has a witness $(g, m)$ with $|\theta_mg|\Lambda^m > \varepsilon|g|$, then $|\theta'_mg| = |\theta_mg|$ by the ultrametric inequality, and the same $(g, m)$ is a witness for $\theta'$. Any later use of a perturbed flow must check (F3) again, either in this form or directly.

### The main example

The following example is the main example of Part V, and Sections 18.5, 19.2, 19.3, 20.2 and 21.3 return to it. The field and the valuation are those of Example 17.2.6 and of the example after Definition 8.3.3. We write $\hat\Omega = \kappa((x^{\mathbb R}))$ for the field of Definition 5.2.2 with its variable called $x$, where $\kappa \supseteq k$ is the algebraically closed field of large transcendence degree fixed there, so that $|x| = e^{-1}$ and the letter $t$ stays free for the variable of $K[[t]]$.

**Example 18.3.9 (an approximate additive flow at a point of corank one).** Let $k$ be an F-finite field of characteristic $p$ with $p$-basis $B_k$, let $\ell_1 < \ell_2 < \cdots$ be the primes different from $p$, and put $q_m = 1 - 1/\ell_m$. In $\hat\Omega$ let
$$y = \sum_{m \ge 1}x^{q_m},$$
a Hahn series whose support $\{q_1 < q_2 < \cdots\}$ is well ordered with supremum $1$. Let $K = k(x, y)$ with the restriction of the absolute value of $\hat\Omega$, and let $C$ be the algebraic closure of $k(x)$ in $\hat\Omega$. Put $\rho = e^{-1}$. Then:

1. every $z \in C$ satisfies $|y - z| > \rho$, and $\operatorname{dist}(y, C) = \rho$; in particular $y$ is transcendental over $k(x)$;
2. there is a unique Hasse-Schmidt map $\theta$ of $K$ that is the identity on $k(x)$ and has $\theta(y) = y + t$; it is the translation $\theta_{y,1}$ along $y$ for the $p$-basis $B = B_k \cup \{x, y\}$, and it is iterative;
3. for every $g \in K^\times$ there is $\mu_g < e$ with $|\theta_mg| \le \mu_g^m|g|$ for all $m \ge 0$; hence $\theta$ satisfies (F1) and (F4) at $\rho$;
4. $\theta$ satisfies (F3) at $\rho$;
5. $\theta$ is an approximate additive flow of radius $\rho = e^{-1}$, with (F2) for $c_0 = 0$ and (F5) for the $p$-basis $B$.

Node: SG0V10180G · Lean: `Singularity.CorankOne.translation_isApproximateAdditiveFlow`

Lean: part (5), with $\kappa$ algebraically closed, `Singularity.CorankOne.translation_isApproximateAdditiveFlow`, where (F5) is `Singularity.RatFuncTranslation.exists_isAbsolutePBasis_translate` and the general form is `Singularity.RatFuncTranslation.translation_isApproximateAdditiveFlow`. Part (1) is `Singularity.CorankOne.absVal_x_lt` with `Singularity.CorankOne.tendsto_absVal_tail` and `Singularity.CorankOne.eval₂_ne_zero`. Parts (2) to (4) hold for the translation `Singularity.RatFuncTranslation.translation` of $F(Y)$ at a point farther than $\rho$ from all roots, with (F3) from polynomials that have a root strictly nearest to $y$: `Singularity.RatFuncTranslation.translation_isIterative`, `Singularity.RatFuncTranslation.exists_isDominated`, `Singularity.RatFuncTranslation.translation_lt`, `Singularity.RatFuncTranslation.translation_tendsto` and `Singularity.RatFuncTranslation.translation_isApproximateFlow`. For the series $y$, (F3) at $\lvert x\rvert$ is `Singularity.CorankOne.exists_sharp`, through `Singularity.CorankOne.exists_sharp_witness`, and the translation is an approximate flow of radius $\lvert x\rvert$, `Singularity.CorankOne.translation_isApproximateFlow` and `Singularity.CorankOne.translation_radius`.

*Proof.* For $N \ge 0$ put $c_N = \sum_{m \le N}x^{q_m}$ and $L_N = \ell_1\cdots\ell_N$. Then $c_N \in k(x^{1/L_N}) \subseteq C$, and $y - c_N = x^{q_{N+1}} + (\text{terms of larger exponent})$, so $|y - c_N| = e^{-q_{N+1}}$, which decreases to $\rho$.

Step 1: the distance. Let $z \in C$ have degree $d$ over $k(x)$, and choose $N$ with $\ell_{N+1} > d$. Suppose $|y - z| < e^{-q_{N+1}}$. Then $|z - c_N| = e^{-q_{N+1}}$ by the ultrametric inequality. The field $F_N = k(x^{1/L_N})$ is a rational function field in $x^{1/L_N}$, and the absolute value restricts to it as the $x^{1/L_N}$-adic one, so its value group, written additively by $v = -\log|\cdot|$, is $\frac1{L_N}\mathbb Z$. The extension $F_N(z)/F_N$ has degree at most $d$. Its value group contains $\frac1{L_N}\mathbb Z$, hence $1$, and $v(z - c_N) = q_{N+1} = 1 - 1/\ell_{N+1}$, hence $1/\ell_{N+1}$; since $\ell_{N+1}$ is prime to $L_N$, it contains $\frac1{L_N\ell_{N+1}}\mathbb Z$. So the ramification index of $F_N(z)/F_N$ is at least $\ell_{N+1} > d$, which contradicts the fundamental inequality $e \le [F_N(z) : F_N]$ for the valuation of $F_N(z)$ (Theorem 4.4.3; for one extension, as here, it is the second inequality of Step 1 of the proof of Theorem 4.3.2). Hence $|y - z| \ge e^{-q_{N+1}} > \rho$. Together with $|y - c_N| \to \rho$ this gives $\operatorname{dist}(y, C) = \rho$, not attained. If $y$ were algebraic over $k(x)$, $z = y$ would give $0 > \rho$. This is part (1) of Example 17.2.6, with the same proof; perfectness of $k$ is not used.

Step 2: the map. By Step 1, $K = k(x)(y)$ is a rational function field in $y$ over $k(x)$. The $k(x)$-algebra map $k(x)[Y] \to K[[t]]$, $P \mapsto P(y + t)$, sends every nonzero $P$ to a series with constant term $P(y) \ne 0$, which is a unit; so it extends to a ring map $\theta : K \to K[[t]]$, $\theta(g)(t) = g(x, y + t)$, with constant term the identity. By Theorem 3.2.4(a), $B = B_k \cup \{x, y\}$ is a $p$-basis of $K$; $\theta$ fixes $B_k \cup \{x\}$ and sends $y$ to $y + t$, so it is the translation $\theta_{y,1}$ of Definition 18.2.5, and by Theorem 18.2.4 it is the only Hasse-Schmidt map with these values on $B$. Any Hasse-Schmidt map that is the identity on $k(x)$ and sends $y$ to $y + t$ has these values on $B$, which gives the uniqueness in (2). It is iterative by Corollary 18.2.6(b), since $\theta(1) = 1$; directly, $\theta^{(s)}\theta^{(t)}(g) = g(x, y + s + t) = \theta^{(s+t)}(g)$. Its first coefficient is the derivation $\partial_y$ dual to $B$, and on $P(y)$ with $P \in k(x)[Y]$ its coefficients are the Hasse derivatives of $P$, evaluated at $y$.

Step 3: (F1) and (F4). Let $g = P(y)/Q(y)$ with $P, Q \in k[x][Y]$ nonzero. Over the algebraically closed field $C$ factor $P = a\prod_i(Y - \alpha_i)$ and $Q = b\prod_j(Y - \beta_j)$ with $a, b \in k[x]$ and $\alpha_i, \beta_j \in C$. We compute in $\hat\Omega[[t]] \supseteq K[[t]]$, where the Gauss norm is defined in the same way. Since $\theta$ fixes $k[x]$,
$$\theta(g) = \frac{P(y + t)}{Q(y + t)} = g\cdot\prod_i(1 + u_it)\cdot\prod_j(1 + w_jt)^{-1}, \qquad u_i = \frac1{y - \alpha_i},\ w_j = \frac1{y - \beta_j}.$$
By Step 1, $|u_i| < e$ and $|w_j| < e$ for all $i, j$. Let $\mu_g$ be the largest of these finitely many absolute values (or $0$ if there are none); then $\mu_g < e$. Each factor $(1 + ut)^{\pm 1}$ is a series $\sum_mc_mt^m$ with $c_0 = 1$ and $|c_m| \le |u|^m \le \mu_g^m$, since $(1 + ut)^{-1} = \sum_m(-u)^mt^m$. The coefficient of $t^m$ in a product of such series is a sum of products $c^{(1)}_{m_1}c^{(2)}_{m_2}\cdots$ with $m_1 + m_2 + \dots = m$, each of absolute value at most $\mu_g^m$. Hence $\theta(g) = g\sum_me_mt^m$ with $e_0 = 1$ and $|e_m| \le \mu_g^m$, that is, $|\theta_mg| \le \mu_g^m|g|$. At $\rho = e^{-1}$ this gives $|\theta_mg|\rho^m \le (\mu_g/e)^m|g|$ with $\mu_g/e < 1$: this is less than $|g|$ for $m \ge 1$, which is (F1), and it tends to $0$, which is (F4).

Step 4: (F3). Fix $N \ge 1$ and let $G_N \in k(x)[Y]$ be the minimal polynomial of $c_N$ over $k(x)$. Since $p \nmid L_N$, the extension $k(x^{1/L_N})/k(x)$ is separable, so $G_N$ has distinct roots. Each root is $\sigma(c_N)$ for a $k(x)$-embedding $\sigma$ of $k(x^{1/L_N})$ into $\hat\Omega$. Such a $\sigma$ sends $x^{1/L_N}$ to $\zeta x^{1/L_N}$ for some $\zeta \in \kappa$ with $\zeta^{L_N} = 1$, hence $x^{q_m} = (x^{1/L_N})^{L_Nq_m}$ to $\zeta^{L_Nq_m}x^{q_m}$, where $L_Nq_m$ is an integer. Let $\alpha = \sigma(c_N) \ne c_N$ be a root, and let $m_0 \le N$ be the least index with $\zeta^{L_Nq_{m_0}} \ne 1$. Then
$$c_N - \alpha = \sum_{m_0 \le m \le N}(1 - \zeta^{L_Nq_m})\,x^{q_m}$$
has leading coefficient $1 - \zeta^{L_Nq_{m_0}} \in \kappa^\times$, so $|c_N - \alpha| = e^{-q_{m_0}} \ge e^{-q_N} > e^{-q_{N+1}} = |y - c_N|$, and therefore $|y - \alpha| = |c_N - \alpha| \ge e^{-q_N}$. Now put $g_N = G_N(y) \in K^\times$. Since $\theta$ fixes $k(x)$, $\theta_1(g_N) = G_N'(y)$, and
$$\frac{\theta_1(g_N)}{g_N} = \sum_\alpha\frac1{y - \alpha},$$
the sum over the roots $\alpha$ of $G_N$. The term $\alpha = c_N$ has absolute value $e^{q_{N+1}}$ and all the others have absolute value at most $e^{q_N} < e^{q_{N+1}}$. So $|\theta_1(g_N)| = e^{q_{N+1}}|g_N|$. Given $\Lambda_1 > \rho$, choose $N$ with $e^{-q_{N+1}} \le \Lambda_1$, which is possible because $e^{-q_{N+1}}$ decreases to $\rho$. Then $|\theta_1(g_N)|\Lambda_1 \ge e^{q_{N+1}}e^{-q_{N+1}}|g_N| = |g_N|$, which is (F3).

Step 5: conclusion. (F2) holds with $c_0 = 0$ because $\theta$ is iterative, and (F5) holds for $B$ because $\theta(b) = b$ for $b \in B_k \cup \{x\}$ and $\theta(y) = y + t$. With Steps 3 and 4, $\theta$ is an approximate additive flow of radius $\rho$. $\square$

Several features of the example are used later. The radius $e^{-1}$ is the distance from $y$ to the algebraic closure of $k(x)$, which is the coordinate distance $\varrho_y$ of Definition 17.1.3; Remark 17.2.7 explains the coincidence. The flow is exactly additive, and only (F1) and (F3), the sharpness and non-attainment of the radius, require work. Step 3 with $m = 1$ gives $|\partial_yg| \le \mu_g|g| < e|g|$, the bound of Example 17.2.6(3) for $\partial_y$, with a strict inequality for each $g$ and no uniform improvement, by Step 4. The witnesses of (F3) have $m = 1$ and $|\theta_1(g_N)|\rho = e^{q_{N+1} - 1}|g_N|$ with $e^{q_{N+1}-1} \to 1$; so by the remark after Lemma 18.3.8, every perturbation of $\theta$ as in Lemma 18.3.8(b) is again an approximate flow of radius $\rho$.

The valuation of $K$ is not Abhyankar in the sense of Definition 4.3.1: with the rational rank $\operatorname{rr}(v)$ and the residue transcendence degree $s(v)$ of Definitions 4.1.2 and 4.1.3, it has $\operatorname{rr}(v) + s(v) < \operatorname{trdeg}_kK$, and its corank $\operatorname{trdeg}_kK - \operatorname{rr}(v) - s(v)$ is positive. The field $K$ lies in the Hahn field $k((x^{\mathbb Q}))$, whose value group is $\mathbb Q$ and whose residue field is $k$; so the value group of $K$ has rational rank $1$ and its residue field is $k$, while $\operatorname{trdeg}_kK = 2$ by Step 1. So $\operatorname{rr}(v) = 1$, $s(v) = 0$ and the corank is $1$ (the value group itself is computed in Example 19.2.8). The valuation is thick: for perfect $k$ this is Example 17.2.6(3), which bounds $\partial_x$ by an Euler operator on Hahn series, and Example 18.4.8 treats F-finite $k$ in the same way. So $K$ is a point at which Statement F has content, and $\theta$ is a flow there given by an explicit formula. After normalization the valuation is a point of the link of E6 that does not lie on the skeleton (Exercise 18.7.12), so E6 already contains points that need flows.

**Figure 18.3.1 (the disc picture of Example 18.3.9).** The point $y$ at the centre. Around it, the closed disc of radius $e^{-1}$, drawn solid, and a nested sequence of larger closed discs $D(c_N, e^{-q_{N+1}})$, each containing $y$ and centred at the algebraic point $c_N$, with radii decreasing to $e^{-1}$. No point of $C$ lies in the solid disc: the discs shrink to it without a centre in $C$. The roots $\alpha_i$ of a polynomial $P \in k[x][Y]$ are drawn as points of $C$ outside the solid disc, and the arrow from $\alpha_i$ to $y$ is labelled $|y - \alpha_i| > e^{-1}$; this is why each factor $1 + t/(y - \alpha_i)$ has Gauss norm $1$ and moves nothing at radius $e^{-1}$, while the factor for a root near $c_N$ comes closest to violating (F1).

The section has given the objects of Statement F: the Gauss norm, the radius, the axioms (F1) to (F5) with their meaning as an approximate isometric action of a disc of the additive group, the composition and perturbation estimates, and one point of corank one where a flow is given by a formula. Section 18.4 relates flows to derivations and to thickness.
