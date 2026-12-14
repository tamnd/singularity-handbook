---
title: States, discs and the potential
nodes: [SG0V101501, SG0V101502, SG0V101503, SG0V101504, SG0V101505]
sources: [EP, BGR, Kuh10b, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## States, discs and the potential

Let $(l, U)$ be a one variable state (Definition 14.3.1) and let $\psi \in l[Y]$ be a nonzero polynomial. Chapters 15 to 17 look for a chart of $l(U)$ in which $\psi(U)$ is a monomial. Suppose first that $U$ is far from every zero of $\psi$, compared with how well elements of $l$ approximate $U$. Then $|\psi(U)|$ is decided by elements of $l$, and a toric change of coordinates is enough; Section 15.2 proves this. The obstacle is the zeros of $\psi$ that lie closer to $U$ than any point of $l$. They lie in a disc around $U$ that is determined by $l$ alone, and their number, the potential, is the main measure of how hard the step is. This section defines the disc and the potential, proves the elementary facts about them, and records how they behave when an algebraic element is adjoined to the base.

Throughout the chapter $k$ is a perfect field of characteristic $p$, and $\Omega$ is the algebraically closed complete valued field of Chapter 14, with its absolute value $|\cdot|$, trivial on $k$. A function field in $\Omega$ is a subfield of $\Omega$ finitely generated over $k$ on which $|\cdot|$ is nontrivial. For a subfield $F \subseteq \Omega$ we write $F^h$ for its henselization inside $\Omega$, $\kappa_F$ for its residue field, $\mathrm{rr}(F)$ for its rational rank and $s(F)$ for the transcendence degree of $\kappa_F$ over $k$. For $z \in \Omega$ we put $\mathrm{dist}(z, F) = \inf_{c \in F} |z - c|$, and $D^-(z, \rho) = \{w \in \Omega : |w - z| < \rho\}$ and $D(z, \rho) = \{w \in \Omega : |w - z| \le \rho\}$ are the open and the closed disc. The letter $q$ always denotes a power $p^j$ of $p$.

Recall that a one variable state is a pair $(l, U)$ in which $l$ is a function field in $\Omega$ and $U \in \Omega$ is transcendental over $l$, such that $\mathrm{rr}(l(U)) = \mathrm{rr}(l)$ and $s(l(U)) = s(l)$, and either $|U| < 1$, or $|U| = 1$ and $|U - c| \ge 1$ for every $c \in l$. Its distance is $\delta = \mathrm{dist}(U, l)$. We say state for short.

### The disc of a state

The first idea is to take the open disc $D^-(U, \delta)$: it contains the points that are closer to $U$ than every element of $l$ can be, at least when $\delta$ is attained. When $\delta$ is an infimum that is not attained, every point of the sphere $|z - U| = \delta$ is also closer to $U$ than every element of $l$, and the open disc misses these points. The right definition compares with the elements of $l$ one at a time.

**Definition 15.1.1 (disc of a state).** Let $(l, U)$ be a state. Its disc is
$$B_l(U) = \{z \in \Omega : |U - z| < |U - c| \text{ for every } c \in l\}.$$

Node: SG0V101501 · Lean: `Singularity.Monomialization.disc`

The point $U$ itself lies in $B_l(U)$, because $U \notin l$. In the example that runs through this chapter (Example 15.1.6), $l = k(x)$ and $U = x^{1/2}(1 + f)$ with $f$ a power series, and the disc is the open disc $D^-(U, |x|^{1/2})$. For a non-example of the naive definition, Section 16.1 gives a state in which $\delta$ is not attained and $p - 1$ of the $p$ zeros of the relevant polynomial lie on the sphere $|z - U| = \delta$, the remaining one lying in $D^-(U, \delta)$ (Proposition 16.1.3). The zeros on the sphere lie in $B_l(U)$ but not in $D^-(U, \delta)$, so the potential is $p$, while the open disc would give $1$; the $p$ zeros together are the conjugates that carry the independent defect of that example. Lemma 15.1.3 below shows that $B_l(U)$ is always one of the two discs of radius $\delta$. The formula of the definition makes sense for every subfield $F \subseteq \Omega$ and every $U \in \Omega$, and we write $B_F(U)$ in this generality; it is needed when $F = l(a)$ for an element $a$ close to $U$, where $(F, U)$ is not always a state.

### Potential, root degree sum and measure

The induction of Chapters 15 to 17 runs on the zeros of $\psi$ in the disc. Each step adjoins to $l$ an algebraic element close to $U$, which either shrinks the disc, so that fewer zeros lie in it, or keeps the zeros but lowers their degrees over the base. Two numbers record this, and a flag records whether $|U| = 1$.

**Definition 15.1.2 (potential, root degree sum, measure).** Let $(l, U)$ be a state and $\psi \in l[Y]$ nonzero. The potential $\mathrm{pot}(l, U, \psi)$ is the number of zeros of $\psi$ in $B_l(U)$, counted with multiplicity; the same formula defines $\mathrm{pot}(F, U, \psi)$ for every subfield $F \subseteq \Omega$, $U \in \Omega$ and nonzero $\psi \in F[Y]$. The root degree sum is
$$\mathrm{rds}(l, \psi) = \sum_{\tau} [l^h(\tau) : l^h],$$
where $\tau$ runs over all zeros of $\psi$ in $\Omega$, counted with multiplicity, and the degree includes the inseparable degree. The measure is
$$\mu(l, U, \psi) = \big(2\,\mathrm{pot}(l, U, \psi) + [\,|U| = 1\,],\ \mathrm{rds}(l, \psi)\big) \in \mathbb N^2,$$
where $[\,|U| = 1\,]$ is $1$ if $|U| = 1$ and $0$ otherwise, and $\mathbb N^2$ is ordered lexicographically. We call $2\,\mathrm{pot}(l, U, \psi) + [\,|U| = 1\,]$ the first measure entry.

Node: SG0V101502 · Lean: `Singularity.Monomialization.measure`

Lean: the potential is `Singularity.Monomialization.pot` and the root degree sum is `Singularity.Monomialization.rootDegreeSum`.

Some remarks explain the shape of $\mu$. The root degree sum counts all zeros of $\psi$, not only those in the disc, because a later step changes the disc. It counts the full degree, because in the purely inseparable case the separable degree does not drop (Lemma 15.4.4(b) uses the full degree). The potential alone does not always drop in the tame step (Example 15.5.5), which is why the root degree sum is needed at all. The flag $[\,|U| = 1\,]$ separates the unit start from states with $|U| < 1$; Section 17.3 uses it, and the parity of the first entry tells the two kinds of state apart. In Example 15.1.6 we find $\mu = (2, 4)$. For a non-example, counting zeros without multiplicity would give potential $1$ for $\psi = Y^p - x$ in Example 15.3.8, where the multiplicity count gives $p$; Chapter 16 needs the potential to be a multiple of the level $q$ (Corollary 16.3.3), and only the count with multiplicity has this property (Exercise 15.7.4).

### The disc is a disc

**Lemma 15.1.3 (the disc).** Let $(l, U)$ be a state with distance $\delta$.

(a) $\delta \le |U| \le 1$, and $\delta = 1$ if $|U| = 1$.

(b) No $c \in l^h$ satisfies $|U - c| < \delta$. In particular $\mathrm{dist}(U, l^h) = \delta$.

(c) $B_l(U) = B_{l^h}(U)$, where $B_{l^h}(U)$ is defined by the same formula with $l^h$ in place of $l$.

(d) If some $c \in l$ has $|U - c| = \delta$, then $B_l(U) = D^-(U, \delta)$. Otherwise $B_l(U) = D(U, \delta)$.

Node: SG0V101503 · Lean: `Singularity.Monomialization.IsState.disc_henselizationIn`

Lean: the other parts are `Singularity.Monomialization.distance_le_absVal`, `Singularity.Monomialization.IsState.absVal_le_one`, `Singularity.Monomialization.IsState.distance_eq_one`, `Singularity.Monomialization.distance_henselizationIn`, `Singularity.Monomialization.disc_eq_of_attained` and `Singularity.Monomialization.disc_eq_of_not_attained`.

*Proof.* (a) Since $0 \in l$, $\delta \le |U - 0| = |U|$, and $|U| \le 1$ by the definition of a state. If $|U| = 1$, the state condition says $|U - c| \ge 1$ for all $c \in l$, so $\delta \ge 1$ and hence $\delta = 1$.

(b) Let $c \in l^h$. By Proposition 13.3.2 (H1), $l^h$ lies in the closure of $l$, so there is $c' \in l$ with $|c - c'| < \delta$ if $\delta > 0$. If $|U - c| < \delta$, then $|U - c'| \le \max(|U - c|, |c - c'|) < \delta$, which contradicts the definition of $\delta$. If $\delta = 0$ there is nothing to prove. Since $l \subseteq l^h$, also $\mathrm{dist}(U, l^h) \le \delta$, and so $\mathrm{dist}(U, l^h) = \delta$.

(c) Since $l \subseteq l^h$, the set $B_{l^h}(U)$ is defined by more conditions, so $B_{l^h}(U) \subseteq B_l(U)$. Conversely let $z \in B_l(U)$ and $c \in l^h$. The element $U$ is transcendental over $l$, hence not in $l^h$, so $|U - c| > 0$; this settles the case $z = U$. If $z \neq U$, choose $c' \in l$ with $|c - c'| < |U - z|$, which is possible by (H1). Then $|U - c'| > |U - z| > |c - c'|$, the first inequality because $z \in B_l(U)$. By the ultrametric inequality $|U - c| = |U - c'| > |U - z|$. So $z \in B_{l^h}(U)$.

(d) Suppose $|U - c_0| = \delta$ for some $c_0 \in l$. If $z \in B_l(U)$, then $|U - z| < |U - c_0| = \delta$. If $|U - z| < \delta$, then $|U - z| < \delta \le |U - c|$ for all $c \in l$. So $B_l(U) = D^-(U, \delta)$. Suppose now that no $c \in l$ has $|U - c| = \delta$, so that $|U - c| > \delta$ for all $c \in l$. If $|U - z| \le \delta$, then $|U - z| < |U - c|$ for all $c$, so $z \in B_l(U)$. If $|U - z| > \delta$, then by the definition of the infimum there is $c \in l$ with $|U - c| < |U - z|$, and $z \notin B_l(U)$. So $B_l(U) = D(U, \delta)$. $\square$

When $\delta = 0$ the infimum is not attained, because $U \notin l$, and (d) gives $B_l(U) = D(U, 0) = \{U\}$. A polynomial $\psi \in l[Y]$ does not vanish at the transcendental element $U$, so a state of distance $0$ has potential $0$ for every $\psi$. This is the situation of the arc valuations of Chapter 14.

**Figure 15.1.1 (the disc of a state).** Draw $U$ at the centre and the elements of $l$ as points at distances $|U - c| \ge \delta$ from it. If one of them, $c_0$, lies on the circle of radius $\delta$, the disc $B_l(U)$ is the open disc inside this circle, and a zero of $\psi$ on the circle, such as the zero $-x^{1/2}$ of Example 15.1.6, is outside it. If no element of $l$ reaches the circle, the points of $l$ accumulate on it from outside, and $B_l(U)$ is the closed disc, circle included; zeros of $\psi$ on the circle then count for the potential. In both pictures the zeros of $\psi$ inside $B_l(U)$ are the ones that no element of $l$ separates from $U$.

| Case | $\delta$ attained | $B_l(U)$ | zeros of $\psi$ on the sphere $\lvert z - U\rvert = \delta$ |
|---|---|---|---|
| open | yes | $D^-(U, \delta)$ | not counted |
| closed | no, $\delta > 0$ | $D(U, \delta)$ | counted |
| point | no, $\delta = 0$ | $\{U\}$ | none |

**Lemma 15.1.4 (the measure is a well-order).** The set $\mathbb N^2$ with the lexicographic order is well ordered.

Node: SG0V101504 · Lean: `Singularity.Monomialization.measure_wellFounded`

*Proof.* Let $S \subseteq \mathbb N^2$ be nonempty. Let $n_0$ be the least first entry of an element of $S$, and $m_0$ the least second entry of an element of $S$ with first entry $n_0$. Then $(n_0, m_0) \in S$, and every $(n, m) \in S$ has $n > n_0$, or $n = n_0$ and $m \ge m_0$; so $(n_0, m_0)$ is the least element of $S$. $\square$

The lemma is what makes the induction of Section 17.3 terminate: every step replaces the triple $(l, U, \psi)$ by triples of smaller measure, and there is no infinite strictly decreasing sequence in $\mathbb N^2$. The length of a decreasing chain that starts at a given element is not bounded, since all the elements $(0, m)$ lie below $(1, 0)$; so the induction cannot be replaced by an induction on one natural number computed from the pair in an obvious way. Exercise 15.7.1 asks for the order type.

### Adjoining an algebraic element

Each step of the induction replaces $l$ by $l(a)$ for an element $a$ algebraic over $l$, and usually $U$ by $U - a$. The following proposition says that this keeps us among states and does not increase the potential.

**Proposition 15.1.5 (base change by algebraic elements).** Let $(l, U)$ be a state, $\psi \in l[Y]$ nonzero, and $a \in \Omega$ algebraic over $l$.

(a) $l(a)$ is a function field in $\Omega$ of the same transcendence degree as $l$, and $\mathrm{rr}(l(a)(U)) = \mathrm{rr}(l(a))$, $s(l(a)(U)) = s(l(a))$.

(b) $(l(a), U)$ is a state if $|U| < 1$ or if $\mathrm{dist}(U, l(a)) = 1$.

(c) $(l(a), U - a)$ is a state if $|U - a| < 1$.

(d) $B_{l(a)}(U) \subseteq B_l(U)$, and hence $\mathrm{pot}(l(a), U, \psi) \le \mathrm{pot}(l, U, \psi)$.

(e) $B_{l(a)}(U - a) = B_{l(a)}(U) - a$, $\mathrm{pot}(l(a), U - a, \psi(Y + a)) = \mathrm{pot}(l(a), U, \psi)$ and $\mathrm{rds}(l(a), \psi(Y + a)) = \mathrm{rds}(l(a), \psi)$.

Node: SG0V101505 · Lean: `Singularity.Monomialization.IsState.adjoin_algebraic`

Lean: the other parts are `Singularity.Monomialization.isFunctionFieldIn_adjoinOne`, `Singularity.Monomialization.trdeg_adjoinOne_of_isAlgebraic`, `Singularity.Monomialization.IsState.ratRank_adjoinOne_adjoinOne`, `Singularity.Monomialization.IsState.residueTrdeg_adjoinOne_adjoinOne`, `Singularity.Monomialization.IsState.adjoin_algebraic_sub`, `Singularity.Monomialization.disc_anti`, `Singularity.Monomialization.pot_map_inclusion_le`, `Singularity.Monomialization.disc_sub`, `Singularity.Monomialization.pot_comp_X_add_C` and `Singularity.Monomialization.rootDegreeSum_comp_X_add_C`.

*Proof.* (a) The field $l(a)$ is finitely generated over $k$ and contains $l$, so $|\cdot|$ is nontrivial on it, and $a$ is algebraic over $l$, so the transcendence degree does not change. A finite extension $F'/F$ of valued fields has $[|F'^\times| : |F^\times|]$ and $[\kappa_{F'} : \kappa_F]$ finite, by the fundamental inequality (Theorem 4.4.3). Applied to $l(a)/l$ and to $l(a)(U) = l(U)(a)$ over $l(U)$ it gives $\mathrm{rr}(l(a)) = \mathrm{rr}(l)$, $s(l(a)) = s(l)$, $\mathrm{rr}(l(a)(U)) = \mathrm{rr}(l(U))$ and $s(l(a)(U)) = s(l(U))$. Since $(l, U)$ is a state, the four numbers agree in pairs as claimed.

(b) The element $U$ is transcendental over $l(a)$ because $a$ is algebraic over $l$. By (a) only the condition on $|U|$ remains. If $|U| < 1$ it holds. If $\mathrm{dist}(U, l(a)) = 1$, then $1 \le |U| \le 1$, so $|U| = 1$ and $|U - c| \ge 1$ for all $c \in l(a)$.

(c) The element $U - a$ is transcendental over $l(a)$, and $l(a)(U - a) = l(a)(U)$, so (a) applies, and $|U - a| < 1$ is the remaining condition.

(d) The set $B_{l(a)}(U)$ is defined by the conditions $|U - z| < |U - c|$ for $c \in l(a)$, which include those for $c \in l$. So $B_{l(a)}(U) \subseteq B_l(U)$, and $\psi$ has at most as many zeros in the smaller set.

(e) For $z \in \Omega$ and $c \in l(a)$ we have $|(U - a) - (z - a)| = |U - z|$ and $|(U - a) - c| = |U - (c + a)|$, and $c + a$ runs over $l(a)$ when $c$ does. So $z - a \in B_{l(a)}(U - a)$ if and only if $z \in B_{l(a)}(U)$. The zeros of $\psi(Y + a)$ are the elements $\tau - a$ for the zeros $\tau$ of $\psi$, with the same multiplicities, which gives the equality of potentials. Finally $l(a)^h(\tau - a) = l(a)^h(\tau)$, so the root degree sums agree. $\square$

When $|U| = 1$ and $a$ is close to $U$, the pair $(l(a), U)$ is not a state, because $a$ itself is an element of $l(a)$ at distance less than $1$ from $U$. This is why the tame step of Section 15.5 passes to $(l(a), U - a)$ and why resolving charts are defined in Section 15.2 for pairs that need not be states.

### The square root example

The following example is used in every section of this chapter. It is the simplest state with positive potential, and it is tame.

**Example 15.1.6 (the square root example).** Let $p \neq 2$, let $k$ be algebraically closed, and let $\Omega$ contain the field of Puiseux series over $k$, with $|x| = e^{-1}$. Put $l = k(x)$, choose a power series $f \in xk[[x]]$ that is transcendental over $k(x)$, and put
$$U = x^{1/2}(1 + f), \qquad \psi = Y^2 - x.$$
We compute the distance, the disc and the measure.

*The distance.* An element $c \in l$ has an expansion in $k((x))$, with integer exponents, while every exponent in the expansion of $U$ lies in $\tfrac12 + \mathbb Z$. No cancellation is possible, so $|U - c| = \max(|U|, |c|) \ge |U| = |x|^{1/2}$, with equality for $c = 0$. Hence $\delta = |x|^{1/2}$, attained at $c = 0$, and $B_l(U) = D^-(U, |x|^{1/2})$ is an open disc by Lemma 15.1.3(d).

*The state.* If $U$ were algebraic over $l$, then so would be $f = U/x^{1/2} - 1$, which is not the case; so $U$ is transcendental over $l$. The field $l(U)$ lies in the completion of $k(x^{1/2})$, whose value group is $|x|^{\frac12\mathbb Z}$ and whose residue field is $k$. So $\mathrm{rr}(l(U)) = 1 = \mathrm{rr}(l)$ and $s(l(U)) = 0 = s(l)$, and $(l, U)$ is a state with $|U| = |x|^{1/2} < 1$.

*The potential.* The zeros of $\psi$ are $x^{1/2}$ and $-x^{1/2}$. We have $|U - x^{1/2}| = |x^{1/2}f| \le |x|^{3/2} < \delta$, so $x^{1/2} \in B_l(U)$. And $|U + x^{1/2}| = |x^{1/2}(2 + f)| = |x|^{1/2} = \delta$, because $|2| = 1$; so $-x^{1/2}$ lies on the boundary circle and not in the open disc. Hence $\mathrm{pot}(l, U, \psi) = 1$.

*The root degree sum.* The element $x^{1/2}$ has value $|x|^{1/2} \notin |(l^h)^\times| = |x|^{\mathbb Z}$ (henselization is immediate, Proposition 13.3.2 (H1)), so $[l^h(\pm x^{1/2}) : l^h] = 2$, and $\mathrm{rds}(l, \psi) = 2 + 2 = 4$. Hence $\mu(l, U, \psi) = (2, 4)$.

**Figure 15.1.2 (the square root example).** On a horizontal line draw $-x^{1/2}$ on the left and $x^{1/2}$ on the right, at distance $|2x^{1/2}| = |x|^{1/2}$ from each other. The variable $U$ sits very close to $x^{1/2}$, at distance at most $|x|^{3/2}$. The disc $B_l(U)$ is the open disc of radius $|x|^{1/2}$ around $U$; it contains $x^{1/2}$, its boundary circle passes through $-x^{1/2}$ and through the nearest point $0$ of $l$. The potential is $1$.

**Remark 15.1.7 (closed discs).** Over a base with discrete value group, such as $k(x)$ with the $x$-adic absolute value, the distance $\delta$ is attained whenever it is positive. Indeed, if it were not, there would be $c_1, c_2, \ldots \in l$ with $|U - c_n|$ strictly decreasing to $\delta$. For $m > n$ we have $|U - c_m| < |U - c_n|$, hence $|c_m - c_n| = |U - c_n|$, so the values $|U - c_n|$ would be infinitely many distinct elements of $|l^\times|$ in the interval $(\delta, 1]$, which a discrete group does not have. A closed disc therefore needs a base whose value group is not discrete; Exercise 15.7.16 gives one over $k(x, y)$ with a valuation of rational rank $2$. Section 16.1 gives a state whose disc is closed and has $p - 1$ of the $p$ zeros of an Artin-Schreier polynomial on its boundary sphere (Proposition 16.1.3); this is the independent defect of Kuhlmann [Kuh10b], and it is the reason why Definition 15.1.1 is not the open disc.

We now have the objects of the induction: the disc $B_l(U)$, which is open or closed of radius $\delta$ and does not change when $l$ is replaced by $l^h$, and the measure $\mu$, which takes values in a well ordered set and does not increase in its first entry when an algebraic element is adjoined.
