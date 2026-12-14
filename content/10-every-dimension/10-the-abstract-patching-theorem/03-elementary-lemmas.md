---
title: Elementary lemmas
nodes: [SG0V10100D, SG0V10100E, SG0V10100F, SG0V10100G, SG0V10100H]
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Elementary lemmas

The proof of the abstract patching theorem uses a small set of tools, and this section proves all of them. Three are pure topology and arithmetic: a quantitative form of compactness that replaces Lebesgue numbers, the count of independent levels, and bump functions made of PL functions. One uses only the visibility axioms: the cutoff, which takes the place of a partition of unity and is, for a frame, a partition of unity made of ideals. One is pure geometry of boxes: collars. The last two are the operations on models from which every construction of Section 10.4 is built. Gluing joins two models along a level of a PL function and needs P1; slicing pulls a model on a family back to the base along the graph of a PL function and needs P2. Throughout, $\mathcal G$ is a patching system, and the hypotheses used by each lemma are named in its statement.

### Compactness, independent levels and bumps

**Lemma 10.3.1 (elementary facts).**

- (a) (compactness) Let $A \subseteq L_S$ be compact, $N \subseteq L_S$ open and $f : A \to \mathbb R$ continuous with $A \cap \{f \le 0\} \subseteq N$. Then $A \cap \{f \le d\} \subseteq N$ for some real $d > 0$.
- (b) If P3 holds with the integer $D$, every subset of $L_\emptyset$ with $k \ge D$ independent levels is empty.
- (c) If $K \subseteq L_\emptyset$ has $k$ independent levels, $\psi \in \mathrm{PL}_\emptyset$ and $x < y$, there is a real $c \in (x, y)$ such that $K \cap \{\psi = c\}$ has $k + 1$ independent levels.
- (d) If $K \subseteq L_\emptyset$ has $k$ independent levels and $w \in K$, there are $\lambda_0, \dots, \lambda_k \in \Phi_\emptyset$ whose values at $w$ are linearly independent over $\mathbb Q$.
- (e) (bumps) For $w \in L_\emptyset$ and an open set $N \supseteq \mathrm{Fib}(w)$ there is $\beta \in \mathrm{PL}_\emptyset$ with $\beta < 0$ on $\mathrm{Fib}(w)$ and $\{\beta \le 0\} \subseteq N$.

Node: SG0V10100D · Lean: `Singularity.Patching.PatchingSystem.exists_bump`

Lean: parts (a) to (d) are `Singularity.Patching.exists_pos_sublevel_subset`, `Singularity.Patching.PatchingSystem.eq_empty_of_indepLevels_ge`, `Singularity.Patching.PatchingSystem.exists_level_indep` and `Singularity.Patching.PatchingSystem.exists_indep_values`.

*Proof.* (a) The set $A \smallsetminus N$ is closed in the compact set $A$, hence compact. If it is empty, every $d > 0$ works. Otherwise $f > 0$ on it by hypothesis, so the continuous function $f$ attains a minimum $d_1 > 0$ on it, and $d = d_1/2$ works: a point of $A$ with $f \le d < d_1$ is not in $A \smallsetminus N$.

(b) Let $K$ have $k$ independent levels, with PL functions $\varphi_l$ and values $c_l$ as in Definition 10.1.8, and suppose $w \in K$. The PL functions $0 - (-1)$ and $\varphi_1, \dots, \varphi_k$ take the values $1, c_1, \dots, c_k$ at $w$, and these are linearly independent over $\mathbb Q$. By P3 the space of values at $w$ of PL functions has dimension at most $D$, so $k + 1 \le D$. Hence $k \ge D$ forces $K = \emptyset$.

(c) Let $\varphi_l$ and $c_l$ be as in Definition 10.1.8 for $K$. The $\mathbb Q$-span of $1, c_1, \dots, c_k$ is countable and the interval $(x, y)$ is not, so there is $c \in (x, y)$ outside this span. Then $1, c_1, \dots, c_k, c$ are linearly independent over $\mathbb Q$, and the PL functions $\varphi_1, \dots, \varphi_k, \psi$ take the constant values $c_1, \dots, c_k, c$ on $K \cap \{\psi = c\}$.

(d) Let $V$ be the $\mathbb Q$-span of the values $\lambda(w)$ for $\lambda \in \Phi_\emptyset$. It contains $1 = -(-1)(w)$, and it contains each $c_l = \alpha_l(w) - \beta_l(w)$, where $\varphi_l = \alpha_l - \beta_l$. So $\dim V \ge k + 1$. A spanning set of a vector space contains a basis, so $k + 1$ of the values $\lambda(w)$ are linearly independent.

(e) If $N = L_\emptyset$, take $\beta = -1$, with the presentation $(-1) - 0$. Otherwise let $w' \in L_\emptyset \smallsetminus N$. Then $w' \notin \mathrm{Fib}(w)$, so some $\lambda \in \Phi_\emptyset$ has $\lambda(w') \ne \lambda(w)$. Choose a rational $r$ strictly between $\lambda(w)$ and $\lambda(w')$, and let $\varphi_{w'}$ be $\lambda - r$ or $r - \lambda$, with the sign chosen so that $\varphi_{w'}(w) > 0 > \varphi_{w'}(w')$; by Lemma 10.1.5 it is a PL function. The open sets $\{\varphi_{w'} < 0\}$ cover the compact set $L_\emptyset \smallsetminus N$, so finitely many of them, for functions $\varphi_1, \dots, \varphi_m$, already cover it. Put $\beta = -\min_j \varphi_j$, a PL function by Lemma 10.1.5. Every PL function is constant on $\mathrm{Fib}(w)$, and $\varphi_j(w) > 0$, so $\beta < 0$ on $\mathrm{Fib}(w)$. If $\beta(w'') \le 0$, then $\varphi_j(w'') \ge 0$ for every $j$, so $w''$ lies in none of the sets that cover $L_\emptyset \smallsetminus N$, and $w'' \in N$. $\square$

Part (a) is how compactness enters every proof of Section 10.4: whenever a closed condition holds on a compact level set, it holds on a band around that level. Part (b) is the only use of P3, and it is what makes the induction of Section 10.4 finite. Part (e) uses the compactness of $L_\emptyset$ and nothing else. Since a level fibre is cut out by all log functions at once, a single log function cannot isolate it, and the bump is a minimum of finitely many separating functions. We will use bumps in the form: $\{\beta < 0\}$ is an open neighbourhood of $\mathrm{Fib}(w)$, and $\{\beta \le 0\}$ is a saturated set inside $N$.

On E6 the parts can be seen at once. There P3 holds with $D = 2$ (Example 10.1.10), so by (b) no nonempty set has two independent levels, which also follows from the fact that every PL function value at the point of level $a$ lies in $\mathbb Q + \mathbb Q a$. For (c), take $K = L_\emptyset$, with $0$ independent levels, $\psi = \log|y| - \log|x| = 2a - 1$, and the interval $(0, 1/2)$ in the role of $(x, y)$. The value $c = \sqrt 2 - 1$ lies in $(0, 1/2)$ and is irrational, and $K \cap \{\psi = c\} = \{a = 1/\sqrt 2\}$ has one independent level. For (d) on this set, with $k = 1$, the log functions $-1$ and $\log|x|$ have the values $-1$ and $-1/\sqrt 2$, which are linearly independent over $\mathbb Q$.

### The cutoff

In differential topology a function that equals $f$ on one region and $g$ on another is built from a partition of unity. Visibility is not linear, but it is compatible with maxima (V2) and it is local along levels (V4). A maximum of two log functions, one of which wins on each side of a band, plays the role of the partition of unity.

**Lemma 10.3.2 (cutoff).** Let $\theta \in \mathrm{PL}_S$ be universally seen, $\lambda \in \Phi_S$ and $f_1 < f_2$ reals. There is $\lambda_c \in \Phi_S$ such that for every $s \in M_S$ and every $z \in L_S$:

- (i) if $z \in \mathrm{Val}(s)$ and $\theta(z) < f_1$, then $z \in \mathrm{Vis}_s(\lambda_c)$;
- (ii) if $z \in \mathrm{Vis}_s(\lambda_c)$ and $\theta(z) > f_2$, then $z \in \mathrm{Vis}_s(\lambda)$;
- (iii) the statements (i) and (ii) hold with $\mathrm{Val}^\circ(s)$, $\mathrm{Vis}^\circ_s(\lambda_c)$ and $\mathrm{Vis}^\circ_s(\lambda)$ in place of $\mathrm{Val}(s)$, $\mathrm{Vis}_s(\lambda_c)$ and $\mathrm{Vis}_s(\lambda)$.

Node: SG0V10100E · Lean: `Singularity.Patching.PatchingSystem.exists_cutoff`

Lean: `Singularity.Patching.PatchingSystem.exists_cutoff` proves part (iii), the interior forms of (i) and (ii); the plain forms (i) and (ii) are not in Lean.

The point is that $\lambda_c$ does not depend on $s$: every model sees the cutoff wherever it is valid and $\theta$ is small, and seeing the cutoff where $\theta$ is large is as good as seeing $\lambda$.

*Proof.* The space $L_S$ is compact and $\lambda$ is continuous, so $-\lambda$ is bounded; choose a real $M > \max(-\lambda)$. Choose a rational $r \ne 0$ in $(f_1, f_2)$ and a rational $q > 0$ with $q(f_2 - r) > M$. Let $\theta = \alpha - \beta$ be the given presentation, and put
$$\varphi^+ = q\alpha + qr(-1), \quad \varphi^- = q\beta \quad \text{if } r > 0, \qquad \varphi^+ = q\alpha, \quad \varphi^- = q\beta + q|r|(-1) \quad \text{if } r < 0.$$
These lie in $\Phi_S$ by (D2), and in both cases $\varphi^+ - \varphi^- = q(\theta - r)$. Every model $s$ sees $\alpha$ and $\beta$ on $\mathrm{Val}(s)$, because $\theta$ is universally seen, and sees $-1$ there by (V1), so by (V2) it sees $\varphi^+$ and $\varphi^-$ at every point of $\mathrm{Val}(s)$. Put
$$\lambda_c = \max(\lambda + \varphi^+, \varphi^-) \in \Phi_S.$$
Where $\theta < f_1$, we have $\varphi^+ - \varphi^- = q(\theta - r) < q(f_1 - r) < 0$, and $\lambda \le 0$, so $\lambda + \varphi^+ \le \varphi^+ < \varphi^-$ and $\lambda_c = \varphi^-$. Where $\theta > f_2$, we have $\varphi^+ - \varphi^- > q(f_2 - r) > M > -\lambda$, so $\lambda + \varphi^+ > \varphi^-$ and $\lambda_c = \lambda + \varphi^+$.

(i) Let $z \in \mathrm{Val}(s)$ with $\theta(z) < f_1$. The level set of $\varphi^+ - \varphi^-$ through $z$ is the level set of $\theta$ through $z$, which lies in $\{\theta < f_1\}$, where $\varphi^- = \lambda_c$. The model $s$ sees $\varphi^+$ and $\varphi^-$ at $z$, so (V4), applied with $\varphi^+$, $\varphi^-$ in the roles of $\alpha$, $\beta$, with $\varphi^-$ in the role of $\lambda$ and $\lambda_c$ in the role of $\mu$, gives $z \in \mathrm{Vis}_s(\lambda_c)$.

(ii) Let $z \in \mathrm{Vis}_s(\lambda_c)$ with $\theta(z) > f_2$. Then $z \in \mathrm{Val}(s)$ by (V1), so $s$ sees $\varphi^\pm$ at $z$. The level set of $\theta$ through $z$ lies in $\{\theta > f_2\}$, where $\lambda_c = \lambda + \varphi^+$, so (V4) gives $z \in \mathrm{Vis}_s(\lambda + \varphi^+)$, and (V2) gives $z \in \mathrm{Vis}_s(\lambda)$.

(iii) The set $\mathrm{Val}^\circ(s) \cap \{\theta < f_1\}$ is open and, by (i), contained in $\mathrm{Vis}_s(\lambda_c)$, hence in $\mathrm{Vis}^\circ_s(\lambda_c)$. Likewise $\mathrm{Vis}^\circ_s(\lambda_c) \cap \{\theta > f_2\}$ is open and, by (ii), contained in $\mathrm{Vis}_s(\lambda)$, hence in $\mathrm{Vis}^\circ_s(\lambda)$. $\square$

For the link of a frame, write $\lambda = \log|J|$, $\varphi^+ = \frac1n\log|a|$ and $\varphi^- = \frac1n\log|b|$ for stable ideals $J$, $a$, $b$ and an integer $n \ge 1$. Since the maximum of $\log|I|$ and $\log|I'|$ is $\log|I + I'|$, the cutoff is $n\lambda_c = \log|J^na + b|$: an ideal that equals $J^n a$ where $\theta$ is large and the ideal $b$, which every model controls where it is valid, where $\theta$ is small. This is the partition of unity made of ideals.

**Example 10.3.3 (a cutoff on E6).** On E6 write $a = -\log|x|$, so that $\log|y| = a - 1$ and $a$ runs over $[0, 1]$. Take
$$\theta = \log|y| - \log|x| = 2a - 1, \qquad \lambda = \log|(x^2, y^3)| = \max(-2a, 3a - 3) = -\min(2a, 3 - 3a), \qquad f_1 = -\tfrac12, \quad f_2 = 0.$$
The function $\theta$ is universally seen, since every model of E6 sees every log function everywhere. The function $\min(2a, 3 - 3a)$ increases on $[0, 3/5]$, decreases on $[3/5, 1]$, and takes the value $6/5$ at $a = 3/5$, so $\max(-\lambda) = 6/5$. Take $r = -1/4 \in (f_1, f_2)$ and $q = 5$, so that $q(f_2 - r) = 5/4 > 6/5$, and any $M$ with $6/5 < M < 5/4$ works. Since $r < 0$, with $\alpha = \log|y|$ and $\beta = \log|x|$,
$$\varphi^+ = 5\log|y| = 5a - 5, \qquad \varphi^- = 5\log|x| + \tfrac54(-1) = -5a - \tfrac54,$$
and indeed $\varphi^+ - \varphi^- = 10a - \frac{15}4 = 5(\theta + \frac14)$. Now $\lambda + \varphi^+ = \max(3a - 5, 8a - 8)$, so $\lambda_c = \max(3a - 5, 8a - 8, -5a - \frac54)$. The three affine functions cross at $a = 15/32$, where $3a - 5 = -5a - \frac54$, and at $a = 3/5$, where $8a - 8 = 3a - 5$, which gives the following table.

| range of $a$ | $\lambda_c$ | the winning term |
|---|---|---|
| $[0, 15/32]$ | $-5a - 5/4$ | $\varphi^-$ |
| $[15/32, 3/5]$ | $3a - 5$ | $\lambda + \varphi^+$, with $\lambda = -2a$ |
| $[3/5, 1]$ | $8a - 8$ | $\lambda + \varphi^+$, with $\lambda = 3a - 3$ |

The region $\theta < f_1$ is $a < 1/4$, where $\lambda_c = \varphi^-$, and the region $\theta > f_2$ is $a > 1/2$, where $\lambda_c = \lambda + \varphi^+$, as the proof requires; the switch at $15/32$ lies in the band $[1/4, 1/2]$. As an ideal, with $J = (x^2, y^3)$ and $\log|xy| = -1$ on the link,
$$4\lambda_c = \max\bigl(4\log|J| + 20\log|y|,\ 20\log|x| + 5\log|xy|\bigr) = \log\bigl|J^4y^{20} + (x^{25}y^5)\bigr|.$$
For a check by hand: for $a < 1/4$ the right side is $-25a - 5(1 - a) = -20a - 5$, the log of the monomial $x^{25}y^5$, which is $4(-5a - \frac54)$; for $a > 1/2$ it is $4\lambda - 20(1 - a)$, the log of $J^4y^{20}$. The ideal $J^4y^{20} + (x^{25}y^5)$ contains $(xy)^{25}$, so it is stable. On E6 every model sees every log function, so the conclusions of the lemma are automatic; the example shows the shape of the cutoff and the ideal it is made of.

### Collars

The induction of Section 10.4 fills boxes whose boundary already carries a model. To join the filling to the given boundary model, the proof needs a universally seen function that is small near the boundary and whose levels near the boundary are again boundaries of boxes.

**Lemma 10.3.4 (collars).** Let $K \subseteq L_\emptyset$ be compact, $i \in \mathbb N$, $B$ a box and $N \subseteq L_{i+1}$ open with $\partial\mathrm{Box}_{i+1}(K, B) \subseteq N$. There are a universally seen $\theta \in \mathrm{PL}_{[i+1]}$, a function of the coordinates $\ell_0, \dots, \ell_i$ only, and a real $f_0 > 0$ such that:

- (i) $\theta < 0$ on $\partial\mathrm{Box}_{i+1}(K', B)$ for every $K' \subseteq L_\emptyset$;
- (ii) $\mathrm{Box}_{i+1}(K, B) \cap \{\theta \le f_0\} \subseteq N$;
- (iii) for every real $f$ with $0 < f \le f_0$ there is a box $B_f$ with
$$\mathrm{Box}_{i+1}(K', B) \cap \{\theta \ge f\} = \mathrm{Box}_{i+1}(K', B_f), \qquad \mathrm{Box}_{i+1}(K', B) \cap \{\theta = f\} = \partial\mathrm{Box}_{i+1}(K', B_f)$$
for every $K' \subseteq L_\emptyset$.

Node: SG0V10100F · Lean: `Singularity.Patching.PatchingSystem.exists_collar`

Lean: `Singularity.Patching.PatchingSystem.exists_collar` proves parts (ii) and (iii), and part (i) with $\theta \le 0$ in place of $\theta < 0$. The function $\theta$ of the coordinates $\ell_0, \dots, \ell_i$ is given explicitly in `Singularity.Patching.PatchingSystem.exists_collarFn`.

*Proof.* Write $B = ([lo_l, hi_l])_l$. The compact set $K$ is closed in the Hausdorff space $L_\emptyset$, so $p^{-1}(K)$ is closed in $L_{i+1}$, hence compact, and the set $A = \mathrm{Box}_{i+1}(K, B)$ is closed in $p^{-1}(K)$, hence compact. On $A$ the continuous function
$$g = \min_{l \le i} \min(\ell_l - lo_l,\ hi_l - \ell_l)$$
is nonnegative, and it vanishes exactly on $\partial\mathrm{Box}_{i+1}(K, B)$. Lemma 10.3.1(a), applied to $A$, $N$ and $g$, gives $d > 0$ with $A \cap \{g \le d\} \subseteq N$. Shrinking $d$, we may assume $d < (hi_l - lo_l)/2$ for every $l \le i$. Choose rationals $a_l \in (lo_l, lo_l + d/2)$ and $b_l \in (hi_l - d/2, hi_l)$ for $l \le i$, and put
$$\theta = \min_{l \le i} \min(\ell_l - a_l,\ b_l - \ell_l), \qquad f_0 = d/2.$$
Each $\ell_l - a_l$ and $b_l - \ell_l$ is a rational combination of a coordinate and the constant $-1$, so $\theta$ is a universally seen PL function by the remarks after Definition 10.1.6, and it depends only on $\ell_0, \dots, \ell_i$.

(i) At a point of $\partial\mathrm{Box}_{i+1}(K', B)$ some $\ell_l$ equals $lo_l < a_l$ or $hi_l > b_l$, so $\ell_l - a_l < 0$ or $b_l - \ell_l < 0$, and $\theta < 0$.

(ii) If $z \in A$ and $\theta(z) \le d/2$, then for some $l \le i$ either $\ell_l(z) - a_l \le d/2$, so $\ell_l(z) - lo_l < d/2 + d/2 = d$, or $b_l - \ell_l(z) \le d/2$, so $hi_l - \ell_l(z) < d$. Hence $g(z) < d$ and $z \in N$.

(iii) Let $0 < f \le f_0$ and let $B_f$ have the intervals $[a_l + f, b_l - f]$ for $l \le i$ and the intervals of $B$ for $l > i$. For $l \le i$,
$$-1 < lo_l < a_l + f < lo_l + d < hi_l - d < b_l - f < hi_l < 0,$$
so $B_f$ is a box and $[a_l + f, b_l - f] \subseteq [lo_l, hi_l]$. A point $z \in \mathrm{Box}_{i+1}(K', B)$ has $\theta(z) \ge f$ if and only if $\ell_l(z) \in [a_l + f, b_l - f]$ for every $l \le i$, that is, if and only if $z \in \mathrm{Box}_{i+1}(K', B_f)$; and $\mathrm{Box}_{i+1}(K', B_f) \subseteq \mathrm{Box}_{i+1}(K', B)$. Such a point has $\theta(z) = f$ if and only if some $\ell_l(z)$ equals $a_l + f$ or $b_l - f$, that is, if and only if $z \in \partial\mathrm{Box}_{i+1}(K', B_f)$. $\square$

The set $K'$ is arbitrary in (i) and (iii) because $\theta$ only looks at the coordinates. In Section 10.4 the lemma is applied with $N$ a set where a given boundary model is valid, and $K'$ runs over the small saturated pieces of $K$ on which local fillings are built. On the cube $[-1, 0]^{[i+1]}$ itself, with $K$ a point, the collar is the region between the boundary of $\prod_l[lo_l, hi_l]$ and the boundary of the inner box $\prod_l[a_l + f_0, b_l - f_0]$, and $\theta$ is the distance to the boundary of $\prod_l[a_l, b_l]$ in the maximum norm, with a sign.

### Gluing with interiors

Hypothesis P1 is stated for plain visible and matching sets, which are in general neither open nor closed. The proof of the theorem needs interiors, because only open conditions survive compactness arguments. The following lemma bridges the two: it applies P1 to an open set built from the data, and reads off interiors.

**Lemma 10.3.5 (gluing with interiors).** Assume P1.

- (a) Let $K \subseteq L_S$, $\psi = \alpha - \beta \in \mathrm{PL}_S$, reals $b < c$ and $s, t \in M_S$ with
$$K \cap \{\psi \le c\} \subseteq \mathrm{Vis}^\circ_s(\alpha) \cap \mathrm{Vis}^\circ_s(\beta), \qquad K \cap \{\psi \ge b\} \subseteq \mathrm{Vis}^\circ_t(\alpha) \cap \mathrm{Vis}^\circ_t(\beta), \qquad K \cap \{b \le \psi \le c\} \subseteq \mathrm{Mt}^\circ(s, t).$$
Then some $r \in M_S$ has $K \cap \{\psi \le c\} \subseteq \mathrm{Mt}^\circ(r, s)$ and $K \cap \{\psi \ge b\} \subseteq \mathrm{Mt}^\circ(r, t)$.
- (b) Let $C \subseteq L_S$ be compact, $\theta \in \mathrm{PL}_S$ universally seen, $f < f_0$ reals and $s, t \in M_S$ with
$$C \cap \{\theta \le f_0\} \subseteq \mathrm{Val}^\circ(s), \qquad C \cap \{\theta \ge f\} \subseteq \mathrm{Val}^\circ(t), \qquad C \cap \{\theta = f\} \subseteq \mathrm{Mt}^\circ(s, t).$$
Then some $r \in M_S$ has $C \cap \{\theta \le f\} \subseteq \mathrm{Mt}^\circ(r, s)$ and $C \cap \{\theta \ge f\} \subseteq \mathrm{Mt}^\circ(r, t)$.

Node: SG0V10100G · Lean: `Singularity.Patching.PatchingSystem.glue_interior_of`

Lean: part (b) is `Singularity.Patching.PatchingSystem.glue_collar`.

In (a) the first two hypotheses say that $s$ sees $\psi$ on a neighbourhood of each point of $K \cap \{\psi \le c\}$ and $t$ on a neighbourhood of each point of $K \cap \{\psi \ge b\}$. In (b) the band of (a) shrinks to the single level $\theta = f$, and compactness supplies the band; the price is that $\theta$ must be universally seen and $C$ compact. Part (b) is the form used with collars.

*Proof.* (a) Choose reals $b < x < y < c$. Let $C'$ be the set of $z \in L_S$ that satisfy the three conditions
$$\psi(z) > y \ \text{ or } \ z \in \mathrm{Vis}^\circ_s(\alpha) \cap \mathrm{Vis}^\circ_s(\beta); \qquad \psi(z) < x \ \text{ or } \ z \in \mathrm{Vis}^\circ_t(\alpha) \cap \mathrm{Vis}^\circ_t(\beta); \qquad \psi(z) \notin [x, y] \ \text{ or } \ z \in \mathrm{Mt}^\circ(s, t).$$
Each condition defines a union of two open sets, since $\psi$ is continuous, so $C'$ is open. It contains $K$. Indeed, let $z \in K$. If $\psi(z) \le c$, then $z$ lies in the interiors of the first condition by hypothesis, and if $\psi(z) > c$, then $\psi(z) > y$. The second condition is symmetric. If $x \le \psi(z) \le y$, then $b < \psi(z) < c$, so $z \in \mathrm{Mt}^\circ(s, t)$.

Apply P1 to $C'$, $\psi$, $x < y$, $s$ and $t$. Its hypotheses hold: a point of $C' \cap \{\psi \le y\}$ satisfies the first condition but not $\psi > y$, so $s$ sees $\alpha$ and $\beta$ there; symmetrically $t$ sees $\psi$ on $C' \cap \{\psi \ge x\}$; and $C' \cap \{x \le \psi \le y\} \subseteq \mathrm{Mt}^\circ(s, t) \subseteq \mathrm{Mt}(s, t)$. P1 gives $r$ with $C' \cap \{\psi \le y\} \subseteq \mathrm{Mt}(r, s)$ and $C' \cap \{\psi \ge x\} \subseteq \mathrm{Mt}(r, t)$. The sets $C' \cap \{\psi < y\}$ and $C' \cap \{\psi > x\}$ are open, so
$$C' \cap \{\psi < y\} \subseteq \mathrm{Mt}^\circ(r, s), \qquad C' \cap \{\psi > x\} \subseteq \mathrm{Mt}^\circ(r, t).$$
Now let $z \in K$. If $\psi(z) < y$, then $z \in \mathrm{Mt}^\circ(r, s)$. If $y \le \psi(z) \le c$, then $z \in \mathrm{Mt}^\circ(r, t)$, since $\psi(z) > x$, and $z \in \mathrm{Mt}^\circ(s, t)$, since $b < \psi(z) \le c$; by Lemma 10.1.3(3) $z \in \mathrm{Mt}^\circ(r, s)$. This proves $K \cap \{\psi \le c\} \subseteq \mathrm{Mt}^\circ(r, s)$. Symmetrically, a point of $K$ with $\psi(z) > x$ lies in $\mathrm{Mt}^\circ(r, t)$, and a point with $b \le \psi(z) \le x$ lies in $\mathrm{Mt}^\circ(r, s) \cap \mathrm{Mt}^\circ(s, t) \subseteq \mathrm{Mt}^\circ(r, t)$.

(b) The set $A = C \cap \{\theta \ge f\}$ is compact, and $A \cap \{\theta - f \le 0\} = C \cap \{\theta = f\} \subseteq \mathrm{Mt}^\circ(s, t)$. Lemma 10.3.1(a), applied to $A$, the open set $\mathrm{Mt}^\circ(s, t)$ and $\theta - f$, gives $d > 0$ with $C \cap \{f \le \theta \le f + d\} \subseteq \mathrm{Mt}^\circ(s, t)$. Apply (a) to $K = C$, $\psi = \theta$, $b = f$ and $c = \min(f + d/2, f_0) > f$. Write $\theta = \alpha - \beta$. Since $\theta$ is universally seen, $\mathrm{Val}(s) \subseteq \mathrm{Vis}_s(\alpha) \cap \mathrm{Vis}_s(\beta)$, so $\mathrm{Val}^\circ(s) \subseteq \mathrm{Vis}^\circ_s(\alpha) \cap \mathrm{Vis}^\circ_s(\beta)$, and the same holds for $t$. So the first hypothesis of (a) follows from $C \cap \{\theta \le c\} \subseteq C \cap \{\theta \le f_0\} \subseteq \mathrm{Val}^\circ(s)$, the second from $C \cap \{\theta \ge f\} \subseteq \mathrm{Val}^\circ(t)$, and the third from the choice of $d$. Part (a) gives $r$ with $C \cap \{\theta \le f\} \subseteq C \cap \{\theta \le c\} \subseteq \mathrm{Mt}^\circ(r, s)$ and $C \cap \{\theta \ge f\} \subseteq \mathrm{Mt}^\circ(r, t)$. $\square$

The hypothesis of (a) reads "sees on a neighbourhood" and not "sees" for a reason. If $s$ were only assumed to see $\psi$ on $K \cap \{\psi \le c\}$, one could apply P1 to $K$ itself and obtain $K \cap \{\psi \le y\} \subseteq \mathrm{Mt}(r, s)$, but nothing about interiors, since $K$ need not be open. Applying P1 to the open set $C'$ is what produces open sets inside the matching sets. Section 10.4 meets the same issue whenever it uses one of P2, P4, P5 and P6, which are also stated for plain sets, and there the passage from plain sets to interiors has to be tracked step by step.

### Slicing

The last tool brings a model on a family back to the base. Given a model $\Xi$ on $L_T$, with $T = S \sqcup U$, and PL functions $m_u$ on $L_S$, the *slice* over $w \in L_S$ is the set of points over $w$ whose new coordinates are $m_u(w)$; when $L_T = L_S \times \prod_u[-N_u, 0]$ it is the point $(w, (m_u(w))_u)$ of the graph of $m = (m_u)_u$. Slicing produces a model on $L_S$ that sees what $\Xi$ sees along the slices and matches the models that $\Xi$ matches along them.

**Lemma 10.3.6 (slicing).** Assume P2. Let $T = S \sqcup U$ with $U$ a finite set of variables, $\lambda \in \Phi_S$, and for each $u \in U$ let $m_u \in \mathrm{PL}_S$ be dominated by $\lambda$. Let $\Xi \in M_T$ and $s_1, s_2 \in M_S$. For $w \in L_S$ put
$$\Gamma_w = \{z \in p_{ST}^{-1}(w) : \ell_u(z) = m_u(w) \text{ for all } u \in U\}.$$
There is $Z \in M_S$ such that for every $w \in L_S$ with $-N_u < m_u(w) < 0$ for all $u \in U$:

- (i) if $\Gamma_w \subseteq \mathrm{Vis}_\Xi(p_{ST}^*\lambda)$, then $w \in \mathrm{Vis}_Z(\lambda)$;
- (ii) if in addition, for some $j \in \{1, 2\}$, $w \in \mathrm{Vis}_{s_j}(\lambda)$ and $\Gamma_w \subseteq \mathrm{Mt}(\Xi, s_j|_T)$, then $w \in \mathrm{Mt}(Z, s_j)$.

If $U = \{v\}$ has one element, (ii) holds with the condition $w \in \mathrm{Vis}_{s_j}(\lambda)$ replaced by "$s_j$ sees $m_v$ at $w$". In addition:

- (a) for continuous functions $g_u : L_S \to \mathbb R$ ($u \in U$) and an open set $N \subseteq L_T$, the set of $w \in L_S$ such that every $z \in p_{ST}^{-1}(w)$ with $\ell_u(z) = g_u(w)$ for all $u$ lies in $N$ is open;
- (b) (interior form) let $K \subseteq L_S$ be a set with $-N_u < m_u < 0$ on $K$ for all $u$ and $\Gamma_w \subseteq \mathrm{Vis}^\circ_\Xi(p_{ST}^*\lambda)$ for all $w \in K$; then $K \subseteq \mathrm{Vis}^\circ_Z(\lambda)$; and if $C \subseteq K$ satisfies $C \subseteq \mathrm{Vis}^\circ_{s_j}(\lambda)$ and $\Gamma_w \subseteq \mathrm{Mt}^\circ(\Xi, s_j|_T)$ for all $w \in C$, then $C \subseteq \mathrm{Mt}^\circ(Z, s_j)$.

Node: SG0V10100H · Lean: `Singularity.Patching.PatchingSystem.slice`

Lean: `Singularity.Patching.PatchingSystem.slice` proves (i) and (ii), and their interior forms, with one model $s$ in place of $s_1, s_2$. The form for one variable with two models, where (ii) asks that $s_j$ see $m_v$ at $w$, is `Singularity.Patching.PatchingSystem.slice_one`. Part (a) is `Singularity.Patching.PatchingSystem.isOpen_sliceSet_subset` and part (b), for one model, is `Singularity.Patching.PatchingSystem.slice_interior`.

*Proof.* If $U = \emptyset$, then $T = S$, $\Gamma_w = \{w\}$, and we take $Z = \Xi$. Statement (i) is the hypothesis. For (ii), $w \in \mathrm{Mt}(\Xi, s_j|_S)$ by hypothesis, and $w \in \mathrm{Vis}_{s_j}(\lambda) \subseteq \mathrm{Val}(s_j)$, so $s_j|_S$ and $s_j$ match at $w$ by Lemma 10.1.3(5); by (10.1), $w \in \mathrm{Mt}(\Xi, s_j) = \mathrm{Mt}(Z, s_j)$.

*One variable.* Let $U = \{v\}$ and write $m = m_v = \alpha - \beta$. Apply P2 to $T = S \sqcup \{v\}$, $\alpha$, $\beta$, $\lambda$, $\Xi$, $s_1$ and $s_2$, and let $Z$ be the model $r$ it provides. The set $\Gamma_w$ is the set of P2 for $\psi = m$. Let $w$ satisfy $-N_v < m(w) < 0$ and $\Gamma_w \subseteq \mathrm{Vis}_\Xi(p_{ST}^*\lambda)$. Because $m$ is dominated by $\lambda$, the model $\Xi \in M_T$ sees $p_{ST}^*\alpha$ and $p_{ST}^*\beta$ wherever it sees $p_{ST}^*\lambda$, hence on $\Gamma_w$. So the hypothesis of P2 holds at $w$, and P2 gives (i), and gives $w \in \mathrm{Mt}(Z, s_j)$ whenever $s_j$ sees $m$ at $w$ and $\Gamma_w \subseteq \mathrm{Mt}(\Xi, s_j|_T)$. This is the strengthened (ii). If $w \in \mathrm{Vis}_{s_j}(\lambda)$, then $s_j$ sees $m$ at $w$, by domination with $T = S$, which gives (ii).

*Several variables.* Let $U = \{u_1, \dots, u_n\}$ with $n \ge 1$, and put $T_k = S \sqcup \{u_1, \dots, u_k\}$ for $0 \le k \le n$, so $T_0 = S$ and $T_n = T$. For $1 \le k \le n$ let $m'_k = p_{ST_{k-1}}^* m_{u_k} \in \mathrm{PL}_{T_{k-1}}$ and $\lambda_{k-1} = p_{ST_{k-1}}^*\lambda$. The function $m'_k$ is dominated by $\lambda_{k-1}$, because for $T' \supseteq T_{k-1}$ the pullbacks of $m'_k$ and $\lambda_{k-1}$ to $L_{T'}$ are the pullbacks of $m_{u_k}$ and $\lambda$ along $p_{ST'}$, by (D1). For $j = 1, 2$ let $\sigma_{j, 0} = s_j$ and $\sigma_{j, k} = s_j|_{T_k}$ for $k \ge 1$. Put $Z_n = \Xi$, and for $k = n, n - 1, \dots, 1$ let $Z_{k-1} \in M_{T_{k-1}}$ be the model given by the one variable case for $T_{k-1} \sqcup \{u_k\} = T_k$, the log function $\lambda_{k-1}$, the function $m'_k$, the model $Z_k$ and the two models $\sigma_{1, k-1}$, $\sigma_{2, k-1}$. Let $Z = Z_0$.

Fix $w \in L_S$ with $-N_u < m_u(w) < 0$ for all $u$, and for $0 \le k \le n$ let $\Gamma^k_w$ be the set of $z \in L_{T_k}$ with $p_{ST_k}(z) = w$ and $\ell_{u_i}(z) = m_{u_i}(w)$ for $i \le k$; so $\Gamma^n_w = \Gamma_w$ and $\Gamma^0_w = \{w\}$. Let $J$ be the set of $j \in \{1, 2\}$ with $w \in \mathrm{Vis}_{s_j}(\lambda)$ and $\Gamma_w \subseteq \mathrm{Mt}(\Xi, s_j|_T)$. Assume $\Gamma_w \subseteq \mathrm{Vis}_\Xi(p_{ST}^*\lambda)$. We show by descending induction on $k$ that
$$\Gamma^k_w \subseteq \mathrm{Vis}_{Z_k}(\lambda_k), \qquad \Gamma^k_w \subseteq \mathrm{Mt}(Z_k, \sigma_{j, k}) \text{ for } j \in J.$$
For $k = n$ this is the assumption. Let $1 \le k \le n$ and assume the claim for $k$. Let $z \in \Gamma^{k-1}_w$. The slice over $z$ for the one variable step is $\{y \in p_{T_{k-1}T_k}^{-1}(z) : \ell_{u_k}(y) = m'_k(z)\}$. Since $m'_k(z) = m_{u_k}(w)$ and the coordinates are compatible with the maps $p$, this slice is contained in $\Gamma^k_w$, and $-N_{u_k} < m'_k(z) < 0$. By the claim for $k$, the slice lies in $\mathrm{Vis}_{Z_k}(\lambda_k)$, and the one variable case gives $z \in \mathrm{Vis}_{Z_{k-1}}(\lambda_{k-1})$. Now let $j \in J$. By (V5), $z \in \mathrm{Vis}_{\sigma_{j, k-1}}(\lambda_{k-1})$. By the claim for $k$, the slice lies in $\mathrm{Mt}(Z_k, \sigma_{j, k})$, and the one variable case needs it in $\mathrm{Mt}(Z_k, \sigma_{j, k-1}|_{T_k})$. The models $\sigma_{j, k}$ and $\sigma_{j, k-1}|_{T_k}$ are $s_j|_{T_k}$ and either $s_j|_{T_k}$ (if $k = 1$) or $(s_j|_{T_{k-1}})|_{T_k}$; by Lemma 10.1.3(5) they match on $p_{ST_k}^{-1}\mathrm{Val}(s_j)$, which contains the slice because $w \in \mathrm{Vis}_{s_j}(\lambda) \subseteq \mathrm{Val}(s_j)$. By (10.1) the slice lies in $\mathrm{Mt}(Z_k, \sigma_{j, k-1}|_{T_k})$, and the one variable case gives $z \in \mathrm{Mt}(Z_{k-1}, \sigma_{j, k-1})$. This proves the claim for $k - 1$. For $k = 0$ the claim says $w \in \mathrm{Vis}_Z(\lambda)$ and $w \in \mathrm{Mt}(Z, s_j)$ for $j \in J$, which are (i) and (ii).

(a) Let $F$ be the set of $z \in L_T$ with $\ell_u(z) = g_u(p_{ST}(z))$ for all $u$ and $z \notin N$. It is closed in the compact space $L_T$, hence compact, so $p_{ST}(F)$ is compact, hence closed in the Hausdorff space $L_S$. The set in question is the complement of $p_{ST}(F)$.

(b) Let $O_1$ be the set of $w \in L_S$ with $-N_u < m_u(w) < 0$ for all $u$ and $\Gamma_w \subseteq \mathrm{Vis}^\circ_\Xi(p_{ST}^*\lambda)$. It is open by (a), applied to $g_u = m_u$ and $N = \mathrm{Vis}^\circ_\Xi(p_{ST}^*\lambda)$, intersected with the open sets $\{-N_u < m_u < 0\}$. It contains $K$, and by (i) it is contained in $\mathrm{Vis}_Z(\lambda)$, so $K \subseteq O_1 \subseteq \mathrm{Vis}^\circ_Z(\lambda)$. Let $O_2$ be the set of $w \in O_1 \cap \mathrm{Vis}^\circ_{s_j}(\lambda)$ with $\Gamma_w \subseteq \mathrm{Mt}^\circ(\Xi, s_j|_T)$. It is open by (a), it contains $C$, and by (ii) it is contained in $\mathrm{Mt}(Z, s_j)$, so $C \subseteq \mathrm{Mt}^\circ(Z, s_j)$. $\square$

The proof of (b) needs no compactness of $K$ or $C$: the compactness of $L_T$ in (a) does the work. Part (a) uses the Hausdorff property of $L_S$, through the fact that a continuous map from a compact space to a Hausdorff space is closed. The two model form is used in Proposition 10.4.2, Step 4, with one slicing variable and a slicing function that is dominated by the log function to be seen but not universally seen; there one model is the given model on one side of a band and the other the given model on the other side. Restriction is not functorial, and the comparison of $s_j|_{T_k}$ with $(s_j|_{T_{k-1}})|_{T_k}$ through Lemma 10.1.3(5) is the place where this matters.

**Example 10.3.7 (slices in a product system).** Suppose that $L_T = L_S \times \prod_{u \in U}[-N_u, 0]$ with $p_{ST}$ the projection, as in the trivial system and in the examples of Section 10.5. Then $\Gamma_w$ is the single point $(w, (m_u(w))_u)$, and the union of the slices over $\{-N_u < m_u < 0\}$ is the graph of $m = (m_u)_u$ over this set. Condition (i) of Lemma 10.3.6 asks that $\Xi$ see $p_{ST}^*\lambda$ at the points of the graph, and the lemma produces $Z$ on $L_S$ that sees $\lambda$ at their projections. In the trivial system, with $S = \{0\}$, $U = \{1\}$, $N_0 = N_1 = 1$ and $m = \frac12\ell_0 - \frac14$, with the presentation $(\frac12\ell_0 + \frac14(-1)) - 0$, the slices form the segment from $(-1, -3/4)$ to $(0, -1/4)$ in the square $[-1, 0]^2$, which lies in the open strip $-1 < \ell_1 < 0$. For a frame, $L_T$ is not a product, and $\Gamma_w$ is in general a large compact set; this is why condition (i) is about the whole slice.
