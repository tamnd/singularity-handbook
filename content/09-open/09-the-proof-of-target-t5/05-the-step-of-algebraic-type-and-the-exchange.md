---
title: The step of algebraic type and the exchange
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The step of algebraic type and the exchange

This section studies cell 4 of Section 9.1: Setting S of Definition 3.59.1, where $t_2$ is of algebraic type over $E = k(x, t_1)$. It does not prove Target T5-R in cell 4. It proves a list of partial results, and it states each part that stays open with its exact gap. First we show that the choice of the generator $t$ of $F$ over $E$ does not matter (Proposition 9.5.1), and we give an Artin-Schreier criterion for the Krasner condition (K) of Theorem 3.59.14 (Proposition 9.5.2). Next we show that (K) is used only to put a root of $g$ into $F^h$ (Lemma 9.5.3), and we describe when such a root exists (Proposition 9.5.5). Then we give two new descents in the smallest open case, Question 3.59.23 (Propositions 9.5.6 and 9.5.7), and a family of descents from the field of condition H2 (Propositions 9.5.8 and 9.5.9). Theorem 9.5.10 shows that the form of cell 3 with one element in $F^h$ (the statement SLE of the research notes) is equivalent to its form inside $F$. The middle part of the section studies the tower of Section 3.59, which exchanges the two sides. The relative degrees $[A(U) : N(U)]$ of Section 9.7 control it, and they can be infinite if a base field has an infinite chain of immediate extensions (Proposition 9.5.11). The last part studies the gap $\operatorname{dist}(\eta, B) < \operatorname{dist}(\eta, B^{ac}) = \infty$, where Theorem 9.4.6 does not apply. Theorem 9.5.16 gives an intrinsic test for the harmless form of the gap, and Corollary 9.5.18 describes what remains. Theorem 9.5.22 collects the proved part. Corollary 9.5.26 shows that T5-R follows from one statement, the weak form (SLE$_w$) of SLE in the Lean plan. This reduction is proved in Lean, and (SLE$_w$) is open. The last part proves box G7 of the Lean plan, the class where the first exchange of a root stops. Lemma 9.5.27 is Krasner's lemma over a henselian field, Theorem 9.5.28 shows that the first exchange then gives an exchange pair, and Corollary 9.5.29 gives M($F$) in this class. These three statements are proved in Lean. The end of the section studies the towers of isoclinic additive moves, where each move adjoins a root of an additive polynomial whose nonzero roots have one value. Such a move divides the value of the generator by a power of $p$ (Lemma 9.5.31), so a tower of such moves stops (Theorem 9.5.32 and Corollary 9.5.33). Remark 9.5.34 states where this argument stops for the general alternating exchange. Proposition 9.5.35 and Corollary 9.5.36 allow a small constant at each move, and Remark 9.5.37 states what this adds. Proposition 9.5.38 bounds the distance of each new generator to $K_0$ by the slope, so no move exists for $m = 1$ and no infinite tower satisfies the uniform bounds of Proposition 9.5.35 (Corollary 9.5.39); Proposition 9.5.40 removes the bound on the slopes for coefficients in a subfield with discrete values, Proposition 9.5.41 splits the constants of negative value into two cases, and Remark 9.5.42 states what stays open. Proposition 9.5.43 shows that the distances to $K_0$ along such a tower shrink exactly by the degrees, so the sign of the first distance fixes the case, and Theorem 9.5.48 and Corollary 9.5.49 build infinite towers of affine isoclinic moves with coefficients and constants in $K_0$ in both cases, which also proves (IT') for explicit bases $h(k(x, u))$; Remark 9.5.50 states what stays open.

### Setting

We keep the data of Target T5 (Definition 9.1.1) and the notation of the Setting of Section 9.4: the completion $\hat F$, the henselization $F^h$ inside $\hat F$, the algebraic closure $\tilde\Omega$ of $\hat F$, the henselization $h(A)$ inside $F^h$, the algebraic closure $L^{ac}$ and the separable closure $L^{sep}$ in $\tilde\Omega$, the closure $\bar L$ in $\hat F$, and the words "dense", "of transcendental type" and "not dense". We write $N_1 = h(E)$, as in Definition 9.1.1. When we use Setting S, we take $F^h$ inside $\hat F$, so that $E^h = h(E) = N_1$ and the roots $\eta_1, \dots, \eta_d$ of $g$ lie in $\tilde\Omega$. We write $\delta = \operatorname{dist}(t, E)$ and $z = t - \eta$ for a root $\eta$ of $g$, as in Proposition 3.59.4 and Theorem 3.59.14. In the main case of Setting S we have $E = k(x, t_1)$, $t = t_2$ and $g = P(X) - t_1$ with a monic $P \in k(x)[X]$. For a subfield $L \subseteq \hat F$ that contains $K_0$ and an element $y \in \hat F$ that is transcendental over $L$, the three cases "dense", "of transcendental type and not dense" and "of algebraic type" are exclusive, and they cover all cases (Setting of Section 9.4). We say that $y$ is in the *total gap* over $L$ if $y$ is of algebraic type over $L$ and $\operatorname{dist}(y, L^{ac}) = \infty$. For a subfield $U \subseteq F^h$ that is finitely generated of transcendence degree one over $K_0$, we use the fields $N(U) = h(U)$ and $A(U)$, the states, the moves and the states good on side 1 of Section 9.7, and we write $A_1 = A(E)$. A pair $(u, v)$ of elements of $F^h$ is *good* if $v$ is transcendental over $k(x, u)$, and dense or of transcendental type over $k(x, u)$ (Section 9.7).

### The generator and the polynomial

**Proposition 9.5.1 (the generator does not matter).** In Setting S, let $t' \in F$ with $F = E(t')$. Then $t'$ is again in Setting S over $E$, with the same degree $d$. Write $t' = \mu(t)$ with $\mu(X) = (aX + b)/(cX + e)$, where $a, b, c, e \in E$ and $ae - bc \ne 0$. For each polynomial $g$ of Setting S for $t$ there is a polynomial $g'$ of Setting S for $t'$ whose roots are the elements $\mu(\eta_j)$. The condition (K) holds for $t$, $g$ and the root $\eta$ if and only if it holds for $t'$, $g'$ and the root $\mu(\eta)$.

Status: elementary. We give the proof, and we do not claim that it is new. The research notes call it Proposition N.

This statement is not in Lean.

*Proof.* The generators of $E(t)$ over $E$ are the elements $\mu(t)$ with $\mu$ as above (the theorem of Lüroth for one variable). If $c = 0$, then $\mu$ is affine. If $c \ne 0$, then $\mu(X) = a/c + (bc - ae)/(c(cX + e))$. So $\mu$ is a composition of affine maps $X \mapsto aX + b$ with $a \ne 0$ and of the inversion $X \mapsto 1/X$, and it is enough to treat these two cases. Let $(c_\rho)$ be the pCs of Setting S, with $\gamma_\rho = \nu(t - c_\rho)$. This pCs is cofinal in $\nu(t - E)$: otherwise there is $c \in E$ with $\nu(t - c) > \gamma_\rho$ for all $\rho$, and then $\nu(c - c_\rho) = \gamma_\rho$, so $c$ is a limit of $(c_\rho)$ in $E$, against Setting S. So $\gamma_\rho$ increases to $\delta$.

Affine case. Put $t' = at + b$. The sequence $(ac_\rho + b)$ is a pCs in $E$ with the limit $t'$ and the values $\gamma_\rho + \nu(a)$. An element $y$ of $E$ is a limit of it if and only if $(y - b)/a$ is a limit of $(c_\rho)$. So it has no limit in $E$. For $f \in E[X]$, the polynomial $f(aX + b)$ has the degree of $f$, and its value at $c_\rho$ is the value of $f$ at $ac_\rho + b$. So the least degree of a polynomial whose value is not eventually constant is again $d$. The polynomial $g'(X) = a^dg((X - b)/a)$ is monic of degree $d$, its value at $ac_\rho + b$ is $d\nu(a) + \nu(g(c_\rho))$, and its roots are $a\eta_j + b$. With $\eta' = a\eta + b$ we get $z' = t' - \eta' = az$ and $\eta' - \eta'_j = a(\eta - \eta_j)$. Both values move by $\nu(a)$, so (K) is kept.

Inversion. Put $t' = 1/t$. By Proposition 3.59.4, part 4, with $c = 0$, we have $\nu(\eta_j) = \nu(t) < \delta$ for each $j$. As $\gamma_\rho \to \delta$, for large $\rho$ we have $\gamma_\rho > \nu(t)$, so $\nu(c_\rho) = \nu(t)$ and
$$\nu(1/c_\rho - 1/t) = \gamma_\rho - 2\nu(t).$$
So a tail of $(1/c_\rho)$ is a pCs with the limit $t'$. Let $y \in E$ be a limit of it. Then $\nu(y - 1/c_\rho) = \gamma_\rho - 2\nu(t) > -\nu(t)$ for large $\rho$, so $\nu(y) = -\nu(t)$, and $1/y - c_\rho = c_\rho(1/c_\rho - y)/y$ has the value $\gamma_\rho$. So $1/y \in E$ is a limit of $(c_\rho)$, a contradiction. Let $f \in E[X]$ be nonzero of degree $e < d$. Then $f(1/X) = X^{-e}f^*(X)$, where $f^*$ is the reversed polynomial, nonzero of degree at most $e$. The value $\nu(f(1/c_\rho)) = -e\nu(t) + \nu(f^*(c_\rho))$ is eventually constant, by the choice of $d$. The polynomial $g$ is irreducible over $E^h$ of degree $d \ge 2$ (Proposition 3.59.4, part 3), so $g(0) \ne 0$. Put $g'(X) = X^dg(1/X)/g(0)$. It is monic of degree $d$, and $g' = \prod_j(X - 1/\eta_j)$. Its value at $1/c_\rho$ is $-d\nu(t) + \nu(g(c_\rho)) - \nu(g(0))$, which is not eventually constant. So the least degree for $t'$ is $d$, and $g'$ is a polynomial of Setting S for $t'$. With $\eta' = 1/\eta$ we get $\nu(z') = \nu((\eta - t)/(t\eta)) = \nu(z) - 2\nu(t)$ and $\nu(1/\eta - 1/\eta_j) = \nu(\eta - \eta_j) - 2\nu(t)$. Both values move by $-2\nu(t)$, so (K) is kept. $\square$

So a change of the generator of $F$ over $E$ cannot create (K). A map such as $t \mapsto t^p - t$ gives a proper subfield $E(t^p - t)$ of $F$, and it is not a change of the generator.

**Proposition 9.5.2 (an Artin-Schreier criterion for (K)).** In Setting S, let $\wp(X) = X^p - X$.

1. Let $d = p$, and let the polynomial $g$ of Setting S be $X^p - X - b$ with $b \in E$. Then $\nu(t - c) \le 0$ for each $c \in E^h$, so $\delta \le 0$. The roots of $g$ are $\eta + i$ with $i \in \mathbb{F}_p$, and (K) holds if and only if $\nu(z) > 0$. So (K) fails if and only if $\delta \le \nu(z) \le 0$.
2. Let $d = p$, and let $b_1 \in E$ be such that $g_1 = X^p - X - b_1$ has no root in $E^h$. Then $g_1$ is a polynomial of Setting S for $t$ that satisfies (K) for one of its roots if and only if $\nu(\wp(t) - b_1) > 0$.

Status: a result of this project; the proof in this section has not had an outside reading. The research notes call it Proposition AS. We do not know whether each case with $d = p$ has an element $b_1$ as in part 2.

This statement is not in Lean.

*Proof.* (1) The map $\wp$ is additive, and $\wp(i) = 0$ for $i \in \mathbb{F}_p$. So the roots of $g$ are $\eta + i$, and $\eta - (\eta + i) = -i$ has the value $0$ for $i \ne 0$. Thus (K) says $\nu(z) > 0$. Let $c \in E^h$ with $\nu(\eta - c) > 0$. Then $b - \wp(c) = \wp(\eta - c)$ has a positive value. The polynomial $X^p - X - (b - \wp(c))$ has the reduction $X^p - X$, which has $p$ simple roots in $\mathbb{F}_p$. Hensel's lemma over $E^h$ gives $p$ roots in $E^h$, and the roots of $g$ are $c$ plus these roots. So $g$ splits over $E^h$, against Proposition 3.59.4, part 3. Hence $\nu(\eta - c) \le 0$ for each $c \in E^h$. By Proposition 3.59.4, part 4, $\nu(t - c) = \nu(\eta - c) \le 0$, so $\delta \le 0$. By the same part, $\nu(z) \ge \delta$. So (K) fails if and only if $\delta \le \nu(z) \le 0$.

(2) Let $s$ be a root of $g_1$. The roots of $g_1$ are $s + i$ with $i \in \mathbb{F}_p$, and
$$\wp(t) - b_1 = \wp(t - s) = \prod_{i \in \mathbb{F}_p}(t - s - i).$$
Two factors differ by a nonzero element of $\mathbb{F}_p$, which has the value $0$. So at most one factor has a positive value. Assume that $\nu(\wp(t) - b_1) > 0$. Then exactly one factor has a positive value, and we choose $s$ so that $\nu(t - s) > 0$. The other factors have the value $0$, so $\nu(t - s) = \nu(\wp(t) - b_1)$. As in part 1, $\nu(s - c) \le 0$ for each $c \in E^h$, because $g_1$ has no root in $E^h$. We have $\nu(t - s) \ge \delta$: otherwise there is $c \in E$ with $\nu(t - c) > \nu(t - s)$, and then $\nu(s - c) = \nu(t - s) > 0$. So $\gamma_\rho < \delta \le \nu(t - s)$, and $\nu(c_\rho - s) = \gamma_\rho$. Thus $\gamma_\rho \le 0$, and as $\gamma_\rho$ increases strictly, $\gamma_\rho < 0$. Then $\nu(c_\rho - s - i) = \min(\gamma_\rho, 0) = \gamma_\rho$ for each $i$, and $\nu(g_1(c_\rho)) = p\gamma_\rho$, which increases strictly. So $g_1$ is a monic polynomial of degree $d = p$ whose value is not eventually constant, that is, a polynomial of Setting S for $t$. The root $s$ satisfies (K), because $\nu(t - s) > 0 = \nu(s - (s + i))$ for $i \ne 0$. Conversely, if $g_1$ is a polynomial of Setting S with (K) for the root $s$, then $\nu(t - s) > 0$, the other factors have the value $0$, and $\nu(\wp(t) - b_1) = \nu(t - s) > 0$. $\square$

The research notes write the value of $g_1(c_\rho)$ as $\gamma_\rho + (p - 1)\min(\gamma_\rho, 0)$. This is equal to $p\gamma_\rho$, because $\gamma_\rho < 0$.

### A root in the henselization

**Lemma 9.5.3 (the Krasner condition only puts a root in $F^h$).** In Setting S, let $\eta$ be a root of $g$ with $\eta \in F^h$, and put $z = t - \eta$ and $F' = F(\eta)$. Then:

1. $g$ is separable, and $g$ is the minimal polynomial of $\eta$ over $F$.
2. $F \subseteq F' \subseteq F^h$ and $[F' : F] = d$.
3. Parts 2, 3 and 4 of Theorem 3.59.14 hold for this $\eta$.

So in Theorem 3.59.14 the hypotheses "$g$ separable and (K)" can be replaced by "some root of $g$ lies in $F^h$".

Status: a result of this project; the proof in this section has not had an outside reading. The research notes call it Lemma K'. We do not know whether the condition "a root of $g$ lies in $F^h$" is strictly weaker than (K).

This statement is not in Lean.

*Proof.* (1) The extension $F^h/F$ is separable algebraic, so $\eta$ is separable over $F$. Let $f$ be its minimal polynomial over $F$. Then $f$ divides $g$, so its coefficients are algebraic over $E$, and they lie in $F = E(t)$. The field $E$ is algebraically closed in $E(t)$ (proof of Theorem 3.59.14, part 3), so $f \in E[X]$. The polynomial $g$ is irreducible over $E^h$ (Proposition 3.59.4, part 3), hence over $E$, so $f = g$. Thus $g$ is separable. (2) follows from part 1. (3) The proofs of parts 2, 3 and 4 of Theorem 3.59.14 use (K) only through part 1 of that theorem, that is, through $\eta \in F^h$. Part 2 is Theorem 3.58.7 over $E(\eta)$, part 3 is the algebraic closedness of $E$ in $E(t)$, and part 4 uses $t_1 = P(\eta)$ and $E(\eta) \subseteq F' \subseteq F^h$. $\square$

**Lemma 9.5.4 (separable elements of the completion).** Let $(K, \nu)$ be a henselian valued field of rank one, with completion $\hat K$. If $b \in \hat K$ is separable algebraic over $K$, then $b \in K$.

Status: elementary. We give the proof, and we do not claim that it is new. The separability is needed (Example 9.5.25).

This statement is not in Lean.

*Proof.* The field $K$ is henselian, so $\nu$ has a unique extension to $K(b)$, and it is the one of $\hat K$. Let $b' \ne b$ run over the finitely many conjugates of $b$ over $K$. The field $K$ is dense in $\hat K$, so there is $c \in K$ with $\nu(b - c) > \nu(b - b')$ for each $b'$. Krasner's lemma (Theorem 4.2.9) over $K$, with $\alpha = b$, gives $b \in K$. $\square$

**Proposition 9.5.5 (a root of $g$ in the henselization).** In Setting S, let $g$ be separable.

1. Some root $\eta_j$ lies in $F^h$ if and only if some root $\eta_j$ lies in $\hat F$, that is, $\operatorname{dist}(\eta_j, F) = \infty$.
2. $E^h(\eta)/E^h$ is a proper immediate separable extension of degree $d = p^e \ge p$. So $E^h$ is not algebraically maximal. This holds also when no root of $g$ lies in $F^h$.
3. Assume the main case. If some root $\eta_j$ lies in $F^h$, then $[A_1 : N_1] \ge d$, and no good pair $(u, v)$ with $F \subseteq h(k(x, u, v))$ has $u \in E$.

Status: a result of this project; the proof in this section has not had an outside reading. Part 2 is Proposition 3.59.4, parts 3, 5 and 6. Whether a polynomial of Setting S with a root in $F^h$ always exists in cell 4 is open (Question 9.7.6).

This statement is not in Lean.

*Proof.* (1) We have $F^h \subseteq \hat F$, and $\hat F$ is the completion of $F^h$. Conversely, let $\eta_j \in \hat F$. It is separable algebraic over $E^h \subseteq F^h$, so Lemma 9.5.4 with $K = F^h$ gives $\eta_j \in F^h$. (2) By Proposition 3.59.4, parts 3, 5 and 6, $g$ is irreducible over $E^h$ of degree $d = p^e$ with $e \ge 1$, and $E^h(\eta)/E^h$ is immediate. The root $\eta$ is separable over $E^h$, because $g$ is separable. (3) The field $E^h(\eta_j)$ lies in $F^h$, it is algebraic over $E$, and it has the degree $d$ over $E^h = N_1$. So $[A_1 : N_1] \ge d$. Let $(u, v)$ be a good pair with $F \subseteq h(k(x, u, v))$ and $u \in E$. Then $h(k(x, u, v)) = F^h$, and $F^h$ is algebraic over $k(x, u, v)$, so $x, u, v$ are algebraically independent. So $u \in E \setminus K_0$, and $E$ is algebraic over $k(x, u)$, by the transcendence degree. Thus $A(k(x, u)) = A_1$ contains $\eta_j$. Theorem 9.4.10, part A4 or part B, with $H = F^h$, $B = k(x, u)$ and $\eta = v$, shows that $h(k(x, u))$ is relatively algebraically closed in $F^h$. So $A(k(x, u)) = h(k(x, u)) \subseteq h(E) = N_1$, and $\eta_j \in N_1$. This contradicts part 2. $\square$

By Proposition 3.59.4, part 4, $\nu(t - \eta_j) \ge \delta$ for each $j$, while $\operatorname{dist}(t, E) = \delta$. So the question of part 1 is this. The root $\eta_j$ is at least as close to $t$ as each element of $E$. Can elements of $F = E(t)$ approximate it as well as we like? With part 2: does the immediate extension $E^h(\eta)$, which always exists, lie inside $F^h$?

### Two descents in the smallest open case and a family

The next two statements use the data of Question 3.59.23: $p = 2$, $t_1 = \vartheta^2 + \vartheta$, $z \in H$ transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$ and not in the closure of $K_0(\vartheta)$, $t_2 = \vartheta + z$ and $\zeta = z^2 + z$. In characteristic $2$ we have $\zeta = t_1 + t_2^2 + t_2$, so $\zeta \in F$. The polynomial $g = X^2 + X + t_1$ is separable, because $g' = 1$. Its roots are $\vartheta$ and $\vartheta + 1$, and $\nu(z) > 0 = \nu(1)$, so (K) holds, and $\vartheta \in F^h$ by Theorem 3.59.14, part 1. In characteristic $2$, $g = P(X) - t_1$ with $P = X^2 + X$, so the main case holds.

**Proposition 9.5.6 (the descent over $K_0(t_2)$).** Keep the data of Question 3.59.23, and assume that $z$ is of transcendental type over $K_0(\vartheta)$. If $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) < \infty$, then M($F$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Corollary 9.4.9. The research notes call it Proposition (iii).

This statement is not in Lean.

*Proof.* By the remarks above, $g$ is separable, (K) holds and the main case holds. The element $z = t_2 - \vartheta$ is of transcendental type over $k(x, \vartheta) = K_0(\vartheta)$. Corollary 9.4.9 with $B = K_0(t_2)$ and $\eta = \vartheta$ gives M($F$). $\square$

Proposition 9.5.6 adds a new case only when $\vartheta$ is of algebraic type over $K_0(t_2)$. Indeed, if $\vartheta$ is dense or of transcendental type over $K_0(t_2)$, then Corollary 9.4.8, part 2, applies, because $t_1 = \vartheta^2 + \vartheta$ gives $F \subseteq K_0(t_2)(\vartheta)$, and by Proposition 9.4.13 this case is already in Corollary 3.59.11.

**Proposition 9.5.7 (the descent over $K_0(\zeta)$).** Keep the data of Question 3.59.23, and assume that $z$ is of transcendental type over $K_0(\vartheta)$. If $\operatorname{dist}(\vartheta, K_0(z)^{ac}) < \infty$, then M($F$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Proposition 3.59.22 (Step 2) and Theorem 3.47.2. The research notes call it Proposition (iv).

This statement is not in Lean.

*Proof.* Put $B = K_0(\zeta) \subseteq F$ and $\eta = \vartheta \in F^h$. The element $z$ is a root of $X^2 + X - \zeta$, whose other root is $z + 1$, and $\nu(z - 0) > 0 = \nu(z - (z + 1))$. Krasner's lemma over $h(B)$ with the element $0$ gives $z \in h(B)$ (Step 2 of the proof of Proposition 3.59.22). So $t_2 = \vartheta + z$ and $t_1 = \vartheta^2 + \vartheta$ lie in $h(B(\vartheta))$, and $F \subseteq h(B(\vartheta))$. The field $K_0(\vartheta) \subseteq F^h$ is immediate over $K_0$, and $\vartheta$ is transcendental over $K_0$. So M($K_0(\vartheta)$) holds by Theorem 3.47.2, part 3, as in Proposition 9.3.2 with $\vartheta$ in the place of $t_1$. The element $\zeta = R(z)$ with $R = X^2 + X$ is of transcendental type over $K_0(\vartheta)$, by Lemma 9.4.7. By Lemma 3.58.4, part 2, it is a limit of a pCs in $K_0(\vartheta)$ of transcendental type, and Theorem 3.58.7 in the valued function field $K_0(\vartheta, \zeta) = B(\vartheta)$ gives M($B(\vartheta)$). The element $z$ is algebraic over $B$, and $\zeta \in K_0(z)$, so $B^{ac} = K_0(z)^{ac}$, and $\operatorname{dist}(\vartheta, B^{ac}) < \infty$. Theorem 9.4.6 gives M($F$). $\square$

Proposition 9.5.7 adds a new case only when $\vartheta$ is of algebraic type over $K_0(z)$. If $\vartheta$ is dense or of transcendental type over $K_0(z)$, then Proposition 3.59.22 applies. That case is Proposition 9.4.15, that is, Corollary 3.59.11 with the pair $(\zeta, t_2)$. When $\vartheta$ is of transcendental type and not dense over $K_0(z)$, it is also Corollary 9.4.8, part 1, with $B = K_0(\zeta)$, because the type over $K_0(z)$ is the type over $K_0(\zeta)$ (proof of Proposition 9.4.15).

**Proposition 9.5.8 (descents from the field of condition H2).** Assume the data of Target T5 and Setting S in the main case. Let $\eta \in F^h$ be a root of $g = P(X) - t_1$, put $z = t_2 - \eta$, and assume that $z$ is dense or of transcendental type over $K_0(\eta)$.

1. $F^h = h(K_0(\eta, z))$. Each $r \in F \setminus E$ is transcendental over $K_0(\eta)$ and of transcendental type over $K_0(\eta)$, and it is dense over $K_0(\eta)$ if and only if $z$ is. M($K_0(\eta, r)$) holds.
2. For $r \in F \setminus E$ the following are equivalent: $z \in h(K_0(\eta, r))$; $F \subseteq h(K_0(\eta, r))$; $h(K_0(\eta, r)) = F^h$.
3. Let $r \in F \setminus E$ satisfy part 2. If $\operatorname{dist}(\eta, K_0(r)^{ac}) < \infty$, or $\eta$ lies in the closure of $K_0(r)$, then M($F$) holds.
4. Let $r$ be as in part 3. If $\eta$ is dense or of transcendental type over $K_0(r)$, then part 3 applies. So the only case left for such an $r$ is the total gap: $\eta$ of algebraic type over $K_0(r)$ with $\operatorname{dist}(\eta, K_0(r)^{ac}) = \infty$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorems 3.57.5, 3.58.7 and 3.59.14. The research notes call it Proposition R.

This statement is not in Lean.

*Proof.* By Lemma 9.5.3, $g$ is separable, and Theorem 3.59.14, parts 2 to 4, hold for $\eta$. Part 4 gives $E(\eta) = K_0(\eta)$ and M($K_0(\eta)$).

(1) The field $F' = E(\eta)(t_2) = K_0(\eta, z)$ satisfies $F \subseteq F' \subseteq F^h$, so $h(F') = F^h$ (Lemma 3.52.1, part 2). Let $r \in F \setminus E$. The field $E$ is algebraically closed in $F$, so $r$ is transcendental over $E$, hence over $K_0(\eta)$, which is algebraic over $E$. So $r \notin h(K_0(\eta))$. Theorem 9.4.10 with $H = F^h$, $B = K_0(\eta)$, the element $z$ in the place of $\eta$, and $w = r$ gives the type of $r$. Theorem 3.58.7, with Remark 3.58.8 in the dense case, applied in the valued function field $K_0(\eta, r)$, gives M($K_0(\eta, r)$).

(2) If $z \in h(K_0(\eta, r))$, then $t_2 = \eta + z$ and $t_1 = P(\eta)$ lie in it, so $F$ does. If $F \subseteq h(K_0(\eta, r)) \subseteq F^h$, then $F^h = h(F) \subseteq h(K_0(\eta, r))$. If $h(K_0(\eta, r)) = F^h$, then $z \in F^h$ lies in it.

(3) Put $B = K_0(r) \subseteq F$. Then $\eta \in F^h$, $F \subseteq h(B(\eta))$ by part 2, and M($B(\eta)$) holds by part 1. If $\operatorname{dist}(\eta, B^{ac}) < \infty$, Theorem 9.4.6 gives M($F$). If $\eta \in \bar B$, then $\bar B$ is complete and henselian and contains $B(\eta)$, so it contains $h(B(\eta)) \supseteq F$ (Lemma 3.57.1, parts 1 and 3). The element $r \in F$ is transcendental over $K_0$, and $K_0(r)/K_0$ is immediate (Lemma 9.1.2, part 4). Theorem 3.57.5 with $t_1 := r$ and $s = 2$, and Corollary 3.57.6, give M($F$).

(4) The field $K_0(\eta, r)$ has the transcendence degree $m + 2$, because it contains $t_1 = P(\eta)$ and $r$ is transcendental over $K_0(\eta)$. So $\eta$ is transcendental over $B = K_0(r)$. If $\eta$ is of transcendental type and not dense over $B$, then $\operatorname{dist}(\eta, B^{ac}) = \operatorname{dist}(\eta, B) < \infty$ by Lemma 9.4.1. If $\eta$ is dense, it lies in $\bar B$. As $K_0 \subseteq B$ and $\eta \in F^h$, the only other case is the algebraic type, and there part 3 applies unless $\operatorname{dist}(\eta, B^{ac}) = \infty$. $\square$

Two members of the family are known. The element $r = t_2$ always satisfies part 2, because $z = t_2 - \eta$. For it, part 3 is Corollary 9.4.9, and in Test 2 it is Proposition 9.5.6. In Test 2 the element $r = \zeta$ satisfies part 2 by Krasner (proof of Proposition 9.5.7). For it, part 3 is Proposition 9.5.7 together with Proposition 3.59.22. The next statement gives a family of further members in Test 2.

**Proposition 9.5.9 (the family $r_\varphi$).** Keep the data of Question 3.59.23. Let $\mathcal{O}$ be the valuation ring of $K_0$, and let $\varphi = \sum_i\varphi_iX^i \in \mathcal{O}[X]$ with $\bar\varphi_1 \ne 1$, where $\bar\varphi_1$ is the residue of $\varphi_1$. Put $r_\varphi = t_2 + \varphi(\zeta) \in F$. Then $r_\varphi$ is transcendental over $K_0(\vartheta)$, so $r_\varphi \in F \setminus E$, and $z \in h(K_0(\vartheta, r_\varphi))$. So if $z$ is dense or of transcendental type over $K_0(\vartheta)$, then Proposition 9.5.8, part 3, applies to $r = r_\varphi$.

Status: a result of this project; the proof in this section has not had an outside reading. The proof does not use the type of $z$. For $\varphi = 0$ we get $r_0 = t_2$. The hypothesis $\bar\varphi_1 \ne 1$ is needed (Example 9.5.24).

This statement is not in Lean.

*Proof.* Put $M = h(K_0(\vartheta, r_\varphi)) \subseteq F^h$ and $c_0 = r_\varphi - \vartheta - \varphi_0 \in K_0(\vartheta, r_\varphi)$. As $t_2 = \vartheta + z$ and $\zeta = z^2 + z$,
$$c_0 = z + \sum_{i \ge 1}\varphi_i\zeta^i.$$
We have $\nu(z) > 0$, so $\nu(\zeta) = \nu(z) > 0$, and $\nu(\varphi_i) \ge 0$. So $\nu(c_0) > 0$. Put
$$N(Z) = Z + \sum_{i \ge 1}\varphi_i(Z^2 + Z)^i - c_0 \in \mathcal{O}_M[Z].$$
Then $N(z) = 0$. The constant term $-c_0$ has a positive value. The coefficient of $Z$ is $1 + \varphi_1$, and it has the value $0$, because $\bar\varphi_1 \ne 1$ in characteristic $2$. All coefficients have a value at least $0$. The reduction of $N$ has the simple root $0$, so Hensel's lemma in the henselian field $M$ gives a root $z^* \in M$ with $\nu(z^*) > 0$. The Newton polygon of $N$ has the vertices $(0, \nu(c_0))$ and $(1, 0)$, and every other point lies on or above the horizontal axis. So it has exactly one segment of negative slope, of length one, and $N$ has exactly one root of positive value in $\tilde\Omega$, counted with multiplicity. Both $z$ and $z^*$ are such roots, so $z = z^* \in M$. Finally $z$ is algebraic over $K_0(\vartheta, r_\varphi)$ and transcendental over $K_0(\vartheta)$. So $r_\varphi$ is transcendental over $K_0(\vartheta)$, which contains $E$, and $r_\varphi \notin E$. $\square$

### Cell 3 and the statement SLE

**Theorem 9.5.10 (SLE is equivalent to SLE$_F$).** Assume the data of Target T5. The following are equivalent.

- (SLE) There are $u \in F$ and $v \in F^h$ with $F \subseteq h(k(x, u, v))$, with $v$ dense or of transcendental type over $k(x, u)$, and with $\operatorname{dist}(v, k(x, u)^{ac}) < \infty$ if $v \notin F$.
- (SLE$_F$) There are $u, v \in F$ with $F \subseteq h(k(x, u, v))$ and $v$ dense or of transcendental type over $k(x, u)$.

In (SLE) the distance condition holds automatically when $v$ is not dense, by Lemma 9.4.1. Each of the two statements gives M($F$), and each contains cell 3.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Proposition 9.4.14, Theorem 3.47.2 and Proposition 3.59.25. Statement (SLE$_F$) is the hypothesis of Proposition 9.7.1.

This statement is not in Lean.

*Proof.* (SLE$_F$) gives (SLE) with the same $u$ and $v$. Assume (SLE) with $v \notin F$, and put $B = k(x, u) \subseteq F$. The field $F$ is algebraic over $k(x, u, v)$, so $x, u, v$ are algebraically independent. If $v$ were dense over $B$, then $\operatorname{dist}(v, B^{ac}) \ge \operatorname{dist}(v, B) = \infty$, against the distance condition. So $v$ is of transcendental type and not dense over $B$. Proposition 9.4.14 with $\eta = v$ gives $v' \in F$ with the approximation type of $v$ over $B$ and with $h(B(v')) = h(B(v)) \supseteq F$. This part of Proposition 9.4.14 does not use M($B$). So $(u, v')$ satisfies (SLE$_F$).

Now assume (SLE$_F$). The element $u$ is transcendental over $K_0$, and $K_0(u)/K_0$ is immediate (Lemma 9.1.2, part 4). So M($k(x, u)$) holds by Theorem 3.47.2, part 3, as in Proposition 9.3.2. If $v$ is not dense over $k(x, u)$, Lemma 3.58.4, part 2, gives a pCs in $k(x, u)$ of transcendental type with the limit $v$. Proposition 3.59.25 with $L = k(x, u)$ and $y = v$ gives M($F$). This is the proof of Proposition 9.7.1. Cell 3 is the case $F = k(x, u, v)$ with $u, v \in F$, and it lies in (SLE$_F$). $\square$

(SLE$_F$) is a priori larger than cell 3: it does not ask that $u$ and $v$ generate $F$ over $K_0$, only that $F \subseteq h(k(x, u, v))$.

### The tower and the relative degrees

In cell 4, the proof of Section 3.59 exchanges the two sides: Theorem 3.59.14 moves the base from $E$ to $E(\eta)$, and if the type of the new generator is again algebraic, one starts again from the other side. Lemma 9.7.3 states the facts on this tower that we use. A move on side 1 keeps $A(U)$, and $N(U(\eta)) = N(U)(\eta)$ is a proper immediate extension of $N(U)$ of degree a power of $p$. A tower stops if the degrees $[A(U_0) : N(U_0)]$ and $[A(V_0) : N(V_0)]$ are finite. A state good on side 1 has $A(U) = N(U)$. A good state needs the literal form $U = k(x, u)$ and $V = k(x, v)$. So the statements below say nothing on a descent whose base is not of this form.

**Proposition 9.5.11 (the relative degree can be infinite).** Let $x$, $t_1$ and the valuation of $E = k(x, t_1)$ be as in Definition 9.1.1, parts 1 to 3, with $\lambda_1 < \infty$, and let $N_1$ be a henselization of $E$. Assume (IT'): $N_1$ has an infinite strictly increasing chain $N_1 = K^{(0)} \subsetneq K^{(1)} \subsetneq \cdots$ of finite separable immediate extensions inside an algebraic closure of $N_1$. Then there is an element $t$ of the completion of this algebraic closure such that, for $F = E(t)$ with the restricted valuation:

1. $t$ is transcendental over $E$, the data $x$, $t_1$, $t_2 := t$ are data of Target T5 with $\lambda_2 < \infty$, $t$ is of algebraic type over $E$, so Setting S holds, and $\operatorname{dist}(t, K_0) < \infty$.
2. $A_1 \supseteq \bigcup_nK^{(n)}$, so $[A_1 : N_1] = \infty$.
3. No state $(U, V)$ with $U$ algebraic over $E$ is good on side 1.

Status: conditional on (IT'). The proof is a result of this project; the proof in this section has not had an outside reading. No hypothesis on the cardinality of $k$ is needed. We do not claim that this field $F$ lies in cell 4: we did not exclude a good pair inside $F$.

This statement is not in Lean.

*Proof.* Put $K = N_1$, a henselian field, and give its algebraic closure and the completion $C$ of this closure the unique extension of $\nu$. The field $C$ is complete, hence henselian, and henselizations inside $C$ agree with those inside each henselian subfield (Lemma 3.52.1, part 1, and Lemma 3.57.1, part 3). For $a$ separable algebraic over $K$, let $\kappa(a)$ be the largest value $\nu(a - a')$ over the conjugates $a' \ne a$ of $a$ over $K$, and put $\kappa(a) = -\infty$ if $a \in K$. By Krasner's lemma (Theorem 4.2.9), $\nu(a - c) \le \kappa(a)$ for each $c \in K$ when $a \notin K$.

Construction. Choose $y \in \{x_1, x_1^{-1}\}$ with $\nu(y) > 0$. Take $a_1$ with $K(a_1) = K^{(1)}$. Given $a_n$ with $K(a_n) = K^{(n)}$, take $b_n$ with $K^{(n + 1)} = K^{(n)}(b_n)$. For all $c \in K$ outside a finite set, $K(a_n + cb_n) = K(a_n, b_n) = K^{(n + 1)}$, by the proof of the primitive element theorem for separable extensions. The set $\{\alpha y^N : \alpha \in k^\times\}$ is infinite for each $N$, because $k$ is algebraically closed. So we can choose $c_n = \alpha y^N$ outside the finite set, with $N$ so large that
$$\nu(c_nb_n) > \max\big(n, \kappa(a_1), \dots, \kappa(a_n), \nu(c_{n - 1}b_{n - 1})\big).$$
Put $a_{n + 1} = a_n + c_nb_n$. The values $\nu(a_{n + 1} - a_n)$ increase strictly to $\infty$. So $(a_n)$ has a limit $t \in C$, and $\nu(t - a_n) = \nu(a_{n + 1} - a_n) > \kappa(a_n)$ for each $n$.

Transcendence. Assume that $t$ is algebraic over $K$. Then $K(t)$ is finite over $K$, so it is henselian. Fix $n$. The element $a_n$ is separable over $K(t)$, and its conjugates over $K(t)$ are among its conjugates over $K$. So $\nu(t - a_n) > \kappa(a_n) \ge \nu(a_n - a')$ for each conjugate $a' \ne a_n$ over $K(t)$. Krasner's lemma over $K(t)$ with the element $t$ of $K(t)$ gives $a_n \in K(t)$. So $K^{(n)} \subseteq K(t)$ for each $n$, and $[K(t) : K] = \infty$, a contradiction. So $t$ is transcendental over $K$, hence over $E$.

(1) The field $F = k(x, t_1, t)$ lies in the completion of $K^{(\infty)} = \bigcup_nK^{(n)}$, which is immediate over $K$, hence over $K_0$. So $F/K_0$ and $F/E$ are immediate, and these are data of Target T5. For $c \in K$ we have $\nu(a_1 - c) \le \kappa(a_1) < \nu(t - a_1)$, so $\nu(t - c) = \nu(a_1 - c)$. So $t$ has the approximation type of $a_1$ over $K$ (Definition 3.58.2), and $\operatorname{dist}(t, K_0) \le \operatorname{dist}(t, E) \le \kappa(a_1) < \infty$. The element $a_1$ is not in $K$, and $K(a_1)/K$ is immediate, so $\nu(a_1 - K)$ has no largest element (Setting of Section 9.4). Let $(c_\rho)$ be a pCs in $K$ with the limit $a_1$, cofinal in $\nu(a_1 - K)$, and let $f$ be the minimal polynomial of $a_1$ over $K$. Then $\nu(f(c_\rho)) = \sum_{a'}\nu(c_\rho - a')$ over the roots $a'$ of $f$. Each term is eventually nondecreasing, and the term for $a' = a_1$ increases strictly. So the type of $a_1$, hence of $t$, over $K = E^h$ is algebraic, and by Lemma 3.58.5, parts 1 and 2, it is algebraic over $E$, with $\nu(t - E) = \nu(t - K)$ without a largest element. A cofinal pCs in $E$ with the limit $t$ has no limit in $E$, and Setting S holds.

(2) The field $F^h$ contains $K$ and $t$, so it contains $H = h(K(t))$. The conjugates of $a_n$ over $H$ are among its conjugates over $K$, and $\nu(t - a_n) > \kappa(a_n)$. Krasner's lemma over $H$ gives $a_n \in H$. So $K^{(n)} = K(a_n) \subseteq F^h$, and these elements are algebraic over $E$. Thus $\bigcup_nK^{(n)} \subseteq A_1$.

(3) Let $U \subseteq F^h$ be finitely generated over $K_0$ and algebraic over $E$. Then $A(U) = A_1$ (Lemma 9.7.3, part 1). The field $U$ need not contain $E$, so $N(U)$ need not contain $N_1$. But the field $N_1(U)$ is finite over $N_1$, so it is henselian, and it contains $U$. So $N(U)N_1 \subseteq N_1(U)$, which is finite over $N_1$. If $A(U) = N(U)$, then $A_1 = N(U) \subseteq N_1(U)$ is finite over $N_1$, against part 2. So $A(U) \ne N(U)$, and Lemma 9.7.3, part 4, shows that no state $(U, V)$ is good on side 1. $\square$

**Proposition 9.5.12 (the finiteness is a property of the base).** Let $U \subseteq F^h$ be finitely generated of transcendence degree one over $K_0$.

1. If $[A(U) : N(U)] = \infty$, then $N(U)$ has an infinite immediate algebraic extension, namely $A(U)$.
2. Let $U = k(x, u)$, with $u$ transcendental over $K_0$, $K_0(u)/K_0$ immediate and $\operatorname{dist}(u, K_0) < \infty$. If $N(U)$ has an infinite strictly increasing chain of finite separable immediate extensions, then there are data $F' = k(x, u, t)$ of Target T5 in Setting S over $k(x, u)$ with $[A(U) : N(U)] = \infty$, computed in $F'^h$.

Status: a result of this project; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $A(U)$ lies in $F^h$, which is immediate over $K_0 \subseteq N(U)$. So $A(U)/N(U)$ is immediate and algebraic. (2) This is Proposition 9.5.11 with $u$ in the place of $t_1$. $\square$

So the finiteness question (FIN) of Question 9.7.4 cannot fail for reasons outside the base field. When $F^h = h(B(\eta))$ for a base $B$ and an element $\eta$ transcendental over $B$, the field $A(B)$ is the implicit constant field of $B(\eta)/B$ in the sense of [Du].

**Proposition 9.5.13 (the non-maximality statement gives (IT')).** Let $x$, $t_1$ and $E$ be as in Proposition 9.5.11, with $\lambda_1 < \infty$. Assume (NAM): for each $V$ transcendental over $K_0$ with $K_0(V)/K_0$ immediate and $\operatorname{dist}(V, K_0) < \infty$, the field $h(k(x, V))$ has a proper finite separable immediate extension. Then (IT') holds for $N_1$.

Status: conditional on (NAM), which is open (Question 9.7.4, part 2). The proof is a result of this project with the cited input of Theorem 4.1.2; the proof in this section has not had an outside reading. The first step of the chain holds in every Setting S with $g$ separable, by Proposition 9.5.5, part 2.

This statement is not in Lean.

*Proof.* By Lemma 3.57.3, part 2, $m \ge 2$. Work in an algebraic closure of $N_1$ with the unique extension of $\nu$. Put $K^{(0)} = N_1$. Let $K^{(n)}$ be a finite separable immediate extension of $N_1$, and write $K^{(n)} = N_1(a)$ with $a$ separable. Put $F_n = E(a)$. It is a finite separable extension of $E = k(x, t_1)$, and it is immediate over $E$. The field $N_1(a)$ is henselian, it contains $F_n$, and it lies in the henselization of $F_n$. So $K^{(n)} = h(F_n)$. Theorem 4.1.2 with $t := t_1$ and $F := F_n$ gives $V$ in a henselization $F_n^h$, transcendental over $k(x)$, with $F_n^h = k(x, V)^h$ and $\operatorname{dist}(V, k(x)) < \infty$. Let $\varphi \colon F_n^h \to K^{(n)}$ be the unique valued $F_n$-isomorphism (uniqueness of the henselization, fact (a) of Section 3.45), and put $V' = \varphi(V)$. By Lemma 3.52.1, part 3, $K^{(n)} = h(k(x, V'))$. The map $\varphi$ keeps $\nu$ and fixes $k(x)$, so $\operatorname{dist}(V', K_0) < \infty$, and $V'$ is transcendental over $K_0$. The field $K_0(V')$ lies in $K^{(n)}$, so it is immediate over $K_0$. (NAM) gives a proper finite separable immediate extension of $K^{(n)}$. It embeds over $K^{(n)}$ into the algebraic closure, and we call its image $K^{(n + 1)}$. It is finite separable immediate over $N_1$. By induction we get the chain of (IT'). $\square$

### The gap

Let $B \subseteq F$ be a base, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. Theorem 9.4.6 needs $\operatorname{dist}(\eta, B^{ac}) < \infty$. The *gap* is the case $\operatorname{dist}(\eta, B) < \operatorname{dist}(\eta, B^{ac}) = \infty$.

**Lemma 9.5.14 (the gap is separable).** Let $B$ be a field with a valuation of rank one that is nontrivial on $B$, and let $\eta$ be transcendental over $B$ in a valued field extension, with an extension of $\nu$ to $B^{ac}(\eta)$. Then $\operatorname{dist}(\eta, B^{ac}) = \operatorname{dist}(\eta, B^{sep})$.

Status: a result of this project; the proof in this section has not had an outside reading. The research notes call it Lemma G. The hypothesis that $\nu$ is nontrivial on $B$ is needed (see below).

This statement is not in Lean.

*Proof.* The inequality $\ge$ holds because $B^{sep} \subseteq B^{ac}$. Let $a \in B^{ac}$ with $a \ne 0$, and let $q = p^e$ with $a^q \in B^{sep}$. The valuation is nontrivial on $B$, so there are $c \in B$ with $\nu(c) > (q - 1)\nu(a)$ and with $\nu(c)$ as large as we like. Put $Q(X) = X^q - cX - a^q \in B^{sep}[X]$. Then $Q' = -c \ne 0$, so $Q$ is separable, and its roots lie in $B^{sep}$. The Newton polygon of $Q$ has the vertices $(0, q\nu(a))$ and $(q, 0)$, and the point $(1, \nu(c))$ lies above the segment between them, because $\nu(c) > (q - 1)\nu(a)$. So each root $r$ has $\nu(r) = \nu(a)$. From $(r - a)^q = r^q - a^q = cr$ we get $\nu(r - a) = (\nu(c) + \nu(a))/q$, and this is as large as we like. The element $\eta$ is transcendental, so $\nu(\eta - a) < \infty$. Choose $c$ with $\nu(r - a) > \nu(\eta - a)$. Then $\nu(\eta - r) \ge \nu(\eta - a)$. $\square$

The hypothesis is needed. Let $B = k(s)$ with the trivial valuation, let $y$ be transcendental over $B^{ac}$, and give $B^{ac}(y)$ the $y$-adic valuation that is trivial on $B^{ac}$, with $\nu(y) = 1$. Put $\eta = s^{1/p} + y$. Then $\nu(\eta - s^{1/p}) = 1$. For $r \in B^{sep}$ we have $r \ne s^{1/p}$, so $\nu(r - s^{1/p}) = 0$ and $\nu(\eta - r) = 0$. So $\operatorname{dist}(\eta, B^{ac}) = 1 > 0 = \operatorname{dist}(\eta, B^{sep})$.

What the gap means. Let $B$ contain $K_0$, let $\eta \in F^h$ be transcendental over $B$, and let $\lambda = \operatorname{dist}(\eta, B) < \operatorname{dist}(\eta, B^{ac})$. By Lemma 3.58.5, part 1, $\nu(\eta - h(B)) = \nu(\eta - B)$, so $\operatorname{dist}(\eta, h(B)) = \lambda$. By Lemma 9.5.14 there is $a \in B^{sep}$ with $\nu(\eta - a) > \lambda$. Then $\nu(a - c) = \nu(\eta - c)$ for each $c \in h(B)$. So $a \notin h(B)$, and $\nu(a - h(B))$ has no largest element, because $\nu(\eta - B)$ has none. A pCs in $h(B)$ with the limit $a$, cofinal in $\nu(a - h(B))$, has no limit in $h(B)$, and it is of algebraic type, by the argument of part 1 of the proof of Proposition 9.5.11. By the theorem of Kaplansky [Kap42], $h(B)$ has a proper immediate algebraic extension. So the gap needs a base $h(B)$ that is not algebraically maximal. This gives no contradiction: by Proposition 9.5.5, part 2, the base $E^h$ of each Setting S with $g$ separable is not algebraically maximal.

**Proposition 9.5.15 (approximation data do not exclude the gap).** In Setting S, assume that $\hat E$ contains an element $y$ that is transcendental over $E$. Put $\eta' = \eta + y \in \tilde\Omega$. Then:

1. $E(\eta')/E$ is immediate, and $\eta'$ is transcendental over $E$.
2. $\nu(\eta' - E) = \nu(t - E)$. So $\operatorname{dist}(\eta', E) = \delta < \infty$, and the set has no largest element.
3. $\eta'$ is of algebraic type over $E$.
4. $\operatorname{dist}(\eta', E^{ac}) = \infty$.

Status: a result of this project; the proof in this section has not had an outside reading. The research notes call it Proposition GE. In Test 2 such an element $y$ exists in $k[[u_1]]$, because $k((u_1))$ lies in the closure of $K_0$ and has an infinite transcendence degree over $k(u_1)$.

This statement is not in Lean.

*Proof.* (1) The element $\eta'$ lies in the closure of $E^h(\eta)$ in the completion of $\tilde\Omega$, which is immediate over $E^h(\eta)$, hence over $E$ (Proposition 3.59.4, part 5). The element $\eta$ is algebraic and $y$ is transcendental over $E$, so $\eta'$ is transcendental over $E$. (2) Take $y_n \in E$ with $\nu(y - y_n) \to \infty$. Let $c \in E$, and let $n$ be so large that $\nu(y - y_n) > \delta$. Then $\eta' - c = (\eta - (c - y_n)) + (y - y_n)$, and $\nu(\eta - (c - y_n)) = \nu(t - (c - y_n)) < \delta$ by Proposition 3.59.4, part 4. So $\nu(\eta' - c) = \nu(t - (c - y_n))$. As $c$ runs over $E$, so does $c - y_n$. (3) Fix $n$ with $\nu(y - y_n) > \delta$. The sequence $(c_\rho + y_n)$ is a pCs in $E$ with the limit $\eta'$ and the values $\gamma_\rho$, by part 2. The polynomial $g(X - y_n) \in E[X]$ has the value $\nu(g(c_\rho)) = d\gamma_\rho$ at $c_\rho + y_n$, and this is not eventually constant. (4) The element $\eta + y_n$ lies in $E^{ac}$, and $\nu(\eta' - \eta - y_n) = \nu(y - y_n) \to \infty$. $\square$

So elements at a finite distance from $E$, of algebraic type and in the closure of $E^{ac}$ exist. The data "type and distance over the base" cannot exclude the gap. A proof that excludes it must use the condition $F \subseteq h(B(\eta))$ or the special form of $F$.

**Theorem 9.5.16 (an intrinsic test for the harmless gap).** Assume the data of Target T5. Let $u \in F^h$ be transcendental over $K_0$ with $\operatorname{dist}(u, K_0) < \infty$, so that $m \ge 2$ (Lemma 3.57.3, part 2). Put $B = k(x, u)$ and $N = h(B)$, and let $\hat N$ be the closure of $N$ in $\hat F$. The following are equivalent.

- (i) There is $a \in F^h$, separable algebraic over $B$, such that $F$ lies in the closure of $h(B(a))$.
- (ii) $F$ is separable algebraic over $\hat N$: each element of $F$ is separable algebraic over $\hat N$.

If they hold, then M($F$) holds. If $\eta \in F^h$ and $F \subseteq h(B(\eta))$, then (ii) holds if and only if $\eta$ is separable algebraic over $\hat N$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorems 4.1.2 and 3.57.5, Corollary 3.57.6 and Theorem 4.2.9. The research notes call it Theorem 2.1 of the third round, stated there for $u \in F$. The proof uses only $u \in F^h$.

This statement is not in Lean.

*Proof.* All fields here lie in $\hat F$, so the compositum $\hat N(F)$ is defined. A finite extension of the complete field $\hat N$ of rank one is complete. So for $a \in F^h$ algebraic over $N$, the field $\hat N(a)$ is complete, hence closed in $\hat F$. It contains $N(a)$ as a dense subfield, because $N$ is dense in $\hat N$. So the closure of $N(a)$ is $\hat N(a)$.

(i) implies (ii). The field $N(a)$ is finite over the henselian field $N$, so it is henselian, and it contains $B(a)$. It lies in $h(B(a))$, because $h(B(a))$ contains $N$ and $a$. So $h(B(a)) = N(a)$, and its closure is $\hat N(a)$. The element $a$ is separable over $N$, hence over $\hat N$. So $\hat N(a)$ is separable algebraic over $\hat N$, and it contains $F$.

(ii) implies (i). The field $F$ is generated over $K_0$ by $t_1$ and $t_2$, so $\hat N(F) = \hat N(t_1, t_2)$ is a finite separable extension of $\hat N$. By the primitive element theorem, $\xi = t_1 + ct_2$ is a primitive element for all $c \in K_0$ outside a finite set. The field $K_0$ is infinite, so we can take $\xi \in F$. Let $Q \in \hat N[X]$ be the minimal polynomial of $\xi$, of degree $n$, and let $\Delta$ be the largest value $\nu(\xi - \xi')$ over the roots $\xi' \ne \xi$ of $Q$, with $\Delta = -\infty$ if $n = 1$. The field $N$ is dense in $\hat N$. So there is a monic $Q' \in N[X]$ of degree $n$ whose coefficients are so close to those of $Q$ that $\nu(Q'(\xi)) = \nu((Q' - Q)(\xi)) > n\Delta$. Write $Q' = \prod_j(X - b_j)$ in $\tilde\Omega$. As $\sum_j\nu(\xi - b_j) = \nu(Q'(\xi))$, some root $b = b_j$ has $\nu(\xi - b) > \Delta$. The field $\hat N(b)$ is finite over $\hat N$, so it is complete, hence henselian (Lemma 3.57.1, part 1). The conjugates of $\xi$ over $\hat N(b)$ are among the roots of $Q$, and $\xi$ is separable over $\hat N(b)$. Krasner's lemma (Theorem 4.2.9) gives $\xi \in \hat N(b)$. Then $n = [\hat N(\xi) : \hat N] \le [\hat N(b) : \hat N] \le n$. So $\hat N(b) = \hat N(\xi) = \hat N(F)$, and $Q'$ is the minimal polynomial of $b$ over $\hat N$. As $b \in \hat N(\xi)$, it is separable over $\hat N$. So $Q'$ is separable and irreducible over $\hat N$, hence over $N$, and $b$ is separable algebraic over $N$, hence over $B$. Also $b \in \hat N(\xi) \subseteq \hat F$, and $b$ is separable algebraic over $F^h$. Lemma 9.5.4 with $K = F^h$ gives $b \in F^h$. Put $a = b$. Then the closure of $h(B(a))$ is $\hat N(a) = \hat N(F)$, and it contains $F$.

M($F$). Put $F_2 = B(a) \subseteq F^h$. It is a finite separable extension of $k(x, u)$, and it is immediate over $k(x, u)$, because $F^h$ is immediate over $K_0$. The hypotheses of Theorem 4.1.2 with $t := u$ and $F := F_2$ hold: $u$ is transcendental over $k(x)$, $k(x, u)/k(x)$ is immediate, and $\operatorname{dist}(u, k(x)) < \infty$ (remark after Theorem 4.1.2). So there is $V$ in a henselization $F_2^h$ of $F_2$, transcendental over $k(x)$, with $F_2^h = k(x, V)^h$ and $\operatorname{dist}(V, k(x)) < \infty$. Let $\varphi \colon F_2^h \to h(F_2)$ be the unique valued $F_2$-isomorphism onto the henselization of $F_2$ inside $F^h$ (fact (a) of Section 3.45), and put $V' = \varphi(V) \in F^h$. By Lemma 3.52.1, part 3, $h(k(x, V')) = \varphi(k(x, V)^h) = h(F_2)$. The map $\varphi$ keeps $\nu$ and fixes $k(x)$, so $\operatorname{dist}(V', K_0) = \operatorname{dist}(V, K_0) < \infty$. The field $K_0(V')$ lies in $F^h$, so it is immediate over $K_0$. A field of rank one is dense in its henselization (Theorem 4.2.11, part 3). So the closure of $K_0(V')$ is the closure of $h(F_2)$, which contains $F$ by (i). Theorem 3.57.5 with $t_1 := V'$ and $s = 2$, and Corollary 3.57.6, give M($F$).

The last claim. Let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. Assume that $\eta$ is separable algebraic over $\hat N$. The field $h(B(\eta))$ is separable algebraic over $B(\eta) \subseteq \hat N(\eta)$, so it is separable algebraic over $\hat N$, and (ii) holds. Conversely, assume (ii). The element $\eta \in F^h$ is separable algebraic over $F$, hence over $\hat N(F)$, hence over $\hat N$. $\square$

The finite form of the gap of Section 9.7 (case 7 of Theorem 9.7.2) asks for $u \in F$ and for $\eta$ in the closure of $h(B(a))$. It implies (i). Indeed, the closure $\hat N(a)$ of $h(B(a))$ is complete, hence henselian (Lemma 3.57.1, part 1). It contains $B$ and $\eta$, so it contains $h(B(\eta)) \supseteq F$. Conversely, let (i) hold, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. The field $\hat N(a)$ contains $F$, so it contains $h(F) = F^h$ (Lemma 3.52.1, part 1, and Lemma 3.57.1, part 3), and in particular $\eta$. So for $u \in F$ the two conditions agree whenever such an $\eta$ exists. Such an $\eta$ need not exist. If $u$ is a $p$-th power in $F$, then $F/B(\eta)$ is not separable for any $\eta$, but (ii) can still hold.

**Corollary 9.5.17 (Krasner approximants).** In Theorem 9.5.16, let $\eta \in F^h$ with $F \subseteq h(B(\eta))$, and assume the gap $\operatorname{dist}(\eta, B) < \infty = \operatorname{dist}(\eta, B^{ac})$. Let $A^s(B)$ be the set of the elements of $F^h$ that are separable algebraic over $B$. Assume:

- (KA) there are $a_n \in B^{sep}$ with $\nu(\eta - a_n) \to \infty$ and $\nu(\eta - a_n) > \nu(a_n - a')$ for each conjugate $a' \ne a_n$ of $a_n$ over $L = h(B(\eta))$;
- (FIN$_s$) $[A^s(B) : N] < \infty$.

Then $\eta$ is separable algebraic over $\hat N$, and M($F$) holds. If (KA) holds and $\eta$ is not separable algebraic over $\hat N$, then $[A^s(B) : N] = \infty$.

Status: a result of this project; the proof in this section has not had an outside reading. Lemma 9.5.14 gives approximants $a_n$ in $B^{sep}$, but we do not know whether they can be chosen as in (KA), or whether (FIN$_s$) holds.

This statement is not in Lean.

*Proof.* Krasner's lemma over the henselian field $L$, with the element $\eta \in L$, gives $a_n \in L \subseteq F^h$. So $a_n \in A^s(B)$. By (FIN$_s$) and the primitive element theorem, $A^s(B) = N(a)$ for one separable $a$. So $\eta = \lim a_n$ lies in the closure $\hat N(a)$ of $N(a)$, which is separable algebraic over $\hat N$. Theorem 9.5.16 gives M($F$). For the last claim, if $A^s(B)$ were finite over $N$, we would be in the first case. $\square$

**Corollary 9.5.18 (the gap that remains).** In Theorem 9.5.16, let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. If $\eta$ is separable algebraic over $\hat N$, then M($F$) holds. So the gap stays open only when $\eta$ is transcendental over $\hat N$, or algebraic and inseparable over $\hat N$. For a fixed $u$, this condition does not depend on $\eta$: it holds if and only if $F$ is not separable algebraic over $\hat N$.

Status: a result of this project; the proof in this section has not had an outside reading. It is a reformulation of Theorem 9.5.16. Whether the remaining case occurs is open (Question 9.7.5).

This statement is not in Lean.

*Proof.* This is the last claim of Theorem 9.5.16. $\square$

Dutta [Du, Theorem 4.2] splits an extension $K(X)/K$ with approximants $(a_\nu)$ of $X$ in the algebraic closure of $K$ into two types. It is of Type II if the pCs $(a_\nu)$ has a limit in the algebraic closure of the completion $\hat K$, and of Type I if it is of transcendental type there. With $X = \eta$ and $K = B$, the completion of $B$ is $\hat N$. So Type II means that $\eta$ is algebraic over $\hat N$, separable or not, and Type I means that $\eta$ is transcendental over $\hat N$. Theorem 9.5.16 shows that separable Type II gaps are harmless. The remaining gap is Type I or inseparable Type II. For Type I, [Du, Proposition 1.5] describes the implicit constant field of $\hat K(X)/\hat K$ as the compositum of $\hat K^h$ and the implicit constant field of $K(X)/K$. This compares the implicit constant fields over $K$ and over $\hat K$. It does not give a finiteness statement, and it does not give M($F$). The hard case in [Du] is Type II (the text before Proposition 9.3 there), and Proposition 9.3 there settles Type II when $K^h$ is separably tame. Dutta and Ghosh [DG, Problem 9.2] leave the Type I descent open over a perfect base. Over a perfect base of rank one the inseparable Type II cannot occur, because the completion of a perfect field of rank one is perfect. Our bases $k(x, u)$ are not perfect, and Example 9.5.25 shows that the completion of a henselian field of rank one can contain inseparable elements over it.

### The smallest open case

We return to the data of Question 3.59.23, as before Proposition 9.5.6. The research notes split the open part into two cases.

- (Q-a) $z$ is of transcendental type over $K_0(\vartheta)$, and $\operatorname{dist}(\vartheta, K_0(t_2)^{ac}) = \operatorname{dist}(\vartheta, K_0(z)^{ac}) = \infty$.
- (Q-b) $z$ is of algebraic type over $K_0(\vartheta)$.

The element $z$ is not dense over $K_0(\vartheta)$ by the hypothesis of Question 3.59.23, and $K_0 \subseteq K_0(\vartheta)$, so each $z$ is of transcendental type or of algebraic type over $K_0(\vartheta)$. In the first case, Propositions 9.5.6 and 9.5.7 give M($F$) unless both distances are infinite. So (Q-a) and (Q-b) cover the open part.

**Proposition 9.5.19 (the structure of (Q-a)).** Assume (Q-a), and assume that none of Proposition 3.59.22, Corollary 9.4.8, part 2, and Proposition 9.5.8, part 3, gives M($F$). Then:

1. $\vartheta$ is in the total gap over each of $K_0(t_2)$, $K_0(z)$ and $K_0(\zeta)$, with a finite distance to each of these fields.
2. The elements $\vartheta$, $z$, $t_1$, $t_2$ and $\zeta$ lie in the closure of $K_0(t_2)^{ac}$ and in the closure of $K_0(z)^{ac}$, in the completion of $\tilde\Omega$.
3. For each $\varphi$ as in Proposition 9.5.9, $\vartheta$ is in the total gap over $K_0(r_\varphi)$. The same holds over $K_0(\zeta)$.

Status: a result of this project; the proof in this section has not had an outside reading. Section 9.20 shows that (Q-a) never holds (Corollary 9.20.20), so the hypothesis of this proposition is never satisfied. The statement stays as a record of the method.

This statement is not in Lean.

*Proof.* (1) The element $\vartheta$ is transcendental over each of the three fields, by the transcendence degree, and each field contains $K_0$. Over $K_0(t_2)$: if $\vartheta$ were dense or of transcendental type, Corollary 9.4.8, part 2, would give M($F$), because $F \subseteq K_0(t_2)(\vartheta)$. Over $K_0(z)$: Proposition 3.59.22 excludes the dense case and the transcendental type. Over $K_0(\zeta)$: the closures and the types over $K_0(z)$ and over $K_0(\zeta)$ agree (proof of Proposition 9.4.15), and the two fields have the same algebraic closure. So $\vartheta$ is of algebraic type over each field, and it is not dense, so the distance is finite. The distances to the algebraic closures are infinite by (Q-a). (2) The element $\vartheta$ lies in both closures, because its distances to the two algebraic closures are infinite. Then $z = t_2 - \vartheta$, $t_2 = \vartheta + z$, $t_1 = \vartheta^2 + \vartheta$ and $\zeta = z^2 + z$ lie in them too, because a closure of a field is a field. (3) The element $z$ is of transcendental type over $K_0(\vartheta)$, and $r_\varphi$ and $\zeta$ satisfy part 2 of Proposition 9.5.8 (Proposition 9.5.9, and the proof of Proposition 9.5.7). If $\vartheta$ were not in the total gap over $K_0(r)$ for one of them, part 4 of Proposition 9.5.8 would show that part 3 applies, and it would give M($F$). $\square$

**Theorem 9.5.20 (closing criteria for (Q-a)).** Assume (Q-a). Then M($F$) holds in each of the following cases.

1. For some $\varphi \in \mathcal{O}[X]$ with $\bar\varphi_1 \ne 1$, $\operatorname{dist}(\vartheta, K_0(r_\varphi)^{ac}) < \infty$, or $\vartheta$ lies in the closure of $K_0(r_\varphi)$.
2. $\vartheta$ lies in the closure of $K_0(z)$.
3. For some $u \in \{t_2\} \cup \{r_\varphi : \bar\varphi_1 \ne 1, \operatorname{dist}(r_\varphi, K_0) < \infty\}$, the element $t_1$ is separable algebraic over the closure of $h(K_0(u))$. This holds if and only if $\vartheta$ is separable algebraic over the closure of $h(K_0(u))$.

Status: a result of this project; the proof in this section has not had an outside reading. Part 3 is Corollary 4.1 of the third round of the research notes. Section 9.20 shows that (Q-a) never holds (Corollary 9.20.20), so the hypothesis of this theorem is never satisfied. The statement stays as a record of the method.

This statement is not in Lean.

*Proof.* (1) Propositions 9.5.8, part 3, and 9.5.9. (2) Proposition 3.59.22. (3) Each $u$ in the list lies in $F$, it is transcendental over $K_0$, and $\operatorname{dist}(u, K_0) < \infty$. For $u = t_2$ this holds because $K_0 \subseteq E$, so $\operatorname{dist}(t_2, K_0) \le \lambda_2 = -1$ (Example 9.1.8, part 2). Let $\hat N$ be the closure of $h(K_0(u))$. If $u = t_2$, then $F = K_0(t_2)(t_1)$, so (ii) of Theorem 9.5.16 says exactly that $t_1$ is separable algebraic over $\hat N$. If $u = r_\varphi$, then $F \subseteq h(K_0(r_\varphi)(\vartheta))$, by Propositions 9.5.9 and 9.5.8, part 2, and the last claim of Theorem 9.5.16 with $\eta = \vartheta$ shows that (ii) holds if and only if $\vartheta$ is separable algebraic over $\hat N$. Theorem 9.5.16 gives M($F$) in both cases. For the equivalence: the polynomial $X^2 + X - t_1$ is separable, so $\vartheta$ is separable over $\hat N(t_1)$. Conversely, $t_1 = \vartheta^2 + \vartheta \in \hat N(\vartheta)$. $\square$

At $t_2$ and at $\zeta$ the descents of Propositions 9.5.6 and 9.5.7 are excluded by the definition of (Q-a), and the dense cases are in Corollary 9.4.8, part 2, and Proposition 3.59.22. So the open part of (Q-a) lies in the case where, at every member of the family, $t_1$ is transcendental or inseparable algebraic over the closure of $h(K_0(u))$. Section 9.7 states the open part as Question 9.7.7. Section 9.20 shows that this open part is empty: (Q-a) never holds (Corollary 9.20.20).

**Proposition 9.5.21 (the structure of (Q-b)).** Assume (Q-b), and put $E' = K_0(\vartheta)$.

1. $E'$ and $t_2$ are in Setting S, in the main case, with $\vartheta$ in the role of $t_1$, and $h(E'(t_2)) = F^h$.
2. Each $w \in F^h$ that is transcendental over $E'$ and has $h(E'(w)) = F^h$ is of algebraic type over $E'$. This applies to $w = t_2$, $z$, $\zeta$, and to each $r_\varphi$ of Proposition 9.5.9.
3. No good pair $(u, v)$ with $F \subseteq h(k(x, u, v))$ has $h(k(x, u)) = h(E')$.
4. If neither Corollary 9.4.8, part 2, nor Proposition 3.59.22 gives M($F$), then $\vartheta$ is of algebraic type over $K_0(t_2)$ and over $K_0(z)$.
5. If $t_2$ is separable algebraic over the closure of $h(E')$, then M($F$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. Whether M($F$) holds in (Q-b) is open (Question 9.7.8).

This statement is not in Lean.

*Proof.* (1) The field $E' \subseteq F^h$ is immediate over $K_0$, and $\vartheta$ is transcendental over $K_0$. So M($E'$) holds by Theorem 3.47.2, part 3, as in Proposition 9.3.2. The field $E'(t_2) = K_0(\vartheta, z)$ lies between $F$ and $F^h$, so it is immediate over $E'$, and its henselization is $F^h$. The element $z$ is not in $E'$ and not in the closure of $E'$, and $K_0 \subseteq E'$, so $\nu(z - E')$ is bounded and has no largest element. Lemma 3.58.4, part 2, gives a pCs in $E'$ with the limit $z$, cofinal in $\nu(z - E')$. It has no limit in $E'$, and it is of algebraic type by (Q-b). The translation by $\vartheta \in E'$ gives the same for $t_2 = \vartheta + z$.

(2) Corollary 9.4.12, part 3, with $H = F^h$, $B = E'$ and $\eta = z$. Its hypothesis holds, because $K_0 \subseteq E'$ and $F^h/K_0$ is immediate. For $\zeta$: $z \in h(K_0(\zeta))$ (proof of Proposition 9.5.7), so $h(E'(\zeta)) = F^h$, and $\zeta$ is transcendental over $E'$, because $z$ is. For $r_\varphi$: Proposition 9.5.9, whose proof does not use the type of $z$.

(3) Let $(u, v)$ be a good pair with $F \subseteq h(k(x, u, v))$ and $h(k(x, u)) = h(E')$. Then $h(k(x, u, v)) = F^h$, and $h(k(x, u, v)) = h(E'(v))$, because each side is the least henselian subfield of $F^h$ that contains $h(k(x, u))$ and $v$. The element $v$ is transcendental over $k(x, u)$, hence not in $h(k(x, u)) = h(E')$, and it is transcendental over $E'$. The element $v$ is dense or of transcendental type over $k(x, u)$. By Lemma 3.58.5, parts 1 and 2, the same holds over $h(k(x, u)) = h(E')$, and then over $E'$ by the same lemma with $E'$ in the place of $k(x, u)$. So $v$ is dense or of transcendental type over $E'$, against part 2.

(4) Over $K_0(t_2)$, Corollary 9.4.8, part 2, covers the dense case and the transcendental type. Over $K_0(z)$, Proposition 3.59.22 covers them. Both fields contain $K_0$, so the remaining case is the algebraic type.

(5) By Proposition 3.58.12, part 3, $\nu(\vartheta - c) < -1$ for each $c \in E \supseteq K_0$, so $\operatorname{dist}(\vartheta, K_0) \le -1 < \infty$. Theorem 9.5.16 applies with $u = \vartheta \in F^h$. As $t_1 \in E'$ and $F = K_0(t_1, t_2)$, condition (ii) there says that $t_2$ is separable algebraic over the closure of $h(E')$. $\square$

By part 3 the base must change in (Q-b). By Lemma 9.7.3, part 4, a tower can end in a state good on side 1 only at the full relative algebraic closure.

### The proved part

**Theorem 9.5.22 (the proved part in cell 4).** Assume the data of Target T5, with $t_2$ of algebraic type over $E$. Then M($F$) holds, and $\nu$ has local uniformization on $F$, in each of the following cases.

- (A) (SLE$_F$): there are $u, v \in F$ with $F \subseteq h(k(x, u, v))$ and $v$ dense or of transcendental type over $k(x, u)$ (Theorem 9.5.10).
- (B) There are $B \subseteq F$ and $\eta \in F^h$ with $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$ (Theorem 9.4.6). If M($B$) holds and $\eta$ is of transcendental type and not dense, Proposition 9.4.14 gives $\eta' \in F$ and condition H0 (Proposition 3.59.25); if in addition $B = k(x, u)$ with $u \in F$, this is a case of (A).
- (C) There is $V \in \hat F$ with $K_0(V)/K_0$ immediate and $F \subseteq \overline{K_0(V)}$ (Theorem 3.57.5 and Corollary 3.57.6).
- (D) There are $u \in F$ with $\operatorname{dist}(u, K_0) < \infty$ and $\eta \in F^h$ with $F \subseteq h(k(x, u)(\eta))$, such that $\eta$ lies in the closure of $h(k(x, u, a))$ for some $a \in F^h$ that is separable algebraic over $k(x, u)$ (Theorem 9.5.16 and the remark after it).
- (E) A polynomial $g = P(X) - t_1$ of Setting S has a root $\eta \in F^h$, $z = t_2 - \eta$ is dense or of transcendental type over $K_0(\eta)$, and some $r \in F \setminus E$ with $z \in h(K_0(\eta, r))$ is not in the total gap (Proposition 9.5.8). In Test 2 this covers $r = t_2$, $r = \zeta$ and each $r_\varphi$ (Propositions 9.5.6, 9.5.7 and 9.5.9).
- (F) There is $u \in F^h$, transcendental over $K_0$, with $\operatorname{dist}(u, K_0) < \infty$, such that $F$ is separable algebraic over the closure of $h(k(x, u))$ in $\hat F$ (Theorem 9.5.16).

A special case of (F) is easy to test: $t_1$ is separable algebraic over the closure of $h(k(x, t_2))$. Here $\operatorname{dist}(t_2, K_0) \le \lambda_2 < \infty$ holds in all data of T5-R, because $K_0 \subseteq E$. The same holds with $t_1$ and $t_2$ exchanged when $\lambda_1 < \infty$.

Status: a summary. Each case is proved in the place that is cited, and each proof there is a result of this project that has not had an outside reading. Local uniformization follows from M($F$) by Lemma 3.45.6. Cases (A) to (E) are cases 4 to 8 of Theorem 9.7.2.

This statement is not in Lean.

(D) implies (F), and (F) implies (C), so the class of fields covered is that of (A) to (E). (F) is equivalent to (D) for a given $u \in F$ whenever some $\eta \in F^h$ has $F \subseteq h(k(x, u)(\eta))$. What is new is an intrinsic test, with no $\eta$, no $a$ and no Krasner condition, and an exact description of its failure (Corollary 9.5.18). Indeed, (D) implies (i) of Theorem 9.5.16 by the remark after it, and (i) gives $F \subseteq \overline{K_0(V')}$ with $V' \in F^h$ immediate over $K_0$, which is (C). Cases (D) and (E) are special cases of (B) and (C), but they are the forms that one can check on examples.

### Why SLE stays open

For M($F$) to stay open in cell 4, all of (A) to (F) must fail. Then for each $u \in F^h$ with $\operatorname{dist}(u, K_0) < \infty$ some element of $F$ is transcendental or inseparable algebraic over the closure of $h(k(x, u))$ (Type I or inseparable Type II, Corollary 9.5.18). And either no polynomial of Setting S has a root in $F^h$ (Proposition 9.5.5 and Question 9.7.6), or the tower does not reach a good state. By Lemma 9.7.3 and Proposition 9.5.12, the second alternative needs an infinite immediate algebraic extension of a base inside $F^h$, or a tower that stops at a state from which neither side can move.

We found no invariant that decreases along the tower. The degree $d$ does not drop under a recentering or a rescaling over $E^h$ (Proposition 3.59.7, part 4). The values $\nu(t - \eta_j)$ are bounded below by $\delta$ (Proposition 3.59.4, part 4), but nothing forces them to grow. Proposition 3.60.19 bounds the $p$-degree of the closure of $h(k(x, y))$, and we found no move of the tower that lowers it. A direct computation of M($F$) in Question 3.59.23 stops at the defect of degree $2$ of $E^h(\vartheta)/E^h$ (Proposition 3.59.4, part 6). The local uniformization of Knaf and Kuhlmann [KK09] holds in a finite extension of $F$, and it does not give a descent inside $F^h$. We found no descent inside $F^h$ in the work of Temkin on inseparable local uniformization or in the work on henselian rationality [Du, DG]. The two first level fields $E_1 = k(x, t_1)$ and $E_2 = k(x, t_2)$ have M, and $F = E_1E_2$, but we found no way to get M($F$) from them (Question 9.7.9).

### Examples

**Example 9.5.23 (the polynomial data of Test 2).** In Test 2 (Example 9.1.8), $d = 2$ and $g = X^2 + X + t_1 = X^2 - X - t_1$. So Proposition 9.5.2, part 2, applies with $b_1 = t_1$: the polynomial $X^2 - X - t_1$ has no root in $E^h$, because its roots are $\vartheta$ and $\vartheta + 1$ and $\vartheta \notin E^h$ (Proposition 3.58.12, part 3), and
$$\wp(t_2) - t_1 = t_2^2 + t_2 + t_1 = \zeta,$$
with $\nu(\zeta) = \nu(z) > 0$. So $g$ is a polynomial of Setting S with (K) for the root $\vartheta$. Part 1 gives $\delta \le 0$. Indeed $\delta = \lambda_2 = -1$, and $\operatorname{dist}(t_2, K_0) \le -1$.

Status: a result of this project; the computation is direct. It has the cited input of Example 9.1.8 and Proposition 3.59.4.

This statement is not in Lean.

**Example 9.5.24 (the hypothesis $\bar\varphi_1 \ne 1$ in Proposition 9.5.9).** Keep the data of Question 3.59.23, and take $\varphi = X$. Then $r_\varphi = t_2 + \zeta = t_2 + t_1 + t_2^2 + t_2 = t_1 + t_2^2$. As $t_1 \in K_0(\vartheta)$, we get $K_0(\vartheta, r_\varphi) = K_0(\vartheta, t_2^2)$. The element $t_2$ is transcendental over $K_0(\vartheta)$, so $t_2 \notin K_0(\vartheta, t_2^2)$, and $t_2$ is purely inseparable of degree $2$ over this field. The henselization is separable over $K_0(\vartheta, t_2^2)$, so $t_2 \notin h(K_0(\vartheta, r_\varphi))$, and $z = t_2 - \vartheta$ is not in it either. So the conclusion of Proposition 9.5.9 fails for $\varphi = X$. The choices $\varphi = \alpha X$ with $\alpha \in k \setminus \{1\}$, and $\varphi = X^2$, satisfy $\bar\varphi_1 \ne 1$.

Status: a result of this project; the computation is direct.

This statement is not in Lean.

**Example 9.5.25 (an inseparable element of the completion).** Let $s \in \mathbb{F}_p((\tau))$ be transcendental over $\mathbb{F}_p(\tau)$, and give $K_1 = \mathbb{F}_p(\tau, s^p)$ the $\tau$-adic valuation of $\mathbb{F}_p((\tau))$. Let $K$ be the henselization of $K_1$ inside $\mathbb{F}_p((\tau))$. Then $K$ is henselian of rank one, and its completion is $\mathbb{F}_p((\tau))$, which contains $s$. The element $s$ is purely inseparable of degree $p$ over $K_1$, because $s^p \in K_1$ and $s$ is transcendental over $\mathbb{F}_p(\tau)$. The extension $K/K_1$ is separable, so $s \notin K$. So Lemma 9.5.4 fails for inseparable elements.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

### T5-R from the second level exchange

The Lean plan of Target T5 uses a weak form of the statement SLE. We write it (SLE$_w$). It is a statement on the data of Target T5: if $\lambda_1 < \infty$ and $t_2$ is of algebraic type over $E$, then an exchange pair $(u, v)$ exists (Definition 9.4.19). A pair of (SLE) of Theorem 9.5.10 is an exchange pair of case (a) (the remark after Definition 9.4.19). So (SLE) implies (SLE$_w$) for each field of the data of Target T5. The converse is not known. (SLE$_w$) allows case (b) of Definition 9.4.19, and it is asked only when $\lambda_1 < \infty$ and $t_2$ is of algebraic type. The next corollary shows that (SLE$_w$) is the only part of T5-R that is open.

**Corollary 9.5.26 (T5-R depends only on the second level exchange).** Assume that (SLE$_w$) holds for each field of the data of Target T5. Then T5-R holds: for each field $F$ of the data of Target T5, M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Proposition 9.2.1, Lemma 9.2.8, Theorem 9.3.3 and Corollary 9.4.23. It is conditional on (SLE$_w$), which is open. So it does not prove T5-R.

Lean: `Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange` and `Singularity.T5Descent.propertyMSecondLevelAlgebraic_of_secondLevelExchange`, with (SLE$_w$) as `Singularity.T5Assembly.SecondLevelExchange` (box G8 of the plan), tamnd/singularity-lean#823. The only hypothesis is (SLE$_w$). The other hypotheses of the descent are proved: `Singularity.T5Descent.t5DescentHypotheses_holds` collects box C1 (Lemma 9.2.8) and Corollaries P' and P'' of the plan (Corollaries 9.4.21 and 9.4.22). (SLE$_w$) is not proved in Lean.

*Proof.* Let $F$ be a field of the data of Target T5. As $\lambda_2 < \infty$, the element $t_2$ is not dense over $E$. So the approximation type of $t_2$ over $E$ is transcendental or algebraic (Setting).

Case 1: $\lambda_1 = \infty$. Proposition 9.2.1 gives M($F$). Its proof uses the exchange of the levels, Lemma 9.2.8.

Case 2: $\lambda_1 < \infty$, and $t_2$ is of transcendental type over $E$. Theorem 9.3.3 gives M($F$).

Case 3: $\lambda_1 < \infty$, and $t_2$ is of algebraic type over $E$. By (SLE$_w$) there is an exchange pair, and Corollary 9.4.23 gives M($F$).

In each case, M($F$) gives local uniformization of $\nu$ on $F$, as in Theorem 9.3.3. $\square$

The Lean proof has the same three cases. The case of algebraic type in Lean covers Cases 1 and 3, and `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds` (tamnd/singularity-lean#678) gives Case 2. The case split is `Singularity.propertyMSecondLevel_of_cases`.

The plan also has a weaker form of (SLE$_w$) for one class of fields (box G7). In this class the first exchange of a root stops at an element $\eta \in \tilde\Omega$. That is, $\eta$ is a root of a separable polynomial $g$ over $E$, the condition (K) holds for $t_2$, $g$ and $\eta$, we have $t_1 \in K_0(\eta)$, and the pair $(t_2, \eta)$ satisfies conditions 1, 3 and 4 of Definition 9.4.19. Then $F \subseteq k(x, t_2, \eta)$, which gives condition 2. Krasner's lemma over the henselian field $F^h$ puts $\eta$ into $F^h$ (Lemma 9.5.27, the form of Theorem 3.59.14, part 1, that we need). So $(t_2, \eta)$ is an exchange pair (Theorem 9.5.28), and M($F$) holds in this class (Corollary 9.5.29). In Lean the weak form `Singularity.T5Assembly.SecondLevelExchangeOneStep` is proved for each $p$ with no hypothesis (`Singularity.T5OneStep.secondLevelExchangeOneStep_holds`, tamnd/singularity-lean#865). With the theorem `Singularity.T5Descent.hasPropertyM_of_oneStepCase` (tamnd/singularity-lean#823) this gives M($F$) in this class with no hypothesis (`Singularity.T5OneStep.hasPropertyM_of_oneStepCase_holds`). So box G7 is proved. The class is not all of cell 4: we do not know that the first exchange stops for each field of cell 4.

So the open part of T5-R is now one statement, (SLE$_w$), with the Krasner steps G1 to G6 of the plan below it. These steps are proved in Lean. Boxes G1 to G3 (Setting S, Lemma 3.59.2, Proposition 3.59.4, Krasner's lemma over $F^h$ as Lemma 9.5.27, and Theorem 3.59.14, part 1) are in tamnd/singularity-lean#886, and part 6 of Proposition 3.59.4 there takes the theorem of Ostrowski as a named hypothesis. Box G4 (Theorem 3.59.14, part 4) is in tamnd/singularity-lean#921, and boxes G5 and G6 (Theorem 3.59.14, parts 1 and 2, and Corollaries 9.4.8 and 9.4.9) are in tamnd/singularity-lean#898. Box G7 is proved too. So of the boxes G1 to G8 only box G8, which is (SLE$_w$) in full, is open. T5-HR (boxes H1 to H8 of the plan) is a separate open part of Target T5 (Section 9.6). Target T5 is not proved.

### Box G7: the first exchange stops

This part proves box G7 of the Lean plan. Theorem 3.59.14, part 1, uses Krasner's lemma over $F^h$ (fact (c) of Section 3.45). The next lemma states the form of it that the Lean proof uses (box G3 of the plan), and we give a complete proof. The proof needs only a finite Galois extension of the henselian field.

**Lemma 9.5.27 (Krasner's lemma over a henselian field).** Let $\Omega$ be an algebraically closed field with a valuation $\nu$, and let $H \subseteq \Omega$ be a subfield such that the restriction of $\nu$ to $H$ is henselian. Let $B \subseteq H$ be a subfield, let $g \in B[X]$ be a separable polynomial, and let $\eta \in \Omega$ be a root of $g$. Let $y \in H$ satisfy $\nu(y - \eta) > \nu(\eta' - \eta)$ for each root $\eta' \ne \eta$ of $g$. Then $\eta \in H$.

Status: elementary. It is a form of Krasner's lemma (Theorem 4.2.9), and we do not claim that it is new. With $H = F^h$, $B = E$ and $y = t$ it gives Theorem 3.59.14, part 1.

Lean: `Singularity.T5OneStep.mem_of_krasner_of_isHenselianIn` (tamnd/singularity-lean#865, box G3 of the plan). The Lean form takes $H$ and $B$ as intermediate fields of $\Omega/K$ for a field $K$, with $B \subseteq H$ and with a henselian valuation ring of $H$ (`Singularity.IsHenselianIn`). Lean writes a valuation multiplicatively, so the condition on $y$ reads $\nu(y - \eta) < \nu(\eta' - \eta)$ there. Step 2 of the proof is `Singularity.valuation_aeval_eq_of_isConjRoot`.

*Proof.* Step 1: the element $\eta$ is separable over $H$. Let $f \in H[X]$ be the minimal polynomial of $\eta$ over $H$. We have $g \in B[X] \subseteq H[X]$ and $g(\eta) = 0$, so $f$ divides $g$ in $H[X]$. The polynomial $g$ is separable, so $f$ is separable, and each root of $f$ is a root of $g$.

Step 2: conjugates have the same values. Let $L \subseteq \Omega$ be the splitting field of $f$ over $H$. It is a finite Galois extension of $H$, because $f$ is separable. Let $\sigma$ be an element of the Galois group of $L/H$. The map $\nu \circ \sigma$ is a valuation of $L$, and it is equal to $\nu$ on $H$. The field $H$ is henselian, so the restriction of $\nu$ to $H$ has only one extension to $L$ up to equivalence (fact (b) of Section 3.45). So $\nu \circ \sigma$ and $\nu$ have the same valuation ring, and there is an isomorphism $\varphi$ of ordered groups from $\nu(L^\times)$ onto itself with $\nu \circ \sigma = \varphi \circ \nu$ on $L^\times$. The map $\varphi$ is the identity on $\nu(H^\times)$. The index of $\nu(H^\times)$ in $\nu(L^\times)$ is at most $[L : H]$. So for each $\gamma \in \nu(L^\times)$ there is $n \ge 1$ with $n\gamma \in \nu(H^\times)$, and then $n\varphi(\gamma) = \varphi(n\gamma) = n\gamma$. An ordered group has no torsion, so $\varphi(\gamma) = \gamma$. Thus $\nu(\sigma(a)) = \nu(a)$ for each $a \in L$. In particular, for $q \in H[X]$ and a root $\alpha$ of $f$ we have $\nu(q(\sigma(\alpha))) = \nu(\sigma(q(\alpha))) = \nu(q(\alpha))$.

Step 3: the contradiction. Assume that $\eta \notin H$. Then $\deg f \ge 2$. The field $\Omega$ is algebraically closed and $f$ is separable, so $f$ has a root $\eta' \ne \eta$ in $L$. The polynomial $f$ is irreducible over $H$ and $L/H$ is Galois, so there is $\sigma$ in the Galois group of $L/H$ with $\sigma(\eta) = \eta'$. The polynomial $q = X - y$ lies in $H[X]$, because $y \in H$. Step 2 gives $\nu(\eta' - y) = \nu(\eta - y)$. Now $\eta' - \eta = (\eta' - y) - (\eta - y)$, so
$$\nu(\eta' - \eta) \ge \min(\nu(\eta' - y), \nu(\eta - y)) = \nu(\eta - y) = \nu(y - \eta).$$
By Step 1, $\eta'$ is a root of $g$, and $\eta' \ne \eta$. So the hypothesis gives $\nu(y - \eta) > \nu(\eta' - \eta)$. This is a contradiction. So $\eta \in H$. $\square$

The Lean proof of Step 2 also works in a finite Galois extension of $H$ inside $\Omega$. So it needs no infinite Galois theory and no hypothesis on the automorphisms of $\Omega$.

Now we state the class of box G7. Let $\eta \in \tilde\Omega$. We say that *the first exchange stops at $\eta$* if:

- (S1) $\eta$ is a root of a separable polynomial $g \in E[X]$, and the condition (K) holds for $t_2$, $g$ and $\eta$: $\nu(t_2 - \eta) > \nu(\eta' - \eta)$ for each root $\eta' \ne \eta$ of $g$;
- (S2) $t_1 \in K_0(\eta)$;
- (S3) the pair $(t_2, \eta)$ satisfies conditions 1, 3 and 4 of Definition 9.4.19.

Conditions 1, 3 and 4 of Definition 9.4.19 make sense for an element $v = \eta$ of $\tilde\Omega$, by the Setting of Section 9.4. Condition 2 uses the henselization of $k(x, t_2, \eta)$ inside $F^h$, so it makes sense only when $\eta \in F^h$. In the main case of Setting S, with $g = P(X) - t_1$, condition (S2) holds, because $t_1 = P(\eta)$.

**Theorem 9.5.28 (the first exchange gives an exchange pair; box G7).** Assume the data of Target T5, and let the first exchange stop at $\eta \in \tilde\Omega$. Then:

1. $\eta \in F^h$.
2. $F \subseteq k(x, t_2, \eta) \subseteq h(k(x, t_2, \eta))$.
3. $(t_2, \eta)$ is an exchange pair (Definition 9.4.19).

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Lemma 9.5.27. From the data of Target T5 the proof uses only $F = k(x, t_1, t_2)$. It does not use $\lambda_1 < \infty$ or the approximation type of $t_2$.

Lean: `Singularity.T5OneStep.isExchangePair_of_isOneStepCase` (parts 1 to 3), with part 2 as `Singularity.T5OneStep.fieldRange_le_of_mem_adjoin`, and `Singularity.T5OneStep.secondLevelExchangeOneStep_holds`, which proves the named statement `Singularity.T5Assembly.SecondLevelExchangeOneStep p` for each $p$ with no hypothesis (tamnd/singularity-lean#865, box G7 of the plan). The condition "the first exchange stops at $\eta$" is `Singularity.T5Assembly.IsOneStepCase`. Its condition (S3) asks in case (b) only that $t_2 - \eta$ is good over $k(x, \eta)$, as `Singularity.T5Assembly.IsExchangePair` does (the Lean line of Definition 9.4.19).

*Proof.* (1) Apply Lemma 9.5.27 with $\Omega = \tilde\Omega$, $H = F^h$, $B = E$, the polynomial $g$ and the root $\eta$ of (S1), and $y = t_2$. The field $F^h$ is henselian, $E = k(x, t_1) \subseteq F \subseteq F^h$, and $t_2 \in F \subseteq F^h$. The polynomial $g \in E[X]$ is separable, and the hypothesis on $y$ is the condition (K) of (S1). So $\eta \in F^h$.

(2) By (S2), $t_1 \in K_0(\eta) \subseteq k(x, t_2, \eta)$. The elements $x_1, \dots, x_m$ and $t_2$ also lie in $k(x, t_2, \eta)$. So $F = k(x, t_1, t_2) \subseteq k(x, t_2, \eta)$. By part 1, $k(x, t_2, \eta)$ is a subfield of $F^h$. So its henselization $h(k(x, t_2, \eta))$ inside $F^h$ is defined, and it contains $k(x, t_2, \eta)$.

(3) We have $u = t_2 \in F$, and $v = \eta \in F^h$ by part 1. Condition 2 of Definition 9.4.19 is part 2. Conditions 1, 3 and 4 hold by (S3). $\square$

Part 2 needs no henselization, because $F$ already lies in $k(x, t_2, \eta)$. Krasner's lemma is used only to put $\eta$ into $F^h$, and this is the first condition of an exchange pair in Lean.

**Corollary 9.5.29 (the property M where the first exchange stops).** Assume the data of Target T5, and let the first exchange stop at some $\eta \in \tilde\Omega$. Then M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 9.5.28 and Corollary 9.4.23, and it has no other hypothesis. It does not prove T5-R in cell 4, because we do not know that the first exchange stops at some $\eta$ for each field of cell 4.

Lean: `Singularity.T5OneStep.hasPropertyM_of_oneStepCase_holds` (tamnd/singularity-lean#865), with no named hypothesis. It is `Singularity.T5Descent.hasPropertyM_of_oneStepCase` (tamnd/singularity-lean#823) with the weak form `Singularity.T5Assembly.SecondLevelExchangeOneStep` proved by `Singularity.T5OneStep.secondLevelExchangeOneStep_holds`. The Lean statement asks the data of T5-R with $t_2$ of algebraic type over $E$.

*Proof.* By Theorem 9.5.28, part 3, $(t_2, \eta)$ is an exchange pair. Corollary 9.4.23 gives M($F$) and local uniformization of $\nu$ on $F$. $\square$

On paper, Corollary 9.5.29 is close to results of Section 9.4. In case (a) of condition 3 it is Corollary 9.4.8, part 2, with $B = k(x, t_2)$, once Theorem 9.5.28 gives $\eta \in F^h$ and $F \subseteq h(B(\eta))$. In case (b), in the main case of Setting S, it is Corollary 9.4.9. What is new is the Lean proof: box G7 of the plan now holds with no hypothesis. Box G8 is still open. It asks an exchange pair for each field of the data of Target T5 with $\lambda_1 < \infty$ and $t_2$ of algebraic type, also when the alternating exchange of the plan does not stop after one step, in the gap case, and when (K) fails (Proposition 9.5.2 shows that (K) can fail for $d = p$). T5-HR is also open. So Target T5 is not proved, and $\mathrm{Res}(p, 4)$ stays open.

### Towers of additive moves

This part proves that the alternating exchange stops in one class of towers. In this class each move adjoins a root of an additive polynomial whose nonzero roots all have the same value. The termination of the alternating exchange is the first of the three blocks of box G8 of the Lean plan. The results below do not prove this block, and Remark 9.5.34 states where the argument stops.

We use the states and the moves of Lemma 9.7.3. A move on side 1 replaces $U$ by $U(\eta)$, where $\eta \in F^h \setminus N(U)$ is algebraic over $U$. In the main case of Setting S, Theorem 3.59.14, part 1, puts a root $\eta$ of $g = P(X) - t_1$ into $F^h$, and it moves the base $E = k(x, t_1)$ to $E(\eta) = k(x, \eta)$. The old generator $t_1 = P(\eta)$ is then a polynomial in the new generator $\eta$, with coefficients in $K_0$. We study the moves where this polynomial is additive.

**Definition 9.5.30 (isoclinic additive polynomial).** Let $L \subseteq \tilde\Omega$ be a subfield. An *isoclinic additive polynomial* over $L$ is a polynomial
$$A(X) = X^q + a_{e-1}X^{p^{e-1}} + \dots + a_1X^p + a_0X, \qquad q = p^e, \quad e \ge 1, \quad a_i \in L, \quad a_0 \ne 0,$$
such that all the roots $w \ne 0$ of $A$ in $\tilde\Omega$ have the same value. This value is the *slope* $\kappa(A)$ of $A$.

Status: a definition of this project.

Lean: `Singularity.T5Isoclinic.IsIsoclinicAdditive` (tamnd/singularity-lean#947). The Lean form gives the polynomial by its exponent $e$ and its coefficients, and it states the slope by the values of the coefficients, as in Lemma 9.5.31, part 1.

The polynomial $A$ is additive: $A(y + z) = A(y) + A(z)$ for all $y, z \in \tilde\Omega$, because $Y \mapsto Y^{p^i}$ is additive in characteristic $p$. Its derivative is the constant $a_0 \ne 0$. So $A$ is separable, and its $q$ roots form a subgroup $W$ of the additive group of $\tilde\Omega$. Each polynomial $X^p + a_0X$ with $a_0 \ne 0$ is isoclinic, because its nonzero roots are the roots of $X^{p-1} + a_0$, and each of them has the value $\nu(a_0)/(p - 1)$. For the same reason $X^q - \pi X$ with $\pi \ne 0$ is isoclinic with the slope $\nu(\pi)/(q - 1)$. In particular the Artin-Schreier polynomial $X^p - X$ is isoclinic with the slope $0$.

**Lemma 9.5.31 (an isoclinic additive move lowers the value).** Let $L \subseteq \tilde\Omega$ be a subfield, and let $A$ be an isoclinic additive polynomial over $L$ of degree $q = p^e$ with the slope $\kappa$.

1. $\nu(a_0) = (q - 1)\kappa$, and $\nu(a_i) \ge (q - p^i)\kappa$ for $0 \le i < e$.
2. Let the restriction of $\nu$ to $L$ be henselian. Let $s \in \tilde\Omega$ with $A(s) \in L$ and $s \notin L$, and let $L(s)/L$ be immediate. Then $\nu(s) < \kappa$.
3. In the situation of part 2, $\nu(A(s)) = q\nu(s)$.

Status: a result of this project; the proof in this section has not had an outside reading. The proof is elementary, and its only cited input is Lemma 9.5.27.

Lean: `Singularity.T5Isoclinic.IsIsoclinicAdditive.valuation_coeff_zero` and `Singularity.T5Isoclinic.IsIsoclinicAdditive.valuation_coeff_le` (part 1), `Singularity.T5Isoclinic.IsIsoclinicAdditive.slope_lt_valuation_of_isImmediateOver` and `Singularity.T5Isoclinic.IsIsoclinicAdditive.valuation_eval_eq` (tamnd/singularity-lean#947).

*Proof.* (1) Let $W$ be the set of the roots of $A$ in $\tilde\Omega$. The polynomial $A$ is separable and $A(0) = 0$, so $W$ has $q$ elements, $0 \in W$, and $A = \prod_{w \in W}(X - w)$. For $0 \le i < e$, the coefficient $a_i$ of $X^{p^i}$ is, up to the sign, the sum of the products of $q - p^i$ distinct elements of $W$. A product that contains the root $0$ is $0$. A product of $q - p^i$ nonzero roots has the value $(q - p^i)\kappa$. So $\nu(a_i) \ge (q - p^i)\kappa$. For $i = 0$ exactly one product of $q - 1$ distinct elements of $W$ does not contain $0$, namely the product of all nonzero roots. So $a_0$ is this product up to the sign, and $\nu(a_0) = (q - 1)\kappa$. Since $a_0 \ne 0$, the slope $\kappa$ is a real number.

(2) Put $g = A(X) - A(s) \in L[X]$. Its derivative is $a_0 \ne 0$, so $g$ is separable. Since $A$ is additive, the roots of $g$ are the elements $s + w$ with $w \in W$. For each root $s + w \ne s$ we have $\nu((s + w) - s) = \nu(w) = \kappa$. Assume that $\nu(s) \ge \kappa$. We find $y \in L$ with $\nu(y - s) > \kappa$. If $\nu(s) > \kappa$, put $y = 0$. Let $\nu(s) = \kappa$. Since $L(s)/L$ is immediate, there is $b \in L$ with $\nu(b) = \nu(s)$, and the element $s/b$ of the value $0$ has the residue of some $a \in L$ with $\nu(a) \ge 0$. Then $\nu(s/b - a) > 0$. Put $y = ab \in L$. Then $\nu(s - y) = \nu(b) + \nu(s/b - a) > \kappa$. Now apply Lemma 9.5.27 with $\Omega = \tilde\Omega$, $H = B = L$, the polynomial $g$, its root $s$ and the element $y$: we have $\nu(y - s) > \kappa = \nu(\eta' - s)$ for each root $\eta' \ne s$ of $g$. So $s \in L$, against the hypothesis. Thus $\nu(s) < \kappa$.

(3) The element $s$ is not $0$, because $s \notin L$. For $i < e$, parts 1 and 2 give
$$\nu(a_is^{p^i}) \ge (q - p^i)\kappa + p^i\nu(s) = q\nu(s) + (q - p^i)(\kappa - \nu(s)) > q\nu(s),$$
because $q > p^i$ and $\kappa > \nu(s)$. So the term $s^q$ of $A(s)$ has a value strictly below the values of all other terms, and $\nu(A(s)) = q\nu(s)$. $\square$

For the Artin-Schreier polynomial the lemma says: if $L$ is henselian, $s \notin L$, $s^p - s \in L$ and $L(s)/L$ is immediate, then $\nu(s) < 0$ and $\nu(s^p - s) = p\nu(s)$.

Now we return to the data of Target T5. By Lemma 9.1.2, part 2, the value group $\Gamma$ of $F$ is free of rank $m$, and $F$ is immediate over $K_0$. The henselization $F^h$ is immediate over $F$ (fact (a) of Section 3.45). So $F^h$ is immediate over $K_0$, with the value group $\Gamma$ and the residue field $k$. For $\gamma \in \Gamma$ with $\gamma \ne 0$ let $\operatorname{ord}_p(\gamma)$ be the largest integer $j \ge 0$ with $\gamma \in p^j\Gamma$. It exists: if $\gamma = \sum_in_i\gamma_i$ in a basis $\gamma_1, \dots, \gamma_m$ of $\Gamma$, then $\gamma \in p^j\Gamma$ if and only if $p^j$ divides each $n_i$, and some $n_i$ is not $0$. In the same way $\operatorname{ord}_p(p^e\gamma) = e + \operatorname{ord}_p(\gamma)$ for $e \ge 0$.

Let $U \subseteq F^h$ be finitely generated over $K_0$ of transcendence degree one, and let $u \in U$. An *isoclinic additive move* from $(U, u)$ replaces $(U, u)$ by $(U(u'), u')$, where $u' \in F^h \setminus N(U)$ and $A(u') = u$ for an isoclinic additive polynomial $A$ over $N(U)$. The element $u'$ is a root of $A(X) - u \in N(U)[X]$, and $N(U)$ is algebraic over $U$. So $u'$ is algebraic over $U$, and $U \to U(u')$ is a move on side 1 in the sense of Lemma 9.7.3. In the main case of Setting S with (K) and with $P$ isoclinic additive, the move of Theorem 3.59.14 from $(E, t_1)$ to $(k(x, \eta), \eta)$ is an isoclinic additive move, with $A = P \in K_0[X]$: the root $\eta$ lies in $F^h$ by Theorem 3.59.14, part 1, and $\eta \notin N_1$, because $g$ is irreducible over $N_1 = E^h$ (Proposition 3.59.4) and has the degree $q \ge 2$.

**Theorem 9.5.32 (towers of isoclinic additive moves).** Assume the data of Target T5. Let $U_0 \subseteq F^h$ be finitely generated over $K_0$ of transcendence degree one, and let $s_0 \in U_0$. Let $r \ge 1$, and for $n = 1, \dots, r$ let $(U_n, s_n)$ come from $(U_{n-1}, s_{n-1})$ by an isoclinic additive move with the polynomial $A_n$ of degree $q_n = p^{e_n}$ and slope $\kappa_n$.

1. For each $n$ we have $\nu(s_n) < \kappa_n$ and $\nu(s_{n-1}) = q_n\nu(s_n)$. So $s_0 \ne 0$, and $\nu(s_0) = q_1q_2\cdots q_n\,\nu(s_n)$ for each $n$.
2. If $\nu(s_0) \ne 0$, then $\operatorname{ord}_p\nu(s_n) = \operatorname{ord}_p\nu(s_0) - (e_1 + \dots + e_n)$ for each $n$. This number decreases strictly with $n$, and $r \le e_1 + \dots + e_r \le \operatorname{ord}_p\nu(s_0)$.
3. If $\nu(s_0) = 0$, then $\nu(s_n) = 0$ and $\kappa_n > 0$ for each $n$.
4. Let $(U_n, s_n)_{n \ge 0}$ be an infinite sequence in which each step is an isoclinic additive move with a polynomial $A_n = X^{q_n} + \sum_{i < e_n}a_{n,i}X^{p^i}$. Assume that all coefficients $a_{n,i}$ lie in $K_0$, and that there is a real $\beta > 0$ with $\nu(a_{n,i}) \ge \beta$ for each $n \ge 1$ and each $i < e_n$. Then $\nu(s_0) = 0$, and $s_0$ lies in the closure of $K_0$, that is, $\operatorname{dist}(s_0, K_0) = \infty$.

The bound on the coefficients in part 4 holds if $\kappa_n \ge \beta$ for each $n$, by Lemma 9.5.31, part 1, because $q_n - p^i \ge 1$ for $i < e_n$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Lemma 9.5.31, Lemma 9.1.2 and, in part 4, Theorem 9.13.1. It does not use (FIN), and it does not use the relative degree $[A(U_0) : N(U_0)]$ of Lemma 9.7.3, part 3.

Lean: parts 1 to 3 are `Singularity.T5Isoclinic.IsIsoclinicTower.valuation_eq`, `Singularity.T5Isoclinic.IsIsoclinicTower.exists_pow_iff`, `Singularity.T5Isoclinic.IsIsoclinicTower.sum_lt`, `Singularity.T5Isoclinic.IsIsoclinicTower.length_lt` and `Singularity.T5Isoclinic.IsIsoclinicTower.valuation_eq_one` (tamnd/singularity-lean#947). In Lean, part 2 has the hypothesis that the value of $s_0$ is not a $p^N$-th power of a value of the field. In the data of Target T5 this hypothesis holds by Lemma 9.1.2, and `Singularity.T5Data.exists_length_bound` (tamnd/singularity-lean#966) gives part 2 with no extra hypothesis for a tower that ends in $F^h$. Part 4 is `Singularity.T5IsoclinicLimit.IsInfiniteIsoclinicTower.valuation_zero_eq_one` and `Singularity.T5IsoclinicLimit.IsInfiniteIsoclinicTower.not_hasFiniteDistance`, with the form of the remark below as `Singularity.T5IsoclinicLimit.IsInfiniteIsoclinicTower.not_hasFiniteDistance_of_slope_le` (tamnd/singularity-lean#975). The Lean proof repeats the approximation argument of Theorem 9.13.1 in the valuation form, and it does not go through the normed form of Theorem 9.13.1.

*Proof.* (1) Fix $n$, and put $L = N(U_{n-1})$. It is a henselian field, and it contains $U_{n-1}$. By induction $s_{n-1} \in U_{n-1}$: this holds for $n = 1$, and $s_n \in U_{n-1}(s_n) = U_n$. So $A_n(s_n) = s_{n-1} \in L$, and $s_n \notin L$ by the definition of a move. The field $L(s_n)$ lies in $F^h$, and $L$ contains $K_0$. Both fields have the value group $\Gamma$ and the residue field $k$, because $F^h$ is immediate over $K_0$. So $L(s_n)/L$ is immediate. Lemma 9.5.31, parts 2 and 3, gives $\nu(s_n) < \kappa_n$ and $\nu(s_{n-1}) = \nu(A_n(s_n)) = q_n\nu(s_n)$. The element $s_r$ is not $0$, because $s_r \notin N(U_{r-1})$. So $\nu(s_r)$ is finite, and by induction $\nu(s_0) = q_1\cdots q_n\,\nu(s_n)$ is finite for each $n$. Thus $s_0 \ne 0$.

(2) Let $\nu(s_0) \ne 0$. By part 1, $\nu(s_n) \ne 0$ for each $n$, and $\nu(s_{n-1}) = p^{e_n}\nu(s_n)$. So $\operatorname{ord}_p\nu(s_{n-1}) = e_n + \operatorname{ord}_p\nu(s_n)$, and the formula follows by induction. Each $e_n \ge 1$, so the number decreases strictly. It is not negative, so $e_1 + \dots + e_r \le \operatorname{ord}_p\nu(s_0)$, and $r \le e_1 + \dots + e_r$.

(3) By part 1, $q_1\cdots q_n\,\nu(s_n) = 0$, so $\nu(s_n) = 0$, and $0 = \nu(s_n) < \kappa_n$.

(4) Part 2 applies to the first $r$ steps for each $r$. So $\nu(s_0) \ne 0$ is not possible, and $\nu(s_0) = 0$. We apply Theorem 9.13.1 to the field $V = F^h$ with the subfield $k$. The values are real, because $\Gamma \subseteq \mathbb{R}$. The group $\Gamma$ is free of finite rank, so $\bigcap_jp^j\Gamma = 0$, which is (V1). By Lemma 9.1.2, part 1, $\nu(c) = 0$ for $c \in k^\times$, so $k$ lies in the valuation ring, and the residue field of $F^h$ is $k$. This is (V2). For $n \ge 0$ put $\varphi_n = A_{n+1}$, that is $c_{n,i} = -a_{n+1,i}$, with $\nu(c_{n,i}) \ge \beta$. Then $s_n = \varphi_n(s_{n+1})$ for each $n \ge 0$, so $(s_n)$ is a tower for $(\varphi_n)$. Let $N_0$ be the closure of $K_0$ in $F^h$. It is a closed subfield of $F^h$, and it contains $k$ and all $c_{n,i}$. Theorem 9.13.1, part 3, gives $s_0 \in N_0$. So for each real $\gamma$ there is $c \in K_0$ with $\nu(s_0 - c) > \gamma$, and $\operatorname{dist}(s_0, K_0) = \infty$. $\square$

The proof of part 2 uses only the value group. A move that adjoins a root of an isoclinic additive polynomial divides the value of the generator by a power of $p$, and in the free group $\Gamma$ a nonzero value can be divided by $p$ only finitely many times. This is the argument of Theorem 9.12.7, part 2, and of Theorem 9.13.1, parts 1 and 2. What is new is Lemma 9.5.31, part 2: for a move, that is for $s \notin N(U)$, the value of the new generator lies below the slope, so the leading term of $A$ always fixes the value.

**Corollary 9.5.33 (alternating towers of isoclinic additive moves).** Assume the data of Target T5 with $\lambda_1 < \infty$ and $\lambda_2 < \infty$, for example a field of cell 4. Let $c_1, c_2 \in K_0$, and put $u_0 = t_1 - c_1$ and $v_0 = t_2 - c_2$. Consider a tower of states that starts at $(U_0, V_0) = (E, k(x, t_2))$ with the generators $u_0$ and $v_0$, in which each move is an isoclinic additive move on side 1, from $(U, u)$, or on side 2, from $(V, v)$.

1. If $\nu(u_0) \ne 0$, the tower has at most $\operatorname{ord}_p\nu(u_0)$ moves on side 1. If $\nu(v_0) \ne 0$, it has at most $\operatorname{ord}_p\nu(v_0)$ moves on side 2. So if $\nu(u_0) \ne 0$ and $\nu(v_0) \ne 0$, the tower stops after at most $\operatorname{ord}_p\nu(u_0) + \operatorname{ord}_p\nu(v_0)$ moves.
2. If the polynomials of all moves on side 1 have their coefficients in $K_0$ and the slopes of all of them are at least one real $\beta > 0$, the tower has only finitely many moves on side 1. The same holds for side 2.

Status: a result of this project; the proof in this section has not had an outside reading. It is a consequence of Theorem 9.5.32 and Lemma 9.7.3, part 2. It is a statement about the towers of isoclinic additive moves only. It does not show that the alternating exchange of Section 3.59 consists of such moves, and it does not prove box G8.

Lean: the two sides of the tower separately, in tamnd/singularity-lean#975. Part 1 is `Singularity.T5IsoclinicLimit.exists_length_bound_one` and `Singularity.T5IsoclinicLimit.exists_length_bound_two`. Part 2 is `Singularity.T5IsoclinicLimit.ne_sub_one` and `Singularity.T5IsoclinicLimit.ne_sub_two`. The step from the alternating tower of states to its two sides uses Lemma 9.7.3, part 2, and this step is not in Lean.

*Proof.* The fields $U_0 = k(x, t_1)$ and $V_0 = k(x, t_2)$ are finitely generated over $K_0$ of transcendence degree one, and $h(U_0V_0) = h(F) = F^h$. So $(U_0, V_0)$ is a state. Each isoclinic additive move is a move in the sense of Lemma 9.7.3, so by Lemma 9.7.3, part 2, each step of the tower gives a state again. A move on side 1 does not change $(V, v)$, and a move on side 2 does not change $(U, u)$. So the moves on side 1, in their order, form a sequence as in Theorem 9.5.32 with $U_0 = E$ and $s_0 = u_0 \in E$, and the moves on side 2 form such a sequence with $V_0$ in the place of $U_0$ and $s_0 = v_0 \in V_0$.

(1) This is Theorem 9.5.32, part 2, for each side.

(2) Assume that the tower has infinitely many moves on side 1. By Theorem 9.5.32, part 4, and the remark after it, $\operatorname{dist}(u_0, K_0) = \infty$. But $\nu(u_0 - K_0) = \nu(t_1 - K_0)$, because $c_1 \in K_0$, so $\operatorname{dist}(u_0, K_0) = \lambda_1 < \infty$. This is a contradiction. On side 2, $K_0 \subseteq E$ gives $\operatorname{dist}(v_0, K_0) = \operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, E) = \lambda_2 < \infty$, and the same argument applies. $\square$

**Remark 9.5.34 (where the argument stops).** Corollary 9.5.33 is the termination statement of this section for the alternating exchange. The general case of block (a) of box G8 stays open at the following points.

1. The constants. In the main case of Setting S the polynomial is $g = P(X) - u$ with a monic $P \in K_0[X]$. If $P = A + c$ with $A$ isoclinic additive and $c \in K_0$, the move goes from $u - c$ to $\eta$, and Lemma 9.5.31 gives $\nu(u - c) = q\nu(\eta)$. The value $\nu(u - c)$ can be larger than $\nu(u)$, and then $\operatorname{ord}_p\nu(u)$ says nothing about the next step. Corollary 9.5.33 allows a constant only at the first move on each side, through $c_1$ and $c_2$.
2. The other polynomials. If $A$ is additive and its nonzero roots have more than one value, or if $P$ is not additive, then $\nu(P(\eta))$ is not a function of $\nu(\eta)$ alone. We know no invariant that decreases strictly along such moves.
3. The value $0$. If $\nu(u_0) = 0$, Theorem 9.5.32, part 3, gives only $\kappa_n > 0$. Part 2 of Corollary 9.5.33 needs one lower bound $\beta > 0$ for all slopes and coefficients in $K_0$. We do not know whether a tower with $\kappa_n \to 0$ can be infinite.
4. The polynomial of the exchange. Nothing above shows that the polynomial of a move of the alternating exchange is additive. Lemma 9.7.3, part 3, bounds the number of moves by $\log_p[A(U_0) : N(U_0)]$, and this degree is infinite under (IT') (Proposition 9.5.11). Corollary 9.5.33 gives a bound that does not use (FIN), but only in its class.

So block (a) of box G8 is proved only for the towers of Corollary 9.5.33 and, with constants, of Corollary 9.5.36 below. Box G8 stays open, Target T5 is not proved, and $\mathrm{Res}(p, 4)$ stays open.

We now remove a part of point 1 of Remark 9.5.34. Let $U$ and $u$ be as in the definition of an isoclinic additive move, and let $c \in K_0$. An *affine isoclinic move* from $(U, u)$ with the constant $c$ is an isoclinic additive move from $(U, u - c)$. So it replaces $(U, u)$ by $(U(u'), u')$, where $u' \in F^h \setminus N(U)$ and $A(u') = u - c$ for an isoclinic additive polynomial $A$ over $N(U)$. The pair $(U, u - c)$ is a pair as in the definition, because $c \in K_0 \subseteq U$. In the main case of Setting S with (K) and with $P = A + c$, where $A$ is isoclinic additive and $c \in K_0$, the move of Theorem 3.59.14 from $(E, t_1)$ to $(k(x, \eta), \eta)$ is an affine isoclinic move with the constant $c$, because $A(\eta) = P(\eta) - c = t_1 - c$.

**Proposition 9.5.35 (affine towers with small constants).** Assume the data of Target T5, and let $\beta > 0$ be real. Let $(U_n, s_n)_{n \ge 0}$ be an infinite sequence in which, for each $n \ge 1$, the pair $(U_n, s_n)$ comes from $(U_{n-1}, s_{n-1})$ by an affine isoclinic move with the constant $c_n$ and the polynomial $A_n = X^{q_n} + \sum_{i < e_n}a_{n,i}X^{p^i}$. Thus $s_{n-1} - c_n = A_n(s_n)$. Assume:

- (H1) all coefficients $a_{n,i}$ lie in $K_0$, and $\nu(a_{n,i}) \ge \beta$;
- (H2) all constants $c_n$ lie in $K_0$, and for each $n \ge 1$ there is $b_n \in k$ with $\nu(c_n - b_n) \ge \beta$.

1. $\nu(s_n) \ge 0$ for each $n$.
2. For each $n$ let $\alpha_n \in k$ be the element with the residue of $s_n$. Then $\alpha_{n-1} = \alpha_n^{q_n} + b_n$ for each $n \ge 1$, and $\nu(s_n - \alpha_n) \ge \beta$ for each $n$.
3. The element $s_0$ lies in the closure of $K_0$, that is, $\operatorname{dist}(s_0, K_0) = \infty$.

Condition (H1) holds if all slopes satisfy $\kappa_n \ge \beta$ and all $a_{n,i}$ lie in $K_0$, by Lemma 9.5.31, part 1. With $c_n = 0$ and $b_n = 0$ for each $n$, condition (H2) holds, and part 3 is Theorem 9.5.32, part 4.

Status: a result of this project; the proof in this section has not had an outside reading. The proof is the proof of Theorem 9.13.1, parts 1 to 3, with the constants added. Its cited input is Lemma 9.1.2.

Lean: `Singularity.T5AffineTower.IsAffineIsoclinicTower` is the tower, and part 1 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.valuation_le_one`. Part 2 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_residue`, and part 3 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.not_hasFiniteDistance`, with the slope form `Singularity.T5AffineTower.IsAffineIsoclinicTower.not_hasFiniteDistance_of_slope_le` (tamnd/singularity-lean#980). In Lean the constant of step $n$ has the index $n$, so the Lean constant $c_n$ is the constant $c_{n+1}$ of the statement above. Part 1 in Lean needs only $\nu(c_n) \ge 0$.

*Proof.* We use the facts from the proof of Theorem 9.5.32, part 4. The values of $F^h$ lie in the group $\Gamma$, which is free of finite rank, so $\bigcap_jp^j\Gamma = 0$. Each element of $F^h$ with a value at least $0$ has the residue of exactly one element of $k$. Each $b \in k$ satisfies $b = 0$ or $\nu(b) = 0$. So (H2) gives $\nu(c_n) \ge 0$, and the residue of $c_n$ is the residue of $b_n$. By (H1), each term $a_{n,i}y^{p^i}$ with $\nu(y) \ge 0$ has a value at least $\beta$.

(1) Assume that $\nu(s_{n-1}) < 0$ for some $n \ge 1$. Then $\nu(A_n(s_n)) = \nu(s_{n-1} - c_n) = \nu(s_{n-1})$, because $\nu(c_n) \ge 0$. If $\nu(s_n) \ge 0$, then each term of $A_n(s_n)$ has a value at least $0$, which is false. So $w = \nu(s_n) < 0$. For $i < e_n$ we have $\nu(a_{n,i}s_n^{p^i}) \ge \beta + p^iw > q_nw$, because $w < 0$ and $p^i < q_n$. So $\nu(s_{n-1}) = q_n\nu(s_n)$ with $\nu(s_n) < 0$. The same argument at the index $n + 1$, and so on, gives $\nu(s_{n-1}) = q_nq_{n+1}\cdots q_{n+j}\,\nu(s_{n+j})$ for each $j \ge 0$. So $\nu(s_{n-1}) \in p^{j+1}\Gamma$ for each $j$, and $\nu(s_{n-1}) = 0$. This contradicts $\nu(s_{n-1}) < 0$. The index $n - 1$ runs through all $n \ge 0$, so part 1 holds.

(2) By part 1 the element $\alpha_n$ exists for each $n$. The residue of $s_{n-1} = A_n(s_n) + c_n$ is the residue of $s_n^{q_n} + c_n$, that is the residue of $\alpha_n^{q_n} + b_n$. This element lies in $k$, so it is $\alpha_{n-1}$. Put $z_n = s_n - \alpha_n$, so $\nu(z_n) > 0$. Since $A_n$ is additive,
$$z_{n-1} = A_n(\alpha_n) + A_n(z_n) + c_n - \alpha_n^{q_n} - b_n = z_n^{q_n} + \sum_{i < e_n}a_{n,i}\alpha_n^{p^i} + \sum_{i < e_n}a_{n,i}z_n^{p^i} + (c_n - b_n).$$
All terms except $z_n^{q_n}$ have a value at least $\beta$. Assume that $\nu(z_{n-1}) < \beta$. Then $\nu(z_{n-1}) = q_n\nu(z_n)$, so $z_n \ne 0$ and $0 < \nu(z_n) < \beta$. The same argument at the index $n + 1$, and so on, gives $\nu(z_{n-1}) \in p^{j+1}\Gamma$ for each $j$, so $\nu(z_{n-1}) = 0$. This contradicts $\nu(z_{n-1}) > 0$. So $\nu(z_n) \ge \beta$ for each $n$.

(3) We show by induction on $j \ge 1$: there are elements $y_n^{(j)} \in K_0$, for $n \ge 0$, with $\nu(s_n - y_n^{(j)}) \ge j\beta$ for each $n$. For $j = 1$ take $y_n^{(1)} = \alpha_n$. It lies in $k \subseteq K_0$, and part 2 gives the bound. Given the elements $y_n^{(j)}$, put $y_{n-1}^{(j+1)} = A_n(y_n^{(j)}) + c_n$ for $n \ge 1$. It lies in $K_0$ by (H1) and (H2). Put $w = s_n - y_n^{(j)}$, so $\nu(w) \ge j\beta > 0$. Since $A_n$ is additive,
$$s_{n-1} - y_{n-1}^{(j+1)} = A_n(s_n) - A_n(y_n^{(j)}) = A_n(w) = w^{q_n} + \sum_{i < e_n}a_{n,i}w^{p^i}.$$
Here $\nu(w^{q_n}) \ge q_nj\beta \ge (j + 1)\beta$ and $\nu(a_{n,i}w^{p^i}) \ge \beta + j\beta$. So $\nu(s_{n-1} - y_{n-1}^{(j+1)}) \ge (j + 1)\beta$ for each $n \ge 1$, which covers each index $n - 1 \ge 0$. Since $j\beta \to \infty$, the set $\nu(s_0 - K_0)$ is not bounded, and $\operatorname{dist}(s_0, K_0) = \infty$. $\square$

**Corollary 9.5.36 (affine towers stop when the distances are finite).** Assume the data of Target T5, and let $c \in K_0$.

1. If $\lambda_1 < \infty$, there is no infinite sequence as in Proposition 9.5.35 with $s_0 = t_1 - c$.
2. If $\lambda_2 < \infty$, there is no infinite sequence as in Proposition 9.5.35 with $s_0 = t_2 - c$.

Status: a result of this project; the proof in this section has not had an outside reading. It is a consequence of Proposition 9.5.35.

Lean: `Singularity.T5AffineTower.IsAffineIsoclinicTower.ne_sub_one` (part 1) and `Singularity.T5AffineTower.IsAffineIsoclinicTower.ne_sub_two` (part 2), with the general form `Singularity.T5AffineTower.IsAffineIsoclinicTower.ne_sub_of_hasFiniteDistance` (tamnd/singularity-lean#980).

*Proof.* (1) Since $c \in K_0$, we have $\nu(t_1 - c - K_0) = \nu(t_1 - K_0)$, so $\operatorname{dist}(t_1 - c, K_0) = \lambda_1 < \infty$. This contradicts Proposition 9.5.35, part 3. (2) Since $K_0 \subseteq E$ and $c \in K_0$, each value $\nu(t_2 - c - d)$ with $d \in K_0$ is a value $\nu(t_2 - d')$ with $d' = c + d \in E$. So $\operatorname{dist}(t_2 - c, K_0) \le \lambda_2 < \infty$, and Proposition 9.5.35, part 3, gives the contradiction. $\square$

**Remark 9.5.37 (what Corollary 9.5.36 adds).** Corollary 9.5.33, part 2, allows a constant only at the first move on each side. Corollary 9.5.36 allows a constant at each move, so it covers the moves of point 1 of Remark 9.5.34 whose constants lie within $\beta$ of $k$. Since $\nu(b) = 0$ for $b \in k^\times$, condition (H2) on $c_n$ says: $\nu(c_n) \ge \beta$, or $\nu(c_n) = 0$ and $c_n$ lies within $\beta$ of an element of $k^\times$. It does not cover a constant with $0 < \nu(c_n) < \beta$ or with $\nu(c_n) < 0$. The proof of Proposition 9.5.35 uses only the equations $s_{n-1} - c_n = A_n(s_n)$, the bounds (H1) and (H2), and the facts that $s_n \in F^h$ and that $A_n$ is additive. It does not use Lemma 9.5.31, part 2. Points 2, 3 and 4 of Remark 9.5.34 stay open, so box G8 stays open, Target T5 is not proved, and $\mathrm{Res}(p, 4)$ stays open.

### The distance to $K_0$ along an affine tower

This part asks three questions on affine towers. What happens when $m = 1$, where the value group is discrete? Can the uniform bound $\beta$ of Proposition 9.5.35 hold along an infinite tower? What do the constants of negative value do? The main tool is Lemma 9.5.31, part 2, applied to the new generator minus an element of the base. It bounds the distance of each new generator to $K_0$ by the slope.

**Proposition 9.5.38 (the distance to $K_0$ along an affine tower).** Assume the data of Target T5. Let $(U_n, s_n)$ be a finite or infinite sequence, indexed by $n = 0, 1, 2, \dots$, in which for each index $n \ge 1$ the pair $(U_n, s_n)$ comes from $(U_{n-1}, s_{n-1})$ by an affine isoclinic move with the constant $c_n \in K_0$ and the polynomial $A_n = X^{q_n} + \sum_{i < e_n}a_{n,i}X^{p^i}$ over $N(U_{n-1})$ of the slope $\kappa_n$. Put $\mu_n = \operatorname{dist}(s_n, K_0)$.

1. For each index $n \ge 1$ and each $d \in N(U_{n-1})$ we have $\nu(s_n - d) < \kappa_n$ and $\nu(s_{n-1} - c_n - A_n(d)) = q_n\nu(s_n - d)$. In particular $\nu(s_{n-1} - c_n) = q_n\nu(s_n)$, and $\mu_n$ is a real number with $\mu_n \le \kappa_n$. So $s_n$ does not lie in the closure of $K_0$.
2. Let all coefficients $a_{n,i}$ lie in $K_0$. Then $\mu_{n-1} \ge q_n\mu_n$ and $\mu_n \le \kappa_1/(q_2q_3\cdots q_n)$ for each index $n \ge 1$. If the sequence is infinite, then for each real $\beta > 0$ there is an $n_\beta$ with $\mu_n < \beta$ for each $n \ge n_\beta$.
3. Let the sequence be infinite, and let $\nu(c_n) \ge 0$ for each $n \ge 1$. Then $\nu(s_n) \ge 0$ for each $n \ge 0$ and $\kappa_n > 0$ for each $n \ge 1$. Each coefficient $a_{n,i}$ is $0$ or has a positive value.
4. Let $m = 1$. Then there is no affine isoclinic move from any pair $(U, u)$, so the sequence has only the term $(U_0, s_0)$.

Status: a result of this project; the proof in this section has not had an outside reading. Its cited input is Lemma 9.5.31, Lemma 9.1.2 and, in part 4, Theorem 9.2.4, part 1. Parts 1 to 3 do not use the distances $\lambda_1$ and $\lambda_2$.

Lean: part 1 is `Singularity.T5Isoclinic.IsIsoclinicMove.slope_lt_valuation_sub` and `Singularity.T5Isoclinic.IsIsoclinicMove.valuation_sub_eval_eq`, with the finite distance `Singularity.T5Isoclinic.IsIsoclinicMove.hasFiniteDistance`. Part 2 is in Lean for single elements, as `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_valuation_sub_eq`, and its last claim, that $\mu_n < \beta$ for large $n$, is `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_forall_lt_valuation_sub` (tamnd/singularity-lean#1001). Part 3 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.slope_lt_one` and `Singularity.T5AffineTower.IsAffineIsoclinicTower.valuation_coeff_lt_one` (tamnd/singularity-lean#998). Part 4 is not in Lean. The Lean forms that compare with $K_0$ have the hypothesis that $K_0$ is a subfield of the base field of the move.

*Proof.* Fix an index $n \ge 1$, put $L = N(U_{n-1})$, and let $d \in L$. As in the proof of Theorem 9.5.32, part 1, the field $L$ is henselian, $s_{n-1} \in U_{n-1} \subseteq L$, and $L(s_n)/L$ is immediate, because $F^h$ is immediate over $K_0$ and $K_0 \subseteq L$. Put $w = s_n - d$. Then $L(w) = L(s_n)$, and $w \notin L$, because $s_n \notin L$ and $d \in L$. Since $A_n$ is additive, $A_n(w) = A_n(s_n) - A_n(d) = s_{n-1} - c_n - A_n(d)$. This element lies in $L$, because $A_n$ has its coefficients in $L$ and $c_n \in K_0 \subseteq L$.

(1) Lemma 9.5.31, parts 2 and 3, for the field $L$, the polynomial $A_n$ and the element $w$, gives $\nu(w) < \kappa_n$ and $\nu(A_n(w)) = q_n\nu(w)$. This is the first claim. The case $d = 0$ gives $\nu(s_{n-1} - c_n) = q_n\nu(s_n)$. Each $d \in K_0$ lies in $L$, so $\nu(s_n - d) < \kappa_n$ for each $d \in K_0$, and $\mu_n \le \kappa_n$. The slope $\kappa_n$ is a real number by Lemma 9.5.31, part 1. Also $s_n \ne 0$, because $0 \in L$, so $\mu_n \ge \nu(s_n) > -\infty$. Thus $\mu_n$ is real, and $s_n$ is not in the closure of $K_0$.

(2) Let $d \in K_0$. Then $c_n + A_n(d)$ lies in $K_0$, and part 1 gives $\nu(s_{n-1} - (c_n + A_n(d))) = q_n\nu(s_n - d)$. So $\mu_{n-1} \ge q_n\nu(s_n - d)$ for each $d \in K_0$, and $\mu_{n-1} \ge q_n\mu_n$. Each $q_j$ is positive, so induction on $n$ gives $\mu_1 \ge q_2q_3\cdots q_n\,\mu_n$ for each $n \ge 1$. With $\mu_1 \le \kappa_1$ from part 1 we get $\mu_n \le \kappa_1/(q_2\cdots q_n)$. Now let the sequence be infinite, and let $\beta > 0$. If $\kappa_1 \le 0$, then $\mu_n \le 0 < \beta$ for each $n$. If $\kappa_1 > 0$, then $\mu_n \le \kappa_1/2^{n-1}$, because $q_j \ge p \ge 2$, and this is less than $\beta$ for large $n$.

(3) Assume that $\nu(s_{n-1}) < 0$ for some $n \ge 1$. Then $\nu(s_{n-1} - c_n) = \nu(s_{n-1})$, because $\nu(c_n) \ge 0$. By part 1, $q_n\nu(s_n) = \nu(s_{n-1}) < 0$, so $\nu(s_n) < 0$. The same argument at the index $n + 1$, and so on, gives $\nu(s_{n-1}) = q_nq_{n+1}\cdots q_{n+j}\,\nu(s_{n+j})$ for each $j \ge 0$. Here $\nu(s_{n+j}) \in \Gamma$, because $s_{n+j} \ne 0$ and $F^h$ has the value group $\Gamma$. So $\nu(s_{n-1}) \in p^{j+1}\Gamma$ for each $j$. The group $\Gamma$ is free of finite rank, so $\bigcap_jp^j\Gamma = 0$, and $\nu(s_{n-1}) = 0$. This contradicts $\nu(s_{n-1}) < 0$. So $\nu(s_n) \ge 0$ for each $n \ge 0$. By part 1 with $d = 0$, $\kappa_n > \nu(s_n) \ge 0$ for each $n \ge 1$. By Lemma 9.5.31, part 1, $\nu(a_{n,i}) \ge (q_n - p^i)\kappa_n > 0$ for each $i < e_n$, because $q_n > p^i$.

(4) Let $m = 1$. Assume that there is an affine isoclinic move from a pair $(U, u)$, with the polynomial $A$ of the slope $\kappa$ and the new generator $u'$. The two pairs $(U, u)$ and $(U(u'), u')$ form a sequence as in the statement. So part 1 gives $\nu(u' - d) < \kappa$ for each $d \in K_0$. By Theorem 9.2.4, part 1, $K_0$ is dense in $F$. The closure $\bar K_0$ is closed in $\hat F$ and contains $F$, so $\bar K_0 = \hat F$. The element $u'$ lies in $F^h \subseteq \hat F = \bar K_0$, so there is $d \in K_0$ with $\nu(u' - d) > \kappa$. This is a contradiction. $\square$

For the Artin-Schreier polynomial $X^p - X$ the slope is $0$, and part 1 says that the generator of an Artin-Schreier move has a distance at most $0$ to the henselian base $N(U)$. Part 4 agrees with Theorem 9.2.4, part 3: for $m = 1$ Setting S does not occur. So Theorem 9.5.32, Corollary 9.5.33 and Proposition 9.5.35 have content only for $m \ge 2$, like cell 4 (Section 9.1). For $m = 1$ the value group $\Gamma = \mathbb{Z}\nu(x_1)$ is discrete, and each element of $K_0$ with a positive value has a value at least $|\nu(x_1)|$. So a uniform bound $\beta = |\nu(x_1)|$ comes for free (Proposition 9.5.40 below, with $K' = K_0$). Part 4 shows more: for $m = 1$ there is no move at all.

**Corollary 9.5.39 (no infinite tower with a uniform bound).** Assume the data of Target T5, with no condition on $\lambda_1$ and $\lambda_2$.

1. There is no infinite sequence as in Proposition 9.5.35. That is, for no real $\beta > 0$ does an infinite sequence of affine isoclinic moves satisfy (H1) and (H2).
2. Consider a tower of states as in Corollary 9.5.33, with any $c_1, c_2 \in K_0$, but without the hypotheses $\lambda_1 < \infty$ and $\lambda_2 < \infty$. If the polynomials of all moves on side 1 have their coefficients in $K_0$ and slopes at least one real $\beta > 0$, then the tower has only finitely many moves on side 1. The same holds for side 2.
3. Let $(U_n, s_n)_{n \ge 0}$ be an infinite sequence of affine isoclinic moves in which all coefficients $a_{n,i}$ and all constants $c_n$ lie in $K_0$, and $\nu(c_n) \ge 0$ for each $n \ge 1$. For each $n \ge 1$ let $\rho_n \in k$ be the element with the residue of $c_n$. Then the coefficients $a_{n,i} \ne 0$ and the differences $c_n - \rho_n \ne 0$ have positive values, and the infimum of these values is $0$.

Status: a result of this project; the proof in this section has not had an outside reading. It is a consequence of Propositions 9.5.35 and 9.5.38 and of Lemma 9.5.31, part 1.

Lean: part 1 is `Singularity.T5AffineTower.not_isAffineIsoclinicTower`, and for the towers without constants `Singularity.T5IsoclinicLimit.not_isInfiniteIsoclinicTower`. Part 2 is `Singularity.T5IsoclinicLimit.not_isInfiniteIsoclinicTower_of_slope_le`, for the moves of one side (tamnd/singularity-lean#998). The Lean forms have the hypothesis that $K_0$ is a subfield of the base field of the first move. Part 3 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_residue_const`, with the last claim alone as `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_lt_valuation_coeff_or_sub` (tamnd/singularity-lean#1001).

*Proof.* (1) Assume that such a sequence exists for some $\beta > 0$. By (H1), all coefficients lie in $K_0$, so Proposition 9.5.38, part 2, gives an index $n$ with $\mu_n < \beta$. By Proposition 9.5.35, part 2, there is $\alpha_n \in k$ with $\nu(s_n - \alpha_n) \ge \beta$. Since $k \subseteq K_0$, this gives $\mu_n \ge \beta$. This is a contradiction.

(2) The proof of Corollary 9.5.33 shows that the moves on side 1, in their order, form a sequence as in Theorem 9.5.32. This part of that proof does not use $\lambda_1$ and $\lambda_2$. Assume that there are infinitely many moves on side 1. Each of them is an affine isoclinic move with the constant $0$. For $i < e_n$, Lemma 9.5.31, part 1, gives $\nu(a_{n,i}) \ge (q_n - p^i)\kappa_n \ge \kappa_n \ge \beta$, because $q_n - p^i \ge 1$ and $\kappa_n > 0$. So (H1) holds, and (H2) holds with $b_n = 0$. This contradicts part 1. The proof for side 2 is the same.

(3) Each $\rho_n$ exists, because $\nu(c_n) \ge 0$ and the residue field of $K_0$ is $k$ (Lemma 9.1.2, part 1). By the choice of $\rho_n$, the difference $c_n - \rho_n$ is $0$ or has a positive value. By Proposition 9.5.38, part 3, each $a_{n,i} \ne 0$ has a positive value. The set of these values is not empty, because $a_{n,0} \ne 0$. Let $\beta$ be its infimum, and assume that $\beta > 0$. Then $\nu(a_{n,i}) \ge \beta$ for each $n$ and $i$, also when $a_{n,i} = 0$, so (H1) holds. Also $\nu(c_n - \rho_n) \ge \beta$ for each $n$, also when $c_n = \rho_n$, so (H2) holds with $b_n = \rho_n$. This contradicts part 1. So $\beta = 0$. $\square$

Part 1 shows that the hypotheses of Theorem 9.5.32, part 4, and of Proposition 9.5.35 are never met in the data of Target T5. Those results are true, and their content is part 1. In particular Corollary 9.5.33, part 2, and Corollary 9.5.36 hold with no hypothesis on $\lambda_1$ and $\lambda_2$. What stops an infinite tower is the henselian base, and not the finite distance of $t_1$ or $t_2$. Lemma 9.5.31, part 2, keeps each new generator at a distance at most $\kappa_n$ from $K_0$, while (H1) and (H2) would put each generator in the closure of $K_0$. Part 3 says what an infinite tower with constants of value at least $0$ needs: coefficients or constants whose values come arbitrarily close to $0$. This is the precise form of point 3 of Remark 9.5.34.

**Proposition 9.5.40 (coefficients in a subfield with discrete values).** Assume the data of Target T5. Let $K'$ be a subfield of $K_0$ with $k \subseteq K'$, and let $\gamma' > 0$ be a real number such that $\nu(y) \ge \gamma'$ for each $y \in K'$ with $\nu(y) > 0$.

1. There is no infinite sequence of affine isoclinic moves in which all coefficients $a_{n,i}$ and all constants $c_n$ lie in $K'$, and $\nu(c_n) \ge 0$ for each $n \ge 1$.
2. Consider a tower of states as in Corollary 9.5.33, with any $c_1, c_2 \in K_0$, but without the hypotheses $\lambda_1 < \infty$ and $\lambda_2 < \infty$. If the polynomials of all moves on side 1 have their coefficients in $K'$, then the tower has only finitely many moves on side 1. The same holds for side 2.

The statement has no bound on the slopes. For each $a \in \mathbb{Z}^m$ with $a \ne 0$, the field $K' = k(x^a)$ satisfies the hypothesis with $\gamma' = |\nu(x^a)|$ (Exercise 6). For $m = 1$ the field $K' = K_0$ satisfies it with $\gamma' = |\nu(x_1)|$, but then there is no move at all (Proposition 9.5.38, part 4).

Status: a result of this project; the proof in this section has not had an outside reading. It is a consequence of Proposition 9.5.38, part 3, Corollary 9.5.39, part 1, and Lemma 9.1.2, part 1.

Lean: part 1 is `Singularity.T5AffineTower.not_isAffineIsoclinicTower_of_discrete`, and part 2 is `Singularity.T5IsoclinicLimit.not_isInfiniteIsoclinicTower_of_discrete`, for the moves of one side, with the helper `Singularity.T5Data.exists_valuation_sub_le` (tamnd/singularity-lean#998). In Lean, $K'$ is an intermediate field of $k \subseteq K_0$, and the bound $\gamma'$ is a value less than $1$ of the multiplicative valuation. The case $m = 1$, $K' = K_0$ is `Singularity.T5AffineTower.not_isAffineIsoclinicTower_of_fin_one`.

*Proof.* (1) Assume that such a sequence exists. By Proposition 9.5.38, part 3, each $a_{n,i}$ is $0$ or has a positive value. Since $a_{n,i} \in K'$, we get $\nu(a_{n,i}) \ge \gamma'$ in both cases. Since $K' \subseteq K_0$, this is (H1) with $\beta = \gamma'$. Now fix $n \ge 1$. If $\nu(c_n) > 0$, which includes $c_n = 0$, put $b_n = 0$. Then $\nu(c_n - b_n) = \nu(c_n) \ge \gamma'$. If $\nu(c_n) = 0$, the residue field of $K_0$ is $k$ (Lemma 9.1.2, part 1), so there is $b_n \in k$ with the residue of $c_n$. Then $c_n - b_n$ lies in $K'$, because $k \subseteq K'$. It is $0$ or has a positive value, so $\nu(c_n - b_n) \ge \gamma'$. So (H2) holds with $\beta = \gamma'$. This contradicts Corollary 9.5.39, part 1.

(2) As in the proof of Corollary 9.5.39, part 2, the moves on side 1 form a sequence of affine isoclinic moves with the constants $0 \in K'$. If there are infinitely many of them, this contradicts part 1. The proof for side 2 is the same. $\square$

The positive values of $k(x_1)$ are at least $|\nu(x_1)|$, also when $m \ge 2$. So, for example, a tower of states whose moves on side 1 all have polynomials $X^{q_n} + \sum_ia_{n,i}X^{p^i}$ with $a_{n,i} \in k(x_1)$ has only finitely many moves on side 1, whatever the slopes.

We now turn to the constants of negative value. The tool is a change of the generators by elements of $K_0$. Let $(U_n, s_n)_{n \ge 0}$ be a sequence of affine isoclinic moves with the constants $c_n$ and the polynomials $A_n$, and let $d_n \in K_0$ for $n \ge 0$. Since $A_n$ is additive,
$$s_{n-1} - d_{n-1} = A_n(s_n - d_n) + \bigl(c_n + A_n(d_n) - d_{n-1}\bigr).$$
So the shift of one generator changes the constant of the move before it and the constant of the move after it.

**Proposition 9.5.41 (shifts and constants of negative value).** Assume the data of Target T5. Let $(U_n, s_n)_{n \ge 0}$ be an infinite sequence of affine isoclinic moves with the constants $c_n$ and the polynomials $A_n$, and let all coefficients $a_{n,i}$ and all constants $c_n$ lie in $K_0$, with no condition on their values. Put $\mu_n = \operatorname{dist}(s_n, K_0)$.

1. Let $(d_n)_{n \ge 0}$ be a sequence in $K_0$, and put $s'_n = s_n - d_n$. Then $(U_n, s'_n)_{n \ge 0}$ is again such a sequence, with the same polynomials $A_n$ and the constants $c'_n = c_n + A_n(d_n) - d_{n-1} \in K_0$. The distances $\operatorname{dist}(s'_n, K_0)$ are the numbers $\mu_n$. We call it the *shift* by $(d_n)$.
2. The following conditions are equivalent.
   - (a) Some shift has $\nu(c'_n) \ge 0$ for each $n \ge 1$.
   - (b) Some shift has $\nu(c'_n) \ge 0$ for each $n$ larger than some $n_1$.
   - (c) $\mu_n > 0$ for each $n \ge 0$.
   - (d) $\mu_n > 0$ for infinitely many $n$.
   - (e) For each $n \ge 0$ there is $d \in K_0$ with $\nu(s_n - d) \ge 0$.
3. Let the conditions of part 2 hold. Then $\mu_n$ tends to $0$. A shift as in (a) has $\nu(s'_n) \ge 0$ and $\kappa_n > 0$ for each $n$, and its coefficients and constants satisfy Corollary 9.5.39, part 3.
4. Let the conditions of part 2 fail. Then there is $n_0 \ge 1$ such that $\nu(s_n - d) < 0$ for each $n \ge n_0$ and each $d \in K_0$. So each shift has $\nu(s'_n) < 0$ for each $n \ge n_0$, and $\nu(c'_n) < 0$ for infinitely many $n$.

Status: a result of this project; the proof in this section has not had an outside reading. Its cited input is Proposition 9.5.38, Corollary 9.5.39 and Lemma 9.2.2, part 1. It does not decide which case of parts 3 and 4 occurs, and it does not show that an infinite sequence of either kind exists.

Lean: part 1 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.sub`, with the new constants `Singularity.T5AffineTower.shiftConst`, the move form `Singularity.T5Isoclinic.IsIsoclinicMove.sub` and the equal distances `Singularity.T5AffineTower.image_valuation_sub_sub`. Part 2 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.tfae`. Part 3 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_forall_lt_valuation_sub`, `Singularity.T5AffineTower.IsAffineIsoclinicTower.slope_lt_one_of_shiftConst` and `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_residue_shiftConst`, and part 4 is `Singularity.T5AffineTower.IsAffineIsoclinicTower.exists_one_lt_valuation_sub` (tamnd/singularity-lean#1001). In Lean, $\mu_n > 0$ is the statement that $\nu(s_n - y) > 0$ for some $y \in K_0$, the Lean constant $c_n$ is the constant $c_{n+1}$ of the statement above, and $K_0$ is a subfield of the base field of each move.

*Proof.* We use one fact on distances. For each $n \ge 0$ the field $K_0(s_n) \subseteq F^h$ is immediate over $K_0$. So if $s_n \notin K_0$, then Lemma 9.2.2, part 1, shows that the set $\nu(s_n - K_0)$ has no largest element, and each value $\nu(s_n - d)$ with $d \in K_0$ is less than $\mu_n$. For $n \ge 1$ we have $s_n \notin K_0$, because $s_n \notin N(U_{n-1})$.

(1) The element $s'_n$ lies in $U_n$, because $d_n \in K_0 \subseteq U_n$, and $U_{n-1}(s'_n) = U_{n-1}(s_n) = U_n$. Also $s'_n \in F^h \setminus N(U_{n-1})$, because $d_n \in N(U_{n-1})$. The displayed identity above gives $A_n(s'_n) = s'_{n-1} - c'_n$. The constant $c'_n$ lies in $K_0$, because $c_n$, $d_n$, $d_{n-1}$ and the coefficients of $A_n$ lie in $K_0$. So each step is an affine isoclinic move with the constant $c'_n$. The sets $\nu(s'_n - K_0)$ and $\nu(s_n - K_0)$ are equal, because $d_n \in K_0$. So the distances agree.

(2) (a) gives (b) with $n_1 = 0$. Assume (b). The sequence $(U_n, s'_n)_{n \ge n_1}$ is an infinite sequence of affine isoclinic moves whose constants have values at least $0$. Proposition 9.5.38, part 3, gives $\nu(s'_n) \ge 0$ for each $n \ge n_1$. So $\mu_n \ge \nu(s_n - d_n) \ge 0$ for $n \ge n_1$. For $n \ge \max(n_1, 1)$ the fact above gives $\mu_n > \nu(s_n - d_n) \ge 0$. This is (d). Assume (d), and let $n \ge 0$. Choose $N \ge n$ with $\mu_N > 0$. Proposition 9.5.38, part 2, gives $\mu_n \ge q_{n+1}\cdots q_N\,\mu_N > 0$. This is (c). Assume (c). Then for each $n$ there is $d \in K_0$ with $\nu(s_n - d) > 0$, by the definition of the supremum. This is (e). Assume (e), and choose $d_n \in K_0$ with $\nu(s_n - d_n) \ge 0$ for each $n \ge 0$. Take the shift by $(d_n)$. By part 1, $c'_n = s'_{n-1} - A_n(s'_n)$. Proposition 9.5.38, part 1, applied to the shift with $d = 0$, gives $\nu(A_n(s'_n)) = \nu(s'_{n-1} - c'_n) = q_n\nu(s'_n) \ge 0$. Also $\nu(s'_{n-1}) \ge 0$. So $\nu(c'_n) \ge 0$ for each $n \ge 1$. This is (a).

(3) By (c), $\mu_n > 0$ for each $n$. By Proposition 9.5.38, part 2, for each $\beta > 0$ we have $\mu_n < \beta$ for large $n$. So $\mu_n$ tends to $0$. A shift as in (a) is an infinite sequence with all constants of value at least $0$, so Proposition 9.5.38, part 3, gives $\nu(s'_n) \ge 0$ and $\kappa_n > 0$, and Corollary 9.5.39, part 3, applies to it.

(4) Condition (d) fails, so there is $n_0 \ge 1$ with $\mu_n \le 0$ for each $n \ge n_0$. By the fact above, $\nu(s_n - d) < \mu_n \le 0$ for each such $n$ and each $d \in K_0$. This gives $\nu(s'_n) < 0$ for each shift and each $n \ge n_0$. Condition (b) fails, so each shift has $\nu(c'_n) < 0$ for infinitely many $n$. $\square$

So part 1 of Proposition 9.5.35 does not survive the constants of negative value in its literal form. The value $\nu(s_n)$ is not invariant under a shift, and $\nu(s_n) < 0$ can come from a shift by elements $d_n$ of negative value. The invariant form of part 1 is condition (c), $\mu_n > 0$. The relation $\nu(s_{n-1} - c_n) = q_n\nu(s_n)$ holds in all cases (Proposition 9.5.38, part 1). A negative value $\nu(s_n)$ forces $\nu(s_{n-1} - c_n) < 0$, so $\nu(s_{n-1}) < 0$ or $\nu(c_n) < 0$.

**Remark 9.5.42 (what stays open).** Propositions 9.5.38, 9.5.40 and 9.5.41 and Corollary 9.5.39 change the open points of Remark 9.5.34 as follows.

1. The case $m = 1$. There is no affine isoclinic move (Proposition 9.5.38, part 4). So the case $m = 1$ adds nothing to box G8, as for cell 4 (Section 9.1).
2. Small values for $m \ge 2$. Let $m \ge 2$, and put $\theta = \nu(x_2)/\nu(x_1)$. It is irrational, because $\nu(x_1)$ and $\nu(x_2)$ are linearly independent over $\mathbb{Q}$. Let $\pi_j/\sigma_j$ be the convergents of the continued fraction of $\theta$, with $\sigma_j \ge 1$. The classical estimate $|\theta - \pi_j/\sigma_j| < 1/(\sigma_j\sigma_{j+1})$ gives $0 < |\sigma_j\theta - \pi_j| < 1/\sigma_{j+1}$, and $\sigma_j$ tends to $\infty$. The monomial $y_j = x_1^{-\pi_j}x_2^{\sigma_j}$ has the value $\nu(x_1)(\sigma_j\theta - \pi_j)$, and $|\nu(y_j)| < |\nu(x_1)|/\sigma_{j+1}$. Let $z_j$ be $y_j$ or $y_j^{-1}$, so that $\nu(z_j) > 0$. Then $\nu(z_j)$ tends to $0$. For $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$ the convergents $7/5$, $17/12$ and $41/29$ give the monomials $x_1^{-7}x_2^5$, $x_1^{17}x_2^{-12}$ and $x_1^{-41}x_2^{29}$, with the values $5\sqrt2 - 7 \approx 0.0711$, $17 - 12\sqrt2 \approx 0.0294$ and $29\sqrt2 - 41 \approx 0.0122$. So $K_0$ does not satisfy the hypothesis of Proposition 9.5.40, and the isoclinic polynomials $X^p - z_jX$ have slopes $\nu(z_j)/(p - 1)$ that tend to $0$. By Corollary 9.5.39, part 3, an infinite tower with coefficients and constants in $K_0$ and constants of value at least $0$ needs such values. The question is whether such a tower exists in $F^h$. This is point 3 of Remark 9.5.34, in a sharper form. Corollary 9.5.49 below answers it: such towers exist. In them the slope is fixed, and the values of the constants tend to $0$. In the notation of Theorem 9.5.48, all constants have positive values if $\mu = \zeta$, or if $0 < \mu < \zeta$ and $\varepsilon_0 > 0$ is chosen. For $0 < \mu < \zeta$ and $\varepsilon_0 < 0$ the first constant $c_1$ has a negative value.
3. The constants of negative value. Proposition 9.5.41 splits an infinite tower with coefficients and constants in $K_0$ into two cases. In the first case a shift has constants of value at least $0$, and the question is the question of point 2. In the second case each shift has $\nu(s'_n) < 0$ from some index on and infinitely many constants of negative value. The residues of Proposition 9.5.35, part 2, then do not exist, and the results above give no argument for this case. The question is whether an infinite tower of affine isoclinic moves in the data of Target T5 with coefficients and constants in $K_0$ exists in either case. Proposition 9.5.43 below shows that the case is fixed by the sign of $\operatorname{dist}(s_0, K_0)$. Corollary 9.5.49 below answers the question: such towers exist in both cases.
4. Points 2 and 4 of Remark 9.5.34 are not touched by these results.

So block (a) of box G8 is still open. Box G8 stays open, Target T5 is not proved, and $\mathrm{Res}(p, 4)$ stays open.

### Exact distances and infinite affine towers

This part answers the existence question of Remark 9.5.42. First we show that the distances to $K_0$ along an affine tower with coefficients and constants in $K_0$ shrink exactly by the degrees (Proposition 9.5.43). So the sign of $\mu_0$ decides the case of Proposition 9.5.41. Next we show that a generator of transcendental type whose distances to $K_0$ stay below the slope always gives a move (Lemmas 9.5.44 and 9.5.45 and Corollary 9.5.46). The proof uses only the uniqueness of henselizations. Last, we build infinite towers in a field of Hahn series, with one fixed polynomial $X^p - zX$ and monomial constants (Lemma 9.5.47 and Theorem 9.5.48), and we put them into data of Target T5 in both cases (Corollary 9.5.49). As a consequence, (IT') holds for explicit bases $h(k(x, u))$. Remark 9.5.50 states what this changes and what stays open.

**Proposition 9.5.43 (the distances along an affine tower are exact).** Assume the data of Target T5. Let $(U_n, s_n)$ be a finite or infinite sequence of affine isoclinic moves as in Proposition 9.5.38, with at least one move. Let all coefficients $a_{n,i}$ and all constants $c_n$ lie in $K_0$, and put $\mu_n = \operatorname{dist}(s_n, K_0)$.

1. For each index $n \ge 1$ the element $s_n$ is transcendental over $K_0$, and $\nu(s_n - a) < \mu_n$ for each $a \in \tilde\Omega$ that is algebraic over $K_0$.
2. For each index $n \ge 1$ we have $\mu_{n-1} = q_n\mu_n$. So $\mu_0$ is a real number, and $\mu_n = \mu_0/(q_1q_2\cdots q_n)$ for each index $n$.
3. Let the sequence be infinite. The conditions of Proposition 9.5.41, part 2, hold if and only if $\mu_0 > 0$. If they fail, then $\mu_n \le 0$ for each $n \ge 0$, and Proposition 9.5.41, part 4, holds with $n_0 = 1$.

Status: a result of this project; the proof in this section has not had an outside reading. Its cited input is Proposition 9.5.38, Proposition 9.8.6 and its proof, Lemma 9.6.1, part 1, Lemmas 9.1.2 and 9.1.3, Lemma 3.52.1, part 1, and Volume 5, Corollary 4.5.6, which says that $K_0^h$ is algebraically maximal.

This statement is not in Lean.

*Proof.* A move exists, so $m \ne 1$ by Proposition 9.5.38, part 4, and $m \ne 0$ by Lemma 9.1.3. So $m \ge 2$.

(1) Fix $n \ge 1$, and let $K$ be the henselization of $K_0$ inside $F^h$. The field $N(U_{n-1})$ is henselian and contains $K_0$, so $K \subseteq N(U_{n-1})$ by Lemma 3.52.1, part 1. Assume that $s_n$ is algebraic over $K_0$. Then $K(s_n)$ is a finite extension of $K$ inside $F^h$. It is immediate over $K$, because $F^h$ is immediate over $K_0$ (Lemma 9.1.2, part 2) and $K_0 \subseteq K$. By Volume 5, Corollary 4.5.6, the field $K$ has no proper immediate algebraic extension. So $s_n \in K \subseteq N(U_{n-1})$. This contradicts the definition of a move. Thus $s_n$ is transcendental over $K_0$. By Proposition 9.5.38, part 1, $\mu_n$ is a real number. The field $K_0(s_n)$ lies in $F^h$, so it is immediate over $K_0$, and it has rank one and the residue field $k$. As in the proof of Proposition 9.8.6, it is in Setting RF, and Remark 3.58.10 with Lemma 3.58.4, part 1, shows that the approximation type of $s_n$ over $K_0$ is transcendental. Lemma 9.6.1, part 1, with $\Omega' = \tilde\Omega$ and $L = K_0$, gives $\nu(s_n - a) < \mu_n$ for each $a \in \tilde\Omega$ that is algebraic over $K_0$. This second claim is Proposition 9.8.6 with $y = s_n$, because $s_n \in F^h \subseteq \hat F$ is transcendental over $K_0$ and $\mu_n < \infty$.

(2) Fix $n \ge 1$. Proposition 9.5.38, part 2, gives $\mu_{n-1} \ge q_n\mu_n$. Let $d \in K_0$. Let $W$ be the set of the roots of $A_n$ in $\tilde\Omega$. As in the proof of Lemma 9.5.31, part 1, $W$ has $q_n$ elements and $A_n = \prod_{w \in W}(X - w)$. Let $b \in \tilde\Omega$ be a root of $A_n(X) - (d - c_n)$. Since $A_n$ is additive,
$$s_{n-1} - d = A_n(s_n) + c_n - d = A_n(s_n) - A_n(b) = A_n(s_n - b) = \prod_{w \in W}(s_n - b - w).$$
Each element $b + w$ is a root of $A_n(X) - (d - c_n)$, which has its coefficients in $K_0$. So $b + w$ is algebraic over $K_0$, and part 1 gives $\nu(s_n - b - w) < \mu_n$. So $\nu(s_{n-1} - d) < q_n\mu_n$ for each $d \in K_0$, and $\mu_{n-1} \le q_n\mu_n$. Thus $\mu_{n-1} = q_n\mu_n$. The number $\mu_1$ is real by part 1, so $\mu_0 = q_1\mu_1$ is real. Induction on $n$ gives the formula.

(3) Each $q_n$ is positive, so by part 2 each $\mu_n$ has the sign of $\mu_0$. So condition (c) of Proposition 9.5.41, part 2, holds if and only if $\mu_0 > 0$, and condition (c) is equivalent to the other conditions of that part. Let $\mu_0 \le 0$. Then $\mu_n \le 0$ for each $n \ge 0$. For $n \ge 1$ and $d \in K_0$, part 1 gives $\nu(s_n - d) < \mu_n \le 0$. This is the first claim of Proposition 9.5.41, part 4, with $n_0 = 1$, and the other claims of that part follow from it as in its proof. $\square$

So the case of Proposition 9.5.41 is fixed at the start of the tower. For a tower on side 1 that starts at $s_0 = t_1 - c$ with $c \in K_0$, as in Corollary 9.5.33, we get $\mu_0 = \lambda_1$. So the near case occurs if and only if $\lambda_1 > 0$. Part 2 also shows that $\mu_0$ is finite. So no affine isoclinic move with its coefficients and its constant in $K_0$ starts at an element $s_0$ of the closure of $K_0$. In particular there is no such move from $(E, t_1 - c)$ if $\lambda_1 = \infty$. Proposition 9.5.38, part 2, gave only the inequality $\mu_{n-1} \ge q_n\mu_n$. The other inequality uses the transcendental type of $s_n$ over $K_0$.

**Lemma 9.5.44 (elements with the same distances).** Let $(L, \nu)$ be a valued field of rank one, let $E \subseteq L$ be a subfield, and let $s, s' \in L$ with $\nu(s - d) = \nu(s' - d)$ for each $d \in E$. Let the approximation type of $s$ over $E$ be transcendental. Then the approximation type of $s'$ over $E$ is transcendental, $s$ and $s'$ are transcendental over $E$, and $E(s)/E$ and $E(s')/E$ are immediate. Also $\nu(f(s)) = \nu(f(s'))$ for each $f \in E[X]$. So the isomorphism $E(s) \to E(s')$ over $E$ with $s \mapsto s'$ respects the valuations.

Status: a result of this project; the proof in this section has not had an outside reading. It is known in substance (Kaplansky [Kap42]), and we do not claim that it is new. Its cited input is Definition 3.58.2 and Lemmas 3.58.3 and 3.58.4.

This statement is not in Lean.

*Proof.* By Definition 3.58.2, the set $\nu(t - E)$, the balls and the type of an element $t$ over $E$ depend only on the function $d \mapsto \nu(t - d)$ on $E$. This function is the same for $s$ and for $s'$. So the type of $s'$ over $E$ is transcendental. Lemma 3.58.4, part 2, gives a pCs $(c_\rho)$ in $E$ of transcendental type with the limit $s$. Then $\nu(s' - c_\rho) = \nu(s - c_\rho) = \gamma_\rho$ for each $\rho$, so $s'$ is also a limit of $(c_\rho)$. Let $f \in E[X]$ be nonzero, and let $\beta_0$ be the eventual value of $\nu(f(c_\rho))$. Lemma 3.58.3, part 3, for the limit $s$ and for the limit $s'$, gives $\nu(f(s)) = \beta_0 = \nu(f(s'))$, and this value is finite. So $s$ and $s'$ are transcendental over $E$, and the map $E(s) \to E(s')$ over $E$ with $s \mapsto s'$ is an isomorphism of fields. It respects the values of polynomials, so it respects the values of quotients of polynomials. Lemma 3.58.4, part 3, shows that $E(s)/E$ and $E(s')/E$ are immediate. $\square$

**Lemma 9.5.45 (a far generator gives a defect step).** Let $\Omega'$ be an algebraically closed field with a valuation $\nu$ of rank one, and let $K \subseteq \Omega'$ be a subfield. Take henselizations inside $\Omega'$. Let $A = X^q + a_{e-1}X^{p^{e-1}} + \dots + a_0X$ be a polynomial over $K$ as in Definition 9.5.30, with $q = p^e$, $e \ge 1$ and $a_0 \ne 0$, such that all its nonzero roots in $\Omega'$ have one value $\kappa$. Let $c \in K$, and let $s \in \Omega'$ have a transcendental approximation type over $K$ with $\nu(s - d) < \kappa$ for each $d \in K$. Put $u = A(s) + c$.

1. The element $u$ is transcendental over $K$. The polynomial $A(X) - (u - c)$ is the minimal polynomial of $s$ over $h(K(u))$, and its roots $s + w$, $A(w) = 0$, are the conjugates of $s$ over $h(K(u))$.
2. $h(K(s)) = h(K(u))(s)$, and $[h(K(s)) : h(K(u))] = q$. In particular $s \notin h(K(u))$.
3. The extension $h(K(s))/h(K(u))$ is separable and immediate.

Status: a result of this project; the proof in this section has not had an outside reading. We did not find this statement in the literature. It generalises a classical mechanism to an isoclinic polynomial $A$. Proposition 3.23.20 treats the cases $A = X^p - X$ and $A = X^p$ over the base field itself, without henselizations, and Proposition 9.22.5 uses it. The one-step Artin-Schreier case is the classical source of Artin-Schreier defect extensions in the work of Kuhlmann [Kuh10b]. The method, a tower of $p$th roots of an element of transcendental type that is perturbed into separable steps, is classical. The reader may compare it with the work of Blaszczok and Kuhlmann on algebraic independence in immediate extensions [BK15] and with the classification of Artin-Schreier defect extensions [Kuh10b]. Its cited input is Lemma 9.5.44, Lemma 3.58.4, part 3, Lemma 3.52.1, part 1, and facts (a) and (b) of Section 3.45.

This statement is not in Lean.

*Proof.* Let $W$ be the set of the roots of $A$ in $\Omega'$. As in the proof of Lemma 9.5.31, part 1, $W$ is a group with $q$ elements, and $\nu(w) = \kappa$ for each $w \in W$ with $w \ne 0$. By Lemma 3.58.4, part 3, $s$ is transcendental over $K$, and $K(s)/K$ is immediate.

(1) The element $s$ is a root of $A(X) - (u - c)$, which has its coefficients in $K(u)$. So $s$ is algebraic over $K(u)$. Since $s$ is transcendental over $K$, the element $u$ is transcendental over $K$. Let $w \in W$ with $w \ne 0$, and put $s' = s + w$. For $d \in K$ we have $\nu(s - d) < \kappa = \nu(w)$, so $\nu(s' - d) = \nu(s - d)$. Lemma 9.5.44, with $L = \Omega'$ and $E = K$, gives an isomorphism $\tau \colon K(s) \to K(s')$ over $K$ that respects the valuations, with $\tau(s) = s'$. Since $A$ is additive and $A(w) = 0$, we get $\tau(u) = A(s') + c = A(s) + c = u$. So $\tau$ is the identity on $K(u)$. The field $\Omega'$ is algebraically closed, so it is henselian. We view $\Omega'$ as an extension of $K(s)$ through $\tau$. By fact (a) there is an embedding $T \colon h(K(s)) \to \Omega'$ that extends $\tau$ and respects the valuations. The field $h(K(s))$ is henselian and contains $K(u)$, so $h(K(u)) \subseteq h(K(s))$ by Lemma 3.52.1, part 1. The restriction of $T$ to $h(K(u))$ and the inclusion are two embeddings of $h(K(u))$ into $\Omega'$ over $K(u)$ that respect the valuations. By the uniqueness in fact (a) they are equal. So $T$ is the identity on $h(K(u))$, and $T(s) = s + w$ is a root of the minimal polynomial $f$ of $s$ over $h(K(u))$. This holds for each $w \in W$. So $f$ has the $q$ distinct roots $s + w$, $w \in W$. It divides $A(X) - (u - c)$, which is monic of degree $q$. So $f = A(X) - (u - c)$.

(2) By part 1, $[h(K(u))(s) : h(K(u))] = q$. The field $h(K(u))(s)$ is finite over the henselian field $h(K(u))$, so it is henselian (fact (b)). It contains $K(s)$, so $h(K(s)) \subseteq h(K(u))(s)$ by Lemma 3.52.1, part 1. The field $h(K(s))$ contains $h(K(u))$ and $s$. So $h(K(s)) = h(K(u))(s)$. Since $q \ge p \ge 2$, $s \notin h(K(u))$.

(3) The derivative of $f$ is the coefficient $a_0 \ne 0$ of $X$ in $A$, so $f$ is separable. By fact (a), $h(K(s))$ is immediate over $K(s)$, and $K(s)$ is immediate over $K$. So $h(K(s))$ has the value group and the residue field of $K$. The field $h(K(u))$ lies between $K$ and $h(K(s))$, so it has them too, and $h(K(s))/h(K(u))$ is immediate. $\square$

Lemma 9.5.45 is a converse of Lemma 9.5.31, part 2, and of Proposition 9.5.38, part 1. There a move forces $\nu(s - d) < \kappa$. Here this bound, together with the transcendental type, forces a move of the full degree $q$. The proof uses no Krasner bound. The conjugates $s + w$ have the same distances to $K$ as $s$, and the uniqueness of henselizations does the rest.

**Corollary 9.5.46 (a test for an affine isoclinic move).** Assume the data of Target T5 with $m \ge 2$. Let $A$ be an isoclinic additive polynomial with its coefficients in $K_0$, of degree $q$ and with the slope $\kappa$. Let $c \in K_0$, and let $s \in F^h$ be transcendental over $K_0$. Put $u = A(s) + c$ and $U = K_0(u)$. Then $u$ is transcendental over $K_0$, and the following conditions are equivalent.

- (a) The pair $(U(s), s)$ comes from $(U, u)$ by an affine isoclinic move with the constant $c$ and the polynomial $A$, that is, $s \notin N(U)$.
- (b) $\nu(s - d) < \kappa$ for each $d \in K_0$.

If they hold, then $N(U(s)) = N(U)(s)$, and $N(U(s))/N(U)$ is a separable immediate extension of degree $q$.

Status: a result of this project; the proof in this section has not had an outside reading. Its cited input is Proposition 9.5.38, part 1, Lemma 9.5.45, the proof of Proposition 9.8.6 and Lemma 3.52.1, part 1.

This statement is not in Lean.

*Proof.* As in the proof of Lemma 9.5.45, part 1, $u$ is transcendental over $K_0$. So $U \subseteq F^h$ is finitely generated over $K_0$ of transcendence degree one, $u \in U$, $A$ has its coefficients in $K_0 \subseteq N(U)$, and $A(s) = u - c$. So (a) says exactly that $s \notin N(U)$. We use one fact on henselizations. Let $H_1 \subseteq H_2$ be henselian fields and let $B \subseteq H_1$. Then $h_{H_2}(B) \subseteq H_1$ and $h_{H_1}(B) \subseteq h_{H_2}(B)$, by Lemma 3.52.1, part 1, applied in $H_2$ and in $H_1$. So the two henselizations of $B$ are equal. The fields $F^h \subseteq \hat F \subseteq \tilde\Omega$ are henselian, so the henselizations of subfields of $F^h$ inside $F^h$, $\hat F$ and $\tilde\Omega$ agree.

(a) gives (b). The pair $(U, u)$ and the pair $(U(s), s)$ form a sequence as in Proposition 9.5.38, and each $d \in K_0$ lies in $N(U)$. Part 1 of that proposition gives $\nu(s - d) < \kappa$.

(b) gives (a). By (b), $\operatorname{dist}(s, K_0) \le \kappa < \infty$. The field $K_0(s) \subseteq F^h$ is immediate over $K_0$. As in the proof of Proposition 9.5.43, part 1, the approximation type of $s$ over $K_0$ is transcendental. Lemma 9.5.45, with $\Omega' = \tilde\Omega$ and $K = K_0$, gives $h(K_0(s)) = h(U)(s)$ with $[h(K_0(s)) : h(U)] = q$, and this extension is separable and immediate. Here $h(U) = N(U)$, and $h(K_0(s)) = N(U(s))$, because $U(s) = K_0(s)$. So $s \notin N(U)$, and the last claim holds. $\square$

So for coefficients and constants in $K_0$ the move condition $s \notin N(U)$ is a condition on the distances of $s$ to $K_0$ alone. It does not depend on the henselization.

Now we build towers. We use the field of Hahn series of the text before Proposition 9.17.20: $H = k((t^\Gamma))$ with the valuation given by the least exponent, $x_i = t^{\gamma_i}$ and $K_0 = k(x) \subseteq H$. Each monomial $t^\delta$ with $\delta \in \Gamma$ lies in $K_0$. The field $H$ is henselian, with the value group $\Gamma$ and the residue field $k$.

**Lemma 9.5.47 (Hahn series with one accumulation point).** Let $m \ge 2$. Let $\delta_1 < \delta_2 < \cdots$ be elements of $\Gamma$ with a real limit $\delta$, and put $g = \sum_{j \ge 1}t^{\delta_j} \in H$ and $d_N = \sum_{j \le N}t^{\delta_j} \in K_0$.

1. $\nu(g - d_N) = \delta_{N+1}$ for each $N \ge 0$, and $\nu(g - d) < \delta$ for each $d \in K_0$. So $\operatorname{dist}(g, K_0) = \delta$, and the supremum is not attained.
2. The element $g$ is transcendental over $K_0$, the extension $K_0(g)/K_0$ is immediate, and the approximation type of $g$ over $K_0$ is transcendental.

Status: a result of this project; the proof in this section has not had an outside reading. Its cited input is Lemma 3.52.12, parts 2 and 5, Remark 3.58.10, Lemma 3.58.4, part 1, and facts (a) and (b) of Section 3.45.

This statement is not in Lean.

*Proof.* (1) The first claim is clear, because $g - d_N = \sum_{j > N}t^{\delta_j}$. Let $d \in K_0$. Write $d = P/Q$, where $P$ and $Q \ne 0$ are finite sums of monomials. Then $\nu(g - d) = \nu(Qg - P) - \nu(Q)$. Let $\beta = \nu(Q)$, and let $q_\beta \ne 0$ be the coefficient of $t^\beta$ in $Q$. The coefficient of $Qg$ at an exponent $e$ is the sum of the coefficients $q_b$ of $Q$ over the pairs $(b, i)$ with $b \in \operatorname{supp}Q$ and $b + \delta_i = e$. For $e = \beta + \delta_j$ the pair $(\beta, j)$ gives $q_\beta$. Let $(b, i)$ be another pair for this $e$. Then $b > \beta$, because $\beta$ is the least element of $\operatorname{supp}Q$ and the $\delta_i$ are distinct. So $\delta_i = \delta_j - (b - \beta) < \delta - (b - \beta)$. Since $\delta_i \to \delta$, only finitely many $i$ satisfy this, and each $i$ gives at most one $j$. The set $\operatorname{supp}Q$ is finite, and so is $\operatorname{supp}P$. So for all large $j$ the coefficient of $Qg - P$ at $\beta + \delta_j$ is $q_\beta \ne 0$. Thus $\nu(Qg - P) \le \beta + \delta_j < \beta + \delta$ for such $j$, and $\nu(g - d) < \delta$.

(2) By part 1, $(d_N)_{N \ge 1}$ is a pseudo Cauchy sequence in $K_0$ with $\nu(d_{N+1} - d_N) = \delta_{N+1}$, with the finite limit $\delta$ of these values, and with the limit $g$ in $H$. It has no limit in a henselization $K$ of $K_0$. Indeed, the completion of $K_0$ is henselian (fact (b)), so by fact (a) the field $K$ embeds into it over $K_0$, and $K_0$ is dense in $K$. Let $b \in K$ be a limit. The values $\nu(b - d_N)$ increase strictly, and $d_{N+1} - d_N = (b - d_N) - (b - d_{N+1})$, so $\nu(b - d_N) = \delta_{N+1} < \delta$ for each $N$. Take $d \in K_0$ with $\nu(b - d) > \delta$. Then $\nu(d - d_N) = \nu(b - d_N) = \delta_{N+1}$ for each $N$. So $\nu(g - d) \ge \min(\nu(g - d_N), \nu(d_N - d)) = \delta_{N+1}$ for each $N$, and $\nu(g - d) \ge \delta$. This contradicts part 1. Lemma 3.52.12, with $\Omega = H$ and $t = g$, applies. Its part 2 shows that $g$ is transcendental over $K_0$, and its part 5 shows that $K_0(g)/K_0$ is immediate. The field $K_0(g)$ has rank one and the residue field $k$, and $m \ge 2$. So it is in Setting RF, and as in the proof of Proposition 9.8.6, Remark 3.58.10 and Lemma 3.58.4, part 1, show that the approximation type of $g$ over $K_0$ is transcendental. $\square$

**Theorem 9.5.48 (an infinite affine tower over a field of Hahn series).** Let $m \ge 2$, and let $H$, $x$ and $K_0 \subseteq H$ be as above. Let $\tilde H$ be an algebraic closure of $H$, with the unique extension of $\nu$, and take henselizations inside $\tilde H$. Choose $z \in \{x_1, x_1^{-1}\}$ with $\zeta = \nu(z) > 0$, and put $A = X^p - zX$. It is isoclinic with the slope $\kappa = \zeta/(p - 1)$. Let $\mu \le \zeta$ be a real number.

1. There are elements $\varepsilon_0 < \varepsilon_1 < \varepsilon_2 < \cdots$ of $\Gamma$ with the limit $\mu$ such that $\varepsilon_j \in p^j\Gamma$ and $\mu - \zeta < \varepsilon_j < \mu$ for each $j \ge 0$.

Fix such a sequence. For $n \ge 0$ put $g_n = \sum_{j \ge n}t^{\varepsilon_j/p^n} \in H$ and $\mu_n = \mu/p^n$, and for $n \ge 1$ put $c_n = t^{\varepsilon_{n-1}/p^{n-1}}$. Let $s_0 = g_0$, and for $n \ge 1$ let $s_n \in \tilde H$ be a root of $A(X) - (s_{n-1} - c_n)$.

2. Each $c_n$ is a monomial in $K_0$, with $\nu(c_n) = \varepsilon_{n-1}/p^{n-1}$. For each $n \ge 0$ and each $d \in K_0$ we have $\nu(s_n - d) = \nu(g_n - d) < \mu_n$. So $\operatorname{dist}(s_n, K_0) = \mu_n$, the element $s_n$ is transcendental over $K_0$, $K_0(s_n)/K_0$ is immediate, and the approximation type of $s_n$ over $K_0$ is transcendental.
3. Put $K^{(n)} = h(K_0(s_n))$. For each $n \ge 1$ we have $K^{(n)} = K^{(n-1)}(s_n)$, and $K^{(n)}/K^{(n-1)}$ is a separable immediate extension of degree $p$.
4. So $N_1 = h(k(x, g_0))$ satisfies (IT'). The chain $N_1 = K^{(0)} \subsetneq K^{(1)} \subsetneq \cdots$ is an infinite strictly increasing chain of finite separable immediate extensions of $N_1$ inside the algebraic closure of $N_1$ in $\tilde H$, and $[K^{(n)} : N_1] = p^n$.

Status: a result of this project; the proof in this section has not had an outside reading. We did not find this statement in the literature. The method, a tower of $p$th roots of an element of transcendental type that is perturbed into separable steps, is classical. The reader may compare it with the work of Blaszczok and Kuhlmann on algebraic independence in immediate extensions [BK15] and with the classification of Artin-Schreier defect extensions [Kuh10b]. Its cited input is Lemmas 9.5.44, 9.5.45 and 9.5.47, the text before Proposition 9.17.20 and fact (b) of Section 3.45. No hypothesis on $p$ or on the cardinality of $k$ is needed.

This statement is not in Lean.

*Proof.* The nonzero roots of $A$ are the roots of $X^{p-1} - z$, and each of them has the value $\zeta/(p - 1)$. So $A$ is isoclinic with the slope $\kappa$. The field $H$ is henselian, so $\nu$ has a unique extension to $\tilde H$ (fact (b)). It has rank one, because the values of $\tilde H$ lie in the divisible hull of $\Gamma$.

(1) The group $\Gamma$ contains $\gamma_1$ and $\gamma_2$, and $\gamma_2/\gamma_1$ is irrational. So $\Gamma$ is a subgroup of $\mathbb{R}$ that is not cyclic, and such a subgroup is dense in $\mathbb{R}$. The group $p^j\Gamma$ is the image of $\Gamma$ under the multiplication by $p^j$, so it is dense too. Choose $\varepsilon_0 \in \Gamma$ with $\mu - \zeta < \varepsilon_0 < \mu$. For $j \ge 1$ choose $\varepsilon_j \in p^j\Gamma$ in the open interval between $\max(\varepsilon_{j-1}, \mu - 1/j)$ and $\mu$. This interval is not empty. The sequence increases strictly, its terms lie between $\mu - \zeta$ and $\mu$, and its limit is $\mu$.

The elements $g_n$. For $j \ge n$ we have $\varepsilon_j/p^n \in p^{j-n}\Gamma \subseteq \Gamma$. These exponents increase strictly with $j$, with the limit $\mu_n$. So $g_n$ is an element as in Lemma 9.5.47, with $\delta = \mu_n$, and $\nu(g_n) = \varepsilon_n/p^n$. The exponent of $c_n$ is $\varepsilon_{n-1}/p^{n-1} \in \Gamma$, so $c_n$ is a monomial in $K_0$. In characteristic $p$ we have $(\sum_ea_et^e)^p = \sum_ea_e^pt^{pe}$ in $H$. Indeed, the coefficient of $t^f$ in the $p$th power is a sum over the $p$-tuples $(e_1, \dots, e_p)$ with $e_1 + \dots + e_p = f$. The cyclic shifts act on these tuples. The tuples that are not constant fall into orbits of $p$ tuples with the same product of coefficients, and these sums are $0$ in characteristic $p$. So $g_n^p = \sum_{j \ge n}t^{\varepsilon_j/p^{n-1}}$, and $g_{n-1} = c_n + g_n^p$ for $n \ge 1$. Hence
$$A(g_n) = g_{n-1} - c_n - zg_n \qquad (n \ge 1).$$
Also $\nu(zg_n) = \zeta + \varepsilon_n/p^n > \zeta + (\mu - \zeta)/p^n$. We have $\zeta + (\mu - \zeta)/p^n \ge \mu/p^{n-1}$, because this is $(p^n - 1)\zeta \ge (p - 1)\mu$, and $\mu \le \zeta$, $\zeta > 0$ and $p^n - 1 \ge p - 1$. So $\nu(zg_n) > \mu_{n-1}$ for each $n \ge 1$.

(2) We show $\nu(s_n - g_n) \ge \mu_n$ by induction on $n$. For $n = 0$, $s_0 = g_0$. Let $n \ge 1$, and put $y = s_n - g_n$. Since $A$ is additive, $A(s_n) = s_{n-1} - c_n$ and the identity above give
$$A(y) = A(s_n) - A(g_n) = (s_{n-1} - g_{n-1}) + zg_n.$$
By induction and by the bound above, $\nu(A(y)) \ge \mu_{n-1} = p\mu_n$. Assume that $\nu(y) < \mu_n$. We have $\mu_n \le \zeta/p^n < \zeta/(p - 1) = \kappa$. So $(p - 1)\nu(y) < \zeta$, that is $\nu(y^p) = p\nu(y) < \zeta + \nu(y) = \nu(zy)$. Thus $\nu(A(y)) = p\nu(y) < p\mu_n$. This is a contradiction, and $\nu(s_n - g_n) \ge \mu_n$. Let $d \in K_0$. Lemma 9.5.47, part 1, gives $\nu(g_n - d) < \mu_n \le \nu(s_n - g_n)$, so $\nu(s_n - d) = \nu(g_n - d)$. The distance follows from Lemma 9.5.47, part 1. Lemma 9.5.47, part 2, and Lemma 9.5.44, with $L = \tilde H$, $E = K_0$, $s = g_n$ and $s' = s_n$, give the other claims.

(3) Fix $n \ge 1$. By part 2, the approximation type of $s_n$ over $K_0$ is transcendental, and $\nu(s_n - d) < \mu_n < \kappa$ for each $d \in K_0$. Also $A(s_n) + c_n = s_{n-1}$, with $c_n \in K_0$. Lemma 9.5.45, with $\Omega' = \tilde H$, $K = K_0$, $s = s_n$, $c = c_n$ and $u = s_{n-1}$, gives the claim.

(4) The field $N_1 = K^{(0)}$ is the henselization of $K_0(g_0) = k(x, g_0)$. By part 3 the chain increases strictly, each step is finite, separable and immediate, and each step has degree $p$. So $K^{(n)}/N_1$ is finite, separable and immediate, of degree $p^n$. Each $K^{(n)}$ is algebraic over $N_1$, so it lies in the algebraic closure of $N_1$ in $\tilde H$, which is an algebraic closure of $N_1$. $\square$

The bound $\mu \le \zeta$ can be weakened. The proof uses $\varepsilon_n > \mu - \zeta$ and $\mu \le \zeta$ only for the bound $\nu(zg_n) > \mu_{n-1}$, and it uses $\mu \le \zeta$ also for the bound $\mu_n < \kappa$ with $n \ge 1$. The bound $\nu(zg_n) > \mu_{n-1}$ is the inequality $\varepsilon_n > p\mu - p^n\zeta$. For $n \ge 1$ we have $p^n\zeta \ge p\zeta$, so it holds if $\varepsilon_n > p(\mu - \zeta)$. Let $\mu < p\zeta/(p - 1)$. Then $p(\mu - \zeta) < \mu$, and the proof of part 1 gives a sequence $(\varepsilon_j)$ with $p(\mu - \zeta) < \varepsilon_j < \mu$ for each $j$. Also $\mu_n < \zeta/((p - 1)p^{n-1}) \le \kappa$ for $n \ge 1$. So parts 2 to 4 hold for each real $\mu < p\zeta/(p - 1)$ if we ask $\varepsilon_j > p(\mu - \zeta)$ in place of $\varepsilon_j > \mu - \zeta$. The same proof works for $z = 1$, $\zeta = 0$ and $A = X^p - X$, with the slope $\kappa = 0$ and each real $\mu < 0$. This gives towers of Artin-Schreier moves with monomial constants in the far case. The proof of Corollary 9.5.49 uses only parts 2 to 4 of Theorem 9.5.48 and the fact that the $\varepsilon_j$ are bounded, so it applies to these towers too.

**Corollary 9.5.49 (infinite affine towers in data of Target T5).** Keep the situation of Theorem 9.5.48, put $t_1 = g_0$ and $E = k(x, t_1)$, and let $C$ be the completion of the algebraic closure of $N_1$ in $\tilde H$. There is $t \in C$ with the following properties, for $F = E(t)$ with the restricted valuation and $t_2 = t$.

1. The data $x$, $t_1$, $t_2$ are data of Target T5 in Setting S, with $\lambda_1 = \mu$ and $\lambda_2 < \infty$. Also $[A_1 : N_1] = \infty$, and no state $(U, V)$ with $U$ algebraic over $E$ is good on side 1.
2. Each $s_n$ lies in $F^h$. Put $U_n = K_0(s_n)$. Then $(U_n, s_n)_{n \ge 0}$ is an infinite sequence of affine isoclinic moves, with $U_0 = E$ and $s_0 = t_1$, with the polynomial $A = X^p - zX$ at each move, and with the constants $c_n$. All coefficients and constants lie in $K_0$, all slopes are $\kappa = \zeta/(p - 1)$, and $\nu(c_n) = \varepsilon_{n-1}/p^{n-1}$ tends to $0$. With $V_0 = k(x, t_2)$, the pairs $(U_n, V_0)$ form an infinite tower of states in which each move is on side 1.
3. $\operatorname{dist}(s_n, K_0) = \mu/p^n$ for each $n$. If $0 < \mu \le \zeta$, the tower is in the case of Proposition 9.5.41, part 3. If $\mu \le 0$, it is in the case of Proposition 9.5.41, part 4. So both cases occur, for example with $\mu = \zeta$ and with $\mu = -\zeta$.

Status: a result of this project; the proof in this section has not had an outside reading. Its cited input is Theorem 9.5.48, Proposition 9.5.11, the definitions of Section 9.7, Lemma 3.52.1, part 1, and Propositions 9.5.41 and 9.5.43. It does not claim that $F$ lies in cell 4, and it does not claim that the tower is the alternating exchange of Section 3.59.

This statement is not in Lean.

*Proof.* (1) The field $E \subseteq H$ contains $k$, and its valuation has rank one and is trivial on $k$. The values of $x_1, \dots, x_m$ are linearly independent over $\mathbb{Q}$. By Theorem 9.5.48, part 2, with $n = 0$, $t_1 = g_0$ is transcendental over $K_0$, $E/K_0$ is immediate, and $\lambda_1 = \operatorname{dist}(g_0, K_0) = \mu < \infty$. So Definition 9.1.1, parts 1 to 3, holds for $E$. The field $N_1 = h(E)$ is a henselization of $E$. Let $M$ be the algebraic closure of $N_1$ in $\tilde H$. By Theorem 9.5.48, part 4, $N_1$ satisfies (IT') inside $M$, with the unique extension of $\nu$. We apply Proposition 9.5.11 to the specific chain $K^{(n)} = h(K_0(s_n))$ of Theorem 9.5.48, part 4. This choice is necessary: part (2) below needs $s_n \in F^h$, and Proposition 9.5.11, part 2, gives this only for the chain from which $t$ is built. Proposition 9.5.11 gives $t \in C$, and its parts 1 to 3 give part 1. We take $\hat F$ to be the closure of $F$ in $C$. The field $C$ is algebraically closed, because it is the completion of the algebraically closed field $M$ of rank one (see Section 9.8). We take $\tilde\Omega$ to be the algebraic closure of $\hat F$ inside $C$, with the restriction of $\nu$. It is an algebraic closure of $\hat F$. The field $\hat F$ is complete, so it is henselian, and it contains $E$. The henselization of $E$ inside $C$ is $N_1$, by the fact on henselizations in the proof of Corollary 9.5.46 for the pair $M \subseteq C$. So $N_1 \subseteq \hat F$ by Lemma 3.52.1, part 1, applied in $C$. The field $M$ is algebraic over $N_1$, so $M \subseteq \tilde\Omega$. In particular $\tilde\Omega$ contains each $s_n$ and each root of $A$.

(2) Recall that $M$ is the algebraic closure of $N_1$ in $\tilde H$. It is algebraically closed, so it is henselian, and $M \subseteq \tilde H$ and $M \subseteq C$. By Proposition 9.5.11, part 2, each field $K^{(n)}$ lies in $F^h$, taken inside $C$. So $s_n \in F^h$. We use the fact on henselizations in the proof of Corollary 9.5.46 for the pairs of henselian fields $M \subseteq \tilde H$, $M \subseteq C$ and $F^h \subseteq C$. So the henselization of $K_0(s_n)$ is the same in $\tilde H$, in $M$, in $C$ and in $F^h$, and $N(U_n) = K^{(n)}$ for each $n$. The element $s_n$ is transcendental over $K_0$, so $U_n \subseteq F^h$ is finitely generated over $K_0$ of transcendence degree one. Let $n \ge 1$. Then $s_{n-1} = A(s_n) + c_n \in U_n$, so $U_n = U_{n-1}(s_n)$. The polynomial $A$ is isoclinic with its coefficients in $K_0 \subseteq N(U_{n-1})$, and $A(s_n) = s_{n-1} - c_n$ with $c_n \in K_0$. By Theorem 9.5.48, part 3, $s_n \notin K^{(n-1)} = N(U_{n-1})$. So the step from $(U_{n-1}, s_{n-1})$ to $(U_n, s_n)$ is an affine isoclinic move with the constant $c_n$. The values $\nu(c_n) = \varepsilon_{n-1}/p^{n-1}$ tend to $0$, because $|\varepsilon_j| < |\mu| + \zeta$ for each $j$. By induction on $n$ we get $t_1 = s_0 \in U_n$, so $E \subseteq U_n$, and $U_nV_0$ contains $F$. So $h(U_nV_0) = F^h$, and $(U_n, V_0)$ is a state in the sense of Section 9.7. Each $s_n$ lies in $F^h \setminus N(U_{n-1})$ and is algebraic over $U_{n-1}$, so each step is a move on side 1.

(3) The distance is Theorem 9.5.48, part 2, because $F^h$ carries the restriction of the valuation of $C$. If $\mu > 0$, then $\mu_n > 0$ for each $n$, which is condition (c) of Proposition 9.5.41, part 2. If $\mu \le 0$, this condition fails, and Proposition 9.5.43, part 3, applies. $\square$

The tower agrees with the earlier results. All moves have the coefficient $-z$, of the value $\zeta$, so (H1) of Proposition 9.5.35 holds with $\beta = \zeta$. The constants have the values $\varepsilon_{n-1}/p^{n-1}$, which tend to $0$, so (H2) fails for each $\beta > 0$, as Corollary 9.5.39, part 1, requires. In the case $\mu = \zeta$ all constants have positive values, and Corollary 9.5.39, part 3, holds through the constants alone. The constants do not lie in one field $k(x^a)$, because their values tend to $0$ and are not $0$. So Proposition 9.5.40 does not apply. The relation $\mu_{n-1} = p\mu_n$ is Proposition 9.5.43, part 2. Exercise 9 computes the first terms for $p = 2$, $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$.

**Remark 9.5.50 (what this changes and what stays open).**

1. Existence. Remark 9.5.42, points 2 and 3, asked whether an infinite tower of affine isoclinic moves with coefficients and constants in $K_0$ exists for $m \ge 2$. Corollary 9.5.49 gives such towers, for each $p$ and each $m \ge 2$, in data of Target T5 in Setting S, in both cases of Proposition 9.5.41. The polynomial and the slope are fixed. Only the values of the constants tend to $0$. The constants are essential. Theorems 9.12.7 and 9.13.1 treat towers of this form without constants, and Theorem 9.13.1, part 3, with $V = \hat F$ and $\beta = \zeta$, puts each member of a tower $s_{n-1} = s_n^p - zs_n$ in $\hat F$ into the closure of $K_0$. Here the constants cannot be shifted to $0$ inside $K_0$: no shift of Proposition 9.5.41, part 1, makes $c'_n = 0$ for all $n$ larger than some $n_1$. Otherwise the shifted tower from the index $n_1$ on would give $\operatorname{dist}(s'_{n_1}, K_0) = \infty$, while Proposition 9.5.41, part 1, and Corollary 9.5.49, part 3, give $\operatorname{dist}(s'_{n_1}, K_0) = \mu/p^{n_1} < \infty$. So the affine isoclinic form of the moves, with coefficients and constants in $K_0$, does not by itself stop a tower. A proof of block (a) of box G8 must use more than this form, for example that the field lies in cell 4, that the exchange alternates between the two sides, or more about the polynomials that the exchange gives.
2. Cell 4 and the exchange. We do not know whether the fields of Corollary 9.5.49 lie in cell 4. Proposition 9.5.11 does not claim it, and Section 9.1 knows no field that is proved to lie in cell 4. The towers of Corollary 9.5.49 move on side 1 only, and we did not show that they are towers of the alternating exchange of Section 3.59. So these results do not decide whether the exchange stops in cell 4.
3. (IT') and the relative degrees. Theorem 9.5.48, part 4, proves (IT') for the bases $h(k(x, g_0))$. Their value group is $\Gamma \cong \mathbb{Z}^m$. Sections 9.16 and 9.18 state that they do not prove (IT') for any $h(k(x, u))$ with the value group $\mathbb{Z}^m$. That statement is about those sections, and Theorem 9.5.48 now gives such bases. So the hypothesis of Proposition 9.5.11 holds for these bases, and $[A_1 : N_1] = \infty$ in the data of Corollary 9.5.49. The field $h(k(x, g_0))$ has a proper finite separable immediate extension, so the answer to (NAM) is yes for $V = g_0$. The element $g_0$ is a form of the test series $u = \sum_nc_nx^{\beta_n}$ that Section 9.16 proposes after Question 9.16.27: the conditions $\varepsilon_j \in p^j\Gamma$ play the role of the divisibility of $\beta_{n+1} - \beta_n$ there.
4. What stays open. (FIN) of Question 9.7.4 asks for finite degrees in cell 4, and the data of Corollary 9.5.49 are not known to lie in cell 4. So (FIN) stays open. (NAM) stays open for a general $V$. Points 2 and 4 of Remark 9.5.34 stay open. Block (a) of box G8 stays open.
5. Why the construction works. The element $g_1$ satisfies $g_1^p = g_0 - c_1$, and $K_0(g_1)/K_0(g_0)$ is an immediate purely inseparable extension of degree $p$ (Lemma 9.5.47). The moves are separable perturbations of these inseparable steps by the term $zX$, and Lemma 9.5.45 shows that they stay immediate. The conditions $\varepsilon_j \in p^j\Gamma$ make each $g_n$ a $p$th root of $g_{n-1} - c_n$. A series with a finite accumulation point of its exponents does not always give (IT'). For the element $w$ of Test 2 the exponents $1 - \lambda^n$ with odd $n$ are not in $2\Gamma_0$, because the coefficient of $\sqrt2$ in $\lambda^n$ is odd for odd $n$. Corollary 9.31.7 shows that $h(k(u_1, u_2, w))$ is algebraically maximal, so (IT') fails for it.
6. Proposition 9.17.20 and Sections 9.18 and 9.19 study twisted towers inside $H$, with monomial twists and no constants. Our towers have one fixed polynomial and monomial constants, and their elements $s_n$ are roots in $\tilde H$. We do not claim that $s_n \in H$. So the blocking results of those sections do not apply to them, and Theorem 9.5.48 does not settle the open regimes of Remark 9.18.20.
7. Three points are worth a note. The method is classical (the Status of Lemma 9.5.45 and of Theorem 9.5.48), so these points are about its use in the data of Target T5. The move condition $s \notin N(U)$ needs no Krasner bound: by Corollary 9.5.46 it is a condition on the distances to $K_0$ alone. The slopes need not tend to $0$: Remark 9.5.42, point 2, pointed to polynomials $X^p - z_jX$ with slopes that tend to $0$, but in Corollary 9.5.49 the slope is fixed, and the values of the constants tend to $0$, as Corollary 9.5.39, part 3, allows. And the far case of Proposition 9.5.41 is no harder to reach than the near case: the sign of $\mu$ is a free parameter.

So block (a) of box G8 is still open. Box G8 stays open, Target T5 is not proved, and $\mathrm{Res}(p, 4)$ stays open.

### Exercises

1. Let $g = X^p - X - b$ with $b$ in a field of characteristic $p$, and let $\eta$ be a root of $g$. Show that the roots of $g$ are $\eta + i$ with $i \in \mathbb{F}_p$. Hint: $\wp(X) = X^p - X$ is additive, and $\wp(i) = 0$ for $i \in \mathbb{F}_p$.
2. Let $a, b, c, e$ be elements of a field with $c \ne 0$ and $ae - bc \ne 0$. Show that $(aX + b)/(cX + e) = a/c + (bc - ae)/(c(cX + e))$. Hint: put the right side over the common denominator $c(cX + e)$.
3. In the data of Target T5, show that $\operatorname{dist}(t_2, K_0) \le \lambda_2$. Hint: $K_0 \subseteq E$, and a supremum over a smaller set is not larger.
4. Let $B \subseteq F^h$, and let $\eta \in F^h$ be transcendental over $B$ with $F^h = h(B(\eta))$. Show that each element of $A(B)$ is separable over $B$. Hint: an element of $A(B)$ is separable over $B(\eta)$, and $B$ is algebraically closed in $B(\eta)$ (Exercise 5 of Section 9.4), so its minimal polynomial over $B(\eta)$ has coefficients in $B$.
5. Show that Lemma 9.5.4 fails without the hypothesis "henselian". Take $K = \mathbb{F}_p(\tau)$ with the $\tau$-adic valuation, and show that $X^2 - X - \tau$ has a root in $\mathbb{F}_p[[\tau]]$ that is not in $K$. Hint: Hensel's lemma in $\mathbb{F}_p[[\tau]]$ at the simple root $0$ of $X^2 - X$; a root in $K$ lies in $\mathbb{F}_p[\tau]$, and $b^2 - b$ has an even degree for $b \in \mathbb{F}_p[\tau] \setminus \mathbb{F}_p$.
6. Let $a \in \mathbb{Z}^m$ with $a \ne 0$, and put $y = x^a$. Show that each element of $k(y)$ with a positive value has a value at least $|\nu(y)|$. In particular, for $m = 1$, each element of $K_0 = k(x_1)$ with a positive value has a value at least $|\nu(x_1)|$. Hint: $\nu(y) \ne 0$, because the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$; as in Lemma 9.1.2, part 1, the value of a nonzero polynomial $\sum_jb_jy^j$ with $b_j \in k$ is the least value $j\nu(y)$ of a term with $b_j \ne 0$, so the value group of $k(y)$ is $\mathbb{Z}\nu(y)$.
7. Let $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$. Find monomials $x_1^ax_2^b$ with a positive value less than $1/10$, and one with a positive value less than $1/50$. Hint: the convergents $7/5$, $17/12$ and $41/29$ of $\sqrt2$; the values of $x_1^{-7}x_2^5$, $x_1^{17}x_2^{-12}$ and $x_1^{-41}x_2^{29}$ are about $0.0711$, $0.0294$ and $0.0122$.
8. In Theorem 9.5.48, show that $g_{n-1} = g_n^p + c_n$ and that $\nu(zg_n) > \mu/p^{n-1}$ for each $n \ge 1$. Hint: in characteristic $p$ the $p$th power of a Hahn series $\sum_ea_et^e$ is $\sum_ea_e^pt^{pe}$; for the bound use $\varepsilon_n > \mu - \zeta$, and show that $\zeta + (\mu - \zeta)/p^n \ge \mu/p^{n-1}$ is the inequality $(p^n - 1)\zeta \ge (p - 1)\mu$, which holds because $\mu \le \zeta$ and $\zeta > 0$.
9. Let $p = 2$, $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, and take $z = x_1$ and $\mu = \zeta = 1$ in Theorem 9.5.48. Check that $\varepsilon_0 = \sqrt2 - 1$, $\varepsilon_1 = 2\sqrt2 - 2$ and $\varepsilon_2 = 12\sqrt2 - 16$ are allowed first terms, and compute $c_1$, $c_2$ and $c_3$ as monomials in $x_1$ and $x_2$. Hint: $\varepsilon_2 = 4(3\sqrt2 - 4) \approx 0.9706$ lies in $4\Gamma$ and above $\max(\varepsilon_1, 1/2)$; the answers are $c_1 = c_2 = x_1^{-1}x_2$ and $c_3 = x_1^{-4}x_2^3$.

### What this section does not prove

- It does not prove Target T5-R in cell 4. Theorem 9.5.22 lists the cases that are proved.
- It does not prove (SLE$_w$). Corollary 9.5.26 reduces T5-R to (SLE$_w$), and it does not prove T5-R.
- It does not show that the first exchange stops at some $\eta$ for each field of cell 4. Corollary 9.5.29 gives M($F$) only in this class, and box G8 of the Lean plan stays open.
- It does not show that a polynomial of Setting S with a root in $F^h$ exists (Question 9.7.6), and it does not decide whether a root in $F^h$ is weaker than (K).
- It does not prove (FIN) or (NAM) (Question 9.7.4). Proposition 9.5.11 is conditional on (IT'), and it does not claim that its field lies in cell 4. Theorem 9.5.48 proves (IT') for the bases $h(k(x, g_0))$, so (NAM) has the answer yes for $V = g_0$, but (NAM) for each $V$ and (FIN) in cell 4 stay open.
- It does not exclude the gap of Type I or of inseparable Type II (Question 9.7.5).
- It does not settle (Q-a) or (Q-b) (Questions 9.7.7 and 9.7.8).
- It does not prove the termination of the alternating exchange (block (a) of box G8). Theorem 9.5.32 and Corollary 9.5.33 prove it only for towers of isoclinic additive moves, Corollary 9.5.39 and Proposition 9.5.40 extend this, and Remarks 9.5.34 and 9.5.42 list the cases that stay open.
- It does not show that the infinite towers of affine isoclinic moves of Corollary 9.5.49 are towers of the alternating exchange, and it does not show that their fields lie in cell 4. So these towers do not decide block (a) of box G8 (Remark 9.5.50).
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Proposition 9.5.1, Lemma 9.5.4, Example 9.5.25 and Lemma 9.5.27 are elementary.
- Proposition 9.5.2, Lemma 9.5.3, Propositions 9.5.5 to 9.5.9, Theorem 9.5.10, Proposition 9.5.12, Lemma 9.5.14, Proposition 9.5.15, Theorem 9.5.16, Corollaries 9.5.17 and 9.5.18, Proposition 9.5.19, Theorem 9.5.20, Proposition 9.5.21 and Examples 9.5.23 and 9.5.24 are results of this project. Their proofs in this section have not had an outside reading. They rest on cited results of Sections 3.45, 3.47, 3.52, 3.57, 3.58, 3.59 and of Chapter 4 of Part 9, which are results of this project with a written proof.
- Proposition 9.5.11 is conditional on (IT'), and Proposition 9.5.13 is conditional on (NAM). For the bases $N_1 = h(k(x, g_0))$ of Theorem 9.5.48, (IT') is proved, so Proposition 9.5.11 holds for them with no hypothesis (Corollary 9.5.49).
- Theorem 9.5.22 is a summary.
- Corollary 9.5.26 is a result of this project. It is conditional on (SLE$_w$), which is open.
- Theorem 9.5.28 and Corollary 9.5.29 are results of this project, with no hypothesis beyond the class where the first exchange stops. Their proofs in this section have not had an outside reading.
- Definition 9.5.30 is a definition of this project. Lemma 9.5.31, Theorem 9.5.32 and Corollary 9.5.33 are results of this project. Their proofs in this section have not had an outside reading. Definition 9.5.30, Lemma 9.5.31 and Theorem 9.5.32, parts 1 to 3, are in Lean (tamnd/singularity-lean#947 and #966). Theorem 9.5.32, part 4, is in Lean, and Corollary 9.5.33 is in Lean for each side of the tower (tamnd/singularity-lean#975). The step of Corollary 9.5.33 from the tower of states to its two sides is not in Lean. Remark 9.5.34 lists open cases. Proposition 9.5.35 and Corollary 9.5.36 are results of this project. Their proofs in this section have not had an outside reading. They are in Lean (tamnd/singularity-lean#980). Remark 9.5.37 is a remark. Propositions 9.5.38, 9.5.40 and 9.5.41 and Corollary 9.5.39 are results of this project. Their proofs in this section have not had an outside reading. Proposition 9.5.40 is in Lean. Proposition 9.5.38, parts 1 and 3, and Corollary 9.5.39, parts 1 and 2, are in Lean, and part 2 of Proposition 9.5.38 is in Lean for single elements (tamnd/singularity-lean#998). Corollary 9.5.39, part 3, Proposition 9.5.41 and the last claim of Proposition 9.5.38, part 2, are in Lean (tamnd/singularity-lean#1001). Proposition 9.5.38, part 4, is not in Lean. Remark 9.5.42 lists open cases. Proposition 9.5.43, Lemmas 9.5.44, 9.5.45 and 9.5.47, Corollaries 9.5.46 and 9.5.49 and Theorem 9.5.48 are results of this project. Their proofs in this section have not had an outside reading, and they are not in Lean. Lemma 9.5.44 is known in substance. Remark 9.5.50 lists open cases.
- Corollary 9.5.26 is in Lean, in the form `Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange` (tamnd/singularity-lean#823). Lemma 9.5.27, Theorem 9.5.28 and Corollary 9.5.29 are proved in Lean with no hypothesis (`Singularity.T5OneStep.mem_of_krasner_of_isHenselianIn`, `Singularity.T5OneStep.secondLevelExchangeOneStep_holds` and `Singularity.T5OneStep.hasPropertyM_of_oneStepCase_holds`, tamnd/singularity-lean#865). No other statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section comes from three rounds of research notes on Target T5 and from two referee reports. The first round proved Propositions 9.5.1, 9.5.2, 9.5.6 and 9.5.7, Lemma 9.5.14 and Proposition 9.5.15 (N, AS, (iii), (iv), G and GE there). The second round proved Lemma 9.5.3, Propositions 9.5.8, 9.5.9, 9.5.19 and 9.5.21 and Theorem 9.5.10, and it stated the relative degrees of Section 9.7. The third round removed the countability of $k$ from Proposition 9.5.11, proved Proposition 9.5.12 and Theorem 9.5.16, and extended the first step of (NAM) to every Setting S with $g$ separable. The referee reports corrected several points: the placement of $V$ in Theorem 9.5.16 through the unique isomorphism of henselizations; the proof of Lemma 9.5.4 by Krasner's lemma; the statement that the gap that remains is of Type I or of inseparable Type II, with the attribution of the hard case of [Du] to Type II; the statement that criterion (F) adds an intrinsic test but no new fields; and the wording of part 3 of Proposition 9.5.11. A remark of the first round on the meaning of the gap cited an example that does not support it. We do not use it. Pseudo Cauchy sequences and the theorem that a pCs of algebraic type without a limit gives an immediate algebraic extension are due to Kaplansky [Kap42]. The theorem of Ostrowski on the degree of a defect extension is used through Proposition 3.59.4. Lemma 9.5.27, Theorem 9.5.28 and Corollary 9.5.29 follow the Lean proof of box G7 (tamnd/singularity-lean#865). Lemma 9.5.27 is the classical form of Krasner's lemma over a henselian field. The Lean file cites it from O. Endler, Valuation theory, Section 17. We did not check that source.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and their types, and the immediate algebraic extension after Lemma 9.5.14. Through Section 3.58, Lemma 9.5.44.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: for comparison in the paragraph on why SLE stays open.
- [BK15] A. Blaszczok and F.-V. Kuhlmann, Algebraic independence of elements in immediate extensions of valued fields, J. Algebra 425 (2015), 179-214. Used: for comparison in the Status of Lemma 9.5.45 and Theorem 9.5.48. We did not check its results against these statements.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 3.47.2, in Propositions 9.5.7 and 9.5.21 and in Theorem 9.5.10.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: for comparison in the Status of Lemma 9.5.45 and Theorem 9.5.48.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and their uniqueness, through fact (a) of Section 3.45, in Proposition 9.5.13 and Theorem 9.5.16.
- [KV14] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: through Theorem 9.4.10 and Proposition 9.4.14.
- [Du] A. Dutta, Extensions of valuations to rational function fields over completions, arXiv 2203.04801. Used: Theorem 4.2 (Type I and Type II), Proposition 1.5 and Proposition 9.3, for comparison after Corollary 9.5.18.
- [DG] A. Dutta and R. Ghosh, Relative approximation degrees and the henselian rationality problem over perfect fields, arXiv 2609.03451. Used: Problem 9.2, for comparison after Corollary 9.5.18.
