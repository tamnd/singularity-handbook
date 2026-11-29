---
title: The rises of the residual slope along a branch
nodes: [SG0000009K, SG0000009M, SG0000009R, SG0000009T]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The rises of the residual slope along a branch

This section reports the thirty-fourth research result. It is from the track M2 (tamnd/singularity#287), and it continues the second part of Section 3.30 on the task T3 of the review of the road (tamnd/singularity#334). The question is Remark 3.30.21: is the number of rises of the residual slope $\omega$ at a solvable vertex for the weight $(1,1,1)$ along a branch of Rule 61.9' bounded? This section does not answer the question. It completes the trees of Theorems 4.4.7 and 4.4.8 of Volume 7 for $p = 3$ and $p = 5$, and it completes most of the trees of the 1200 germs of Proposition 3.30.20. In all these trees each branch has at most one rise. It corrects a count of Proposition 3.30.20. It proves two identities that control a rise at a point blowup, and it uses them to explain why a second rise does not occur on the branch that brings back the configuration of Theorem 4.4.8. It also gives germs, built by hand, that come close to a second rise. The open question is stated as Conjecture 3.34.12. Section 3.44 shows that this conjecture is false.

The results come from research note 102. Before this section was written, the proofs of note 102 were checked again from first principles in research note 103a, Part 2. The check found the lemmas correct and two errors in the statement of Proposition 102.4, and this section states the repaired form (see the Status).

We keep the notation of Volume 7, Sections 4.4 and 4.5, and of the second part of Section 3.30. So $p$ is an odd prime, a germ is $f = z^{2p} + a_1 z^{2p-1} + \dots + a_{2p}$ with $a_i \in \mathbb{F}_p[[x_0, x_1, x_2]]$ and a boundary $E \subseteq \{0, 1, 2\}$, with $z$ simultaneously prepared, and $\delta$, $\mu_k$ and $\omega = \delta - \sum_{k \in E} \mu_k$ are the slopes and the residual slope. Rule 61.9' is Definition 4.4.5 of Volume 7, and a rise and a $(1,1,1)$ rise are as in Definition 3.30.16. For a monomial $x^\alpha$ of $a_i$ the point of the polyhedron is $u = \alpha / i$. A *branch* is a sequence of the rule from the first point, for any tie-break, any chart and any $\mathbb{F}_p$-rational point of multiplicity $2p$ over the center.

### Motivation

Section 3.30 left three gaps in the data. First, the tree of Theorem 4.4.8 for $p = 5$ had 9 branches at the depth limit 25, so it was not known to be finite. Second, Proposition 3.30.20(3) said that 524 of the 1200 trees were not complete. Third, Lemma 3.30.18 explained why a rise does not repeat at once, but it did not exclude that a later step restores the congruence. A bound on the rises needs to know what happens on the long branches, so each of these gaps matters. This section closes the first gap, corrects the second, and shows that the congruence does come back, but the rise does not.

### The search

Research note 102 wrote a new search. It builds the same children as the search of note 98: for each center of each tie-break, each chart, each $\mathbb{F}_p$-rational point and each shift that keeps the multiplicity $2p$, it prepares the new germ again. Four facts reduce the work.

**Lemma 3.34.1 (scaling and the leaves).** Let $c = (c_0, c_1, c_2, c_z) \in (\mathbb{F}_p^*)^4$ act on the germs by $x_k \mapsto c_k x_k$ and $z \mapsto c_z z$.

1. The action maps the support of each $a_i$ to itself, so it keeps $\delta$, each $\mu_k$, $\omega$ and the centers of the rule. It maps the point $x_k' = \lambda_k$ of the chart of $x_j$ to the point $x_k' = c_k \lambda_k / c_j$, and it commutes with the preparation. So the trees of two germs in one orbit are isomorphic, with the same rises.
2. A point with $\omega = 0$ has no rise below it.

Lean: none yet

*Proof.* (1) A diagonal change of coordinates multiplies each monomial by a nonzero constant, so it keeps the supports. The invariants and the centers of the rule depend only on the supports and on the solvability of the vertices, and a vertex is solvable if and only if its image is solvable, since the action is an automorphism. In the chart of $x_j$ we have $x_k' = x_k / x_j$, which goes to $(c_k / c_j) x_k'$. (2) By Volume 7, Theorem 4.4.13, $\omega$ stays 0 along each sequence of the rule from a point with $\omega = 0$. $\square$

So the search stores one germ for each orbit, and it makes the points with $\omega = 0$ leaves. It reaches some nodes on several paths, and it expands such a node again only if the new path has more rises than the best earlier path. This does not change the largest number of rises on a branch, because the subtree below a node does not depend on the path. It takes the nodes from a heap in the order of (the number of rises on the path, $\omega$, $\delta$), each decreasing, so that the branches most likely to rise again come first. At the end it looks for cycles in the stored graph, and if there is none it computes the longest path.

A run is *complete* if it does not stop at the limit of nodes, at the time limit or at the size limit of the germ code. A complete run gives the exact largest number of rises on a branch over all tie-breaks and all rational points. It uses the convention for the free coordinates of the code of research note 61, so it does not cover each choice of free coordinates of the strong form of Conjecture 4.4.6.

### The complete trees

**Proposition 3.34.2 (the trees of Theorems 4.4.7 and 4.4.8).** The following are exact computations over $\mathbb{F}_p$ [C]. All four runs are complete, and the graphs have no cycle.

| start | $p$ | nodes | longest path | rise at the root | most rises on one branch |
|---|---|---|---|---|---|
| Volume 7, Theorem 4.4.8 | 3 | 318 | 17 | $1 \to \frac43$ | 1 |
| Volume 7, Theorem 4.4.8 | 5 | 484 | 37 | $1 \to \frac65$ | 1 |
| Volume 7, Theorem 4.4.7 | 3 | 157 | 11 | $\frac34 \to \frac56$ | 1 |
| Volume 7, Theorem 4.4.7 | 5 | 98 | 12 | $\frac23 \to \frac7{10}$ | 1 |

So each of the four trees is finite, and each branch has at most one rise.

Lean: none yet

*Proof.* Exact computations of research note 102 with the search above and the germ code of research note 86. $\square$

The nodes are counted up to scaling, so the numbers are not comparable with the node counts of Proposition 3.30.19. The longest branch of the tree of Theorem 4.4.8 for $p = 5$ has 37 steps. So the depth limit 25 of Section 3.30 cut it, and the complete tree still has at most one rise on each branch.

**Proposition 3.34.3 (the 1200 germs of Proposition 3.30.20(3)).** Let $p = 3$. Take the 1200 germs of Proposition 3.30.20(3), made again with the same generator and the seeds 981 and 982. Search each germ with a limit of 60000 nodes, a size limit of 20000 and a time limit of 600 seconds for the first 658 germs and 150 seconds for the others. Then [C]:

1. 1192 germs have no rise, 8 germs have a branch with one rise, and no germ has a branch with two rises.
2. 1090 runs are complete and 110 are not. The 110 runs found no rise in the part that they searched.
3. The 8 germs with a rise are the 7 germs of Proposition 3.30.20(3) and one new germ. Each rise is a $(1,1,1)$ rise. The rises are in the table below.

| depth | $\delta \to \delta'$ | $\omega \to \omega'$ | $E \to E'$ |
|---|---|---|---|
| 0 | $2 \to \frac73$ | $\frac23 \to \frac56$ | $\{0,1,2\} \to \{0,1\}$ |
| 1 | $2 \to \frac73$ | $\frac12 \to \frac56$ | $\{0,1,2\} \to \{0,1\}$ |
| 2 | $2 \to \frac73$ | $\frac13 \to \frac12$ | $\{0,1,2\} \to \{0,2\}$ |
| 6 | $2 \to \frac73$ | $\frac5{12} \to \frac23$ | $\{0,1,2\} \to \{0,2\}$ |
| 8 | $2 \to \frac73$ | $\frac12 \to \frac23$ | $\{0,1,2\} \to \{0,1\}$ |
| 9 | $2 \to \frac76$ | $\frac2{15} \to \frac16$ | $\{0,1,2\} \to \{0\}$ |
| 10 | $2 \to \frac{13}6$ | $\frac5{12} \to \frac12$ | $\{0,1,2\} \to \{0,2\}$ |
| 10 | $3 \to \frac{13}3$ | $\frac{13}6 \to \frac73$ | $\{1,2\} \to \{1\}$ |
| 13 | $2 \to \frac{13}6$ | $\frac13 \to \frac{11}{30}$ | $\{0,1,2\} \to \{0,2\}$ |
| 21 | $2 \to \frac73$ | $\frac5{12} \to \frac7{12}$ | $\{0,1,2\} \to \{0,1\}$ |

Lean: none yet

*Proof.* Exact computations of research note 102. In the first pass 111 runs did not finish: 65 at the size limit and 46 at the time limit. One of them, the germ with seed 981 and index 520, was run again with a limit of 100000 nodes and 2400 seconds. That run is complete, with 1185 nodes, a longest path of 25 steps and at most one rise on a branch, and it gives the rows at depths 9 and 13. The complete runs have at most 4439 nodes and a longest path of at most 62 steps. $\square$

The rise at depth 21 is new. It is in a complete run with 3104 nodes and a longest path of 33 steps, so a rise can occur far from the root. The rows agree with the table of Proposition 3.30.20, except for this new row. The table above has no column with the number of rises, because the search counts each orbit of the scaling once, and the count of Section 3.30 counted both points $\lambda$.

**Remark 3.34.4 (the figure 524).** Proposition 3.30.20(3) said that for 524 of the 1200 germs the tree reached the limit of nodes or the depth limit. This is a misreading of the output of the search of note 98. That program adds 1 to a counter each time that it cuts a recursive call at the limit of nodes or at the time limit. For the seeds 981 and 982 the counter has the values 205 and 319, and $205 + 319 = 524$. So 524 is a number of cut calls and not a number of germs. The output does not record which germs were cut, so note 98 does not tell how many of the 1200 trees were incomplete. Proposition 3.34.3(2) replaces the count, and Proposition 3.30.20 is corrected.

### Two identities at a point blowup

Take a step from a point $\xi$ by the blowup of the closed point, in the chart of $x_j$, at the point $\xi'$ with $x_k' = \lambda_k \ne 0$ for $k \in K$ and $x_l' = 0$ for the other indices $l \ne j$. Here $K \subseteq \{0, 1, 2\} \setminus \{j\}$, and $E' = \{j\} \cup (E \setminus K)$. We write $y_j = x_j$, $y_m = x_m / x_j - \lambda_m$ for $m \ne j$ (with $\lambda_m = 0$ for $m \notin K$), and $b_i = x_j^{-i} a_i$ for the image of $a_i$.

**Lemma 3.34.5 (the residual slope after a point blowup).** Suppose that at $\xi'$, after the preparation, $\mu_j' = \delta - 1$ and $\mu_l' = \mu_l$ for $l \in E' \setminus \{j\}$. Then
$$\omega' = (\delta' - \delta) + 1 - \sum_{l \in E' \setminus \{j\}} \mu_l.$$
So the step is a rise if and only if $\delta' - \delta > \omega - 1 + \sum_{l \in E' \setminus \{j\}} \mu_l$.

Lean: none yet

*Proof.* The set $E' \setminus \{j\}$ is $E \setminus K$, so each $\mu_l$ in the sum is an invariant of $\xi$. By definition $\omega' = \delta' - \mu_j' - \sum_{l \in E' \setminus \{j\}} \mu_l'$, and the hypothesis gives the formula. The second claim is the inequality $\omega' > \omega$, written with the formula. $\square$

The hypothesis is natural. A monomial $x^\alpha$ of $a_i$ goes to $y_j^{|\alpha| - i} \prod_{l \notin K \cup \{j\}} y_l^{\alpha_l}$ times the unit $\prod_{k \in K} (\lambda_k + y_k)^{\alpha_k}$. So, before the preparation and if no terms cancel, the least value of the $y_j$-exponent divided by $i$ is $\delta - 1$, and the exponents of $y_l$ for $l \notin K \cup \{j\}$ do not change. The hypothesis holds at every rise of Propositions 3.34.2 and 3.34.3 [C]. For Theorem 4.4.8 it gives $\omega' = (\frac{2p+1}p - 2) + 1 = \frac{p+1}p$, and for Theorem 4.4.7 it gives $\omega' = \frac1p + 1 - \mu_1$ with $\mu_1 = \frac12$, that is $\frac56$ and $\frac7{10}$ for $p = 3, 5$.

**Lemma 3.34.6 (shadows).** In the same step,
$$b_i|_{y_K = 0} = y_j^{-i}\, a_i\big|_{x_j = y_j,\ x_k = \lambda_k y_j\ (k \in K),\ x_l = y_j y_l\ (l \notin K \cup \{j\})}.$$
This is zero if and only if $a_i$ lies in the ideal $I = (x_k - \lambda_k x_j : k \in K)$. The monomials of $b_i$ with $y_K$-exponent $0$ are exactly the monomials of $b_i|_{y_K = 0}$. For one monomial $x^\alpha$ the restriction is $\big(\prod_{k \in K} \lambda_k^{\alpha_k}\big)\, y_j^{|\alpha| - i} \prod_{l \notin K \cup \{j\}} y_l^{\alpha_l} \ne 0$. We call it the *shadow* of $x^\alpha$.

Lean: none yet

*Proof.* The first formula is the substitution $x_j = y_j$, $x_m = y_j (y_m + \lambda_m)$ at $y_K = 0$. The substitution kills $I$. The quotient $\mathbb{F}_p[[x]] / I$ is $\mathbb{F}_p[[x_j, x_l : l \notin K \cup \{j\}]]$, and the induced map sends $x_j^a \prod_l x_l^{b_l}$ to $y_j^{a + \sum_l b_l} \prod_l y_l^{b_l}$. Distinct monomials go to distinct monomials, and each monomial of the target has at most one preimage. So the induced map is injective on power series, and the kernel of the substitution is $I$. The claim on the monomials is clear, since $b_i - b_i|_{y_K = 0}$ is divisible by some $y_k$, $k \in K$. $\square$

The shadow of $x^\alpha$ depends only on $|\alpha|$ and on the exponents $\alpha_l$ with $l \notin K \cup \{j\}$. So two monomials of $a_i$ can have the same shadow, and their shadows can cancel. After a rise, the part of the polyhedron of $b_i$ that does not come from $I$ is a cylinder in the directions $y_K$ over the shadow.

**Lemma 3.34.7 (the slope at a chart origin).** After the blowup of the closed point, at the origin of the chart of $x_l$ and before the preparation, $\mu_l' = \delta - 1$.

Lean: none yet

*Proof.* The map $x^\alpha \mapsto x_l^{|\alpha|} \prod_{m \ne l} x_m'^{\alpha_m}$ is injective on monomials, so no terms cancel. The exponent of $x_l$ in $x_l^{-i} x^\alpha$ is $|\alpha| - i$, and the least value of $(|\alpha| - i)/i$ is $\delta - 1$. $\square$

### The branch after the rise of Theorem 4.4.8

Let $p = 3$, so the germ of Volume 7, Theorem 4.4.8, is
$$(z^3 + x_0 x_1^3 x_2^2)^2 + x_0^6 x_1 x_2^2 z^4 + x_0^2 x_1^4 x_2^{14}, \qquad E = \{0, 2\}.$$
Let $N$ be the point after the rise, at $x_2' = \lambda \ne 0$ of the chart of $x_0$, after the preparation. Then $\delta = \frac73$, $\mu = (1, \frac12, 0)$, $E = \{0\}$ and $\omega = \frac43$. We use the coordinates $(y_0, y_1, y_2) = (x_0, x_1', x_2' - \lambda)$ at $N$, and we write $(a, b, c)$ for the monomial $y_0^a y_1^b y_2^c$ of $b_i$. The tree of $N$ has the branch
$$N \xrightarrow{\ \text{divisorial, } x_0\ } N_0 \xrightarrow{\ \text{origin of the chart of } x_0\ } N_1 \xrightarrow{\ \text{origin of the chart of } x_2\ } N_2,$$
with $(\delta, \omega) = (\frac43, \frac43)$, $(\frac32, \frac76)$ and $(2, \frac76)$. At $N_2$, $E = \{0, 2\}$, $\mu = (\frac13, \frac12, \frac12)$, and the leading part of $a_3$ is $2 x_0 x_1^3 x_2^2$ [C]. This is the leading part of $a_p$ in Theorem 4.4.8. So the congruence of Lemma 3.30.18 holds again at $N_2$, for the chart of $x_0$ at $x_2' = \lambda$, and the remark after Lemma 3.30.18 is not the reason why the rise does not repeat.

Suppose that no new preparation happens at $N_0$, $N_1$ and $N_2$, which is the case on this branch [C]. Then a monomial $(a, b, c)$ of $b_i$ at $N$ goes to the exponents $(a - i, b, c)$ at $N_0$, to $(a + b + c - 2i, b, c)$ at $N_1$, and to $(a + b + c - 2i,\ b,\ a + 2b + 2c - 3i)$ at $N_2$. Its shadow at the point $x_2' = \lambda$ of the chart of $x_0$ over $N_2$ has the $x_0$-exponent $2a + 4b + 3c - 6i$ and the $x_1$-exponent $b$. So its slopes are
$$s_1 = \frac{a + 2b + 2c - 2i}{i} \ \text{at } N_1, \qquad s_3 = \frac{2a + 5b + 3c - 6i}{i} \ \text{at the point over } N_2.$$
The leading monomial $(3, 3, 1)$ of $H$ in $b_3$, with $H$ as in Proposition 3.30.17(2), gives $s_1 = \frac53$ and goes to $(1, 3, 2)$ at $N_2$. By Lemma 3.34.7, $\mu_2(N_2) = \delta(N_1) - 1$.

In Theorem 4.4.8, $\delta(N_1) = \frac32$. The value comes from the term $\gamma^4 a_2'$ that the translation $z' = Z + \gamma$ adds to $b_6$, with shadow $(11, 5, 0)$. So $\mu_2(N_2) = \frac12$ and $\omega(N_2) = \frac76$, and by Lemma 3.34.5 a rise at the point over $N_2$ needs $\delta' > \frac{13}6$. Three terms block it: $\gamma^4 a_2'$ with $s_3 = \frac{11}6$, the term $\gamma^3 a_2'$ of $b_5$ with shadow $(10, 4, 0)$ and $s_3 = 2$, and the image of $G$ with $s_3 = 2$. All three are shadows.

The next proposition says what a second rise at this place needs. Let (N) be the hypothesis: no new preparation happens at $N_0$, $N_1$ and $N_2$, and the images at the point over $N_2$ of the monomials of $b_i$ at $N$ outside the $F$-part are not cancelled, by one another or by the preparation at that point. Here the *$F$-part* is the part of the leading data that the new preparation at the point over $N_2$ removes, as $H$ was removed at $N$.

**Proposition 3.34.8 (the two obstructions).** Keep the branch above, and suppose that $\delta(N_2) = 2$, $\mu_0(N_2) = \frac13$, $\mu_1(N_2) = \frac12$, and that the leading part of $a_3$ at $N_2$ is $2 x_0 x_1^3 x_2^2$.

1. Assume (N). A rise at the point $x_2' = \lambda$ of the chart of $x_0$ over $N_2$ needs $s_3(T) > \frac83 - \mu_2(N_2)$ for each monomial $T$ at $N$ outside the $F$-part, where $\mu_2(N_2) = \delta(N_1) - 1$. Since $s_1(T) \ge \delta(N_1)$, this gives $s_1(T) + s_3(T) > \frac{11}3$ for each such $T$.
2. Suppose that $\delta(N_1) = \frac53$. This is the largest possible value, since $H$ has $s_1 = \frac53$. Then $N_2$ has the invariants of the germ of Theorem 4.4.8: $\delta = 2$, $\mu = (\frac13, \frac12, \frac23)$, $E = \{0, 2\}$ and $\omega = 1$. The curve $V(z, x_0, x_1)$ is a permissible $\omega$-constant center at $N_2$, and so the rule does not take the point, unless some point $u$ of the polyhedron at $N_2$ has $u_0 + u_1 < \frac43$. Such a point comes from a monomial $(a, b, c)$ at $N$ whose shadow $(a, b, 0)$ is not in the support of $b_i$. Also, the part $Q_{a,b}(y_2)$ of $b_i$ with the exponents $a$ of $y_0$ and $b$ of $y_1$ then has order $m > \frac i3$ in $y_2$. If this part of $b_i$ is the image of a part of $a_i$, with no term from the translation, then that part is $x_1^b P(x_0, x_2)$ with $P$ homogeneous and $(x_2 - \lambda x_0)^m \mid P$.
3. Suppose that $\delta(N_1) < \frac53$. Take the germ $Q = (z^3 + x_0 x_1^3 x_2^2)^2 + x_0^7 x_1 x_2^2 z^4 + x_0^2 x_1^4 x_2^{15}$, $E = \{0, 2\}$, plus one more monomial with exponents less than 30 in some $a_i$, together with the terms that the translation makes from it. Then no shadow satisfies the condition of (1) [C].

Lean: none yet

*Proof.* (1) By the exponents above, $\mu_2(N_2)$ is the least value of $(a + 2b + 2c - 3i)/i = s_1 - 1$, that is $\delta(N_1) - 1$. So $\omega(N_2) = 2 - \frac13 - \mu_2(N_2)$. For the point over $N_2$ we have $j = 0$, $K = \{2\}$ and $E' = \{0\}$, so by Lemma 3.34.5 a rise needs $\delta' > 1 + \omega(N_2) = \frac83 - \mu_2(N_2)$. Under (N), each monomial outside the $F$-part leaves its shadow at the point over $N_2$, so $\delta' \le s_3(T)$ for each such $T$. This gives the first claim. Then $s_3(T) > \frac83 - \delta(N_1) + 1 = \frac{11}3 - \delta(N_1) \ge \frac{11}3 - s_1(T)$.

(2) Now $\mu_2(N_2) = \frac23$ and $\omega(N_2) = 2 - \frac13 - \frac23 = 1$. By Definition 4.4.5 of Volume 7, the curve $V(z, x_0, x_1)$ is permissible and $\omega$-constant when $\delta_S \ge 1$ and $\delta_S - \mu_0 = \omega$, where $\delta_S$ is the least value of $u_0 + u_1$. This means $\delta_S = \delta - \mu_2 = \frac43$. The point $(\frac13, 1, \frac23)$ of $x_0 x_1^3 x_2^2$ has $u_0 + u_1 = \frac43$, so $\delta_S \le \frac43$, and $\delta_S = \frac43$ unless some point has $u_0 + u_1 < \frac43$. If $\delta_S = \frac43$, the curve is a permissible $\omega$-constant center. Since $\mu_k < 1$ for each $k$ and $\omega > 0$, the rule makes a main step, and it takes an $\omega$-constant center of largest dimension, which is not the point. A monomial $(a, b, c)$ at $N$ gives at $N_2$ the value $u_0 + u_1 = (a + 2b + c - 2i)/i$. If $(a, b, 0)$ is in the support at $N$, its value is $(a + 2b - 2i)/i = s_1(a, b, 0) \ge \delta(N_1) = \frac53$, and the value of $(a, b, c)$ is larger. So a point with $u_0 + u_1 < \frac43$ comes from a monomial whose shadow is not in the support. Among the monomials of $Q_{a,b}$ with $u_0 + u_1 < \frac43$, the monomial of least $y_2$-exponent has the value at most that of the others, and it is the monomial of order $m$ of $Q_{a,b}$. For it, $s_1 - (u_0 + u_1) = m / i$, with $s_1 \ge \frac53$ and $u_0 + u_1 < \frac43$. So $m > \frac i3$. For the last claim, the monomials of $a_i$ with degree $a + i$ and $x_1$-exponent $b$ form $x_1^b P(x_0, x_2)$, and their images form $y_0^a y_1^b P(1, \lambda + y_2)$, up to the factor $\lambda^{\cdot}$ of the shadow. The order of $P(1, \lambda + y_2)$ in $y_2$ is the multiplicity of $x_2 - \lambda x_0$ in $P$.

(3) An exact computation of research note 102 over the given finite set of monomials. $\square$

At the first point of Theorem 4.4.8 the curve is not taken, because $G = x_0^2 x_1^4 x_2^{14}$ has $u_0 + u_1 = 1 < \frac43$. After the rise each term of this kind becomes a shadow, and this is the mechanism that blocks the repetition. So the steps at chart origins can restore the congruence of Lemma 3.30.18. The translation $\gamma$ does not restore the rise, because it makes the blocking terms. By Proposition 3.34.8(2), a germ that passes the second obstruction needs coefficients with a high power of $x_2 - \lambda x_0$ in some part, that is, a change of the free coordinate $x_2'$ at the point after the rise.

### Germs built by hand

Let $p = 3$, $E = \{0, 2\}$, and let $Q$ be the germ of Proposition 3.34.8(3). Its exponents are raised from those of Theorem 4.4.8 so that $\gamma^3 a_2'$, $\gamma^4 a_2'$ and the image of $G$ have $s_3 > 2$. At the first point, $Q$ has $\delta = 2$, $\mu = (\frac13, \frac12, \frac23)$ and $\omega = 1$, and it rises as in Theorem 4.4.8. On the branch of Proposition 3.34.8, $\delta(N_1) = \frac53$, so $N_2$ has the invariants of Theorem 4.4.8, and the rule takes the curve $V(z, x_0, x_1)$. The tree of $Q$ has at most one rise on each branch, and so has the tree of $Q$ with $x_0^8 x_1 x_2^2$ in place of $x_0^7 x_1 x_2^2$ [C].

**Example 3.34.9 (a near miss).** Let $f = Q + x_0^2 x_1^7 x_2^4$, with the new monomial in $a_6$. At $N$ it has the shadow $(7, 7, 0)$, with $s_1 = \frac32$, so $\delta(N_1) = \frac32$, and it does not block the point over $N_2$. At $N_2$, $\omega = \frac76$. At the point $x_2' = \lambda$ of the chart of $x_0$ over $N_2$ the vertex for $(1,1,1)$ is solvable, so the congruence and the solvability both come back. But the new preparation gives $\delta' = \frac{13}6$, which is the bound of Lemma 3.34.5. So $\omega' = \frac76 = \omega$, and the step is not a rise [C]. The monomials at $\delta'$ are $(6, 7, 0)$, the image of the new monomial ($s_3 = \frac{13}6$), and $(8, 5, 0)$, the image of $\gamma^4 a_2'$: here $a_2'$ has the shadow $(8, 1)$ and $\gamma^4 a_2'$ the shadow $(12, 5)$ in $b_6$. This is the closest miss that note 102 found.

**Example 3.34.10 (rises on four branches).** Let $f = Q + x_0^3 x_1^7 x_2^3$, with the new monomial in $a_6$. Its point is $(\frac12, \frac76, \frac12)$, so at the first point $\mu_2 = \frac12$ and $\omega = \frac76$, and the first point rises to $\omega' = \frac43$, with $\delta' = \frac73$ by Lemma 3.34.5. So a germ with the invariants of $N_2$ in Theorem 4.4.8 can rise. The tree of $f$ is complete, with 1866 nodes, a longest path of 35 steps and no cycle. It has a chain of $\omega$-constant steps of period 5 that comes back to the configuration of the rise, and it has rises from $\frac76$ to $\frac43$ at depths 0, 5, 10 and 15. Each of the four rises is on a different branch, and no branch has two rises [C]. The same holds for $Q + x_0^2 x_1^8 x_2^3$ and for $Q + x_0^3 x_1^8 x_2^3$.

Lean: none yet

So a rise can repeat in a tree as often as the chain of period 5 comes back, but in this example the four rises are on different branches. A branch after a rise does climb back: three steps after the rise it reaches a point with the same $\delta$, $\mu$, $\omega$ and $E$ as the point of the rise, and then it follows the start of the chain of period 5 (Example 3.42.9). No step on such a branch rises again [C]. This is the reason why the question is about branches and not about trees.

**Proposition 3.34.11 (two grids).** Let $p = 3$. The following are exact computations with all tie-breaks [C].

1. Of 154 germs $Q$ plus one more monomial, and 60 germs $Q$ plus one more term $x^b (x_2 - x_0)^m$ with $m = 1, 2, 3$ in $a_6$, no germ has a branch with two rises.
2. The runs that stopped at the size limit were run again with a size limit of 200000 and 600 seconds. Of these 40 runs, 37 are complete: 32 with at most one rise on a branch and 5 with no rise. The other 3, for the extra monomial in $a_5$ with exponents $(2, 2, 6)$, $(3, 2, 6)$ and $(3, 4, 4)$, stopped again at the size limit with no rise in the part that they searched.

Lean: none yet

*Proof.* Exact computations of research note 102. $\square$

The grid of (1) with the factor $(x_2 - x_0)^m$ tests the condition of Proposition 3.34.8(2) for small $m$. It found no second rise.

### The open question

All the data in Sections 3.30 and 3.34 have at most one rise on each branch. This suggests a much stronger statement than Remark 3.30.21.

**Conjecture 3.34.12 (one rise on a branch).** Let $\xi_0$ be a point of multiplicity $2p$ of a germ $(f, E)$ as above. Along each sequence of Rule 61.9' from $\xi_0$, for each tie-break and each choice of points, there is at most one $(1,1,1)$ rise. [Q]

Lean: none yet

The conjecture is false. Theorem 3.44.6 gives a germ for $p = 3$ over $\mathbb F_3$ with $E = \{0, 2\}$, and a branch of the rule through $\mathbb F_3$-rational points with two $(1,1,1)$ rises. The proof is by hand. The statement is kept here, because Sections 3.38 to 3.42 cite it. The evidence for it was Propositions 3.30.19, 3.34.2, 3.34.3 and 3.34.11 and Examples 3.34.9 and 3.34.10, all for $p = 3$ or $p = 5$, all for rational points and the convention for free coordinates of the code. These searches did not contain the counterexample. Its germ is the germ $Q_1$ of Example 3.34.10 with one monomial removed and one rigid monomial of $a_5$ added, and among the 78175 branches of random changes of $Q_1$ in Proposition 3.44.14 (3), only 2 have a second rise. The necessary conditions for a rise of Sections 3.38, 3.40 and 3.42 stay correct, and the counterexample satisfies them (Remark 3.44.13). The weaker question of Remark 3.30.21, a bound on the number of rises on a branch, stays open (Remark 3.44.15). A proof of Conjecture 4.4.6 of Volume 7 along these lines needs such a bound, and the runs between the rises must also be finite, which is open at the steps with cancellation (item 3 of the open list of Volume 7, Section 4.5).

**Remark 3.34.13 (a route to a bound).** Lemma 3.34.5 writes a rise as a jump of $\delta$. In all the rises found by the searches of this section, $\delta$ is an integer (2 or 3) before the step, $E$ loses at least one component ($K \cap E \ne \emptyset$), and $\delta' - \delta$ is one of $\frac13$, $\frac16$, $\frac43$ and $-\frac56$ [C]. Section 3.38 proves that a rise needs $K \cap E \ne \emptyset$ (Theorem 3.38.4 and Corollary 3.38.5), for rational points, and Remark 3.38.10 extends this to all closed points by a sketch. More precisely, a step raises $\omega$ by at most $\sum_{k \in K \cap E} \mu_k$, and this bound is reached (Example 3.38.8). So a bound on the number of rises needs a quantity that pays for the growth of $E$ at the blowups of chart origins (Remark 3.38.12). Lemma 3.34.6 suggests one: after a rise in the chart of $x_j$ at $x_k' = \lambda$, the polyhedron is a cylinder in the direction of $y_k$, apart from the ideal of the plane. By Proposition 3.34.8, a second rise on the same branch needs points with no shadow, or monomials that the translation does not reach. Note 102 did not turn this into an invariant. Section 3.44 shows that it does not give one in this form. In the germ of Theorem 3.44.6 the rise uses up the shadow on its own plane, but after the climb back the same part of the germ comes back on a new plane, which is a cusp in the coordinates of the first rise (Proposition 3.44.10). And a cancellation with a rigid monomial removes the monomial that blocks the second rise in Example 3.34.10 (Proposition 3.44.11 and Remark 3.44.12). Section 3.40 proves that $\delta$ is an integer before every rise at a rational point (Theorem 3.40.6), and Example 3.40.10 shows that $\delta'$ can be an integer after a rise, with $\delta' - \delta = 0$. So the integrality of $\delta$ is not a quantity that each rise uses up (Remark 3.40.11). The slope data $(\delta, \mu, \omega, E)$ cannot be the quantity either, since a branch after a rise can climb back to the slope data of the point of the rise (Remark 3.42.10). Since a branch can have two rises (Theorem 3.44.6), such a quantity must bound the number of rises without bounding it by $1$.

### What is open

1. The question of Remark 3.30.21: a bound on the number of $(1,1,1)$ rises along a branch by a function of $\delta(\xi_0)$ and $|E(\xi_0)|$, or a germ with an unbounded number. Conjecture 3.34.12 proposed the bound $1$, and it is false (Theorem 3.44.6). In the known complete trees a branch has at most two rises (Remark 3.44.15).
2. Whether a rise needs $K \cap E \ne \emptyset$ (Remark 3.34.13). This is settled: Theorem 3.38.4 proves it for rational points, with the bound $\sum_{k \in K \cap E} \mu_k$ on the size of a rise, and Remark 3.38.10 gives a sketch for all closed points.
3. A quantity for the rises that Lemma 3.34.6 controls and that is defined for every bottom face. By Proposition 3.30.17, $h$ is not one.
4. The 110 incomplete runs of Proposition 3.34.3 and the 3 incomplete runs of Proposition 3.34.11.
5. Germs with parts divisible by $(x_2 - \lambda x_0)^m$, $m > \frac i3$, beyond the small grid of Proposition 3.34.11, and branches other than the one of Proposition 3.34.8, as candidates for an inverse construction.
6. The same searches over points that are not rational over $\mathbb{F}_p$, for other choices of the free coordinates, and for $p \ge 7$.

### Exercises

1. Check Lemma 3.34.5 on the rise of Theorem 4.4.7 of Volume 7 for $p = 5$: find $\delta'$ from $\omega' = \frac7{10}$.
2. Find two monomials of $a_3$ with the same shadow in the chart of $x_0$ at $x_2' = \lambda$, and show that their shadows cancel for a suitable choice of the coefficients.
3. Show that the map of Lemma 3.34.6 is not injective on $\mathbb{F}_p[[x]]$ when $K \ne \emptyset$, and find its kernel when $K = \{2\}$ and $j = 0$.
4. Compute the exponents at $N_2$ of the monomials $(3, 3, 1)$ and $(11, 5, 0)$ of the branch of Proposition 3.34.8, and their slopes $s_1$ and $s_3$.
5. In Example 3.34.9, check that the image of $G = x_0^2 x_1^4 x_2^{15}$ at the point over $N_2$ is $(10, 4, 0)$ with slope $\frac73$, so that $G$ does not reach $\delta'$.
6. In Example 3.34.10, check that the monomial $x_0^3 x_1^7 x_2^3$ of $a_6$ gives $\mu_2 = \frac12$ and does not change $\delta$, $\mu_0$ and $\mu_1$.

### Status

The results are new in research note 102, which continues the task T3 of the review of the road in note 94 (tamnd/singularity#334). Before this section was written, research note 103a, Part 2, checked Lemmas 102.1 to 102.3, Proposition 102.4 and the files of note 102 from first principles. It found the lemmas correct, with these fixes. First, Proposition 102.4(1) said that $\delta'$ is the least slope $s_3$ over the monomials outside the $F$-part. Monomials with the same shadow can cancel, and the preparation can cancel monomials too, so this section states (1) under the hypothesis (N). Second, Proposition 102.4(2) said that the coefficient of a point with no shadow has the factor $(x_2 - \lambda x_0)^m$. Only one part of the coefficient has this factor, and this section states it so (Proposition 3.34.8(2)). Third, in the germ of Example 3.34.9 note 102 attributed the monomial $(8, 5, 0)$ to $G$; it is the image of $\gamma^4 a_2'$. Note 103a also checked the counts of Propositions 3.34.2, 3.34.3 and 3.34.11 against the output files. The computations have not been repeated by an independent program. Remark 3.34.4 corrects Proposition 3.30.20(3), and Section 3.30 is changed to agree. Section 3.38 answers the question of Remark 3.34.13 and item 2 of the open list (Theorem 3.38.4), and Remark 3.34.13, the text after Conjecture 3.34.12 and the open list are changed to cite it. Section 3.40 proves that a rise needs an integer $\delta$ (Theorem 3.40.6), and Remark 3.34.13 and the text after Conjecture 3.34.12 are changed to cite it. Section 3.42 proves what the slope data say about a second rise and computes the climb back after the rise of Example 3.34.10 (Example 3.42.9), and the sentence after Example 3.34.10, Remark 3.34.13, the text after Conjecture 3.34.12 and the open list are changed to cite it. Section 3.44 shows that Conjecture 3.34.12 is false (Theorem 3.44.6), and the text after the conjecture, Remark 3.34.13 and the open list are changed to cite it. The map has nodes for Theorems 4.4.7, 4.4.8 and 4.4.13 and Conjecture 4.4.6 of Volume 7, which this section uses, and no nodes yet for its new statements. None of the statements has a Lean proof. An outside expert has not yet read the result.

### Notes and references

This section continues the second part of Section 3.30, Volume 7, Sections 4.4 and 4.5, and research notes 61, 65, 66, 72, 86, 98 and 98a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

The search, the shadows and the obstructions of Proposition 3.34.8 are elementary. Research note 102 does not know a source for them.
