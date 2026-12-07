---
title: The triple induction
nodes: [SG0V10110C, SG0V10110D, SG0V10110E, SG0V10110F]
sources: [Kat94, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The triple induction

The abstract patching theorem of Chapter 10 turns eight hypotheses on a patching system into one global model. For the patching system of a frame, built in Section 11.3, some of these hypotheses are local and follow from property (R) at points. Others, P5, P6 and P7, are global statements themselves, but about other frames: P5 and P7 extend a model across a new variable, which is global property (R) of a frame with one more flow and one more torus coordinate, and P6 thickens control near a stratum of the boundary, which is global property (R) of the closure of the stratum. So the proof of global property (R) for a frame $A$ assumes it for frames that are larger in one respect (one more coordinate) and smaller in another. This section sets up the induction that makes the argument well founded: an invariant with values in $\mathbb N^3$ that drops lexicographically at each of these passages.

### Lexicographic induction

On $\mathbb N^3$ we use the lexicographic order: $(a, b, c) <_{\mathrm{lex}} (a', b', c')$ if $a < a'$, or $a = a'$ and $b < b'$, or $a = a'$, $b = b'$ and $c < c'$.

**Lemma 11.2.1 (lexicographic induction).** Let $\mathcal F$ be a class, $\mu : \mathcal F \to \mathbb N^3$ a map and $P$ a property of members of $\mathcal F$. Assume that for every $A \in \mathcal F$, if $P(B)$ holds for all $B \in \mathcal F$ with $\mu(B) <_{\mathrm{lex}} \mu(A)$, then $P(A)$ holds. Then $P(A)$ holds for every $A \in \mathcal F$.

Node: SG0V10110C · Lean: `Singularity.lex_induction`

*Proof.* We first show that every nonempty subset $E \subseteq \mathbb N^3$ has a least element for $<_{\mathrm{lex}}$. Let $a_0$ be the least first coordinate of an element of $E$, then $b_0$ the least second coordinate of an element of $E$ with first coordinate $a_0$, then $c_0$ the least third coordinate of an element of $E$ of the form $(a_0, b_0, c)$; these exist because $\mathbb N$ is well ordered. Then $(a_0, b_0, c_0) \in E$, and it is below every other element of $E$: an element $(a, b, c) \ne (a_0, b_0, c_0)$ of $E$ has $a > a_0$, or $a = a_0$ and $b > b_0$, or $a = a_0$, $b = b_0$ and $c > c_0$.

Now suppose that $P$ fails for some member of $\mathcal F$. The set $E = \{\mu(A) : A \in \mathcal F,\ P(A) \text{ fails}\}$ is nonempty; let $e$ be its least element and $A$ a member with $\mu(A) = e$ for which $P(A)$ fails. Every $B$ with $\mu(B) <_{\mathrm{lex}} e$ satisfies $P$, since otherwise $\mu(B) \in E$ would lie below $e$. By the hypothesis $P(A)$ holds, a contradiction. $\square$

The lemma is the statement that $<_{\mathrm{lex}}$ is well founded on $\mathbb N^3$. It is a long induction: below $(1, 0, 0)$ lie all the triples $(0, b, c)$, infinitely many, and a descending chain can pass through $(0, 5, 0)$, $(0, 4, 1000)$, $(0, 4, 999)$ and so on. It is still finite, and that is all the induction needs.

*Non-example.* The lexicographic order on $\mathbb Z^3$ is not well founded, since $(0, 0, -1) > (0, 0, -2) > \cdots$, and the lemma fails for it. Take $\mathcal F = \mathbb Z^3$, $\mu$ the identity and $P$ the property that is always false. For every $A$ there is a smaller $B$, and $P(B)$ fails, so the hypothesis of the lemma holds at every $A$ because its premise is false; yet $P$ holds nowhere. The invariants below are nonnegative integers for this reason.

### The invariant of a frame

**Definition 11.2.2 (the invariant of a frame).** For a link frame $A$, the *invariant* of $A$ is
$$
\mu(A) = \bigl(n(A),\ m(A),\ j(A)\bigr) \in \mathbb N^3,
$$
where $n(A)$ is the effective dimension and $j(A)$ the torus rank (Definition 11.1.1), and $m(A)$ the codimension (Definition 11.1.10).

Node: SG0V10110D · Lean: none

By Definition 11.1.10 and Lemma 11.1.2(4), $0 \le m(A) \le n(A) + j(A) = \dim X$.

The order of the three entries is the point. The effective dimension comes first because no passage in the induction raises it. The codimension comes second because the passage to a round frame lowers it, at the price of a new torus coordinate. The torus rank comes last: it may rise when the codimension falls. Ordering by $\dim X = n + j$ would not work, because a round frame has dimension one more than $A$.

*Examples.* (1) For E6 with the bidegree torus and the empty chain, $\mu = (0, 0, 2)$ (the examples after Definitions 11.1.1 and 11.1.10). (2) For the trivial frame of $(\mathbb A^2, (x))$, $\mu = (2, 1, 0)$; with the translation $y \mapsto y + \varepsilon$ added to the chain, $\mu = (2, 0, 0)$ (the second example after Definition 11.1.10). (3) Let $A$ be $\mathbb A^2$ with $\mathbb G_m$ acting by scalars, $\pi = (x)$ and the empty chain. Then $n = 1$ and $j = 1$, with $K^T = k(y/x)$ (example (2) after Definition 11.1.1). For the codimension, the invariant closed sets are the $T$-stable ones. The origin is fixed, so $Y_0 = \{0\}$, $o_c(0) = 0$, and $B_0$ has basis $x$, so $\operatorname{cod}_c(0) = 2 - 0 - 1 = 1$. A closed point $(0, c)$ with $c \ne 0$ has orbit closure $V(x)$, so $o_c = 1$, $b = 1$ and $\operatorname{cod}_c = 0$; at the generic point of $V(x)$, $\operatorname{cod}_c = 1 - 0 - 1 = 0$. So $\mu(A) = (1, 1, 1)$.

### Accounting

**Proposition 11.2.3 (accounting).** Let $A = (X, \pi, c)$ be a link frame.

1. For every finite set $S$ of variables, the cube frame $A_S$ of Definition 11.1.7 has $n(A_S) = n(A)$ and $j(A_S) = j(A) + |S|$.
2. Let $Z \subseteq X$ be an integral $T$-stable closed subset, with $n(Z)$ and $j(Z)$ computed from $k(Z)$ as after Lemma 11.1.2. Then $j(Z) \le j(A)$ and $n(Z) \le n(A)$. If $Z \ne X$, then $n(Z) + j(Z) = \dim Z < n(A) + j(A)$.
3. Let $A'$ be a link frame. If $n(A') = n(A)$ and $m(A') < m(A)$, then $\mu(A') <_{\mathrm{lex}} \mu(A)$, whatever $j(A')$ is. If $n(A') \le n(A)$, $m(A') \le m(A)$ and $n(A') + j(A') < n(A) + j(A)$, then $\mu(A') <_{\mathrm{lex}} \mu(A)$.

Node: SG0V10110E · Lean: none

*Proof.* Part 1 was proved after Definition 11.1.7, from Lemma 11.1.2(5).

Part 2. Let $\operatorname{Spec} B$ be a $T$-stable affine open set of $X$ that meets $Z$, and $P \subseteq B$ the prime of $Z \cap \operatorname{Spec} B$. Since $Z$ is $T$-stable, $P$ is a graded ideal, and $B/P = \bigoplus_\nu B_\nu/P_\nu$ is a graded domain with fraction field $k(Z)$. Every nonzero homogeneous element of $B/P$ is the image of a nonzero homogeneous element of $B$ of the same weight, so by Lemma 11.1.2(5), for $Z$ and for $X$, the lattice $M_Z$ is generated by weights that lie in $M_X$; hence $M_Z \subseteq M_X$ and $j(Z) \le j(A)$.

Let $C = \bigoplus_{\nu \in M_Z}B_\nu$, a subring of $B$. If $\nu \notin M_Z$, then $B_\nu/P_\nu = 0$, that is $B_\nu \subseteq P$. So $B = C + P$ and $B/P = C/(C \cap P)$. Elements of $C/(C \cap P)$ that are algebraically independent over $k$ have lifts in $C$ that are algebraically independent over $k$, because a polynomial relation among the lifts maps to the same relation among the images. Hence
$$
\dim Z = \operatorname{trdeg}_k k(Z) \le \operatorname{trdeg}_k\operatorname{Frac}(C).
$$
Now $C$ is spanned by semi-invariant elements of $K$ with weights in $M_Z$. Choose $t_1, \dots, t_j$ as in Lemma 11.1.2(3) for $X$. An element of $K_\ell$ with $\ell \in M_Z$ is $f t^a$ with $f \in K^T$ and $a$ in the subgroup $\Lambda = \{a \in \mathbb Z^j : \sum_i a_i\ell_i \in M_Z\}$, of rank $\operatorname{rk}M_Z = j(Z)$. If $a^{(1)}, \dots, a^{(j(Z))}$ is a basis of $\Lambda$, then $\operatorname{Frac}(C) \subseteq K^T(t^{a^{(1)}}, \dots, t^{a^{(j(Z))}})$, a field of transcendence degree $n(A) + j(Z)$ over $k$. So $\dim Z \le n(A) + j(Z)$. By Lemma 11.1.2(4) for $Z$, $\dim Z = n(Z) + j(Z)$, and therefore $n(Z) \le n(A)$. If $Z \ne X$, then $\dim Z < \dim X = n(A) + j(A)$, since $X$ is irreducible.

Part 3. In the first case the first entries agree and the second entry of $\mu(A')$ is smaller. In the second case, if $n(A') < n(A)$ we are done. If $n(A') = n(A)$, then $j(A') < j(A)$; either $m(A') < m(A)$, or $m(A') = m(A)$ and the third entry decides. $\square$

Part 3 is the accounting the induction needs, and parts 1 and 2 give the entries $n$ and $j$ of the frames that the induction uses. What remains are the codimension counts. For a round frame (Definition 11.4.5) one has to show that the new flow and the new torus coordinate lower the codimension, which is how clause (R3) of Definition 8.4.1 enters. For a closure frame (Definition 11.4.8) one has to show that the codimension does not rise. Both counts depend on how these frames are built, and Section 11.4 states precisely what is proved there. The following table records which hypotheses of Chapter 10 use other frames and how $\mu$ compares.

**Figure 11.2.2 (where other frames enter).**

| Hypothesis | Frames used | Comparison of $(n, m, j)$ | Other inputs |
|---|---|---|---|
| P1, P2, P3 | none | none | Chapters 7 and 9 |
| P4, P8 at valuative fibres | none | none | clauses (R1) and (R2) at points |
| P4, P8 at other fibres | closure frames | $n' \le n$, $n' + j' < n + j$, $m' \le m$ | property (R) at points of the closure frame |
| P5, P7 | round frames | $n' = n$, $m' < m$ | clause (R3) |
| P6 | closure frames | as above | none |

### The theorem

**Theorem 11.2.4 (global property (R) for all frames).** Let $k$ be an F-finite field and $n \ge 0$. Assume that every link frame $A$ over $k$ with $n(A) \le n$ has property (R) at every valuative point of $\mathcal L(A)$ (Definition 8.4.1). Then every link frame $A$ over $k$ with $n(A) \le n$ has global property (R).

Node: SG0V10110F · Lean: none

The hypothesis is about property (R) at points, the local property of Definition 8.4.1, and the conclusion is global property (R) of Definition 11.1.9. Question 8.4.3 and its discussion in Chapter 8 explain how property (R) at points is to follow from Statements M, F and C, and Chapter 12 deduces the one blowup theorem from the conclusion (Section 12.3). The proof is given at the end of Section 11.4, after the hypotheses P1 to P8 have been checked for the patching system of a frame; it uses nothing from Chapter 12. Its shape is as follows. Let $\mathcal F$ be the class of link frames $A$ over $k$ with $n(A) \le n$, and $P(A)$ the statement that $A$ has global property (R). Round frames and closure frames of members of $\mathcal F$ lie in $\mathcal F$, since they do not raise $n$ (Proposition 11.2.3(2) and Section 11.4). Lemma 11.2.1 reduces the theorem to the induction step: if every $B \in \mathcal F$ with $\mu(B) <_{\mathrm{lex}} \mu(A)$ has global property (R), so does $A$. In the induction step the hypotheses of Chapter 10 are checked for $A$, using property (R) at the valuative points of $A$ and of its closure frames and global property (R) of the round and closure frames of $A$, which are smaller by Proposition 11.2.3(3), and Theorem 10.2.1 gives global property (R) of $A$.

### A lattice path

**Example 11.2.5 (a lattice path).** We follow the invariant through frames of the two kinds the induction uses, starting from the trivial frame $A$ of $(\mathbb A^2, (x))$, for which $\mu(A) = (2, 1, 0)$ (Section 11.1).

*A frame with one more flow and one more coordinate.* Let $A_1$ be $A$ with the translation $\theta(y) = y + \varepsilon$ of radius $\Lambda \le e^{-1}$ added to the chain, and let $A' = (A_1)_{\{v\}}$ be its cube frame for one variable $v$ with bound $N_v$, on $\mathbb A^3$ with coordinates $x, y, t = t_v$. This is the shape of a round frame: one new flow and one new torus coordinate. By Proposition 11.2.3(1), $n(A') = 2$ and $j(A') = 1$. For the codimension, the chain of $A'$ consists of the translations of $y$ and of $t$, so an invariant closed set is stable under the Hasse derivatives in $y$ and in $t$. The set $V(x)$ is invariant, since $x$ is fixed by both translations. Let $z$ be a point of $V(x)$ and $Y$ an invariant closed set containing it. Let $q = (0, b, c)$, with $b, c \in k$, be a $k$-rational point of $\overline{\{z\}}$ (if there is none, pass to $\bar k$; the argument is the same). If $f$ lies in the ideal of $Y$ at $q$, then by invariance all the iterated Hasse derivatives of $f$ in $y$ and $t$ lie in this ideal and vanish at $q$, so $f(0, b + \varepsilon_1, c + \varepsilon_2) = 0$ and $f(0, y, t) = 0$, that is $f \in (x)$. So $Y$ contains a neighbourhood of $q$ in the irreducible surface $V(x)$, hence all of $V(x)$, and $Y_z = V(x)$ for every $z \in V(x)$, and $o_c(z) = \dim\mathcal O_{V(x), z} = \dim\mathcal O_{X,z} - 1$. The boundary characters at $z$ are the powers of $x$, so $b(z) = 1$ and $\operatorname{cod}_c(z) = 0$. Hence $\mu(A') = (2, 0, 1)$, below $(2, 1, 0)$ although $j$ and $\dim X$ went up.

*The closure of a stratum.* The line $V(x) \subseteq \mathbb A^2$ is a closed stratum of $V(\pi)$. Take for its frame the trivial frame of the curve $(\mathbb A^1, (y))$. Then $n = 1$ and $j = 0$; the only point of the boundary is the origin, where $\operatorname{cod}_c = 1 - 0 - 1 = 0$. So $\mu = (1, 0, 0)$. The origin of this line, a point with the trivial torus and the unit boundary ideal, has $\mu = (0, 0, 0)$, its boundary being empty.

**Figure 11.2.1 (the lattice path).** The four triples, in decreasing lexicographic order, with the frame and the step that produces each from the previous one.

| Frame | $(n, m, j)$ | Step |
|---|---|---|
| trivial frame of $(\mathbb A^2, (x))$ | $(2, 1, 0)$ | start |
| $\mathbb A^3$ with the translations of $y$ and $t$ | $(2, 0, 1)$ | one flow and one torus coordinate |
| the line $V(x)$ with boundary point $0$ | $(1, 0, 0)$ | closure of a stratum |
| the origin | $(0, 0, 0)$ | closure of a stratum |

The path drops in the second entry at the first step, while the third entry and the dimension rise, and in the first entry at the second step. In a picture of $\mathbb N^3$ the path moves down the $m$ axis and out along the $j$ axis, then jumps down in $n$ twice.

*Non-example.* The same passages are not decreasing for the triple $(n, j, m)$: from $(2, 0, 1)$ to $(2, 1, 0)$ in this order the triple goes up. Nor for $\dim X$: the first step raises it from $2$ to $3$.
