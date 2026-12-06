---
title: "Henselian good pairs force full p-degree"
nodes: []
sources: [EP, Te, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Henselian good pairs force full $p$-degree

The statement (TERM) of Definition 9.24.17, part 2, asks for a henselian good pair: two elements $u, v$ of $N_2$ with $N_2 = h(k(x, u, v))$ and $v$ good over $k(x, u)$. Section 9.79 shows that (TERM) fails at the exchange field $F_{ex}$ (Theorem 9.79.2), with four hypotheses on the field. Section 9.93 shows that $\tau(F) = 2$ if and only if $[\hat F : \hat F^p] = p^{m+2}$ (Theorem 9.93.2). This section connects the two. A henselian good pair, at a field where condition (C) fails, forces the full $p$-degree. So it forces $\tau(F) = 2$. Hence (TERM) fails at every field of (O) with $\tau(F) = 1$, and the statement (TERM)$_{(\mathrm O),\tau=1}$ is the same as the statement that (O) has no field with $\tau(F) = 1$.

We prove four things.

- A derivation that is bounded on a field $B$ extends, bounded, across an element $v$ of transcendental type over $B$ with a finite distance, when we put $\tilde Dv = 0$ (Lemma 9.94.1). The constant grows by $\lambda - \nu(v)$, where $\lambda = \operatorname{dist}(v, B)$. Example 9.94.3 shows that the finite distance is needed.
- Every datum of T5-R in cell 2 with $\lambda_1 < \infty$ has two bounded coordinate derivations. So it has the full $p$-degree, (C) fails for it, and $\tau = 2$ (Proposition 9.94.4).
- Let (C) fail for $F$, and let $(u, v)$ be a henselian good pair for $N_2$. Then $(x, u, v)$ are data of T5-R in cell 2 with $\lambda_1 < \infty$ for the field $k(x, u, v)$, and this field has the same completion as $F$. So $[\hat F : \hat F^p] = p^{m+2}$ (Theorem 9.94.7).
- The consequences for T5 (Corollaries 9.94.9 to 9.94.11 and Remark 9.94.12). (TERM) fails at each field of (O). Theorem 9.79.2 holds with two of its four hypotheses. Part 6 of Theorem 9.10.16 is vacuous. The remaining case of Corollary 9.8.10, part 4, needs $z$ dense or $\lambda_1 = \infty$. Several conditional statements of Sections 9.66, 9.73 and 9.74 now ask only for the emptiness of a class.

The idea is short. In cell 2 with $\lambda_1 < \infty$ the two coordinates are far from the algebraic closures of the fields below them. The bound of Lemma 9.4.2 turns a finite distance into a bound for a derivation. A bounded derivation $D$ with $Du = 1$ that kills a field $M$ keeps $u$ at a finite distance from $M$. Two such derivations give the full $p$-degree by Lemma 9.11.11. The only new step is to carry the derivation $d/du$ across the second coordinate $v$, and the transcendental type of $v$ makes this possible.

The theorem does not prove that (O) has no field with $\tau = 1$. It shows that (TERM) on these fields is this emptiness, and not a weaker step toward it.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. Let $(F, \nu, x, t_1, t_2)$ be data of Target T5 (Definition 9.1.1), with $x = (x_1, \dots, x_m)$, $K_0 = k(x)$, $E = K_0(t_1)$, $N_1 = h(E)$ and $N_2 = h(F) = F^h$. The valuation $\nu$ has rank one and real values, and the values $\nu(x_1), \dots, \nu(x_m)$ are a basis of the value group $\Gamma$ of $F$. By Lemma 9.1.3, $m \ge 1$. The field $F$ is immediate over $K_0$.

Let $\mathbb{M}$ be a big field (Section 9.8). It is complete and algebraically closed, its valuation has rank one, and it contains $\hat F$. We take the algebraic closure $\tilde\Omega$ of $\hat F$ inside $\mathbb{M}$, and henselizations inside $\tilde\Omega$. For $S \subseteq \mathbb{M}$, $L_S$ is the closure of $K_0(S)$ in $\mathbb{M}$, and $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ (Definition 9.8.1). For $y \in \mathbb{M}$ and a subfield $B \subseteq \mathbb{M}$ we put $\operatorname{dist}(y, B) = \sup_{b \in B}\nu(y - b) \in \mathbb{R} \cup \{\infty\}$. The words dense, good, good pair, cell 1 to cell 4, the derivations $\partial_1$ and $\partial_2$, the class (O) and its parts are those of the Setting of Section 9.24. Condition (C) at $V$ says: $V \in \hat F$, $K_0(V)/K_0$ is immediate, and $F \subseteq L_V$. We say that (C) fails for $F$ if it fails at each $V \in \hat F$. By Corollary 9.10.10, part 1, (C) holds for $F$ if and only if $\hat F = L_V$ for some $V \in \hat F$. So (C) depends only on $\hat F$.

Derivations. Let $B \subseteq \mathbb{M}$ be a subfield. A derivation $D \colon B \to \mathbb{M}$ is an additive map with $D(ab) = aDb + bDa$. It is *bounded with the constant* $C \in \mathbb{R}$ if $\nu(Dy) \ge \nu(y) - C$ for each $y \in B$. A bounded derivation is continuous, since $\nu(Da - Db) \ge \nu(a - b) - C$. For $B \supseteq K_0$ the converse holds too (Lemma 9.11.2, part 1). The kernel of a derivation is a subfield.

Two facts of rank one. We use them often.

- (CH) A complete field of rank one is henselian [EP]. So each $L_S$ and each $\operatorname{cl}(S)$ is henselian.
- (HC) Let $A \subseteq \tilde\Omega$ be a subfield, and let $\hat A$ be its closure in $\mathbb{M}$. Then $h(A) \subseteq \hat A$. Indeed, $\hat A$ is henselian by (CH). The field $A^{sep} \cap \hat A$ is relatively separably closed in $\hat A$, so it is henselian [EP]. It contains $A$, so it contains the henselization $h(A)$. This is the fact behind Lemma 9.8.2, part 4, and the first step of the proof of Lemma 9.73.5.

So rank one makes the closures henselian, and it puts the henselization inside the closure. The proofs below need both facts. This is why rank one is essential for them.

### Part A. Extension across an element of transcendental type

Let $B \subseteq \mathbb{M}$ be a subfield, let $D \colon B \to \mathbb{M}$ be a derivation, and let $v \in \mathbb{M}$ be transcendental over $B$. Then $D$ has exactly one extension $\tilde D \colon B(v) \to \mathbb{M}$ with $\tilde Dv = 0$. For $P = \sum_jc_jX^j \in B[X]$ write $P^D = \sum_jD(c_j)X^j$. Then $\tilde D(P(v)) = P^D(v)$, and the quotient rule gives $\tilde D$ on $B(v)$. The question is whether $\tilde D$ stays bounded. The answer is yes when $v$ has the transcendental type over $B$ with a finite distance.

**Lemma 9.94.1 (a bounded derivation across an element of transcendental type).** Let $B \subseteq \mathbb{M}$ be a subfield, and let $D \colon B \to \mathbb{M}$ be a derivation, bounded with the constant $C$. Let $v \in \mathbb{M}$ be transcendental over $B$, with $\lambda = \operatorname{dist}(v, B) < \infty$ and with the transcendental approximation type over $B$ (Definition 3.58.2). Let $\tilde D$ be the derivation of $B(v)$ with $\tilde D|_B = D$ and $\tilde Dv = 0$.

1. $\nu(v - \beta) < \lambda$ for each $\beta \in \mathbb{M}$ that is algebraic over $B$. In particular $\nu(v) < \lambda$.
2. $\tilde D$ is bounded with the constant $C + (\lambda - \nu(v))$.

Status: a result of this project, checked by the referee report on it. Part 1 is Lemma 9.6.1, part 1. Part 2 is the new step.

This statement is not in Lean. The Lean form is planned, in the module `T5GoodPairPDegree.lean`, as `valuation_derivation_le_of_transcendentalType`. This work is in progress.

*Proof.* (1) This is Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$, $L = B$ and $y = v$. The element $\beta = 0$ is algebraic over $B$, so $\nu(v) < \lambda$.

(2) Put $\delta = \lambda - \nu(v)$. Then $\delta > 0$ by part 1. First let $y = P(v)$ with $P \in B[X]$ nonzero. We show that $\nu(P^D(v)) \ge \nu(P(v)) - C - \delta$. If $P^D = 0$, then $\tilde Dy = 0$, and there is nothing to prove. Let $P^D \ne 0$. Let $R \subseteq \mathbb{M}$ be the finite set of the roots of $P$ and of $P^D$. Each $\beta \in R$ is algebraic over $B$, so $\nu(v - \beta) < \lambda$ by part 1. This inequality is strict, and the set $R$ is finite. Since $\lambda$ is the supremum of $\nu(v - b)$ over $b \in B$, there is $c \in B$ with
$$\nu(v - c) > \nu(v) \quad\text{and}\quad \nu(v - c) > \nu(v - \beta) \text{ for each } \beta \in R.$$
Then $\nu(c - \beta) = \nu(v - \beta)$ for each $\beta \in R$, and $\nu(c) = \nu(v)$. Write $P = a\prod_\beta(X - \beta)$ and $P^D = a'\prod_\beta(X - \beta)$, with multiplicity. Then $P(c) \ne 0$, and
$$\nu(P(c)) = \nu(P(v)), \qquad \nu(P^D(c)) = \nu(P^D(v)).$$
In $B$ the rule for products gives $D(P(c)) = P^D(c) + P'(c)Dc$, so
$$P^D(c) = D(P(c)) - P'(c)\,Dc.$$
We bound the two terms on the right. First, $\nu(D(P(c))) \ge \nu(P(c)) - C \ge \nu(P(c)) - C - \delta$, since $\delta > 0$. Second, if $P$ is not constant, then $P'(c)/P(c) = \sum_\beta(c - \beta)^{-1}$, over the roots of $P$ with multiplicity. Each term has the value $-\nu(c - \beta) = -\nu(v - \beta) > -\lambda$. So $\nu(P'(c)) \ge \nu(P(c)) - \lambda$. This also holds if $P' = 0$. Also $\nu(Dc) \ge \nu(c) - C = \nu(v) - C$. So
$$\nu(P'(c)\,Dc) \ge \nu(P(c)) - \lambda + \nu(v) - C = \nu(P(c)) - C - \delta.$$
Hence $\nu(P^D(v)) = \nu(P^D(c)) \ge \nu(P(v)) - C - \delta$.

Now let $y = P(v)/Q(v)$ with $P, Q \in B[X]$ and $Q \ne 0$. Then $\tilde Dy = (Q(v)\tilde D(P(v)) - P(v)\tilde D(Q(v)))/Q(v)^2$. The first term has the value at least $\nu(P(v)) - C - \delta - \nu(Q(v)) = \nu(y) - C - \delta$. The second term has the value at least $\nu(P(v)) + \nu(Q(v)) - C - \delta - 2\nu(Q(v)) = \nu(y) - C - \delta$. So $\nu(\tilde Dy) \ge \nu(y) - C - \delta$. $\square$

The proof uses the strict inequality of part 1 twice: for $\nu(v) < \lambda$, and for the choice of $c$. It does not use any property of the type beyond part 1. In the multiplicative form, with $|y| = e^{-\nu(y)}$ and $d = e^{-\lambda}$, the lemma says $\|\tilde D\| \le \|D\|\max(1, |v|/d)$, and here $|v|/d = e^{\lambda - \nu(v)} > 1$.

**Example 9.94.2 (the choice of the fixed element).** In Lemma 9.94.1, let $c_0 \in B$ and put $v' = v - c_0$. Then $B(v') = B(v)$, $\operatorname{dist}(v', B) = \lambda$, and $v'$ has the transcendental type over $B$. Let $\tilde D'$ be the extension with $\tilde D'v' = 0$. Then $\tilde D'v = Dc_0$, and so $\tilde D' = \tilde D + Dc_0 \cdot \partial_v$, where $\partial_v$ is the derivation of $B(v)$ over $B$ with $\partial_vv = 1$. Lemma 9.94.1 gives the constant $C + (\lambda - \nu(v - c_0))$ for $\tilde D'$. Choose $c_0$ with $\nu(v - c_0)$ close to $\lambda$. Then the constant for $\tilde D'$ is close to $C$. The constant for $\tilde D$ does not improve. So the bound depends on the element that the extension kills, and not only on the field $B(v)$.

Status: an example written for this section. It has not had an outside reading.

This statement is not in Lean.

**Example 9.94.3 (a dense element: no bounded extension).** The finite distance in Lemma 9.94.1 is needed. Let $u \in \hat F$ be transcendental over $K_0$, with $K_0(u)/K_0$ immediate and $\operatorname{dist}(u, K_0) < \infty$. For example, take $u = t_1$ in Example 9.9.6, where $\lambda_1 = 1$. Put $B = K_0(u)$, and let $D = d/du$ on $B$. By Proposition 9.8.6 and Lemma 9.4.2, $D$ is bounded with the constant $\operatorname{dist}(u, K_0)$. Let $\hat K_0$ be the closure of $K_0$ in $\mathbb{M}$. It contains the closure of $k(x_1)$, which is a copy of $k((x_1))$. The field $k((x_1))$ has infinite transcendence degree over $k(x_1)$. So $\hat K_0$ has infinite transcendence degree over $K_0$, and there is $w \in \hat K_0$ transcendental over $B$. Put $v = u + w$. Then $v$ is transcendental over $B$. Take $a_n \in K_0$ with $\nu(w - a_n) \to \infty$. Then $\nu(v - (u + a_n)) \to \infty$, so $v$ is dense over $B$. Let $\tilde D$ be the extension with $\tilde Dv = 0$. Then $\tilde Dw = \tilde Dv - Du = -1$, and $\tilde D(w - a_n) = -1$, since $D$ kills $K_0$. So $\nu(\tilde D(w - a_n)) = 0$, while $\nu(w - a_n) \to \infty$. Hence $\tilde D$ is not bounded, and it is not continuous.

Status: an example written for this section. It has not had an outside reading.

This statement is not in Lean.

### Part B. Cell 2 with $\lambda_1 < \infty$ has full $p$-degree

Now we apply Lemma 9.94.1 to a datum of T5-R. We write the datum as $(x, u, v)$, because Part C applies the result to a pair $(u, v)$ that is not the given pair $(t_1, t_2)$.

**Proposition 9.94.4 (cell 2 with $\lambda_1 < \infty$ has full $p$-degree).** Let $(x, u, v)$ be data of T5-R for the field $K' = K_0(u, v) \subseteq \mathbb{M}$. Assume that $\lambda_u = \operatorname{dist}(u, K_0) < \infty$, and that $v$ has the transcendental type over $K_0(u)$, with $\lambda_v = \operatorname{dist}(v, K_0(u)) < \infty$. So $K'$ lies in cell 2, with $\lambda_1 < \infty$. Let $\partial_u$ be the derivation of $K'$ over $K_0(v)$ with $\partial_uu = 1$, and let $\partial_v$ be the derivation of $K'$ over $K_0(u)$ with $\partial_vv = 1$.

1. $\partial_u$ is bounded on $K_0(u)$ with the constant $\lambda_u$. On $K'$ it is bounded with the constant $\lambda_u + \lambda_v - \nu(v)$, and $\lambda_v > \nu(v)$.
2. $\partial_v$ is bounded on $K'$ with the constant $\lambda_v$, and no smaller constant works.
3. $\operatorname{dist}(u, \hat K'^p(x, v)) \le \lambda_u + \lambda_v - \nu(v)$ and $\operatorname{dist}(v, \hat K'^p(x, u)) \le \lambda_v$. In particular $u \notin \hat K'^p(x, v)$ and $v \notin \hat K'^p(x, u)$.
4. $[\hat K' : \hat K'^p] = p^{m+2}$, $(x, u, v)$ is a $p$-basis of $\hat K'$, and (C) fails for $K'$.
5. $\tau(K') = 2$.

Status: a result of this project, checked by the referee report on it. Parts 1 to 4 use no input on $\tau$. Part 5 rests on Theorem 9.93.2, part 2.

This statement is not in Lean. The Lean form is planned, in the module `T5GoodPairPDegree.lean`, through `valuation_derivation_le_of_hasFiniteAlgebraicDistance` (Lemma 9.4.2 for one derivation), `valuation_derivation_le_of_transcendentalType` and `hasFiniteDistance_of_derivation_bound` (the distance bound of part 3). This work is in progress.

*Proof.* Since $\lambda_u < \infty$, we have $m \ge 2$ (the Setting of Section 9.24, through Lemma 3.57.3).

(1) By Proposition 9.8.6 for the data $(x, u, v)$, $\Lambda = \operatorname{dist}(u, K_0^{ac}) = \lambda_u < \infty$. Lemma 9.4.2 with $B = K_0$, $\eta = u$ and $l = 1$ gives $\nu(\partial_uy) \ge \nu(y) - \lambda_u$ for $y \in K_0(u)$. Now apply Lemma 9.94.1 with $B = K_0(u)$, $D = \partial_u|_{K_0(u)}$, $C = \lambda_u$ and the element $v$. Its extension with $\tilde Dv = 0$ is $\partial_u$ on $K'$. Part 1 of the lemma gives $\lambda_v > \nu(v)$, and part 2 gives the constant $\lambda_u + (\lambda_v - \nu(v))$.

(2) By Lemma 9.6.1, part 3, with $L = K_0(u)$ and $L' = K_0(u)^{ac}$, we get $\operatorname{dist}(v, K_0(u)^{ac}) = \lambda_v$. Lemma 9.4.2 with $B = K_0(u)$, $\eta = v$ and $l = 1$ gives the constant $\lambda_v$ for $\partial_v$. Let $C'$ be any constant for $\partial_v$. Take $c_n \in K_0(u)$ with $\nu(v - c_n) \to \lambda_v$. Then $\partial_v(v - c_n) = 1$, so $0 \ge \nu(v - c_n) - C'$ for each $n$, and $C' \ge \lambda_v$.

(3) Let $C_u = \lambda_u + \lambda_v - \nu(v)$. By Lemma 9.11.2, part 2, $\partial_u$ extends to a continuous derivation $D_u$ of $\hat K'$, bounded with the same constant. The derivation $D_u$ kills $p$-th powers, $x$ and $v$. Its kernel is a field, so $D_u$ kills $M = \hat K'^p(x, v)$. For $y \in M$ we get $D_u(u - y) = 1$, so $0 \ge \nu(u - y) - C_u$. So $\operatorname{dist}(u, M) \le C_u$. Since $\operatorname{dist}(u, M) < \infty$, $u \notin M$. The claim for $v$ is the same, with the extension of $\partial_v$.

(4) By parts 1 and 2 and Lemma 9.11.2, part 1, $\partial_u$ and $\partial_v$ are continuous. These are the derivations $\partial_1$ and $\partial_2$ of the data $(x, u, v)$. Lemma 9.11.11, part 2, gives $[\hat K' : \hat K'^p] = p^{m+2}$, and its proof gives the $p$-basis. Lemma 9.11.11, part 3, gives that (C) fails for $K'$.

(5) This is Theorem 9.93.2, part 2, for the data $(x, u, v)$. $\square$

Part 3 is the direct form of part 4. It shows the full $p$-degree with no appeal to Lemma 9.11.11: by part 3 and Lemma 9.8.19, the chain $\hat K'^p \subseteq \hat K'^p(x) \subseteq \hat K'^p(x, v) \subseteq \hat K'$ has the degrees $p^m$, at least $p$ and at least $p$. This is also the form planned for Lean.

The hypothesis $\lambda_u < \infty$ is needed. Example 9.8.7, part 2, is a datum of T5-R in cell 2 with $\lambda_1 = \infty$ and $\tau(F) = 1$. There $t_1$ lies in the closure of $K_0$, and $\partial_1$ is not continuous (Theorem 9.12.2, part 2, and Theorem 9.93.2, part 3).

**Example 9.94.5 (three fields of cell 2).**

1. Take Example 9.9.6. There $p = 2$, $m = 2$, $\lambda_1 = 1$, $\lambda_2 = 2$, $\nu(t_2) = 3 - \sqrt2$, and $F$ lies in cell 2. By Proposition 9.94.4, $\partial_1$ is bounded with the constant $1 + 2 - (3 - \sqrt2) = \sqrt2$, and $\partial_2$ with the constant $2$. So $\operatorname{dist}(t_1, \hat F^2(x, t_2)) \le \sqrt2$, $[\hat F : \hat F^2] = 16$, (C) fails for $F$, and $\tau(F) = 2$. Here M($F$) holds by Theorem 9.3.3, so $F$ is not in (O). It is a field with M where (C) gives no proof of M.
2. Take Example 9.82.9. There $\lambda_1 = 0$, $\lambda_2 = 1$, and $(x, Y', y)$ are data of T5-R in cell 2. By Exercise 5 of Section 9.82, $\nu(y) = 2 - \sqrt2$. So $\partial_1$ is bounded with the constant $0 + 1 - (2 - \sqrt2) = \sqrt2 - 1$, and $\partial_2$ with the constant $1$. The field has the full $p$-degree, (C) fails for it, and $\tau(F) = 2$. Example 9.82.9 leaves open whether (C) fails and whether $F \subseteq \operatorname{cl}(t_2)$. So (C) fails, and $F \not\subseteq \operatorname{cl}(t_2)$ by Theorem 9.93.2, part 1.
3. Take the sharp data $(x, Y, z)$ of Example 9.76.5, with its hypothesis that $h(K_0(Y))$ is algebraically maximal. Then $\tau(F^\sharp) = 2$ if and only if $\operatorname{dist}(z, K_0(Y)) < \infty$. Indeed, if $\tau(F^\sharp) = 2$, then the distance is finite by Theorem 9.37.5, part 4. Conversely, let the distance be finite. The element $z$ is good over $h(K_0(Y))$ (Example 9.76.5, part 3), so it has the transcendental type over $K_0(Y)$ by Lemma 9.24.15. Also $\operatorname{dist}(Y, K_0) = \lambda \le 0$. So Proposition 9.94.4 applies, and $\tau(F^\sharp) = 2$. If the distance is infinite, then $z \in L_Y$, so $F^\sharp \subseteq L_Y$, (C) holds at $Y$, and $\tau(F^\sharp) = 1$.

Status: consequences of Proposition 9.94.4, written for this section. They have not had an outside reading. Part 2 is relative as Example 9.82.9 is. Part 3 is relative as Example 9.76.5 is.

This statement is not in Lean.

**Remark 9.94.6 (a proof by hand of the $p$-degree step).** Part 4 of Proposition 9.94.4 also has a direct proof, without Theorem 9.11.3. Let $H = \hat K'$, and let $D_u$ and $D_v$ be the continuous extensions of $\partial_u$ and $\partial_v$ to $H$. Put $S_H = H^p(x)$. Then $[S_H : H^p] = p^m$ by Lemma 9.8.19, and $D_u$ and $D_v$ kill $S_H$. Also $D_uv = 0$ and $D_vu = 0$. We claim that the $p^2$ monomials $u^iv^j$ with $0 \le i, j < p$ are linearly independent over $S_H$. Let $\sum_{i,j}c_{ij}u^iv^j = 0$ with $c_{ij} \in S_H$, not all $0$. Let $i_0$ be the largest $i$ with $c_{ij} \ne 0$ for some $j$, and let $j_0$ be the largest $j$ with $c_{i_0j} \ne 0$. Apply $D_u^{i_0}$. The terms with $i < i_0$ vanish, and the terms with $i = i_0$ become $i_0!\,c_{i_0j}v^j$. Now apply $D_v^{j_0}$. Only the term $i_0!\,j_0!\,c_{i_0j_0}$ is left. Since $i_0, j_0 < p$, it is not $0$. But it is $D_v^{j_0}D_u^{i_0}(0) = 0$. This is a contradiction. So $[H : S_H] \ge p^2$, and $[H : H^p] \ge p^{m+2}$. Since $K' = K'^p(x, u, v)$, Lemma 7.2.2, parts 2 and 3, gives $[H : H^p] \le p^{m+2}$, so equality holds.

Status: a result of this project, checked by the referee report on it, which found this proof correct. The report notes that the handbook does not need it, because Lemma 9.11.11, part 2, is already there. We give it as a second proof.

This statement is not in Lean.

### Part C. The main theorem

We now show that a henselian good pair, at a field where (C) fails, is a presentation of cell 2 with $\lambda_1 < \infty$. Then Part B applies.

**Theorem 9.94.7 (a henselian good pair forces full $p$-degree).** Let $F$ be a field of the data of Target T5. So $k$ is algebraically closed, $\nu$ has rank one, $m \ge 1$, the values of $x$ are a basis of $\Gamma$, and $F/K_0$ is immediate. Assume that (C) fails for $F$. Let $(u, v)$ be a henselian good pair for $N_2$: $u, v \in N_2$, $v$ is transcendental over $K_0(u)$, $N_2 = h(K_0(u, v))$, and $v$ is good over $h(K_0(u))$. Put $K' = K_0(u, v)$. Then:

1. $u$ is transcendental over $K_0$, and $\lambda_u = \operatorname{dist}(u, K_0) < \infty$.
2. $v$ has the transcendental type over $K_0(u)$, and $\lambda_v = \operatorname{dist}(v, K_0(u)) < \infty$.
3. $(x, u, v)$ are data of T5-R for $K'$, in cell 2 with $\lambda_1 < \infty$. Also $h(K') = N_2$ and $\hat K' = \hat F$.
4. $[\hat F : \hat F^p] = p^{m+2}$.

Equivalently: if (C) fails for $F$ and $[\hat F : \hat F^p] < p^{m+2}$, then $N_2$ has no henselian good pair.

Status: a result of this project, checked by the referee report on it, with its three repairs: the split on $\operatorname{dist}(u, K_0) = \infty$ in the proof of part 1, the use of Proposition 9.8.6 in the proof of part 4, and the hypothesis $[\hat F : \hat F^p] < p^{m+2}$ in place of $[\hat F : \hat F^p] = p^{m+1}$. The theorem uses no input on $\tau$.

In Lean: `Singularity.T5GoodPairPDegree.not_isDiscontinuous_fieldIn_of_isHenselianGoodPair`, for the field $k(x, u, v)$.

*Proof.* The field $\hat F$ is complete of rank one. By (HC), $N_2 = h(F) \subseteq \hat F$. So $u, v \in \hat F$. The field $N_2$ is immediate over $F$, and $F$ is immediate over $K_0$. So each field between $K_0$ and $N_2$ is immediate over $K_0$. In particular $K_0(u)/K_0$ and $K_0(v)/K_0$ are immediate. So condition (C) at $u$ and at $v$ asks only whether $F \subseteq L_u$, or $F \subseteq L_v$.

Step 1: $u$ is transcendental over $K_0$. Otherwise $N_2$ is algebraic over $K_0(v)$, and $\operatorname{trdeg}_kN_2 \le m + 1$. But $N_2$ is algebraic over $F$, and $\operatorname{trdeg}_kF = m + 2$ (Lemma 9.1.2).

Step 2: the distance of $u$. Suppose that $\operatorname{dist}(u, K_0) = \infty$. Then $u \in \hat K_0 \subseteq L_v$. So $K' \subseteq L_v$. The field $L_v$ is henselian by (CH), so it contains $h(K') = N_2$, and so $F \subseteq L_v$. This is (C) at $v$, against the hypothesis. So $\lambda_u < \infty$. This proves part 1. The same split appears in the proof of Lemma 9.73.5, part 2, where the full $p$-degree gives the contradiction. Here the failure of (C) gives it.

Step 3: the type of $v$. By Lemma 9.24.15, $v$ is good over $K_0(u)$. Suppose that $v$ is dense over $K_0(u)$, that is, $\operatorname{dist}(v, K_0(u)) = \infty$. Then $v \in L_u$, so $K' \subseteq L_u$. By (CH), $N_2 = h(K') \subseteq L_u$, so $F \subseteq L_u$. This is (C) at $u$, against the hypothesis. So $\lambda_v < \infty$. Since $v$ is good and not dense over $K_0(u)$, it has the transcendental type over $K_0(u)$. This proves part 2.

Step 4: the data. The values of $x$ are a basis of $\Gamma$. By Step 1 and the hypothesis, $u$ is transcendental over $K_0$ and $v$ is transcendental over $K_0(u)$. The field $K_0(u)$ is immediate over $K_0$, and $K' \subseteq N_2$ is immediate over $K_0$, so over $K_0(u)$. By part 2, $\lambda_v < \infty$. So $(x, u, v)$ are data of T5-R for $K'$ (Definitions 9.1.1 and 9.1.4). By parts 1 and 2 they lie in cell 2 with $\lambda_1 = \lambda_u < \infty$. By hypothesis $h(K') = N_2$. Next, $K' \subseteq N_2 \subseteq \hat F$, so $\hat K' \subseteq \hat F$. By (HC), $F \subseteq N_2 = h(K') \subseteq \hat K'$, so $\hat F \subseteq \hat K'$. Hence $\hat K' = \hat F$. This proves part 3.

Step 5: the $p$-degree. By part 3, Proposition 9.94.4, part 4, applies to $(x, u, v)$. It gives $[\hat K' : \hat K'^p] = p^{m+2}$. Its proof uses Proposition 9.8.6 for $\operatorname{dist}(u, K_0^{ac}) = \lambda_u$. Since $\hat K' = \hat F$, part 4 follows. $\square$

**Remark 9.94.8 (the hypotheses of Theorem 9.94.7).** The proof uses the following.

- $k$ is algebraically closed. It enters through Proposition 9.8.6 and through Theorem 9.11.3 in Lemma 9.11.11. In Remark 9.94.6 only the perfectness of $k$ is used.
- $\nu$ has rank one, with real values. It gives (CH) and (HC), which Steps 2 to 4 use. It also enters through Lemma 9.6.1, Lemma 9.4.2 and Lemma 9.11.2. Rank one is essential for the proof.
- $m \ge 1$. This holds for all data of Target T5 (Lemma 9.1.3). For $m = 1$ the theorem is vacuous, because (C) always holds (Exercise 4). The bound $m \ge 2$ is not a hypothesis. It follows from $\lambda_u < \infty$.
- The values of $x$ are a basis of $\Gamma$, and $F/K_0$ is immediate. These give the data of T5-R for $K'$, and they enter Lemma 9.8.19 and Lemma 9.11.2, part 1.

The proof does not use $\lambda_2 < \infty$ for the given data. In fact, if $\lambda_2 = \infty$, then $F \subseteq L_{t_1}$ and (C) holds at $t_1$, so the failure of (C) forces $\lambda_2 < \infty$. It does not use the Krasner condition (K), FIN, [KT18], Theorem 9.4.10 or Theorem 9.8.4. Theorem 9.8.4 enters the consequences below only through Theorem 9.93.2, parts 2 and 3.

Status: a remark of this project, from the referee report on Theorem 9.94.7.

This statement is not in Lean.

### Part D. Consequences for T5

The first consequence is the one that the section is for. It combines Theorem 9.94.7 with Section 9.93.

**Corollary 9.94.9 ((TERM) fails on (O) at $\tau = 1$).**

1. Let $F$ lie in (O) with $\tau(F) = 1$. Then $N_2$ has no henselian good pair, and (TERM) fails at $F$.
2. (TERM)$_{(\mathrm O),\tau=1}$ (Definition 9.74.1, part 2) holds if and only if (O) has no field with $\tau(F) = 1$.
3. (TERM) fails at each field of (O). So (TERM) holds at each field of (O) if and only if (O) is empty.
4. (TERM)$'$ (Definition 9.79.8, part 2) holds if and only if (TERM)$_{\tau=2}$ holds and (O) is empty. In particular (TERM)$'$ implies T5-R, and Proposition 9.79.9, part 3, holds without (EX-O).

Status: a result of this project, checked by the referee report on it. Parts 1 and 2 are its Corollary D. Parts 1 to 4 rest on Theorem 9.93.2, part 3, and so on Theorem 9.8.4, which is known after [Te]. Parts 3 and 4 add Corollary 9.60.7, part 3, and were written for this section.

This statement is not in Lean. The Lean form is planned, in the module `T5GoodPairPDegree.lean`, as `classOTauOneEmpty_of_algebraicTypeTerminationClassOTauOne` and `algebraicTypeTerminationClassOTauOne_iff_classOTauOneEmpty`, with Theorem 9.8.4 (`TwoAgainstOne`) and Theorem 9.93.2 (`FullPDegreeTauOneEmpty`) as hypotheses. The direction from the emptiness needs no hypothesis. Status note: parts 1 and 2 are now in Lean. Part 1 at one field is `Singularity.T5GoodPairPDegree.not_exists_isHenselianGoodPair_of_isClassO`. Part 2 is `Singularity.T5TwoAgainstOne.classOTauOneEmpty_of_algebraicTypeTerminationClassOTauOne` and `algebraicTypeTerminationClassOTauOne_iff_classOTauOneEmpty`, with no hypothesis, because Lean proves Theorem 9.8.4 (`twoAgainstOne_holds`) and Theorem 9.93.2 (`fullPDegreeTauOneEmpty_holds`).

*Proof.* (1) The field $F$ lies in (O), so (C) fails for $F$ (Definition 9.10.15). Since $\tau(F) = 1$, Theorem 9.93.2, part 3, gives $[\hat F : \hat F^p] \le p^{m+1}$. By Theorem 9.94.7, $N_2$ has no henselian good pair. The hypothesis of (TERM) holds at $F$: $\lambda_1 < \infty$ by Theorem 9.10.16, part 3, and $F$ lies in cell 4, so $t_2$ has the algebraic type over $E$, and so over $N_1$ (Proposition 9.24.18, part 1). So (TERM) at $F$ asks for a henselian good pair, and it fails.

(2) If (O) has no field with $\tau(F) = 1$, then (TERM)$_{(\mathrm O),\tau=1}$ holds with no instance. Conversely, let (TERM)$_{(\mathrm O),\tau=1}$ hold. By part 1 no field of (O) with $\tau(F) = 1$ exists.

(3) By Theorem 9.10.16, part 3, each field of (O) has $\tau(F) \in \{1, 2\}$. If $\tau(F) = 1$, part 1 applies. If $\tau(F) = 2$, then $F$ lies in (O2) (Theorem 9.11.17), and (TERM) fails at $F$ by Corollary 9.60.7, part 3.

(4) By definition, (TERM)$'$ is (TERM)$_{\tau=2}$ together with (TERM)$_{(\mathrm O),\tau=1}$. Let (TERM)$'$ hold. By part 2, (O) has no field with $\tau = 1$. By Corollary 9.60.7, part 3, (TERM)$_{\tau=2}$ makes (O2) empty. These two classes cover (O), so (O) is empty. Conversely, if (O) is empty, then (TERM)$_{(\mathrm O),\tau=1}$ holds with no instance. If (O) is empty, T5-R holds by Theorem 9.46.5, parts 1 and 3. $\square$

So (TERM) on (O) at $\tau = 1$ is not a weaker step toward T5-R. It is the $\tau = 1$ part of the goal itself.

The second consequence removes two hypotheses from Theorem 9.79.2. It does not need Theorem 9.8.4.

**Corollary 9.94.10 (Theorem 9.79.2 with fewer hypotheses).**

1. Let the data be data of T5-R with $F \subseteq \operatorname{cl}(t_2)$, and let (C) fail for $F$. Then $F^h$ has no henselian good pair. The same holds with $F \subseteq \operatorname{cl}(t_1)$. So Theorem 9.79.2 holds with the hypotheses (i) and (iii) only.
2. Let the data be data of Target T5, let (C) fail for $F$, and let $[\hat F : \hat F^p] < p^{m+2}$. Then $F^h$ has no henselian good pair.

Status: a result of this project, checked by the referee report on it. Part 2 is Theorem 9.94.7 and uses no input on $\tau$. Part 1 uses Theorem 9.93.2, part 1, and so Theorem 7.2.12. It uses neither Theorem 9.8.4 nor Theorem 9.4.10, part A4.

This statement is not in Lean. The Lean form of part 2 is planned, in the module `T5GoodPairPDegree.lean`, as `not_exists_isHenselianGoodPair_of_isDiscontinuous`, stated for the presentation $(u, v)$ itself. It needs neither `TwoAgainstOne` nor `HenselizationRelAlgClosed`. Status note: part 2 is now in Lean as `Singularity.T5GoodPairPDegree.not_isHenselianGoodPair_of_isDiscontinuous`.

*Proof.* (2) This is the contrapositive of Theorem 9.94.7, part 4.

(1) By Theorem 9.93.2, part 1, $F \subseteq \operatorname{cl}(t_2)$ gives $[\hat F : \hat F^p] \le p^{m+1}$. Part 2 applies. The case $F \subseteq \operatorname{cl}(t_1)$ is the same. $\square$

The proof of Theorem 9.79.2 needs (iv) in its Case 1, through Theorem 9.4.10, part A4, and (ii) to exclude a dense second coordinate. Theorem 9.94.7 handles both cases at once. The dense case gives (C), and the case of transcendental type gives the full $p$-degree.

**Corollary 9.94.11 (side results).**

1. No field of (O) satisfies the hypotheses of Theorem 9.10.16, part 6. So that part is vacuous.
2. Assume the hypotheses of Corollary 9.8.10: the data of Target T5, Setting S in the main case, a root $\eta \in F^h$ of $g = P(X) - t_1$, and $z = t_2 - \eta$ dense or of transcendental type over $K_0(\eta)$. Assume that $\lambda_1 < \infty$ and $\operatorname{dist}(z, K_0(\eta)) < \infty$. Then $[\hat F : \hat F^p] = p^{m+2}$, $\tau(F) = 2$ and M($F$) holds. So the remaining case of Corollary 9.8.10, part 4, can occur only with $z$ dense over $K_0(\eta)$ or with $\lambda_1 = \infty$.
3. No datum of T5-R in cell 2 with $\lambda_1 < \infty$ has $\tau(F) = 1$. So (SEP)$_{\tau=1}$ holds, the class of data in Proposition 9.76.2, part 1, is empty, the conclusion of Corollary 9.76.6, part 3, holds with no hypothesis, and (SEP) holds if and only if (SEP)$_{\tau=2}$ holds.
4. No pair $(F, x)$ of $(\mathrm O)_G$ (Section 9.74) has a henselian good pair of $F^h$.

Status: a result of this project, checked by the referee report on it, with one correction. The report states part 4 without Section 9.93. But Lemma 9.74.3, part 3, allows cell 2 for a presentation, so the proof of part 4 below uses Theorem 9.93.2. Parts 1 to 4 rest on Theorem 9.93.2.

This statement is not in Lean.

*Proof.* (1) Let $F$ lie in (O), with $\eta$ and $z$ as in Theorem 9.10.16, part 6. By Proposition 9.5.8, part 1, $F^h = h(K_0(\eta, z))$. The element $\eta$ is algebraic over $E$, since $P(\eta) = t_1$ and $P \in K_0[X]$. The element $t_2$ is transcendental over $E$, so $z = t_2 - \eta$ is transcendental over $K_0(\eta)$. By hypothesis $z$ is good over $K_0(\eta)$. So $(\eta, z)$ is a henselian good pair for $N_2$ (Definition 9.24.17, part 1, and Lemma 9.24.15). The field $F$ lies in (O), so (C) fails, and Theorem 9.94.7 gives $[\hat F : \hat F^p] = p^{m+2}$. By Theorem 9.93.2, part 2, $\tau(F) = 2$. But part 6 of Theorem 9.10.16 concludes $\tau(F) = 1$. So no field of (O) meets its hypotheses.

(2) The element $\eta$ is transcendental over $K_0$, since $P(\eta) = t_1$. Suppose that $\operatorname{dist}(\eta, K_0) = \infty$. Then $\eta \in \hat K_0$, so $t_1 = P(\eta) \in \hat K_0$, and $\lambda_1 = \infty$. This is false. So $\operatorname{dist}(\eta, K_0) < \infty$. As in part 1, $z$ is transcendental over $K_0(\eta)$. It is not dense, so it has the transcendental type over $K_0(\eta)$. Put $K' = K_0(\eta, z)$. Then $K' \subseteq F^h$, so $K'$ is immediate over $K_0$, and $(x, \eta, z)$ are data of T5-R for $K'$ in cell 2 with $\lambda_1 < \infty$. By Proposition 9.5.8, part 1, $h(K') = F^h$, so $\hat K' = \hat F$ by (HC). Proposition 9.94.4, part 4, gives $[\hat F : \hat F^p] = p^{m+2}$. By Theorem 9.93.2, part 2, $\tau(F) = 2$, and Corollary 9.8.10, part 1, gives M($F$). In the remaining case of Corollary 9.8.10, part 4, we have $\tau(F) = 1$. So there $z$ is dense over $K_0(\eta)$, or $\lambda_1 = \infty$.

(3) The first claim is Proposition 9.94.4, part 5. Let the data have $\tau(F) = 1$. The hypothesis of (SEP) is: $\lambda_1 < \infty$ and $t_2$ has the transcendental type over $N_1$. By Lemma 9.24.15 this is cell 2 with $\lambda_1 < \infty$. So it fails, and (SEP) holds for $F$ with no instance. This gives (SEP)$_{\tau=1}$, and the claims on Proposition 9.76.2, part 1, and on Corollary 9.76.6, part 3. By Proposition 9.76.2, part 2, the data with $\tau = 2$ have $\lambda_1 < \infty$. So (SEP) at all data of T5-R is (SEP)$_{\tau=2}$ together with (SEP)$_{\tau=1}$, and the latter holds.

(4) Let $(F, x) \in (\mathrm O)_G$, and let $(u, v)$ be a henselian good pair of $F^h$. It is a henselian presentation. Put $K' = K_0(u, v)$. By Lemma 9.74.3, parts 1 and 2, $(x, u, v)$ are data of T5-R for $K'$, $h(K') = F^h$, $\tau(K') = 1$, and (C) fails for $K'$. The pair $(u, v)$ is a henselian good pair for $h(K')$, the field $N_2$ of these data (Lemma 9.24.15). Theorem 9.94.7 for $K'$ gives $[\hat K' : \hat K'^p] = p^{m+2}$. By Theorem 9.93.2, part 2, $\tau(K') = 2$. This is false. $\square$

In part 4 the referee report argues that Lemma 9.74.3, part 3, keeps the presentations of $(\mathrm O)_G$ out of cell 2. That part, with its repair R1, says that $K'$ lies in cell 2, 3 or 4. So it does not exclude cell 2, and the proof needs Section 9.93. In cell 2, Proposition 9.94.4 gives the full $p$-degree, and Theorem 9.93.2 then gives the contradiction.

**Remark 9.94.12 (statements that now ask for an emptiness).** The following statements stay true. Their hypotheses now hold only when a class is empty, or they never hold.

1. Corollary 9.66.14, part 2, first sentence: (EX-O) and (TERM) at each field of (O) with $\tau = 1$ imply that (O) has no field with $\tau = 1$. By Corollary 9.94.9, part 2, the second hypothesis alone is equivalent to the conclusion. So (EX-O) is superfluous there.
2. Corollary 9.66.15: its hypothesis that (TERM) holds at each field of (O1) holds only if (O1) is empty, by Corollary 9.94.9, part 1. Then its first conclusion, M on the fields of (O) with $\tau = 1$, has no instance. Its second claim, on a presentation with M, does not ask for (TERM), and it is not affected.
3. Theorem 9.73.11, part 4: (TERM) at a field of (O1-bi, cont) never holds. Parts 5 and 6: the hypothesis "(TERM) at each field of (O) with $\tau = 1$" is the statement that (O) has no field with $\tau = 1$. Under it the conclusions of parts 5 and 6 hold with no instance. Corollary 9.93.9, part 3, shows in addition that (O1-bi, cont) is empty.
4. Remark 9.73.12, item 1: no field of (O1-bi, cont) has (TERM). So (N2-cont, T) has no instance.
5. Corollary 9.66.9, part 2, Proposition 9.66.13, Corollary 9.73.6 and Proposition 9.74.4: they assume a henselian good pair for a field of (O) with $\tau = 1$, or for a pair of $(\mathrm O)_G$. By Corollary 9.94.9, part 1, and Corollary 9.94.11, part 4, there is none. For Corollary 9.66.9 this holds on $(\mathrm O)_G$. On the other pairs of Setting G with $\tau_x(F) = 1$, condition (C) can hold, and part 2 can have instances.
6. Corollary 9.76.6, part 4: its conclusion (TERM)$_{(\mathrm O),\tau=1}$ is the statement that (O) has no field with $\tau = 1$. So its hypothesis, a positive answer to Question 9.59.26 with (S1)$_F$ on these fields, makes this part of (O) empty.
7. Proposition 9.79.9, part 3: (TERM)$'$ alone implies that (O) is empty (Corollary 9.94.9, part 4).

Status: a remark of this project, from the referee report on Theorem 9.94.7, its list of consequences. Items 5 and 7 were completed for this section.

This statement is not in Lean.

### What stays open

1. Whether (O) has a field with $\tau = 1$. By Corollary 9.94.9 this is the same as (TERM)$_{(\mathrm O),\tau=1}$. It is part of the emptiness of (O), and so of T5-R (Theorem 9.46.5).
2. Whether (O2) is empty, and (TERM)$_{\tau=2}$. This section does not touch them.
3. M on (O), (N1), (N2) and T5-R itself. Status note: Section 9.105 proves (N1) (Corollary 9.105.51, part 4).
4. The remaining case of Corollary 9.8.10, part 4, with $z$ dense over $K_0(\eta)$ or with $\lambda_1 = \infty$.
5. Whether a field of the data of T5-R with $\tau = 1$, (C) failing and a henselian good pair can exist outside the data of Target T5, for example in higher rank. The proof of Theorem 9.94.7 needs rank one.
6. The Lean form of this section, in the module `T5GoodPairPDegree.lean`, and the Lean proof of `FullPDegreeTauOneEmpty`, which Corollaries 9.94.9 and 9.94.11 need. Status note: Lean now proves `FullPDegreeTauOneEmpty` (`fullPDegreeTauOneEmpty_holds`), and Theorem 9.94.7 and Corollaries 9.94.9, parts 1 and 2, and 9.94.10, part 2, are in Lean (see the Status below).

### Exercises

1. In Lemma 9.94.1, let $D = 0$. Show that $\tilde D = 0$, and that the lemma gives the constant $C + \lambda - \nu(v)$ for every $C$. Conclude that the bound of the lemma is not sharp in general. *Hint:* the zero derivation is bounded with every constant.
2. In Lemma 9.94.1, show that $\nu(P(c)) = \nu(P(v))$ for each $c \in B$ with $\nu(v - c) > \max_\beta\nu(v - \beta)$, where $\beta$ runs over the roots of $P$. *Hint:* $\nu(c - \beta) = \min(\nu(c - v), \nu(v - \beta))$ when the two values differ.
3. Let $F$ lie in cell 3, and let (C) fail for $F$. Show that $[\hat F : \hat F^p] = p^{m+2}$ and $\tau(F) = 2$. Conclude that a field of cell 3 with $\tau(F) = 1$ satisfies (C). *Hint:* Proposition 9.24.18, part 2, gives a good pair $(u, v)$ in $F$ with $F = k(x, u, v)$. It is a henselian good pair. Apply Theorem 9.94.7 and Theorem 9.93.2.
4. Let $m = 1$. Show that (C) holds for every field of the data of Target T5, so that Theorem 9.94.7 is vacuous. *Hint:* by Theorem 9.2.4, $F$ lies in the closure of $k(x_1)$. So $F \subseteq L_V$ for every $V \in \hat F$.
5. In Proposition 9.94.4, show directly that $\operatorname{dist}(u, K_0(u^p, v)) \le \lambda_u + \lambda_v - \nu(v)$, with no use of the completion. *Hint:* $\partial_u$ kills $K_0(u^p, v)$, and $\partial_u(u - y) = 1$.
6. Prove the fact (HC) of the Setting in detail. *Hint:* a relatively separably algebraically closed subfield of a henselian field is henselian, and the henselization is the least henselian field between $A$ and $A^{sep}$.
7. In Example 9.94.3, show that $v$ is good over $B$, so that $(u, v)$ is a good pair in the sense of the Setting of Section 9.24 when $K_0(u, v)$ is immediate over $K_0(u)$. Explain why Theorem 9.94.7 does not apply to the field $K_0(u, v)$. *Hint:* $v$ is dense over $B$, and Step 3 of the proof shows that (C) holds at $u$.

### What this section does not prove

1. It does not prove that (O) has no field with $\tau = 1$. It shows that (TERM) on these fields is this statement.
2. It does not decide (TERM)$_{\tau=2}$ or the emptiness of (O2).
3. It does not prove M on any new field of (O). The fields where it gives M, in Corollary 9.94.11, part 2, have $\tau = 2$ and are covered by Corollary 9.8.10, part 1.
4. It does not treat valuations of higher rank.
5. It does not formalize any statement in Lean. Status note: later Lean work formalizes some of its statements (see the Status below).

### The next step

The section closes the route through (TERM) for the fields of (O) with $\tau = 1$: on (O), (TERM) holds only where there is no field. So a proof that this part of (O) is empty needs other tools, such as the descents of Sections 9.62 and 9.66 or FIN, and not a henselian good pair. For $\tau = 2$ the open statement is still (TERM)$_{\tau=2}$, with Corollary 9.60.7. In Lean, the next step is the module `T5GoodPairPDegree.lean`: first Lemma 9.94.1, Proposition 9.94.4, Theorem 9.94.7 and Corollary 9.94.10, part 2, which need no open input, and then Corollary 9.94.9 with `FullPDegreeTauOneEmpty` as a hypothesis. Status note: Theorem 9.94.7, Corollary 9.94.9, parts 1 and 2, and Corollary 9.94.10, part 2, are now in Lean, and `FullPDegreeTauOneEmpty` is proved (see the Status below). Lemma 9.94.1 and Proposition 9.94.4 are not stated in Lean under their own names.

### Status

- Lemma 9.94.1, Proposition 9.94.4, Theorem 9.94.7, Corollaries 9.94.9, 9.94.10 and 9.94.11 and Remark 9.94.6 are results of this project, checked by the referee report on them. We apply its three repairs to Theorem 9.94.7: the split on $\operatorname{dist}(u, K_0) = \infty$, Proposition 9.8.6 in the type step, and the hypothesis $[\hat F : \hat F^p] < p^{m+2}$. Remarks 9.94.8 and 9.94.12 come from the same report.
- Changed from the report: the report cites Lemma 9.73.5, part 2, for the distance step of Theorem 9.94.7. That lemma assumes $\tau(F) = 1$ and the full $p$-degree, so we give the argument directly. The report states Corollary 9.94.11, part 4, without Section 9.93. Lemma 9.74.3, part 3, does not exclude cell 2, so our proof uses Theorem 9.93.2.
- Added for this section: Examples 9.94.2, 9.94.3 and 9.94.5, parts 3 and 4 of Corollary 9.94.9, and items 5 and 7 of Remark 9.94.12. They have not had an outside reading.
- Relativity: Lemma 9.94.1, Proposition 9.94.4, parts 1 to 4, Theorem 9.94.7 and Corollary 9.94.10, part 2, use no input on $\tau$. Proposition 9.94.4, part 5, Corollary 9.94.9 and Corollary 9.94.11 rest on Theorem 9.93.2, and so on Theorem 7.2.12 and Theorem 9.8.4. Corollary 9.94.10, part 1, rests on Theorem 9.93.2, part 1, and does not use Theorem 9.8.4. Proposition 9.8.6 enters through Remark 3.58.10.
- Lean: the Lean form is planned, in the module `T5GoodPairPDegree.lean`, in progress. No statement of this section is in Lean yet.
- Lean, status note: Theorem 9.94.7 is `Singularity.T5GoodPairPDegree.not_isDiscontinuous_fieldIn_of_isHenselianGoodPair`. Corollary 9.94.10, part 2, is `not_isHenselianGoodPair_of_isDiscontinuous` in the same module. Corollary 9.94.9, part 1, at one field, is `not_exists_isHenselianGoodPair_of_isClassO` there. Corollary 9.94.9, part 2, is `Singularity.T5TwoAgainstOne.algebraicTypeTerminationClassOTauOne_iff_classOTauOneEmpty`, with no hypothesis.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. A finite distance is the same as a bounded derivation, in both directions. Lemma 9.4.2 turns a distance to an algebraic closure into a bound for $d/du$. A bounded derivation $D$ with $Du = 1$ keeps $u$ at a finite distance from the field that $D$ kills. The transcendental type is what lets the first derivation pass the second coordinate, because every algebraic element stays strictly below the distance. With two bounded derivations, the full $p$-degree follows, and Section 9.93 turns it into $\tau = 2$.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a complete field of rank one is henselian, a relatively separably algebraically closed subfield of a henselian field is henselian, and the henselization is the least henselian extension, in (CH) and (HC) and in Theorem 9.94.7.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the language of topological closures, through Lemma 9.8.2, throughout, and Theorem 9.8.4, through Theorem 9.93.2, in Corollaries 9.94.9 and 9.94.11.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: through Lemma 9.9.1 and Example 9.82.9, in Example 9.94.5, part 2.

Cross-references: Section 9.4 (Lemma 9.4.2), Section 9.6 (Lemma 9.6.1), Section 9.8 (Proposition 9.8.6, Corollary 9.8.10), Section 9.10 (Definition 9.10.15, Theorem 9.10.16), Section 9.11 (Lemmas 9.11.2 and 9.11.11), Section 9.24 (Lemma 9.24.15, Definition 9.24.17, Proposition 9.24.18), Section 9.60 (Corollary 9.60.7), Section 9.66 (Corollaries 9.66.9, 9.66.14 and 9.66.15, Proposition 9.66.13), Section 9.73 (Lemma 9.73.5, Corollary 9.73.6, Theorem 9.73.11, Remark 9.73.12), Section 9.74 (Definition 9.74.1, Lemma 9.74.3, Proposition 9.74.4), Section 9.76 (Proposition 9.76.2, Example 9.76.5, Corollary 9.76.6), Section 9.79 (Theorem 9.79.2, Definition 9.79.8, Proposition 9.79.9), Section 9.93 (Theorem 9.93.2, Corollary 9.93.9).
