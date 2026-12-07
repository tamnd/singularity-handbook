---
title: The completed square on the recursion of Theorem D
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CLS, Mat, Stacks, Hir67, CJS20, Nar83]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The completed square on the recursion of Theorem D

Remark 12.45.12 records computer runs of the recursion of Theorem D at the germ $H_0$ of Example 12.41.8, for $p = 3$ and $b = 45$. Along the curve $C$ of singular points the chain of nodes reaches the size limit of the program, and the runs do not show that it stops. In this section we ask a sharper question. Is each recorded chain node a *base case*, that is, does a theorem of the handbook give the conclusion of Theorem 12.16.14 near the point of the node? In the coordinates of the recursion the answer is no, and Lemma 12.60.9 shows why: a curve of singular points that meets the torus and lies in no binomial coset blocks Theorems 12.27.13 and 12.28.10. After a change of coordinates that completes the square of the quadratic part, every recorded chain node with one toric coordinate is a base case near the point. Completing the square is the classical device of maximal contact for order 2 [Hir67], and it needs $p \ne 2$.

Three tools make this precise. The first is a localization of Theorem 12.27.13 that only counts singular zeros near the point. The second transfers the conclusion along changes of coordinates that are power series in the toric coordinate. The third principalizes a monomial ideal in two parameters directly. On the way we settle two readings of earlier sections. A toric coordinate of weight 0 is never moved by a preparation of Problem 12.45.13, and we add an optional release step for it. The word "exceptional" in Definition 12.27.2 has a weak reading, and the proofs use that reading.

The results are these.

1. *The reading of Definition 12.27.2.* A face of the orthant is exceptional only if some singular zero at a weight in its relative interior satisfies (b) and not (a) (Remark 12.60.1).
2. *Localization.* A point of the toric modification lies over $\pi_v(q_c)$ (Lemma 12.60.2), and a flat-form zero $\zeta$ lies over $\pi_v(\hat\zeta)$ (Lemma 12.60.3). Theorem 12.27.13 holds over an open set $U$ with the hypotheses read only at the zeros that lie over $U$ (Lemma 12.60.6), and near a point (Corollary 12.60.7). The set $B_{\rm exc}$ of the literal theorem is not an invariant of the germ (Remark 12.60.8).
3. *The obstruction.* A curve of singular points that meets the torus and lies in no coset of the directions makes the face $\{0\}$ exceptional, and it violates (H4) or puts the point into $B_H$ (Lemma 12.60.9). An exact test decides whether a formal curve lies in a binomial coset (Lemma 12.60.10). At the chain nodes of depth 3 to 12 it does not (Example 12.60.11).
4. *Release.* A toric coordinate with $\varphi_j = 0$ is never moved (Remark 12.60.12). Release makes it free (Definition 12.60.13). It keeps the data of Section 12.45 (Proposition 12.60.14) and has a cost (Remark 12.60.15).
5. *Changes of coordinates.* The conclusion depends only on $F$ modulo $x_1^\varphi$, and the bookkeeping depends only on $F$ modulo $x_1^{\varphi + 1}$ (Lemma 12.60.16). Truncated elementary moves transfer the conclusion (Lemma 12.60.17). A monomial ideal in two formal parameters gives the conclusion in bookkeeping form (Lemma 12.60.18 and Corollary 12.60.19). These regions do not patch with toric regions as they stand (Remark 12.60.20).
6. *The normal form at $r = 1$.* A node of order 2 along the axis with transversal type $y^2 + z^p$ is $U \cdot (Y^2 + R)$ with $R \in (z^p)$ (Proposition 12.60.21). The polygon of $R$ can have two vertices (Example 12.60.22). The test of faces reduces to the edges of $R$ (Lemma 12.60.24), and $R$ is determined up to a unit by a projection (Proposition 12.60.25). The polyhedron $\Gamma_0 = \operatorname{conv}\{(0,2,0), (m,0,d)\} + \mathbb{R}^3_{\ge 0}$ gives a base case (Lemma 12.60.26 and Proposition 12.60.28).
7. *The recorded chain.* Six chain nodes with $r = 1$ are base cases near the point, given an exact computation modulo $x_1^3$ (Example 12.60.29). At the seventh, T-d11, $R = x_1^3 z^3 \cdot \text{unit}$ and the conclusion holds near the point (Proposition 12.60.31). The order of $D$ can rise along one step (Remark 12.60.33).
8. *Node N3c.* $\Psi$ drops by at least 1 at every centre of Lemma 12.16.68 through the point where the curve meets $G$ (Lemma 12.60.34). The recorded family is a test case for $\mathrm{N3c}^{\rm can}$ and not an instance of it (Remark 12.60.35).

The external inputs are Theorem 12.27.13, Proposition 12.27.12, Lemma 12.16.68 and the results of Sections 12.45 and 12.52 that we cite. We also use standard facts from [CLS], [Mat] and [Stacks], and we quote [Hir67], [CJS20] and [Nar83] in remarks. Some statements rest on computations over $\mathbb{F}_3$, and we label them. The results come from two research notes of this project and a referee report on each. The handbook contains only what the referees accept, with the corrections listed in the Status subsection. Nothing here is in Lean.

### Conventions

We keep the Conventions of Sections 12.27, 12.45 and 12.52. Nodes $(H, r, \varphi)$, steps, children, toric and free coordinates are as in Definition 12.45.1, and preparations are as in Problem 12.45.13. $\Psi_C$ and (H') are as in Definition 12.45.3. A node $(H, r, \varphi)$ gives the pair $F = H$ and $x^\gamma$ with $\gamma_j = \varphi_j$ for $j \le r$ and $\gamma_j = 0$ for the free coordinates. At $r = 1$ we have $\gamma = (\varphi, 0, \dots, 0)$, $G = \varphi \operatorname{div} x_1$ and $J = (F, x_1^\varphi)$.

We read Definition 12.27.2 and Theorem 12.27.13 in $n \le 4$ variables, with $\mathbb{R}^n_{\ge 0}$ in place of $\mathbb{R}^4_{\ge 0}$. The toric lemmas hold in every dimension (Lemma 12.28.2), and Proposition 12.27.12 and Lemma 12.16.68 hold in dimension at most 4. The referee found no other use of $n = 4$ in the proof of Theorem 12.27.13. The recorded nodes have $n = 3$.

Theorem 12.27.13 needs $k$ algebraically closed. The runs are over $\mathbb{F}_3$. We read every node over an algebraic closure $k$ of $\mathbb{F}_3$, so singular zeros are taken over $k$. Where we use Lemma 12.60.18, its centres depend only on the ideal, so they are stable under the Galois group.

Let $U$ be a regular variety over $k$ of dimension at most 4 with effective divisors $D$ and $G$ with no common component, and put $J = \mathcal{O}_U(-D) + \mathcal{O}_U(-G)$. We say that *$\mathrm{Princ}$ holds on $U$* if the conclusion of Theorem 12.16.14 holds for $(U, J)$: there is a finite sequence of blowups along regular centres, each in the non-invertible locus of the transform of $J$ and in the preimage of $Z = \operatorname{Supp} D \cap \operatorname{Supp} G$, after which $J$ is invertible. A sequence of Lemma 12.16.68 is in *bookkeeping form* if $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. By Lemma 12.16.68, part 5, a sequence in bookkeeping form gives $\mathrm{Princ}$.

For $v \in \mathbb{R}^n_{\ge 0}$ with support $S = \{i : v_i > 0\}$ and a point $\zeta$ of the torus $T = \mathbb{G}_m^n$, let $\pi_v(\zeta) \in \mathbb{A}^n$ be the point with coordinates 0 for $i \in S$ and $\zeta_i$ for $i \notin S$.

The two recorded runs start at $H_0 = z^3 + y^2 + x^3 y + x^6 y$, with $p = 3$, $b = 45$ and the coordinates $x_1, x_2, x_3 = x, y, z$. This is the germ $m^p + a^2 + u^p a + u^{2p} a$ of Example 12.41.8 with $u, a, m = x, y, z$. The run U is the recursion in the coordinates of the nodes, as in Remark 12.45.12. The run T applies a preparation of Problem 12.45.13 at every node of depth 9 and more. We name a node by its run, its depth and the number of terms of its polynomial, as in T-d11/31883. A *chain node* is a node through which the curve $C$ passes. Statements labelled "computed" rest on these runs and on the scripts of the research notes and the referee reports, and we do not prove them.

### The reading of Definition 12.27.2

Definition 12.27.2, part 6, calls a face $\omega$ "for which (b) occurs" exceptional. Every ray carries some singular zero for many $F$, and $\mu$ is linear on every ray. So the reading of this phrase decides which faces count.

**Remark 12.60.1 (the weak reading of "exceptional").** We read part 6 of Definition 12.27.2 as follows: *$\omega$ is exceptional if some pair $(v, q)$ with $v \in \operatorname{relint} \omega$ and $q$ a singular zero of $\operatorname{in}_v F$ on the torus satisfies (b) but not (a).* There are three reasons.

1. The words "for which (b) occurs" refer to the case that (b) is needed.
2. The proof of Proposition 12.27.7 and step 5 of the proof of Theorem 12.27.13 use exceptionality only at zeros that (a) does not cover.
3. The strong reading, in which (b) for any zero makes $\omega$ exceptional, contradicts Lemma 12.27.18, part 4, at $b = 0$. We check this. In case (S) take $F = z^p + (w^2 - y^3)^2 + w^5$ and $x^\gamma = x^a$, in the coordinates $(x, y, w, z)$. Let $k \ge 1$ and $v = (0, 2k, 3k, v_z)$ with $p v_z > 12k$. The terms $w^4$, $w^2 y^3$ and $y^6$ have the weight $12k$, the term $w^5$ has $15k$ and $z^p$ has $p v_z$. So $\operatorname{in}_v F = (w^2 - y^3)^2$. Also $g(v) = 0$, so $\mu = 0$, and $\mu$ is linear on $\omega = \operatorname{cone}(e_y, e_w, e_z)$. Every torus point with $w^2 = y^3$ is a singular zero of $\operatorname{in}_v F$, so (b) holds for it. In the strong reading $\omega$ is exceptional. Its orbit is $\{y = w = z = 0, x \ne 0\}$, and $F$ and all its partial derivatives vanish there, so $B_{\rm exc}$ contains the line $L_1 = \{y = w = z = 0\}$. Lemma 12.27.18, part 4, says $B_{\rm exc} = L_2$, which does not contain $L_1$. In the weak reading these zeros are covered by (a): the direction $w^2/y^3$ has $v \in P$ and the value 1 at them. So $\omega$ is not exceptional.

In the recorded runs exactly one verdict depends on the reading (computed). The off-chain node T-d10/493 is a base case in the weak reading and is not in the strong reading.

Status: proved here, for the three reasons and the check; the last paragraph is computed.

Lean: none.

### Localization

Theorem 12.27.13 is a statement on all of $\mathbb{A}^n$. Its hypotheses (T1') and (T2) see every singular zero on the torus, also those far from the point we care about. A node is a germ, so we need a version that looks only near the point. The key is to know where a point of the toric modification lies in $\mathbb{A}^n$.

**Lemma 12.60.2 (L0).** Let $\Sigma$ be a fan with support $\mathbb{R}^n_{\ge 0}$, let $\tau \in \Sigma$, let $q$ be a point of the orbit $O_\tau$ of $X_\Sigma$, and let $v \in \operatorname{relint} \tau$ be rational. For every torus point $q_c$ with $\lim_{t \to 0} \lambda_v(t) \cdot q_c = q$, the image of $q$ in $\mathbb{A}^n$ is $\pi_v(q_c)$. In particular all such $q_c$ have the same $\pi_v$.

Status: proved here.

Lean: none.

*Proof.* Replace $v$ by a positive integer multiple. This changes neither $\operatorname{relint} \tau$ nor the limit. The map $\mathbb{G}_m \to X_\Sigma$, $t \mapsto \lambda_v(t) \cdot q_c$, extends to $\mathbb{A}^1$ with $0 \mapsto q$, because $v \in \operatorname{relint} \tau$ [CLS, Proposition 3.2.2]. Compose with the toric morphism $X_\Sigma \to \mathbb{A}^n$. The composite is $t \mapsto (t^{v_i} q_{c,i})_i$ on $\mathbb{G}_m$, and this extends to $\mathbb{A}^1$ with the value $\pi_v(q_c)$ at $t = 0$. The target $\mathbb{A}^n$ is separated, so the extension of a map from $\mathbb{A}^1 \setminus \{0\}$ is unique. So the image of $q$ is $\pi_v(q_c)$. $\square$

Lemma 12.27.6 gives a torus representative $q_c$ for each point $q$ that Proposition 12.27.7 treats, and $q_c$ is a singular zero of $\operatorname{in}_v F$. Lemma 12.60.2 tells us where it lies. For the flat form the same holds with one change.

**Lemma 12.60.3 (the flat-form rule).** Fix a direction $(m_0, \Lambda)$, a value $\lambda \in \Lambda$ and $E$ as in Definition 12.27.2, part 5. So $N = P_N \oplus \mathbb{Z} E$, the torus $T$ of $\mathbb{A}^n$ has the coordinates $\chi^{m'}$ with $m' \in E^\perp$ and $b_0$, and the torus $T'$ of $N'$ has the coordinates $\chi^{m'}$ and $\beta = b_0/\lambda - 1$. For $\zeta = (\zeta_P, \beta_0) \in T'$ put $\hat\zeta = (\zeta_P, \lambda) \in T$, that is, $b_0(\hat\zeta) = \lambda$. Let $q'$ be a point of a toric variety of a fan in $N'_{\mathbb{R}}$ of Stage β in the proof of Theorem 12.27.13, in the orbit of a cone $\tau'$, and let $(v, w_\beta) \in \operatorname{relint} \tau'$ with $v \in P \cap \mathbb{R}^n_{\ge 0}$ and $w_\beta > 0$. If $\zeta \in T'$ has $\lim_{t \to 0} \lambda_{(v, w_\beta)}(t) \cdot \zeta = q'$, then the image of $q'$ in $\mathbb{A}^n$ is $\pi_v(\hat\zeta)$.

Status: proved here.

Lean: none.

*Proof.* Scale $(v, w_\beta)$ to an integer vector. Write the exponent of $x_i$ as $e_i = e'_i + c_i m_0$ with $e'_i \in E^\perp$ and $c_i = \langle E, e_i \rangle$, so $x_i = \chi^{e'_i} b_0^{c_i}$. Along $t \mapsto \lambda_{(v, w_\beta)}(t) \cdot \zeta$ we have $\chi^{e'_i} = t^{\langle v, e'_i \rangle} \chi^{e'_i}(\zeta_P)$ and $b_0 = \lambda (1 + t^{w_\beta} \beta_0)$, which tends to $\lambda$ since $w_\beta > 0$. Since $v \in P = m_0^\perp$, $\langle v, e'_i \rangle = \langle v, e_i \rangle = v_i$. So $x_i = t^{v_i} x_i(\hat\zeta) (1 + t^{w_\beta} \beta_0)^{c_i}$, and the limit at $t = 0$ is $\pi_v(\hat\zeta)$. As in Lemma 12.60.2, the extension over $t = 0$ is unique, so this limit is the image of $q'$. $\square$

The point is that $\hat\zeta$ has $b_0 = \lambda$, not $b_0 = \lambda (1 + \beta_0)$. The coordinate $\beta$ tends to 0 along the curve, so the value $\beta_0$ of $\zeta$ plays no role in the image.

**Definition 12.60.4 (relevant zeros).** Let $F$ and $x^\gamma$ on $\mathbb{A}^n$ satisfy (T0), with directions as in Definition 12.27.2, part 4, and let $U \subseteq \mathbb{A}^n$ be open.

1. A singular zero $q$ of $\operatorname{in}_v F$ on $T$ is *$U$-relevant* if $\pi_v(q) \in U$. A singular zero $\zeta \in T'$ of the face of $F^\flat_{j, \lambda}$ at $(v, w_\beta)$ with $w_\beta > 0$ is *$U$-relevant* if $\pi_v(\hat\zeta) \in U$.
2. $(\mathrm{T1'})_U$ and $(\mathrm{T2})_U$ are (T1') and (T2) for the $U$-relevant zeros only.
3. A face $\omega$ of the orthant is *$U$-exceptional* if some $U$-relevant zero $q$ at a weight $v \in \operatorname{relint} \omega$ satisfies (b) and not (a).
4. $B_{\rm exc}^U = U \cap \overline{\bigcup_\omega \operatorname{Sing} V(F) \cap O_\omega}$, where $\omega$ runs over the $U$-exceptional faces.

Lean: none.

The next lemma says which families of zeros can come near 0.

**Lemma 12.60.5 (relevance at 0).** Let $v \in \mathbb{R}^n_{\ge 0}$ have support $S$, let $S^c$ be its complement, and let $W \subseteq T$ be a set of singular zeros of $\operatorname{in}_v F$. Say that $W$ is *relevant at 0* if $0 \in \overline{\pi_v(W)}$.

1. Let $W = \{x^{m_0} = \lambda\}$ be a coset with $m_0 \ne 0$ and $\lambda \in k^*$. If $m_0|_S \ne 0$, then $W$ is relevant at 0. If $m_0|_S = 0$, then $W$ is relevant at 0 if and only if $m_0|_{S^c}$ has entries of both signs.
2. If the coordinates $x_i$, $i \in S^c$, take only finitely many values on $W$, then $W$ is relevant at 0 only if $S^c = \emptyset$.
3. If $|S^c| = 1$, say $S^c = \{i\}$, and $W$ is irreducible and lies in no coset $\{x_i = c\}$, then $W$ is relevant at 0.

Status: proved here.

Lean: none.

*Proof.* 1. Suppose $m_0|_S \ne 0$. Then the character $x^{m_0|_S}$ maps the torus $T_S$ of the coordinates in $S$ onto $k^*$. So for every $y$ in the torus $T_{S^c}$ there is $x_S \in T_S$ with $x_S^{m_0|_S} = \lambda y^{-m_0|_{S^c}}$, and $(x_S, y) \in W$. Hence $\pi_v(W) = \{0\} \times T_{S^c}$, whose closure contains 0. Now suppose $m_0|_S = 0$. Then $\pi_v(W) = \{0\} \times \{y \in T_{S^c} : y^{m_0} = \lambda\}$, and $m_0|_{S^c} \ne 0$. If all entries of $m_0$ are at least 0, then $y^{m_0}$ is a regular function on $\mathbb{A}^{S^c}$. It is $\lambda$ on $\pi_v(W)$, hence on its closure, and it is 0 at the origin, since some entry is positive. So 0 is not in the closure. The case of entries at most 0 is the same with $y^{-m_0}$. If $m_0 = a - b$ with $a, b \ge 0$ nonzero and of disjoint support, put $A = \sum a_i$, $B = \sum b_i$, and $w_i = B$ on the support of $a$, $w_i = A$ on the support of $b$ and $w_i = 1$ elsewhere in $S^c$. Then $\langle w, m_0 \rangle = BA - AB = 0$. Fix $c \in T_{S^c}$ with $c^{m_0} = \lambda$. The points $(t^{w_i} c_i)_i$ lie in the set for $t \ne 0$ and tend to 0.

2. Then $\pi_v(W)$ is a finite set of points with coordinates $0$ on $S$ and nonzero coordinates on $S^c$. It is closed, and it contains 0 only if $S^c = \emptyset$.

3. Here $\pi_v(W) = \{0\} \times x_i(W)$. The function $x_i$ is not constant on the irreducible set $W$, so $x_i(W)$ is an infinite constructible subset of $\mathbb{G}_m$. It is cofinite, and its closure in $\mathbb{A}^1$ contains 0. $\square$

Now the localized theorem. Its proof is the proof of Theorem 12.27.13, with a record of where each hypothesis enters.

**Lemma 12.60.6 (Lemma L, the localized form of Theorem 12.27.13).** Let $k$ be algebraically closed, let $n \le 4$, let $F$ and $x^\gamma$ on $\mathbb{A}^n$ satisfy (T0), with directions that satisfy (T3), and let $U \subseteq \mathbb{A}^n$ be open. Assume $(\mathrm{T1'})_U$ and $(\mathrm{T2})_U$. Then there is a finite sequence of blowups of Lemma 12.16.68 over $U$ for $D|_U$ and $G|_U$, with regular closed centres, such that $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B_{\rm exc}^U$. If $B_{\rm exc}^U = \emptyset$, then $\mathrm{Princ}$ holds on $U$.

Status: proved here, given Theorem 12.27.13 and its proof, Proposition 12.27.12 and Lemma 12.16.68.

Lean: none.

*Proof.* We follow the six steps of the proof of Theorem 12.27.13 and add one.

1. Stage M, the β fans, the sets $S_i$ and $K_l$, and the disjointness of step 3 are built from the Newton data of $F$ and from (T3). They do not involve singular zeros. We keep them on all of $\mathbb{A}^n$.
2. The proof of Proposition 12.27.7, part 1, uses only that $\mu$ is linear on an exceptional face. A $U$-exceptional face has this property, so it is a cone of $\Sigma_M$.
3. (T1') is used only in Proposition 12.27.7, part 2. Its proof treats one point $q \in O_\tau$ at a time, through a torus representative $q_c$, which is a singular zero of $\operatorname{in}_v F$ (Lemma 12.27.6). If $q$ lies over $U$, then $\pi_v(q_c) \in U$ by Lemma 12.60.2, so $q_c$ is $U$-relevant and $(\mathrm{T1'})_U$ applies to it. In case (a) the proof is as before. In case (b) and not (a) the face is $U$-exceptional, and $q$ lies over $\operatorname{Sing} V(F) \cap O_\omega$, so over $B_{\rm exc}^U$.
4. (T2) is used only in Lemma 12.27.11, part 2(a), again one point $q'$ at a time, through a zero $\zeta$ of a face of the flat form. If $q'$ lies over $U$, then $\pi_v(\hat\zeta) \in U$ by Lemma 12.60.3, so $\zeta$ is $U$-relevant and $(\mathrm{T2})_U$ applies.
5. Step 4 patches with Proposition 12.27.12. That proposition holds for every regular quasi-projective variety of dimension at most 4, so for $U$ with the sets $V_l \cap U$ and $K_l \cap U$. Lemma 12.27.8, parts 4 and 5, hold on every open subset of $U_P$.
6. Step 5 proves the regularity of $D_N$ one closed point at a time, by Lemma 12.27.11, part 2(a), and Proposition 12.27.7, part 2. These now apply at every closed point over $U \setminus B_{\rm exc}^U$. Let $\eta$ be a non-closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ over $U \setminus B_{\rm exc}^U$. The closure of $\eta$ meets the open preimage of $U \setminus B_{\rm exc}^U$ in a nonempty open set, which has a closed point $z$. The local ring at $\eta$ is a localization of the local ring at $z$, and a localization of a regular local ring is regular [Mat, Theorem 19.3].
7. Restrict the whole sequence to the preimage of $U$. A restricted centre is an open subset of an irreducible regular closed subscheme, so it is irreducible, regular and closed in the restriction, or empty. Drop the empty ones. Restriction to an open set keeps the formulas of Lemma 12.16.68. If $B_{\rm exc}^U = \emptyset$, the sequence is in bookkeeping form, and Lemma 12.16.68, part 5, gives $\mathrm{Princ}$ on $U$. $\square$

For a node we want $U$ to be a neighbourhood of 0 that removes every zero that stays away from 0. Finiteness makes this possible.

**Corollary 12.60.7 (the germ form).** Let $k$, $n$, $F$, $x^\gamma$ and the directions be as in Lemma 12.60.6. For a face of $\Gamma(F)$ and a support $S$, consider the weights $v$ with support $S$ whose face is the given one, and the irreducible components $W$ of the singular zeros of the face on $T$. Do the same for the finitely many flat forms and their faces, with $\pi_v(\hat\zeta)$ in place of $\pi_v$. Call $F$ a *germ base case at 0* if every component $W$ that is relevant at 0 satisfies (T1'), or (T2), at all its points, and no face is exceptional because of a point of such a $W$. Let $U$ be $\mathbb{A}^n$ minus the union of the sets $\overline{\pi_v(W)}$ over the components $W$ that are not relevant at 0. Then $U$ is an open neighbourhood of 0, and if $F$ is a germ base case at 0, then $\mathrm{Princ}$ holds on $U$.

Status: proved here, given Lemma 12.60.6.

Lean: none.

*Proof.* A Newton polyhedron has finitely many faces, and there are finitely many supports $S$. For a fixed face and support, $\pi_v$ depends only on $S$, so the set $\pi_v(W)$ does not depend on the choice of $v$. Each face has finitely many components of singular zeros, and there are finitely many directions, values $\lambda$ and flat forms. So we remove finitely many closed sets, each missing 0, and $U$ is an open neighbourhood of 0. A $U$-relevant zero lies in a component $W$ with $\pi_v(W) \cap U \ne \emptyset$, so $W$ is relevant at 0. Hence $(\mathrm{T1'})_U$ and $(\mathrm{T2})_U$ hold, no face is $U$-exceptional, and $B_{\rm exc}^U = \emptyset$. Lemma 12.60.6 gives $\mathrm{Princ}$ on $U$. $\square$

The literal theorem cannot serve as a germ invariant. The following example is clean, because it does not change the germ at all.

**Remark 12.60.8 (a far zero changes $B_{\rm exc}$).** Let $p \ne 2$, $n = 3$, $F = y^2 + z^3$ in the coordinates $(x_1, y, z)$, $\gamma = (\varphi, 0, 0)$ with $\varphi \ge 1$, and $u = 1 + x_1$.

1. $F$ has no direction and no exceptional face. Every face of $F$ is $y^2$, $z^3$ or $y^2 + z^3$. The first and the third have $\partial_y = 2y \ne 0$ on the torus, and $z^3$ has no zero there. So (T1) holds and $B_{\rm exc} = \emptyset$.
2. Take $uF$ with no direction and $v = (0, 3, 2)$. Then $\operatorname{in}_v (uF) = uF$, and its singular zeros on the torus are the points with $x_1 = -1$ and $y^2 + z^3 = 0$. On $\omega = \operatorname{cone}(e_2, e_3)$ we have $g = \varphi v_1 = 0$, so $\mu = 0$ is linear. So $\omega$ is exceptional. Its orbit is $\{y = z = 0, x_1 \ne 0\}$, which lies in $\operatorname{Sing} V(uF)$, so $0 \in B_{\rm exc}$. But $u(0) = 1$, so $uF$ and $F$ define the same germ at 0.
3. The direction $(e_1, \{-1\})$ repairs this. The zeros above have $v \in e_1^\perp$ and $x_1 = -1$, so (a) covers them. With $E = e_1$ we get $b_0 = x_1$, $\beta = -x_1 - 1$ and $1 + x_1 = -\beta$, so the flat form is $-\beta (y^2 + z^3)$. Its faces have $\partial_y \ne 0$ or no zero on $T'$, so (T2) holds, and (T3) is empty.
4. In the germ form, the zeros of part 2 have $\pi_v = (-1, 0, 0)$. They are not relevant at 0. So this is not a counterexample to locality for germ base cases.

Status: proved here.

Lean: none.

### Chain nodes in the coordinates of the recursion

The next lemma is the reason why no chain node is a base case in the coordinates of the recursion. The curve $C$ meets the torus, and a whole curve of singular zeros at the weight 0 can be covered only by a direction.

**Lemma 12.60.9 (a curve of singular points in the torus).** Let $F$ and $x^\gamma$ on $\mathbb{A}^n$ satisfy (T0), with $n \le 4$. Let $\Sigma$ be an irreducible closed subset of $\operatorname{Sing} V(F)$, let $T$ be the torus, and assume that $0$ lies in the closure of $\Sigma \cap T$.

1. Fix directions $(m_{0,j}, \Lambda_j)$ as in Definition 12.27.2, part 4. Assume that $\Sigma$ lies in no coset $\{\chi^{m_{0,j}} = \lambda\}$ with $\lambda \in \Lambda_j$. Then the face $\{0\}$ is exceptional and $0 \in B_{\rm exc}$.
2. Let $q$ and $P$ satisfy (H1) of Definition 12.28.1, and assume that $q$ does not divide $F$. Then either (H4) fails, or the face $\{0\}$ is exceptional in the sense of Definition 12.28.1, part 6, and $0 \in B_H$.

Status: proved here.

Lean: none.

*Proof.* 1. At $v = 0$ we have $\operatorname{in}_0 F = F$, and every point of $\Sigma \cap T$ is a singular zero of $F$ on the torus. The weight 0 lies in every $P_j$, so (a) covers a point exactly when it lies in one of the cosets $\{\chi^{m_{0,j}} = \lambda\}$, $\lambda \in \Lambda_j$. There are finitely many such cosets, and $\Sigma$ lies in none of them. So the points of $\Sigma \cap T$ that (a) covers form a proper closed subset of the irreducible set $\Sigma \cap T$. The other points satisfy (b), because $\mu$ is linear on $\{0\}$, and they do not satisfy (a). So $\{0\}$ is exceptional. Then $B_{\rm exc}$ contains the closure of $\operatorname{Sing} V(F) \cap T$, which contains $\Sigma \cap T$, and hence 0.

2. If the lowest power of $s$ in $P$ were $s^a$ with $a \ge 1$, then $F = q^a P'(x, q)$ by (H1), and $q$ would divide $F$. So $P = P_0(x) + s R(x, s)$ with $P_0 \ne 0$. Note that $\operatorname{val}_q(0) = 0$. There are two cases.
   - *$q$ does not vanish on $\Sigma$.* Take $x \in \Sigma \cap T$ with $q(x) \ne 0$, put $\zeta = (x, q(x)) \in \hat T$ and $(v, t) = (0, 0)$. Then $\operatorname{in} P = P$ and $\operatorname{in} L = s - q$, and both vanish at $\zeta$ by (H1). On the kernel of $dL$, that is $ds = dq$, the form $dP$ restricts to $P_x + P_s \, dq = dF(x) = 0$. So $dP$ and $dL$ are dependent at $\zeta$. (H4) then holds at this pair only through the face $\{0\}$, so $\{0\}$ is exceptional. The points of $\Sigma \cap T$ with $q \ne 0$ are dense in $\Sigma \cap T$ and lie in $S_{\rm exc}$, so $0 \in B_H$.
   - *$q$ vanishes on $\Sigma$.* Take $(v, t) = (0, 1)$, so $t > \operatorname{val}_q(0)$. Then $\operatorname{in}_{(0, 1)} P = P_0$ and $\operatorname{in}_{(0, 1)} L = -q$. For $x \in \Sigma \cap T$ and any $s \in k^*$, both vanish at $(x, s)$, since $q(x) = 0$ and $P_0(x) = F(x) = 0$. From $F = P_0 + q R(x, q)$, $dF = 0$ and $q = 0$ on $\Sigma$ we get $dP_0 = -R(x, 0) \, dq$ at $x$. So the two differentials are dependent at a weight with $t > \operatorname{val}_q(v)$, and (H4) fails. $\square$

In part 1 the alternative "(T1') fails" does not occur, because $\mu$ is linear on $\{0\}$ and (b) always holds at $v = 0$. The proof does not use the dimension of $\Sigma$, so it applies to a surface of singular points in a family over a curve, as well as to a curve.

To use Lemma 12.60.9 at a chain node we need to know that $C$ lies in no binomial coset. A search over bounded exponents cannot prove this. The following test is exact.

**Lemma 12.60.10 (the exact coset test).** Let $k$ be a perfect field of characteristic $p > 0$, and let $x(s) = (x_1(s), \dots, x_n(s))$ with $x_i(s) \in k((s))^*$. Put $L = \{m \in \mathbb{Z}^n : x(s)^m \in k^*\}$, the exponents of the binomial cosets that contain the curve. Put $\delta_i = s \, x_i'(s) / x_i(s) \in k[[s]]$ and $K = \{c \in \mathbb{F}_p^n : \sum c_i \delta_i = 0\}$. Let $L_1 = \{m \in \mathbb{Z}^n : m \bmod p \in K\}$.

1. $L$ is saturated: if $pm \in L$, then $m \in L$.
2. $L \subseteq L_1$.
3. For $m \in L_1$ there is a unique $y_m \in k((s))$ with $y_m^p = x(s)^m$, and $m \in L$ if and only if $y_m \in k^*$.
4. Let $b_1, \dots, b_n$ be a basis of $L_1$ and $B$ the matrix with the columns $b_j$. Put $y = (y_{b_1}, \dots, y_{b_n})$. Then $L = B \cdot L(y)$, where $L(y)$ is the lattice of part 1 for the curve $y$.
5. If $K = 0$, then $L = 0$.
6. If the $\delta_i$ are known only modulo $s^N$, the kernel computed from them contains $K$. So if the computed kernel is 0, then $L = 0$.

Status: proved here.

Lean: none.

*Proof.* 1. If $(x^m)^p = c \in k^*$, then $(x^m - c^{1/p})^p = 0$, since $k$ is perfect. Frobenius is injective on $k((s))$, so $x^m = c^{1/p} \in k^*$.

2. If $x^m = c$, then $s \, (x^m)' / x^m = \sum m_i \delta_i = 0$ in $k[[s]]$. This sum depends only on $m$ modulo $p$, so $m \bmod p \in K$.

3. For $m \in L_1$ we have $\sum m_i \delta_i = 0$, so $(x^m)' = 0$. A Laurent series with derivative 0 has only exponents divisible by $p$. So $x^m = \sum a_i s^{pi}$, and $y_m = \sum a_i^{1/p} s^i$ is a $p$-th root. It is unique because Frobenius is injective. If $y_m = c$, then $x^m = c^p \in k^*$. Conversely, if $x^m = c$, then $y_m^p = c$, and $y_m = c^{1/p}$ as in part 1.

4. $L_1$ contains $p \mathbb{Z}^n$, so it has rank $n$. For $m = Bc$ we have $x^m = \prod (x^{b_j})^{c_j}$, so $y_m = \prod y_{b_j}^{c_j}$ by uniqueness of $p$-th roots. By parts 2 and 3, $m \in L$ if and only if $y^c \in k^*$, that is, $c \in L(y)$.

5. If $K = 0$, then $L \subseteq L_1 = p \mathbb{Z}^n$. Each $m \in L$ is $pm'$, and $m' \in L$ by part 1. So $L = pL$. A finitely generated free abelian group with $L = pL$ is 0.

6. A relation that holds for the full series holds modulo $s^N$. $\square$

The test runs by descent. Compute $K$. If $K = 0$, then $L = 0$. Otherwise pass to the curve $y$ of part 4 and repeat. Over $\mathbb{F}_3$ the cube root in part 3 is easy to read off: the cube root of $\sum a_i s^{3i}$ is $\sum a_i s^i$, because $a^3 = a$ for $a \in \mathbb{F}_3$.

**Example 12.60.11 (no coset at the chain nodes of depth 3 to 12).** The referee ran the test of Lemma 12.60.10 on the curve $C$ at every chain node, at the precision of 300 coefficients (computed). The stored precision is 383 to 580 coefficients.

| Run | Depths | Result |
|---|---|---|
| U | 0, 1, 2 | the kernel has dimension 1 at every level until the precision runs out, consistent with the relations $(0, 2, -3)$, $(3, -1, 0)$ and $(2, 1, -3)$ |
| U | 3, 4, 5, 6 | $L = 0$: the kernel is 0 at level 1 |
| U | 7 to 12 | $L = 0$: the kernel is 0 at level 0 |
| T | 8 to 11 | $L = 0$ |

So, given the computed series, $C$ lies in no binomial coset at any chain node of depth 3 to 12. At a chain node, $C$ meets the torus of the node. By Lemma 12.60.9, part 1, with $\Sigma$ a component of $\operatorname{Sing} V(F)$ that contains $C$, no choice of directions gives (T1') with $0 \notin B_{\rm exc}$ there. By part 2, Theorem 12.28.10 gives no base case there for any $q$ that does not divide $F$. At depths 0 to 2 the direction that covers $C$ is forced, and (T2) fails for it at a weight with full support (computed).

Status: computed; the consequences are proved here, given the computation.

Lean: none.

### Release

The way out is to change coordinates so that $C$ leaves the torus. At a node with $r = 2$ this is impossible as Section 12.45 stands.

**Remark 12.60.12 (toric coordinates of weight 0 are never moved).** Definition 12.45.1 calls $x_1, \dots, x_r$ toric and the others free. A preparation of Problem 12.45.13 changes only free coordinates. Nothing in Section 12.45 treats a toric coordinate with $\varphi_j = 0$ differently from one with $\varphi_j > 0$. A child of a step has all its $k$ coordinates toric, and some of the weights $\varphi(\rho_i)$ can be 0. So a toric coordinate of weight 0 is never moved.

This blocks the axis preparation. Let $n = 3$, $r = 2$, and let $C$ be a singular curve through 0 that meets the torus. A preparation changes only $x_3$. Both $x_1$ and $x_2$ are nonzero on $C$, so after any preparation $C$ lies in at most one coordinate hyperplane, the one of the new $x_3$. A coordinate axis lies in two coordinate hyperplanes. So no preparation makes $C$ a coordinate axis, and Proposition 12.52.3 has no analogue at such a node. In the recorded runs the chain node has $r = 2$ at depths 2, 4, 6, 7 and 8, and one of its two toric coordinates has the weight 0 (computed).

Status: proved here, by reading Definition 12.45.1 and Problem 12.45.13; the last sentence is computed.

Lean: none.

**Definition 12.60.13 (release).** Let $(H, r, \varphi)$ be a node and let $j \le r$ with $\varphi_j = 0$. The *release* of $x_j$ is the node $(H, r - 1, \varphi')$, where the coordinates are renumbered so that $x_j$ comes last among the free ones, and $\varphi'$ is $\varphi$ with the entry $\varphi_j$ removed. Release is allowed only when $\varphi_j = 0$. It is a choice made at one node. A child of a step has all its coordinates toric again, and a coordinate of the child is released only if its weight is 0.

Lean: none.

**Proposition 12.60.14 (what release keeps).** Let $(H, r - 1, \varphi')$ be the release of $x_j$ at the node $(H, r, \varphi)$.

1. $\varphi'(w) = \varphi(w)$ for every $w$, because the removed term is $0 \cdot w_j$.
2. The steps (R0), (R1) and (R2) and the children of Definition 12.45.1 are the same at both nodes, because a step already treats the free coordinates as coordinates of the orthant.
3. $G = \sum_{\varphi_i > 0} \varphi_i \operatorname{div} x_i$ is the same, so "$C$ is not in $G$" and $\Psi_C$ of Definition 12.45.3 are the same. Theorem 12.45.5 holds at the released node, with the equality clause of part 2, since $\varphi_j = 0$.
4. A preparation of the released node may move $x_j$, by $x'_j = x_j - f_j$ with $f_j$ a series in the remaining toric coordinates. It fixes every $x_i$ with $\varphi_i > 0$, so it fixes $G$, and it carries $D$ and $J$ to the transformed divisor and ideal. In a run, the divisor $\{x_j = 0\}$ is the strict transform of an exceptional divisor $E_j$ with $v_j(G) = v_j(D)$, so by Lemma 12.16.68, part 4, it is a component of neither $D_i$ nor $G_i$.

Status: proved here, by reading Definitions 12.45.1 and 12.45.3, Theorem 12.45.5 and Lemma 12.16.68.

Lean: none.

*Proof.* Parts 1 and 3 are direct from the definitions, since the coordinates with $\varphi_i > 0$ are toric at both nodes. For part 2, the cone $\tau$ of a step is spanned by vectors in $\mathbb{Z}^n_{\ge 0}$ with all $n$ entries, and (R0) to (R2) are conditions on $\tau$, $M$ and the values of $\varphi$, which part 1 leaves unchanged. For part 4, a change of coordinates that fixes the equations of the components of $G$ is an automorphism of the pair. The coefficient of $E_j$ in $G - D$ is $\varphi_j = 0$, and part 4 of Lemma 12.16.68 gives the last claim. $\square$

**Remark 12.60.15 (what release costs).** Release is a trade-off and not a pure gain.

1. A toric coordinate can be an argument of the series $f_i$ of a preparation. A released coordinate is free, so it can no longer be an argument of the $f_i$ of the other free coordinates under Problem 12.45.13.
2. After $x_j$ is moved, $E_j$ is no longer a coordinate hyperplane of the prepared chart. This does not affect $(D, G)$ by Proposition 12.60.14, part 4. But Sections 12.27 and 12.45 speak of the coordinate hyperplanes, and a reader must keep this in mind.
3. (H') is a condition on the coordinates: $x_i(s) \ne 0$ for every $i$. After a preparation that makes $C$ an axis, $x_2(s) = x_3(s) = 0$, so (H') *fails*. This agrees with Proposition 12.52.2. So Theorem 12.45.5 must be applied before the axis preparation, in the coordinates of the unprepared run, where $C$ satisfies (H').
4. After release, the chain nodes with $r = 2$ and a toric coordinate of weight 0 have $r = 1$. If the remaining toric coordinate has the order 1 along $C$, Proposition 12.52.3, part 2, applies, and Remark 12.60.12 is no longer an obstruction.

Status: proved here.

Lean: none.

### Changes of coordinates near the toric divisor

After the preparation the coordinates are power series in $x_1$. The theorems of the handbook are for polynomials on $\mathbb{A}^n$. The next three lemmas move the conclusion across this gap. We work at $r = 1$, with $J = (F, x_1^\varphi)$.

**Lemma 12.60.16 (F1, dependence on $F$).** Let $F_1$ and $F_2 = F_1 + x_1^a g$ be polynomials not divisible by $x_1$, with $a \ge 1$ and $g$ a polynomial, and let $G = \varphi \operatorname{div} x_1$ with $\varphi \ge 1$.

1. If $a \ge \varphi$, then $(F_1, x_1^\varphi) = (F_2, x_1^\varphi)$. So $\mathrm{Princ}$ for $(F, \varphi)$ on $U$ depends only on $F$ modulo $x_1^\varphi$, and on $F$ only up to a unit.
2. If $a \ge \varphi + 1$, then every sequence of Lemma 12.16.68 for $(\operatorname{div} F_1, G)$ is a sequence of Lemma 12.16.68 for $(\operatorname{div} F_2, G)$ with the same numbers $m_i$. At the end, $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ is the same for both, and $D_N$ is regular there for one if and only if it is for the other.

Part 2 fails for $a = \varphi$. Take $F_1 = y^2$, $F_2 = y^2 + x_1$ and $\varphi = 1$. Then $(y^2, x_1) = (y^2 + x_1, x_1)$, but $\operatorname{div} F_2$ is regular at 0 and $\operatorname{div} F_1$ is not, so with $N = 0$ the bookkeeping form holds for $F_2$ and fails for $F_1$.

Status: proved here.

Lean: none.

*Proof.* Part 1 is clear, since $x_1^a g \in (x_1^\varphi)$.

2. Write $D^{(l)} = \operatorname{div} F_l$. We prove by induction on $i$ that the numbers $m_0, \dots, m_{i-1}$ agree and that, near each point of $U_i$, there are local equations $e$ of $M_i$, $g_i$ of $G_i$ and $f^{(l)}$ of $D^{(l)}_i$ with
$$\rho_i^* F_l = e f^{(l)}, \qquad \rho_i^* x_1^\varphi = e g_i, \qquad f^{(2)} = f^{(1)} + \varepsilon, \qquad \varepsilon = g_i \, (\rho_i^* x_1)^{a - \varphi} \, \rho_i^* g.$$
If the $m$'s agree up to $i$, then $M_i$ is the same for both, and the formula for $\varepsilon$ follows from $\rho_i^* (x_1^a g) = e \, g_i \, (\rho_i^* x_1)^{a - \varphi} \rho_i^* g$. The divisor $G_i = \rho_i^* G - M_i$ is effective, so $g_i$ is regular, and $\operatorname{Supp} G_i \subseteq \rho_i^{-1}(\operatorname{Supp} G)$, so $\rho_i^* x_1$ vanishes on $\operatorname{Supp} G_i$. The centre $C_i$ lies in $\operatorname{Supp} G_i$ and $a - \varphi \ge 1$, so
$$\operatorname{ord}_{C_i} \varepsilon \ge \operatorname{ord}_{C_i} G_i + 1 \ge m_i + 1.$$
Let $o_1$, $o_2$ and $o_G$ be the orders along $C_i$ of $f^{(1)}$, $f^{(2)}$ and $g_i$. If $o_1 \le o_G$, then $o_1 < \operatorname{ord} \varepsilon$, so $o_2 = o_1$. If $o_1 > o_G$, then $o_2 \ge \min(o_1, \operatorname{ord} \varepsilon) > o_G$. In both cases $\min(o_2, o_G) = \min(o_1, o_G)$. So $m_i$ is the same for both, and $C_i \subseteq \operatorname{Supp} D^{(2)}_i$ since $m_i \ge 1$. This completes the induction. At the end, let $u \in \operatorname{Supp} G_N$. Then $g_N(u) = 0$ and $\rho_N^* x_1 (u) = 0$, so $\varepsilon \in \mathfrak{m}_u^2$. Hence $f^{(1)}(u) = 0$ if and only if $f^{(2)}(u) = 0$, and $f^{(1)} \in \mathfrak{m}_u^2$ if and only if $f^{(2)} \in \mathfrak{m}_u^2$. A divisor is regular at a point of its support if and only if its local equation is not in $\mathfrak{m}_u^2$. $\square$

Now the changes of coordinates. Completing the square uses another free coordinate, so it is not a preparation of Problem 12.45.13. We name the moves we allow.

**Lemma 12.60.17 (F2, truncated moves).** An *elementary move* is a change $x_j \mapsto x_j + s_j$ of one free coordinate with $s_j \in k[[x_1]][x_2, \dots, x_n]$, $s_j$ independent of $x_j$ and $s_j(0) = 0$. Let $\Phi$ be a composite of elementary moves. For $a \ge 1$ let $\Phi_a$ be the composite of the moves with every coefficient series truncated at $x_1$-degree less than $a$, and let $T_a$ truncate an element of $k[[x_1]][x_2, \dots, x_n]$ at $x_1$-degree less than $a$. Let $F$ be a polynomial not divisible by $x_1$.

1. $\Phi_a$ is a polynomial automorphism of $\mathbb{A}^n$ that fixes 0 and $x_1$.
2. If $a \ge \varphi$, then $(T_a(\Phi^* F), x_1^\varphi) = \Phi_a^* (F, x_1^\varphi)$. If $T_a(\Phi^* F)$ is a germ base case at 0 with $x^\gamma = x_1^\varphi$, then $\mathrm{Princ}$ holds for $(F, x_1^\varphi)$ on a Zariski neighbourhood of 0.
3. If $a \ge \varphi + 1$ and $T_a(\Phi^* F)$ is a germ base case at 0, then the sequence of Lemma 12.60.6 for $T_a(\Phi^* F)$ gives, through $\Phi_a$, a sequence in bookkeeping form for $(\operatorname{div} F, G)$ near 0.

Status: proved here, given Corollary 12.60.7.

Lean: none.

*Proof.* 1. A truncated move $x_j \mapsto x_j + s_j^{(a)}$ has $s_j^{(a)}$ polynomial, independent of $x_j$ and zero at 0. Its inverse is $x_j \mapsto x_j - s_j^{(a)}$. So it is an automorphism of $\mathbb{A}^n$ that fixes 0 and $x_1$, and so is the composite.

2. Each move fixes $x_1$, so it maps the ideal $(x_1^a)$ into itself. A move and its truncation agree modulo $x_1^a$ on the coordinates, hence on every element. By induction on the number of moves, $\Phi^* F \equiv \Phi_a^* F \pmod{x_1^a}$. Also $T_a(\Phi^* F) \equiv \Phi^* F \pmod{x_1^a}$. So $T_a(\Phi^* F) - \Phi_a^* F$ is a polynomial in $x_1^a k[[x_1]][x_2, \dots, x_n]$, hence in $x_1^a k[x] \subseteq (x_1^\varphi)$. Since $\Phi_a$ fixes $x_1$, $\Phi_a^* (F, x_1^\varphi) = (\Phi_a^* F, x_1^\varphi) = (T_a(\Phi^* F), x_1^\varphi)$. By Corollary 12.60.7, $\mathrm{Princ}$ holds for this ideal on an open $U' \ni 0$. The automorphism $\Phi_a$ carries regular centres to regular centres and non-invertible loci to non-invertible loci. So $\mathrm{Princ}$ holds for $(F, x_1^\varphi)$ on $\Phi_a(U')$, which contains 0.

3. Now $T_a(\Phi^* F)$ and $\Phi_a^* F$ differ by $x_1^a g$ with $a \ge \varphi + 1$. Lemma 12.60.16, part 2, transfers the sequence in bookkeeping form from $\operatorname{div} T_a(\Phi^* F)$ to $\operatorname{div} \Phi_a^* F$, and $\Phi_a$ carries it to $\operatorname{div} F$. $\square$

The order of operations matters. We truncate *after* the substitution. The theorem is never applied to $\Phi_a^* F$, the substitution of the truncated move. At the prepared depth 9 node, each single move $x_2 \mapsto x_2 + x_1^k x_3$ with $k = 1, \dots, 6$ removes the current degenerate square edge and creates a new relevant one with $m_0 = (k + 1, -1, 1)$ at $w = (1, 3k + 4, 2k + 3)$ (computed). If the series of the completion is truncated at any order, a relevant degenerate edge remains at a weight of about that size. These edges lie at $x_1$-order at least $a$, and $T_a$ removes them. For the base cases of Example 12.60.29 we take $a = \max(\varphi, m) + 1$, which serves both part 3 and Lemma 12.60.26.

Some nodes need a coordinate that is not polynomial in the free variables. For these we do not use the toric theorem at all.

**Lemma 12.60.18 (F3, monomial completion).** Let $X = \mathbb{A}^n$ with $n \le 4$, let $F$ be a polynomial not divisible by $x_1$, and let $D = \operatorname{div} F$, $G = \varphi \operatorname{div} x_1$ and $J = (F, x_1^\varphi)$. Let $\hat{\mathcal{O}} = \hat{\mathcal{O}}_{X, 0}$, and assume that $J \hat{\mathcal{O}}$ is a monomial ideal in $u_1, u_2$, where $(u_1, u_2)$ is part of a regular system of parameters of $\hat{\mathcal{O}}$. Then there is a Zariski neighbourhood $U$ of 0 and a sequence of Lemma 12.16.68 on $U$ for $(D|_U, G|_U)$ with $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N = \emptyset$. In particular $\mathrm{Princ}$ holds on $U$. The sequence depends only on $J$.

Status: proved here, given standard facts.

Lean: none.

*Proof.* 1. *The algorithm.* On a regular integral scheme a nonzero ideal $J$ is torsion free of rank 1, so $\operatorname{Fitt}_0(J) = 0$, and $J$ is invertible at $x$ if and only if $\operatorname{Fitt}_1(J)_x = \mathcal{O}_x$, that is, $J_x$ is generated by one element [Stacks, Section on Fitting ideals]. Let $W = V(\operatorname{Fitt}_1(J))_{\rm red}$ be the reduced non-invertible locus. Blow up $W$, replace $J$ by its pullback, and repeat. This sequence is well defined, whether $W$ is regular or not, and it depends only on $J$.

2. *It commutes with completion.* Let $S = \operatorname{Spec} \hat{\mathcal{O}} \to X$. This morphism is flat, and it is regular because $X$ is excellent [Mat, Section 32]. Fitting ideals commute with base change. A reduced scheme stays reduced under a regular base change [Mat, Theorem 23.9]. So $W \times_X S$ is the reduced non-invertible locus of $J \mathcal{O}_S$. Blowups commute with flat base change [Stacks, Tag 0805]. Base changes of regular morphisms are regular. By induction, the base change to $S$ of the $i$-th stage of the algorithm on $X$ is the $i$-th stage of the algorithm on $(S, J \mathcal{O}_S)$.

3. *The formal sequence.* On $S$ the ideal is monomial in $u_1, u_2$, and the other parameters play no role. The map $S \to \operatorname{Spec} k[u_1, u_2]$ is flat, so by Tag 0805 again the algorithm on $S$ is the pullback of a toric algorithm on $\mathbb{A}^2$. Along a stratum of codimension 1 a monomial ideal is principal. So the non-invertible locus is a union of strata $\{e = e' = 0\}$ of codimension 2, where $e$ and $e'$ are local equations of two components of a simple normal crossings divisor. Such a stratum is regular, and its blowup is the star subdivision of a two-dimensional cone at the sum of its rays. The order function of the ideal is piecewise linear on $\mathbb{R}^2_{\ge 0}$ with finitely many break rays. A cone with no break ray in its interior gives a principal ideal. Each round inserts the mediant of each cone that contains a break ray in its interior, which is one step down the Stern-Brocot tree towards that ray. Every primitive vector is reached after finitely many steps, so the algorithm stops, with regular centres.

4. *Descent.* Let $C_i$ be a centre of the algorithm on $X$ and $z \in C_i$ a point over 0. The fibre of $S \to X$ over 0 is one point, so there is a point $z'$ of $C_i \times_X S$ over $z$. The local map $\mathcal{O}_{C_i, z} \to \mathcal{O}_{C_i \times_X S, z'}$ is flat, and its target is regular by step 3. Regularity descends along flat local maps [Mat, Theorem 23.7]. So $C_i$ is regular at every point over 0. After the last step $J$ is invertible at every point over 0, because $\operatorname{Fitt}_1$ commutes with base change and the unit ideal descends along faithfully flat local maps.

5. *Shrinking.* The set of points where a centre is not regular and the final non-invertible locus are closed. Their images in $X$ are closed because blowups are proper, and they miss 0. Let $U$ be the complement. On $U$ every centre $C_i$ is regular. A regular closed subscheme has disjoint irreducible components, so we blow them up one at a time. By Lemma 12.16.68, part 3, and induction, the non-invertible locus at each stage is $\operatorname{Supp} D_i \cap \operatorname{Supp} G_i$, so each component is a centre of Lemma 12.16.68. The sequence ends with $J$ invertible, that is, $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N = \emptyset$. $\square$

Since the algorithm depends only on $J$, the outputs of Lemma 12.60.18 on two open sets agree on their overlap, and they glue. It is also why its centres are defined over $\mathbb{F}_3$ when $J$ is.

**Corollary 12.60.19 (F3').** In the setting of Lemma 12.60.18, assume $F = U (Y^2 + R)$ in $\hat{\mathcal{O}}$, with $U$ a unit, $(x_1, Y)$ part of a regular system of parameters, and $R \in (x_1^\varphi)$. Then $J \hat{\mathcal{O}} = (Y^2, x_1^\varphi)$, and the conclusion of Lemma 12.60.18 holds near 0.

Status: proved here, given standard facts.

Lean: none.

*Proof.* $J \hat{\mathcal{O}} = (Y^2 + R, x_1^\varphi) = (Y^2, x_1^\varphi)$, since $R \in (x_1^\varphi)$. Apply Lemma 12.60.18 with $u_1 = x_1$ and $u_2 = Y$. $\square$

**Remark 12.60.20 (regions of Lemma 12.60.18 do not patch with toric regions).** Lemma 12.60.18 gives a sequence near 0. Its first centre is the curve $\{x_1 = Y = 0\}$, which passes through 0 and leaves every small neighbourhood of 0. Proposition 12.27.12 needs closed sets $K_l$ with $V_l \cap K_{l'} = \emptyset$ for $l \ne l'$, and here no such $K_l$ is available as it stands. So we do not claim that a region of Lemma 12.60.18 patches with a region treated by Lemma 12.60.6 or 12.60.17. This is caveat (iii) of Remark 12.52.1.

Status: proved here.

Lean: none.

### The normal form at r = 1

At a chain node with $r = 1$ the curve $C$ is the $x_1$-axis after the axis preparation of Proposition 12.52.3, which needs $\operatorname{ord}_s x_1(C) = 1$. This order is 1 at every chain node with $r = 1$ (computed). We now show that completing the square brings the node into the form $Y^2 + R$.

For a power series $F \in k[[x_1, x_2, x_3]]$, let $K$ be an algebraic closure of $k((x_1))$. We view $F$ in $K[[x_2, x_3]]$. We say that $F$ has the *transversal type* $y^2 + z^p$ along the $x_1$-axis if a $K$-automorphism of $K[[x_2, x_3]]$ and a unit carry $F$ to $y^2 + z^p$.

**Proposition 12.60.21 (the normal form at $r = 1$).** Let $p \ne 2$ and let $(F, 1, (\varphi))$ be a node with $n = 3$, $\varphi > 0$ and $F \in k[[x_1, x_2, x_3]]$. Assume:

- $F$, $\partial F / \partial x_2$ and $\partial F / \partial x_3$ vanish on the $x_1$-axis;
- $\operatorname{ord}_0 F = 2$;
- $F$ has the transversal type $y^2 + z^p$ along the $x_1$-axis.

Then there are an elementary move of the form $y' = y + c(x_1) z$, where $\{y, z\} = \{x_2, x_3\}$, a Weierstrass preparation and a change $Y = y' + B/2$ with $B \in k[[x_1, z]]$, such that
$$F = U \cdot (Y^2 + R), \qquad R \in k[[x_1, z]], \qquad R \in (z^p),$$
with $U$ a unit and the coefficient of $z^p$ in $R$ equal to $x_1^m \cdot \text{unit}(x_1)$ for some $m \ge 0$. The $x_1$-axis is $\{Y = z = 0\}$.

At the chain nodes with $r = 1$ the hypotheses hold after the axis preparation. The transversal type is inherited from the root by Remark 12.45.11: the charts are isomorphisms over the open set where all coordinates are units, and by (H') the generic point of $C$ lies there. (H') holds at every chain node of the unprepared run (computed). The axis preparation is an automorphism.

Status: proved here; its use at the chain nodes rests on the computed (H') and the computed order 1.

Lean: none.

*Proof.* 1. Write $F = F_0(x_1) + F_2(x_1) x_2 + F_3(x_1) x_3 + F'$ with $F' \in (x_2, x_3)^2$. Restricting $F$, $\partial_2 F$ and $\partial_3 F$ to the axis gives $F_0 = F_2 = F_3 = 0$. So $F \in (x_2, x_3)^2$. This holds in every characteristic.

2. Let $a x_2^2 + b x_2 x_3 + c x_3^2$, with $a, b, c \in k[[x_1]]$, be the part of $F$ of degree exactly 2 in $(x_2, x_3)$. Over $K$ the germ has order 2, and an automorphism and a unit change its quadratic part by a linear map and a constant. The quadratic part of $y^2 + z^p$ has rank 1. So the form has rank 1 over $K$, and since $p \ne 2$ this means $b^2 = 4ac$ in $k[[x_1]]$.

3. Since $\operatorname{ord}_0 F = 2$ and $F \in (x_2, x_3)^2$, one of $a(0)$, $b(0)$, $c(0)$ is nonzero. If $b(0) \ne 0$, then $4 a(0) c(0) = b(0)^2 \ne 0$. So $a$ or $c$ is a unit. Call that variable $y$ and the other $z$, and say $a$ is the unit.

4. Put $y' = y + (b / 2a) z$. This is an elementary move with $s \in k[[x_1]] \cdot z$, and $a y^2 + b y z + c z^2 = a y'^2$. Still $F \in (y', z)^2$.

5. $F(0, y', 0) = a(0) y'^2 + \dots$, so Weierstrass preparation in $y'$ gives $F = U \cdot (y'^2 + B y' + C')$ with $B, C' \in k[[x_1, z]]$. Setting $z = 0$, the element $F(x_1, y', 0)$ lies in $(y'^2)$, and by the uniqueness in Weierstrass preparation $B(x_1, 0) = C'(x_1, 0) = 0$. Setting $y' = 0$, $U(x_1, 0, z) C'(x_1, z) \in (z^2)$, so $C' \in (z^2)$.

6. Put $Y = y' + B/2$. Then $F = U \cdot (Y^2 + R)$ with $R = C' - B^2/4 \in (z^2)$, and the axis is still $\{Y = z = 0\}$.

7. Write $R = \sum_k R_k(x_1) z^k$. Over $K$ the germ is $Y^2 + R$. If $e = \operatorname{ord}_z R$ is finite, then $R = z^e w$ with $w$ a unit of $K[[z]]$, and the change $Y = w^{1/2} Y'$ gives $w \cdot (Y'^2 + z^e)$. The square root exists because $p \ne 2$. The curve $Y^2 + z^e$ is irreducible with $\delta$-invariant $(e - 1)/2$ for $e$ odd, and has two smooth branches with intersection number $e/2$ for $e$ even. If $R = 0$ the germ is not reduced. So $e$ is an invariant of the germ, and the transversal type gives $e = p$. Hence $R_k = 0$ for $k < p$ and $R_p \ne 0$, that is, $R_p = x_1^m \cdot \text{unit}$. $\square$

The conclusion does not say that $R = x_1^m z^p \cdot \text{unit}$, that is, that the Newton polygon of $R$ has the single vertex $(p, m)$.

**Example 12.60.22 (two vertices).** Let $p = 3$ and $F = Y^2 + x_1^5 z^3 + z^4$ in the coordinates $(x_1, Y, z)$. Then $\partial_Y F = 2Y$, $\partial_z F = z^3$ and $\partial_{x_1} F = 2 x_1^4 z^3$. The ideal $(F, \partial F)$ has the Gröbner basis $[Y, z^3]$, so $\operatorname{Sing} V(F)$ is the $x_1$-axis, and $\operatorname{ord}_0 F = 2$. Over $K$ the germ is $Y^2 + z^3 (x_1^5 + z)$, and $x_1^5 + z$ is a unit of $K[[z]]$, so the transversal type is $y^2 + z^3$. The Newton polygon of $R = x_1^5 z^3 + z^4$, with the points (exponent of $z$, exponent of $x_1$), has the two vertices $(3, 5)$ and $(4, 0)$. So a single vertex does not follow from the hypotheses of Proposition 12.60.21. We do not know whether such an $R$ occurs at a node of the recursion. The steps of Definition 12.45.1 are toric charts and not blowups adapted to the hypersurface $\{Y = 0\}$, so nothing carries the shape of $R$ from a node to its child.

Status: proved here; the Gröbner basis was checked over $\mathbb{F}_3$.

Lean: none.

**Remark 12.60.23 (order 2 in general).** Let $(F, r, \varphi)$ be any node with $p \ne 2$ and $\operatorname{ord}_0 F = 2$, and assume that the quadratic part $q$ of $F$ does not vanish on the span of the free coordinates. Since $p \ne 2$, a quadratic form that vanishes on every vector has polar form 0 and is 0. So there is a vector $v$ in that span with $q(v) \ne 0$. After a linear change of the free coordinates, $q(e_s) \ne 0$ for a free $x_s$. Weierstrass preparation in $x_s$ and the change $x'_s = x_s + B/2$, with $B$ in the other variables, give $F = U \cdot (x_s^2 + R)$ with $R$ independent of $x_s$. The linear change uses other free coordinates, which Problem 12.45.13 does not allow. If $q$ vanishes on the free span, there is no such normal form at 0. This happens at the chain nodes with $r = 2$ of depths 2, 4, 6 and 8: there the part of lowest order is $\text{unit} \cdot x_t x_f^2$, with $x_t$ the toric coordinate of positive weight and $x_f$ the free one, and $\operatorname{ord}_0 F = 3$ (computed).

Status: proved here, except the last sentence, which is computed.

Lean: none.

In the form $Y^2 + R$ the test of faces is a test on the polygon of $R$ alone.

**Lemma 12.60.24 (the faces of $Y^2 + R$).** Let $p \ne 2$, $F = Y^2 + R(x_1, z)$ in the coordinates $(x_1, Y, z)$, and $v \in \mathbb{R}^3_{> 0}$.

1. If $\operatorname{in}_v F$ contains $Y^2$, then it has no singular zero on the torus.
2. Otherwise $\operatorname{in}_v F$ is the face of the Newton polygon of $R$ at $(v_1, v_3)$. A vertex has no zero on the torus. An edge gives $x^\nu e(w)$, where $w$ is the primitive monomial of the edge and $e$ is a polynomial with $e(0) \ne 0$ whose degree is the lattice length $\ell$ of the edge. The edge has a singular zero on the torus if and only if $e$ has a repeated root.
3. A binomial edge $e = \alpha w^\ell + \beta$ with $p \mid \ell$ always has a singular zero, because $e$ is a $p$-th power.

Status: proved here.

Lean: none.

*Proof.* 1. Then $\operatorname{in}_v F$ is $Y^2$ or $Y^2 + \operatorname{in} R$, and $\partial_Y \operatorname{in}_v F = 2Y \ne 0$ on the torus.

2. A vertex is a monomial. For an edge, choose torus coordinates $(t, w, Y)$ in which $w$ is the primitive monomial of the edge. Then $\operatorname{in}_v F = t^c e(w)$. At a zero, $e(w_0) = 0$, and $d(t^c e(w)) = t^c e'(w_0) \, dw$ there. Since $dw \ne 0$ on the torus, the zero is singular if and only if $e'(w_0) = 0$, that is, $w_0$ is a repeated root.

3. $\alpha w^\ell + \beta = (\alpha^{1/p} w^{\ell/p} + \beta^{1/p})^p$, and every root of a $p$-th power is repeated. $\square$

**Proposition 12.60.25 (canonicity of $R$).** In the setting of Proposition 12.60.21, put $A = k[[x_1, z]]$.

1. $\hat{\mathcal{O}}/(F)$ is free over $A$ with the basis $1, Y$, and the discriminant of this quadratic algebra is $-4R$ up to the square of a unit of $A$. So $R$ is determined up to a unit by $F$ and the subring $A$.
2. The Newton polygon of $R$ with respect to $(x_1, z)$ does not change under $z \mapsto z \cdot w$ and $x_1 \mapsto x_1 \cdot w'$ with $w, w'$ units of $A$. The coordinate $x_1$ is determined up to a unit, as the equation of $\operatorname{Supp} G$.

Whether the polygon is independent of the choice of the projection, that is, of $z$ modulo $Y$, is open.

Status: proved here, for parts 1 and 2; the independence of the projection is open.

Lean: none.

*Proof.* 1. By Weierstrass division, $\hat{\mathcal{O}}/(F) = A[[Y]]/(Y^2 + R) = A[Y]/(Y^2 + R)$, free with the basis $1, Y$. In this basis the trace form has the matrix $\begin{pmatrix} 2 & 0 \\ 0 & -2R \end{pmatrix}$, since $\operatorname{Tr}(Y) = 0$ and $\operatorname{Tr}(Y^2) = \operatorname{Tr}(-R) = -2R$. Its determinant is $-4R$. A change of basis multiplies the determinant by the square of a unit of $A$.

2. Multiplying $R$ by a unit does not change its Newton polygon. The substitution carries $x_1^i z^k$ to $x_1^i z^k w'^i w^k$, which has the same polygon. $\square$

The next lemma is the base case we use. Its polyhedron is that of $Y^2 + x_1^m z^d$.

**Lemma 12.60.26 (the polyhedron $\Gamma_0$).** Let $p \ne 2$, let $d \ge 3$ be odd and $m \ge 0$, and put $\Gamma_0 = \operatorname{conv}\{(0, 2, 0), (m, 0, d)\} + \mathbb{R}^3_{\ge 0}$ in the coordinates $(x_1, y, z)$. Let $P$ be a polynomial with $\Gamma(P) = \Gamma_0$, with the coefficient $c_2 \ne 0$ of $y^2$ and $c_d \ne 0$ of $x_1^m z^d$. Then for every $\varphi \ge 1$, $P$ with $x^\gamma = x_1^\varphi$ is a germ base case at 0 with no direction. So $\mathrm{Princ}$ holds for $(P, x_1^\varphi)$ on a Zariski neighbourhood of 0.

Status: proved here; the conclusion on $\mathrm{Princ}$ is proved given Corollary 12.60.7.

Lean: none.

We use four facts about $\Gamma_0$. A point lies in $\Gamma_0$ if and only if $i \ge (1 - t) m$, $j \ge 2t$ and $l \ge (1 - t) d$ for some $t \in [0, 1]$. So:

- $(i, 1, l) \in \Gamma_0$ if and only if $i \ge m/2$ and $l \ge d/2$;
- $(i, 0, l) \in \Gamma_0$ if and only if $i \ge m$ and $l \ge d$;
- every $(i, j, l)$ with $j \ge 2$ lies in $\Gamma_0$, and if $m > 0$, then $(0, j, l) \in \Gamma_0$ forces $j \ge 2$;
- the edge has the difference $(m, -2, d)$, which is primitive because $d$ is odd, so the edge has no lattice point in its interior.

*Proof.* (T0) holds: $y^2$ and $x_1^m z^d$ are terms of $P$, so no coordinate divides $P$, and $\gamma \ne 0$. We go through the support $S$ of $v \in \mathbb{R}^3_{\ge 0}$ and show that every family of singular zeros on the torus has an image whose closure misses 0. In each case $A$, $B$ and $C$ are sums of terms of $P$, as described.

- *$S = \{1, 2, 3\}$.* The faces with weights of full support are the two vertices and the edge. A vertex is a monomial. By the last fact the edge polynomial is $c_2 y^2 + c_d x_1^m z^d$, and its $y$-derivative $2 c_2 y$ does not vanish on the torus. There is no singular zero.
- *$S = \{2, 3\}$.* The weights of the vertices are $2v_2$ and $d v_3$. A point $(i, 1, l)$ with $v_2 + l v_3 = \min$ would need $l = d/2$, which is not an integer. So $\operatorname{in}_v P$ is $y^2 A(x_1)$, or $z^d B(x_1)$, or $y^2 A(x_1) + z^d B(x_1)$, with $A(0) = c_2$ and $B = x_1^m \tilde B$, $\tilde B(0) = c_d$. A singular zero on the torus has $A(x_1) = 0$, from $\partial_y = 2yA$, or $B(x_1) = 0$, from the vanishing of $z^d B$, and in the third case both. So $x_1 = \alpha$ lies in a finite set of nonzero values, and $\pi_v = (\alpha, 0, 0)$. The closure misses 0. This holds also when $p \mid d$, where $\partial_z$ vanishes, since we did not use it.
- *$S = \{1, 2\}$.* If $2 v_2 < m v_1$, then $\operatorname{in}_v P = y^2 A(z)$ with $A(0) = c_2$. A singular zero needs $A(z_0) = 0$, from $\partial_y = 2yA$, and $A \ne 0$, so $z_0$ lies in a finite set of nonzero values. We use only $A(0) \ne 0$, not $A'$, which can vanish in characteristic $p$. If $2 v_2 > m v_1$, then $\operatorname{in}_v P = x_1^m C(z)$ with $C = z^d \tilde C$, $\tilde C(0) = c_d$, and a zero needs $\tilde C(z_0) = 0$. If $2 v_2 = m v_1$, then
$$\operatorname{in}_v P = y^2 A(z) + x_1^{m/2} y B(z) + x_1^m C(z),$$
where the middle term occurs only for $m$ even, and $B \in (z^{(d+1)/2})$ by the first fact, since $d$ is odd. A monomial change of torus coordinates gives $\operatorname{in}_v P = (\text{monomial}) \cdot h(w, z)$, with $w$ the primitive monomial of weight 0: $w = y / x_1^{m/2}$ and $h = A w^2 + B w + C$ for $m$ even, $w = y^2 / x_1^m$ and $h = A w + C$ for $m$ odd. The singular zeros of $\operatorname{in}_v P$ on the torus lie over the singular zeros of $h$ on the 2-torus. For $m$ odd, $\partial_w h = A$, so $A(z_0) = 0$. For $m$ even, at a singular zero $(w_0, z_0)$ either $A(z_0) = 0$, or $w_0$ is a double root of $h(\cdot, z_0)$, and then $B^2 - 4AC$ vanishes at $z_0$. This discriminant is not 0: $\operatorname{ord}_z (4AC) = d$, because $4 \ne 0$, $A(0) \ne 0$ and $\operatorname{ord}_z C = d$, while $\operatorname{ord}_z B^2 \ge d + 1$. In every subcase $z_0$ lies in a finite set of nonzero values, and $\pi_v = (0, 0, z_0)$. The closure misses 0.
- *$S = \{1, 3\}$.* The minimal weight 0 is attained only at points $(0, j, 0)$, and these lie in $\Gamma_0$ only for $j \ge 2$. So $\operatorname{in}_v P = A(y) = c_2 y^2 + \dots$. Singular zeros have $y = y_0$ in a finite set of nonzero values, and $\pi_v = (0, y_0, 0)$.
- *$S = \{1\}$.* $\operatorname{in}_v P = P(0, y, z)$. If $m > 0$, this is $y^2 \tilde A(y, z)$ with $\tilde A(0, 0) = c_2$, by the third fact. Its zeros on the torus lie in $V(\tilde A)$, so $\pi_v$ lies in $\{0\} \times V(\tilde A)$, a closed set that misses 0. If $m = 0$, then $P(0, y, z)$ is a plane curve whose polygon has the single compact edge $[y^2, z^d]$, non-degenerate as in the case $S = \{1, 2, 3\}$. The arc argument of the case $S = \emptyset$ below, in two variables, shows that its singular zeros on the torus do not come near 0.
- *$S = \{2\}$.* The minimal weight 0 is attained at the points $(i, 0, l)$, so $\operatorname{in}_v P = x_1^m z^d \tilde C(x_1, z)$ with $\tilde C(0, 0) = c_d$. Its zeros on the torus lie in $V(\tilde C)$, and $\pi_v = (x_1, 0, z) \in V(\tilde C)$, a closed set that misses 0.
- *$S = \{3\}$.* Likewise $\operatorname{in}_v P = y^2 \tilde A(x_1, y)$ with $\tilde A(0, 0) = c_2$, and the images lie in $V(\tilde A)$.
- *$S = \emptyset$.* Here $\operatorname{in}_0 P = P$, and the singular zeros are $\operatorname{Sing} V(P) \cap T$. Suppose that the closure of this set contains 0. By curve selection there is a formal arc $\gamma(t)$ with $\gamma(0) = 0$, all $\gamma_i \ne 0$, on which $P$ and $x_i \partial_i P$ vanish for $i = 1, 2, 3$. Let $v = (\operatorname{ord} \gamma_i) \in \mathbb{Z}^3_{> 0}$ and let $\zeta$ be the vector of leading coefficients. The coefficient of $t^{\operatorname{val}(v)}$ in $P(\gamma)$ is $\operatorname{in}_v P(\zeta)$. The operator $x_i \partial_i$ multiplies each monomial by a constant, so it keeps the $v$-degree, and the corresponding coefficient of $x_i \partial_i P(\gamma)$ is $(x_i \partial_i \operatorname{in}_v P)(\zeta)$. So $\zeta$ is a singular zero of $\operatorname{in}_v P$ on the torus, with $v$ of full support. This contradicts the first case. The operators $x_i \partial_i$ work in every characteristic.

So every family of singular zeros has an image whose closure misses 0. No family is relevant at 0, (T1') holds near 0 with no direction, no face is exceptional because of a relevant family, and (T2) and (T3) are empty. Corollary 12.60.7 gives $\mathrm{Princ}$ near 0. $\square$

**Example 12.60.27 (a zero away from 0).** Let $p = 3$, $m = 2$, $d = 3$ and
$$P = y^2 - 2 x_1 y z^2 + x_1^2 (z^5 - z^4 + z^3).$$
Then $\Gamma(P) = \Gamma_0$. At $v = (1, 1, 0)$ we have $2 v_2 = m v_1$, $\operatorname{in}_v P = P$ and $P = x_1^2 h$ with $w = y/x_1$ and $h = (w - z^2)^2 + z^3 (z - 1)^2$. The discriminant is $B^2 - 4AC = -4 z^3 (z - 1)^2$, of order $3 = d$ at $z = 0$. The singular zeros of $P$ on the torus have the Gröbner basis $[t y^2 - 1, x_1 - y, z - 1]$, where $t$ inverts the coordinates. So they lie at $z_0 = 1$, with the image $(0, 0, 1)$, away from 0, as Lemma 12.60.26 predicts.

Status: proved here; the Gröbner basis was checked over $\mathbb{F}_3$.

Lean: none.

The change $Y = y' + B/2$ of Proposition 12.60.21 is in general not polynomial in $z$, so Lemma 12.60.17 does not apply to it directly. The next proposition covers two cases.

**Proposition 12.60.28 (the change $Y$ with a polynomial part).** In the setting of Proposition 12.60.21 assume $R = x_1^m z^p \cdot \text{unit}$, and write $s = B/2$, so $Y = y' + s$ and $s \in (z)$.

1. If $m \ge \varphi$, then $R \in (x_1^\varphi)$, and Corollary 12.60.19 gives the conclusion of Lemma 12.60.18 near 0.
2. Assume that $s = s_{\rm pol} + x_1^{\lceil m/2 \rceil} t$, where $s_{\rm pol} \in k[[x_1]][z]$ contains the $z^k$ part of $s$ for every $k \le (p - 1)/2$. Then $t \in (z^{(p+1)/2})$. In the coordinates $(x_1, Y', z)$ with $Y' = y' + s_{\rm pol}$, the Newton polyhedron of $F$ is $\Gamma_0$ with $d = p$. So Lemma 12.60.17, with $a = \max(\varphi, m) + 1$, and Lemma 12.60.26 give $\mathrm{Princ}$ for $(F, x_1^\varphi)$ near 0.

The case $1 \le m < \varphi$ with $s$ not of the form of part 2, and the case of an $R$ whose polygon has several vertices, are open. Neither occurs at the recorded nodes.

Status: proved here, given Lemmas 12.60.17, 12.60.18 and 12.60.26.

Lean: none.

*Proof.* 1 is Corollary 12.60.19.

2. The $z^k$ part of $s - s_{\rm pol}$ is 0 for $k \le (p-1)/2$, so $t \in (z^{(p+1)/2})$. The change $Y' = y' + s_{\rm pol}$ is an elementary move. In the new coordinates $Y = Y' + x_1^{\lceil m/2 \rceil} t$ and
$$Y^2 + R = Y'^2 + 2 x_1^{\lceil m/2 \rceil} t \, Y' + x_1^{2 \lceil m/2 \rceil} t^2 + R.$$
The term $Y'^2$ is a vertex of $\Gamma_0$. The cross term lies at points $(i, 1, l)$ with $i \ge m/2$ and $l \ge (p+1)/2 \ge p/2$. The square term lies at points $(i, 0, l)$ with $i \ge m$ and $l \ge p + 1$. The terms of $R$ lie at $(i, 0, l)$ with $i \ge m$ and $l \ge p$, and $x_1^m z^p$ has a nonzero coefficient. So the polyhedron is $\Gamma_0$ with $d = p$, and multiplying by the unit $U$ does not change it. Truncation at $x_1$-degree $a \ge m + 1$ keeps both vertices, so $T_a$ of this series still has the polyhedron $\Gamma_0$. Lemma 12.60.26 makes it a germ base case at 0, and Lemma 12.60.17 transfers $\mathrm{Princ}$ to $(F, x_1^\varphi)$. $\square$

For $p = 3$ the condition on $s_{\rm pol}$ only asks for the $z^1$ part. For $p \ge 5$ it asks for more, and without it the cross term and the square term can leave $\Gamma_0$.

### The recorded chain

We now apply all this to the recorded chain nodes with $r = 1$.

**Example 12.60.29 (the chain nodes with $r = 1$).** The table lists the seven recorded chain nodes with $r = 1$ at depth 9 and more. The column "ord $a, b, c$" gives the $x_1$-orders of the coefficients of the quadratic part after the axis preparation, and "$y$" is the variable whose square has a unit coefficient. The column "$R$" lists the $z^k$ coefficients of $R$ after the change $Y$, with their $x_1$-orders in brackets, and $m$ is the order of the $z^3$ coefficient. The data of $R$ are computed to $(y, z)$-degree 10 and $x_1$-precision 120.

| Node | terms | $\varphi$ | ord $a, b, c$ | $y$ | $R$ | $m$ |
|---|---|---|---|---|---|---|
| U-d9 | 105 | 15 | 0, 1, 2 | $x_2$ | $z^3$ (0), $z^6$ (0), $z^9$ (6) | 0 |
| U-d10 | 911 | 13 | 0, 2, 4 | $x_2$ | $z^3$ (1), $z^6$ (4), $z^9$ (4) | 1 |
| U-d11 | 2619 | 11 | 0, 3, 6 | $x_2$ | $z^3$ to $z^{10}$, all (2) | 2 |
| U-d12 | 6996 | 7 | 0, 1, 2 | $x_2$ | $z^3$ (1), $z^4$ (1), $z^5$ (3), $z^6$ (1), $z^7$ (1), $z^8$ to $z^{10}$ (7) | 1 |
| T-d9 | 376 | 15 | 0, 1, 2 | $x_2$ | as U-d9 | 0 |
| T-d10 | 579 | 5 | 0, 0, 0 | $x_2$ | $z^3$ (2), $z^6$ (14), $z^9$ (32) | 2 |
| T-d11 | 31883 | 3 | 2, 1, 0 | $x_3$ | $z^3$ (3, coefficient 1), $z^6$ (15), $z^9$ (12) | 3 |

*The six nodes other than T-d11.* At U-d9 to U-d12, T-d9 and T-d10, $\mathrm{Princ}$ holds for $(F, x_1^\varphi)$ on a Zariski neighbourhood of the point. The proof uses the coordinates after the axis preparation and the completion of the square, with no change $Y$. Both are elementary moves, the completion with $s \in k[[x_1]] \cdot z$. By steps 1 and 4 of the proof of Proposition 12.60.21, $F \in (y, z)^2$, and the part of $F$ of degree 2 in $(y, z)$ is $a y^2$, with $a(0) \ne 0$. So $F$ has no $yz$ term and no $z^2$ term at any $x_1$-order. A term $(i, 1, l)$ therefore has $l \ge 2 \ge 3/2$, and a term $(i, 0, l)$ has $l \ge 3$. By the facts about $\Gamma_0$, with $d = 3$, the polyhedron of $F$ is $\Gamma_0$ as soon as every term of $y$-degree at most 1 has $x_1$-order at least $m$ and the coefficient of $x_1^m z^3$ is not 0. Since $m \le 2$ at these nodes, these conditions are read modulo $x_1^3$. The referee checked them exactly over $\mathbb{F}_3$ modulo $x_1^3$, at the full $(x_2, x_3)$-degree of each node polynomial, which is at most 44 (computed). Then Lemma 12.60.26 with $d = 3$ and Lemma 12.60.17 with $a = \max(\varphi, m) + 1$ give the claim, and part 3 of Lemma 12.60.17 gives the bookkeeping form. The bound $m \le 2$ is an observation about these six nodes and not a hypothesis of the method. T-d11 has $m = 3$.

*T-d11.* See Proposition 12.60.31.

Status: the verdicts at the six nodes are proved given Corollary 12.60.7, the computed (H') and the exact computation modulo $x_1^3$; the column $R$ is computed.

Lean: none.

**Remark 12.60.30 (the depth 9 edge is an artefact of the coordinates).** After the axis preparation alone, the depth 9 germ has 1555 terms in both runs, and its only relevant degenerate face of full support is the edge $2 (x_2 - x_1 x_3)^2$ at $w = (1, 4, 3)$, with the forced direction $(1, -1, 1)$. Its flat form has the square face $2 x_2^2 (\beta + x_2/x_3)^2$ at $(v, w_\beta) = ((1, 6, 5), 1)$, so (T2) fails (computed). The edge is the part of lowest $x_1$-order of the quadratic form $a x_2^2 + b x_2 x_3 + c x_3^2$ with ord $a, b, c = 0, 1, 2$ and $a(0) = 2$. It is a square because $b^2 = 4ac$. After the completion of the square the germ has 1569 terms, and the only face of full support is $2 x_2^2 + x_3^3$ at $(1, 3, 2)$. It is non-degenerate, since $(0, 2, -3)$ is primitive. The degenerate faces at $(0, 2, 1)$ and $(1, 1, 0)$ are not relevant at 0 (computed).

Status: computed.

Lean: none.

**Proposition 12.60.31 (T-d11).** At the node T-d11/31883, with $\varphi = 3$, complete the square in $y = x_3$, with $z = x_2$. Then $R = x_1^3 z^3 \cdot \text{unit}$, so $m = 3$, and the conclusion of Lemma 12.60.18 holds near the point. The proof uses the following exact computation over $\mathbb{F}_3$ (computed). After the axis preparation and the completion $y \mapsto y + h(x_1) z$, both modulo $x_1^3$, with $h = x_1 + 2 x_1^2$, write $F = \sum_j H_j(x_1, z) y^j$. Then $H_0 \in (x_1^2)$ and $H_1 \in (x_1)$ modulo $x_1^3$, and
$$Q := 4 H_2(0, z) \, [x_1^2] H_0 - ([x_1] H_1)^2 = 0,$$
where $[x_1^e]$ takes the coefficient of $x_1^e$, and the three polynomials in $z$ have degrees 52, 51 and 50. Let $y_0$ be the critical point of $F$ in $y$ (step 1 below). The series $F(y_0)$ modulo $(x_1^5, z^{13})$ is $x_1^3 z^3 + 2 x_1^3 z^{12}$.

Status: proved here, given the computation, the computed (H') and Corollary 12.60.19.

Lean: none.

*Proof.* Here ord $a, b, c = 2, 1, 0$, so $H_2(0, 0) \ne 0$.

1. Since $\partial_y F (0) = H_1(0, 0) = 0$ and $\partial_y^2 F (0) = 2 H_2(0, 0) \ne 0$, there is a unique $y_0 \in k[[x_1, z]]$ with $y_0(0) = 0$ and $\partial_y F(x_1, z, y_0) = 0$. Modulo $x_1$ the equation reads $2 H_2(0, z) y + \sum_{j \ge 3} j H_j(0, z) y^{j-1} = 0$, since $H_1(0, z) = 0$, and $y = 0$ solves it. By uniqueness $y_0 \in (x_1)$. Put $y^* = -H_1 / (2 H_2) \in (x_1)$ and $\delta = y_0 - y^*$. Then $2 H_2 \delta = -\sum_{j \ge 3} j H_j y_0^{j-1}$. The term $j = 3$ has the factor $3 = 0$, and the terms $j \ge 4$ lie in $(x_1^3)$. So $\delta \in (x_1^3)$.
2. $F(y_0) = H_0 + H_1 y_0 + H_2 y_0^2 + \sum_{j \ge 3} H_j y_0^j$. The last sum lies in $(x_1^3)$, and replacing $y_0$ by $y^*$ in the other terms changes them by elements of $(x_1^4)$. So $F(y_0) \equiv H_0 - H_1^2/(4 H_2) = E / (4 H_2) \pmod{x_1^3}$, with $E = 4 H_0 H_2 - H_1^2$.
3. Since $H_0 \in (x_1^2)$ and $H_1 \in (x_1)$, the coefficients of $x_1^0$ and $x_1^1$ in $E$ are 0, and the coefficient of $x_1^2$ is $Q = 0$. So $E \in (x_1^3)$, and $F(y_0) \in (x_1^3)$.
4. Let $F = U \cdot W$ with $W = (y - y_1)^2 + R$, as in Proposition 12.60.21. From $\partial_y F(y_0) = 0$ we get $U_y(y_0) W(y_0) + 2 U(y_0)(y_0 - y_1) = 0$, so $y_0 - y_1 = c' W(y_0)$ for some $c'$. Then $W(y_0) = c'^2 W(y_0)^2 + R$, so $R = W(y_0) (1 - c'^2 W(y_0))$. Since $W(y_0) = F(y_0)/U(y_0) \in (x_1^3)$, the second factor is a unit, and $R = F(y_0) \cdot \text{unit}$. Hence $R \in (x_1^3)$.
5. By Proposition 12.60.21, $R \in (z^3)$. So $R \in (x_1^3) \cap (z^3) = (x_1^3 z^3)$, and $R = x_1^3 z^3 \tilde R$. The coefficient of $x_1^3 z^3$ in $F(y_0)$ is 1, and $F(y_0) = R \cdot \text{unit}$, so $\tilde R(0) \ne 0$. So $R = x_1^3 z^3 \cdot \text{unit}$ and $m = 3$.
6. $y_1 \in (x_1)$, because $y_0 \in (x_1)$ and $y_0 - y_1 \in (W(y_0)) \subseteq (x_1^3)$. The coordinate change of the axis preparation and the completion has $h(0) = 0$. So the linear part of $Y = y - y_1$ is $x_3$ plus a multiple of $x_1$, and $(x_1, Y)$ is part of a regular system of parameters. Since $\varphi = 3 \le m$, $R \in (x_1^\varphi)$, and Corollary 12.60.19 applies. $\square$

Two points make the computation reliable. First, the result does not depend on the exactness of the tracked curve. A shift of $y$ by a series in $x_1$ does not change the critical value, and a shift of $z$ by a series in $x_1$ substitutes into $R$ and keeps $R \in (x_1^3)$. So $E \equiv 0 \pmod{x_1^3}$ in any coordinates obtained by such shifts, with $H_1 \in (x_1)$, is enough. Second, the truncations of the script are safe. The substitution $y \mapsto y + h(x_1) z$ has $h \in (x_1)$, so a term $y^j$ contributes to $y$-degree at most 2 with a factor $h^{j-2}$, and modulo $x_1^3$ this needs $j \le 4$. The script keeps $j \le 4$, and its degree bound 200 exceeds the total degree 100 of the node polynomial. The referee's own script agrees: after the curve shift, $H_1(0, z) = 0$, $H_0 \equiv 0 \pmod{x_1^2}$, and $E \equiv 0 \pmod{x_1^3}$ at full degree.

**Remark 12.60.32 (computed facts along the chain).** These facts are computed and not proved.

1. Along the chain, $\operatorname{ord}_s x_1 = 1$, so $\Psi_C = \varphi$ at the nodes with $r = 1$. $\Psi_C$ takes the values $15, 13, 11, 7$ at U-d9 to U-d12 and $15, 5, 3$ at T-d9 to T-d11. That $\Psi_C$ drops by at least 2 at each step is proved given Theorem 12.45.5 and the computed (H'), in the coordinates of the unprepared run (Remark 12.60.15, part 3).
2. At the chain nodes with $r = 2$, after release of the coordinate of weight 0 and the axis preparation along the other toric coordinate, the only face of full support is a non-degenerate edge: at $(1, 1, 1)$ at depths 2, 4, 6 and 8, and at $(1, 3, 2)$ at depth 7, after the completion of the square. The other flagged factors are not relevant at 0. We have no proof of the kind of Example 12.60.29 at these nodes.

Status: computed; part 1 is proved given Theorem 12.45.5 and the computed (H').

Lean: none.

**Remark 12.60.33 (the order of $D$ can rise).** At the chain nodes with $r = 2$, the order at 0 of the node polynomial is 3, 3, 3, 2 and 3 at the depths 2, 4, 6, 7 and 8, with no monomial factor. The depth 8 node is a child of the depth 7 node by one step of Definition 12.45.1. So the order of $D$ at the point rises from 2 to 3 along one step. The reason is that a step is a toric chart chosen by the Newton polyhedron, not a blowup of the locus of maximal order. So the order of $D$ is not an invariant that a step of Definition 12.45.1 cannot raise.

Status: computed; the referee verified it.

Lean: none.

### The invariant Ψ and node N3c

Theorem 12.45.5 controls $\Psi_C$ at toric steps. The same holds at the centres of Lemma 12.16.68 that are not toric.

**Lemma 12.60.34 (the (A5) step for $\Psi$).** Let $U$, $D$ and $G$ be as in Lemma 12.16.68, let $C_0 \subseteq \operatorname{Supp} D \cap \operatorname{Supp} G$ be a centre, $\pi \colon U_1 \to U$ the blowup along $C_0$ with the exceptional divisor $E$, and $m_0$ the number of Lemma 12.16.68. Let $y \in C_0$ be a closed point and $\gamma \colon \operatorname{Spec} k[[t]] \to U$ an arc with $\gamma(0) = y$ whose generic point is not in $\operatorname{Supp} G$. Put $\Psi_\gamma = \operatorname{ord}_t \gamma^* g$, with $g$ a local equation of $G$ at $y$. Then $\gamma$ lifts to a unique arc $\gamma'$ of $U_1$, and
$$\Psi_{\gamma'} = \Psi_\gamma - m_0 \operatorname{ord}_t \gamma'^* e \le \Psi_\gamma - 1,$$
where $\Psi_{\gamma'}$ uses a local equation of $G_1$ and $e$ is a local equation of $E$ at $\gamma'(0)$.

Status: proved here, given Lemma 12.16.68.

Lean: none.

*Proof.* The generic point of $\gamma$ is not in $\operatorname{Supp} G \supseteq C_0$, and $\pi$ is an isomorphism over $U \setminus C_0$, so the generic point lifts. The blowup is proper, so by the valuative criterion $\gamma$ lifts to a unique arc $\gamma'$. Since $\pi(\gamma'(0)) = y \in C_0$, the point $\gamma'(0)$ lies on $E$, so $\operatorname{ord}_t \gamma'^* e \ge 1$. The generic point of $\gamma'$ is not on $E = \pi^{-1}(C_0)$, so this order is finite. Near $\gamma'(0)$, $G_1 = \pi^* G - m_0 E$ gives $\pi^* g = e^{m_0} g'$ with $g'$ a local equation of $G_1$. Taking $\operatorname{ord}_t \gamma'^*$ gives the formula, and $m_0 \ge 1$ by Lemma 12.16.68, part 1. $\square$

For a formal curve $x(s)$ at a node, $\Psi_C = \sum_{\varphi_j > 0} \varphi_j \operatorname{ord}_s x_j(s)$ is $\operatorname{ord}_s$ of the equation of $G$ along the curve. So the lemma is the projection formula $(G_1 \cdot C') = (G \cdot C) - m_0 (E \cdot C')$. At a toric step the drop is at least 2, by Theorem 12.45.5. The lemma controls only the child that carries the lifted curve. This agrees with Remark 12.50.27: (A5) fails for the other children, so the lemma is not (A5) for $\Psi$.

The recorded family shows the shape that Definition 12.56.11 asks for: prepare, pass to maximal contact, and test the faces of a coefficient series. It is natural to ask whether it is an instance of $\mathrm{N3c}^{\rm can}$. It is not.

**Remark 12.60.35 (a test case, not an instance).** This family is a test case for N3c^can, not an instance of it. On it, every recorded chain node becomes a base case after preparation, so no descent is needed. There are five reasons why it is not an instance.

1. *Wrong objects.* The family lives in the recursion of Theorem D on germs $(H, r, \varphi)$ of dimension 3, with the steps of Definition 12.45.1. $\mathrm{N3c}^{\rm can}(K)$ is about inputs of dimension 4 with function field $K$ and the reductions (R0) to (R3) of Definition 12.50.21. No map from the family to such inputs is given, and no field $K$ is named.
2. *The invariant is not of the required kind.* A candidate such as (order of $D$, $\Psi$, polygon of $R$, $\varphi_{\max}$) is defined at a node with a chosen curve $C$. $\Psi_C$ fails (A2) and (A3), and (A5) for the other children (Remark 12.50.27). The order of $D$ is not monotone (Remark 12.60.33). Remark 12.50.28 says that the invariants of the recursion of Theorem D fail (A4) or (A5).
3. *The rule is not canonical.* It depends on the choice of the projection (Proposition 12.60.25 leaves the independence open), on the release made at each node, and on the choice of the variable $y$.
4. *Descent is never used.* Every node is a base case once it is prepared, so the prepared recursion stops at the root. The data show that the termination problem does not arise here, not that a descent invariant exists.
5. *Closure.* Clause (a) of Definition 12.56.11 needs every descendant in the class. Nothing is said here about the off-chain nodes, or about the descendants created by the centres of Lemma 12.60.18.

Status: proved here, by comparison with Definition 12.56.11 and Remarks 12.50.27 and 12.50.28.

Lean: none.

**Remark 12.60.36 (characteristic 2).** For $p = 2$ the method breaks at each step. Completing the square, the change $Y = y' + B/2$ and the test of Lemma 12.60.24, part 1, all divide by 2. A rank 1 form is no longer reduced to one square: $y^2 + z^2 = (y + z)^2$. Maximal contact fails in characteristic 2 in general, and the standard example is Narasimhan's $x^2 + y z^3 + z w^3 + y^7 w$ [Nar83]. The case $p = 2$ is open.

Status: a status statement; the identity is clear.

Lean: none.

### What remains

**Problem 12.60.37 (completing the picture for the recorded runs).**

1. *Off-chain nodes.* Treat the off-chain nodes of the recorded runs in the form $Y^2 + R$, with exact checks at low $x_1$-order, as in Example 12.60.29.
2. *The nodes with $r = 2$.* Give the chain nodes with $r = 2$, after release, a proof of the kind of Example 12.60.29: Lemma 12.60.17 and a lemma of the type of Lemma 12.60.26 for the edges at $(1, 1, 1)$ and $(1, 3, 2)$.
3. *Assembly.* Prove that the local outputs of Lemmas 12.60.6, 12.60.17 and 12.60.18 at the bad points of one node combine into one sequence of Lemma 12.16.68. This is caveat (iii) of Remark 12.52.1, and Remark 12.60.20 shows why it is not automatic.
4. *The projection.* Decide whether the Newton polygon of $R$ is independent of the choice of $z$ modulo $Y$ (Proposition 12.60.25).
5. *The change $Y$.* Treat the case $1 \le m < \varphi$ with $s$ not polynomial in $z$ modulo $x_1^{\lceil m/2 \rceil}$, and the case of an $R$ with several vertices (Proposition 12.60.28).
6. *Characteristic 2* (Remark 12.60.36).

Status: open.

Lean: none.

### Exercises

1. Let $K$ be algebraically closed of characteristic $p \ne 2$. Show that $Y^2 + z^e$ and $Y^2 + z^{e'}$ are not isomorphic germs for $e \ne e'$. Hint: count the branches and compute the $\delta$-invariant from a parametrization.
2. Let $A$ be a ring with $2$ invertible and $R \in A$. Compute the discriminant of $A[Y]/(Y^2 + R)$ with respect to the basis $1, Y$. Hint: $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(Y) = 0$ and $\operatorname{Tr}(Y^2) = -2R$.
3. Check the example after Lemma 12.60.16: $(y^2, x_1) = (y^2 + x_1, x_1)$, while $\operatorname{div}(y^2 + x_1)$ is regular at 0 and $\operatorname{div}(y^2)$ is not. Hint: a divisor is regular at a point of its support if and only if its equation is not in $\mathfrak{m}^2$.
4. Prove the four facts about $\Gamma_0$ stated before the proof of Lemma 12.60.26. Hint: write a point of $\Gamma_0$ as $t (0, 2, 0) + (1 - t)(m, 0, d) + u$ with $u \ge 0$.
5. In Remark 12.60.8, find all singular zeros of $\operatorname{in}_v (uF)$ on the torus for $v = (0, 3, 2)$ when $p \ne 2, 3$. Hint: compare $\partial_y$ and $\partial_{x_1}$.
6. Show that a regular closed subscheme of a Noetherian scheme has pairwise disjoint irreducible components. Hint: a regular local ring is a domain, so only one component passes through each point.
7. Let $k$ be a perfect field of characteristic $p$ and $f \in k((s))$ with $f' = 0$. Show that $f = g^p$ for a unique $g \in k((s))$. Hint: the exponents of $f$ are multiples of $p$.

### What this section does not prove

- It does not prove that the recursion of Theorem D terminates at $H_0$, for $p = 3$ or for any $p$, or for any class of nodes.
- It does not prove that the recorded runs stop, and it says nothing about the off-chain nodes or the chain nodes with $r = 2$ beyond computations.
- It does not prove that the local outputs near the points of one node patch into one run (Remark 12.60.20 and caveat (iii) of Remark 12.52.1).
- It does not prove that the polygon of $R$ is independent of the projection, and it does not prove that the shape of $R$ is inherited along the recursion.
- It does not claim that the recorded family is an instance of $\mathrm{N3c}^{\rm can}(K)$ (Remark 12.60.35), and it gives no invariant that satisfies (A1) to (A5).
- It does not localize Theorem 12.28.10.
- It does not treat $p = 2$.
- It does not prove the computed facts it labels as such.
- Nothing in this section is in Lean.

### Status

- Remark 12.60.1: proved here; the verdict at T-d10/493 is computed.
- Lemma 12.60.2: proved here.
- Lemma 12.60.3: proved here.
- Definition 12.60.4: definition.
- Lemma 12.60.5: proved here.
- Lemma 12.60.6: proved here, given Theorem 12.27.13 and its proof, Proposition 12.27.12 and Lemma 12.16.68.
- Corollary 12.60.7: proved here, given Lemma 12.60.6.
- Remark 12.60.8: proved here.
- Lemma 12.60.9: proved here.
- Lemma 12.60.10: proved here.
- Example 12.60.11: computed; the consequences are proved given the computation.
- Remark 12.60.12: proved here, by reading Section 12.45; the data of the runs are computed.
- Definition 12.60.13: definition.
- Proposition 12.60.14: proved here, by reading Section 12.45 and Lemma 12.16.68.
- Remark 12.60.15: proved here.
- Lemma 12.60.16: proved here.
- Lemma 12.60.17: proved here, given Corollary 12.60.7.
- Lemma 12.60.18: proved here, given standard facts.
- Corollary 12.60.19: proved here, given standard facts.
- Remark 12.60.20: proved here.
- Proposition 12.60.21: proved here; its use at the chain nodes rests on the computed (H') and the computed order 1.
- Example 12.60.22: proved here.
- Remark 12.60.23: proved here, except the data at the nodes with $r = 2$, which are computed.
- Lemma 12.60.24: proved here.
- Proposition 12.60.25: proved here; the independence of the projection is open.
- Lemma 12.60.26: proved here; $\mathrm{Princ}$ is proved given Corollary 12.60.7.
- Example 12.60.27: proved here.
- Proposition 12.60.28: proved here, given Lemmas 12.60.17, 12.60.18 and 12.60.26.
- Example 12.60.29: the verdicts at six nodes are proved given Corollary 12.60.7, the computed (H') and the exact computation modulo $x_1^3$; the column $R$ is computed.
- Remark 12.60.30: computed.
- Proposition 12.60.31: proved here, given the computation, the computed (H') and Corollary 12.60.19.
- Remark 12.60.32: computed; part 1 is proved given Theorem 12.45.5 and the computed (H').
- Remark 12.60.33: computed.
- Lemma 12.60.34: proved here, given Lemma 12.16.68.
- Remark 12.60.35: proved here.
- Remark 12.60.36: a status statement.
- Problem 12.60.37: open.
- The results come from two research notes of this project and a referee report on each. The handbook contains only what the referees accept. While we wrote this section we made these corrections to the notes. (1) (H') does not become weaker after the axis preparation; it fails, so Theorem 12.45.5 is applied before it (Remark 12.60.15). (2) A toric coordinate can be an argument of the series $f_j$; the notes confused this with the target of a move, and release removes it as an argument. (3) The torus representative $q_c$ is not unique; Lemma 12.60.2 holds for each of them. (4) Theorem 12.27.13 needs an algebraically closed field, so singular zeros are taken over $\overline{\mathbb{F}}_3$. (5) The finiteness in Corollary 12.60.7 runs over pairs of a face and a support, since relevance depends on the support. (6) A remark on a dummy fourth coordinate is dropped. (7) Part 2 of Lemma 12.60.16, and the bookkeeping form in Lemma 12.60.17, need $a \ge \varphi + 1$. (8) The moves of Lemma 12.60.17 need $s_j$ independent of $x_j$ and $s_j(0) = 0$. (9) Lemma 12.60.18 is stated in bookkeeping form, and Remark 12.60.20 records that it does not patch with toric regions as it stands. (10) The condition on $s_{\rm pol}$ in Proposition 12.60.28 asks for the $z^k$ parts with $k \le (p-1)/2$, which is needed for $p \ge 5$. (11) The transversal type is inherited through (H') and Remark 12.45.11, not because the centres lie in $\operatorname{Supp} G$. (12) In Lemma 12.60.26, case $S = \{1, 2\}$, the argument uses only $A(0) \ne 0$ and not $A'$. (13) At T-d11 the value $m = 3$ is proved given the computation, not only computed. (14) The claim that the family is an instance of $\mathrm{N3c}^{\rm can}$ is replaced by Remark 12.60.35. (15) A claim of termination for the family and a pattern in $\varphi + 2m$ are left out. (16) In Lemma 12.60.9, part 1, the alternative "(T1') fails" never occurs. (17) The coset test is exact (Lemma 12.60.10), so a bound on the exponents is not needed. (18) The failure of (T2) at the prepared depth 9 node is an artefact of coordinates in which the square is not completed (Remark 12.60.30), and the verdicts "first failure at depth 9" and "U-d10 and T-d10 fail (T2)" of the first note are wrong. (19) The weak reading of "exceptional" is the reading of the handbook (Remark 12.60.1). (20) A localization of Theorem 12.28.10 is left out, since no node uses it.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Completing the square is the simplest case of maximal contact, which Hironaka introduced for characteristic 0 and which fails in positive characteristic in general. For order 2 and $p \ne 2$ it exists, and this section uses only that case. Hironaka's characteristic polyhedron [Hir67] is attained by a preparation of the dependent coordinates by power series in the independent ones, which is the model for the elementary moves of Lemma 12.60.17. The canonical strategy of [CJS20] uses polyhedra of this kind in dimension 2.

- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Proposition 3.2.2 (limits of one-parameter subgroups) in Lemmas 12.60.2 and 12.60.3.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press, 1986. Used: Theorem 19.3 (localization of a regular local ring) in Lemma 12.60.6, Theorem 23.7 (descent of regularity along flat local maps) and Theorem 23.9 (reducedness under regular base change) and Section 32 (excellence) in Lemma 12.60.18.
- [Stacks] The Stacks Project Authors, The Stacks Project. Used: the section on Fitting ideals and Tag 0805 (blowup and flat base change) in Lemma 12.60.18.
- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. Used: as the model for the preparation, in the introduction and the notes.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: Invariants and Strategy. Application to Dimension 2, Lecture Notes in Mathematics 2270, Springer, 2020, arXiv:0905.2191. Used: in the notes only.
- [Nar83] R. Narasimhan, Hyperplanarity of the equimultiple locus, Proc. Amer. Math. Soc. 87 (1983), 403-408. Used: the example in Remark 12.60.36.
