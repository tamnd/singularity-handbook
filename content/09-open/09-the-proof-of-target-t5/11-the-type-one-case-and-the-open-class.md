---
title: "The Type I case and the open class of cell 4"
nodes: []
sources: [Kap42, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Type I case and the open class of cell 4

Section 9.10 reduces cell 4 to the class (O) of Definition 9.10.15 (Theorem 9.10.16). This section describes the class (O) more closely. We do not prove M on (O), and we do not decide whether (O) is empty. First we test condition (C) on the two generators alone: (C) holds if and only if $t_2$ is algebraic over $L_{t_1}$ or $t_1$ is algebraic over $L_{t_2}$ (Theorem 9.11.3). Then we show that the failure of (C) is the Type I case of Dutta [Du] at both generators (Corollary 9.11.6). We show that the distance condition of Theorem 9.4.6 holds for free off $\operatorname{cl}(B)$ (Lemma 9.11.8), and that cell 4 and (O) are symmetric in $t_1$ and $t_2$ (Theorem 9.11.10). Derivations give a test of the $p$-degree and a bound on approximations (Lemmas 9.11.11 and 9.11.12). In the case $\tau(F) = 1$ a Krasner argument and a result of Dutta link (O) to Question 9.7.4 (Proposition 9.11.14). At the end we state what stays open as three classes (Theorem 9.11.17) and four questions. No statement of this section is in Lean.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and assume $\lambda_2 < \infty$, the hypothesis of T5-R. Then $m \ge 2$. We keep the notation of Sections 9.8 and 9.10: the big field $\mathbb{M}$, the closures $\operatorname{cl}(S)$, the closures $L_u$ of $K_0(u)$ in $\mathbb{M}$, the invariant $\tau(F)$, condition (C), the data of Theorem 9.4.6 and the class (O). Henselizations are taken in $\hat F$, as in Definition 9.1.1. The field $\hat F$ is complete of rank one, hence henselian. So the algebraic closure of $\hat F$ embeds into $\mathbb{M}$ over $\hat F$ with the same valuation, and we take the algebraic closures $B^{ac}$ of Section 9.7 inside $\mathbb{M}$. We write $\bar K_0$ for the closure of $K_0$ in $\mathbb{M}$.

For a subfield $L \subseteq \mathbb{M}$ and an element $a \in \mathbb{M}$ that is separable algebraic over $L$ we put
$$\kappa_L(a) = \max\{\nu(a - \sigma a)\},$$
where the maximum runs over the $L$-conjugates $\sigma a \ne a$ of $a$ in $\mathbb{M}$. We put $\kappa_L(a) = -\infty$ if $a \in L$. This is the number of Krasner's lemma (Theorem 4.2.9).

Recall cell 4: Setting S in the main case, with no good pair $(u, v)$ in $F$ with $F = k(x, u, v)$ (Section 9.1 and the Setting of Section 9.7). In cell 4 we have $\lambda_1 < \infty$, $t_1, t_2 \notin \operatorname{cl}(\emptyset)$ and $\tau(F) \in \{1, 2\}$ (Proposition 9.8.25). By Theorem 9.10.16, part 1, T5-R holds in cell 4 if and only if M($F$) holds for each $F$ in (O). We use these results of Section 9.10 by number: the derivation $\partial$ of $L_V$ (Lemma 9.10.1), the étale exchange (Theorem 9.10.3), M($F$) when $F$ is algebraic over one $L_u$ (Theorem 9.10.9), the equivalent forms of (C) (Corollary 9.10.10), the case $\tau = 1$ (Proposition 9.10.11), the roots of $g$ (Lemma 9.10.12), the descent from the field of condition H2 (Theorem 9.10.13) and the reduction of cell 4 (Theorem 9.10.16).

For a field $F$ of the data of T5-R, a *root of condition H2 on side 1* is a root $\eta \in F^h$ of a polynomial $g = P(X) - t_1$ of Setting S such that $z = t_2 - \eta$ is dense or of transcendental type over $K_0(\eta)$. These are the hypotheses of Proposition 9.5.8 and of Theorem 9.10.13. A root of condition H2 on side 2 is the same object for the data with $t_1$ and $t_2$ exchanged (Theorem 9.11.10).

Let $\partial_1$ be the derivation of $F = k(x, t_2)(t_1)$ over $k(x, t_2)$ with $\partial_1t_1 = 1$, and let $\partial_2$ be the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$. They exist and are unique, because $t_1$ is transcendental over $k(x, t_2)$ and $t_2$ is transcendental over $k(x, t_1)$. They are derivations of $F$, and the derivation $\partial$ of Lemma 9.10.1 is a derivation of $L_V$. We do not mix them.

### Two standard facts

**Lemma 9.11.1 (Krasner absorption).** Let $N \subseteq \mathbb{M}$ be a complete subfield, let $L \subseteq N$ be a subfield, and let $t \in N$. Let $a \in \mathbb{M}$ be separable algebraic over $L$ with $\nu(t - a) > \kappa_L(a)$. Then $a \in N$.

Status: known. It is Krasner's lemma over the henselian field $N$. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* The field $N$ is complete of rank one, so it is henselian, and $\nu$ has a unique extension to the algebraic closure of $N$ in $\mathbb{M}$. So $\nu(\sigma y) = \nu(y)$ for each $N$-automorphism $\sigma$ of this closure. The minimal polynomial of $a$ over $N$ divides its minimal polynomial over $L$, so each $N$-conjugate $\sigma a$ of $a$ is an $L$-conjugate. Since $\sigma$ fixes $t$, we get $\nu(t - \sigma a) = \nu(\sigma(t - a)) = \nu(t - a)$. If $\sigma a \ne a$, then
$$\nu(a - \sigma a) \ge \min(\nu(a - t), \nu(t - \sigma a)) = \nu(t - a) > \kappa_L(a) \ge \nu(a - \sigma a),$$
which is false. So $a$ has no $N$-conjugate other than $a$. It is separable over $N$, so $a \in N$. $\square$

**Lemma 9.11.2 (continuous derivations).** Let $F'$ be a subfield of $\mathbb{M}$ with $K_0 \subseteq F'$, and let $D$ be a derivation of $F'$.

1. $D$ is continuous if and only if there is a real number $C$ with $\nu(Dy) \ge \nu(y) - C$ for each $y \in F'$. We then say that $D$ is *bounded with the constant $C$*.
2. A bounded derivation $D$ extends uniquely to a continuous derivation of the closure of $F'$ in $\mathbb{M}$, and the extension is bounded with the same constant.
3. Let $M_0 \subseteq F'$ be a complete subfield with $[F' : M_0] < \infty$, and let $D(M_0) = 0$. Then $D$ is bounded.

Status: known. It is standard. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* (1) If $D$ is bounded, then $\nu(Da - Db) \ge \nu(a - b) - C$, so $D$ is continuous. Conversely, let $D$ be continuous. Then there is $M'$ such that $\nu(y) > M'$ gives $\nu(Dy) > 0$. For $c \in K_0$ we have $D(c^py) = c^pDy$, because $D(c^p) = pc^{p-1}Dc = 0$. The values of the elements $c^p$ form $p\Gamma$, and $p\Gamma$ is dense in $\mathbb{R}$, because $m \ge 2$ and the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. Let $y \ne 0$ and $\varepsilon > 0$. Choose $c \in K_0$ with $M' < \nu(c^py) \le M' + \varepsilon$. Then $\nu(c^p) + \nu(Dy) = \nu(D(c^py)) > 0$, so $\nu(Dy) > -\nu(c^p) \ge \nu(y) - M' - \varepsilon$. So $D$ is bounded with the constant $M' + \varepsilon$.

(2) A bounded additive map is uniformly continuous, so it extends uniquely to a continuous additive map on the closure. The Leibniz rule and the bound pass to limits, because multiplication is continuous.

(3) For $c \in M_0$ we have $D(cy) = cDy$. So $D$ is linear over $M_0$. On a finite dimensional vector space over a complete field of rank one all norms are equivalent, and each linear map is continuous [Kuh-book]. Part 1 gives the bound. $\square$

### The criterion for (C)

Corollary 9.10.10 says that (C) holds if and only if $F$ is algebraic over some $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. This is a condition on all of $\hat F$. The next theorem tests only $u = t_1$ and $u = t_2$.

**Theorem 9.11.3 (the criterion for (C)).** Assume the data of T5-R.

1. $\hat F = \hat F^p(x, t_1, t_2)$.
2. Let $\lambda_1 < \infty$. The following are equivalent: (a) condition (C) holds; (b) $t_2$ is algebraic over $L_{t_1}$, or $t_1$ is algebraic over $L_{t_2}$; (c) $\hat F$ is a finite separable extension of $L_{t_1}$ or of $L_{t_2}$.
3. Let (C) hold. Then $[\hat F : \hat F^p] = p^{m+1}$. For $i \in \{1, 2\}$, $\hat F$ is finite and separable over $L_{t_i}$ if and only if $t_i \notin \hat F^p(x)$. At least one $i$ has this property.

Status: a result of this project, with the cited input of Proposition 9.8.6, Lemmas 9.8.18 and 9.8.19, Lemma 9.10.1, Theorem 9.10.3, Theorem 9.10.9 and Corollary 9.10.10. Through Theorem 9.10.9 it rests on Theorem 4.1.2 and Theorem 3.57.5. The proof in this section has not had an outside reading.

This statement is not in Lean. For the field $F_{ex}$ of the Lean form of Setting 9.71.6, the parts of part 3 that the Lean proof of Theorem 9.71.9, part 4, uses are the named statement `Singularity.T5ExchangeFailureHahn.CriterionPartThree` (tamnd/singularity-lean#1192). It is not proved. It says: if $F \subseteq L_V$ for an element $V \in \hat F$, then $t_1 \notin \hat F^p(x)$ or $t_2 \notin \hat F^p(x)$, and for each such $t_i$ the field $\hat F$ is finite and separable over $L_{t_i}$. It is one of the four named statements on which the Lean proof that $F_{ex}$ exists rests (see the Lean line of Theorem 9.71.8).

*Proof.* (1) The map $y \mapsto y^p$ is a bijection of $\hat F$ onto $\hat F^p$ with $\nu(y^p) = p\nu(y)$. So $\hat F^p$ is complete. The $p$-th powers of $x_1, \dots, x_m, t_1, t_2$ lie in $\hat F^p$, so $\hat F^p(x, t_1, t_2)$ is finite over $\hat F^p$, and it is complete. It contains $k = k^p$, because $k$ is perfect, and it contains $x$, $t_1$ and $t_2$. So it contains $F$. It is closed and $F$ is dense in $\hat F$, so it is $\hat F$.

(3) By Corollary 9.10.10, part 1, there is $V \in \hat F$ with $\hat F = L_V$. If $V \in \operatorname{cl}(\emptyset)$, then $F \subseteq \operatorname{cl}(\emptyset)$ and $\tau(F) = 0$, against Proposition 9.8.6. So $V \notin \operatorname{cl}(\emptyset)$. Lemma 9.10.1, part 3, gives $[\hat F : \hat F^p] = p^{m+1}$. By Lemma 9.8.19, $[\hat F^p(x) : \hat F^p] = p^m$. If $t_1, t_2 \in \hat F^p(x)$, then part 1 gives $\hat F = \hat F^p(x)$, which is false. So some $t_i \notin \hat F^p(x) = L_V^p(x)$. For each such $i$, Theorem 9.10.3 with $\ell = t_i \in L_V$ gives that $L_V = \hat F$ is finite and separable over $L_{t_i}$. Conversely, let $\hat F$ be finite and separable over $L_{t_i}$. If $t_i \in \operatorname{cl}(\emptyset)$, then $\hat F$ is algebraic over $L_{t_i} \subseteq \operatorname{cl}(\emptyset)$, and $t_2 \in \operatorname{cl}(\emptyset)$, because $\operatorname{cl}(\emptyset)$ is algebraically closed. This is false by Proposition 9.8.6. So $t_i \in \hat F \setminus \operatorname{cl}(\emptyset)$, and by Lemma 9.10.1, part 3, $(x, t_i)$ is a $p$-basis of $L_{t_i}$. Lemma 9.8.18 gives that $(x, t_i)$ is $p$-independent in $\hat F$, so $t_i \notin \hat F^p(x)$.

(2) If (c) holds with $L_{t_i}$, then $t_{3-i} \in \hat F$ is algebraic over $L_{t_i}$. This gives (b). Let (b) hold, with $t_{3-i}$ algebraic over $L_{t_i}$. Then $F = K_0(t_i)(t_{3-i})$ is algebraic over $L_{t_i}$. Since $\lambda_1 < \infty$ and $\lambda_2 < \infty$, Proposition 9.8.6 gives $t_i \notin \operatorname{cl}(\emptyset)$. Theorem 9.10.9 with $u = t_i$ gives (C). Part 3 gives (c) from (a). $\square$

If $\lambda_1 = \infty$, then $t_1 \in \bar K_0 \subseteq L_{t_2}$, and (C) holds at $t_2$ (the proof of Theorem 9.10.16, part 2, case 1). Part 3 shows that, under (C), Theorem 9.10.3 alone gives the step from $\hat F = L_V$ to a generator. The direction (b) to (a) still needs Theorem 9.10.9. Theorem 9.65.3, part 2, extends the "if" half of part 3 to each $W \in \hat F \setminus \hat F^p(x)$, under (C) for any coordinates, without Theorem 4.1.2.

**Corollary 9.11.4 ($p$-generating pairs).** Assume the data of T5-R. Let $u, v \in \hat F$ with $\hat F = \hat F^p(x, u, v)$. For example, take $u, v \in F$ with $F = K_0(u, v)$. Then (C) holds if and only if $\hat F$ is finite over $L_u$ or over $L_v$.

Status: a result of this project, with the cited input of Proposition 9.8.6, Lemma 9.10.1, Theorem 9.10.3, Theorem 9.10.9 and Corollary 9.10.10. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The example: if $F = K_0(u, v)$, then $\hat F^p(x, u, v)$ is complete and contains $F$, as in part 1 of Theorem 9.11.3. Let $\hat F$ be finite over $L_u$. As in the proof of Theorem 9.11.3, part 3, $u \notin \operatorname{cl}(\emptyset)$. So $F$ is algebraic over $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$, and Theorem 9.10.9 gives (C). Conversely, let (C) hold. The proof of Theorem 9.11.3, part 3, with $(u, v)$ in place of $(t_1, t_2)$ and the hypothesis $\hat F = \hat F^p(x, u, v)$ in place of part 1, gives $u \notin \hat F^p(x)$ or $v \notin \hat F^p(x)$, and then Theorem 9.10.3 gives that $\hat F$ is finite over $L_u$ or over $L_v$. $\square$

**Example 9.11.5 (condition (C) in both directions).** Let $k = k_*$, take the data of Test 2 with $z = z_0$, and put $\zeta = z_0^2 + z_0$, as in Example 9.9.7. Here $p = 2$, $m = 2$, $\lambda_1 = -2$ and $\lambda_2 = -1$.

1. $t_1 = t_2^2 + t_2 + \zeta$, and $\zeta \in \bar K_0$ (Example 9.9.7, parts 1 to 3). So $t_1 \in L_{t_2}$, and $\hat F = L_{t_2}$.
2. $t_2$ is a root of $Y^2 + Y + (t_1 + \zeta)$, a polynomial over $L_{t_1}$ with the derivative $1$. So $t_2$ is separable algebraic over $L_{t_1}$ of degree at most $2$, and $\hat F = L_{t_1}(t_2)$ is finite and separable over $L_{t_1}$.
3. (C) holds, and $[\hat F : \hat F^2] = 2^3 = 8$. Both $t_1 \notin \hat F^2(x)$ and $t_2 \notin \hat F^2(x)$.
4. Neither $\partial_1$ nor $\partial_2$ is continuous.
5. $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, $\tau(F) = 1$, and $F$ is not in (O). By Example 9.9.7, part 4, the pair $(t_2, t_1)$ is good, and $F$ lies in cell 3.

Status: a direct computation, with the cited input of Example 9.9.7, Lemma 9.10.1 and Theorem 9.11.3. Exercise 2 of Section 9.8 contains part 1.

This statement is not in Lean.

*Proof.* (1) In characteristic $2$, $\vartheta = t_2 + z_0$, so $t_1 = \vartheta^2 + \vartheta = t_2^2 + t_2 + \zeta$ (Example 9.9.7, part 3). The element $z_0$ lies in $\bar K_0$, so $\zeta \in \bar K_0 \subseteq L_{t_2}$. Hence $t_1 \in L_{t_2}$, $F \subseteq L_{t_2}$, and $\hat F = L_{t_2}$.

(2) In characteristic $2$ the identity of part 1 reads $t_2^2 + t_2 + (t_1 + \zeta) = 0$, and $t_1 + \zeta \in L_{t_1}$. The derivative of $Y^2 + Y + (t_1 + \zeta)$ is $1$.

(3) (C) holds at $t_2$ by part 1. Theorem 9.11.3, part 3, gives $[\hat F : \hat F^2] = 2^{m+1} = 8$. Let $\partial$ be the derivation of $L_{t_2} = \hat F$ of Lemma 9.10.1 with $\partial t_2 = 1$. It kills $K_0$, and it is continuous, so it kills $\bar K_0 \ni \zeta$. So $\partial t_1 = 2t_2\partial t_2 + \partial t_2 + \partial\zeta = 1$. By Lemma 9.10.1, part 2, neither $t_1$ nor $t_2$ lies in $\ker\partial = \hat F^2(x)$.

(4) Let $\partial_1$ be continuous. By Lemma 9.11.2, part 2, it extends to a continuous derivation $D$ of $\hat F$. Then $D$ kills $K_0(t_2)$, so it kills $L_{t_2} \ni t_1$. This contradicts $Dt_1 = 1$. Let $\partial_2$ be continuous, with the extension $D$. Then $D$ kills $L_{t_1}$, which contains $t_1$ and $\zeta$. Applying $D$ to $t_2^2 + t_2 = t_1 + \zeta$ gives $2t_2Dt_2 + Dt_2 = 0$, that is $Dt_2 = 0$. This contradicts $Dt_2 = 1$.

(5) $F \subseteq L_{t_2} \subseteq \operatorname{cl}(t_2)$ by part 1. By part 2, $t_2$ is algebraic over $L_{t_1} \subseteq \operatorname{cl}(t_1)$, and $\operatorname{cl}(t_1)$ is algebraically closed, so $F \subseteq \operatorname{cl}(t_1)$. So $\tau(F) \le 1$, and $\tau(F) = 1$ by Proposition 9.8.6. Since (C) holds, $F$ is not in (O). $\square$

### The failure of (C) and the types of Dutta

We use the following facts from [Du]. Let $(K, v)$ be a valued field with the completion $\hat K$, let $X$ be transcendental over $K$, and let $v$ be extended to an algebraic closure of $\hat K(X)$.

- The extension $K(X)/K$ is *valuation algebraic* if it is neither value transcendental nor residue transcendental. An immediate extension is valuation algebraic.
- For a valuation algebraic extension, [Du] takes a pseudo Cauchy sequence $(a_\nu)$ of approximants of $X$ in the algebraic closure of $K$. The extension is of *Type I* if $(a_\nu)$ is of transcendental type over the algebraic closure of $\hat K$, and of *Type II* otherwise [Du, Theorem 4.2]. In rank one the values $\nu(X - a_\nu)$ are cofinal in $\nu(X - K^{ac})$, and their supremum is the breadth $\operatorname{dist}(X, K^{ac})$.
- In Type II, [Du, Section 4, Case A] shows that $(a_\nu)$ is a Cauchy sequence. In rank one this means that the breadth is $\infty$. Its limit $a$ lies in the algebraic closure of $\hat K$.
- [Du, Proposition 1.5]: if $X$ is transcendental over $\hat K$ and the extension is not of Type II, then $\hat K^h \cdot \operatorname{IC}(K(X)/K) = \operatorname{IC}(\hat K(X)/\hat K)$. Here $\operatorname{IC}(K(X)/K) = K^{ac} \cap K(X)^h$ is the implicit constant field. The proposition holds for each extension of $v$ to the algebraic closure of $\hat K(X)$.

For the data of T5-R we take $v = \nu$ on $\mathbb{M}$. Put $U = k(x, t_2)$ and $U' = k(x, t_1)$. The closure of $U$ in $\mathbb{M}$ is $L_{t_2}$, which is a completion of $U$. The extensions $U(t_1)/U$ and $U'(t_2)/U'$ lie in $F$, so they are immediate (Lemma 9.1.2, part 2), and they are valuation algebraic.

**Corollary 9.11.6 ((C) fails, and the types of Dutta).** Assume the data of T5-R.

1. Let $\lambda_1 < \infty$. Then (C) fails if and only if $t_1$ is transcendental over $L_{t_2}$ and $t_2$ is transcendental over $L_{t_1}$.
2. Let $\lambda_1 < \infty$, $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$. Then (C) fails if and only if $t_1$ is transcendental over $L_{t_2}$.
3. The extension $U(t_1)/U$ is of Type I if and only if $t_1$ is transcendental over $L_{t_2}$. The extension $U'(t_2)/U'$ is of Type I if and only if $t_2$ is transcendental over $L_{t_1}$.
4. Let $\lambda_1 < \infty$. Then (C) fails if and only if both $U(t_1)/U$ and $U'(t_2)/U'$ are of Type I.

Status: parts 1 and 2 are a result of this project, with the cited input of Theorem 9.11.3. Parts 3 and 4 are a result of this project relative to the definition of the two types and to Case A of [Du, Section 4], with the cited input of Lemma 9.8.2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is the negation of Theorem 9.11.3, part 2, (a) if and only if (b).

(2) The algebraic closure of $L_{t_1}$ in $\mathbb{M}$ lies in $\operatorname{cl}(t_1)$, and $t_2 \notin \operatorname{cl}(t_1)$, because $F \not\subseteq \operatorname{cl}(t_1)$. So $t_2$ is transcendental over $L_{t_1}$, and part 1 gives part 2.

(3) We treat $U(t_1)/U$. The other extension is the same with the indices exchanged. Put $L = L_{t_2}$, and let $(a_\nu)$ be the approximants of $t_1$ in $U^{ac}$. Let the extension be of Type II. By Case A, $(a_\nu)$ is a Cauchy sequence with a limit $a$ in the algebraic closure of $L$ in $\mathbb{M}$. Then $\nu(t_1 - a_\nu) \to \infty$ and $\nu(a_\nu - a) \to \infty$, so $\nu(t_1 - a) = \infty$, and $t_1 = a$ is algebraic over $L$. Conversely, let $t_1$ be algebraic over $L$. Then $t_1 \in L^{ac} \subseteq \operatorname{cl}(t_2)$, and Lemma 9.8.2, part 3, gives $\operatorname{dist}(t_1, U^{ac}) = \infty$. So $\nu(a_\nu - t_1) \to \infty$. For the polynomial $Y - t_1$ over the algebraic closure of $L$ the values $\nu(a_\nu - t_1)$ are not eventually constant. So $(a_\nu)$ is not of transcendental type there, and the extension is of Type II.

(4) This is part 1 together with part 3. $\square$

If $\tau(F) = 2$, then (C) fails (Proposition 9.8.8, part 2), and part 4 says that both extensions are of Type I. If the breadth $\operatorname{dist}(t_1, U^{ac})$ is finite, then $U(t_1)/U$ is of Type I: Case A excludes Type II, and $t_1$ is not algebraic over $L_{t_2}$, since that would give $t_1 \in \operatorname{cl}(t_2)$ and the breadth $\infty$. So part 3 needs no hypothesis on the breadth.

In the language of Section 9.10, Corollary 9.10.10, part 2, closes the inseparable Type II case of the gap, and Proposition 9.10.11 treats the case $\tau(F) = 1$. Part 4 shows that a field of (O) is of Type I at both $k(x, t_1)$ and $k(x, t_2)$.

**Example 9.11.7 (the two types of Dutta).**

1. (Type II.) Let $K = k(s)$ with the $s$-adic valuation, so $\hat K = k((s))$. Let $e \in k[[s]]$ be transcendental over $k(s)$. Such elements exist, because $k((s))$ has infinite transcendence degree over $k(s)$. The truncations $e_n \in k[s]$ of $e$ satisfy $\nu(e - e_n) \to \infty$. So $K(e)/K$ is immediate, the approximants form a Cauchy sequence with the limit $e \in \hat K$, and the extension is of Type II. Here $e$ lies in $\hat K$ itself. So in Dutta's language the rational function field $\hat K(X)$ with $X \mapsto e$ cannot be placed inside $\hat K$, and [Du, Section 4] shows that its valuation is the valuation $v_{e,(1, 0)}$ of rank $2$, in which $X - e$ has a value larger than each element of the value group of $K$.
2. (Type I.) Take the data of Test 1 (Example 9.9.3), with $K = K_0 = k(u_1, u_2)$ and $X = w$. By Example 9.9.3, part 2, $\operatorname{dist}(w, K_0) = 1$, and $w$ is a limit of the pCs $(c_N)$ of transcendental type over $K_0$. The extension $K_0(w)/K_0$ lies in the Hahn field $H$, which has the value group $\Gamma_0$ and the residue field $k$, so it is immediate. By Lemma 3.58.4, part 1, the approximation type of $w$ over $K_0$ is transcendental, and Lemma 9.6.1, part 1, in the completion $\mathbb{M}$ of an algebraic closure of $H$, gives $\nu(w - a) < 1$ for each $a \in K_0^{ac}$. So the breadth $\operatorname{dist}(w, K_0^{ac})$ is $1$, the approximants are not a Cauchy sequence, and the extension is of Type I. The element $w$ is transcendental over $\bar K_0$: the closure of $K_0^{ac}$ in $\mathbb{M}$ is algebraically closed and contains $\bar K_0$, and each of its elements has the distance $\infty$ to $K_0^{ac}$.

Status: part 1 is a known example; the description of $v_{e,(1, 0)}$ is cited from [Du]. Part 2 is a direct computation, with the cited input of Example 9.9.3, Lemma 3.58.4 and Lemma 9.6.1.

This statement is not in Lean.

### The data of Theorem 9.4.6 in the class (O)

**Lemma 9.11.8 (the distance condition off $\operatorname{cl}(B)$).** Assume the data of T5-R. Let $B$ be a field with $k \subseteq B \subseteq F$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. If $F \not\subseteq \operatorname{cl}(B)$, then $\operatorname{dist}(\eta, B^{ac}) < \infty$.

Status: a result of this project. The proof is elementary, with the cited input of Lemma 9.8.2. It extends the argument of Theorem 9.10.16, part 5, to every $B$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $\operatorname{dist}(\eta, B^{ac}) = \infty$. Since $B^{ac} \subseteq K_0(B)^{ac}$, also $\operatorname{dist}(\eta, K_0(B)^{ac}) = \infty$, and Lemma 9.8.2, part 3, gives $\eta \in \operatorname{cl}(B)$. So $B(\eta) \subseteq \operatorname{cl}(B)$. The field $h(B(\eta))$ is algebraic over $B(\eta)$, and $\operatorname{cl}(B)$ is algebraically closed (Lemma 9.8.2, part 1). So $F \subseteq h(B(\eta)) \subseteq \operatorname{cl}(B)$. $\square$

**Corollary 9.11.9 (the data of Theorem 9.4.6 in (O)).** Let $F$ lie in (O). Let $B$ be a field with $k \subseteq B \subseteq F$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$ and M($B(\eta)$).

1. $\operatorname{dist}(\eta, B^{ac}) = \infty$, and $F \subseteq \operatorname{cl}(B)$.
2. $\operatorname{trdeg}(K_0(B)/K_0) \ge 1$. If $\tau(F) = 2$, then $\operatorname{trdeg}(K_0(B)/K_0) = 2$.
3. If $\eta$ is transcendental over $B$, then $\operatorname{trdeg}_kB = m + 1$.

Status: a result of this project, with the cited input of Lemma 9.11.8, Lemma 9.8.2 and Proposition 9.8.6. The first claim of part 1 is condition 3 of Definition 9.10.15. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The distance is not finite, because $(B, \eta)$ is not a datum of Theorem 9.4.6. Lemma 9.11.8 gives $F \subseteq \operatorname{cl}(B)$.

(2) If $\operatorname{trdeg}(K_0(B)/K_0) = 0$, then $K_0(B)^{ac} = K_0^{ac}$ and $\operatorname{cl}(B) = \operatorname{cl}(\emptyset)$. Part 1 gives $F \subseteq \operatorname{cl}(\emptyset)$, against Proposition 9.8.6. If $\operatorname{trdeg}(K_0(B)/K_0) = 1$, then there is $b \in B$ with $K_0(B)^{ac} = K_0(b)^{ac}$, so $\operatorname{cl}(B) = \operatorname{cl}(b)$, $F \subseteq \operatorname{cl}(b)$ and $\tau(F) \le 1$. The transcendence degree is at most $\operatorname{trdeg}(F/K_0) = 2$.

(3) The field $h(B(\eta))$ is algebraic over $B(\eta)$ and contains $F$, so $\operatorname{trdeg}_kB(\eta) = m + 2$ and $\operatorname{trdeg}_kB = m + 1$. $\square$

Part 1 says that on (O) each such pair is *degenerate*: $\eta$ lies in the closure of $B^{ac}$. This restates condition 3 of Definition 9.10.15 and adds nothing to it. The content of part 1 is the inclusion $F \subseteq \operatorname{cl}(B)$. If $\eta$ is algebraic over $B$, then the pair is always degenerate, because $\eta \in B^{ac}$. Theorem 9.10.16, part 5, is the case $\tau(F) = 2$ and $\operatorname{trdeg}(K_0(B)/K_0) \le 1$ of part 2.

### The symmetry of cell 4

The data of Target T5 are written in the order $t_1$, $t_2$, but the hypotheses are symmetric. The conditions "$E/K_0$ is immediate and $F/E$ is immediate" are equivalent to "$F/K_0$ is immediate". One direction is Lemma 9.1.2, part 2. For the other, each field $B$ with $K_0 \subseteq B \subseteq F$ has $\Gamma \subseteq \nu(B^\times) \subseteq \nu(F^\times) = \Gamma$ and the residue field $k$. The condition "$t_2$ is transcendental over $K_0$" is part of the data, because $t_2$ is transcendental over $E \supseteq K_0$. Only the distances and the type of the second element depend on the order.

**Theorem 9.11.10 (the swap symmetry of cell 4).** Let $F$ lie in cell 4. Put $t'_1 = t_2$, $t'_2 = t_1$ and $E' = K_0(t_2)$.

1. $(x, t'_1, t'_2)$ are data of T5-R for the same field $F$. Their distances are $\lambda'_1 = \operatorname{dist}(t_2, K_0) \le \lambda_2$ and $\lambda'_2 = \sup\nu(t_1 - E') < \infty$.
2. M($E'$) holds, $t_1$ is of algebraic type over $E'$, and the swapped data are in Setting S in the main case.
3. The swapped data lie in cell 4. The class (O) and the invariant $\tau(F)$ do not depend on the order of $t_1$ and $t_2$.
4. Let $F$ lie in (O). If $\eta$ is a root of condition H2 on side 1, then $\eta \in \operatorname{cl}(t_2)$, $\eta$ is transcendental over $L_{t_2}$, $F \subseteq \operatorname{cl}(t_2)$ and $\tau(F) = 1$. If $\eta'$ is a root of condition H2 on side 2, then $\eta' \in \operatorname{cl}(t_1)$, $\eta'$ is transcendental over $L_{t_1}$, $F \subseteq \operatorname{cl}(t_1)$ and $\tau(F) = 1$. So if $\tau(F) = 2$, there is no root of condition H2 on either side, and if there are roots on both sides, then $\operatorname{cl}(t_1) = \operatorname{cl}(t_2) \supseteq F$.
5. Let $F$ lie in (O) with $\tau(F) = 1$. After a swap if needed, $F \subseteq \operatorname{cl}(t_2)$.

Status: a result of this project, with the cited input of Lemma 9.1.2, Proposition 9.3.2, the Setting of Section 9.7, the paragraph "Cells 3 and 4 have the algebraic type" of Section 9.1, Lemmas 9.8.2 and 9.8.5, Lemma 9.10.12 and Theorem 9.10.16. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The element $t_2$ is transcendental over $K_0$. By the paragraph before the theorem, $E'/K_0$ and $F/E'$ are immediate. By Lemma 9.1.2, part 3, $\operatorname{trdeg}_kF = m + 2$, so $t_1$ is transcendental over $E'$, and $F = E'(t_1)$. So Definition 9.1.1 holds for the swapped data. Since $K_0 \subseteq E$, we get $\lambda'_1 = \sup\nu(t_2 - K_0) \le \sup\nu(t_2 - E) = \lambda_2 < \infty$. If $\lambda'_2 = \infty$, then $t_1$ is dense over $E' = k(x, t_2)$, so $(t_2, t_1)$ is a good pair in $F$ with $F = k(x, t_2, t_1)$, and $F$ is not in cell 4. So $\lambda'_2 < \infty$, and the swapped data are data of T5-R.

(2) Proposition 9.3.2 for the swapped data gives M($E'$). Since $K_0 \subseteq E'$, the Setting of Section 9.7 shows that $t_1$ is dense, of transcendental type or of algebraic type over $E'$. In the first two cases $(t_2, t_1)$ is a good pair that generates $F$, which is false in cell 4. So $t_1$ is of algebraic type over $E'$. The paragraph "Cells 3 and 4 have the algebraic type" of Section 9.1, applied to the swapped data, gives Setting S in the main case.

(3) The condition that no good pair $(u, v)$ in $F$ has $F = k(x, u, v)$ refers only to $F$ and $x$. With part 2, the swapped data lie in cell 4. Condition (C), the data of Theorem 9.4.6 and the invariant $\tau(F)$ of Definition 9.8.1 refer only to $F$, $x$ and $K_0$. So (O) and $\tau(F)$ do not depend on the order.

(4) The claim on side 1 is Theorem 9.10.16, part 6, together with Lemma 9.10.12, part 3. By parts 1 to 3, the swapped data are data of T5-R in cell 4, and $F$ lies in (O) for them. Theorem 9.10.16, part 6, and Lemma 9.10.12, part 3, for the swapped data give the claim on side 2. If $\tau(F) = 2$, then neither $F \subseteq \operatorname{cl}(t_2)$ nor $F \subseteq \operatorname{cl}(t_1)$. If there are roots on both sides, then $t_1 \in \operatorname{cl}(t_2)$ and $t_2 \in \operatorname{cl}(t_1)$, and Lemma 9.8.2, part 1, gives $\operatorname{cl}(t_1) = \operatorname{cl}(t_1, t_2) = \operatorname{cl}(t_2)$.

(5) By Lemma 9.8.5, $F \subseteq \operatorname{cl}(t_i)$ for some $i$. If $i = 1$, we swap, and part 3 keeps $F$ in (O) with $\tau(F) = 1$. $\square$

So the ping-pong of Question 9.7.8 is symmetric from the start. For a field of (O) with $\tau(F) = 2$ the hypotheses of Proposition 9.5.8 fail on both sides: on each side no polynomial $P(X) - t_i$ of Setting S has a root in $F^h$, or for each such root $\eta$ the element $t_{3-i} - \eta$ is of algebraic type over $K_0(\eta)$ (the text after Theorem 9.10.13). For $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$, they fail on side 2 unless also $F \subseteq \operatorname{cl}(t_1)$.

### Derivations and the $p$-degree

**Lemma 9.11.11 (continuity and the $p$-degree).** Assume the data of T5-R.

1. $\partial_1$ is continuous if and only if $t_1 \notin \hat F^p(x, t_2)$. The same holds for $\partial_2$ and $t_2 \notin \hat F^p(x, t_1)$.
2. $[\hat F : \hat F^p] = p^{m+2}$ if and only if both $\partial_1$ and $\partial_2$ are continuous.
3. If $[\hat F : \hat F^p] = p^{m+2}$, then (C) fails. If (C) holds and $i \in \{1, 2\}$ has $t_i \notin \hat F^p(x)$, then $\partial_{3-i}$ is not continuous. Lemma 9.62.3 extends the first claim to condition (C) for any coordinates. Theorem 9.65.3 shows that (C) for any coordinates whose values form a basis of $\Gamma$ is (C) for $x$, at every $p$-degree.

Status: a result of this project, with the cited input of Lemma 9.11.2, Theorem 9.11.3, Lemma 9.8.19 and Proposition 9.8.20. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $\partial_1$ be continuous. By Lemma 9.11.2, part 2, it extends to a continuous derivation $D$ of $\hat F$. Then $D$ kills $\hat F^p$, $x$ and $t_2$, so it kills $\hat F^p(x, t_2)$. Since $Dt_1 = 1$, $t_1 \notin \hat F^p(x, t_2)$. Conversely, let $t_1 \notin M_0 = \hat F^p(x, t_2)$. By Theorem 9.11.3, part 1, $\hat F = M_0(t_1)$, and $t_1^p \in M_0$, so $[\hat F : M_0] = p$ and the minimal polynomial of $t_1$ is $Y^p - t_1^p$. Its derivative is $0$, so there is a derivation $D$ of $\hat F$ over $M_0$ with $Dt_1 = 1$. The field $M_0$ is finite over the complete field $\hat F^p$, so it is complete, and Lemma 9.11.2, part 3, shows that $D$ is bounded. The restriction of $D$ to $F$ kills $k = k^p$, $x$ and $t_2$, and has the value $1$ at $t_1$. A derivation of $F = k(x, t_2)(t_1)$ over $k(x, t_2)$ into $\hat F$ is fixed by its value at $t_1$. So $D$ restricts to $\partial_1$, and $\partial_1$ is bounded, hence continuous.

(2) By Lemma 9.8.19, $[\hat F^p(x) : \hat F^p] = p^m$. Let both $\partial_i$ be continuous, with the extensions $D_1$ and $D_2$. Then $D_2$ kills $\hat F^p(x)$ and $D_2t_2 = 1$, so $t_2 \notin \hat F^p(x)$. By part 1, $t_1 \notin \hat F^p(x, t_2)$. Each step has degree $p$, and Theorem 9.11.3, part 1, gives $[\hat F : \hat F^p] = p^m \cdot p \cdot p = p^{m+2}$. Conversely, let $[\hat F : \hat F^p] = p^{m+2}$. The $p^{m+2}$ monomials in $x$, $t_1$ and $t_2$ with exponents below $p$ span $\hat F$ over $\hat F^p$ (Theorem 9.11.3, part 1), so they are a basis, and $(x, t_1, t_2)$ is a $p$-basis. So $t_1 \notin \hat F^p(x, t_2)$ and $t_2 \notin \hat F^p(x, t_1)$, and part 1 applies.

(3) The first claim is Proposition 9.8.20. Let (C) hold and $t_i \notin \hat F^p(x)$. By Theorem 9.11.3, part 3, $\hat F$ is finite and separable over $L_{t_i}$. If $\partial_{3-i}$ were continuous, its extension $D$ to $\hat F$ would kill $K_0(t_i)$, hence $L_{t_i}$. A derivation that kills a field kills each separable algebraic extension of it, so $D = 0$ on $\hat F$. This contradicts $Dt_{3-i} = 1$. $\square$

**Lemma 9.11.12 (the continuity obstruction).** Assume the data of T5-R, and put $L = L_{t_2}$. Let $\partial_1$ be bounded with the constant $C$.

1. $t_1$ is not separable algebraic over $L$.
2. For each $a \in \mathbb{M}$ that is separable algebraic over $L$,
$$\nu(t_1 - a) \le \max(C, \kappa_L(a)).$$
3. Part 2 holds with $K_0(t_2)$ in place of $L$.

Status: a result of this project. The proof is elementary, with the cited input of Lemma 9.11.2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.11.2, part 2, $\partial_1$ extends to a derivation $D$ of $\hat F$, bounded with the constant $C$. It kills $K_0(t_2)$ and is continuous, so it kills $L$.

(1) If $t_1$ were separable algebraic over $L$, then $D$ would kill $L(t_1)$, because a derivation that kills $L$ kills each separable algebraic extension of $L$. This contradicts $Dt_1 = 1$.

(2) If $\nu(t_1 - a) \le \kappa_L(a)$, there is nothing to prove. Let $\nu(t_1 - a) > \kappa_L(a)$. Let $f \in L[Y]$ be the minimal polynomial of $a$. Its roots $\sigma a$ in $\mathbb{M}$ are distinct. By part 1, $t_1$ is not a root of $f$, so $y = f(t_1) \in L(t_1) \subseteq \hat F$ is not $0$. The coefficients of $f$ are killed by $D$, so $Dy = f'(t_1)$ and
$$\frac{Dy}{y} = \sum_\sigma\frac{1}{t_1 - \sigma a}, \qquad \nu\Big(\frac{Dy}{y}\Big) \ge -C.$$
For $\sigma a \ne a$ we have $\nu(a - \sigma a) \le \kappa_L(a) < \nu(t_1 - a)$, so $\nu(t_1 - \sigma a) = \nu(a - \sigma a) \le \kappa_L(a)$. So the term $1/(t_1 - a)$ has the value $-\nu(t_1 - a)$, and each other term has a value at least $-\kappa_L(a) > -\nu(t_1 - a)$. Hence $\nu(Dy/y) = -\nu(t_1 - a)$, and $\nu(t_1 - a) \le C$.

(3) The $L$-conjugates of $a$ are among its $K_0(t_2)$-conjugates, so $\kappa_{K_0(t_2)}(a) \ge \kappa_L(a)$. $\square$

The separable closure of $L$ is dense in its algebraic closure: a purely inseparable element is a limit of separable elements (Exercise 6). So if $t_1 \in \operatorname{cl}(t_2)$, there are separable $a_n$ over $L$ with $\nu(t_1 - a_n) \to \infty$. If $\partial_1$ is continuous with the constant $C$, Lemma 9.11.12 says: each separable $a$ with $\nu(t_1 - a) > C$ has a conjugate $\sigma a \ne a$ with $\nu(a - \sigma a) \ge \nu(t_1 - a)$. So every close approximation of $t_1$ has a conjugate at least as close to it as $t_1$ is. This resembles the behaviour of extensions with zero different that Temkin studies in [Te]. We use [Te] only as an analogy.

### The case $\tau = 1$

By Theorem 9.11.10, part 5, in the part of (O) with $\tau(F) = 1$ we may assume $F \subseteq \operatorname{cl}(t_2)$. Put $L = L_{t_2}$ and $U = k(x, t_2)$. As in Lemma 9.7.3, put $N(U) = h(U)$, and let $A(U)$ be the set of elements of $F^h$ that are algebraic over $U$. Let $S_L$ be the set of elements of $\hat F$ that are separable algebraic over $L$. It is a field, and $L \subseteq S_L$, because $L \subseteq \hat F$. We say that $t_1$ is *Krasner approximable over $L$* if there are $a_n \in \mathbb{M}$, separable algebraic over $L$, with $\nu(t_1 - a_n) \to \infty$ and $\nu(t_1 - a_n) > \kappa_L(a_n)$ for each $n$.

**Lemma 9.11.13 (separable elements of $\hat F$ over $L_{t_2}$).** Assume the data of T5-R. Then $S_L \subseteq h(L(t_1)) \cap L^{ac}$. If $t_1$ is transcendental over $L$, then $S_L = h(L(t_1)) \cap L^{ac} = \operatorname{IC}(L(t_1)/L)$.

Status: a result of this project, with the cited input of Krasner's lemma (Theorem 4.2.9). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $H = h(L(t_1)) \subseteq \hat F$. It is henselian of rank one, and it contains $F$, so it is dense in $\hat F$. Let $a \in S_L$. Then $a$ is separable algebraic over $L \subseteq H$, and $a \in \hat F$. Choose $c \in H$ with $\nu(a - c) > \kappa_H(a)$. Krasner's lemma over $H$ gives $H(a) \subseteq H(c) = H$. So $a \in H \cap L^{ac}$.

Let $t_1$ be transcendental over $L$, and let $a \in H \cap L^{ac}$. Then $a \in \hat F$. The field $L(t_1)$ is purely transcendental over $L$, so it is linearly disjoint from $L^{ac}$ over $L$, and the minimal polynomial of $a$ over $L$ is its minimal polynomial over $L(t_1)$. The element $a$ lies in the henselization $H$, so it is separable over $L(t_1)$. So it is separable over $L$, and $a \in S_L$. The last equality is the definition of $\operatorname{IC}$, with henselizations taken in $\hat F$. $\square$

**Proposition 9.11.14 (Krasner absorption and the relative degree).** Assume the data of T5-R, and keep $L = L_{t_2}$ and $U = k(x, t_2)$.

1. Let $t_1$ be Krasner approximable over $L$. Then $t_1 \in \operatorname{cl}(t_2)$, $F \subseteq \operatorname{cl}(t_2)$, $S_L$ is dense in $\hat F$, and $\partial_1$ is not continuous.
2. Let $t_1$ be Krasner approximable over $L$, and let $[S_L : L] < \infty$. Then $\hat F = S_L$ is finite and separable over $L$, (C) holds, and M($F$) holds. So $F$ is not in (O).
3. Let $F$ lie in (O), and let $t_1$ be Krasner approximable over $L$. Then $[S_L : L] = \infty$.
4. Let $t_1$ be transcendental over $L$. Then $S_L = L \cdot A(U)$. If $[A(U) : N(U)] < \infty$, then $[S_L : L] \le [A(U) : N(U)]$.
5. Let $t_1$ be Krasner approximable over $L$, and let $[A(U) : N(U)] < \infty$. Then (C) and M($F$) hold. So if $F$ lies in (O) and $t_1$ is Krasner approximable over $L$, then $[A(U) : N(U)] = \infty$, and the finiteness FIN of Question 9.7.4 fails at $U = k(x, t_2)$.

Status: parts 1 to 3 are a result of this project, with the cited input of Lemmas 9.11.1 and 9.11.12, Proposition 9.8.6 and Theorem 9.10.9. Parts 4 and 5 are a result of this project relative to [Du, Proposition 1.5], with the cited input of Corollary 9.11.6, Lemma 9.11.13 and Theorem 4.2.11. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Each $a_n$ is algebraic over $L$, so $a_n \in L^{ac} \subseteq \operatorname{cl}(t_2)$. The field $\operatorname{cl}(t_2)$ is closed, so $t_1 = \lim a_n \in \operatorname{cl}(t_2)$, and $F = K_0(t_1, t_2) \subseteq \operatorname{cl}(t_2)$. Lemma 9.11.1 with $N = \hat F$ and $t = t_1$ gives $a_n \in \hat F$, so $a_n \in S_L$. The closure of the field $S_L$ contains $L$ and $t_1 = \lim a_n$, so it contains $F$, and it is $\hat F$. If $\partial_1$ were bounded with the constant $C$, then Lemma 9.11.12, part 2, would give $\nu(t_1 - a_n) \le \max(C, \kappa_L(a_n))$. Since $\nu(t_1 - a_n) > \kappa_L(a_n)$, this means $\nu(t_1 - a_n) \le C$ for each $n$, against $\nu(t_1 - a_n) \to \infty$. So $\partial_1$ is not continuous, by Lemma 9.11.2, part 1.

(2) The field $S_L$ is finite over the complete field $L$, so it is complete and closed in $\hat F$. By part 1 it is dense, so $S_L = \hat F$. Then $F$ is algebraic over $L$, and $t_2 \notin \operatorname{cl}(\emptyset)$ by Proposition 9.8.6. Theorem 9.10.9 with $u = t_2$ gives (C) and M($F$).

(3) This is part 2, because (C) fails on (O).

(4) We apply [Du, Proposition 1.5] with $K = U$, $\hat K = L$, $X = t_1$ and the valuation of $\mathbb{M}$. The element $t_1$ is transcendental over $L$. The extension $U(t_1)/U$ is immediate, so it is valuation algebraic, and it is of Type I by Corollary 9.11.6, part 3. So it is not of Type II. The field $L$ is complete of rank one, so $\hat K^h = L$. The henselization of $U(t_1) = F$ in $\hat F$ is $F^h$, so $\operatorname{IC}(U(t_1)/U) = U^{ac} \cap F^h = A(U)$. By Lemma 9.11.13, $\operatorname{IC}(L(t_1)/L) = S_L$. So [Du, Proposition 1.5] gives $S_L = L \cdot A(U)$. The field $L$ is henselian and contains $U$, so it contains $N(U) = h(U)$ (Theorem 4.2.11, part 1). Let $A(U) = N(U)(b_1, \dots, b_r)$ with $[A(U) : N(U)] < \infty$. Then $L \cdot A(U) = L(b_1, \dots, b_r)$, and for each $j$
$$[L(b_1, \dots, b_j) : L(b_1, \dots, b_{j-1})] \le [N(U)(b_1, \dots, b_j) : N(U)(b_1, \dots, b_{j-1})],$$
because $N(U) \subseteq L$. The product gives $[S_L : L] \le [A(U) : N(U)]$.

(5) If $t_1$ is algebraic over $L$, then (C) and M($F$) hold by Theorem 9.10.9 with $u = t_2$. Otherwise part 4 gives $[S_L : L] < \infty$, and part 2 gives (C) and M($F$). On (O), (C) fails. $\square$

[Du, Proposition 1.5] holds for each extension of $\nu$ to the algebraic closure of $\hat K(X)$. So no comparison between the valuation of $\mathbb{M}$ and a valuation chosen in [Du] is needed in part 4. The step from M on (O) to Question 9.7.4 goes one way only: FIN at $k(x, t_2)$ removes the Krasner approximable part, and it says nothing on the rest.

Corollary 9.16.4, part 1, proves parts 4 and 5 without [Du, Proposition 1.5] and without the hypothesis on $t_1$, with equality in part 4.

**Proposition 9.11.15 (the elements of $F$ in $\operatorname{cl}(\emptyset)$).** Assume the data of T5-R. Then $F \cap \operatorname{cl}(\emptyset) = F \cap \bar K_0$.

Status: a result of this project, with the cited input of Proposition 9.8.6. The proof is elementary. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Since $\bar K_0 \subseteq \operatorname{cl}(\emptyset)$, one inclusion is clear. Let $y \in F \setminus \bar K_0$. The elements $t_1$ and $t_2$ are algebraically independent over $K_0$, so $F$ is purely transcendental over $K_0$, and $F \cap K_0^{ac} = K_0$. Since $y \notin K_0$, $y$ is transcendental over $K_0$. Since $y \notin \bar K_0$, $\operatorname{dist}(y, K_0) < \infty$. Proposition 9.8.6 gives $y \notin \operatorname{cl}(\emptyset)$. $\square$

So an element of $F$ that lies in $\operatorname{cl}(\emptyset)$ is a limit of elements of $K_0$. This is the shape of Example 9.11.5, where $\zeta = t_1 - t_2^2 - t_2 \in F \cap \bar K_0$. By Lemma 9.11.11, part 3, the $p$-degree $p^{m+2}$ excludes (C). It also excludes $\tau(F) = 1$ (Theorem 9.93.2).

**Example 9.11.16 (the field $F_*$).** Take the field $F_*$ of Theorem 9.8.15, with $p = 2$, $m = 2$, $\lambda_1 = -2$, $\lambda_2 = -1$ and $\tau(F_*) = 2$.

1. (C) fails, $t_1$ is transcendental over $L_{t_2}$, $t_2$ is transcendental over $L_{t_1}$, and both extensions of Corollary 9.11.6 are of Type I.
2. Put $B = k(x, t_2)$. Then $F_* \subseteq B(\vartheta')$, M($B(\vartheta')$) holds, and $\operatorname{dist}(\vartheta', B^{ac}) < \infty$ by Lemma 9.11.8 and $\tau(F_*) = 2$ alone. So $(B, \vartheta')$ is a datum of Theorem 9.4.6, and $F_*$ is not in (O). By Corollary 9.18.2 it lies in cell 3, so it is not in cell 4 either.
3. $\vartheta'$ is a root of condition H2 on side 1. Since $\tau(F_*) = 2$, Theorem 9.11.10, part 4, also shows that $F_*$ is not in (O).

Status: a direct consequence of Theorem 9.8.15, Proposition 9.8.8, Corollary 9.11.6, Lemma 9.11.8 and Theorem 9.11.10, with the cited input of the proof of Corollary 9.4.9.

This statement is not in Lean.

*Proof.* (1) Proposition 9.8.8, part 2, gives that (C) fails, and Corollary 9.11.6, parts 1 and 4, give the rest.

(2) We have $t_1 = \vartheta'^2 + \vartheta' \in B(\vartheta')$, so $F_* \subseteq B(\vartheta') \subseteq h(B(\vartheta'))$. The proof of Corollary 9.4.9, used in the proof of Theorem 9.8.15, part 6, gives M($B(\vartheta')$). By Lemma 9.8.5, $\tau(F_*) = 2$ gives $F_* \not\subseteq \operatorname{cl}(t_2) = \operatorname{cl}(B)$, and Lemma 9.11.8 gives the finite distance. Theorem 9.8.15, part 4, gives the same with Lemma 9.8.14.

(3) The polynomial $g = X^2 + X + t_1 = P(X) - t_1$ with $P = X^2 + X$ has the root $\vartheta' \in F_*^h$, and $z = t_2 - \vartheta'$ is of transcendental type over $K_0(\vartheta')$ (Lemma 9.8.14, part 3). $\square$

### What stays open in cell 4

**Theorem 9.11.17 (what stays open in cell 4).** The class (O) does not change under the swap of $t_1$ and $t_2$. Up to this swap, each field of (O) lies in one of the following three classes.

- (O2): $\tau(F) = 2$. Then no datum $(B, \eta)$ with $F \subseteq h(B(\eta))$ and M($B(\eta)$) has $\operatorname{trdeg}(K_0(B)/K_0) \le 1$, each such datum has $\eta$ in the closure of $B^{ac}$, and there is no root of condition H2 on either side.
- (O1-K): $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$, and $t_1$ is Krasner approximable over $L = L_{t_2}$. Then $t_1 \notin L^{ac}$, $\partial_1$ is not continuous, $S_L$ is dense in $\hat F$, and $[S_L : L] = \infty$. Also $S_L = L \cdot A(U)$ and $[A(U) : N(U)] = \infty$ for $U = k(x, t_2)$, so FIN fails at $k(x, t_2)$ (Corollary 9.16.4, part 1). Theorem 9.58.6 describes this class exactly. There is no root of condition H2 on side 2 unless also $F \subseteq \operatorname{cl}(t_1)$.
- (O1-W): $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$, and $t_1$ is not Krasner approximable over $L = L_{t_2}$. That is, there is a real number $c$ such that each $a$ separable algebraic over $L$ with $\nu(t_1 - a) > c$ has an $L$-conjugate $\sigma a \ne a$ with $\nu(a - \sigma a) \ge \nu(t_1 - a)$. This class contains each field of (O) with $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $t_1 \notin \hat F^p(x, t_2)$, in particular each such field with $[\hat F : \hat F^p] = p^{m+2}$. By Theorem 9.93.2 there is no field of the last kind.

T5-R holds in cell 4 if and only if M($F$) holds on these three classes. If FIN holds at both $k(x, t_1)$ and $k(x, t_2)$ for every field of cell 4, then (O1-K) and its mirror are empty (Corollary 9.16.4, part 1).

Status: a result of this project. It collects Theorem 9.10.16, Corollaries 9.11.6 and 9.11.9, Theorem 9.11.10, Lemmas 9.11.11 and 9.11.12 and Proposition 9.11.14. The parts that use Proposition 9.11.14, parts 4 and 5, need no [Du, Proposition 1.5], by Corollary 9.16.4, part 1. It is a description, and it does not prove M on any of the three classes. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Theorem 9.11.10, part 3, gives the invariance. Let $F$ lie in (O). By Theorem 9.10.16, part 3, $\tau(F) \in \{1, 2\}$. If $\tau(F) = 2$, then $F$ is in (O2). Corollary 9.11.9, parts 1 and 2, gives the claims on the data of Theorem 9.4.6, and Theorem 9.11.10, part 4, the claim on the roots. If $\tau(F) = 1$, then after a swap $F \subseteq \operatorname{cl}(t_2)$ (Theorem 9.11.10, part 5), and $F$ lies in (O1-K) or in (O1-W). In (O1-K), $t_1 \notin L^{ac}$ by Corollary 9.11.6, part 1, Proposition 9.11.14, parts 1 and 3, give the claims on $\partial_1$ and $S_L$, and parts 4 and 5 give the claims on $A(U)$. The claim on side 2 is Theorem 9.11.10, part 4. The description of (O1-W) is the negation of the definition of Krasner approximable. If $t_1 \notin \hat F^p(x, t_2)$, then $\partial_1$ is bounded with some constant $C$ (Lemmas 9.11.11, part 1, and 9.11.2, part 1), and Lemma 9.11.12, part 2, gives the condition of (O1-W) with $c = C$. The $p$-degree $p^{m+2}$ gives $t_1 \notin \hat F^p(x, t_2)$ by Lemma 9.11.11, part 2. The equivalence with T5-R in cell 4 is Theorem 9.10.16, part 1, because M($F$) does not depend on the order of $t_1$ and $t_2$. The last claim is Proposition 9.11.14, part 5, on both sides. $\square$

Remark 9.19.1 shows that M fails on each field of (O2). The same holds on the parts of (O1-K) and (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$: there M fails for each field (Corollary 9.46.4). So on these parts the open question is whether they are empty, and M is a real question only on the fields of (O) with $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ (Theorem 9.46.5).

**Question 9.11.18 (the class (O2)).** Is (O2) empty? Equivalently (Remark 9.19.1), does M hold on each field of cell 4 with $\tau(F) = 2$?

Status: open. The first question is a form of Question 9.8.26 and of Question 9.10.17, part 3. An earlier form of this question also asked whether M($F$) holds for a field of (O2). By Remark 9.19.1 the answer to that is no for each field, since M fails on (O2) by definition. A negative answer to Question 9.8.26 makes (O2) empty, and it is a strictly stronger statement.

This statement is not in Lean.

**Question 9.11.19 (the class (O1-K)).** Is the class (O1-K) empty? It is empty if no field of cell 4 has $t_1$ Krasner approximable and transcendental over $L_{t_2}$. On every such field FIN fails at $k(x, t_2)$ and (C) fails (Corollary 9.16.4, part 1, and Theorem 9.58.2). So (O1-K) is the set of such fields with no datum of Theorem 9.4.6 (Theorem 9.58.6).

Status: open. A yes to FIN of Question 9.7.4 at $k(x, t_2)$ empties (O1-K) (Corollary 9.16.4, part 1). The fields above that are not in (O1-K) are exactly those with a datum of Theorem 9.4.6. So the question whether there are such fields is not known to be equivalent to this question (Remark 9.58.12, item 3). The field of Theorem 9.71.8 satisfies condition (i) of Theorem 9.58.6 (Theorem 9.71.10) and is not bi-closed. It lies in (O1-K) exactly when M fails for it (Corollary 9.71.11). Then (O1-K) is not empty and M fails on it. The tree of Target T5 needs M on (O1-K), not the emptiness of (O1-K) (Proposition 9.69.2). The field of Theorem 9.71.8 lies in cell 4 (Corollary 9.79.3). So the sufficient condition in the question fails, and (O1-K) is empty only if M holds for that field (Proposition 9.79.13, part 2).

This statement is not in Lean.

**Question 9.11.20 (the class (O1-W)).** Let $F$ lie in (O1-W).

1. Is the part of (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$ empty? In particular, is there a field of (O) with $\tau(F) = 1$ and $[\hat F : \hat F^p] = p^{m+2}$? M fails on each field of this part (Corollary 9.46.4, part 2). On a field of full $p$-degree, (C) fails for all coordinates, not only for $x$ (Lemma 9.62.3).
2. Let also $F \subseteq \operatorname{cl}(t_1)$. Does M($F$) hold?

Status: open. An earlier form asked for M on all of (O1-W). On the part with $F \not\subseteq \operatorname{cl}(t_1)$ that question has the answer no for each field (Corollary 9.46.4), so part 1 asks for emptiness there. The question "in particular" of part 1 has the answer no (Theorem 9.93.2), and the part of (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$ lies in (O1-W, disc) (Corollary 9.93.9, part 6).

This statement is not in Lean.

**Question 9.11.21 (existence).** Is cell 4 empty? Is (O) empty? Is there a field of the data of T5-R with $\tau(F) = 1$ and $[\hat F : \hat F^p] = p^{m+2}$? Is there one with $t_1$ Krasner approximable and transcendental over $L_{t_2}$?

Status: the first part has the answer no: the field $F_{ex}$ of Section 9.71 lies in cell 4 (Corollary 9.79.3). The fourth part has the answer yes, by the same field (Theorem 9.71.10 and Proposition 9.79.13, part 1). The third part has the answer no (Theorem 9.93.2). The second part is open. We know no field in (O). Restricted to data that are not bi-closed, a negative answer to the third part is the statement (CT) of Definition 9.73.1 (Theorem 9.73.11, part 3, and Remark 9.73.13). Proposition 9.80.7, part 1, stated relative to [KT18, Lemma 2.4], says that a field of the data of T5-R in which each of $t_1$, $t_2$ is a limit of purely inseparable elements over the closure of the other, and transcendental over it, would answer the third part in the positive. Corollary 9.93.11, part 1, deduced that no such field exists. Both proofs use the direction of [KT18, Lemma 2.4(b)] that Section 9.104 refutes in characteristic $p$. So both claims are open, and whether such a field exists is open (Question 9.80.18, part 2). The field $F_\pi$ of Setting 9.80.11 with $p = 2$ is a candidate (Corollary 9.93.11, part 1).

This statement is not in Lean.

Questions 9.7.4, 9.7.6, 9.7.8, 9.8.26 and 9.10.17 stay open. In Question 9.10.17, part 3, a field of pure Type I with $F \subseteq \operatorname{cl}(t_2)$ is now a field where $t_1$ is transcendental over $L_{t_2}$ and $t_2$ is transcendental over $L_{t_1}$ (Corollary 9.11.6, part 1). Temkin [Te] constructs, for complete base fields, an element $x$ in the closure of an algebraic closure of $\widehat{k(y)}$ such that $y$ is not in the closure of an algebraic closure of $\widehat{k(x)}$. In our language this is the shape $\tau = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$. His fields are completions of fields of the form $k(x)$ over a complete base $k$. We do not see how to transfer the construction to a field $F$ that is finitely generated over $k$ and immediate over $K_0 = k(x_1, \dots, x_m)$, so we do not use it.

Section 9.71 transfers the mechanism to the data of T5-R. The field of Theorem 9.71.8 has $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$, $F \not\subseteq \operatorname{cl}(t_1)$, $p$-degree $p^{m+1}$, and $t_1$ transcendental over $L_{t_2}$ (Theorem 9.71.9). It lies in (O) exactly when M fails for it, and then it lies in (O1-K) (Corollary 9.71.11). If M fails for it, then (O) is not empty.

### Exercises

1. Assume the data of T5-R with $t_1 \in L_{t_2}$. Show that $\partial_1$ is not continuous and that (C) holds. Hint: an extension of $\partial_1$ to $\hat F$ would kill $L_{t_2}$, and $F \subseteq L_{t_2}$ gives (C) at $t_2$.
2. In Example 9.11.5, show that $t_2$ is Krasner approximable over $L_{t_1}$. Hint: take $a_n = t_2$ for each $n$. Its $L_{t_1}$-conjugates are among $t_2$ and $t_2 + 1$, so $\kappa_{L_{t_1}}(t_2) \le 0$.
3. In Test 2 (Example 9.9.4), show that $\operatorname{dist}(t_2, K_0) = -1$, so that $\lambda'_1 = -1$ in Theorem 9.11.10 for this field. Hint: $c'_N \in K_0$ and $\nu(t_2 - c'_N) = \gamma_N \to -1$, and $\lambda'_1 \le \lambda_2 = -1$.
4. Assume the data of T5-R and (C), and let $t_1 \notin \hat F^p(x)$ and $t_2 \notin \hat F^p(x)$. Show that $\operatorname{cl}(t_1) = \operatorname{cl}(t_2) \supseteq F$ and that neither $\partial_1$ nor $\partial_2$ is continuous. Check both claims on Example 9.11.5. Hint: Theorem 9.11.3, part 3, makes $\hat F$ finite over $L_{t_1}$ and over $L_{t_2}$, and Lemma 9.11.11, part 3.
5. Assume the data of T5-R, and let $r \in E = K_0(t_1)$. Show that $t_2 - r \notin \operatorname{cl}(\emptyset)$. Hint: $t_2 - r$ is transcendental over $K_0$, and $\operatorname{dist}(t_2 - r, K_0) \le \lambda_2 < \infty$; use Proposition 9.8.6 or Proposition 9.11.15.
6. Let $L$ be a complete field of rank one and characteristic $p$, let $c \in L^\times$, and let $b \in \mathbb{M}$ with $b^p = c$. For $\varepsilon \in L^\times$ put $f = Y^p - \varepsilon Y - c$. Show that $f$ is separable, and that each root $a$ of $f$ satisfies $\nu(a - b) = (\nu(\varepsilon) + \nu(b))/p$ when $\nu(\varepsilon)$ is large. Deduce that $b$ is a limit of separable elements over $L$. Hint: $f' = -\varepsilon \ne 0$, and $(a - b)^p = a^p - c = \varepsilon a$. Show first that $\nu(a) = \nu(b)$ for large $\nu(\varepsilon)$.

### What this section does not prove

- It does not prove T5-R in cell 4. It does not prove M on any of the classes (O2), (O1-K) and (O1-W) of Theorem 9.11.17.
- It does not decide whether cell 4 or the class (O) is empty, and it gives no field in any of the three classes.
- It does not prove FIN of Question 9.7.4 at any base, and it does not prove [Du, Proposition 1.5]. Parts 4 and 5 of Proposition 9.11.14 are relative to it.
- It does not show that the $p$-degree $p^{m+2}$ and $\tau(F) = 1$ are incompatible. Theorem 9.93.2 shows this.
- It does not transfer the constructions of Temkin [Te] to the data of T5-R.
- It does not treat the cases where no root of condition H2 exists on either side.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Lemmas 9.11.1 and 9.11.2 are known and standard.
- Theorem 9.11.3, Corollary 9.11.4, Corollary 9.11.6, parts 1 and 2, Lemma 9.11.8, Corollary 9.11.9, Theorem 9.11.10, Lemmas 9.11.11, 9.11.12 and 9.11.13, Proposition 9.11.14, parts 1 to 3, and Proposition 9.11.15 are results of this project. They rest on the statements of Section 9.10 that they cite, and through them on Theorems 4.1.2, 3.47.2, 3.57.5 and 3.58.7 and on Theorem 9.4.6. They are proved relative to these inputs.
- Corollary 9.11.6, parts 3 and 4, are relative to the definition of the types and to Case A of [Du, Section 4]. Proposition 9.11.14, parts 4 and 5, and the parts of Theorem 9.11.17 that use them, are relative to [Du, Proposition 1.5].
- Examples 9.11.5, 9.11.7 and 9.11.16 are computations. Theorem 9.11.17 is a description of the open part. Questions 9.11.18 to 9.11.21 are open.
- A reading inside the project (research notes, round 6, with a referee report on them) checked the proofs of all statements of this section in an earlier form, and found no false statement. Its repairs are in this text. First, the comparison with the types of Dutta needs no hypothesis on the breadth (Corollary 9.11.6, part 3), and an earlier sentence that the two notions can differ at a finite breadth was false and is removed. Second, the swap needs the two lines on $\lambda'_1$ and $\lambda'_2$ (Theorem 9.11.10, part 1). Third, [Du, Proposition 1.5] holds for each extension of the valuation, so the comparison of valuations in Proposition 9.11.14, part 4, is not needed. It also shortened the proof of Theorem 9.11.3, part 3, to one use of Theorem 9.10.3, and it added the reason for Proposition 9.11.15. No outside expert has read this section.
- None of these statements is in Lean. Theorem 9.11.3, part 3, for the field $F_{ex}$ of the Lean form of Setting 9.71.6, is the named statement `Singularity.T5ExchangeFailureHahn.CriterionPartThree` (tamnd/singularity-lean#1192), which is not proved.

### Notes and references

The statements of this section come from the sixth round of research notes on Target T5 and from the referee report on it. The criterion for (C) on the generators, the swap symmetry and the Krasner argument are new in that round. The class (O) is the class of Definition 9.10.15. The three classes of Theorem 9.11.17 are the exact form of the open part that the referee report asks for.

- [Du] A. Dutta, Extensions of valuations to rational function fields over completions, arXiv 2203.04801. Used: the definition of valuation algebraic extensions, Theorem 4.2 and Case A of Section 4 (Type I and Type II), and Proposition 1.5 in Proposition 9.11.14.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: only as context, in the remark after Lemma 9.11.12 and after Question 9.11.21. No result of [Te] is used in a proof.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences of transcendental and of algebraic type, through Section 3.58.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2 and Theorem 9.10.9.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a finite extension of a complete field of rank one is complete, and on a finite dimensional vector space over such a field all norms are equivalent.
- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: through Lemma 9.8.2, the completion of an algebraically closed field is algebraically closed.
