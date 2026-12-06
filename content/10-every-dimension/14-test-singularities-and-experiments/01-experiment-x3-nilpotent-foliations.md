---
title: "Experiment X3: nilpotent vector fields along valuations of dimension 4"
nodes: [SG000000BR, SG000000A7]
sources: [Pos23]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Experiment X3: nilpotent vector fields along valuations of dimension 4

This section records the data of experiment X3 of milestone G5 (item G5.2-3 of the plan, tamnd/singularity-lean#1294, merged in tamnd/singularity-lean#1303). The experiment tests the invariant $\iota = (e, \gamma)$ of a $p$-closed vector field along blowups that follow a valuation of dimension 4, in the case where the linear part is nilpotent. The definitions and the proofs are in Section 5.2. This section gives the counterexamples to Lemma G6'.b of the plan, the runs that support Propositions 5.2.25 and 5.2.27, and the way in which each number was computed. The scripts and their raw output are in tamnd/singularity-lean, folder `docs/experiments/x3-nilpotent-foliations/`.

### How the data were computed

The scripts are pure Python 3 with no package outside the standard library. Each script that prints is run as `python3 -I docs/experiments/x3-nilpotent-foliations/<script>.py` from the root of the repository, and its output is in the subfolder `results/`. The longest runs take about four minutes on one core of a laptop.

1. Polynomials over $\mathbb{F}_p$ are sparse dictionaries (`poly.py`). A vector field is the list of its four coefficients. The Jordan type of the linear part comes from the ranks of the powers of its matrix.
2. A valuation is an arc valuation $\nu(f) = \operatorname{ord}_t f(\varphi_1(t), \dots, \varphi_4(t))$, where the $\varphi_j$ are generalized power series with exponents in $\mathbb{Q} + \mathbb{Q}\sqrt 2$ and coefficients in $\mathbb{F}_p$ (`hahn.py`, `vals.py`). The comparison of exponents is exact. Each series is truncated, and the scripts track the precision: a run stops when a value is not decided by the known terms.
3. A blowup along $\nu$ (`blow.py`) takes a coordinate center $V(z_1, \dots, z_r)$. It chooses the chart $x$ of least value and the residues of the ratios $z_j/x$ from the arcs, applies the chart formula of Lemma 5.2.14, and divides by the largest power of $x$. It prints this power as the division exponent $a$.
4. The invariant $\gamma$ is computed exactly by `gamma.py`, by the affine linear system over $\mathbb{F}_p$ described after Lemma 5.2.10. An entry "$\ge N$" means that the system for $\gamma \ge N$ is solvable and that the script stopped at $N$.
5. The script `pclosed.py` checks that a field is $p$-closed, through the identities $D^p(z_j)b_l = D^p(z_l)b_j$.

Exactness. Every number below is an exact computation over $\mathbb{F}_p$ for the truncated arcs. By the precision remark of Example 5.2.30, every row holds for every arc that agrees with the given one up to the precision of the run, and among these arcs there are arcs that define valuations of $k(z_1, \dots, z_4)$ of rank one with residue field $k$. The intended parts of the cells of Definition 4.1.7 are not proved, except for `nuB2`, which lies in the complete part. The arcs are those of Example 5.2.30. The arc `arcZ` has $\Gamma = \mathbb{Z}$ and random coefficients.

### Counterexamples to Lemma G6'.b

**Counterexample 14.1.1 (one Jordan block).** Let $p \ge 5$, $D = J_4 = z_2\partial_1 + z_3\partial_2 + z_4\partial_3$, and let $\nu$ be any valuation with $\nu(z_1) < \nu(z_j)$ for $j = 2, 3, 4$. Then $\iota(R) = \iota(R') = (1, \infty)$ for the point blowup $R'$ along $\nu$, and
$$D_{R'} = xy_2\,\partial_x + (y_3 - y_2^2)\,\partial_{y_2} + (y_4 - y_2y_3)\,\partial_{y_3} - y_2y_4\,\partial_{y_4},$$
with Jordan type $(3, 1)$.

Status: proved, Example 5.2.19.

**Counterexample 14.1.2 (the order goes up).** Let $p \ge 3$, $D_2 = z_2\partial_1 + z_3^2\partial_2$, and $\nu(z_1) < \nu(z_j)$ for $j \ge 2$, with the residue of $z_3/z_1$ equal to $0$. Then $\iota$ goes from $(1, \infty)$ to $(2, \infty)$.

Status: proved, Example 5.2.20.

**Counterexample 14.1.3 (the cusp field).** Let $D = 2z_2\partial_1 + 3z_1^2\partial_2$ on a ring of dimension 4, along `nuA2`.

| $p$ | $R_0$ | $R_1$ | $R_2$ | $R_3$ | $R_4$ to $R_6$ |
|---|---|---|---|---|---|
| 5 | $(1, \ge 6)$, $(2, 1, 1)$, $a = 0$ | $(1, \ge 6)$, $(2, 1, 1)$, $a = 0$ | $(2, \ge 6)$, $a = 1$ | $(1, 0)$, multiplicative | $(1, 0)$ |
| 7 | $(1, 2)$, $(2, 1, 1)$, $a = 0$ | $(1, 3)$, $(2, 1, 1)$, $a = 0$ | $(2, \ge 6)$, $a = 1$ | $(1, 0)$, multiplicative | $(1, 0)$ |

Each entry gives $\iota$, the Jordan type when $e = 1$, and the division exponent of the next point blowup. For $p = 7$ the invariant goes up twice before the field becomes multiplicative.

Status: computed, by `exC.py` (row E8). The fields at $R_2$ and $R_3$ for $p = 7$ are written out in Example 5.2.21.

### Other centers

**Example 14.1.4 (other centers).** These rows test Theorem 5.2.22.

| row | field and valuation | center | result |
|---|---|---|---|
| E7 | $J_4$, $p = 5$, `nuA2` | the curve $V(z_1, z_2, z_3)$, not invariant | $a = -1$; $\iota$ goes from $(1, \ge 6)$ to $(1, 5)$ exactly, Jordan type $(2, 1, 1)$; the next point blowup gives $(1, \ge 6)$ |
| E6a | $D_6 = z_3(z_1\partial_1 + z_2\partial_2) + z_1\partial_4$, $p = 5$, $\nu(z_1) < \nu(z_2)$ | $V(z_1, z_2)$, in the singular locus, radial normal part | $\iota(R_0) = (1, 4)$, $a = 1$, smooth after the blowup |
| E6b | the same field, $\nu(z_2) < \nu(z_1)$ | $V(z_1, z_2)$ | $\iota(R_0) = (1, 4)$, $a = 1$, then $(1, \ge 6)$ with Jordan type $(2, 2)$ |

Status: computed, by `exC.py`. The transformed fields are proved by hand in Examples 5.2.23 and 5.2.24. The values of $\gamma$ are computed.

### Defect without a singularity, and a nilpotent field on a defect arc

**Example 14.1.5 (the defect examples).** Row E5a: the field $\partial_1$ along an arc with $z_1 = t$, $z_2 = t + \cdots$ transcendental, and $z_3, z_4$ of value 2, so $\Gamma = \mathbb{Z}$ and the step $\ker \partial_1 \subseteq M$ has defect. Here $\iota(R_0) = (0, 0)$: the field is smooth, and there is nothing to resolve. So the defect of the step and the singularity of the field are different things. Row E5b: $J_4$ for $p = 5$ along an arc with $\nu(z) = (1, 2, 2, 2)$; the step has defect, and the field becomes smooth at $R_2$. The table is in Example 5.2.31.

Status: computed, by `exC.py`. The defect in both rows is proved by hand (Example 5.2.31, and $z_2 \in \ker\partial_1$ with $\nu(z_2) = 1$ for E5a).

### Point blowup runs

**Example 14.1.6 (runs of point blowups, $p = 5$).** Here $\delta = \nu(D_R(\mathfrak{m})) - \nu(\mathfrak{m})$.

| field | valuation | what happens |
|---|---|---|
| $J_4$ | `nuA2` | Jordan types $(4)$, $(3, 1)$, then $(2, 1, 1)$ for $R_2$ to $R_8$, $(2, 2)$ at $R_9$, smooth at $R_{10}$. $\iota = (1, \infty)$ up to $R_9$. $\delta = 4/5$ at $R_0$ to $R_5$, then $3/5, 2/5, 1/5, 0$ at $R_6$ to $R_9$. All $a = 0$. |
| $D_2$ | `nuA2` | $\iota = (1, \ge 6)$, $(2, \ge 6)$, then $(1, 0)$ at $R_2$ after a dicritical step; smooth at $R_6$. |
| $J_4$ | `nuB` | $(4)$, $(3, 1)$, $(2, 1, 1)$; $e = 2$ at $R_3$; a dicritical point blowup gives $(1, 0)$ at $R_4$, with the eigenvalues $(1, -2, -1, 1)$; it stays multiplicative. |
| $J_4$ | `nuB2` | $(4)$, $(3, 1)$, then $(2, 1, 1)$ at all 20 computed rings, with $e = 1$ and $\delta = \sqrt 2 - 1$ constant. |
| $J_4$ | `nuP` | $(4)$, $(3, 1)$, then $(2, 1, 1)$ for 12 rings, $\iota = (1, \ge 4)$, all residues $0$. |
| $J_4$ | `nuC2` | $(4)$, $(3, 1)$, $(2, 1, 1)$, then $e = 2$ from $R_3$ on, with $\gamma$ equal to $4$ or $\ge 6$. Every point blowup from $R_3$ on is dicritical. After 30 steps $e$ is still 2, and $\delta$ went down from about $0.386$ to about $0.167$. |
| $D_2$ | `nuB2`, `nuC2` | multiplicative at $R_2$. |
| $J_4$ | `arcZ`, $\nu(z) = (1, 2, 3, 4)$ | smooth at $R_3$, after two steps with a nonzero residue. |

Status: computed, by `exA.py`, `exB.py`, `exD.py`, `exF.py` and `exG.py`. The rows for `nuB2` and `nuP` agree with Proposition 5.2.25, which proves that these sequences never end. The row for `nuC2` is open: we do not know if this sequence ends (Section 5.2, open case 5).

**Counterexample 14.1.7 (a quadratic sequence that never ends).** Let $p \ge 5$ and $D = J_4$. For every valuation with $\alpha = \nu(z_1)$ and $\beta = \nu(z_2)$ rationally independent, $\alpha < \beta < 2\alpha$, $\nu(z_3) = \alpha + \beta$ and $\nu(z_4) = 2\alpha + \beta$, every ring $R_n$ of the quadratic sequence along $\nu$ has $D_{R_n} = J_4$, $\iota(R_n) = (1, \infty)$, and the Jordan type $(2, 1, 1)$ for $n \ge 2$. Explicit valuations with these data are `nuB2` (complete part) and `nuP` (intended part $\mathrm{N}(2, 2)$, not proved). For $\alpha = 1$ and $\beta = \sqrt 2$ the step $\ker J_4 \subseteq M$ has defect when the residues $c_3$ of $z_3/(z_1z_2)$ and $c_4$ of $z_4/(z_1^2z_2)$ satisfy $c_3^2 \ne 2c_4$ and $\Gamma$ is $\mathbb{Z} + \mathbb{Z}\sqrt 2$ or $\mathbb{Z}[1/p] + \mathbb{Z}\sqrt 2$.

Status: proved, Proposition 5.2.25. The runs of Example 14.1.6 agree.

### The Jordan chain surface

**Example 14.1.8 (the rescue runs, $p = 5$).** In each run the field at $R_2$ is the field $F_2$ of Section 5.2, and the center at $R_2$ is the surface $V(c, d)$ of the Jordan chain $c \mapsto d$.

| valuation | result |
|---|---|
| `nuB2` | $\iota = (1, \ge 5)$ at $R_0$ to $R_2$; $(2, \ge 5)$ at $R_3$ after the surface blowup ($a = 0$); a dicritical point blowup in the chart $b$ gives $(1, 0)$ at $R_4$, with the eigenvalues $(3, -1, 1, 1)$; multiplicative up to $R_9$. |
| `nuP` | the same: $(2, \ge 4)$ at $R_3$, $(1, 0)$ at $R_4$ and $R_5$. Point blowups alone did not end in 12 steps. |
| `nuC2` | $(2, \ge 4)$ at $R_3$; the chart $c$ with residues $0$ and $a = 1$; multiplicative at $R_4$ with the eigenvalues $(0, 2, -1, 1)$; smooth at $R_5$. Point blowups alone did not end in 30 steps. |
| `nuA2` | $(2, \ge 4)$ at $R_3$ to $R_6$, three steps in the chart $a$ with $a = 1$; then a tie with the residue $2$, and $R_7$ is smooth. |

Status: computed, by `exE.py`, `exF.py` and `exH.py`. The first three rows agree with Proposition 5.2.27, part 3. The last row is a tie case that the hypothesis (H) of Proposition 5.2.27 does not cover; it agrees with Remark 5.2.28 for $n = 3$ and $p = 5$.

### Single computations

**Example 14.1.9 (the naive invariant).** For $p = 5$, $D = J_4$ and $u = 1 + z_1$:
$$c_{uD} = -z_3^2 + 2z_2z_4 + z_2^2z_3 - 2z_1z_3^2 - z_1z_2z_4 + z_2^4 + z_1z_2^2z_3 - z_1^2z_3^2 + 2z_1^2z_2z_4,$$
of order 2, while $c_D = 0$.

Status: computed, by `iota_dep.py`. The part of degree 2 is proved by hand in Example 5.2.8.

**Example 14.1.10 (the identities of Hochschild).** The identity $(gD)^p = g^pD^p + (gD)^{p-1}(g)\,D$ holds in the universal ring of differential polynomials for $p = 2, 3, 5, 7$, and the identity $(gD)^{p-1}(g) = -g\,D^{p-1}(g^{p-1})$ holds for $p = 2, 3, 5, 7, 11$.

Status: computed, by `hoch2.py` and `hoch.py`. The first identity is cited [Pos23, Section 2.3].

**Example 14.1.11 (the gap is not monotone).** For $p = 5$, 400 random fields with $e = 1$ and nilpotent linear part (a strictly triangular linear part plus random quadratic terms) along random arcs gave 433 point blowups from a nilpotent ring to a singular ring. In 2 of them $\delta$ went up, for example from $17/6 - \sqrt 2/3$ to $2\sqrt 2$.

Status: computed, by `deltatest.py`. The random fields were not checked to be $p$-closed. The two cases were not checked by hand.

### Status

- Counterexamples 14.1.1, 14.1.2 and 14.1.7 are proved in Section 5.2.
- Counterexample 14.1.3 and Examples 14.1.4 to 14.1.6 and 14.1.8 to 14.1.11 are computed, with the precision caveat above.
- The intended parts of the test valuations are not proved, except for `nuB2`.

### Notes and references

- [Pos23] B. Posva, Singularities of quotients by 1-foliations, arXiv:2311.16694. Used: Hochschild's formula.
- The scripts, the raw output and a README with the run times are in tamnd/singularity-lean, folder `docs/experiments/x3-nilpotent-foliations/`.
