---
title: "The descent from the henselization when tau is two"
nodes: []
sources: [BGR, EP, Kap42, KK09, Te]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The descent from the henselization when tau is two

Question 3.59.15 asks whether the property M goes down from a finite extension $F'$ of $F$ inside $F^h$ to $F$. The question appears in the passage from Target T5-HR to M (the remark after Lemma 9.6.5). A henselian presentation $F^h = h(k(x, t'_1, t'_2))$ can give M for the field $k(x, t'_1, t'_2)$, but the elements $t'_1, t'_2$ need not lie in $F$. Theorem 9.4.6 brings M down to $F$ when the presentation has the form $h(B(\eta))$ with a base $B$ inside $F$. This section shows that, when $\tau(F) = 2$, both coordinates of a presentation can be moved into $F$, one after the other.

The main result is Theorem 9.60.4. Let $\tau_x(F) = 2$ and $F^h = h(K_0(t'_1, t'_2))$. Then there are $s_1, s_2 \in F$ such that $K_0(s_1, s_2)$ is valued isomorphic to $K_0(t'_1, t'_2)$ over $K_0$ and $F \subseteq h(K_0(s_1, s_2))$. So M goes down from $K_0(t'_1, t'_2)$ to $F$, and $F$ is henselian rational over $k$. The second step is Theorem 9.8.9. The first step is new. Lemma 9.4.4 moves $t'_1$ into $F$ over the base $K_0(t'_2)$, and this base does not lie in $F$. The lemma allows this, because it asks only that the base lies in the henselian field $F^h$.

Several consequences follow. When $\tau = 2$, the property M and the membership in (O2) depend only on the henselization (Corollary 9.60.6). When $\tau = 2$, the statements (TERM) and (SLE$_w$) of Section 9.24 are equivalent for each field, no field of (O2) has a henselian good pair, and (TERM) for the data with $\tau = 2$ implies that (O2) is empty (Corollary 9.60.7). On the part of $\mathcal{P}_m$ with $\tau = 2$, the statements (HR-R) and T5-R give M with no use of Question 3.59.15 (Corollary 9.60.8). Part D extends the separable closure criterion of Theorem 9.5.16 to every field of the setting below (Proposition 9.60.10). As a consequence, one infinite distance and a separable extension give M with no hypothesis (Corollary 9.60.11). This settles the last sentence of Proposition 11.34.7, part 1, and part 2 of Problem 11.31.13 when $\lambda_1 = \infty$ or $\lambda_2 = \infty$. Part E shows what remains when $\tau = 1$: the gap of Theorem 9.4.6 at an element of $F$, or a bi-closed presentation (Proposition 9.60.13).

Some of these results contradict remarks in Sections 9.24 and 9.48. Part F lists these remarks and corrects them.

The section does not prove that (O2) is empty, and it does not prove M when $\tau = 1$. It does not prove (HR-R), (TERM) or Question 3.59.15.

The tools are the relative perturbation of Lemma 9.4.4, the valued isomorphism of Lemma 9.4.3, the closure operator of Section 9.8, the complete case of Theorem 3.57.5, and the facts (M1) and (M2) of Section 3.55.

### Setting

The field $k$ is algebraically closed of characteristic $p > 0$, as in the whole chapter. We write *Setting G* for the following data.

- $(F, \nu)$ is a valued function field over $k$ of rank one with residue field $k$, and $\operatorname{trdeg}_kF = m + 2$ with $m \ge 1$.
- $x = (x_1, \dots, x_m) \in F^m$, and the values $\nu(x_1), \dots, \nu(x_m)$ form a basis of $\Gamma_F$. So these values are linearly independent over $\mathbb{Q}$. We put $K_0 = k(x)$.
- Closures and henselizations of subfields of $F$ are taken in the completion $\hat F$. For a henselian field $H$ and a subfield $B$ of $H$ we write $h_H(B)$ for the henselization of $B$ inside $H$.
- A *big field* is a field $\mathbb{M}$ as in Section 9.8: $\mathbb{M}$ is complete and algebraically closed, of rank one, and it contains $\hat F$ as a valued subfield. The completion $\mathbb{M}_0$ of an algebraic closure of $\hat F$ is a big field [BGR, Proposition 3.4.1/3].
- For $S \subseteq \mathbb{M}$ and $u \in \mathbb{M}$, the fields $\operatorname{cl}(S)$ and $L_u$ are as in Definition 9.8.1, with this $K_0$. We write $\tau_x(F)$ for the invariant of Definition 9.8.1, because it depends on $x$. For a subfield $B$ of $\mathbb{M}$, $B^{ac}$ is its algebraic closure in $\mathbb{M}$.

The field $F$ is immediate over $K_0$: both have the residue field $k$, and $\Gamma_F = \Gamma_{K_0}$ because $x$ gives a basis. A henselization and a completion of a field of rank one are immediate over it. So $F^h$ and $\hat F$ are immediate over $K_0$.

Each pair $(F, \nu) \in \mathcal{P}_m$ (Definition 11.31.9), with each choice of $x \in F^m$ whose values form a basis of $\Gamma_F$, is in Setting G. Each field of data of Target T5 with $m \ge 1$ is in Setting G (Lemma 9.1.2, parts 2 and 3). For such a field, $\tau_x(F)$ is the invariant $\tau(F)$ of Definition 9.8.1.

Section 9.8 states its results for the data of Target T5. Definition 9.8.1, Lemmas 9.8.2 and 9.8.3, Theorem 9.8.4 and the first sentence of Lemma 9.8.5 hold in Setting G with the same proofs. These proofs use only that $\mathbb{M}$ is a big field and that $K_0 \subseteq \hat F$. They do not use the elements $t_1, t_2$ or the hypotheses of Section 9.1. The invariant $\tau_x(F)$ does not depend on the big field. Indeed, let $s_1, s_2 \in F$ be a transcendence basis of $F$ over $K_0$. Then $F$ is algebraic over $K_0(s_1, s_2)$, so $F \subseteq \operatorname{cl}(s_1, s_2)$. By Lemma 9.8.5, $\tau_x(F) \le 1$ if and only if $s_1 \in \operatorname{cl}(s_2)$ or $s_2 \in \operatorname{cl}(s_1)$. Also $\tau_x(F) = 0$ if and only if each element of $F$ lies in $\operatorname{cl}(\emptyset)$. All these statements have the form $y \in \operatorname{cl}(S)$ with $y \in \hat F$ and $S \subseteq \hat F$, so they do not depend on the big field (Lemma 9.8.2, part 2). This is the argument of the text after Lemma 9.8.5.

We use these facts.

- (R1) A complete field of rank one is henselian (fact (b) of Section 3.45). So $F^h \subseteq \hat F$.
- (R2) Let $H$ be a henselian field of rank one. Each subfield $L$ of $H$ is dense in $h_H(L)$ ((M2) of Section 3.55).
- (R3) Let $H$ be a henselian field that contains $K_0$. Then $h_H(K_0)$ is henselian, defectless and algebraically maximal ((M1) of Section 3.55).
- (R4) $\operatorname{cl}(S)$ is complete and algebraically closed. If $T \subseteq \operatorname{cl}(S)$, then $\operatorname{cl}(S \cup T) = \operatorname{cl}(S)$ (Lemma 9.8.2, part 1).
- (R5) For $y \in \mathbb{M}$, $\operatorname{dist}(y, K_0(S)^{ac}) = \infty$ if and only if $y \in \operatorname{cl}(S)$ (Lemma 9.8.2, part 3).
- (R6) A henselization $h_H(L)$ lies in each henselian subfield of $H$ that contains $L$, and a valued isomorphism maps a henselization onto a henselization (Lemma 3.52.1, parts 1 and 3).

We write $\hat K_0$ for the closure of $K_0$ in $\mathbb{M}$. It lies in $\hat F$, because $\hat F$ is complete, hence closed in $\mathbb{M}$. So $\hat K_0$ is also the closure of $K_0$ in $\hat F$.

### Part A. The invariant $\tau$ for general fields

The invariant $\tau$ measures how many elements are needed to reach $F$ by closure. The first lemma says that it does not change along algebraic extensions. This lets us pass between $F$, $F^h$ and the fields of a henselian presentation.

**Lemma 9.60.1 ($\tau$ along algebraic extensions).** Let $F \subseteq G \subseteq \mathbb{M}$ with $G/F$ algebraic, and let $S \subseteq \mathbb{M}$. Then $F \subseteq \operatorname{cl}(S)$ if and only if $G \subseteq \operatorname{cl}(S)$. So if $F$ and $G$ are both in Setting G with the same $x$ and the big field $\mathbb{M}$, then $\tau_x(F) = \tau_x(G)$. In particular:

1. $\tau_x(F) = \tau_x(F^h)$, where $\tau_x(F^h)$ is computed with the same definition;
2. $\tau_x(F) = \tau_x(K)$ for each T5 field $K$ of a pair $(F, \nu) \in \mathcal{P}_m$ whose data contain $x$;
3. if $K \subseteq F$ is such a T5 field, and $\iota$ is a valued $K$-embedding of $F$ into a big field $\mathbb{M}'$ for $K$, then $\tau_x(\iota(F)) = \tau_x(K) = \tau_x(F)$.

Status: a result of this project from the a8 research notes, checked by the referee report on them. Part 3 names one big field for $K$ and for $\iota(F)$, and it uses that $\tau$ does not depend on the big field, as the report asks.

Lean: the first claim is `Singularity.T5TauAlgebraic.forall_memClosure_iff_of_isAlgebraic` (tamnd/singularity-lean#1189). In Lean the closures $\operatorname{cl}(B)$ are taken in an algebraically closed field $\Omega$ with a valuation, not in a big field $\mathbb{M}$, and $S$ is a subfield $B$ of $\Omega$. The proof uses only that $\operatorname{cl}(B)$ is algebraically closed in $\Omega$ (Lemma 9.8.2, part 1). `Singularity.T5TauAlgebraic.isInClosure_iff_forall_memClosure` and `Singularity.T5TauAlgebraic.isInClosure_iff_of_isAlgebraic` are the forms for fields $F$ and $G$ with $\Omega$ algebraic over both. The equality $\tau_x(F) = \tau_x(G)$ is in Lean only for the value $1$, with $\tau$ as in Definition 9.8.1: `Singularity.T5TauAlgebraic.isTauOneIn_iff_of_isAlgebraic`. Part 1 follows in this form. Of part 2, Lean has the case of the field $K' = K_0(t'_1, t'_2)$ of a henselian presentation: `Singularity.T5TauAlgebraic.isTauOneIn_fieldIn_iff` proves that $\tau(K') = 1$ if and only if $\tau_x(F) = 1$, and `Singularity.T5TauAlgebraic.isTauOneIn_fieldIn` gives $\tau(K') = 1$ on $(\mathrm O)_G$ with no use of Theorem 9.8.4. Part 3, which compares two big fields, is not in Lean.

*Proof.* If $G \subseteq \operatorname{cl}(S)$, then $F \subseteq \operatorname{cl}(S)$. Conversely, let $F \subseteq \operatorname{cl}(S)$. The field $\operatorname{cl}(S)$ is algebraically closed (R4), so it contains each element of $\mathbb{M}$ that is algebraic over it. Each element of $G$ is algebraic over $F$, so it lies in $\operatorname{cl}(S)$. The invariant is defined by the conditions $F \subseteq \operatorname{cl}(\emptyset)$ and $F \subseteq \operatorname{cl}(u)$ for some $u \in \mathbb{M}$, so $\tau_x(F) = \tau_x(G)$.

(1) $F^h$ is algebraic over $F$. (2) $F$ is finite over $K$. A big field for $F$ is also a big field for $K$, because $\hat K \subseteq \hat F$. (3) The field $\iota(F)$ is algebraic over $K$. In $\mathbb{M}'$ the first claim gives $\tau_x(\iota(F)) = \tau_x(K)$. The invariant $\tau_x(K)$ does not depend on the big field (the Setting), so part 2 gives $\tau_x(K) = \tau_x(F)$. $\square$

**Lemma 9.60.2 (finite cross distances).** Let $\tau_x(F) = 2$, and let $a, b \in \mathbb{M}$ with $F$ algebraic over $K_0(a, b)$. Then $\operatorname{dist}(b, K_0(a)^{ac}) < \infty$ and $\operatorname{dist}(a, K_0(b)^{ac}) < \infty$.

Status: a result of this project from the a8 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Assume $\operatorname{dist}(b, K_0(a)^{ac}) = \infty$. Then $b \in \operatorname{cl}(a)$ by (R5). So $K_0(a, b) \subseteq \operatorname{cl}(a)$, and Lemma 9.60.1 gives $F \subseteq \operatorname{cl}(a)$. Then $\tau_x(F) \le 1$, a contradiction. The second claim follows when we exchange $a$ and $b$. $\square$

This is the argument of the proof of Proposition 9.24.20, condition 4. The new point is that $a$ and $b$ need not lie in $F$.

**Proposition 9.60.3 ($\tau = 0$).** Assume Setting G.

1. $\tau_x(F) = 0$ if and only if $F \subseteq \hat K_0$.
2. If $F \subseteq \hat K_0$, then M($F$) holds, and $\nu$ has local uniformization on $F$.
3. If $m = 1$, then $F \subseteq \hat K_0$. So M and local uniformization hold for each pair of $\mathcal{P}_1$.

Status: a result of this project from the a8 research notes, checked by the referee report on them, with the short proof of part 3 that the report gives. It has the cited input of Theorem 3.57.5, Corollary 3.57.6, (M1) and the proof of Proposition 9.8.6. Part 3 is known in substance: for the data of Target T5 it is Theorem 9.2.4 and Example 9.8.7, part 1, and the local uniformization is a case of [KK09, Theorem 1.5] (Theorem 2.7.7).

This statement is not in Lean.

*Proof.* (1) If $F \subseteq \hat K_0$, then $F \subseteq \operatorname{cl}(\emptyset)$, because $K_0 \subseteq K_0^{ac}$. Conversely, let $F \subseteq \operatorname{cl}(\emptyset)$, and let $y \in F$.

First let $y$ be algebraic over $K_0$. Put $N_0 = h_{F^h}(K_0)$. By (R3) with $H = F^h$, the field $N_0$ is henselian and algebraically maximal. The field $N_0(y) \subseteq F^h$ is a finite extension of $N_0$, and it is immediate, because $F^h$ is immediate over $K_0$. So $N_0(y) = N_0$, and $y \in N_0$. By (R2), $K_0$ is dense in $N_0$, so $y \in \hat K_0$. For this case we did not use that $y \in \operatorname{cl}(\emptyset)$.

Next let $y$ be transcendental over $K_0$, and put $\mu = \operatorname{dist}(y, K_0)$. The field $K_0(y) \subseteq F$ is immediate over $K_0$. Assume $\mu < \infty$. Then $m \ge 2$ by Lemma 3.57.3, part 2. The proof of Proposition 9.8.6 gives $\nu(y - a) < \mu$ for each $a \in K_0^{ac}$. That proof uses only these facts: $K_0(y) \subseteq \hat F$ is immediate over $K_0$, the rank is one, the residue field is $k$, and $m \ge 2$. Its inputs are Remark 3.58.10, Lemma 3.58.4, part 1, and Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$. So $\operatorname{dist}(y, K_0^{ac}) = \mu < \infty$, and $y \notin \operatorname{cl}(\emptyset)$ by (R5). This is a contradiction. So $\mu = \infty$, and $y \in \hat K_0$.

(2) Choose $t_1 \in F$ transcendental over $K_0$, and put $E_1 = K_0(t_1)$. Then $E_1 \subseteq F$ is immediate over $K_0$, and its closure contains $\hat K_0$, hence $F$. Theorem 3.57.5 applies with $s = 2$, and Corollary 3.57.6 gives M($F$) and local uniformization.

(3) Let $m = 1$. Each $y \in F$ is immediate over $K_0$. If $\operatorname{dist}(y, K_0) < \infty$, then $m \ge 2$ by Lemma 3.57.3, part 2. So $\operatorname{dist}(y, K_0) = \infty$, and $y \in \hat K_0$ by part 1 of the same lemma. So $F \subseteq \hat K_0$, and part 2 applies. $\square$

So $\tau = 0$ is exactly the complete case over $K_0$. For the data of Target T5 with $\lambda_2 < \infty$ it does not occur (Proposition 9.8.6). In Setting G it occurs for each $m \ge 1$: for example, take $F = K_0(y_1, y_2)$ with $y_1, y_2 \in \hat K_0$ algebraically independent over $K_0$.

### Part B. The descent when $\tau = 2$

Theorem 9.4.6 needs a base $B$ inside $F$. A henselian presentation $F^h = h(K_0(t'_1, t'_2))$ gives no such base, because neither $t'_1$ nor $t'_2$ needs to lie in $F$. The idea of the next theorem is to change the coordinates one at a time. Each change keeps the henselization and the valuation. The first change takes place over the base $K_0(t'_2)$, which lies in $F^h$ but not in $F$. Lemma 9.4.4 allows such a base. After the first change the base $K_0(s_1)$ lies in $F$, and the second change is Theorem 9.8.9.

**Theorem 9.60.4 (the descent from the henselization when $\tau = 2$).** Assume Setting G with $\tau_x(F) = 2$. Let $t'_1, t'_2 \in F^h$ with $F^h = h(K_0(t'_1, t'_2))$.

1. There is $s_1 \in F$ such that $s_1$ is transcendental over $K_0(t'_2)$, the $K_0(t'_2)$-isomorphism $\varphi_1 \colon K_0(t'_1, t'_2) \to K_0(s_1, t'_2)$ with $\varphi_1(t'_1) = s_1$ keeps $\nu$, and $h(K_0(s_1, t'_2)) = F^h$. If $t'_2$ is good over $k(x, t'_1)$, then $t'_2$ is good over $k(x, s_1)$.
2. There is also $s_2 \in F$ with these properties. The $K_0$-isomorphism $\varphi \colon K_0(t'_1, t'_2) \to K' = K_0(s_1, s_2)$ with $\varphi(t'_i) = s_i$ keeps $\nu$. The field $K'$ lies in $F$, $h(K') = F^h$, and $F/K'$ is finite, so $F \subseteq K'^h$. The elements $(x, s_1, s_2)$ are data of Target T5 for $K'$, and $\Gamma_{K'} = \Gamma_F$. In particular, if $(F, \nu) \in \mathcal{P}_m$, then $K'$ is a T5 field of $F$ (Definition 11.31.9, part 2). The field $F$ is henselian rational over $k$ (Definition 2.6.2), with the transcendence basis $T = (x, s_1, s_2)$.
3. If M($K_0(t'_1, t'_2)$) holds, then M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project from the a8 research notes, checked by the referee report on them, with the repair R1 of the report: the henselizations of Step 1 are taken inside $H = F^h$, and the proof says why the base of Step 1 may lie outside $F$. It has the cited input of Lemmas 9.4.3, 9.4.4, 9.4.5, 9.24.15 and 3.45.8.

This statement is not in Lean.

*Proof.* Put $H = F^h$. It is henselian of rank one, and $\nu$ is not trivial on $K_0$, because $m \ge 1$. The field $H$ has transcendence degree $m + 2$ over $k$, and it is algebraic over $K_0(t'_1, t'_2)$. So $t'_1, t'_2$ are algebraically independent over $K_0$. All henselizations in this proof are taken inside $H$.

Step 1. Put $B_1 = K_0(t'_2) \subseteq H$ and $\eta = t'_1$. Then $\eta$ is transcendental over $B_1$. The field $F$ is algebraic over $K_0(t'_1, t'_2)$, because $F \subseteq F^h$. So Lemma 9.60.2 with $a = t'_2$ and $b = t'_1$ gives $\Lambda_1 = \operatorname{dist}(t'_1, B_1^{ac}) < \infty$. An algebraic closure of $H$ lies in $\mathbb{M}$, and it carries the unique extension of $\nu$ from the henselian field $H$. So $\Lambda_1$ is the distance that Lemma 9.4.4 asks for. By (R2), $F$ is dense in $F^h$. So there is $s_1 \in F$ with $\nu(s_1 - t'_1) > \Lambda_1$.

We check the hypotheses of Lemma 9.4.4 with $H$, $B = B_1$, $\eta = t'_1$ and $\eta' = s_1$. The field $H$ is henselian of rank one, $B_1 \subseteq H$, $\eta$ is transcendental over $B_1$, $\nu$ is not trivial on $B_1(\eta)$, and $\Lambda_1 < \infty$. The field $L = h_H(B_1(t'_1)) = h_H(K_0(t'_1, t'_2))$ is $F^h$ by hypothesis. Also $\eta' = s_1 \in F \subseteq L$. So Lemma 9.4.4 gives $h_H(K_0(s_1, t'_2)) = h_H(B_1(s_1)) = L = F^h$.

Lemma 9.4.4 asks only $B \subseteq H$. This is why the base $K_0(t'_2) \not\subseteq F$ is allowed in Step 1, while Theorem 9.4.6 needs $B \subseteq F$ to land in $F$, which Step 2 supplies.

The field $B_1(t'_1)$ and the bound $\Lambda_1$ are in the situation of Lemma 9.4.2. So Lemma 9.4.3, parts 1 and 2, with $\eta' = s_1$, shows that $s_1$ is transcendental over $B_1$, and that $\varphi_1$ keeps $\nu$.

Goodness. The map $\varphi_1$ fixes $t'_2$ and maps $E' = K_0(t'_1)$ onto $E'' = K_0(s_1)$. The element $t'_2$ is transcendental over $E''$, because $K_0(s_1, t'_2)$ has transcendence degree $m + 2$. By Definition 3.58.2, the approximation type of $t'_2$ over $E'$ is given by three data: the set $\nu(t'_2 - E')$, the balls $\{c \in E' : \nu(t'_2 - c) \ge \gamma\}$, and the values $\nu(f(c))$ for $f \in E'[X]$ and $c \in E'$. The map $\varphi_1$ keeps $\nu$ and fixes $t'_2$. So $\nu(t'_2 - \varphi_1(c)) = \nu(t'_2 - c)$ and $\nu(f^{\varphi_1}(\varphi_1(c))) = \nu(f(c))$ for $c \in E'$ and $f \in E'[X]$, where $f^{\varphi_1}$ is $f$ with $\varphi_1$ applied to the coefficients. So the three data over $E'$ go to the three data over $E''$. In particular $t'_2$ is dense over $E''$ if it is dense over $E'$, and it has the transcendental type over $E''$ if it has it over $E'$. So $t'_2$ is good over $k(x, s_1)$ if it is good over $k(x, t'_1)$. By Lemma 9.24.15, this is the same as goodness over $h(k(x, s_1))$.

Step 2. Put $B_2 = K_0(s_1) \subseteq F$. Then $t'_2$ is transcendental over $B_2$. The field $F$ is algebraic over $K_0(s_1, t'_2)$, because $F \subseteq h(K_0(s_1, t'_2))$. So Lemma 9.60.2 with $a = s_1$ and $b = t'_2$ gives $\Lambda_2 = \operatorname{dist}(t'_2, B_2^{ac}) < \infty$. Choose $s_2 \in F$ with $\nu(s_2 - t'_2) > \Lambda_2$. Lemma 9.4.4 with $B = B_2$, $\eta = t'_2$, $L = h_H(B_2(t'_2)) = F^h$ and $\eta' = s_2 \in L$ gives $h(K_0(s_1, s_2)) = F^h$. Lemma 9.4.3 shows that $s_2$ is transcendental over $B_2$, and that the $B_2$-isomorphism $\varphi_2 \colon K_0(s_1, t'_2) \to K_0(s_1, s_2)$ with $\varphi_2(t'_2) = s_2$ keeps $\nu$. Then $\varphi = \varphi_2 \circ \varphi_1$ is a valued $K_0$-isomorphism with $\varphi(t'_i) = s_i$.

The field $K'$. We have $K' \subseteq F$ and $F \subseteq F^h = h(K')$, so $F$ is algebraic over $K'$. The field $F$ is finitely generated over $k$, so $F/K'$ is finite. The element $s_1$ is transcendental over $K_0$, and $s_2$ is transcendental over $K_0(s_1)$. The fields $K_0(s_1)$ and $K'$ lie in $F$, so they are immediate over $K_0$, and $\Gamma_{K'} = \Gamma_F$. So $(x, s_1, s_2)$ satisfy Definition 9.1.1 for $K'$. The set $T = (x, s_1, s_2)$ is a transcendence basis of $F$ over $k$, and $F$ lies in the henselization of $k(T) = K'$. This is Definition 2.6.2.

(3) By Lemma 9.4.5 applied to $\varphi$, M($K_0(t'_1, t'_2)$) gives M($K'$). The field $F$ is a finite extension of $K'$ inside $K'^h$. So Lemma 3.45.8 gives M($F$), and Lemma 3.45.6 gives local uniformization. $\square$

**Remark 9.60.5 (what is new in Theorem 9.60.4).**

1. Step 2 alone is Theorem 9.8.9, with $b = s_1$ and $\eta = t'_2$. It is Theorem 9.4.6 with a base inside $F$. The new step is Step 1.
2. Example 9.4.16 shows that Lemma 9.4.4 needs $\eta' \in L$. In both steps $\eta' = s_i$ lies in $F \subseteq F^h = L$.
3. Theorem 9.10.16, part 5, Corollary 9.11.9, Proposition 9.24.20 and Proposition 9.24.21, part 3, assume that the base lies in $F$, or that $t'_1 \in F$, or that $h(k(x, t'_1)) = h(k(x, u))$ for some $u \in F$. When $\tau = 2$, Theorem 9.60.4 removes these assumptions.
4. The remark after Theorem 9.4.6 says that $B \subseteq F$ is needed there, because $K = B(\eta')$ need not lie in $F$. This concerns one step. Theorem 9.60.4 uses a second step with a base inside $F$ to land in $F$.
5. The theorem does not apply when $\tau_x(F) \le 1$. Then $F \subseteq \operatorname{cl}(u)$ for some $u$, and one of the distances of Lemma 9.60.2 can be infinite. On the fields of Example 9.8.7 with $\tau = 1$, one order of the coordinates has $\Lambda_1 = \infty$. Part E treats this case.

Status: a remark of this project from the a8 research notes, checked by the referee report on them.

This statement is not in Lean.

### Part C. Consequences on the data with $\tau = 2$

The first corollary says that, when $\tau = 2$, the property M sees only the henselization. Proposition 9.19.3 proved a special case: the field $F_V$ there has the same henselization as $F$, and the same status of M.

**Corollary 9.60.6 (M and (O2) depend only on the henselization when $\tau = 2$).** Let the data of Target T5 be given with $m \ge 1$ and $\tau(F) = 2$. Let $t'_1, t'_2 \in F^h$ with $F^h = h(k(x, t'_1, t'_2))$, and put $G = k(x, t'_1, t'_2)$.

1. $(x, t'_1, t'_2)$ are data of Target T5 for $G$, with $\tau(G) = 2$. Both distances of $F$ and both distances of $G$ are finite. So $F$ and $G$ are data of T5-R.
2. M($F$) holds if and only if M($G$) holds.
3. $F$ lies in (O2) if and only if $G$ lies in (O2). So, for the data of T5-R with a fixed $x$ and $\tau = 2$, the membership in (O2) depends only on $F^h$.

Status: a result of this project from the a8 research notes, checked by the referee report on them, with the repair R2 of the report: the proof cites Remark 9.19.1 for the failure of M on (O2), and Theorem 9.7.2, case 3, for M on cell 3. It holds for the same $x$ only.

This statement is not in Lean.

*Proof.* (1) Lemma 9.6.5, part 1, with $L = N_2$, gives the data for $G$. The field $F$ is algebraic over $G$, because $F \subseteq h(G)$. Lemma 9.24.16 gives $\tau(G) = 2$ and the finite distances of $G$. The same lemma with $(x, t_1, t_2)$ in place of $(x, s_1, s_2)$ gives the finite distances of $F$.

(2) Theorem 9.60.4, part 3, for $F$ and the presentation $(t'_1, t'_2)$, gives M($G$) $\Rightarrow$ M($F$). For the converse, note that $G$ is in Setting G (Lemma 9.1.2), with $\tau_x(G) = 2$. By (R2), $G$ and $F$ are both dense in $F^h$, so $\hat G = \hat F$, and $h(G) = F^h$. Also $t_1, t_2 \in F \subseteq h(G)$ and $h(G) = F^h = h(K_0(t_1, t_2))$. Theorem 9.60.4, part 3, for $G$ and the presentation $(t_1, t_2)$, gives M($F$) $\Rightarrow$ M($G$).

(3) Let $F$ lie in (O2). By Remark 9.19.1, (O2) is the class of the fields of cell 4 with $\tau = 2$ on which M fails. So M($F$) fails, and M($G$) fails by part 2. By part 1, $G$ is a datum of T5-R. M holds on cells 1, 2 and 3 (Theorem 9.7.2, cases 1 to 3; cell 3 is Corollary 3.59.11). So $G$ lies in cell 4. With $\tau(G) = 2$ and the failure of M($G$), Remark 9.19.1 puts $G$ in (O2). The converse is the same argument with $F$ and $G$ exchanged, by the proof of part 2. $\square$

With different bases $x$ the comparison is not covered, because $\tau$ and the class (O) depend on $K_0 = k(x)$.

The next corollary concerns the statements of Definition 9.24.17. Recall that a henselian good pair for $N_2$ is a pair $(t'_1, t'_2)$ in $N_2$ with $N_2 = h(k(x, t'_1, t'_2))$ and $t'_2$ transcendental and good over $k(x, t'_1)$. The statement (TERM) asks for such a pair when $\lambda_1 < \infty$ and $t_2$ has the algebraic type over $N_1$. The statement (SLE$_w$) asks for an exchange pair, which has one coordinate in $F$.

**Corollary 9.60.7 ((TERM) when $\tau = 2$).** Let the data be data of T5-R with $\tau(F) = 2$.

1. If $N_2$ has a henselian good pair $(t'_1, t'_2)$, then $N_2$ has a henselian good pair $(s_1, t'_2)$ with $s_1 \in F$. This pair is an exchange pair of case (a) (Definition 9.4.19). So $F$ does not lie in (O), and M($F$) holds.
2. (TERM) holds for $F$ if and only if (SLE$_w$) holds for $F$.
3. No field of (O2) has a henselian good pair, and (TERM) fails for each field of (O2). If (TERM) holds for all data of T5-R with $\tau = 2$, then (O2) is empty. This uses no answer to Question 3.59.15.

Status: a result of this project from the a8 research notes, checked by the referee report on them, with the wording of the repair R5 of the report.

This statement is not in Lean.

*Proof.* (1) The field $F$ is in Setting G with $\tau_x(F) = 2$. By Definition 9.24.17, part 1, $N_2 = F^h = h(K_0(t'_1, t'_2))$, and $t'_2$ is good over $k(x, t'_1)$. Theorem 9.60.4, part 1, gives $s_1 \in F$ with $N_2 = h(k(x, s_1, t'_2))$, with $t'_2$ transcendental over $k(x, s_1)$, and with $t'_2$ good over $k(x, s_1)$, hence over $h(k(x, s_1))$. So $(s_1, t'_2)$ is a henselian good pair with $s_1 \in F$. Proposition 9.24.20 makes it an exchange pair of case (a). No field of (O) has an exchange pair (Proposition 9.46.1, part 3), so $F$ does not lie in (O). By Proposition 9.24.21, part 1, M($k(x, t'_1, t'_2)$) holds, and Theorem 9.60.4, part 3, gives M($F$).

(2) If (SLE$_w$) holds for $F$, then (TERM) holds for $F$ by Proposition 9.24.19. Conversely, let (TERM) hold for $F$, and assume the hypothesis of (SLE$_w$): $\lambda_1 < \infty$, and $t_2$ has the algebraic type over $E$. By Proposition 9.24.18, part 1, $t_2$ has the algebraic type over $N_1$. So (TERM) gives a henselian good pair, and part 1 gives an exchange pair. So (SLE$_w$) holds for $F$.

(3) Let $F$ lie in (O2). Then $F$ lies in (O), so part 1 shows that $N_2$ has no henselian good pair. The field $F$ lies in cell 4, so $\lambda_1 < \infty$ and $t_2$ has the algebraic type over $E$, hence over $N_1$ (Proposition 9.24.18, part 1). So the hypothesis of (TERM) holds for $F$ and its conclusion fails. If (TERM) holds for all data of T5-R with $\tau = 2$, then no field lies in (O2). $\square$

We state precisely what part 3 says about (TERM). It does not show that (TERM) is false. Section 9.79 shows that (TERM) is false at a field with $\tau = 1$ (Corollary 9.79.5). (TERM) on the data with $\tau = 2$ stays open. (TERM) is false if and only if some datum of T5-R in cell 4 has no henselian good pair (Proposition 9.24.18, part 3), and part 3 shows that this is so if (O2) is not empty. The consequence for the proof tree is this. By Remark 9.19.1, (O2) is empty if and only if M holds on each field of cell 4 with $\tau = 2$. So (TERM) for the data with $\tau = 2$ implies T5-R on the part of cell 4 with $\tau = 2$. So (TERM) on $\tau = 2$ is not weaker than T5-R on $\tau = 2$. In Proposition 9.24.34, part 3, (TERM) and (SEP) for the data with $\tau = 2$ give (HR-R), and the input (TERM) already contains the statement that (O2) is empty. The two routes "(TERM) for (HR-R)" and "(O2) is empty for M" meet on $\tau = 2$.

The next corollary applies Theorem 9.60.4 to a pair of $\mathcal{P}_m$. Proposition 11.31.11 gives IGU($m$) from T5-M($m$), Target T5-HR and Question 3.59.15. On the part with $\tau = 2$ the question is not needed.

**Corollary 9.60.8 (the descent on $\mathcal{P}_m$ when $\tau = 2$).** Let $(F, \nu) \in \mathcal{P}_m$ with $m \ge 1$, let $x \in F^m$ have values that form a basis of $\Gamma_F$, and let $\tau_x(F) = 2$. Let $K = k(x, t_1, t_2)$ be a T5 field of $F$; such a field exists by Theorem 11.31.12, part 1.

1. $\tau(K) = 2$, and $\lambda_1(K) < \infty$ and $\lambda_2(K) < \infty$. So the data of $K$ are data of T5-R.
2. Let (HR-R) hold for the data of $K$. Then $F$ has a T5 field $K'$ with the same $x$ and $F \subseteq K'^h$. This is condition (c) of Theorem 11.31.12, part 2, obtained without T5-M($m$).
3. In part 2, let $t'_1, t'_2$ be the elements that (HR-R) gives, and put $F' = k(x, t'_1, t'_2)$. Then $F'$ is a datum of T5-R with $\tau(F') = 2$. If M($F'$) holds, then M($F$) and M($K'$) hold, and $F$ has a full good ring of corank $2$ (Lemma 11.31.3).

So (HR-R) and T5-R, both for the data with $\tau = 2$ and this $m$, give M($F$) and a full good ring for each $(F, \nu) \in \mathcal{P}_m$ that has a basis $x$ with $\tau_x(F) = 2$. Question 3.59.15 is not used, Target T5-HR for the data with $\lambda_2 = \infty$ is not used, and $F/K$ need not be separable.

Status: a result of this project from the a8 research notes, checked by the referee report on them, with the repair R3 of the report: the proof names the big field, cites that $\tau$ does not depend on the big field, and states that $\iota(F)$ is in Setting G with henselizations inside its completion.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.60.1, part 2, $\tau(K) = \tau_x(F) = 2$. Lemma 9.24.16, applied to the data of $K$ with $(s_1, s_2) = (t_1, t_2)$, gives the finite distances.

(2) The big field is $\mathbb{M}_0$, the completion of the algebraic closure $\tilde\Omega$ of $\hat K$ of Definition 9.1.5 for the data of $K$. Put $N_2 = h(K) \subseteq \hat K$. As in the proof of Proposition 11.31.11, there is an embedding $\iota$ of $F^h$ into $\tilde\Omega$ over $K$ that respects the valuations. The field $L = \iota(F^h)$ is finite over $N_2$, and it is immediate over $N_2$ by Proposition 11.31.10, part 1. By part 1, the data of $K$ are data of T5-R, so (HR-R) gives $t'_1, t'_2 \in L$ with $L = h(k(x, t'_1, t'_2))$ inside $L$.

Put $G = \iota(F)$. The map $\iota$ is a valued $K$-isomorphism from $F$ onto $G$, so $G$ is in Setting G with the same $x$. Let $\hat G$ be the closure of $G$ in $\mathbb{M}_0$. Then $\mathbb{M}_0$ is a big field for $G$, and we take the henselizations of subfields of $G$ inside $\hat G$. By (R2), $F$ is dense in $F^h$, so $G$ is dense in $L$, and $L \subseteq \hat G$. The field $L$ is henselian, because it is finite over $N_2$. So $h(G) \subseteq L$ by (R6). The field $\iota^{-1}(h(G))$ is a henselian subfield of $F^h$ that contains $F$, so it contains $F^h$ by (R6). So $h(G) = L$. By Lemma 9.60.1, part 3, $\tau_x(G) = \tau_x(K) = 2$ in $\mathbb{M}_0$.

So Theorem 9.60.4 applies to $G$ with the presentation $L = h(K_0(t'_1, t'_2))$. Part 2 of the theorem gives a T5 field $K'' = K_0(s_1, s_2) \subseteq G$ with $G \subseteq K''^h$ and $\Gamma_{K''} = \Gamma_G$. Put $K' = \iota^{-1}(K'')$. Then $K' \subseteq F$, the elements $(x, \iota^{-1}(s_1), \iota^{-1}(s_2))$ are data of Target T5 for $K'$, $\Gamma_{K'} = \Gamma_F$, and $F/K'$ is finite. The field $\iota^{-1}(h(K'')) = \iota^{-1}(L) = F^h$ is a henselization of $K'$ (R6), so $F \subseteq K'^h$.

(3) Lemma 9.6.5, part 1, shows that $(x, t'_1, t'_2)$ are data of Target T5 for $F'$. The field $K$ is algebraic over $F'$, because $K \subseteq L = h(F')$. Lemma 9.24.16 gives $\tau(F') = 2$ and the finite distances of $F'$. So $F'$ is a datum of T5-R with $\tau(F') = 2$. Assume M($F'$). Theorem 9.60.4, part 3, for $G$ gives M($G$). Lemma 9.4.5 for $\iota^{-1}$ gives M($F$). Lemma 9.4.5 for the valued isomorphism $F' \to K''$ of Theorem 9.60.4, part 2, and for $\iota^{-1}$ gives M($K'$). Lemma 11.31.3 gives the full good ring, as in the proof of Theorem 11.31.12, part 2. $\square$

The last corollary of this part is the descent that the remark after Lemma 9.6.5 asks for, in the case $L = N_2$.

**Corollary 9.60.9 (Question 3.59.15 for a henselian presentation).** Assume Setting G with $\tau_x(F) = 2$. Let $F \subseteq F' \subseteq F^h$ with $F'/F$ finite, and assume that $F' = k(x, t'_1, t'_2)$ for some $t'_1, t'_2 \in F^h$. If M($F'$) holds, then M($F$) holds. In particular, let the data of Target T5 be given with $\tau(F) = 2$, and let $t'_1, t'_2 \in N_2$ with $N_2 = h(k(x, t'_1, t'_2))$. Then M($k(x, t'_1, t'_2)$) gives M($F$).

Status: a result of this project from the a8 research notes, checked by the referee report on them. It is part 1 of Corollary A4 of those notes. The general case of Question 3.59.15 when $\tau = 2$ stays open.

This statement is not in Lean.

*Proof.* The field $h(F')$ contains $F$ and lies in $F^h$, so $h(F') = F^h$ by (R6). So $F^h = h(K_0(t'_1, t'_2))$, and Theorem 9.60.4, part 3, applies. For the second claim, $F \subseteq N_2$, so $F$ lies in Setting G (Lemma 9.1.2). $\square$

Corollary 9.60.9 does not answer Question 3.59.15 for all $F'$ when $\tau = 2$. A field $F'$ with M can have a good ring whose parameters do not lie in $F$, and $\tau$ depends on the choice of these parameters. To move them into $F$ one would need to change all $m + 2$ coordinates. Lemma 9.4.4 changes one coordinate over a base that contains the others, and it needs a finite distance of that coordinate to the algebraic closure of the base. For a coordinate in the closure of the others this distance is infinite.

### Part D. The separable closure criterion for general fields

Theorem 9.5.16 is stated for the data of Target T5. Its proof uses only that $F$ is finitely generated over $K_0$, that $F^h$ is immediate over $K_0$, and that $\operatorname{trdeg}_kF = m + 2$. So it holds in Setting G. We also add the case of an infinite distance.

**Proposition 9.60.10 (the separable closure criterion in Setting G).** Assume Setting G. Let $u \in F^h$ be transcendental over $K_0$, and let $F$ be separable algebraic over $L_u$: each element of $F$ is separable algebraic over $L_u$. Then M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project from the a8 research notes, checked by the referee report on them. It has the cited input of Theorems 4.1.2, 4.2.9 and 3.57.5, Corollary 3.57.6, (M1) and Lemma 9.5.4, as Theorem 9.5.16 has.

This statement is not in Lean.

*Proof.* Put $B = k(x, u)$ and $N = h(B) \subseteq F^h$. By Lemma 9.8.2, part 4, $L_u \subseteq \hat F$, and $L_u$ is the closure $\hat N$ of $N$. So the hypothesis is condition (ii) of Theorem 9.5.16.

Case $\operatorname{dist}(u, K_0) < \infty$. Then $m \ge 2$ (Lemma 3.57.3, part 2). We follow the proof of Theorem 9.5.16, "(ii) implies (i)" and "M($F$)", with one change. Let $y_1, \dots, y_r$ generate $F$ over $K_0$. The field $\hat N(F) = \hat N(y_1, \dots, y_r)$ is a finite separable extension of $\hat N$. The field $K_0$ is infinite, so the primitive element theorem gives $c_1, \dots, c_r \in K_0$ such that $\xi = \sum_ic_iy_i \in F$ is a primitive element. The rest of that proof does not use $t_1$ or $t_2$. Krasner's lemma (Theorem 4.2.9) and Lemma 9.5.4 with $K = F^h$ give $a \in F^h$, separable algebraic over $B$, with $\hat N(a) = \hat N(F)$. Here Lemma 9.5.4 applies because $a \in \hat N(\xi) \subseteq \hat F$, and this uses $u \in F^h$. Theorem 4.1.2 for $F_2 = B(a)$ gives $V' \in F^h$ with $\operatorname{dist}(V', K_0) < \infty$ and $h(K_0(V')) = h(F_2)$. The closure of $K_0(V')$ is $\hat N(a)$, and it contains $F$. Theorem 3.57.5 with $t_1 = V'$ and $s = 2$, and Corollary 3.57.6, give M($F$) and local uniformization.

Case $\operatorname{dist}(u, K_0) = \infty$. Then $u \in \hat K_0$, so $L_u = \hat K_0$. Put $N_0 = h(K_0) \subseteq F^h$. By (R2), $\hat N_0 = \hat K_0$. The Krasner argument of the first case uses only that $N$ is henselian and dense in $\hat N$. So it runs with $N_0$ in place of $N$ and $K_0$ in place of $B$. It gives $a \in F^h$, separable algebraic over $K_0$, with $\hat N_0(a) = \hat N_0(F)$. The field $N_0(a) \subseteq F^h$ is finite and immediate over $N_0$, and $N_0$ is algebraically maximal (R3). So $a \in N_0$, $\hat N_0(F) = \hat N_0$, and $F \subseteq \hat K_0$. Proposition 9.60.3, part 2, gives M($F$) and local uniformization. $\square$

The last claim of Theorem 9.5.16 also holds in Setting G. Let $u \in F^h$ with $\operatorname{dist}(u, K_0) < \infty$, put $B = k(x, u)$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. Then $F$ is separable algebraic over $L_u$ if and only if $\eta$ is separable algebraic over $L_u$. The proof there uses only that a henselization is separable algebraic over its field.

Section 9.66 removes the word "separable", allows $u \in \hat F$, and gives (C) at an element of $F$ (Theorem 9.66.1).

**Corollary 9.60.11 (one infinite distance and a separable extension).**

1. Assume Setting G. Let $K = K_0(y, t) \subseteq F$ with $F/K$ finite and separable, $y$ transcendental over $K_0$, and $t$ in the closure of $K_0(y)$. Then M($F$) holds, and $\nu$ has local uniformization on $F$.
2. Let $(F, \nu) \in \mathcal{P}_m$, and let $K = k(x, t_1, t_2)$ be a T5 field of $F$ with $F/K$ separable. If $\lambda_1(K) = \infty$ or $\lambda_2(K) = \infty$, then M($F$) holds, and $F$ has a full good ring of corank $2$. No hypothesis is needed.

Status: a result of this project from the a8 research notes, checked by the referee report on them, with the repair R7 of the report: part 1 states the general form with Setting G for $F$, and the text below states that part 2 of Problem 11.31.13 is solved when one distance is infinite. It has the cited input of Proposition 9.60.10.

This statement is not in Lean.

*Proof.* (1) The element $t$ lies in $L_y$, so $K \subseteq L_y$. Each element of $F$ is separable algebraic over $K$, hence over $L_y$. The element $y \in F \subseteq F^h$ is transcendental over $K_0$. Proposition 9.60.10 with $u = y$ gives the claim.

(2) If $\lambda_2(K) = \infty$, then $t_2$ lies in the closure of $K_0(t_1)$, and part 1 applies with $y = t_1$ and $t = t_2$. If $\lambda_1(K) = \infty$, then $t_1 \in \hat K_0$, which lies in the closure of $K_0(t_2)$, and part 1 applies with $y = t_2$ and $t = t_1$. The full good ring follows from Lemma 11.31.3, as in the proof of Theorem 11.31.12, part 2. $\square$

We list the consequences.

- Proposition 11.34.7, part 1: its last sentence holds with no hypothesis (Example 9.60.12, part 1).
- Problem 11.31.13, part 2: it is solved when $\lambda_1 = \infty$ or $\lambda_2 = \infty$. The field $F = K(\theta)$ is an Artin-Schreier extension of $K$, so $F/K$ is separable, and $F$ is immediate over $K$ in the defect case, so $(F, \nu) \in \mathcal{P}_2$ and $K$ is a T5 field of $F$. Part 2 gives a full good ring.
- Proposition 11.31.10, part 4, gives $F \subseteq K^h$ when both distances are infinite and $F/K$ is separable. Corollary 9.60.11 gives M($F$) when one distance is infinite, also when $F \not\subseteq K^h$.
- In IGU($m$) the hypothesis M($K$) is not needed when $\lambda_1(K) = \infty$ or $\lambda_2(K) = \infty$.
- For M on $\mathcal{P}_m$, Target T5-HR for the data with $\lambda_2 = \infty$ is not needed. Choose a T5 field $K$ with $F/K$ separable (Theorem 11.31.12, part 1). If $\lambda_2(K) = \infty$, Corollary 9.60.11 applies.

The route through Lemma 9.5.4 needs the separability of $F/K$: Example 9.5.25 shows that Lemma 9.5.4 fails for inseparable elements. Theorem 11.31.12, part 1, gives a T5 field with $F/K$ separable.

**Example 9.60.12 (the dense generator and a decided defect step).**

1. In Proposition 11.34.7, part 1, let $K = K_0(y, t)$ with $t$ in the closure of $K_0(y)$, and let $F = K(\theta)$ be an Artin-Schreier step in case 3 of Proposition 3.50.12. Then M($F$) holds, and $F$ has a full good ring of corank $2$. The hypothesis M($K''$) of that proposition is not needed.
2. In Example 11.34.8, the data $(u_1, u_2, t_1, z)$ of $K$ have $\lambda_2 = \infty$, and $F = K(\vartheta)$ is a separable extension of degree $2$ with $\vartheta \notin K^h$. So $a = 1$ in Proposition 11.31.10, and part 4 of that proposition does not apply. Corollary 9.60.11, part 2, gives M($F$). This agrees with part 5 of Example 11.34.8.

Status: a result of this project from the a8 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The extension $F/K$ has degree $p$ and is separable, because it is an Artin-Schreier extension. It is immediate in case 3, so $\Gamma_F = \Gamma_K$, and $F$ is in Setting G with the basis $x$ of $K$. The element $y$ is transcendental over $K_0$, because $K$ has transcendence degree $m + 2$ over $k$. Corollary 9.60.11, part 1, gives M($F$), and Lemma 11.31.3 gives the full good ring. (2) By Example 11.34.8, parts 1 and 2, $K$ is a T5 field of $F$ with $\lambda_2 = \infty$, and $[F : K] = 2 = p$, so $F/K$ is separable. Since $\vartheta \notin K^h$, we have $F \not\subseteq K^h$, so $a \ne 0$, and $[F^h : K^h] \le 2$ gives $a = 1$. Corollary 9.60.11, part 2, applies. $\square$

### Part E. What remains when $\tau = 1$

When $\tau = 1$, Theorem 9.60.4 does not apply, because one of the cross distances can be infinite. The next proposition shows how far Step 1 of its proof still goes. Given a presentation with M, the problem reduces to the gap of Theorem 9.4.6 at an element of $F$, or to a presentation in which each coordinate lies in the closure of the other.

**Proposition 9.60.13 ($\tau = 1$: a henselian presentation gives the gap at an element of $F$).** Assume Setting G with $\tau_x(F) = 1$. Let $t'_1, t'_2 \in F^h$ with $F^h = h(K_0(t'_1, t'_2))$ and M($K_0(t'_1, t'_2)$). Then $t'_1 \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(t'_1)$.

1. Let $t'_1 \notin \operatorname{cl}(t'_2)$. Then there is $s \in F$ with $h(K_0(s, t'_2)) = F^h$, M($K_0(s, t'_2)$), $s \notin \operatorname{cl}(t'_2)$ and $t'_2 \in \operatorname{cl}(s)$. Exactly one of the following holds.
   - (i) $t'_2$ is algebraic over $L_s$, equivalently $F$ is algebraic over $L_s$, separable or not. Then (C) holds at an element of $F$, and M($F$) holds (Proposition 9.60.10 in the separable case, Theorem 9.66.1 in general).
   - (ii) $t'_2$ is transcendental over $L_s$. Then $\operatorname{dist}(t'_2, K_0(s)) < \infty = \operatorname{dist}(t'_2, K_0(s)^{ac})$, and $B = K_0(s) \subseteq F$ and $\eta = t'_2$ have $F \subseteq h(B(\eta))$ and M($B(\eta)$), but Theorem 9.4.6 does not apply to them. This is the gap of Theorem 9.4.6 and Corollary 9.5.18, with the base $B = K_0(s) \subseteq F$. In this case M($F(t'_2)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_2)$.
2. The same holds with $t'_1$ and $t'_2$ exchanged.
3. Let $t'_1 \in \operatorname{cl}(t'_2)$ and $t'_2 \in \operatorname{cl}(t'_1)$. Then both distances $\operatorname{dist}(t'_1, K_0(t'_2)^{ac})$ and $\operatorname{dist}(t'_2, K_0(t'_1)^{ac})$ are infinite, so Lemma 9.4.4 applies to neither coordinate. M($F^+$) holds for $F^+ = F(t'_1, t'_2)$, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F^+$. We do not know whether it holds.
4. Let $(t'_1, t'_2)$ be a henselian good pair, that is, let $t'_2$ be good over $K_0(t'_1)$. If $t'_2 \in \operatorname{cl}(t'_1)$, in particular if $t'_1 \notin \operatorname{cl}(t'_2)$ or the presentation is bi-closed, then $t'_2 \in L_{t'_1}$, and (C) holds at $t'_1$. If $F$ has neither (C) nor a datum of Theorem 9.4.6, then $t'_2 \notin \operatorname{cl}(t'_1)$ and $t'_1 \notin F$, and part 2, applied with the move of $t'_2$, ends in case (ii).

Status: a result of this project from the a8 research notes, checked by the referee report on them, with the repair R6 of the report: case (ii) is stated with the data of Theorem 9.4.6 and Corollary 9.5.18 for the base $K_0(s) \subseteq F$. It has the cited input of Lemma 9.8.3 and Theorem 9.8.4, which are known after [Te]. It is sharpened by the gap1 research notes and their referee report: case (i) covers the inseparable case through Theorem 9.66.1, the dichotomy has a direct proof in place of the last claim of Theorem 9.5.16, and part 4 is new. If the pair is not of kind (K1), M($F$) fails (Corollary 9.77.3), so these instances of Question 3.59.15 in parts 1 (ii) and 3 are negative.

This statement is not in Lean.

*Proof.* Since $\tau_x(F) = 1$, there is $u \in \mathbb{M}$ with $F \subseteq \operatorname{cl}(u)$. By Lemma 9.60.1, $t'_1, t'_2 \in F^h \subseteq \operatorname{cl}(u)$. Theorem 9.8.4 gives $t'_1 \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(t'_1)$.

(1) The element $s$. Since $t'_1 \notin \operatorname{cl}(t'_2)$, (R5) gives $\Lambda = \operatorname{dist}(t'_1, K_0(t'_2)^{ac}) < \infty$. Step 1 of the proof of Theorem 9.60.4 used $\tau = 2$ only to get this finite distance. So it gives $s \in F$ with $\nu(s - t'_1) > \Lambda$ and $h(K_0(s, t'_2)) = F^h$, and a valued $K_0(t'_2)$-isomorphism $K_0(t'_1, t'_2) \to K_0(s, t'_2)$. Lemma 9.4.5 gives M($K_0(s, t'_2)$).

The element $s$ is not in $\operatorname{cl}(t'_2)$. Put $M = \operatorname{cl}(t'_2)$. It is complete and algebraically closed, and it contains $K_0$. The field $K_0(t'_2)^{ac}$ is dense in $M$, so $\operatorname{dist}(t'_1, M) = \Lambda$. Lemma 9.8.3, part 1, with $t'_1 \notin M$ in the place of $s$ and with $a = s$, gives $s \notin M$.

The element $t'_2$ is in $\operatorname{cl}(s)$. We have $s \in F \subseteq \operatorname{cl}(u)$ and $t'_2 \in \operatorname{cl}(u)$. By Theorem 9.8.4, $s \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(s)$, and the first is excluded. Then $\operatorname{cl}(s, t'_2) = \operatorname{cl}(s)$ by (R4), and it contains $F$ by Lemma 9.60.1.

The two cases. The element $s$ does not lie in $\hat K_0$, because $\hat K_0 \subseteq \operatorname{cl}(t'_2)$. So $\operatorname{dist}(s, K_0) < \infty$. Put $B = K_0(s)$. First let $\operatorname{dist}(t'_2, B) = \infty$. Then $t'_2 \in L_s$. The field $L_s \subseteq \hat F$ is complete, hence henselian (R1), and it contains $B(t'_2)$. So it contains $h(B(t'_2)) = F^h$ by (R6), and $F \subseteq L_s$. So (i) holds, and (ii) fails. In general, $t'_2$ is algebraic over $F$, and $F$ is algebraic over $B(t'_2)$. So $F$ is algebraic over $L_s$ if and only if $t'_2$ is algebraic over $L_s$. Let $t'_2$ be transcendental over $L_s$. Then $t'_2 \notin L_s$, so $\operatorname{dist}(t'_2, B) < \infty$. Since $t'_2 \in \operatorname{cl}(s)$, (R5) gives $\operatorname{dist}(t'_2, B^{ac}) = \infty$. So exactly one of (i) and (ii) holds. In case (i), if $F$ is separable algebraic over $L_s$, Proposition 9.60.10 with $u = s$ gives M($F$). In general, $s \notin \operatorname{cl}(\emptyset)$, because $\operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(t'_2)$. So Theorem 9.66.1, part 2, with $u = s$ gives (C) at an element of $F$ and M($F$). In case (ii), Theorem 9.4.6 needs $\operatorname{dist}(\eta, B^{ac}) < \infty$, which fails.

The field $F(t'_2)$ lies in $F^h = h(B(t'_2))$. It is finitely generated and algebraic over $B(t'_2)$, so it is finite over $B(t'_2)$. Lemma 3.45.8 gives M($F(t'_2)$). The last statement of (ii) is then the definition of a positive answer to Question 3.59.15 for $F \subseteq F(t'_2)$.

(2) The proof is the same.

(3) The distances are infinite by (R5). The field $F^+$ lies in $F^h = h(K_0(t'_1, t'_2))$, and it is finite over $K_0(t'_1, t'_2)$. Lemma 3.45.8 gives M($F^+$).

(4) Let $t'_2 \in \operatorname{cl}(t'_1)$. Lemma 9.66.3 gives $t'_2 \in L_{t'_1}$. The field $L_{t'_1} \subseteq \hat F$ is complete, hence henselian (R1), and it contains $K_0(t'_1, t'_2)$. So it contains $F^h$ by (R6), and (C) holds at $t'_1$. If $t'_1 \notin \operatorname{cl}(t'_2)$, then $t'_2 \in \operatorname{cl}(t'_1)$ by the first claim. The second claim is Corollaries 9.66.9 and 9.66.11. $\square$

On the data of T5-R, the part of $\tau = 1$ on which M is open is the class (O) with $\tau = 1$, the class (O1) after the exchange of Theorem 9.11.10. Proposition 9.60.13 does not decide this class. It shows that, given a presentation with M, the problem for $\tau = 1$ on any field of Setting G is the gap at an element of $F$, or the bi-closed case of part 3. The bi-closed case of part 3 is a property of the presentation $t'$, not of the data of $F$. A field of (O1) whose data are not bi-closed can a priori have a bi-closed presentation. By part 4, on a field with neither (C) nor a datum of Theorem 9.4.6, a bi-closed presentation is not a henselian good pair, and on a field of kind (K3) there is no henselian good pair at all (Theorem 9.74.8). For a subfield $K = k(x, a, b) \subseteq F$ with $h(K) = F^h$, Theorem 9.66.6 makes the analogy exact: if M($K$) holds and $F$ is in (O), then the data $(x, a, b)$ are bi-closed. On the fields of (O) of full $p$-degree with $\tau = 1$, every henselian presentation is again data of T5-R of full $p$-degree with both derivations continuous (Lemma 9.73.5).

**Remark 9.60.14 (Corollary 9.60.7 at $\tau = 1$).** Let the data be data of T5-R with $\tau(F) = 1$, and let $(t'_1, t'_2)$ be a henselian good pair for $N_2$. By Theorem 9.8.4, $t'_1 \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(t'_1)$. If $t'_2 \in \operatorname{cl}(t'_1)$, then $t'_2$ is dense over $k(x, t'_1)$, because a good element inside a closure is dense (Lemma 9.66.3). So $F \subseteq N_2 \subseteq L_{t'_1}$, (C) holds, $F$ is not in (O), and M($F$) holds. In particular, let $t'_1 \notin \operatorname{cl}(t'_2)$, and let $(s, t'_2)$ with $s \in F$ be the pair that Step 1 of the proof of Theorem 9.60.4 gives. It fails condition 4 of Definition 9.4.19 unless $t'_2 \in F$. This failure does no harm: $t'_2$ is dense over $k(x, s)$, and (C) holds at $s$. Now let $t'_2 \notin \operatorname{cl}(t'_1)$. Then $\operatorname{dist}(t'_1, k(x, t'_2)^{ac}) = \infty$, and Step 1 cannot move $t'_1$. If $t'_1 \in F$, then $(k(x, t'_1), t'_2)$ is a datum of Theorem 9.4.6 and an exchange pair of case (a) (Corollary 9.66.10). If $t'_1 \notin F$, Step 2 moves $t'_2$ to some $s \in F$. The pair $(s, t'_1)$ satisfies conditions 1 to 3 of Definition 9.4.19 in case (b), and it fails condition 4. Then (C) holds, or the pair is in the configuration (R) of Section 9.66 (Corollary 9.66.9). On (O1) only configuration (R) occurs (Corollary 9.66.11). So the argument of Corollary 9.60.7 does not reach (O1), and configuration (R) is the reason. When $\tau = 1$, (TERM) and (SLE$_w$) can still differ. On a field of (O1), (SLE$_w$) fails (Proposition 9.46.1, part 3), and (TERM) holds exactly when $N_2$ has a henselian good pair. Such a pair breaks the exchange property of $u \mapsto \operatorname{cl}(u)$ inside $F^h$ (Proposition 9.66.13). (TERM) with the exchange property (EX-O) empties the part of (O) with $\tau = 1$, and under (TERM) the two statements are equivalent (Corollary 9.66.14).

Status: a remark of this project. The first version, from the referee report on the a8 research notes, gave the failure of condition 4 at $(s, t'_2)$ as the reason. That reason is wrong. The gap1 research notes and their referee report correct it.

This statement is not in Lean.

Section 9.71 takes up the case $\tau = 1$ from the side of the exchange property. (TERM) on the fields of (O) with $\tau = 1$ together with the exchange property (EX-O) shows that (O) has no field with $\tau = 1$, and under (TERM) the two statements are equivalent (Corollary 9.66.14 and Proposition 9.71.2, parts 2 and 4). Exchange for all data of T5-R with $\tau = 1$ is false (Theorem 9.71.8).

### Part F. Corrections to Sections 9.24 and 9.48

Some remarks in Sections 9.24 and 9.48 are wrong or empty after Corollaries 9.60.6 and 9.60.7. The texts of those sections now carry short corrections with pointers to this section. Here we state what was wrong and why.

The main argument has one line. Let $F$ lie in (O2), and let $(t'_1, t'_2)$ be a henselian good pair for $N_2$. Step 1 of the proof of Theorem 9.60.4 gives a henselian good pair $(s_1, t'_2)$ with $s_1 \in F$, and Corollary 9.24.22, part 3, excludes such a pair on (O2). So no field of (O2) has a henselian good pair.

The wrong remarks rest on one misreading. Corollary 9.24.22, part 3, excludes henselian good pairs whose first coordinate generates the same first level as an element of $F$. The remarks read this as leaving room for pairs whose first coordinate is far from $F$. When $\tau = 2$ there is no such room, because Theorem 9.60.4, part 1, moves any first coordinate into $F$ and keeps the henselization and the goodness.

- Section 9.24, the paragraph after Corollary 9.24.22. It said that on (O2) a henselian good pair must have its first coordinate far from $F$, and that (TERM) on (O2) needs a construction that the handbook does not have. This is wrong. On (O2) no henselian good pair exists, so no construction of any kind gives (TERM) on (O2) (Corollary 9.60.7, part 3).
- Section 9.24, the paragraph after Proposition 9.24.20. It said that (TERM) and (SLE$_w$) differ in one point, and that M is decided at this point. As a statement about the definitions this is true. As a statement of content it is wrong when $\tau = 2$: there the two statements are equivalent for each field (Corollary 9.60.7, part 2). It is right when $\tau = 1$, where the difference lies on the fields of (O1) with a henselian good pair in configuration (R) (Remark 9.60.14 and Section 9.66).
- Section 9.24, the paragraph after Proposition 9.24.18. It said that (TERM) cannot tell a field of (O2) from a field outside (O2) with the same henselization. For the data of T5-R with the same $x$ no such two fields exist (Corollary 9.60.6, part 3). The conclusion of (TERM) depends only on $F^h$, but when $\tau = 2$ so does the membership in (O2). Proposition 9.24.24, part 5, stays correct, because all its fields lie in (O2), but its point is void in the same way.
- Corollary 9.24.22, part 2. Its hypothesis, a field of (O2) for which (TERM) holds, is never satisfied. The part is true and empty, and the first case of its last sentence holds whenever (O2) is not empty.
- Corollary 9.24.22, part 1, and Proposition 9.24.24, part 4. For the conclusion that (O2) is empty, Question 3.59.15 is not needed: (TERM) alone gives it (Corollary 9.60.7, part 3). Question 3.59.15 is still used for M on the data with $\tau = 1$.
- Proposition 9.24.24, part 2. Its hypothesis is never satisfied, so the part is empty.
- Remark 9.24.25. It said that no implication between FIN and (TERM) on (O2) is known in either direction. (TERM) fails on each field of (O2), so the implication from (TERM) on (O2) to FIN on (O2) holds with an empty hypothesis. The converse is not known.
- Section 9.24, "What is open". It called Question 3.59.15 the bridge from (TERM) to M. When $\tau = 2$ no bridge is needed (Theorem 9.60.4 and Corollary 9.60.7). The text is right only for $\tau = 1$.
- Section 9.48, the second point after Question 9.48.12. It said that on (O2) a pair with (i) and (ii) is a henselian good pair whose first level is not $h(k(x, u))$ for any $u \in F$. In fact no such pair exists on (O2). So Question 9.48.12 has a negative answer for each field of (O2), and a positive answer for all data of cell 4 forces (O2) to be empty. So that positive answer is at least as strong as T5-R on the part of cell 4 with $\tau = 2$. The status line of the question, "a sufficient target", stays true.
- Example 9.48.11, part 3. Its last sentences said that a pair of generators as in Corollary 9.48.10 would have a first coordinate that generates no first level $h(k(x, u))$ with $u \in F$. The right statement is stronger: on (O2) no pair of generators satisfies the hypotheses of Corollary 9.48.10, or those of Proposition 9.48.9, part 2.
- Section 9.48, the introduction and "The next step". They reduce (TERM) to a relative henselian rationality question over a first level. When $\tau = 2$ each such reduction also decides whether (O2) is empty.

Some status lines were not wrong when written, but they are now out of date. The remark after Lemma 9.6.5 and the paragraph after Proposition 9.24.21 ask for a descent inside $L$; for $L = N_2$ and $\tau = 2$ it is Theorem 9.60.4, part 3 (Corollary 9.60.9). Proposition 11.34.7, part 1, needs no hypothesis for its last sentence (Example 9.60.12). Proposition 14.9.14, part 4, and Problem 11.31.13, part 2, are partly settled by Corollaries 9.60.8 and 9.60.11.

### What stays open

- Question 3.59.15 when $\tau = 1$, in case (ii) of Proposition 9.60.13, part 1 ($t'_2$ transcendental over $L_s$), and in the bi-closed case of part 3. Section 9.66 splits it into the kinds (K1) to (K4), and Section 9.74 reduces (K3) and (K4) to (TERM), (SEP), (N1) and (N2) on $\tau = 1$.
- Whether (O2) is empty, and the classes (N1) and (N2) of Section 9.46. Status note: Section 9.105 proves (N1) (Corollary 9.105.51, part 4).
- (HR-R) for the data with $\tau = 2$. With T5-R it would give M on the part of $\mathcal{P}_m$ with $\tau = 2$ (Corollary 9.60.8).
- Question 3.59.15 for all $F'$ when $\tau = 2$, when the parameters of a good ring of $F'$ do not lie in $F$ (the text after Corollary 9.60.9).
- Whether M on $\mathcal{P}_m$ gives a henselian presentation $F^h = h(k(x, t'))$ with M($k(x, t')$) for every basis $x$ with $\tau_x(F) = 2$.

### Exercises

1. Let $F$ be in Setting G, and let $G \subseteq \mathbb{M}$ be a finite extension of $F$ with the same $x$. Show that $\tau_x(G) = \tau_x(F)$. *Hint:* $\operatorname{cl}(S)$ is algebraically closed (Lemma 9.8.2, part 1).
2. Let $m = 1$, and let $F = K_0(y_1, y_2)$ be in Setting G. Show that $y_1, y_2 \in \hat K_0$, and that $\tau_x(F) = 0$. *Hint:* Lemma 3.57.3, part 2, says that a finite distance needs $m \ge 2$.
3. In the proof of Theorem 9.60.4, Step 1 uses the base $B_1 = K_0(t'_2)$, which need not lie in $F$. Explain why Theorem 9.4.6 cannot be used in Step 1, and why Lemma 9.4.4 can. *Hint:* compare the hypotheses $k \subseteq B \subseteq F$ of Theorem 9.4.6 and $B \subseteq H$ of Lemma 9.4.4.
4. Let $E' \subseteq \mathbb{M}$ and $E'' \subseteq \mathbb{M}$ be fields, let $z \in \mathbb{M}$ be transcendental over both, and let $\varphi \colon E'(z) \to E''(z)$ be a valued isomorphism with $\varphi(E') = E''$ and $\varphi(z) = z$. Show that $\operatorname{dist}(z, E') = \operatorname{dist}(z, E'')$, and that $z$ has the transcendental type over $E'$ if and only if it has it over $E''$. *Hint:* apply $\varphi$ to $z - c$ and to $f(c)$, and use Definition 3.58.2.
5. Let the data be data of T5-R with $\tau(F) = 2$, and let $(t'_1, t'_2)$ be a henselian good pair with $t'_1 \notin F$. Use Theorem 9.60.4 to find $u \in F$ such that $(u, t'_2)$ is an exchange pair. Then show that $F$ is not in (O). *Hint:* Proposition 9.24.20 and Proposition 9.46.1, part 3.
6. Let $K = K_0(t_1, t_2)$ be data of Target T5 with $\lambda_1 = \infty$, and let $F/K$ be a finite separable extension inside $\hat K$ with $\Gamma_F = \Gamma_K$. Show that M($F$) holds. *Hint:* $t_1 \in \hat K_0 \subseteq L_{t_2}$; apply Corollary 9.60.11, part 1.
7. In Proposition 9.60.13, part 1, show that $s \notin \hat K_0$, and so $\operatorname{dist}(s, K_0) < \infty$. *Hint:* $\hat K_0 \subseteq \operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(t'_2)$.

### What this section does not prove

- It does not prove that (O2) is empty, and it does not decide whether (TERM) holds. It shows that each of the two statements, for the data with $\tau = 2$, implies the other's consequence that (O2) is empty.
- It does not prove M for any field with $\tau = 1$ beyond the cases (i) of Proposition 9.60.13, Proposition 9.60.10 and Section 9.66.
- It does not prove (HR-R), (PURE), (SEP) or Target T5-HR.
- It does not answer Question 3.59.15 in general. It answers it when $\tau = 2$ and $F'$ is generated over $K_0$ by two elements (Corollary 9.60.9).
- It does not compare (O2) for two different bases $x$.
- It does not decide Questions 9.48.12 and 9.8.26.

### The next step

The descent problem now sits at $\tau = 1$. Proposition 9.60.13 reduces it, for a presentation with M, to the gap of Theorem 9.4.6 at an element $s \in F$, or to the bi-closed case. The gap at $s$ is the case of Corollary 9.5.18 in which $t'_2$ is transcendental over $L_s$. The inseparable algebraic case gives (C) (Section 9.66). Section 9.66 shows that on (O) every henselian good pair leads to this case through configuration (R). (TERM) with the exchange property (EX-O) empties the part of (O) with $\tau = 1$, and under (TERM) the two statements are equivalent. A first step is to test this case on the fields of Example 9.8.7 with $\tau = 1$. For $\tau = 2$ the open statements are now (HR-R) and T5-R on cell 4, and they meet at the statement that (O2) is empty. For $\tau = 1$, (TERM) with the exchange property (EX-O) is no reduction: under (TERM), (EX-O) is equivalent to the statement that (O) has no field with $\tau = 1$ (Corollary 9.66.14 and Proposition 9.71.2, part 4).

### Status

- Lemmas 9.60.1 and 9.60.2, Propositions 9.60.3, 9.60.10 and 9.60.13, Theorem 9.60.4, Corollaries 9.60.6, 9.60.7, 9.60.8, 9.60.9 and 9.60.11, Remark 9.60.5 and Example 9.60.12 are results of this project from the a8 research notes. The referee report on those notes checked them and found no wrong result, and we apply its repairs R1, R2, R3, R5, R6 and R7.
- Remark 9.60.14 comes from the referee report on the a8 research notes, as corrected by the gap1 research notes and their referee report. Proposition 9.60.13 is sharpened by the same notes (case (i) and part 4).
- Proposition 9.60.3, part 3, is known in substance (Theorem 9.2.4 and [KK09, Theorem 1.5]).
- Propositions 9.60.10 and 9.60.13 and Corollary 9.60.11 are relative to Theorem 4.1.2, as Theorem 9.5.16 is.
- The corrections of Part F come from the a8 research notes (E1 and E2) and from the referee report on them (F1 to F4). The report confirmed E1 and E2.
- In Lean (tamnd/singularity-lean#1189): Lemma 9.60.1, with the closures in an algebraically closed field $\Omega$ and $\tau$ compared only at the value $1$, without part 3. The Lean line of the lemma gives the details. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation: Lemma 9.4.4 asks only that the base lies in the henselian field, not in $F$. With this, a henselian presentation can be moved into $F$ one coordinate at a time, and the invariant $\tau$ of Section 9.8 says exactly when the needed distances are finite. The closure operator is the topgebraic closure of Temkin [Te], and Lemma 9.8.3 and Theorem 9.8.4 are known after [Te]. The case $\tau = 0$ is the complete case over $K_0$, where [KK09, Theorem 1.5] gives local uniformization. The separable closure criterion uses Krasner's lemma and the facts on henselizations in rank one of [EP]. Pseudo Cauchy sequences enter through Definition 3.58.2 and Proposition 9.8.6 [Kap42].

- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: through Lemma 9.8.2, part 1, the completion of an algebraically closed field is algebraically closed, and a big field exists.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations, their minimality and their density in rank one, and Krasner's lemma, through Section 3.52, Theorem 4.2.9 and Theorem 4.2.11.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: approximation types and pseudo Cauchy sequences, through Definition 3.58.2 and the proof of Proposition 9.8.6, in Proposition 9.60.3 and Theorem 9.60.4.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.5, for comparison with Proposition 9.60.3.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the language of topgebraic closures, and as the source in substance of Lemma 9.8.3 and Theorem 9.8.4, used in Proposition 9.60.13.
