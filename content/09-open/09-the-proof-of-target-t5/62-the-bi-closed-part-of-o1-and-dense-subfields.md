---
title: "The bi-closed part of (O1) and dense subfields"
nodes: []
sources: [Ax70, KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The bi-closed part of (O1) and dense subfields

Section 9.46 reduced the case of algebraic type of T5-R to three statements: (O2) is empty, (N1) holds, and (N2) holds (Theorem 9.46.5, part 2). The statement (N2) asks for M on (O1-bi), the fields of (O) with bi-closed data. A remark after Theorem 9.46.5 said that a proof of (N2) needs a method that this handbook does not have. This section tests that remark. It asks which tools of the handbook can still give M on (O1-bi), and through which subfields of $F$.

The main tool is a simple bound. If a subfield $E$ of $F$ is dense in $F$, then the $p$-degree $[\hat F : \hat F^p]$ is at most $p^{\operatorname{trdeg}_kE}$ (Lemma 9.62.1). A field of the data of Target T5 has transcendence degree $m + 2$, and the $p$-degree of $\hat F$ is $p^{m+2}$ exactly when both derivations $\partial_1$ and $\partial_2$ are continuous (Lemma 9.11.11, part 2). So a small dense subfield forces a derivation that is not continuous.

We prove five main facts.

1. On a field of full $p$-degree, condition (C) fails for every choice of coordinates, and not only for the fixed coordinates $x$ (Lemma 9.62.3).
2. On a field of (O) of full $p$-degree, no finite chain of the tools of this handbook that we list gives M (Proposition 9.62.6). This stays true when a positive answer to Question 3.45.16 is added as a tool, because no field of $\mathcal H(F)$ is the top of a dense purely inseparable step (Section 9.72). The proof uses the class $\mathcal H(F)$ of subfields $E$ with $F \subseteq E^h$.
3. Where a derivation is not continuous, two routes of the handbook stay open. The completion principle gives M from a dense subfield of transcendence degree $m + 1$ that separably generates $F$; for $m = 2$ this needs no more input (Theorem 9.62.10). Question 3.45.16 gives M from a dense subfield of index $p$ (Proposition 9.62.11).
4. So (N2) splits into (N2-cont) and (N2-disc) (Theorem 9.62.12). Under FIN at both bases, no field of (O1-bi, disc) has deficit $\delta = 1$. Whether (O1-bi, disc) is then empty is open at $\delta = 2$ (Section 9.104). Section 9.93 later shows that (O1-bi, cont) is empty, so (N2) is equivalent to (N2-disc) (Corollary 9.93.10, part 4).
5. On the bi-closed Krasner limit field of Section 9.58, built with small enough multipliers, the derivation $\partial/\partial x_1$ over $k(x_2, \dots, x_m, t_1, t_2)$ is not continuous (Proposition 9.62.13). So the first obstruction to the density of this subfield goes away. For $m = 2$ its density would give M for the field.

These facts correct the remark after Theorem 9.46.5. Its argument excludes (C) at the coordinates $x$, Theorem 9.4.6, Theorem 9.10.9 at the coordinates $x$, and exchange pairs. It excludes nothing else. On the part of (O1-bi) where a derivation is not continuous, the routes of fact 3 and condition (C) for other coordinates are not excluded by this section. Section 9.65 excludes the route of Theorem 9.62.10 and (C) for other coordinates on all of (O) (Corollary 9.65.7). On the other part, the claim of the remark holds for the listed tools, also with a positive answer to Question 3.45.16 as an extra tool (Section 9.72), but its proof needs Lemma 9.62.3 and Proposition 9.62.6. We correct the remark and item 3 of What stays open of Section 9.46 in place.

The section has five parts. Part A bounds the $p$-degree of a completion. Part B studies the subfields of $F$ through which M can come. Part C collects the structure of a field of (O1-bi). Part D splits (N2). Part E tests the route of dimension three on the field of Section 9.58.

The section proves no case of M on (O). It does not prove (N2), and it does not show that (O1-bi) is empty or not empty.

### Setting

We use the setting and the notation of Sections 9.8, 9.10, 9.11 and 9.46. In particular $(x, t_1, t_2)$ are data of T5-R (Definition 9.1.4), $K_0 = k(x)$, $E = K_0(t_1)$ and $F = K_0(t_1, t_2)$. By Lemma 9.1.2, parts 2 and 3, $F$ is a valued function field over $k$ of rank one, of transcendence degree $m + 2$, with the value group $\Gamma$ of rational rank $m$. We fix a big field $\mathbb{M}$ (Section 9.8). For a set $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure in $\mathbb{M}$ of $K_0(S)^{ac}$, and for $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$ (Definition 9.8.1). Henselizations are taken in $\mathbb{M}$. For a field $B$ we write $B^h$ or $h(B)$ for its henselization. Since $\nu$ has rank one, $B^h$ lies in the completion of $B$ (Theorem 4.2.11, part 3).

Density. Let $G \subseteq \mathbb{M}$ be a field and let $E \subseteq G$ be a subfield. We say that $E$ is *dense in* $G$ if $G$ lies in the closure of $E$. Then the closures of $E$ and $G$ are the same. An element $y$ that is transcendental over a field $L$ is *dense over* $L$ if it lies in the closure of $L$ (Section 9.46).

The $p$-degree. For a field $L$ of characteristic $p$, the number $[L : L^p]$ is the *$p$-degree* of $L$. If $E$ is finitely generated over the perfect field $k$ with $\operatorname{trdeg}_kE = n$, then $[E : E^p] = p^n$. Indeed, let $y_1, \dots, y_n$ be a transcendence basis of $E$ over $k$. Then $k(y)^p = k(y_1^p, \dots, y_n^p)$, because $k$ is perfect, so $[k(y) : k(y)^p] = p^n$. The field $E$ is finite over $k(y)$, and Lemma 9.8.18 gives $[E : E^p] = p^n$.

Condition (C). Condition (C) at $V$ means: $V \in \hat F$, $K_0(V)/K_0$ is immediate, and $F$ lies in the closure of $K_0(V)$ (Section 9.10). It gives M($F$) by Theorem 3.57.5 and Corollary 3.57.6. The class (O) is defined for the fixed coordinates $x$ (Definition 9.10.15): $F$ lies in cell 4, (C) fails at each $V$, and there is no datum of Theorem 9.4.6. Other coordinates are possible, and they need not be equivalent to $x$ (Proposition 9.20.32). So we say that *(C) holds for the coordinates* $x' = (x'_1, \dots, x'_{m'})$ at $V$ if $x' \subseteq \hat F$, the values $\nu(x'_1), \dots, \nu(x'_{m'})$ are linearly independent over $\mathbb{Q}$, $V \in \hat F$, and $F$ lies in the closure of $k(x', V)$. For $x' = x$ this is (C) at $V$, because $\hat F$ is immediate over $K_0$.

The derivations. As in Section 9.11, $\partial_1 = d/dt_1$ is the derivation of $F$ over $k(x, t_2)$ with $\partial_1t_1 = 1$, and $\partial_2 = d/dt_2$ is the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$. We put
$$P_1 = K_0(t_1^p, t_2), \qquad P_2 = K_0(t_1, t_2^p).$$
So $F = P_1(t_1) = P_2(t_2)$, and $[F : P_i] = p$, because $t_i$ is transcendental over $K_0(t_{3-i})$.

The classes. The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, and (O1-bi) is the set of the fields of (O) with bi-closed data (Section 9.46). We split it by continuity:

- (O1-bi, cont) is the set of the fields of (O1-bi) on which $\partial_1$ and $\partial_2$ are both continuous. By Lemma 9.11.11, part 2, these are the fields of (O1-bi) with $[\hat F : \hat F^p] = p^{m+2}$.
- (O1-bi, disc) is the rest of (O1-bi): the fields on which $\partial_1$ or $\partial_2$ is not continuous.

The $p$-degree of $\hat F$ does not depend on the order of $t_1$ and $t_2$, so both parts keep their meaning under the swap of Theorem 9.11.10. We write (N2-cont) for the statement that M holds on (O1-bi, cont), and (N2-disc) for the statement that M holds on (O1-bi, disc). We write (D3) for the following question: for $m = 2$, does each field of (O1-bi, disc) have a dense subfield of transcendence degree $3$ over $k$ that separably generates it?

The henselization class. For a field $F$ of the data of Target T5 we put
$$\mathcal H(F) = \{E' : k \subseteq E' \subseteq F,\ F \subseteq E'^h\}.$$
The field $F$ lies in $\mathcal H(F)$. If $E' \in \mathcal H(F)$ and $E' \subseteq E'' \subseteq F$, then $E'' \in \mathcal H(F)$ (Exercise 5).

FIN. As in Section 9.16, for $U = k(x, t_2)$ we put $N(U) = h(U)$ and $A(U) = U^{ac} \cap F^h$, and FIN at $U$ means $[A(U) : N(U)] < \infty$ (Question 9.7.4). The same holds for $U' = k(x, t_1)$.

### Part A. The $p$-degree of a completion

We begin with a bound for the $p$-degree of a complete field by the $p$-degree of a dense subfield. The proof is the argument of Proposition 9.8.20.

**Lemma 9.62.1 (the $p$-degree of a completion).**

1. Let $L \subseteq \mathbb{M}$ be a complete field with a nontrivial valuation, and let $E' \subseteq L$ be a dense subfield with $[E' : E'^p] = p^e < \infty$. Then $[L : L^p] \le p^e$.
2. Let $E' \subseteq \mathbb{M}$ be finitely generated over $k$, let $\bar E'$ be its closure, and let $L$ be a finite extension of $\bar E'$. Then $[L : L^p] \le p^{\operatorname{trdeg}_kE'}$. In particular, if $E' \subseteq \hat F$ and $F$ is algebraic over $\bar E'$, then $\hat F = \bar E'(F)$ and $[\hat F : \hat F^p] \le p^{\operatorname{trdeg}_kE'}$.
3. Let $F$ be a field of the data of Target T5, and let $E' \subseteq F$ be dense in $F$. Then $[\hat F : \hat F^p] \le p^{\operatorname{trdeg}_kE'}$, and $\operatorname{trdeg}_kE' \ge m$.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. Part 3, second claim, is the remark of the report through Lemma 9.8.19.

*Proof.* (1) Let $b_1, \dots, b_e$ be a $p$-basis of $E'$. Then $E' = \sum_\alpha E'^pb^\alpha$, where $\alpha$ runs over the exponents with $0 \le \alpha_i < p$. The Frobenius map sends $L$ onto $L^p$ and multiplies values by $p$, so $L^p$ is complete (Exercise 2). The space $W = \sum_\alpha L^pb^\alpha$ is a finite dimensional vector space over the complete field $L^p$, so it is closed in $L$. It contains $E'^pb^\alpha$ for each $\alpha$, so it contains $E'$. Since $E'$ is dense in $L$, we get $W = L$. So $L$ is spanned over $L^p$ by $p^e$ elements, and $[L : L^p] \le p^e$.

(2) Let $n = \operatorname{trdeg}_kE'$. By the Setting, $[E' : E'^p] = p^n$. If $\nu$ is trivial on $E'$, then two different elements of $E'$ have distance $0$, so $E'$ is closed and $\bar E' = E'$. Otherwise part 1 gives $[\bar E' : \bar E'^p] \le p^n$. In both cases Lemma 9.8.18 gives $[L : L^p] = [\bar E' : \bar E'^p] \le p^n$. For the last claim, $F$ is finitely generated, so $\bar E'(F)$ is finite over $\bar E'$. It is a finite dimensional space over a complete field, so it is complete. It lies in $\hat F$, because $\bar E' \subseteq \hat F$, and it contains $F$. So it is $\hat F$.

(3) The closure of $E'$ is $\hat F$. So part 1, with $L = \hat F$, and the Setting give $[\hat F : \hat F^p] \le p^{\operatorname{trdeg}_kE'}$. Here $E'$ is finitely generated over $k$, because it is a subfield of the valued function field $F$ (Definition 3.45.1, part 3). By Lemma 9.8.19, $x_1, \dots, x_m$ are $p$-independent in $\hat F$, so $[\hat F : \hat F^p] \ge p^m$. Hence $\operatorname{trdeg}_kE' \ge m$. $\square$

The bound need not be sharp. The field $k(u, w) \subseteq k((u))$ with $w \in k[[u]]$ transcendental over $k(u)$ is dense, with $p$-degree $p^2$, while $k((u))$ has $p$-degree $p$ (Exercise 1). The loss comes from the derivation $d/dw$ over $k(u)$, which is not continuous. The next remark shows that this is the general pattern.

**Remark 9.62.2 (inseparable density).** Assume the data of T5-R.

1. $\partial_1$ is not continuous if and only if $P_1$ is dense in $F$. In the same way, $\partial_2$ is not continuous if and only if $P_2$ is dense in $F$.
2. Let $\partial_2$ be not continuous. Then for each $n \ge 1$ the field $K_0(t_1, t_2^{p^n})$ is dense in $F$. Each of these fields has transcendence degree $m + 2$ over $k$.

Status: a remark of this project from the n2 research notes, checked by the referee report on them. Not in Lean. Part 1 is Lemma 9.13.6, part 3, with Lemma 9.11.11, part 1, and it is not new. Part 2 is in the form that the report gives.

*Proof.* (1) For $\partial_1$ this is Lemma 9.13.6, part 3: $\partial_1$ is not continuous if and only if $t_1$ is a limit of elements of $K_0(t_1^p, t_2) = P_1$, that is, if and only if $F = P_1(t_1)$ lies in the closure of $P_1$. For $\partial_2$ we give the direct proof. By Lemma 9.11.11, part 1, $\partial_2$ is not continuous if and only if $t_2 \in \hat F^p(x, t_1)$. Let $t_2 \in \hat F^p(x, t_1)$, and write $t_2 = \sum_\alpha f_\alpha b_\alpha$ with $f_\alpha \in \hat F^p$ and monomials $b_\alpha$ in $x$ and $t_1$. Each $f_\alpha$ is a limit of elements $g_{\alpha, n}^p$ with $g_{\alpha, n} \in F$, because $F$ is dense in $\hat F$ and the Frobenius map is continuous. Since $k$ is perfect, $F^p = k(x^p, t_1^p, t_2^p) \subseteq P_2$, and $b_\alpha \in P_2$. So the elements $\sum_\alpha g_{\alpha, n}^pb_\alpha$ of $P_2$ converge to $t_2$, and $F = P_2(t_2)$ lies in the closure of $P_2$. Conversely, let $P_2$ be dense in $F$. The field $\hat F^p(x, t_1)$ is finite over the complete field $\hat F^p$, so it is closed, as in the proof of Lemma 9.62.1. It contains $F^p(x, t_1) = P_2$, so it contains the closure $\hat F$ of $P_2$, and in particular $t_2$.

(2) Put $P_{2, n} = K_0(t_1, t_2^{p^n})$, so $P_{2, 1} = P_2$. We show by induction on $n$ that $P_{2, n}$ is dense. For $n = 1$ this is part 1. Let $P_{2, n}$ be dense. By Lemma 9.11.11, part 1, $t_2 \in \hat F^p(x, t_1)$. We apply the $n$-th power of the Frobenius map, and we get
$$t_2^{p^n} \in \hat F^{p^{n+1}}(x^{p^n}, t_1^{p^n}).$$
The field on the right is finite over the complete field $\hat F^{p^{n+1}}$, so it is closed. The field $F^{p^{n+1}} = k(x^{p^{n+1}}, t_1^{p^{n+1}}, t_2^{p^{n+1}})$ is dense in $\hat F^{p^{n+1}}$, so the field on the right is the closure of $F^{p^{n+1}}(x^{p^n}, t_1^{p^n})$, which lies in $P_{2, n+1}$. So $t_2^{p^n}$ lies in the closure of $P_{2, n+1}$. Hence $P_{2, n} = P_{2, n+1}(t_2^{p^n})$ lies in the closure of $P_{2, n+1}$, and so does $F$. Each $t_2^{p^n}$ is transcendental over $K_0(t_1)$, so $\operatorname{trdeg}_kP_{2, n} = m + 2$. $\square$

Part 1, from right to left, is a case of the proof of Proposition 9.72.2, part 2.

So the dense fields of part 2 do not have a smaller transcendence degree. Lemma 9.62.1 asks for a dense subfield of transcendence degree at most $m + 1$, and the fields $P_{2, n}$ do not give one.

The next lemma extends Lemma 9.11.11, part 3, from the coordinates $x$ to all coordinates.

**Lemma 9.62.3 ((C) in any coordinates and the full $p$-degree).** Assume the data of Target T5.

1. Let $x' = (x'_1, \dots, x'_{m'}) \subseteq \hat F$ have values that are linearly independent over $\mathbb{Q}$. Then $m' \le m$. Let $V \in \hat F$, and let $F$ be algebraic over the closure of $k(x', V)$. Then $[\hat F : \hat F^p] \le p^{m+1}$. In particular, if (C) holds for the coordinates $x'$ at some $V$, then $[\hat F : \hat F^p] \le p^{m+1}$.
2. Let $[\hat F : \hat F^p] = p^{m+2}$, and let $G \subseteq \hat F$ be finitely generated over $k$ with $\hat G = \hat F$. Then $G$ is algebraic over the closure of no field $E' \subseteq \hat F$ that is finitely generated over $k$ with $\operatorname{trdeg}_kE' \le m + 1$. So, for the field $G$ and for any choice of coordinates, the hypotheses of Theorem 3.57.5, Theorem 3.57.8, Corollary 3.57.11 and Theorem 9.10.9 fail, and (C) fails.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. The report found this lemma and its proof.

*Proof.* (1) The value group of $\hat F$ is $\nu(F^\times) = \Gamma$, of rational rank $m$ (Lemma 9.1.2, part 2, and Proposition 9.20.28, part 1). So $m' \le m$. The field $E' = k(x', V)$ is finitely generated over $k$, with $\operatorname{trdeg}_kE' \le m' + 1 \le m + 1$, and it lies in $\hat F$. Lemma 9.62.1, part 2, gives $[\hat F : \hat F^p] \le p^{m+1}$. If (C) holds for $x'$ at $V$, then $F$ lies in the closure of $k(x', V)$, so it is algebraic over it.

(2) Let $G$ be algebraic over the closure $\bar E'$ of such a field $E'$. Then $\bar E'(G)$ is finite over $\bar E'$, so it is complete. It lies in $\hat F$ and contains $G$, so it is $\hat G = \hat F$. Lemma 9.62.1, part 2, gives $[\hat F : \hat F^p] \le p^{m+1}$, a contradiction. Now take coordinates $x' \subseteq G$ with values linearly independent over $\mathbb{Q}$. They have at most $m$ elements, as in part 1. The hypotheses of the four results each make $G$ algebraic over the closure of such a field. In Theorem 3.57.5 and Corollary 3.57.6, $G$ lies in the closure of $k(x', t_1)$. In Theorem 3.57.8, $G$ is finite over $k(x', t_1)(t_2, \dots, t_s)$ with each $t_j$ in the closure of $k(x', t_1)$. In Corollary 3.57.11, $G$ lies in the closure of $F_1$, where $\operatorname{trdeg}_kF_1 = m_1 + 1$ and $m_1$ is the rational rank of $\nu(F_1^\times)$, so $m_1 \le m$. In Theorem 9.10.9 for data with coordinates $x'$, $G$ is algebraic over the closure of $k(x', u)$. Condition (C) is the case of Theorem 3.57.5. $\square$

The class (O) is defined with the fixed coordinates $x$. Lemma 9.62.3 shows that on fields of full $p$-degree the choice of coordinates does not matter for (C). On fields where a derivation is not continuous, the lemma says nothing, and (C) for other coordinates is not excluded by the definition of (O). Theorem 9.65.3 closes this gap: (C) for any coordinates whose values form a basis of $\Gamma$ is (C) for $x$, with no hypothesis on the $p$-degree, so on (O) it fails for all coordinates.

**Proposition 9.62.4 (dense subfields of a field of (O)).** Assume the data of Target T5, let $E' \subseteq F$ be dense in $F$ with $k \subseteq E'$, and put $s = \operatorname{trdeg}(F/E')$.

1. Let $F$ lie in (O) and let $s \ge 1$. Then $[\hat F : \hat F^p] \le p^{m+1}$, so at least one of $\partial_1$ and $\partial_2$ is not continuous. Also $K_0 \not\subseteq E'$. If FIN holds at $k(x, t_2)$ and at $k(x, t_1)$ and $\delta(F) = 1$, where $\delta(F)$ is the deficit of Definition 9.78.1, then the case $s \ge 1$ does not occur. At $\delta(F) = 2$ this claim is open (Section 9.104).
2. Let $s = 0$ and let $F/E'$ be separable. Then $F \subseteq E'^h$, that is, $E' \in \mathcal H(F)$.
3. Let $s = 0$ and let $F/E'$ be not separable. Then $F$ is not separably generated over $E'$, and Theorem 3.45.12 does not apply to $E' \subseteq F$. Let $E'_s$ be the separable closure of $E'$ in $F$. Then $F/E'_s$ is a tower of steps $E''(z)/E''$ with $z^p \in E''$, $z \notin E''$ and $E''$ dense in $F$. This is the situation of Question 3.45.16.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. The last claim of part 1 needs no outside input. Its old form had no hypothesis on $\delta(F)$, and it was relative to [KT18, Lemma 2.4] through Corollary 9.15.18, part 3. At $\delta = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof used. The claim is not needed: Corollary 9.65.7, part 4, shows that the case $s \ge 1$ never occurs on (O).

*Proof.* (1) By Lemma 9.1.2, part 3, $\operatorname{trdeg}_kF = m + 2$, so $\operatorname{trdeg}_kE' = m + 2 - s \le m + 1$. Lemma 9.62.1, part 3, gives $[\hat F : \hat F^p] \le p^{m+1}$, and Lemma 9.11.11, part 2, gives a derivation that is not continuous. Now suppose that $K_0 \subseteq E'$. Then $\operatorname{trdeg}(E'/K_0) \le 1$. If it is $0$, then $E'$ is algebraic over $K_0$, and $F \subseteq \hat E' \subseteq \operatorname{cl}(\emptyset)$, against $t_1 \notin \operatorname{cl}(\emptyset)$ (Theorem 9.10.16, part 3). If it is $1$, take $u \in E'$ transcendental over $K_0$. The field $E'$ is finitely generated and algebraic over $K_0(u)$, so it is finite over $K_0(u)$. Then $L_u(E')$ is finite over the complete field $L_u$, so it is complete, and it contains $E'$. So it contains $\hat E' = \hat F$, and $F$ is algebraic over $L_u$. If $u \in \operatorname{cl}(\emptyset)$, then $L_u \subseteq \operatorname{cl}(\emptyset)$, which is complete and algebraically closed (Lemma 9.8.2, part 1), so $F \subseteq \operatorname{cl}(\emptyset)$, which is false. So $u \in \hat F \setminus \operatorname{cl}(\emptyset)$ and $F$ is algebraic over $L_u$. This is against Theorem 9.10.16, part 3. For the last claim, a derivation is not continuous. At $\delta(F) = 1$, Corollary 9.15.18, parts 1 and 2, hold with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). So FIN fails at $k(x, t_2)$ or at $k(x, t_1)$. This contradicts the hypothesis.

(2) $F$ is finitely generated and algebraic over $E'$, so it is finite and separable over $E'$. We have $E'^h \subseteq \hat E' = \hat F$ (Theorem 4.2.11, part 3), and $E'$ is dense in $E'^h$, so $\hat F$ is also the completion of $E'^h$. Each element of $F$ is separable algebraic over $E'^h$ and lies in the completion of $E'^h$. By Fact A of Section 9.16, it lies in $E'^h$.

(3) A separably generated extension of transcendence degree $0$ is finite and separable, so $F$ is not separably generated over $E'$. The extension $F/E'_s$ is finite and purely inseparable, so it is a tower of steps of degree $p$ of the stated form. Each field $E''$ of the tower contains $E'$, so it is dense in $F$. $\square$

Case 3 never occurs at full $p$-degree (Proposition 9.72.3). The case $s \ge 1$ of part 1 never occurs on (O) (Corollary 9.65.7, part 4).

### Part B. Subfields and steps

Part A shows that a dense subfield of smaller transcendence degree needs a derivation that is not continuous. Here we study the subfields $E'$ with $F \subseteq E'^h$. These subfields have the same henselization as $F$, and M moves up from them by Lemma 3.45.8. We first treat the subfields of the form $K_0(u, v)$.

**Proposition 9.62.5 ((O) is closed under henselian dense subfields of the form $K_0(u, v)$).** Let $F$ lie in (O). Let $u, v \in F$, put $E' = K_0(u, v)$, and let $F \subseteq E'^h$.

1. $E'^h = F^h$, $\hat E' = \hat F$, and $F/E'$ is finite.
2. $(x, u, v)$ are data of T5-R for $E'$, with $\lambda_1(E') < \infty$ and $v$ of algebraic type over $K_0(u)$.
3. $E'$ lies in (O).
4. If M($E'$) holds, then M($F$) holds, $E'$ lies in (O1-bi), and $F \subseteq \operatorname{cl}(u) \cap \operatorname{cl}(v)$. If also $[\hat F : \hat F^p] = p^{m+2}$, then $E'$ lies in (O1-bi, cont).

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. The report notes that the proof needs the form $K_0(u, v)$, and Proposition 9.62.6 treats general subfields.

*Proof.* (1) $E'^h$ is henselian and contains $F$, so it contains $F^h$ (Theorem 4.2.11, part 1). Conversely $E'^h \subseteq F^h$. Also $E'^h \subseteq \hat E'$, so $F \subseteq \hat E'$, and $\hat E' = \hat F$. The field $F$ is finitely generated and algebraic over $E'$, so $F/E'$ is finite.

(2) By part 1, $\operatorname{trdeg}_kE' = \operatorname{trdeg}_kF = m + 2$. So $u$ is transcendental over $K_0$, and $v$ is transcendental over $K_0(u)$. By Lemma 9.1.2, part 4, $E'$ and $K_0(u)$ are immediate over $K_0$, so $E'$ is immediate over $K_0(u)$. So $(x, u, v)$ are data of Target T5 for $E'$. We need two transfer facts.

- The transfer of (C). Let (C) hold for $E'$ at $V$. Then $V \in \hat E' = \hat F$, $K_0(V)/K_0$ is immediate, and $E' \subseteq L_V$. The field $L_V$ is closed in $\mathbb{M}$, so it contains $\hat E'$, and $\hat E' \supseteq E'^h \supseteq F$ (Theorem 4.2.11, part 3). So (C) holds for $F$ at $V$.
- The transfer of data. Let $(B, \eta)$ be a datum of Theorem 9.4.6 for $E'$. Then $k \subseteq B \subseteq E' \subseteq F$ and $\eta \in E'^h = F^h$. The field $h(B(\eta))$ contains $E'$, so it contains $E'^h \supseteq F$. The conditions M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$ do not depend on the field. So $(B, \eta)$ is a datum for $F$.

Both conclusions contradict $F \in$ (O). So (C) fails for $E'$, and $E'$ has no datum. Now apply Step A (Proposition 9.46.1, part 1) to the data of $E'$, with $w = u \in E'$ and $y = v$. If $v$ were dense over $K_0(u)$, Step A would give (C) at $u$ for $E'$. So $\lambda_2(E') < \infty$, and the data are data of T5-R. If $v$ were of transcendental type over $K_0(u)$, Step A would give (C) at $u$ or the datum $(K_0(u), v)$ for $E'$. So the type is algebraic. Proposition 9.46.9 then gives $\lambda_1(E') < \infty$.

(3) By Proposition 9.20.5, part 4, $E'$ lies in cell 3 or in cell 4 for the data $(x, u, v)$. Let it lie in cell 3, with a good pair $(u', v')$ in $E'$ and $E' = k(x, u', v')$. As in the proof of Corollary 9.46.2, part 2, $(u', v')$ is an exchange pair of case (a) for $E'$, and Proposition 9.46.1, part 2, gives (C) or a datum for $E'$. This is excluded by the proof of part 2. So $E'$ lies in cell 4, (C) fails for $E'$, and $E'$ has no datum. By Definition 9.10.15, $E'$ lies in (O).

(4) Lemma 3.45.8 applies with $K = E'$, because $F \subseteq E'^h$ is finite over $E'$. So M($F$) holds. Corollary 9.46.3 for $E'$ and the pair $(u, v)$ gives $E' \subseteq \operatorname{cl}(u) \cap \operatorname{cl}(v)$. So the data $(x, u, v)$ are bi-closed, and $E'$ lies in (O1-bi) by part 3. The fields $\operatorname{cl}(u)$ and $\operatorname{cl}(v)$ are algebraically closed (Lemma 9.8.2, part 1), and $F$ is algebraic over $E'$, so $F \subseteq \operatorname{cl}(u) \cap \operatorname{cl}(v)$. Finally $\hat E' = \hat F$, so $E'$ has the same $p$-degree of its completion as $F$. $\square$

Theorem 9.66.6 extends this to the pairs of Setting G with $\tau_x = 1$ in the class $(\mathrm O)_G$ of Section 9.66.

A general subfield $E'$ with $F \subseteq E'^h$ need not contain $K_0$. Then $x$ are not coordinates of data of Target T5 for $E'$, and (O) is not defined for $E'$. The next proposition replaces Proposition 9.62.5 for such subfields, on fields of full $p$-degree.

**Proposition 9.62.6 (the henselization class and chains of tools).** Let $F$ lie in (O) with $[\hat F : \hat F^p] = p^{m+2}$. Then the following hold for each $E' \in \mathcal H(F)$.

1. $\hat E' = \hat F$, $E'^h = F^h$, $F/E'$ is finite and separable, $\operatorname{trdeg}_kE' = m + 2 \ge 4$, the value group of $E'$ is $\Gamma$, of rational rank $m$, and $[\hat E' : \hat E'^p] = p^{m+2}$.
2. $E'$ is algebraic over the closure of no field $E'' \subseteq \hat F$ that is finitely generated over $k$ with $\operatorname{trdeg}_kE'' \le m + 1$. In particular $E'$ has no dense subfield of transcendence degree at most $m + 1$, and (C) fails for $E'$ for all coordinates.
3. There is no field $B \subseteq E'$ and no $\eta \in E'^h$ with $E' \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$.
4. If $E'' \subseteq E'$ and $E' \subseteq E''^h$, then $E'' \in \mathcal H(F)$. If $E'' \subseteq E'$ is dense in $E'$ and $E'/E''$ is finite and separable, then $E'' \in \mathcal H(F)$.

Now consider the following tools, each of which concludes M of a field:

- T1: Theorem 9.10.9, Theorem 3.57.5 with Corollary 3.57.6, Theorem 3.57.8 and Corollary 3.57.11, for any choice of coordinates;
- T2: Theorem 9.4.6;
- T3: Lemma 3.45.8;
- T4: Theorem 3.45.12 and Proposition 3.45.10;
- T5: Theorem 3.58.7, Theorem 9.3.7, Corollary 9.4.8, part 1, Proposition 9.4.14, Proposition 3.59.25 and Corollary 3.59.11;
- T6: Theorem 3.47.2 and Theorem 3.48.7.

A *chain* is a finite sequence of statements M($G_1$), ..., M($G_n$), with $G_i \subseteq \mathbb{M}$ finitely generated over $k$, such that each M($G_i$) is the conclusion of one of these tools, applied with true hypotheses, and each statement M($\cdot$) among these hypotheses is some M($G_j$) with $j < i$.

5. In a chain, no $G_i$ lies in $\mathcal H(F)$. In particular no chain contains M($F$).
6. Add to the tools a positive answer to Question 3.45.16, as a tool that concludes M($E''(z)$) from M($E''$) when $E''$ is dense in $E''(z)$, $z^p \in E''$ and $z \notin E''$. Then the first $G_i$ of a chain that lies in $\mathcal H(F)$ is the conclusion of this new tool.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. The report found this statement and its proof, and it replaces the general claims of the notes. The report did not check Proposition 3.60.17 (Setting H), so it is not in the list of tools.

*Proof.* (1) The proof of Proposition 9.62.5, part 1, uses only $E' \subseteq F \subseteq E'^h$. It gives $E'^h = F^h$, $\hat E' = \hat F$ and $F/E'$ finite. The extension $E'^h/E'$ is separable, so $F/E'$ is separable. So $\operatorname{trdeg}_kE' = m + 2$, and $m \ge 2$ on the data of T5-R (Lemma 9.1.3 and Theorem 9.2.4, part 2). The henselization is immediate (Theorem 4.2.11, part 2), so $E'$ has the value group of $E'^h = F^h$, which is $\Gamma$. The last claim holds because $\hat E' = \hat F$.

(2) Lemma 9.62.3, part 2, with $G = E'$. A dense subfield $E''$ of $E'$ is finitely generated over $k$ (Definition 3.45.1, part 3), and $E'$ lies in its closure.

(3) Let $B$ and $\eta$ be such. Then $k \subseteq B \subseteq F$, $\eta \in E'^h = F^h$, and $h(B(\eta)) \supseteq E'^h \supseteq F$. So $(B, \eta)$ is a datum of Theorem 9.4.6 for $F$, against $F \in$ (O).

(4) In the first case $F \subseteq E'^h \subseteq E''^h$ by Theorem 4.2.11, part 1. In the second case Proposition 9.62.4, part 2, applied to $E'' \subseteq E'$ gives $E' \subseteq E''^h$. Its proof uses only that $E''$ is dense in $E'$ and $E'/E''$ is finite and separable. So the first case applies.

(5) Suppose that some $G_i$ lies in $\mathcal H(F)$, and let $i$ be the least such index. Put $G = G_i$. Then parts 1 to 4 hold for $G$. We go through the tool that concludes M($G$).

- T3. Lemma 3.45.8 gives M($G$) from M($K$), with $K \subseteq G \subseteq K^h$ and $G/K$ finite. By part 4, $K \in \mathcal H(F)$. M($K$) is some M($G_j$) with $j < i$, against the choice of $i$.
- T4. Theorem 3.45.12 gives M($G$) from M($E''$), with $E''$ dense in $G$ and $G$ separably generated over $E''$. Let $s = \operatorname{trdeg}(G/E'')$. If $s \ge 1$, then $\operatorname{trdeg}_kE'' \le m + 1$, against part 2. If $s = 0$, then $G/E''$ is finite and separable, so $E'' \in \mathcal H(F)$ by part 4, against the choice of $i$. Proposition 3.45.10 gives M($G$) for $G = E''(y)$ from M($E''$), with $E''$ dense in $G$. If $y$ is not empty, then $\operatorname{trdeg}_kE'' \le m + 1$, against part 2. If $y$ is empty, then $G = E''$, against the choice of $i$.
- T1. Each of these tools has a hypothesis that is excluded by part 2, by Lemma 9.62.3, part 2.
- T2. A datum of Theorem 9.4.6 for $G$ is excluded by part 3.
- T5, the dense forms. In Proposition 3.59.25 with $y$ dense over $L$, and in Corollary 3.59.11 with $y_2$ in the closure of $k(x', y_1)$, the field $G$ lies in the closure of a subfield of transcendence degree at most $m + 1$. This is against part 2.
- T5, the steps of transcendental type. Each of these tools gives M($G$) through a field $B \subseteq G$ and an element $\eta$ with $G \subseteq h(B(\eta))$, where $\eta$ is a limit of a pCs in $B$ of transcendental type, or of transcendental type and not dense over $B$. In Theorems 3.58.7 and 9.3.7, $G = B(\eta)$. In Corollary 9.4.8, part 1, and in Proposition 9.4.14, $\eta \in G^h$. In Proposition 3.59.25 and Corollary 3.59.11, $\eta = y \in G$ or $\eta = y_2 \in G$, and $B$ is $L$ or $k(x', y_1)$. If $\eta$ is dense over $B$, then $B$ is dense in $G$, with $\operatorname{trdeg}_kB \le m + 1$, against part 2. If not, then $\operatorname{dist}(\eta, B) < \infty$, and the approximation type of $\eta$ over $B$ is transcendental (Lemma 3.58.4, parts 1 and 2). Lemma 9.6.1, part 1, gives $\operatorname{dist}(\eta, B^{ac}) \le \operatorname{dist}(\eta, B) < \infty$. Theorem 3.58.7, applied in the valued function field $B(\eta)$, gives M($B(\eta)$), from M($B$) in the first three tools and directly in the others. So $(B, \eta)$ is excluded by part 3.
- T6. Theorem 3.48.7 needs $\operatorname{trdeg}_kG \le 3$, against $\operatorname{trdeg}_kG = m + 2 \ge 4$. Theorem 3.47.2 concerns a field $k(u_1, \dots, u_{m'})(y)$ of transcendence degree $m' + 1$, where $u_1, \dots, u_{m'}$ have values that are linearly independent over $\mathbb{Q}$. For $G$ this gives $m' = m + 1$, against the rational rank $m$ of the value group of $G$ (part 1).

So no $G_i$ lies in $\mathcal H(F)$. Since $F \in \mathcal H(F)$, no $G_i$ is $F$.

(6) The proof of part 5 excludes every old tool at the least index $i$ with $G_i \in \mathcal H(F)$. So M($G_i$) comes from the new tool. $\square$

The tools of Sections 3.50 to 3.55 work in the Setting of Section 3.50, where the transcendence degree is $m + 1$. They never conclude M for a field of transcendence degree $m + 2$. In particular Theorem 3.52.13 and Corollary 3.52.14 descend M inside the henselization, but only in that Setting. Section 9.60 adds a descent from the henselization at transcendence defect two when $\tau = 2$ (Theorem 9.60.4 and Corollaries 9.60.6 and 9.60.9), and the separable closure criterion (Proposition 9.60.10). They are not in the list of Proposition 9.62.6. The descent needs $\tau(F) = 2$, so it does not apply on (O1-bi), where $\tau(F) = 1$ (Proposition 9.62.8, part 1). The separable closure criterion makes $F$ algebraic over the closure of $k(x, u)$ with $u \in F^h \subseteq \hat F$, so Lemma 9.62.3, part 2, excludes it at full $p$-degree. Proposition 9.73.8 adds these tools, Proposition 3.60.17 and tools of Sections 9.51 and 9.66 to the list of Proposition 9.62.6, and it shows that on the full-$p$-degree part of (O) parts 5 and 6 of Proposition 9.62.6 still hold.

Proposition 9.62.6 does not need the data of $F$ to be bi-closed. It covers each field of (O) of full $p$-degree. At full $p$-degree part 6 never applies: no $G_i$ in $\mathcal H(F)$ is the top of a dense purely inseparable step (Corollary 9.72.4). The next proposition is the form on (O), with no condition on the $p$-degree, of the descent of transcendental type.

**Proposition 9.62.7 (no step of transcendental type on (O)).** Let $F$ lie in (O). There are no $B$ and $\eta$ with all of the following:

- $k \subseteq B \subseteq F$ and M($B$);
- $\eta \in F^h$ with $F \subseteq h(B(\eta))$;
- $\eta$ of transcendental type over $B$ and not dense over $B$.

So Corollary 9.4.8, part 1, and Proposition 9.4.14 give M for no field of (O).

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean.

*Proof.* The field $B(\eta)$ is a valued function field over $k$ of rank one. The element $\eta$ is a limit of a pCs in $B$ of transcendental type (Lemma 3.58.4, part 2). So Theorem 3.58.7, applied in $B(\eta)$, gives M($B(\eta)$). Lemma 9.6.1, part 1, gives $\operatorname{dist}(\eta, B^{ac}) \le \operatorname{dist}(\eta, B) < \infty$, as in the proof of Proposition 9.46.1, part 1. So $(B, \eta)$ is a datum of Theorem 9.4.6, against $F \in$ (O). $\square$

If $\eta$ is dense over $B$, then $F \subseteq h(B(\eta)) \subseteq \hat B$, so $B$ is dense in $F$, and Proposition 9.62.4 applies. An element of algebraic type is not covered by any step of transcendental type.

### Part C. The structure of (O1-bi)

We collect what the handbook gives on a field of (O1-bi).

**Proposition 9.62.8 (the structure of a field of (O1-bi)).** Let $F$ lie in (O1-bi).

1. $\operatorname{cl}(t_1) = \operatorname{cl}(t_2) = \operatorname{cl}(F)$, and $\tau(F) = 1$. If M($F$) holds, then $\operatorname{cl}(s) = \operatorname{cl}(\eta) = \operatorname{cl}(F)$ for each pair $s, \eta \in F$ with $F = k(x, s, \eta)$.
2. $t_1$ is transcendental over $L_{t_2}$, and $t_2$ is transcendental over $L_{t_1}$.
3. Let $w \in F$ be transcendental over $K_0$, and let $y \in F^h$ with $F \subseteq h(K_0(w)(y))$. Then $y$ is transcendental over $K_0(w)$, not dense over $K_0(w)$, and of algebraic type over $K_0(w)$. In particular $t_2$ is of algebraic type over $E$ with $\operatorname{dist}(t_2, E) < \infty$, while $\operatorname{dist}(t_2, E^{ac}) = \infty$. The same holds with $t_1$ and $t_2$ exchanged.
4. For each $d \ge 1$,
$$\sup\{\nu(t_2 - a) : a \in L_{t_1}^{ac},\ [L_{t_1}(a) : L_{t_1}] \le d\} < \infty.$$
So each sequence $a_n \in K_0(t_1)^{ac}$ with $a_n \to t_2$ has $[L_{t_1}(a_n) : L_{t_1}] \to \infty$, and so $[K_0(t_1, a_n) : K_0(t_1)] \to \infty$. The same holds with $t_1$ and $t_2$ exchanged.
5. Let FIN hold at $U = k(x, t_2)$ and at $U' = k(x, t_1)$. Then:
   - with no outside input, $t_1$ is not Krasner approximable over $L_{t_2}$, and $t_2$ is not Krasner approximable over $L_{t_1}$;
   - if $\delta(F) \le 1$, then $\partial_1$ and $\partial_2$ are continuous and $[\hat F : \hat F^p] = p^{m+2}$; at $\delta(F) = 2$ this is open (Section 9.104);
   - relative to [Ax70, p. 417], $t_1$ is algebraic over the completion of the field $K^*$ of Section 9.17 for $U$, of degree $[A(U) : N(U)]$, and the same holds for $t_2$ and $U'$.

   So, if $\delta(F) \le 1$, then $F$ lies in (O1-W) with both derivations continuous, for both orders of $t_1$ and $t_2$.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. Part 5 has three levels: the first claim needs no outside input, the second needs no outside input when $\delta(F) \le 1$, and the third is relative to [Ax70, p. 417]. Here $\delta(F)$ is the deficit of Definition 9.78.1. The old form of the second claim had no hypothesis on $\delta(F)$, and it was relative to [KT18, Lemma 2.4] through Corollary 9.15.18, part 3. At $\delta = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof used.

*Proof.* (1) The data are bi-closed, so $t_2 \in F \subseteq \operatorname{cl}(t_1)$. By Lemma 9.8.2, part 1, $\operatorname{cl}(F) = \operatorname{cl}(\{t_1\} \cup F) = \operatorname{cl}(t_1)$, and in the same way $\operatorname{cl}(F) = \operatorname{cl}(t_2)$. So $\tau(F) \le 1$ (Definition 9.8.1), and $\tau(F) \ge 1$ by Theorem 9.10.16, part 3. The last claim is Corollary 9.46.3.

(2) By (1), $F \subseteq \operatorname{cl}(t_1)$ and $F \subseteq \operatorname{cl}(t_2)$, and $\tau(F) = 1$. Theorem 9.10.16, part 4, gives both claims.

(3) By Step A (Proposition 9.46.1, part 1), $y$ is transcendental over $B = K_0(w)$, and $B(y)/B$ is immediate. If $y$ were good over $B$, Step A would give (C) at $w$ or, since $w \in F$, the datum $(B, y)$ of Theorem 9.4.6. Both are excluded by (O). So $y$ is not dense and of algebraic type over $B$. With $(w, y) = (t_1, t_2)$ this gives the claim on the type of $t_2$ over $E$. Since $t_2 \in \operatorname{cl}(t_1)$, the closure of $E^{ac}$, we get $\operatorname{dist}(t_2, E^{ac}) = \infty$.

(4) The field $L_{t_1}$ is complete, its valuation is nontrivial because $x \in L_{t_1}$, and $t_2$ is transcendental over it by (2). Lemma 9.14.9 gives the bound. Since $t_2 \in \operatorname{cl}(t_1)$, there are $a_n \in K_0(t_1)^{ac}$ with $\nu(t_2 - a_n) \to \infty$. For each $d$ the bound allows only finitely many $n$ with $[L_{t_1}(a_n) : L_{t_1}] \le d$. So the degrees tend to $\infty$. Also $[L_{t_1}(a) : L_{t_1}] \le [K_0(t_1, a) : K_0(t_1)]$, because $K_0(t_1) \subseteq L_{t_1}$. The swap of Theorem 9.11.10 keeps (O) and the bi-closed data, so the same holds with $t_1$ and $t_2$ exchanged.

(5) If $t_1$ were Krasner approximable over $L_{t_2}$, then $F$ would lie in (O1-K), because $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$ (Theorem 9.11.17). By Corollary 9.16.4, part 1, FIN fails at $k(x, t_2)$ on (O1-K), with no outside input. This is against the hypothesis. The swap gives the claim for $t_2$. For the second claim, let $\delta(F) \le 1$, and suppose that a derivation is not continuous. Then $\delta(F) = 1$ (Lemma 9.11.11, part 2). At $\delta(F) = 1$, Corollary 9.15.18, parts 1 and 2, hold with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). So FIN fails at $U$ or at $U'$, against the hypothesis. So both derivations are continuous, and Lemma 9.11.11, part 2, gives the $p$-degree. Theorem 9.17.16, parts 2 and 3, applies because $t_1 \in \operatorname{cl}(t_2)$, and after the swap because $t_2 \in \operatorname{cl}(t_1)$. It is relative to [Ax70, p. 417]. The last sentence follows from the first two claims and the definition of (O1-W). $\square$

Part 4 says that the elements of $K_0(t_1)^{ac}$ that approximate $t_2$ well have large degree over $L_{t_1}$. The next proposition compares $F$ with the fields where (C) holds, and in particular with the members of Theorem 9.44.6.

**Proposition 9.62.9 (approximation by fields with (C)).** Let $F$ lie in (O1-bi).

1. Condition (C) depends only on $\hat F$ and $K_0$. So no field of the data of Target T5 with the same $K_0$ and the completion $\hat F$ satisfies (C). In particular no member of Theorem 9.44.6 with the same $K_0$ has the completion $\hat F$.
2. Let $z_n \in \mathbb{M}$ be algebraic over $L_{t_1}$ with $z_n \to t_2$. Then $[L_{t_1}(z_n) : L_{t_1}] \to \infty$. Let $F^\sharp_n = K_0(Y, z_n)$ be members of Theorem 9.44.6, read as in Example 9.46.8, with the same $K_0$ and the first generator $Y = t_1$. Then each $z_n$ is algebraic over $L_{t_1}$. So if the second generators $z_n$ converge to $t_2$, their degrees over $L_{t_1}$ tend to $\infty$.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. Part 2 is restricted to the first generator $Y = t_1$, with the added step $z \in L_{t_1}(\theta)$, as the report asks.

*Proof.* (1) By Corollary 9.10.10, part 1, (C) holds at some $V$ if and only if $\hat F = L_V$ for some $V \in \hat F$. This depends only on $\hat F$ and $K_0$. Since $F$ lies in (O), (C) fails for $F$, so it fails for each field with the same $K_0$ and the same completion. The members of Theorem 9.44.6 satisfy (C) (Example 9.46.8, part 3).

(2) Each $z_n$ lies in $L_{t_1}^{ac}$, so the first claim is the argument of Proposition 9.62.8, part 4, with $a_n = z_n$. For the second claim, write $z = \mu\theta + x'$ as in Example 9.46.8, with $\mu \in K_0$, $x' \in u^{N\gamma'}k[[u^{\gamma'}]]$ and $\theta \in A(B)$ for $B = K_0(Y) = K_0(t_1)$ (Theorem 9.44.6, part 3). So $\theta$ is algebraic over $K_0(t_1)$. The element $x'$ lies in the closure of $K_0$ (Exercise 6), so in $L_{t_1}$. Hence $z \in L_{t_1}(\theta)$, and $z$ is algebraic over $L_{t_1}$. $\square$

For members with another first generator, Example 9.46.8, part 2, gives that $F^\sharp$ is algebraic over $L_\theta$, and this says nothing about $L_{t_1}$.

### Part D. The split of (N2)

We now put the parts together. The first result is the route through the completion principle. It works on any field of the data of Target T5.

**Theorem 9.62.10 (the route of dimension three).** Assume the data of Target T5. Let $E' \subseteq F$ with $k \subseteq E'$, $E'$ dense in $F$, and $F$ separably generated over $E'$.

1. If M($E'$) holds, then M($F$) holds, and $\nu$ has local uniformization on $F$.
2. If $\operatorname{trdeg}_kE' \le 3$, then M($E'$) holds. So for $m = 2$, a dense subfield of transcendence degree at most $3$ that separably generates $F$ gives M($F$) with no further input.
3. If $F$ lies in (O) and $\operatorname{trdeg}_kE' \le m + 1$, then $K_0 \not\subseteq E'$, and $\partial_1$ or $\partial_2$ is not continuous.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. The report checked the hypotheses of Theorems 3.45.12 and 3.48.7 one by one.

*Proof.* (1) $F$ is a valued function field over $k$ of rank one (Lemma 9.1.2, part 3, and Definition 3.45.1, part 2). The hypotheses 1 to 3 of Theorem 3.45.12 hold. It gives M($F$) and local uniformization.

(2) $E'$ is a subfield of $F$, so it is a valued function field over $k$ (Definition 3.45.1, part 3). Theorem 3.48.7 gives M($E'$), for each rank of the valuation. For $m = 2$, part 1 finishes the proof.

(3) Here $\operatorname{trdeg}(F/E') \ge 1$, and Proposition 9.62.4, part 1, applies. $\square$

The definition of (O) does not exclude such a base. Let $F$ lie in (O), and let $E'$ be as in the theorem with $\operatorname{trdeg}(F/E') = 1$ and a separating element $y_1$. Then $E'(y_1)$ is dense in $F$ and $F/E'(y_1)$ is finite and separable, so $F \subseteq h(E'(y_1))$ (Proposition 9.62.4, part 2). If M($E'$) holds, then M($E'(y_1)$) holds (Proposition 3.45.10). So $(E', y_1)$ has every property of a datum of Theorem 9.4.6 except one: $y_1 \in \hat E'$, so $\operatorname{dist}(y_1, E'^{ac}) = \infty$. This is what Corollary 9.11.9, part 1, asks for every pair $(B, \eta)$ with M($B(\eta)$) on (O). Also $\operatorname{trdeg}_kE' = m + 1$ and $F \subseteq \hat E' \subseteq \operatorname{cl}(E')$, which is what Corollary 9.11.9, parts 1 and 3, asks. And $K_0 \not\subseteq E'$, so $E'$ gives no (C) at the coordinates $x$. We know no field of (O) with such a subfield $E'$, and there is none: a field of (O) has no dense subfield of transcendence degree at most $m + 1$ (Corollary 9.65.7).

The second route is the dense purely inseparable step.

**Proposition 9.62.11 (the dense purely inseparable step).** Assume the data of T5-R, and let $\partial_2$ be not continuous. Then $P_2 = K_0(t_1, t_2^p)$ is dense in $F$, $F = P_2(t_2)$, $t_2^p \in P_2$ and $t_2 \notin P_2$. So M($F$) follows from M($P_2$) and a positive answer to Question 3.45.16 for $(P_2, t_2)$. The same holds for $\partial_1$ with $P_1 = K_0(t_1^p, t_2)$ and $t_1$. Also, $(x, t_1, t_2^p)$ are data of Target T5 for $P_2$, and data of T5-R when $F$ lies in (O) (Proposition 9.72.13), with $\hat P_2 = \hat F$. If $F$ lies in (O), then (C) fails for $P_2$.

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. The last two claims are the observation of the report. Whether $P_2$ has a datum of Theorem 9.4.6 is open, so M($P_2$) is a real hypothesis.

*Proof.* Remark 9.62.2, part 1, gives the density. The element $t_2$ is transcendental over $K_0(t_1)$, so $[K_0(t_1, t_2) : K_0(t_1, t_2^p)] = p$, and $t_2 \notin P_2$. The hypotheses of Question 3.45.16 are: $P_2$ dense in $F$ with M($P_2$), $F = P_2(t_2)$, $t_2^p \in P_2$ and $t_2 \notin P_2$. All of them hold. For the data, $t_2^p$ is transcendental over $E$, and $P_2 = E(t_2^p)$ and $E$ are immediate over $K_0$ (Lemma 9.1.2, part 4), so $P_2$ is immediate over $E$. Since $P_2$ is dense, $\hat P_2 = \hat F$. By Corollary 9.10.10, part 1, (C) for $P_2$ means $\hat F = L_V$ for some $V \in \hat F$, which is (C) for $F$. $\square$

The field $P_2$ is not in $\mathcal H(F)$: the extension $P_2^h/P_2$ is separable, and $t_2$ is purely inseparable over $P_2$ and not in $P_2$ (Exercise 7). So Proposition 9.62.11 is the kind of step that Proposition 9.62.6, part 6, allows.

On the field of Theorem 9.71.8 only the $\partial_1$ case applies ($\partial_2$ is continuous, Theorem 9.71.9). The ladder of $\partial_1$ starts at $P_1$, and its rungs are the fields $K_0(t_1^{p^j}, t_2)$ with $j \ge 1$. In each rung, $t_1^{p^j}$ is again Krasner approximable over $L_{t_2}$ (Theorem 9.71.10).

**Theorem 9.62.12 (the split of (N2)).**

1. (N2) holds if and only if (N2-disc) and (N2-cont) hold. Both (O1-bi, disc) and (O1-bi, cont) are invariant under the swap of $t_1$ and $t_2$.
2. Let $F$ lie in (O1-bi, disc). Then $P_1$ or $P_2$ is dense in $F$ (Remark 9.62.2). If $m = 2$ and $F$ has a dense subfield of transcendence degree at most $3$ over $k$ that separably generates $F$, then M($F$) holds (Theorem 9.62.10). If $\partial_i$ is not continuous, then M($F$) follows from M($P_i$) and a positive answer to Question 3.45.16 for $(P_i, t_i)$ (Proposition 9.62.11). Condition (C) for coordinates other than $x$ is not excluded.
3. Let $F$ lie in (O) with $[\hat F : \hat F^p] = p^{m+2}$, in particular in (O1-bi, cont). Then (C) fails for all coordinates (Lemma 9.62.3), $F$ has no dense subfield of transcendence degree at most $m + 1$ (Proposition 9.62.4), and no chain of the tools of Proposition 9.62.6 contains M($F$). A positive answer to Question 3.45.16 as an extra tool does not change this, because no field of $\mathcal H(F)$ is the top of a dense purely inseparable step (Corollary 9.72.4).
4. Let FIN hold at $k(x, t_2)$ and at $k(x, t_1)$ for each field of (O1-bi). Then no field of (O1-bi, disc) has $\delta(F) = 1$. If moreover no field of (O1-bi) has $\delta(F) = 2$, then (O1-bi, disc) is empty. So then (N2) is equivalent to (N2-cont), and each field of (O1-bi) lies in (O1-W) with both derivations continuous, for both orders of $t_1$ and $t_2$. Whether (O1-bi, disc) is empty under FIN at both bases alone is open at $\delta = 2$ (Section 9.104).

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. Part 3 is in the form that the report gives, through Lemma 9.62.3 and Proposition 9.62.6. Part 4 needs no outside input. Its old form said that (O1-bi, disc) is empty under FIN at both bases alone, relative to [KT18, Lemma 2.4]. At $\delta = 2$ this is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof used. Section 9.93 shows that (O1-bi, cont) is empty (Corollary 9.93.9, part 3). So (N2-cont) holds vacuously, and (N2) is equivalent to (N2-disc) (Corollary 9.93.10, part 4). On (O) the full $p$-degree holds exactly on (O2) (Corollary 9.93.9, part 4), so part 3 is about (O2) only. Corollary 9.93.11, part 6, says that (O1-bi) is empty under the hypothesis of part 4. It uses part 4, so it is open at $\delta = 2$ too.

*Proof.* (1) This is a split of a set. The $p$-degree of $\hat F$ does not depend on the order of the generators, and the swap keeps (O) and bi-closed data (Theorems 9.11.10 and 9.11.17). (2) This collects Remark 9.62.2, Theorem 9.62.10 and Proposition 9.62.11. Lemma 9.62.3 needs the full $p$-degree, so it says nothing here. (3) This collects Lemma 9.62.3, Proposition 9.62.4, part 1, and Proposition 9.62.6, parts 5 and 6. (4) Let $F$ lie in (O1-bi, disc). A derivation is not continuous, so $\delta(F) \ge 1$ (Lemma 9.11.11, part 2). If $\delta(F) = 1$, then Proposition 9.62.8, part 5, second claim, makes both derivations continuous, which is false. So $\delta(F) = 2$, and under the extra hypothesis no such field exists. The last claim is Proposition 9.62.8, part 5, at $\delta(F) \le 1$. $\square$

So the claim of the old remark after Theorem 9.46.5 holds on (O1-bi, cont) in this form: no finite chain of the listed tools gives M there, and a positive answer to Question 3.45.16 added as a tool does not change this (Section 9.72). On (O1-bi, disc), two routes of the handbook stay open. Section 9.65 shows that the first of them, Theorem 9.62.10, and (C) for other coordinates have no instance on (O) (Corollary 9.65.7), so only the route of Proposition 9.62.11 remains. Under FIN at both bases, only (O1-bi, cont) and the fields of (O1-bi, disc) with $\delta(F) = 2$ are left (Theorem 9.62.12, part 4).

### Part E. The bi-closed Krasner limit field as a test case for (D3)

Section 9.58 builds an explicit field with bi-closed data on which neither derivation is continuous (Theorem 9.58.7). If it lies in (O), it lies in (O1-bi, disc), and Theorem 9.62.10 reduces M for it to a dense subfield of transcendence degree $m + 1$. The natural test base drops $x_1$. We show that the first obstruction to its density goes away if the multipliers of the construction are small enough.

We keep the construction and the notation of Part D of Section 9.58. So $m \ge 2$, $z \in \{x_1, x_1^{-1}\}$ with $\zeta = \nu(z) > 0$, $A(X) = X^p - zX$, $\mu \le \zeta$, the elements $s_n$ and the monomials $c_n \in K_0$ are those of Theorem 9.5.48, $t_1 = u = g_0 = s_0$, $m_n = \alpha_nz^{N_n}$ with $\alpha_n \in k^\times$, $a_n = \sum_{j=1}^nm_{j-1}s_j$ and $t_2 = \lim a_n$. Let $D_0$ be the derivation $\partial/\partial x_1$ of $K_0 = k(x)$ over $k(x_2, \dots, x_m)$. The elements $c_1$ and $z$ lie in $K_0$, and $D_0z \ne 0$. Put
$$\delta = \nu(D_0c_1 - (D_0z)s_1) - \zeta, \qquad \kappa_0 = \min(0, \mu - \zeta) - 2\zeta.$$
The number $\delta$ depends only on the tower of Theorem 9.5.48, and it is finite: if $D_0c_1 = (D_0z)s_1$, then $s_1 = D_0c_1/D_0z \in K_0$, against $s_1 \notin K^{(0)}$ (Theorem 9.5.48, part 3). We add one more lower bound on the multipliers:

- (M4) $\nu(m_n) > \max(\delta, 0) + n + (n + 1)\zeta - \kappa_0$ for each $n \ge 1$.

Since $\nu(m_n) = N_n\zeta$, condition (M4) holds for all large $N_n$. Conditions (M1) to (M3) of Section 9.58 are also lower bounds on $N_n$, given the earlier choices, and $\delta$ and $\kappa_0$ are fixed before any $m_n$ is chosen. So all four conditions can hold at once, and every claim of Theorem 9.58.7 stays true.

**Proposition 9.62.13 (a test base for the bi-closed Krasner limit field).** Let $F = k(x, t_1, t_2)$ be the field of Theorem 9.58.7, built with (M1) to (M4). Put $x' = (x_2, \dots, x_m)$ and $E' = k(x', t_1, t_2)$, and let $D$ be the derivation of $F$ over $E'$ with $Dx_1 = 1$.

1. $\operatorname{trdeg}_kE' = m + 1$, and $F = E'(x_1)$ with $x_1$ transcendental over $E'$. In particular $K_0 \not\subseteq E'$.
2. $D$ is not continuous.
3. If $x_1$ lies in the closure of $E'$, then $E'$ is dense in $F$, and $\nu(E'^\times) = \Gamma$. If also $m = 2$, then M($F$) holds.
4. If $F$ lies in (O), then it lies in (O1-bi, disc).

Status: a result of this project from the n2 research notes, checked by the referee report on them. Not in Lean. Part 2 is in the form that the report gives: the notes proved only that $D$ is not bounded, and the report showed that the same argument gives that $D$ is not continuous. Whether $x_1$ lies in the closure of $E'$ is open.

*Proof.* (1) The field $F$ has transcendence degree $m + 2$ over $k$ (Lemma 9.1.2, part 3), and it is generated over $k$ by the $m + 1$ generators of $E'$ and by $x_1$. So these $m + 2$ elements are algebraically independent over $k$. This gives both claims, and $x_1 \notin E'$.

(2) Step 1: $D$ on the tower. The derivation $D$ vanishes on $x_2, \dots, x_m$ and on $t_1$, so its restriction to $K_0$ is $D_0$, and $Dt_1 = 0$. The henselization $F^h$ is a separable algebraic extension of $F$, so $D$ has a unique extension to a derivation of $F^h$, which we also write $D$. Each $s_n$ lies in $F^h$ (Corollary 9.5.49, part 2). Each $s_n$ is separable over $K_0(s_{n-1})$, because the derivative of $A(X) - (s_{n-1} - c_n)$ is $-z \ne 0$. We apply $D$ to $A(s_n) = s_{n-1} - c_n$. Since $D(s_n^p) = 0$, we get
$$Ds_n = \frac{Dc_n - Ds_{n-1} - (Dz)s_n}{z} \quad (n \ge 1), \qquad Ds_0 = Dt_1 = 0.$$
So $Ds_1 = (D_0c_1 - (D_0z)s_1)/z$, and $\nu(Ds_1) = \delta$.

Step 2: values. Put $\kappa' = \min(0, \mu - \zeta)$, so $\kappa_0 = \kappa' - 2\zeta$. By Theorem 9.5.48, part 2, with $d = 0$, $\nu(s_n) = \nu(g_n) = \varepsilon_n/p^n$, and $\nu(c_n) = \varepsilon_{n-1}/p^{n-1}$. Each $\varepsilon_j$ lies in $(\mu - \zeta, \mu)$ and $\mu - \zeta \le 0$, so $\nu(s_n) \ge \kappa'$ and $\nu(c_n) \ge \kappa'$. A monomial $c$ of $K_0$ has $D_0c = \beta c/x_1$ for an integer $\beta$, and $\nu(x_1) = \pm\zeta$, so $\nu(D_0c) \ge \nu(c) - \zeta$. If $z = x_1$, then $Dz = 1$. If $z = x_1^{-1}$, then $Dz = -z^2$, with the value $2\zeta$. So $\nu(Dz) \ge 0$. For $q = \alpha z^N$ with $\alpha \in k^\times$ and $N \ge 0$ we get $\nu(Dq) \ge \nu(q) - \zeta$ in both cases (Exercise 9). The formula of Step 1 gives
$$\nu(Ds_j) \ge \min(\kappa' - \zeta, \nu(Ds_{j-1})) - \zeta.$$
Since $\kappa' - \zeta = \kappa_0 + \zeta$, induction from $Ds_0 = 0$ gives $\nu(Ds_j) \ge \kappa_0 - j\zeta$ for each $j \ge 1$.

Step 3: the sum. For $n \ge 2$,
$$Da_n - Da_{n-1} = D(m_{n-1})s_n + m_{n-1}Ds_n.$$
By Step 2 both terms have value at least $\nu(m_{n-1}) + \kappa_0 - n\zeta$. By (M4) for the index $n - 1$, this is larger than $\max(\delta, 0) + n - 1$. So $(Da_n)$ is a Cauchy sequence in $\mathbb{M}$, with the limit $\sigma$, and $\nu(\sigma - Da_1) > \delta$. Since $a_1 = s_1$ and $\nu(Ds_1) = \delta$, we get $\nu(\sigma) = \delta$. In particular $\sigma \ne 0$.

Step 4: conclusion. Suppose that $D$ is continuous on $F$. An additive map that is continuous at $0$ is uniformly continuous. So $D$ extends to a continuous additive map $\hat D$ of $\hat F$, and $\hat D$ satisfies the product rule, because the product is continuous. So $\hat D$ is a derivation of $\hat F$. The field $F^h$ lies in $\hat F$ (Theorem 4.2.11, part 3), so the restriction of $\hat D$ to $F^h$ is the unique extension of $D$. The elements $a_n$ lie in $F^h$ and converge to $t_2$ (Section 9.58, Part D). So $Da_n = \hat Da_n \to \hat Dt_2 = Dt_2 = 0$, because $t_2 \in E'$. This contradicts $\sigma \ne 0$.

(3) If $x_1$ lies in the closure of $E'$, then so does $F = E'(x_1)$. Let $y \in F^\times$, and take $y' \in E'$ with $\nu(y - y') > \nu(y)$. Then $\nu(y') = \nu(y)$. So $\nu(E'^\times) = \nu(F^\times) = \Gamma$ (Lemma 9.1.2, part 2). Let $m = 2$. Then $\operatorname{trdeg}_kE' = 3$, and $F = E'(x_1)$ is purely transcendental over $E'$, so it is separably generated over $E'$. Theorem 9.62.10, parts 1 and 2, gives M($F$).

(4) By Theorem 9.58.7, parts 5 and 6, neither derivation is continuous, and a field of (O) of this form lies in (O1-bi). So it lies in (O1-bi, disc). $\square$

Part 2 removes one obstruction. If $x_1$ lies in the closure of $E'$ and $D$ is continuous, then $\hat D$ vanishes on the closure of $E'$, because it vanishes on $E'$, but $\hat Dx_1 = 1$. So a continuous $D$ would rule out the density of $E'$, and part 2 shows that $D$ is not continuous. Part 3 gives a second necessary condition. For $m = 2$ it asks whether $\nu(x_1)$ lies in the value group of $k(x_2, t_1, t_2)$. This depends on the choice of the sequence $(\varepsilon_j)$ of Theorem 9.5.48, and we do not decide it. The field also has the dense subfields $P_1$ and $P_2$ of Proposition 9.62.11, so both routes of Theorem 9.62.12, part 2, apply to it. Proposition 9.65.9, part 3, shows that the hypothesis of Proposition 9.62.13, part 3, never holds: $x_1$ does not lie in the closure of $E'$.

### What stays open

1. (N2-cont): whether M holds on (O1-bi, cont). By Theorem 9.62.12, part 3, the tools of Proposition 9.62.6 give no M there, also with a positive answer to Question 3.45.16 as an extra tool (Corollary 9.72.4). Section 9.93 settles this item: (O1-bi, cont) is empty, so (N2-cont) holds vacuously (Corollary 9.93.9, part 3).
2. (D3), and with it (N2-disc): for $m = 2$, whether each field of (O1-bi, disc) has a dense subfield of transcendence degree $3$ that separably generates it. For general $m$, whether such a subfield of transcendence degree $m + 1$ exists and has M. Corollary 9.65.7 answers this: no field of (O) has such a subfield, so (D3) holds for $m = 2$ exactly when (O1-bi, disc) is empty.
3. Whether (C) holds for other coordinates on some field of (O1-bi, disc), and whether (C) moves between coordinates that are not equivalent (Proposition 9.20.32). Theorem 9.65.3 answers both: (C) does not depend on the coordinates (Remark 9.65.5), so it fails for all coordinates on (O).
4. Question 3.45.16 for $(P_i, t_i)$, and M($P_i$), on (O1-bi, disc). Section 9.78 reduces this item along the ladder of Section 9.72 (Theorem 9.78.6 and Corollary 9.78.7). Condition (T) of Theorem 9.72.10 at the step $(P_i, t_i, F)$ alone gives M($F$). The conditions (T-0), (EXIT-all) and (T|M-lad) of Definition 9.78.1 are open (Question 9.78.13).
5. Whether (O1-bi, disc) is empty without FIN, and whether (O1-bi) has any field at all (Section 9.46, What stays open, item 4).
6. For the field of Proposition 9.62.13: whether $x_1$ lies in the closure of $k(x_2, \dots, x_m, t_1, t_2)$, and for $m = 2$ whether $\nu(x_1)$ lies in the value group of $k(x_2, t_1, t_2)$. A yes to the first question for $m = 2$ gives M for this field. Proposition 9.65.9, part 3, answers the first question with no. Whether the field lies in (O) is open too (Theorem 9.58.7, part 6). If $\nu(x_1)$ lies in the value group of $k(x_2, \dots, x_m, t_1, t_2)$ and the field lies in (O), then $x_1$ has algebraic type over this field (Proposition 9.69.12). If it lies in (O), its deficit of Definition 9.78.1 is $1$ or $2$ (Proposition 9.78.2, part 1), and which one holds is open. Proposition 9.78.3 describes the derivations of its ladder fields in each case.
7. Proposition 3.60.17 and the tools of Sections 9.51, 9.60 and 9.66 can be added to the list of Proposition 9.62.6 on the full-$p$-degree part of (O) without changing parts 5 and 6 (Proposition 9.73.8). On (O1-bi, disc) the question stays open.

### Exercises

1. Let $w \in k[[u]]$ be transcendental over $k(u)$, with the $u$-adic valuation, and put $E' = k(u, w)$. Show that $E'$ is dense in $k((u))$, that $[E' : E'^p] = p^2$, and that $[k((u)) : k((u))^p] = p$. Show that the derivation $d/dw$ of $E'$ over $k(u)$ is not continuous. *Hint:* $w$ is a limit of polynomials in $u$, and a continuous derivation that vanishes on $k(u)$ vanishes on the closure of $k(u)$.
2. Let $L \subseteq \mathbb{M}$ be complete. Show that $L^p$ is complete. *Hint:* the map $b \mapsto b^p$ is a bijection from $L$ onto $L^p$ with $\nu(b^p - c^p) = p\nu(b - c)$, so it sends Cauchy sequences to Cauchy sequences in both directions.
3. Let $F$ be a field of the data of Target T5, and let $u \in F$ with $F \subseteq L_u$. Show that $K_0(u)$ is dense in $F$, contains $K_0$, and has transcendence degree $m + 1$. Explain why this does not contradict Proposition 9.62.4, part 1. *Hint:* (C) holds at $u$, so $F$ is not in (O).
4. Let $\partial_2$ be not continuous. Show directly that $K_0(t_1, t_2^{p^2})$ is dense in $F$. *Hint:* apply the Frobenius map to $t_2 \in \hat F^p(x, t_1)$, and use that $\hat F^{p^2}(x^p, t_1^p)$ is closed.
5. Let $E' \in \mathcal H(F)$ and $E' \subseteq E'' \subseteq F$. Show that $E'' \in \mathcal H(F)$. *Hint:* $E''^h$ is henselian and contains $E'$, so it contains $E'^h$ (Theorem 4.2.11, part 1).
6. In Example 9.46.8, show that $x' \in u^{N\gamma'}k[[u^{\gamma'}]]$ lies in the closure of $K_0$. *Hint:* $\gamma' \in \Gamma$, so $u^{\gamma'}$ is a monomial in $x$, and the partial sums of $x'$ lie in $K_0$ and converge to $x'$.
7. Let $\partial_2$ be not continuous. Show that $P_2 \notin \mathcal H(F)$. *Hint:* each element of $P_2^h$ is separable over $P_2$, and $t_2$ is not.
8. Let $F$ lie in (O) with $[\hat F : \hat F^p] = p^{m+2}$, and let $E' \in \mathcal H(F)$. Show that a family in $E'$ with values linearly independent over $\mathbb{Q}$ has at most $m$ elements. *Hint:* the henselization is immediate, so $E'$ and $F$ have the same value group.
9. In the setting of Part E, let $q = \alpha z^N$ with $\alpha \in k^\times$ and $N \ge 0$. Show that $\nu(Dq) \ge \nu(q) - \zeta$ for $z = x_1$ and for $z = x_1^{-1}$. *Hint:* $Dq = N\alpha z^{N-1}Dz$, and $Dz$ is $1$ or $-z^2$.

### What this section does not prove

1. It does not prove (N2), (N2-cont), (N2-disc) or (D3).
2. It does not prove that (N2) needs a method outside this handbook. It shows only that the listed tools fail on (O1-bi, cont), also with a positive answer to Question 3.45.16 as an extra tool (Section 9.72).
3. It does not decide whether (O1-bi), (O1-bi, cont) or (O1-bi, disc) is empty. Under FIN at both bases, no field of (O1-bi, disc) has $\delta = 1$, and the emptiness of (O1-bi, disc) is open at $\delta = 2$ (Section 9.104). Section 9.93 shows that (O1-bi, cont) is empty.
4. It constructs no field of (O1-bi) and no dense subfield of a field of (O). For the field of Section 9.58 it does not decide whether $x_1$ lies in the closure of $k(x_2, \dots, x_m, t_1, t_2)$; it removes only one obstruction (Proposition 9.62.13).
5. It does not prove M on any field of (O). Target T5 stays open. No statement of this section is in Lean.

### The next step

On (O1-bi, disc) the next step is to test (D3) on candidate fields, first on the field of Proposition 9.62.13: to find, for $m = 2$, a dense subfield of transcendence degree $3$ that separably generates the field, or to prove that none exists. Section 9.65 proves that none exists on any field of (O) (Corollary 9.65.7). A second step is Question 3.45.16 for the fields $P_i$, where the base has the same completion as $F$. On (O1-bi, cont) the listed tools give nothing, even with a positive answer to Question 3.45.16 (Section 9.72), so a new tool is needed there, or a proof that (O1-bi, cont) is empty. Section 9.93 gives that proof (Corollary 9.93.9, part 3).

### Status

- Lemmas 9.62.1 and 9.62.3, Propositions 9.62.4 to 9.62.9, 9.62.11 and 9.62.13, and Theorems 9.62.10 and 9.62.12 are results of this project from the n2 research notes, checked by the referee report on them. Remark 9.62.2 is a remark from the same notes, checked by the same report. Its part 1 is Lemma 9.13.6, part 3.
- Lemma 9.62.3 and Proposition 9.62.6 were found by the report. They replace the general claims of the notes, which the notes proved only for subfields of the form $K_0(u, v)$ and for the fixed coordinates $x$.
- The section applies every repair of the report: the citations in Propositions 9.62.4, 9.62.7 and 9.62.8 and in Theorem 9.62.10; the henselization class (Proposition 9.62.6); the lemma for all coordinates (Lemma 9.62.3); the remark on descent inside the henselization after Proposition 9.62.6; the reason in Remark 9.62.2, part 2; the restriction to $Y = t_1$ in Proposition 9.62.9, part 2; the conclusion "not continuous" in place of "not bounded" in Proposition 9.62.13, part 2; and the wording of the conclusions in Theorem 9.62.12 and in the correction of Section 9.46.
- The report proposed the number 9.51 (or 9.50) for this section. Those numbers are not available, so all results are in this section, and the edits elsewhere point to Section 9.62.
- The report confirmed an overstatement in the remark after Theorem 9.46.5 and in item 3 of What stays open of Section 9.46. It is not a false theorem: no proof uses it. We corrected both in place.
- Left out: the heuristic parts of the notes, a list of tools from the literature, a heuristic guess about emptiness under FIN, a script check and a restatement of Example 9.12.8. The part of the notes on the candidate field of Section 9.58 is Part E, with the construction of Section 9.58 in place of the construction of the notes.
- The second claim of Proposition 9.62.8, part 5, Theorem 9.62.12, part 4, and the last claim of Proposition 9.62.4, part 1, were relative to [KT18, Lemma 2.4]. They now hold at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). At $\delta = 2$ they are open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that their old proofs used. The third claim of Proposition 9.62.8, part 5, is relative to [Ax70, p. 417].
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A dense subfield of small transcendence degree bounds the $p$-degree of the completion, and the $p$-degree measures the continuity of the derivations. So the tools that go through a small dense base, or through a closure of a small field, live only where a derivation is not continuous. Where both derivations are continuous, the tools must pass through the subfields with the same henselization, and these keep every property of (O) that excludes a tool.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Used: the Theorem on p. 417, through Theorem 9.17.16, in Proposition 9.62.8, part 5.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used. Earlier versions used Lemma 2.4, through Corollaries 9.15.18 and 9.16.4, in Propositions 9.62.4 and 9.62.8 and in Theorem 9.62.12. These statements now hold at $\delta = 1$ through Section 9.103, and they are open at $\delta = 2$. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
