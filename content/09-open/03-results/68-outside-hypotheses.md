---
title: Three rises outside the hypotheses of the route
nodes: [SG0000009T]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Three rises outside the hypotheses of the route

This section reports the sixty-eighth research result. It continues Sections 3.62 to 3.66 on the question of Remark 3.30.21: is the number of rises on a branch of Rule 61.9' bounded? Sections 3.62, 3.64, 3.65 and 3.66 work on the route of Definition 3.62.1 and under the hypotheses (H), (A) and (T). Item 3 of the open list of Section 3.62, item 9 of Section 3.64 and item 6 of Section 3.66 ask about the branches where one of these hypotheses fails. Here we drop the hypotheses and the route. We compute the full trees of the rule from the root of each germ, with all tied centers, all rational points and all $\nu$, and we count the rises on each branch. The section does not find a germ with three rises on one branch. It finds many germs with two rises where (H), (A) or (T) fails, and all their second rises have the shape of (F10).

The results are of three kinds. First, the proofs [P]. The count of the rises on the trees is exact under stated conditions, also with a depth cut (Lemma 3.68.1). For $p = 2$ a vertex is solvable if and only if $a_1$, $a_2$, $a_3$ have no part on the level and the part of $a_4$ is a fourth power (Lemma 3.68.10). After a second rise of the found shape, a third rise needs a climb of at least $\lceil \log_2 \frac1\epsilon \rceil$ steps, where $2 + \epsilon$ is the target of the second rise (Proposition 3.68.13), and this gives the part of the trees that a depth cut sees (Corollary 3.68.14). Second, the computations [C]. On $461$ germs over $\mathbb F_3$ with the depth cut $14$, $349$ trees are complete, $138$ of them with two rises on a branch, and none with three (Proposition 3.68.6). The trees without a cut and the deep trees of the germs of $U$ give the same (Proposition 3.68.7). Every second rise is a point rise from $\delta = 2$ to a $\delta$ that is not an integer, followed by a divisorial step (Proposition 3.68.12). The evidence for $p = 5$ and $p = 2$ is weak (Propositions 3.68.9 and 3.68.11). Third, the open part [O]: no proof bounds the climb after the second rise without (H), (A) and (T), and many trees did not end.

The results come from research note 123 and from its referee check, research note 123a. The check gave eighteen fixes. They are applied here, and none of them changes a result.

### Motivation

The proofs of Sections 3.62 to 3.66 follow one route through the two cycles of the base germs, and they use (H), (A) and (T) at its points. A branch where a hypothesis fails can leave the route. Section 3.62 remarks that the hypotheses are computed on all known branches with two rises, but that they do not follow from two rises. The germ $U^*$ of Section 3.62 shows that a failure of (A) can move the rises along the branch. The question is whether such a failure can also add a rise. The route is not needed for this question. The tree of the rule from the root contains all branches, so it answers the question for one germ at a time.

### Setting

We keep the setting of Sections 3.56, 3.62 and 3.66. So $k$ is a perfect field of characteristic $p$, $f = z^{2p} + \sum_i a_i z^{2p - i}$ at a point of multiplicity $2p$, with a boundary $E \subseteq \{0, 1, 2\}$ and a prepared coordinate $z$. The slopes are $\delta$ and $\mu_k$, and $\omega = \delta - \sum_{k \in E}\mu_k$. Rule 61.9' is Definition 4.4.5 of Volume 7. A *rise* is a step where $\omega$ goes up. We use the facts (F1) to (F11) of the Setting of Section 3.56. For $p = 3$ the route has the points $\xi_0 = 0$, $N_1 = 1$, $2$, $3$, $\xi_1 = 4$, $N_2 = 5$, $6$, $7$, $\xi_2 = 8$, and the base germs are $W$, $V$, $U$, $W^\rho$, $V^\rho$, $U^\rho$ of Sections 3.62 and 3.64, and $W_5$ of Section 3.61 for $p = 5$.

The hypotheses of Definition 3.62.1, as Section 3.66 reads them, are these.

- (H) No translation is needed at the points $2$, $3$, $4$, $6$, $7$, $8$.
- (T) The preparation at $N_1$ is one translation $z \mapsto z + s\,y_0y_1$, and at $N_2$ one translation $z \mapsto z + s'y_0y_1$.
- (A) At $\xi_0$, $E = \{0, 2\}$, every monomial $x^e$ of $a_i$ has $e_0 \ge \frac i5$ and $e_2 \ge \frac i2$, $\delta(N_1) = \frac73$, and there is no translation at $\xi_0$.

Where the proofs use them. (H) gives the injective maps of the exponents between the points of a cycle, which carry the coefficients without change; the support lemmas of Section 3.62 and the bounds of Theorem 3.66.4 use them. (T) gives the translation formulas, so Proposition 3.66.3 and the echo identity of Theorem 3.62.4 (2). (A) kills two coefficients at $\xi_1$ (Lemma 3.62.3) and gives Lemma 3.66.2. Theorem 3.63.6 and the facts of Section 3.56 do not use these hypotheses.

### The trees and the exact count

A tree program computes the tree of the rule from the root of a germ over $\mathbb F_q$, as in Section 3.66. A node is a prepared germ with its boundary. At each node the program takes every center that the rule allows, so all tied curves. Its children are the $\mathbb F_q$-rational points of multiplicity $2p$ over the origin, after the blowup of the center, with every $\nu \in \mathbb F_q$, and they are prepared. For a point center these are the points of the exceptional plane, and for a curve center the points of the fiber over the origin in the two charts. A rise is an edge with $\omega(\text{child}) > \omega(\text{parent})$. The *phase* of an edge is the number of rises above it on its branch. For a node $v$, $\beta(v)$ is the largest number of rises on a branch from $v$ down. The program computes $\beta$ at the root, the number of rising edges of each phase, and the data at both ends of each rising edge of phase at least $1$. It stops the expansion at the leaves Z, D1 and F4 of Lemma 3.66.8, but it tests the edge into each leaf. It has two back ends with one driver: method 1 is the library of note 117a, for any $p$ and the fields $\mathbb F_{p^n}$, and method 2 is the library of note 117, for $p$ odd over $\mathbb F_p$ and $\mathbb F_{p^2}$. A memo stores each finished subtree under the key of Lemma 3.66.9, the germ up to the scalings $y_k \mapsto c_ky_k$, $z \mapsto cz$, together with $E$ and the phase of the node, capped at $3$. A subtree that a cut touched is not stored.

**Lemma 3.68.1 (the count is exact).** Let $p$ be odd. Assume that the program ends on a germ without a cap of time, nodes or monomials, and with no cycle. Then:

1. without a depth cut, $\beta$ at the root is the largest number of rises on a branch of the tree of Rule 61.9' over $\mathbb F_q$ through $\mathbb F_q$-rational points, with all tied centers and all $\nu$;
2. with the depth cut $K$, the value $v$ at the root satisfies $\beta_K \le v \le \beta$, where $\beta$ is the value of (1) and $\beta_K$ is the largest number of rises on such a branch when only the rises that start at a depth at most $K$ count. So $v \le 2$ means that no branch has three rises that all start at a depth at most $K$, and $v = 2$ means that some branch has two rises.

Without a cut, the same holds for the number of rising edges of each phase, and with the cut each of these numbers lies between the number for the rises that start at a depth at most $K$ and the number on the full tree. [P]

*Proof.* The leaves have $\beta = 0$ by Lemma 3.66.8 (1) to (3), and the edges into them are tested. Let $\sigma$ be a scaling. It keeps the Newton data, so the slopes, the center and the tie-break. The vertex equations are homogeneous and the $p$-th root is multiplicative, so the preparation of each back end commutes with $\sigma$, by the proof of Lemma 3.66.9, which uses only these two facts. The blowups commute with $\sigma$ up to a scaling of the new coordinates, and $\sigma$ maps the rational points and the values of $\nu$ one to one. So two nodes with the same key have isomorphic subtrees with the same $\omega$ at corresponding nodes. The key has the phase, so the stored counts by phase are right. A stored subtree has no cut node, so its value is the value of the full subtree, and it does not depend on the depth. The key has no depth, so with a cut a node can read a value that was computed at a smaller depth, and this value also counts the rises of the full subtree below the depth $K$. At the depth $K$, a node that can start a rise, with $\delta \in \mathbb Z_{\ge 2}$ by Proposition 3.56.1 and $\omega > 0$ by the leaf Z, has all its edges computed and tested, as in Lemma 3.66.8 (4). Then $\beta(v) = \max_w(\epsilon(v, w) + \beta(w))$ over the children $w$, with $\epsilon = 1$ on a rising edge, gives (1) by induction from the leaves. For (2), each counted rise is a rising edge of a branch of the tree, so $v \le \beta$, and each rise that starts at a depth at most $K$ is counted, directly or inside a stored subtree, so $v \ge \beta_K$. $\square$

The memo stores a digest of the key, and we assume that no two keys have the same digest. A cycle, a key that is already on the current path, gets the value $0$. No run of this section has a cycle. The program also counts the rising edges from a node that is not a candidate of Proposition 3.56.1. This count is $0$ in all runs, which checks the program against Proposition 3.56.1. If a run stops at a cap, the program gives the largest phase reached, a lower bound for $\beta$. For $p = 2$ the leaves D1 and F4 are not theorems, so the runs for $p = 2$ use only Z.

**Proposition 3.68.2 (the base germs).** The full trees of the base germs, with method 1 and no depth cut, are complete with $\beta = 2$:

| germ, $p$ | nodes | memo hits | depth | leaves Z, D1, F4 | largest $\delta$ | candidates | second rises |
|---|---|---|---|---|---|---|---|
| $W$, $3$ | $2391$ | $300$ | $35$ | $794$, $216$, $103$ | $3$ | $206$ | $2$ |
| $V$, $3$ | $529$ | $12$ | $16$ | $151$, $75$, $48$ | $3$ | $23$ | $2$ |
| $U$, $3$ | $1211$ | $28$ | $23$ | $442$, $181$, $65$ | $3$ | $45$ | $4$ |
| $W^\rho$, $3$ | $18169$ | $6580$ | $102$ | $4003$, $89$, $44$ | $3$ | $407$ | $2$ |
| $V^\rho$, $3$ | $458$ | $14$ | $17$ | $102$, $83$, $30$ | $3$ | $16$ | $2$ |
| $W_5$, $5$ | $3886$ | $177$ | $29$ | $2036$, $320$, $218$ | $\frac{17}5$ | $113$ | $4$ |

The candidates are the nodes with $\delta \in \mathbb Z_{\ge 2}$ and $\omega > 0$, and the column of the second rises gives the rising edges of phase $1$ at the computed nodes. The columns of the nodes, the memo hits, the leaves and the candidates count the nodes that the program computed, so they depend on the memo. Only $\beta$, the counts by phase, the depth and the largest $\delta$ are properties of the tree. On the paths of the tree of $W^\rho$ there are $4$ rising edges of phase $1$. For $W$, $V$, $U$ and $W_5$ the numbers of second rises are those of Proposition 3.63.8. The tree of $U^\rho$ was stopped for memory, and it is not computed. [C, two methods for $\beta$, the counts by phase, the depth and the largest $\delta$: note 123a recomputed the six trees with another back end and an exact memo; one method for the other columns]

### The families and how a hypothesis fails

For $p = 3$ the germs are a base among $W$, $V$, $U$, $W^\rho$, $V^\rho$, $U^\rho$ plus terms. A program tests (H), (A) and (T) on the four routes $(\lambda, \lambda') \in \{1, 2\}^2$ with the tests of Sections 3.65 and 3.66. A germ is in the class Hfail (Tfail, Afail) if some route has a rise, at any point, and the test of (H) ((T), (A)) is false on it. The class route2 means that some route has two rises, and out2 that some route has two rises and a false test. The class shifted means that the rises of some route are not at $N_1$ and $N_2$. There are three generators: *plain*, one or two terms $c\,x^e$, $c\,x^e(x_2 - l x_0)^r$ or $c\,x^eQ^m$ with $Q = (x_2 - x_0)^2 - x_0^5$ in a random $a_i$, of degree from $2i - 1$ to $2i + 12$, and in $10\%$ of the germs a random $E \ne \{0, 2\}$; *tr*, zero or one term and one translation $z \mapsto z + c\,x^e$ with $|e| \le 6$, and in $10\%$ of the germs a random $E \ne \{0, 2\}$; *block*, a translation $z \mapsto z + c\,x^e$ with $e_k = 0$ for one $k$, and a term with $e_k = 0$ and order at least $i$.

**Proposition 3.68.3 (the route test).** For $8000$ germs of each generator:

| generator | Afail | Hfail | Tfail | route2 | out2 | shifted |
|---|---|---|---|---|---|---|
| plain | $2855$ | $0$ | $202$ | $1449$ | $46$ | $2413$ |
| tr | $6082$ | $12$ | $125$ | $4544$ | $3958$ | $1690$ |
| block | $2469$ | $116$ | $358$ | $205$ | $205$ | $1797$ |

So (A) fails often, (T) fails on $1.6\%$ to $4.5\%$ of the germs, also with no translation in the germ, and (H) fails only when the germ is made for it. [C, two methods for the columns Hfail, Tfail, route2 and out2: note 123a recomputed the four routes of the $6784$ germs of these classes with another back end, and all agree; one method for the columns Afail and shifted]

**Remark 3.68.4 (how (H) fails).** Let $C = c\,x^e$ with $e_k = 0$. If $f(z + C)$ has a term with $e_k = 0$ that makes the vertex of $C$ at $\xi_0$ not solvable, the preparation at $\xi_0$ does not remove $C$. After the blowups of the route the image of $C$ becomes solvable, and the preparation removes it at one of the points $2$, $3$, $4$, $6$, $7$, $8$. For example, for $f = W(z + x_0x_2^2) + 2x_0^3x_2^6(x_2 - x_0)^5$, with the term in $a_3$, on the route $\lambda = \lambda' = 1$ the preparation at $N_1$ is the translation by $y_0y_1 + y_0^2$, so (T) fails, and the preparation at the point $3$ is the translation by $2y_0y_2$, so (H) fails. At the points $0$ to $6$ the values of $\delta$ and $\omega$ on the route are those of the same germ without the translation, which satisfies (A), (H) and (T). The route of the germ with the translation stops at the point $6$, since the next point with $\nu = 0$ does not have multiplicity $6$, and the germ without the translation reaches the point $7$. [C, two methods]

**Proposition 3.68.5 (the failures of (H) come from a translation).** The $111$ germs of the selections below with the class Hfail have a translation. For each, the program computes the tree of the germ without the translation, with the depth cut $14$. When the translation is the last operation, the two germs differ by the change of coordinate $z \mapsto z + C$. Then $57$ pairs have both results, $35$ have both trees complete, and in all $35$ the trees have the same $\beta$, the same counts by phase and the same $\delta$ and $\omega$ at the root. When a term is added after the translation, the two germs are different germs: $25$ pairs have both trees complete, and $5$ of them differ, two with $\beta = 2$ in both and other counts, three with $\beta = 1$ with the translation and $\beta = 2$ without it. So in these families a failure of (H) does not add a rise. [C, one method]

### The trees for p = 3

The trees are slow, so they are computed for selected germs. The selections take the germs of the route test in the order of the groups (1) Hfail and route2, (2) Tfail and route2, (3) Hfail, (4) out2, (5) Tfail. One more list has $U^*$ and a sample of the germs $B + x^e$ with one monomial in one $a_i$, $|e| = 2i$ and $\min_k e_k \le 2$, which (A) excludes, and the six bases with each boundary.

**Proposition 3.68.6 (the trees with the depth cut $14$).** Method 1 over $\mathbb F_3$, with the depth cut $14$, $60$ s and at most $30000$ monomials for each germ. A germ can be in several classes, and "inc $\ge k$" is a tree that stopped with the lower bound $k$, at the time limit ($106$ trees) or at the cap of monomials ($1$ tree).

| class | germs | complete | $\beta = 0$ | $\beta = 1$ | $\beta = 2$ | $\beta \ge 3$ | inc $\ge 0$ | inc $\ge 1$ | inc $\ge 2$ | error |
|---|---|---|---|---|---|---|---|---|---|---|
| all | $461$ | $349$ | $40$ | $171$ | $138$ | $0$ | $2$ | $43$ | $62$ | $5$ |
| Hfail | $111$ | $69$ | $0$ | $47$ | $22$ | $0$ | $1$ | $20$ | $20$ | $1$ |
| Tfail | $210$ | $156$ | $0$ | $98$ | $58$ | $0$ | $2$ | $22$ | $29$ | $1$ |
| Afail | $233$ | $182$ | $0$ | $108$ | $74$ | $0$ | $1$ | $25$ | $21$ | $4$ |
| no class | $104$ | $86$ | $40$ | $19$ | $27$ | $0$ | $0$ | $5$ | $13$ | $0$ |

No germ has three rises on a branch, also not as a lower bound. No rise starts at a node that is not a candidate, there is no cycle, and no second rise has an integer $\delta$ at the target. The five errors are germs that need more than $1.1$ GB, and four more germs have no result. Some germs with $\beta = 2$ fail (T) with no translation in the germ, for example $W^\rho + 2x_0x_1^3x_2^9Q^2$ in $a_5$. [C, one method] Note 123a recomputed a seeded sample of $33$ of these germs with its own program, another back end and an exact memo. On the $31$ germs with a complete tree here, its trees are complete with the same $\beta$, the same counts by phase, the same largest $\delta$ and the same types of second rises. The other $2$ germs, which stopped here with the lower bound $1$, end in its runs with $\beta = 1$. [C, two methods for these $33$ germs]

**Proposition 3.68.7 (the trees without a depth cut).** Method 1 over $\mathbb F_3$, with no depth cut and the time limits $30$ s to $600$ s, on $52$ germs: the bases $W$ and $V$ with each boundary $E \subseteq \{0, 1, 2\}$ other than $\{0, 2\}$, $U$ with the same seven boundaries, $W^\rho$ with four of them, five germs of the selections, four random germs, and the $18$ germs with the base $U$ that have a second rise at the depth $8$ or $9$ in Proposition 3.68.6. In total $29$ trees are complete, $13$ with $\beta = 1$ and $16$ with $\beta = 2$, $22$ stopped at the time limit, $6$ with the lower bound $0$, $12$ with $1$ and $4$ with $2$, and one germ stopped at the memory limit. No germ has three rises on a branch, also not as a lower bound. By Lemma 3.68.1 (1), each complete tree has no branch with three rises at any depth.

For the $18$ germs of $U$, with $600$ s for each germ, $12$ trees are complete with $\beta = 2$, five of them germs where (H), (T) or (A) fails, $U^*$ among them. Each of them has the depth $23$, the depth of the full tree of $U$. On $11$ of them the second rises start at the depth $4$, $2 \to \frac73$ with $\omega = \frac43$ at the target, and at the depth $9$, $2 \to \frac{13}6$ with $\omega = \frac76$ at the target, after the climb of $U$ of Proposition 3.63.8 (6). On $U^*$ the second rise starts at the depth $8$. So on these $12$ germs the whole climb after the second rise at the depth $9$ is computed, and it has no rise. Five trees stopped, two with the lower bound $2$ and three with $1$, and one germ stopped at the memory limit.

Of the $14$ germs $W$ and $V$ with each boundary, only $E = \{0, 1, 2\}$ keeps two rises, and the other boundaries give $\beta = 1$. So a boundary other than $\{0, 2\}$ can remove a rise, and in these runs it never adds one. [C, one method; two methods for $7$ of the complete trees, which note 123a recomputed]

**Proposition 3.68.8 (two methods and $\mathbb F_9$).** On $10$ germs with $\beta = 2$ in Proposition 3.68.6, six of them Hfail, seven Tfail and four Afail, method 2 with the depth cut $14$ gives the same trees as method 1: $\beta = 2$, the same counts by phase, nodes, depth, leaves Z, largest $\delta$, candidates and second rises [C, two methods]. On four of them, one for each of the bases $U$, $U^\rho$, $W^\rho$ and $V^\rho$, each with a translation and a term, method 1 over $\mathbb F_9$ with the depth cut $8$ gives complete trees with $\beta = 2$ and $18$ second rises, all from $\delta = 2$ to $\frac{13}6$. So on these germs the points of $\mathbb F_9$ do not add a rise to the depth $8$. [C, one method]

### The trees for p = 5

**Proposition 3.68.9.** The full tree of $W_5$ over $\mathbb F_5$ is complete with $\beta = 2$ (Proposition 3.68.2). For $120$ random germs $W_5$ plus one or two terms, with the depth cut $14$ and $60$ s, $31$ trees are complete, $28$ with $\beta = 0$ and $3$ with $\beta = 1$, and $89$ stopped, $82$ with the lower bound $0$ and $7$ with the lower bound $1$. No germ has a branch with two rises. [C, one method]

So for $p = 5$ the evidence is weak. The trees are large: $14$ of the $120$ trees have a node with more than $7 \cdot 10^3$ monomials, up to $59450$. The count of monomials also takes the leaves, and the nodes with more than $3 \cdot 10^4$ monomials are leaves. Most of the trees did not end, and a random term usually removes a rise of $W_5$.

### The case p = 2

For $p = 2$, $f = z^4 + a_1z^3 + a_2z^2 + a_3z + a_4$. The binomials of $(z + C)^4$ in the middle are even, and this gives a simple test for the vertices.

**Lemma 3.68.10 (the vertex for $p = 2$).** Let $k$ have characteristic $2$, let $v$ be a weight and $\delta$ a level, and let $[a_i]$ be the part of $a_i$ of $v$-value $i\delta$, where the other monomials of $a_i$ have a larger value. There is a polynomial $C$, homogeneous of $v$-value $\delta$, such that no coefficient of $f(z + C)$ has a part of value $i\delta$, if and only if $[a_1] = [a_2] = [a_3] = 0$ and $[a_4] = C^4$ for a polynomial $C$. [P]

*Proof.* Since $\binom41$, $\binom42$ and $\binom43$ are even, $(z + C)^4 = z^4 + C^4$. Let $a_i'$ be the coefficients of $f(z + C)$. Then $a_i' = \sum_{j \le i}\binom{4 - j}{i - j}a_jC^{i - j}$ with $a_0 = 1$, and each term has $v$-value at least $i\delta$. So $[a_i'] = [a_i] + \sum_{1 \le j < i}\binom{4 - j}{i - j}[a_j]C^{i - j} + \binom4iC^i$. If $[a_1] = [a_2] = [a_3] = 0$, then $[a_i'] = 0$ for $i \le 3$ and $[a_4'] = [a_4] + C^4$, so $C$ works if and only if $[a_4] = C^4$. Otherwise let $j \le 3$ be the least index with $[a_j] \ne 0$. Then $[a_j'] = [a_j] + \binom4jC^j = [a_j] \ne 0$ for every $C$. $\square$

**Proposition 3.68.11.** Over $\mathbb F_2$, let $a_4 = F^2 + (\text{terms})$, where $F$ is a monomial of degree $4$ that is not a square, so that $\delta = 2$ at the root and the vertex is not solvable, plus one to four random monomials of degree $2i$ to $2i + 4$ in random $a_i$, and $E = \{0, 2\}$. For $1500$ germs, with the depth cut $14$, $30$ s and only the leaf Z, $1499$ trees are complete, $1492$ with $\beta = 0$ and $7$ with $\beta = 1$, and one stopped with the lower bound $0$. Each rise starts at $\delta = 2$. Note 123a made the same $1500$ germs with its own generator and computed the trees with another back end and its own vertex for $p = 2$: the $1499$ complete trees agree, with the same $7$ germs with $\beta = 1$. [C, two methods for the $1499$ complete trees]

The facts of Rule 61.9' are proved for $p$ odd, so for $p = 2$ these runs are an experiment with the same rule. No branch with two rises was found for $p = 2$.

### The second rises

**Proposition 3.68.12 (the shape of the second rises).** In all runs of this section, every second rise is a point rise from a point with $\delta = 2$, the target has $\mu_0 = 1$, and the next center is divisorial. The types, with $\delta$, $\omega$ and $E$ at both ends, are:

| $p$ | start | target |
|---|---|---|
| $3$ | $2$, $\frac{16}{15}$, $\{0, 2\}$ | $\frac{13}6$, $\frac76$, $\{0\}$ |
| $3$ | $2$, $\frac{16}{15}$, $\{0, 2\}$ | $\frac73$, $\frac43$, $\{0\}$ |
| $3$ | $2$, $\frac{16}{15}$, $\{0, 1, 2\}$ | $\frac{13}6$, $\frac76$, $\{0, 1\}$ |
| $3$ | $2$, $\frac{17}{30}$, $\{0, 1, 2\}$ | $\frac{13}6$, $\frac23$, or $\frac73$, $\frac56$, $\{0, 1\}$ |
| $5$ | $2$, $\frac{16}{15}$, $\{0, 2\}$ | $\frac{11}5$, $\frac65$, $\{0\}$ |

With the depth cut $14$, the second rise starts at the depth $4$ (the second rise of the route, $362$ records), at the depth $8$ ($1$ record, on $U^*$) or at the depth $9$ ($33$ records, after the climb of $U$ of Proposition 3.63.8 (6)). No second rise has an integer $\delta$ at the target. [C, two methods on the germs of Proposition 3.68.8, one method on the rest]

Theorem 3.63.6 and (F10) hold for $p$ odd on branches through $k$-rational points, with any boundary, tie-break and prepared coordinate, so they hold on all these branches over $\mathbb F_3$ and $\mathbb F_5$. By Theorem 3.63.6 (1) a rise that is not the last one has $\delta(\xi) \in \mathbb Z_{\ge 2}$ and $\delta(\xi') > \delta(\xi)$, and by (F10) a point rise from $\delta = 2$ that a rise follows has $\delta(\xi') \in (2, 3) \setminus \mathbb Z$ and a divisorial step next. All second rises above are of this kind. So neither result excludes a third rise after them. A point rise from $\delta = 2$ with an integer target is the last rise by (F10). Corollary 3.42.8 (1) does not exclude a later rise after a point rise from $\delta \ge 3$ to an integer, or after a curve rise. In the runs no second rise has an integer target, and all start at $\delta = 2$.

### The room for a third rise

**Proposition 3.68.13 (the climb after the second rise).** Let $p = 3$. Let $\xi \to \xi'$ be a point rise with $\delta(\xi) = 2$ and $\delta(\xi') = 2 + \epsilon$, $0 < \epsilon < 1$, on a branch of Rule 61.9' through $k$-rational points, at the depth $d$ of $\xi$. Assume that a later rise follows, and let $\eta$ be the start of the first one. Then:

1. the step from $\xi'$ is divisorial, to $\xi''$ with $\delta(\xi'') = 1 + \epsilon$, $\omega(\xi'') = \omega(\xi')$ and $E(\xi'') = E(\xi')$;
2. $\delta(\eta) \in \mathbb Z_{\ge 2}$ and $0 < \omega(\eta) \le \omega(\xi')$;
3. the first point $\zeta_n$ after $\xi''$ with $\delta \ge 2$ is $\eta$ or a point before $\eta$, $n \ge \log_2\frac1\epsilon$, and the depth of $\eta$ is at least $d + 2 + \lceil \log_2\frac1\epsilon \rceil$.

For $\delta(\xi') = \frac{13}6$ this gives $n \ge 3$, and for $\frac73$ it gives $n \ge 2$. [P]

*Proof.* (1) is (F10). Then $1 < \delta(\xi'') < 2$ and $\omega(\xi'') = \omega(\xi') > \omega(\xi) \ge 0$, and no step between $\xi''$ and $\eta$ is a rise. So Proposition 3.66.7 applies with its $\xi$ equal to $\xi''$ and its $\xi^{(3)}$ equal to $\eta$. Its parts (1) and (3) give (3), and its part (4) gives $\omega(\eta) \le \omega(\xi'')$. Proposition 3.56.1 gives $\delta(\eta) \in \mathbb Z_{\ge 2}$, and (F1) gives $\omega(\eta) > 0$. $\square$

**Corollary 3.68.14 (what a depth cut sees).** Let a second rise $\xi \to \xi'$ be as in Proposition 3.68.13, with $\xi$ at the depth $d$, and let a third rise start at $\eta$, $m$ steps after $\xi''$. On a tree with the depth cut $K$, as in Lemma 3.68.1 (2), the third rise is counted if $m \le K - 2 - d$. By Proposition 3.68.13 (3), $m \ge 3$ after the target $\frac{13}6$ and $m \ge 2$ after $\frac73$. For $K = 14$ the cut covers $m \le 8$ after the second rise of the route ($d = 4$), $m \le 4$ on $U^*$ ($d = 8$), and only $m = 3$ after the climb of $U$ ($d = 9$, target $\frac{13}6$). [P]

*Proof.* The point $\eta$ is at the depth $d + 2 + m$. If this is at most $K$, the rise from $\eta$ is counted, since $v \ge \beta_K$ in Lemma 3.68.1 (2). The bounds on $m$ follow from $m \ge n$, $\log_2 6 > 2$ and $\log_2 3 > 1$. $\square$

So the cut $14$ is weak after the climb of $U$, and the trees of the germs of $U$ were also computed without a cut (Proposition 3.68.7).

**Proposition 3.68.15 (the candidates after the second rise).** By Proposition 3.68.13 (2), a third rise starts at a node below the second rise with $\delta \in \mathbb Z_{\ge 2}$ and $\omega > 0$, a candidate of phase $2$. The program records each such node, also at the depth cut and at the leaves, with its $\delta$, $\omega$, $E$, its center and the largest $\omega$ of its children. We ran $35$ of the $138$ germs with $\beta = 2$ of Proposition 3.68.6 again with this record, with the depth cut $14$ and $120$ s for each germ. All $35$ trees are complete with $\beta = 2$. The second rises start at the depth $4$, and on two germs also at the depth $9$. In $34$ trees there is no candidate of phase $2$: every branch after the second rise ends at a leaf, or reaches the cut, before $\delta$ comes back to an integer at least $2$ with $\omega > 0$. One germ, $V(z + x_0^3x_2^2) + x_0^2x_2^3(x_2 - x_0)^5$ with the term in $a_2$ and the second rise $2 \to \frac73$ with $\omega = \frac43$ at the target, has two candidates of phase $2$, both with $\delta = 2$, $E = \{0, 2\}$ and a point center. The first has $\omega = 1$, and its children have $\omega \le \frac56$. The second has $\omega = \frac76$, and its children have $\omega \le 1$. So no candidate of phase $2$ has a rising edge. [C, one method, $35$ of $138$ germs]

**Remark 3.68.16 (the obstruction that we see).** A second rise always has the shape of (F10): a point rise from $\delta = 2$ to a $\delta$ in $(2, 3)$ with $\mu_0 = 1$, then a divisorial step to $\delta \in (1, \frac43]$ with $\omega \le \frac43$. The branch must climb at least two or three steps back to an integer $\delta \ge 2$ (Proposition 3.68.13). On all computed branches the climb ends at a point where the step of the rule does not raise $\omega$. There is no proof that this holds on every branch. A proof needs a bound for the climb after the second rise without (H), (A) and (T), as Theorem 3.66.4 gives with them on the route.

### The place on the map

The section belongs to the track M2 of Section 2.5, as Sections 3.44, 3.51, 3.56 and 3.61 to 3.66 do. The main statement of the track is Conjecture 4.4.6 of Volume 7 (node SG0000009T), which is open. The open entry of the track is the bound on the rises of Remark 3.30.21. The section proves that the count of the trees is exact (Lemma 3.68.1), the vertex test for $p = 2$ (Lemma 3.68.10) and the room for a third rise after a second rise of the found shape (Proposition 3.68.13) [P]. It computes the trees of germs where (H), (A) or (T) fails [C]. It does not find a third rise, and it does not change the status of Remark 3.30.21 or of Conjecture 4.4.6 of Volume 7. Its proofs use the termination at $\omega = 0$, Theorem 4.4.13 of Volume 7 (node SG0000009R), through (F1). The new statements of this section have no nodes yet.

### What is open

1. The question of Remark 3.30.21: a bound on the number of rises on a branch [O]. A germ with three rises is not known, for any $p$. The search of this section gives no counterexample where (H), (A) or (T) fails.
2. A proof that a branch has at most two rises without (H), (A) and (T) [O]. The missing part is a bound for the climb after the divisorial step of Proposition 3.68.13 (1), as Theorem 3.66.4 gives it on the route with the hypotheses.
3. The trees that did not end [O]: $107$ germs of Proposition 3.68.6, its $5$ errors and $4$ germs with no result, the $22$ stopped trees and the error of Proposition 3.68.7, $4$ of them with the lower bound $2$, and the tree of $U^\rho$. A third rise on them is not excluded.
4. The part of the trees below the depth cut [O]. By Corollary 3.68.14 the cut $14$ sees only climbs of $3$ steps after a second rise at the depth $9$. Only the $29$ complete trees of Proposition 3.68.7 cover all depths. The record of Proposition 3.68.15 covers $35$ of the $138$ germs with $\beta = 2$.
5. The other characteristics [O]. For $p = 5$ most trees did not end, and no germ with two rises other than $W_5$ was found. For $p = 2$ no germ with two rises was found, and the leaves D1 and F4 and the facts of Rule 61.9' are not proved for $p = 2$.
6. Points that are not rational over $\mathbb F_3$ [O]. Over $\mathbb F_9$ there are four trees to the depth $8$ (Proposition 3.68.8).
7. The families [O]. All germs are the base germs of Sections 3.61, 3.62 and 3.64 with one or two terms or one translation. Germs far from these bases were not searched.

### Status

The results are new in research note 123. Before this section was written, research note 123a checked note 123 as a referee. It read each proof line by line, with the code of the tree program for Lemma 3.68.1, and it compared each use of a result of the handbook with its exact statement: Proposition 3.56.1, Corollary 3.42.8, Theorem 3.63.6, Proposition 3.66.7 and Lemma 3.66.8, and the results of notes 118 and 122 behind them. It repeated the computations with its own programs on two other back ends, the library of note 121a for $p = 3$ and the library of note 117a with its own vertex for $p = 2$ and for $p = 5$, and with an exact memo in place of the memo by scalings. It imports no program of note 123, and it read the germs and the outputs of note 123 only as data. It found the proofs right and no false computed result. It recomputed the full trees of the base germs, a sample of $33$ trees with the depth cut $14$ (all agree, and two trees that did not end in note 123 end in its runs with $\beta = 1$), seven trees without a cut, the four routes of $6784$ germs of the route test, the example of Remark 3.68.4 and the $1499$ complete trees of the scan for $p = 2$, and all agree. It found no germ with three rises. It checked the other tables against the outputs. The results of note 123 are here as follows: 123.1 is the Setting, Lemma 123.2.1 is Lemma 3.68.1, Result 123.3.1 is Proposition 3.68.2, Result 123.4.1 is Proposition 3.68.3, the example of 123.4 is Remark 3.68.4, Result 123.4.2 is Proposition 3.68.5, Result 123.5.1 is Proposition 3.68.6, Results 123.5.2 and 123.5.3 are Proposition 3.68.7, Result 123.5.4 is Proposition 3.68.8, Result 123.6.1 is Proposition 3.68.9, Lemma 123.7.1 is Lemma 3.68.10, Result 123.7.2 is Proposition 3.68.11, Results 123.8.1 and 123.8.2 are Proposition 3.68.12, Proposition 123.9.1 is Proposition 3.68.13, Corollary 123.9.2 is Corollary 3.68.14, the record of the candidates in 123.9 is Proposition 3.68.15, and the obstruction of 123.9 is Remark 3.68.16. The proved statements are Lemmas 3.68.1 and 3.68.10, Proposition 3.68.13 and Corollary 3.68.14. The computed statements are Propositions 3.68.2, 3.68.3, 3.68.5 to 3.68.9, 3.68.11, 3.68.12 and 3.68.15 and Remark 3.68.4, with the number of methods given there. The open items are in the list above.

The check gave eighteen fixes, which this section applies. None of them is major, and none changes a result. (1) With a depth cut, a node can read from the memo the value of a full subtree, so Lemma 3.68.1 (2) gives $\beta_K \le v \le \beta$ and not $v = \beta_K$. (2) Proposition 3.68.2 says which columns depend on the memo, and that the column of the second rises counts the computed rising edges of phase $1$, which differ from the count on the paths only for $W^\rho$. (3) Proposition 3.68.9 gives the right sizes of the largest nodes for $p = 5$, and says that these nodes are leaves or nodes at the cut. (4) Proposition 3.68.6 says that one tree stopped at the cap of monomials and not at the time limit. (5) The summary of note 123 and the table of the deep trees of $U$ were filled. (6) Proposition 3.68.7 says that its $18$ germs of $U$ are those with a second rise at the depth $8$ or $9$. Three more germs of $U$ with $\beta = 2$ have their second rises only at the depth $4$. (7) Proposition 3.68.3 gives the rate of the failures of (T) as $1.6\%$ to $4.5\%$. (8) Corollary 3.68.14 counts the steps $m$ from $\xi''$ to $\eta$ with a letter of its own, and it gives $m \ge 2$ after the target $\frac73$. (9) In Proposition 3.68.13, $\omega(\eta) > 0$ comes from (F1) and not from Proposition 3.56.1. (10) The echo identity is Theorem 118.4 of note 118. (11) After Proposition 3.68.12, Corollary 3.42.8 (1) makes only a point rise from $\delta = 2$ with an integer target the last rise. It does not cover a point rise from $\delta \ge 3$ or a curve rise. (12) Proposition 3.68.7 names the germs of the first list that were run: $U$ with seven boundaries and $W^\rho$ with four. (13) A germ is in a class of Proposition 3.68.3 if some route has a rise at any point and a false test, not only a rise at $N_1$ or $N_2$. (14) The random boundary is also used by the generator *tr*. (15) In Remark 3.68.4 the two germs have the same $\delta$ and $\omega$ only at the points $0$ to $6$. (16) A reference inside note 123 was corrected. (17) Proposition 3.68.5 does not say that every failure of (H) is a change of coordinate. When a term is added after the translation, $5$ of the $25$ complete pairs differ, and in none of them does the translation add a rise. (18) The text after Proposition 3.68.12 had an example of a rise $2 \to 3$ on $U$. This is not right: the rises of $U$ are $2 \to \frac73$ and $2 \to \frac{13}6$, and $\delta = 3$ occurs on the climb between them. The example is removed.

Following the list of what the handbook needs in note 123a, item 3 of the open list of Section 3.62, item 9 of Section 3.64 and item 6 of Section 3.66 point to this section, and these items stay open. None of the statements has a Lean proof. An outside expert has not yet read the result. Remark 3.30.21 stays open.

### Notes and references

The results are in research notes 123 and 123a, which continue Sections 3.42, 3.56, 3.62, 3.63, 3.64, 3.65 and 3.66, Volume 7, Section 4.4, and research notes 117, 117a, 118, 121, 122 and 122a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the preparation removes the solvable vertices. The memo of Lemma 3.68.1 uses that the polyhedron and the solvable vertices do not change under a scaling of the coordinates.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

We do not know a published source for the tree search, the vertex test of Lemma 3.68.10 in this form, or Proposition 3.68.13.
