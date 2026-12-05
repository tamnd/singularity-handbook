---
title: The case split and dimension three
nodes: []
sources: [KK09, Kap42, Kuh10, Kuh-book, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The case split and dimension three

This section proves Target T5-R in cell 1 and treats the case $m = 1$. In cell 1 the element $t_1$ lies in the closure of $K_0$. Then the smaller field $K_0(t_2)$ is dense in $F$, and the property M goes up from $K_0(t_2)$ to $F$ by Proposition 3.45.10 (Proposition 9.2.1). Target T4 is not needed for this, and it gives a second proof. Then we show a simple fact on immediate extensions: the set of distances has no largest element, and over a discrete value group the distance is infinite (Lemma 9.2.2). An infinite distance gives a transcendental approximation type (Proposition 9.2.3). For $m = 1$ these facts show that both distances are infinite. So the hypothesis $\lambda_2 < \infty$ of T5-R is never met for $m = 1$, and M($F$) holds by an elementary argument (Theorem 9.2.4). Two examples in characteristic 3 and 2 show the computations. The last part gives a complete elementary proof of the step that makes $K_0(t_2)$ dense in $F$, the exchange of the levels (Lemma 9.2.8). This step is proved in Lean.

### Setting

We keep the setting of Section 9.1 and the data of Target T5 (Definition 9.1.1), with $m \ge 1$ (Lemma 9.1.3). Closures and henselizations are taken in $\hat F$. For a subfield $L$ of a valued field and an element $t$ the distance of $t$ to $L$ is $\sup \nu(t - L)$.

### Cell 1

**Proposition 9.2.1 (cell 1).** Assume the data of Target T5 with $\lambda_1 = \infty$.

1. $t_1 \in \bar K_0$, and $F \subseteq \overline{K_0(t_2)}$. So $K_0(t_2)$ is dense in $F$.
2. $\nu(t_2 - K_0) = \nu(t_2 - E)$. So the distance of $t_2$ to $K_0$ is $\lambda_2$.
3. The field $K_0(t_2)$ is in Setting RF (Definition 3.46.1) with $u = x$ and $y = t_2$, in case (b). So M($K_0(t_2)$) holds.
4. The element $t_1$ is transcendental over $K_0(t_2)$, and M($F$) holds. The valuation $\nu$ has local uniformization on $F$.
5. The hypotheses of Theorem 3.57.5 hold with $t_2$ in the role of the element of the first level and $s = 2$. So Corollary 3.57.6 gives a second proof of M($F$). The pair $(t_2, t_1)$ is good in the sense of Section 9.1, so Corollary 3.59.11 gives a third proof.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 3.47.2, part 3, through part 3. The proof of part 4 does not use Target T4.

Lean: `Singularity.PropertyMCompleteFirstLevel`, proved for each prime $p$ by `Singularity.T4Final.propertyMCompleteFirstLevel_holds` (tamnd/singularity-lean#777). It is Target T4 in the form with the element of the first level in $F$, and it is the input of the second proof in part 5. Part 1 and the data of Target T4 in part 5 are box C1, proved by `Singularity.T5ExchangeOfLevels.exchangeOfLevels_holds` (tamnd/singularity-lean#819, Lemma 9.2.8). The conclusion M($F$) of part 4 is `Singularity.T5ExchangeOfLevels.hasPropertyM_of_not_hasFiniteDistance` (tamnd/singularity-lean#819), in the data of T5-R, that is with $\lambda_2 < \infty$. Its proof follows the first proof of part 4, through Theorem 3.47.2 and Proposition 3.45.10, and it does not use Target T4. Parts 2 and 3 are not in Lean as separate statements.

*Proof.* (1) By Lemma 3.57.1, part 4, $\lambda_1 = \infty$ gives $t_1 \in \bar K_0$. The closure $C$ of $K_0(t_2)$ is a subfield of $\hat F$ (Lemma 3.57.1, part 1). It contains $K_0$, so it contains $\bar K_0$ and $t_1$. It contains $t_2$. So it contains $F = K_0(t_1, t_2)$. So for each $y \in F$ and each real number $\gamma$ there is $c \in K_0(t_2)$ with $\nu(y - c) > \gamma$, and $K_0(t_2)$ is dense in $F$ (Definition 3.45.4).

(2) The inclusion $\nu(t_2 - K_0) \subseteq \nu(t_2 - E)$ holds because $K_0 \subseteq E$. Let $c \in E$. Then $t_2 \ne c$, because $t_2$ is transcendental over $E$, so $\nu(t_2 - c)$ is a real number. The field $E = K_0(t_1)$ lies in $\bar K_0$ by part 1. So there is $a \in K_0$ with $\nu(c - a) > \nu(t_2 - c)$. Then $\nu(t_2 - a) = \nu(t_2 - c)$ by the strict triangle inequality. So $\nu(t_2 - c) \in \nu(t_2 - K_0)$.

(3) We check Definition 3.46.1. The field $k$ is algebraically closed of characteristic $p$, and $m \ge 1$. The element $t_2$ is transcendental over $E$, so it is transcendental over $K_0$. The valuation is trivial on $k$. By Lemma 9.1.2, part 4, the field $K_0(t_2)$ has the value group $\Gamma \ne 0$ and the residue field $k$, so it has rank one. The values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. So $K_0(t_2)$ is in Setting RF. Its value group $\Gamma$ is free of rank $m$, which is case (b) of Theorem 3.47.2, part 1. Theorem 3.47.2, part 3, gives M($K_0(t_2)$).

(4) The field $F = K_0(t_1, t_2)$ has the transcendence degree $2$ over $K_0$ (Lemma 9.1.2, part 3). So $t_1$ is transcendental over $K_0(t_2)$. We apply Proposition 3.45.10 to the valued function field $F$ of rank one (Lemma 9.1.2, part 3), the field $K_0(t_2)$ in the role of $E$, $s = 1$ and $y = t_1$. The field $K_0(t_2)$ is dense in $K_0(t_2)(t_1) = F$ by part 1, and M($K_0(t_2)$) holds by part 3. So M($F$) holds. Lemma 3.45.6 gives local uniformization.

(5) We check the hypotheses of Theorem 3.57.5. The field $F$ is a valued function field over $k$ with real values. The elements $x$ have values that are linearly independent over $\mathbb{Q}$. The transcendence degree of $F$ is $m + 2$, so $s = 2 \ge 1$. The element $t_2 \in F \subseteq \hat F$ is immediate over $K_0$, because $K_0(t_2)/K_0$ is a part of the immediate extension $F/K_0$. By part 1, $F \subseteq \overline{K_0(t_2)}$. So Theorem 3.57.5 and Corollary 3.57.6 apply, and they give M($F$). By part 2 the number $\lambda$ of Theorem 3.57.5 is $\Lambda(t_2) = \lambda_2$. For Corollary 3.59.11 take $y_1 = t_2$ and $y_2 = t_1$. Then $F = k(x, y_1, y_2)$, the residue field is $k$, the elements $x, y_1, y_2$ are algebraically independent, and $y_2$ lies in the closure of $k(x, y_1)$ by part 1. $\square$

In cell 1 the value $\lambda_2$ can be finite (Example 9.2.7) or infinite. So cell 1 contains fields with the hypothesis of T5-R. The first proof uses only Theorem 3.47.2 and Proposition 3.45.10. Theorem 3.57.5 needs more: $p$-bases, the perturbation of Section 3.52 in the case $\lambda_2 < \infty$, and the completion principle (Theorem 3.45.12). Proposition 3.45.10 is enough here, because $F$ is purely transcendental over $K_0(t_2)$.

### Immediate extensions and discrete value groups

**Lemma 9.2.2 (no largest distance).** Let $(L, \nu)$ be a valued field, and let $t$ be an element of a valued field extension of $L$ with $t \notin L$ and $L(t)/L$ immediate.

1. The set $\nu(t - L)$ has no largest element.
2. Let $\nu$ have real values, and let the value group of $L$ be discrete, that is, of the form $\mathbb{Z}\gamma_0$. Then $\nu(t - L)$ is not bounded above, and the distance of $t$ to $L$ is $\infty$. So $t$ lies in the closure of $L$ in each complete field that contains $L(t)$.

Status: a result of this project; the proof in this section has not had an outside reading. It is elementary, and part 1 is well known [Kap42].

This statement is not in Lean.

*Proof.* (1) Let $c \in L$. Then $t \ne c$, so $\gamma = \nu(t - c)$ is a value of $L(t)^\times$. The extension is immediate, so there is $d \in L$ with $\nu(d) = \gamma$. The element $(t - c)/d$ has the value $0$. Its residue $\bar a$ is not $0$, and it lies in the residue field of $L(t)$, which is the residue field of $L$. Take $a \in L$ with the residue $\bar a$. Then $\nu((t - c)/d - a) > 0$, so $\nu(t - (c + ad)) > \gamma$, and $c + ad \in L$. So $\gamma$ is not the largest element of $\nu(t - L)$.

(2) The set $\nu(t - L)$ is a nonempty subset of $\mathbb{Z}\gamma_0$ with $\gamma_0 > 0$. A nonempty subset of $\mathbb{Z}\gamma_0$ that is bounded above has a largest element. By part 1, $\nu(t - L)$ has no largest element, so it is not bounded above. So the distance is $\infty$, and there are $c_n \in L$ with $\nu(t - c_n) \to \infty$. $\square$

The hypothesis that the group is discrete is needed in part 2 (Exercise 4).

**Proposition 9.2.3 (an infinite distance gives the transcendental type).** Let $(L, \nu)$ be a valued field with real values, and let $t$ be an element of a valued field extension of $L$ that is transcendental over $L$ and has the distance $\infty$ to $L$. Then the approximation type of $t$ over $L$ is transcendental. In detail: let $f \in L[X]$ be nonzero of degree $d \ge 1$, let $\beta = \min\{\nu(f^{[i]}(t)) : 1 \le i \le d,\ f^{[i]} \ne 0\}$, and let $\gamma \in \nu(t - L)$ with $\gamma > 0$ and $\beta + \gamma > \nu(f(t))$. Then $\nu(f(c)) = \nu(f(t))$ for each $c$ in the ball of $\gamma$.

Status: a result of this project; the proof in this section has not had an outside reading. It is elementary. It is Remark 3.58.8 in the language of approximation types.

This statement is not in Lean.

*Proof.* The set $\nu(t - L)$ consists of real numbers, because $t \notin L$, and it is not bounded above. So it has no largest element. Let $f \in L[X]$ be nonzero. If $d = 0$, then $f$ is a constant, and its value is fixed. Let $d \ge 1$. The element $t$ is transcendental over $L$, so $f(t) \ne 0$ and $f^{[i]}(t) \ne 0$ for each $f^{[i]} \ne 0$. The coefficient $f^{[d]}$ is not $0$, so $\beta$ is a real number. The set $\nu(t - L)$ is not bounded above, so a number $\gamma$ as in the statement exists. Let $c \in L$ with $\nu(t - c) \ge \gamma$. For $i \ge 1$ we have $i\,\nu(c - t) \ge \nu(c - t) \ge \gamma$, because $\nu(c - t) > 0$. The Taylor formula at $t$ gives
$$f(c) - f(t) = \sum_{i = 1}^d f^{[i]}(t)\,(c - t)^i, \qquad \nu(f(c) - f(t)) \ge \beta + \gamma > \nu(f(t)).$$
So $\nu(f(c)) = \nu(f(t))$ on the ball of $\gamma$. The approximation type fixes the value of each $f$, so it is transcendental (Definition 3.58.2). $\square$

### The case $m = 1$

**Theorem 9.2.4 (dimension three).** Assume the data of Target T5 with $m = 1$, so that $\operatorname{trdeg}_kF = 3$.

1. $\lambda_1 = \lambda_2 = \infty$, and $K_0$ is dense in $F$.
2. The hypothesis $\lambda_2 < \infty$ of Target T5-R is never met. So T5-R holds for $m = 1$ because its hypothesis is empty.
3. The approximation types of $t_1$ over $K_0$ and of $t_2$ over $E$ are transcendental. Setting S (Definition 3.59.1) does not occur with $E = K_0(t_1)$ and $t = t_2$.
4. M($F$) holds, and $\nu$ has local uniformization on $F$. The proof uses only Proposition 3.45.10 and Example 3.45.13, part 3. It does not use Target T4, Target T9, Theorem 3.47.2 or Theorem 3.48.7.

Status: a result of this project; the proof in this section has not had an outside reading. It is elementary, given Proposition 3.45.10, whose proof had a line by line check inside the project.

This statement is not in Lean.

*Proof.* (1) The value group of $K_0 = k(x_1)$ is $\Gamma = \mathbb{Z}\nu(x_1)$, which is discrete. The element $t_1$ is not in $K_0$, and $E/K_0$ is immediate. So Lemma 9.2.2, part 2, gives $\lambda_1 = \infty$. The value group of $E$ is also $\Gamma$, by Lemma 9.1.2, part 4. The element $t_2$ is not in $E$, and $F/E$ is immediate. So Lemma 9.2.2, part 2, gives $\lambda_2 = \infty$. Now $t_1 \in \bar K_0$, so $\bar E = \bar K_0$ by Lemma 3.57.1, part 2. Then $t_2 \in \bar E = \bar K_0$, and $F = K_0(t_1, t_2) \subseteq \bar K_0$. So $K_0$ is dense in $F$.

(2) This follows from part 1.

(3) Proposition 9.2.3 applies to $t_1$ over $K_0$ and to $t_2$ over $E$, by part 1. Part 3 of Definition 3.59.1 asks for a pCs in $E$ of algebraic type with the limit $t_2$. Such a pCs does not exist. Indeed, let $(c_\rho)$ be a pCs in $E$ with the limit $t_2$. The values $\gamma_\rho = \nu(t_2 - c_\rho)$ form a strictly increasing family in the discrete group $\Gamma$, so they are not bounded above. So the family $(\gamma_\rho)$ is cofinal in $\nu(t_2 - E)$, and Lemma 3.58.4, part 2, shows that the pCs is of transcendental type. This is also Proposition 3.59.24.

(4) First, M($K_0$) holds. Let $u = x_1$ if $\nu(x_1) > 0$, and $u = x_1^{-1}$ if $\nu(x_1) < 0$. Then $K_0 = k(u)$, and $\nu$ on $K_0$ is the $u$-adic valuation times the positive number $\nu(u)$. Its valuation ring is $k[u]_{(u)}$. The proof of Example 3.45.13, part 3, uses only these facts, and it gives M($K_0$): the state $(k[u]_{(u)}, \{u\})$ is later than each state of $K_0$, and each element of $K_0^\times$ is a unit times a power of $u$. Second, $t_1$ and $t_2$ are algebraically independent over $K_0$, and $K_0$ is dense in $K_0(t_1, t_2) = F$ by part 1. The field $F$ is a valued function field over $k$ of rank one (Lemma 9.1.2, part 3). So Proposition 3.45.10 with $E = K_0$, $s = 2$ and $y = (t_1, t_2)$ gives M($F$). Lemma 3.45.6 gives local uniformization. $\square$

The theorem is not a new case of local uniformization. In dimension 3, local uniformization is known by Theorem 3.48.7 (with the input of [CP19] and [CJS20]), and here $F$ lies in the completion of the Abhyankar field $k(x_1)$, so [KK09, Theorem 1.5] also applies. What is new is the exact statement: for $m = 1$ the data of Target T5 force both distances to be infinite.

For $m = 1$, Theorem 9.50.16 also proves T5-HR: each finite immediate extension of $N_2$ lies in the closure of $h(K_0)$, and Kuhlmann's Theorem 2.6.7 applies.

**Remark 9.2.5 (the test bed of Cossart and Piltant).** Issue #416 names as a test bed the threefolds of Cossart and Piltant [CP19] with rational rank 1 and transcendence defect 2. Let $F'$ be a valued function field over $k$ of transcendence degree 3, with a valuation of rank one, the value group $\mathbb{Z}\gamma_0$ and the residue field $k$. Take $x_1 \in F'$ with $\nu(x_1) = \gamma_0$, and put $K_0 = k(x_1)$. Then $F'/K_0$ is immediate, and Lemma 9.2.2, part 2, puts each element of $F'$ in the closure of $K_0$. So $F'$ lies in the completion of the Abhyankar field $K_0$, and local uniformization holds by [KK09, Theorem 1.5]. Also Theorem 3.57.5 and Corollary 3.57.6 apply, with $m = 1$, $s = 2$ and any $t_1 \in F'$ that is transcendental over $K_0$, and they give M($F'$). If the value group of $F'$ has rational rank 1 and is not discrete, for example $\mathbb{Z}[1/p]$, then $F'$ is not an instance of the data of Target T5, because there the value group is $\mathbb{Z}\nu(x_1)$. Such fields have M by Theorem 3.48.7, with the input of [CP19] and [CJS20]. So T5-R has content only for $m \ge 2$, that is, in transcendence degree 4 and more.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input [KK09, Theorem 1.5] and, for the fields with a group that is not discrete, Theorem 3.48.7.

This statement is not in Lean.

### Examples

**Example 9.2.6 (a polynomial in characteristic 3).** Keep the data of Example 9.1.9: $p = 3$, $k = \overline{\mathbb{F}}_3$, $x = x_1$, $\nu(x) = 1$, and $t_1, t_2 \in x + x^2k[[x]]$. Let
$$f = X^3 - X - t_1 \in E[X].$$
In characteristic 3 we have $f(X + Y) = X^3 + Y^3 - X - Y - t_1$. So $f^{[1]} = -1$, $f^{[2]} = 0$ and $f^{[3]} = 1$.

1. $\nu(f(t_2)) = 1$.
2. $\nu(f(c)) = 1$ for each $c \in E$ with $\nu(t_2 - c) \ge 2$.
3. The value of $f$ is not fixed on the ball of $1$.

Status: a result of this project; the proof in this section has not had an outside reading. It is a direct computation.

This statement is not in Lean.

*Proof.* (1) $f(t_2) = t_2^3 - t_2 - t_1$. Here $\nu(t_2^3) = 3$, and $-t_2 - t_1 \equiv -2x = x$ modulo $x^2k[[x]]$, because $-2 = 1$ in $k$. So $f(t_2) \equiv x$ modulo $x^2k[[x]]$, and $\nu(f(t_2)) = 1$.

(2) We follow Proposition 9.2.3. The nonzero Hasse derivatives of positive order are $-1$ and $1$, so $\beta = 0$. The number $\gamma = 2$ lies in $\nu(t_2 - E)$: if $a_2$ is the coefficient of $x^2$ in $t_2$, then $c = x + (a_2 - 1)x^2 \in E$ has $t_2 - c \equiv x^2$ modulo $x^3$. Also $\gamma > 0$ and $\beta + \gamma = 2 > 1$. So $\nu(f(c)) = \nu(f(t_2)) = 1$ on the ball of $2$. Directly: $f(c) - f(t_2) = -(c - t_2) + (c - t_2)^3$ has a value at least $2$.

(3) The ball of $1$ contains $c = 0$ and $c = -x$, because $\nu(t_2) = 1$ and $t_2 + x \equiv 2x$ modulo $x^2$, so $\nu(t_2 + x) = 1$. Now $f(0) = -t_1$ has the value $1$. And $f(-x) = -x^3 + x - t_1$, and $x - t_1 \in x^2k[[x]]$. So $\nu(f(-x)) \ge 2$. $\square$

So the approximation type of $t_2$ over $E$ fixes the value of $f$ on the ball of $2$, but not on the larger ball of $1$. Part 3 shows why Definition 3.58.2 asks for some ball, and not for each ball.

**Example 9.2.7 (cell 1 with a finite distance).** Let $p = 2$, and keep the data of Test 1 in Section 3.58: $k = \overline{\mathbb{F}}_2$, $H = k((u^{\Gamma_0}))$ with $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $K_0 = k(u_1, u_2)$, $\tau_n$, $s_n$, $w = \sum_n\tau_n$ and $c_N = \sum_{n \le N}\tau_n$. Let $x_1 = u_1^{17}u_2^{-12}$ and $x_2 = u_1^{-41}u_2^{29}$ as in Proposition 3.58.9, part 6. Then $u_1 = x_1^{29}x_2^{12}$ and $u_2 = x_1^{41}x_2^{17}$, so $K_0 = k(x_1, x_2)$, and the values $\nu(x_1) = \lambda^4$ and $\nu(x_2) = \lambda^5$ with $\lambda = \sqrt2 - 1$ are linearly independent over $\mathbb{Q}$. The field $K_0(w)$ is countable. So there is $z \in u_1k[[u_1]] \subseteq H$ that is transcendental over $K_0(w)$, as in Proposition 3.58.13. Put
$$t_1 = z, \qquad t_2 = w, \qquad E = K_0(z), \qquad F = K_0(z, w) \subseteq H.$$

1. These are data of Target T5 with $m = 2$.
2. $\lambda_1 = \infty$ and $\lambda_2 = 1$. So $F$ lies in cell 1, and it satisfies the hypothesis $\lambda_2 < \infty$ of T5-R.
3. M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project; the proof in this section has not had an outside reading. It rests on Proposition 3.58.9 and its cited input, and on Proposition 9.2.1.

This statement is not in Lean.

*Proof.* (1) Each field between $K_0$ and $H$ is immediate over $K_0$, because $H$ has the value group $\Gamma_0$ and the residue field $k$. So $E/K_0$ and $F/E$ are immediate. The element $z$ is transcendental over $K_0(w)$, so it is transcendental over $K_0$. The element $w$ is transcendental over $K_0$ (Proposition 3.58.9, part 3). So $K_0(z, w)$ has the transcendence degree $2$ over $K_0$, and $w$ is transcendental over $E$.

(2) The truncations of $z$ are polynomials in $u_1$, and they converge to $z$. So $z \in \bar K_0$, and $\lambda_1 = \infty$. By Proposition 9.2.1, part 2, $\nu(w - E) = \nu(w - K_0)$. By Proposition 3.58.9, part 1, each element of this set is smaller than $1$, and it contains $\nu(w - c_N) = s_{N+1}$, which tends to $1$. So $\lambda_2 = 1$.

(3) This is Proposition 9.2.1, part 4. $\square$

Section 9.3 comes back to this field (Example 9.3.8). There we see that $t_2 = w$ has a transcendental approximation type over $E$, so the field lies in cell 2 too.

### The exchange of the levels

The proof of Proposition 9.2.1, part 1, cites Lemma 3.57.1 for the closure. The research plan of the target calls this step the exchange of the levels (box C1): when $\lambda_1 = \infty$, the element $t_2$ of the second level takes the role of the element of the first level, and the data of Target T4 hold for $(x, t_2)$. The next lemma gives a complete proof of this step. It uses only the definitions and the strict triangle inequality, and it works inside $F$, with no completion. This is also the form of the Lean proof.

For a subfield $L$ of $F$ we write $\operatorname{cl}(L)$ for the set of the $y \in F$ with this property: for each real number $\gamma$ there is $c \in L$ with $\nu(y - c) > \gamma$. So $\operatorname{cl}(L) = \bar L \cap F$. For $t \in F$ we write $\operatorname{dist}(t, L) = \sup_{c \in L}\nu(t - c)$, in $\mathbb{R} \cup \{\infty\}$, as in the Setting. So $\lambda_1 = \operatorname{dist}(t_1, K_0)$.

**Lemma 9.2.8 (the exchange of the levels).** Assume the data of Target T5.

1. For each subfield $L$ of $F$ the set $\operatorname{cl}(L)$ is a subfield of $F$ that contains $L$. If $L \subseteq L'$, then $\operatorname{cl}(L) \subseteq \operatorname{cl}(L')$.
2. Let $L$ be a subfield of $F$, and let $t \in F$. Then $\operatorname{dist}(t, L) = \infty$ if and only if $t \in \operatorname{cl}(L)$. In this case $L(t) \subseteq \operatorname{cl}(L)$.
3. Each field $L$ with $K_0 \subseteq L \subseteq F$ is immediate over $K_0$. In detail: for each $z \in F^\times$ there is $c \in K_0$ with $\nu(c) = \nu(z)$, and for each $z \in F$ with $\nu(z) = 0$ there is $c \in K_0$ with $\nu(z - c) > 0$.
4. If $\lambda_1 = \infty$, then $E = K_0(t_1) \subseteq \operatorname{cl}(K_0)$.
5. If $\lambda_1 = \infty$, then $\operatorname{cl}(K_0(t_2)) = F$. So $K_0(t_2)$ is dense in $F$.
6. If $\lambda_1 = \infty$, then the hypotheses of Corollary 8.1.3 hold with $s = 2$ and with $t_2$ in the role of $t_1$. So the data of Target T4 hold for $(x, t_2)$, and Corollary 8.1.3 gives M($F$).

Status: elementary. Parts 1 and 2 are Lemma 3.57.1, parts 1 and 4, for the elements of $F$, and part 3 is Lemma 9.1.2, part 4. We give the proof, and we do not claim that it is new. The proof in this section has not had an outside reading.

Lean: parts 4 to 6 are the named statement `Singularity.T5Assembly.ExchangeOfLevels`, proved for each $p$ with no hypothesis by `Singularity.T5ExchangeOfLevels.exchangeOfLevels_holds` (tamnd/singularity-lean#819, box C1). Its conclusion is `Singularity.IsCompleteOverFirstLevel` for $(x, t_2)$, which is the hypothesis of Corollary 8.1.3. The closure of part 1 is `Singularity.T1CompleteCase.limits`, with `Singularity.T5ExchangeOfLevels.limits_mono`. Part 2 is `Singularity.T5ExchangeOfLevels.not_hasFiniteDistance_iff` and `Singularity.T5ExchangeOfLevels.adjoin_insert_le_limits`. Part 3 is `Singularity.T5ExchangeOfLevels.isImmediateOver_trans` and `Singularity.T5ExchangeOfLevels.isImmediateOver_mono`. Part 5 and part 6 are `Singularity.T5ExchangeOfLevels.isCompleteOverFirstLevel_of_not_hasFiniteDistance`. The Lean statement asks the data of T5-R, so also $\lambda_2 < \infty$. The Lean proof does not use $\lambda_2 < \infty$, the transcendence of $t_1$ and $t_2$, the rank one, that $p$ is prime or that $k$ is algebraically closed.

*Proof.* (1) The set $\operatorname{cl}(L)$ contains $L$: for $y \in L$ take $c = y$, and then $\nu(y - c) = \infty$. Let $y, y' \in \operatorname{cl}(L)$, and let $\gamma$ be a real number.

Sums. Take $c, c' \in L$ with $\nu(y - c) > \gamma$ and $\nu(y' - c') > \gamma$. Then $\nu((y \pm y') - (c \pm c')) \ge \min(\nu(y - c), \nu(y' - c')) > \gamma$, and $c \pm c' \in L$. So $y \pm y' \in \operatorname{cl}(L)$.

Products. If $y = 0$ or $y' = 0$, then $yy' = 0 \in L$. Let $y, y' \ne 0$. Take $c' \in L$ with $\nu(y' - c') > \max(\nu(y'), \gamma - \nu(y))$. Then $\nu(c') = \nu(y')$, by the strict triangle inequality. Take $c \in L$ with $\nu(y - c) > \gamma - \nu(y')$. Then
$$yy' - cc' = y(y' - c') + c'(y - c).$$
The first term has the value $\nu(y) + \nu(y' - c') > \gamma$. The second term has the value $\nu(y') + \nu(y - c) > \gamma$. So $\nu(yy' - cc') > \gamma$, and $cc' \in L$. So $yy' \in \operatorname{cl}(L)$.

Inverses. Let $y \ne 0$. Take $c \in L$ with $\nu(y - c) > \max(\nu(y), \gamma + 2\nu(y))$. Then $\nu(c) = \nu(y)$, so $c \ne 0$ and $1/c \in L$. Also
$$\frac1y - \frac1c = \frac{c - y}{yc},$$
and this has the value $\nu(y - c) - 2\nu(y) > \gamma$. So $1/y \in \operatorname{cl}(L)$.

So $\operatorname{cl}(L)$ is a subfield of $F$. If $L \subseteq L'$, then each $c \in L$ that the definition asks for lies in $L'$. So $\operatorname{cl}(L) \subseteq \operatorname{cl}(L')$.

(2) The supremum of a set of real numbers and $\infty$ is $\infty$ exactly when the set has an element larger than each real number $\gamma$. For the set $\nu(t - L)$ this is the definition of $t \in \operatorname{cl}(L)$. If $t \in \operatorname{cl}(L)$, then $\operatorname{cl}(L)$ is a field that contains $L$ and $t$, by part 1. So it contains $L(t)$.

(3) Let $z \in F^\times$. The extension $F/E$ is immediate (Definition 9.1.1, part 4), so there is $c_1 \in E$ with $\nu(c_1) = \nu(z)$. The extension $E/K_0$ is immediate (part 3 of the definition), so there is $c \in K_0$ with $\nu(c) = \nu(c_1) = \nu(z)$. Now let $\nu(z) = 0$. There is $c_1 \in E$ with $\nu(z - c_1) > 0$, because $F$ and $E$ have the same residue field. Then $\nu(c_1) = 0$, so there is $c \in K_0$ with $\nu(c_1 - c) > 0$. So $\nu(z - c) \ge \min(\nu(z - c_1), \nu(c_1 - c)) > 0$. Thus $F$ and $K_0$ have the same value group and the same residue field. Let $K_0 \subseteq L \subseteq F$. The value group of $L$ lies between those of $K_0$ and $F$, and so does its residue field. So $L/K_0$ is immediate.

(4) By part 2 with $L = K_0$ and $t = t_1$, $\lambda_1 = \infty$ gives $t_1 \in \operatorname{cl}(K_0)$ and $E = K_0(t_1) \subseteq \operatorname{cl}(K_0)$.

(5) Put $L = K_0(t_2)$. By part 1, $\operatorname{cl}(L)$ is a field, and it contains $\operatorname{cl}(K_0)$, because $K_0 \subseteq L$. By part 4 it contains $t_1$. It contains $x_1, \dots, x_m$ and $t_2$, because they lie in $L$. So it contains $k(x, t_1, t_2) = F$. Thus for each $y \in F$ and each real number $\gamma$ there is $c \in K_0(t_2)$ with $\nu(y - c) > \gamma$. This says that $K_0(t_2)$ is dense in $F$ (Definition 3.45.4).

(6) We check the hypotheses of Corollary 8.1.3. The field $k$ is algebraically closed of characteristic $p$, and $m \ge 1$ (Lemma 9.1.3). The field $(F, \nu)$ is a valued function field over $k$ of rank one with $\operatorname{trdeg}_kF = m + 2$ (Lemma 9.1.2, part 3). So $s = 2 \ge 1$. The values of $x$ are linearly independent over $\mathbb{Q}$. The element $t_2$ lies in $F$, the field $K_0(t_2)$ is immediate over $K_0$ by part 3, and it is dense in $F$ by part 5. These are the hypotheses of Corollary 8.1.3 for $(F, x, t_2)$. $\square$

The exchange of the levels turns cell 1 into a case of Target T4. This is the second proof of M($F$) in Proposition 9.2.1, part 5. The first proof of part 4 of that proposition needs only part 5 of Lemma 9.2.8, Theorem 3.47.2 and Proposition 3.45.10. The Lean proof of cell 1 takes this first route. The theorem `Singularity.T5ExchangeOfLevels.hasPropertyM_of_not_hasFiniteDistance` (tamnd/singularity-lean#819) gives M($F$) in the data of T5-R with $\lambda_1 = \infty$. It applies `Singularity.T4Final.rationalFieldM_holds` (Theorem 3.47.2, part 3) to $K_0(t_2)$, and then `Singularity.T4CompletionPrinciple.purelyTranscendentalStep_holds` (Proposition 3.45.10) to the dense step from $K_0(t_2)$ to $K_0(t_2)(t_1) = F$. The second route, through Target T4, is `Singularity.T5Assembly.hasPropertyM_of_not_hasFiniteDistance_of_completeFirstLevel`. It takes Target T4 and box C1 as hypotheses, and both are proved (`Singularity.T4Final.propertyMCompleteFirstLevel_holds` and `Singularity.T5ExchangeOfLevels.exchangeOfLevels_holds`).

### Exercises

1. In Example 9.2.7, show directly that $\nu(w - c) < 1$ for each $c \in E$. Hint: for $c \in E$ take $a \in K_0$ with $\nu(c - a) > \nu(w - c)$, which exists because $z \in \bar K_0$, and use Proposition 3.58.9, part 1.
2. In the proof of Theorem 9.2.4, part 4, write the state $(k[u]_{(u)}, \{u\})$ and a regular system of parameters of the ring $R'$ of Proposition 3.45.10 in the case $\nu(x_1) = -1$. Hint: $u = x_1^{-1}$, and the ring $R'$ is $k[u, t'_1, t'_2]$ localized at $(u, t'_1, t'_2)$.
3. Let $m = 1$. Show that the completion $\hat F$ is isomorphic over $k$ to the field $k((u))$ of formal Laurent series, as valued fields up to a scaling of the values. Hint: by Theorem 9.2.4, part 1, $\hat F = \bar K_0$, and $\bar K_0$ is the completion of $k(u)$ with the $u$-adic valuation.
4. Show that the hypothesis of a discrete group in Lemma 9.2.2, part 2, is needed. Let $p = 3$, let $k = \overline{\mathbb{F}}_3$, let $H = k((x^{\mathbb{Q}}))$ be a field of Hahn series, let $L = \bigcup_n k(x^{1/3^n}) \subseteq H$, and let $t = \sum_{n \ge 1} x^{1 - 1/3^n} \in H$. Show that $\vartheta = t/x$ is a root of $X^3 - X - x^{-1}$, so that $L(t)/L$ is the classical immediate Artin-Schreier extension of degree 3 over the perfect hull of $k(x)$ [Kuh-book]. Show that $\nu(t - c) < 1$ for each $c \in L$, that the supremum of $\nu(t - L)$ is $1$, and that it is not attained. Hint: an element of $k(x^{1/3^n})$ is a Laurent series in $x^{1/3^n}$, so its support lies in $3^{-n}\mathbb{Z}$, and the support of $t$ has the points $1 - 3^{-j}$ for $j > n$, which are not in $3^{-n}\mathbb{Z}$; for the supremum use the partial sums of $t$.
5. In Example 9.2.6, find the largest ball of $\nu(t_2 - E)$ on which the value of $f$ is fixed. Hint: the ball of $\gamma$ for each integer $\gamma \ge 2$ works by part 2, and part 3 excludes the ball of $1$; the set $\nu(t_2 - E)$ contains no number between $1$ and $2$.

### What this section does not prove

- It does not prove T5-R in cells 2, 3 or 4. Section 9.3 proves cell 2.
- It does not prove T5-HR. In cell 1 with $\lambda_2 = \infty$, Theorem 3.57.5, part 2, gives the henselization of $F$ as the henselization of $k(x, b)$ for a $p$-basis $(x, b)$. We do not treat the finite immediate extensions of $N_2$ here. Theorem 9.50.16 proves T5-HR for $m = 1$.
- It does not give a new case of local uniformization in dimension 3. The case $m = 1$ is covered by [KK09, Theorem 1.5] and by Theorem 3.48.7.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Proposition 9.2.1 is a result of this project with the cited input of Theorem 3.47.2. Its second proof uses Target T4, which is Theorem 3.57.5 and Corollary 3.57.6 of the chapter on the complete case over the first level.
- Lemma 9.2.8 is elementary. It gives the full proof of Proposition 9.2.1, part 1, and of the data of Target T4 in part 5.
- Lemma 9.2.2, Proposition 9.2.3, Theorem 9.2.4 and Examples 9.2.6 and 9.2.7 are results of this project. Their proofs in this section have not had an outside reading.
- Remark 9.2.5 has the cited input [KK09, Theorem 1.5] and Theorem 3.48.7.
- Target T4 is the Lean proposition `Singularity.PropertyMCompleteFirstLevel`. It is proved in Lean for each prime $p$, in the form with the element of the first level in $F$ (`Singularity.T4Final.propertyMCompleteFirstLevel_holds`, tamnd/singularity-lean#777, Section 8.10) and in the closure form, with this element in a valued field over $F$ (`Singularity.T4Final.propertyMCompleteFirstLevelClosure_holds`, tamnd/singularity-lean#768 and tamnd/singularity-lean#777). Lemma 9.2.8, parts 4 to 6, is box C1 of the plan. It is proved in Lean for each prime $p$ with no hypothesis (`Singularity.T5ExchangeOfLevels.exchangeOfLevels_holds`, tamnd/singularity-lean#819). The conclusion M($F$) of Proposition 9.2.1 is proved in Lean in the data of T5-R with $\lambda_1 = \infty$ (`Singularity.T5ExchangeOfLevels.hasPropertyM_of_not_hasFiniteDistance`, tamnd/singularity-lean#819), with no use of Target T4. No other statement of this section is proved in Lean.
- No outside expert has read this section.

### Notes and references

The observation that a discrete value group forces an immediate element into the closure is old. It is the reason why the case of a discrete valuation of rank one is easier in many papers on local uniformization. Knaf and Kuhlmann call a field that lies in the completion of a subfield with an Abhyankar valuation a field in the *complete case*, and they prove local uniformization for it [KK09, Theorem 1.5]. Theorem 3.57.5 of the chapter on the complete case over the first level extends this to a field in the closure of a field $k(x, t_1)$ with a finite distance $\lambda$. Proposition 9.2.1 shows that cell 1 does not need this extension: the field $K_0(t_2)$ is in Setting RF, and M goes up along the dense step from $K_0(t_2)$ to $F$. In the plan of the target, cell 1 was the case where Target T4 is needed. This is not so.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5 (the complete case), in Remark 9.2.5 and after Theorem 9.2.4.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Lemma 9.2.2, part 1, in substance.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 3.47.2 and Proposition 3.58.9.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and Hahn series.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: through Theorem 3.48.7, in Remark 9.2.5.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: through Theorem 3.48.7, in Remark 9.2.5.
