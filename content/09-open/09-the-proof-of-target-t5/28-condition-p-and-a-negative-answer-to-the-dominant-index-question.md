---
title: "Condition (P) and a negative answer to the dominant index question"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Condition (P) and a negative answer to the dominant index question

Question 9.6.11 asks whether each defect step $\wp(\theta) = g$ over $N_2$ has a representative of one of the two kinds of Proposition 9.6.10: an element of $N_1$, or a polynomial $f_1(t_2)$ whose dominant set is $\{1\}$. A positive answer would give T5-HR for $N_2(\theta)$ with the old generators, as at the first level. Section 9.26 reduced the first half of the question to a hypothesis (P) on the set $R$ of the polynomial representatives (Theorem 9.26.25), and it split (P) into two statements (P1) and (P2) (Proposition 9.26.26). This section decides these statements. In general they are false, and the answer to Question 9.6.11 is negative. The steps of the counterexample are still henselian rational, but with a new generator. So a proof of T5-HR through the dominant index must allow a change of the generators $t_1, t_2$, and the last part of the section studies this change.

The section has four parts. The first part finds the exact form of (P1). Over a henselian base inside the Hahn field $H$, an Artin-Schreier class is trivial, ramified or a defect class (Lemma 9.28.1). A representative whose dominant set does not contain the index $1$ forces a class of $N_1$ that has no odd element (Theorem 9.28.10). When $\lambda_1 = \infty$ there is no such class, and (P1) holds (Proposition 9.28.5). The second part shows that such classes occur for the $t_1$ of Proposition 4.4.5, and that they give defect steps over $N_2$ of neither kind. The main computation is Theorem 9.28.19: for $g = D + \kappa w(t_2)^p$ with $\nu(\kappa) \notin p\Gamma$, no change of the representative brings the index $1$ into the dominant set. Theorem 9.28.23 gives explicit data for each algebraically closed field $k$, and Corollary 9.28.25 gives the negative answer to Question 9.6.11 in both halves. The third part widens the question. It allows all pairs of generators of $N_2$, and it shows that the widened question for one step is the existence of an element of the class that is a generator of $N_2$ (Theorem 9.28.27). This holds for many steps (Corollary 9.28.30). The fourth part works with independent pairs of t-elements (Definition 9.28.38). Such a pair stays independent when we exchange its two members (Lemma 9.28.39). For the counterexample this gives the type of $t_1$ and of $\theta$ over $h(k(y, t_2))$, so the tame descent gives T5-HR in the form $\mathrm{HR}^t$ (Theorem 9.28.41). The widened question holds for each step whose class has a first level defect part that dominates the rest (Proposition 9.28.45), also for steps that are not linear in a generator (Example 9.28.46), and at one step only three cases remain (Proposition 9.28.47). An independent pair passes through each step that satisfies a dominance condition (R*) (Theorem 9.28.49), and then T5-HR holds for $L_s$ (Corollary 9.28.50). The boundary $\mu^* = 0$ occurs with a step of neither kind (Theorem 9.28.51). For the purely inseparable part, one step has an exact criterion (Proposition 9.28.52), and the general case is an open question (Question 9.28.53).

The section does not prove T5-HR in any new cell. Its new cases of T5-HR are single examples (Theorems 9.28.23 and 9.28.41 and Example 9.28.46) and the chains of Corollary 9.28.50, which is conditional on (R*) at each step. It refers to Section 9.27 only by number, and it does not use its results.

### Setting

We keep the setting of Section 9.26: $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$, $N_1 = h(k(x, t_1))$, $N_2 = h(k(x, t_1, t_2))$, $\lambda_1 = \operatorname{dist}(t_1, h(K_0))$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$. All fields lie in $\tilde\Omega$. We write $\wp(u) = u^p - u$. For a field $B$ and $a \in B$, the *class* of $a$ is $[a]_B = a + \wp(B)$, and its *supremum* is $s([a]_B) = \sup_{c \in B}\nu(a - \wp(c))$. The group $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ is free of rank $m$ (Definition 9.1.1), and for each $\gamma \in \Gamma$ there is a monomial $x^\gamma \in K_0$ with the value $\gamma$.

Setting H. In parts of the section we work in Setting H of Section 3.60: $t_1, t_2$ lie in the Hahn field $H = k((x^\Gamma))$, and we take $\tilde\Omega$ inside an algebraic closure of $H$. Then $H^p$ is the set of the series with support in $p\Gamma$, and each $u \in H$ is $u = u_{ev} + u_{od}$, where $u_{ev} \in H^p$ collects the terms with exponents in $p\Gamma$ and $u_{od}$ collects the other terms ((F3) of Section 3.60). An element $u \in H$ is *odd* if $u = u_{od}$, that is, if its support lies in $\Gamma \setminus p\Gamma$. The element $0$ is odd. The odd elements form a $k$-vector space, and the product of an odd element and an element of $H^p$ is odd. A nonzero odd element has its value outside $p\Gamma$, because its value is the least point of its support.

Condition (T). In Setting H, condition (T) is condition (C) of Definition 3.60.1, part 4, for $(t_2, N_1)$. By Remark 9.6.2, (T) says that $t_2$ is a t-element over $N_1$ in the sense of Definition 9.26.2. Outside Setting H we use the words "t-element over $N_1$" in the same place.

Weights. For $f \in N_1[S]$ and $i \ge 1$ put $\beta_i(f) = \nu(f^{[i]}(t_2))$ and $w_i(f) = \beta_i(f) + i\lambda_2$, the *weight* of $f$ at the index $i$. It is $\infty$ if $f^{[i]} = 0$. As in Definition 9.26.17, $\mu_f = \min_{i \ge 1}w_i(f)$, $M(f)$ is the set of the indices where the minimum is attained, and $J(f) = \max M(f)$. We use three facts.

- (W1) Let $t_2$ be a t-element over $N_1$, and let $F \in N_1[S]$ be nonconstant. Then $\operatorname{dist}(F(t_2), N_1) = \mu_F$, and the supremum is not attained (Proposition 9.26.6 and Lemma 9.6.1, part 3; in Setting H this is also Lemma 3.60.10, part 1).
- (W2) Let $h \in N_1[S]$. Then $(h^p)^{[i]} = 0$ if $p \nmid i$, and $(h^p)^{[pj]} = (h^{[j]})^p$. Indeed, if $h = \sum_ka_kS^k$, the coefficient of $S^{pk - i}$ in $(h^p)^{[i]}$ is $\binom{pk}{i}a_k^p$. By Lucas' theorem this is $0$ in $k$ unless $p \mid i$, and $\binom{pk}{pj} \equiv \binom kj \pmod p$. In weights: $w_{pj}(h^p) = p\,w_j(h)$.
- (W3) Let $u \in \tilde\Omega$. If $\nu(u) > 0$, then $\nu(\wp(u)) = \nu(u)$. If $\nu(u) < 0$, then $\nu(\wp(u)) = p\nu(u)$.

The approximating sequence. When $t_2$ is a t-element over $N_1$, we fix $a_r \in N_1$ such that $\gamma_r = \nu(t_2 - a_r)$ increases strictly with the limit $\lambda_2$. By Lemma 9.26.3, part 1, $(a_r)$ is a pseudo Cauchy sequence of transcendental type with the limit $t_2$. By Proposition 9.26.5, part 1, it stays of transcendental type over each field $B'$ that is algebraic over $N_1$. So by Lemma 3.54.2, for each nonzero $P \in B'[S]$ we have $\nu(P(a_r)) = \nu(P(t_2))$ for all large $r$.

Representatives. For each $g \in N_2$ we use $R$ and $\mu^*$ as in Definition 9.26.17: $R$ is the set of the $f \in N_1[S]$ with $f(t_2) \in [g]_{N_2}$, and $\mu^* = \sup_{f \in R}\mu_f$. We use these words also when $\wp(\theta) = g$ is not a defect step. The step is of the *first kind* if $R$ contains a constant, and of the *second kind* if $R$ contains a nonconstant $f_1$ with $M(f_1) = \{1\}$. The statements (P1) and (P2) are those of Proposition 9.26.26:

- (P1) no $f \in R$ with $\mu_f = \mu^*$ has $1 \notin M(f)$;
- (P2) each $f \in R$ with $\mu_f = \mu^*$, $1 \in M(f)$ and $J(f) > 1$ has $\beta_{J(f)}(f) \in p\Gamma$.

In Setting H, an element $f \in R$ is *odd dominant* if $\mu_f < 0$, $1 \notin M(f)$, and $\beta_i(f) \notin p\Gamma$ for each $i \in M(f)$.

From Lemma 9.28.3 on, we assume that $t_2$ is a t-element over $N_1$, that is, (T) in Setting H, unless we say otherwise.

### Classes over a henselian base

**Lemma 9.28.1 (classes over a henselian base).** Let $B \subseteq \tilde\Omega$ be a henselian field with $K_0 \subseteq B$, the value group $\Gamma$ and the residue field $k$.

1. If $a \in B$ and $\nu(a) \ge 0$, then $a \in \wp(B)$.
2. Let $a \in B$ with $\nu(a) < 0$. If $\nu(a) \notin p\Gamma$, then $\nu(a - \wp(c)) \le \nu(a)$ for each $c \in B$. If $\nu(a) = p\gamma$ with $\gamma \in \Gamma$, there is $c \in K_0$ with $\nu(a - \wp(c)) > \nu(a)$.
3. Each class $[a]_B$ is of exactly one of three kinds. It is *trivial* if $a \in \wp(B)$. It is *ramified* if its supremum $s$ is attained. Then $s < 0$, $s \notin p\Gamma$, and $s$ is attained exactly at the elements of the class whose value is not in $p\Gamma$. It is a *defect class* if $s$ is not attained. Then $s \le 0$, and each element of the class has a value in $p\Gamma$ below $s$.
4. Let $B'$ be any field with $K_0 \subseteq B' \subseteq \tilde\Omega$ and the value group $\Gamma$, and let $y \in B'$. If $\nu(y) < 0$, then $\nu(\wp(y)) = p\nu(y) \in p\Gamma$. If $\nu(y) \ge 0$, then $\nu(\wp(y)) \ge 0$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (4) If $\nu(y) < 0$, then $\nu(y^p) = p\nu(y) < \nu(y)$, so $\nu(\wp(y)) = p\nu(y)$. If $\nu(y) \ge 0$, both terms have values at least $0$.

(1) This is Lemma 4.2.19.

(2) Let $\nu(a) \notin p\Gamma$, and let $c \in B$. By (4), $\nu(\wp(c))$ is in $p\Gamma$ or at least $0$, so it is not $\nu(a)$, and $\nu(a - \wp(c)) = \min(\nu(a), \nu(\wp(c))) \le \nu(a)$. Now let $\nu(a) = p\gamma$. The residue $r$ of $a/x^{p\gamma}$ lies in $k^\times$, and $k$ is perfect. Put $c = r^{1/p}x^\gamma \in K_0$. Then $\nu(a - c^p) > \nu(a)$, and $\nu(c) = \gamma > p\gamma = \nu(a)$, because $\gamma < 0$. So $\nu(a - \wp(c)) = \nu(a - c^p + c) > \nu(a)$.

(3) Let the class be not trivial. By (1), each element of the class has a negative value. If the supremum $s$ is attained at $a'$, then $\nu(a') \notin p\Gamma$ by (2), since otherwise (2) gives a larger value in the class. If an element $a''$ of the class has $\nu(a'') \notin p\Gamma$, then (2) applied to $a''$ gives $s \le \nu(a'')$, so $s = \nu(a'')$ is attained at $a''$. So the supremum is attained if and only if some element has its value outside $p\Gamma$, and then it is attained exactly at these elements. In the other case each element has a value in $p\Gamma$, and the supremum is not attained. Then $s \le 0$, because each value is negative. $\square$

**Lemma 9.28.2 (the defect criterion).** Let $B$ be as in Lemma 9.28.1, let $g \in B$, and let $\theta \in \tilde\Omega$ with $\wp(\theta) = g$. If $[g]_B$ is a defect class with the supremum $s$, then $\theta \notin B$, $[B(\theta) : B] = p$, $\operatorname{dist}(\theta, B) = s/p$, the supremum is not attained, and $B(\theta)/B$ is immediate. So $\wp(\theta) = g$ is a defect step over $B$. Conversely, if $\wp(\theta) = g$ is a defect step over $B$, then $[g]_B$ is a defect class.

Status: a known fact of Artin-Schreier theory (Kuhlmann). We give a proof in this setting.

This statement is not in Lean.

*Proof.* Let $c \in B$. Then $\wp(\theta - c) = g - \wp(c)$ has a value below $s \le 0$. So $\nu(\theta - c) < 0$, and $\nu(g - \wp(c)) = p\nu(\theta - c)$ by (W3). So $\nu(\theta - B) = \frac1p\nu(g - \wp(B))$, the supremum is $s/p$, and it is not attained. In particular $\theta \notin B$, and $X^p - X - g$ has no root in $B$, because its roots are $\theta + i$ with $i \in \mathbb{F}_p$. So it is irreducible, and $[B(\theta) : B] = p$.

Let $z \in \tilde\Omega$ be algebraic of degree $d < p$ over $B$. We show $\nu(\theta - z) < s/p$. Assume that $\nu(\theta - z) \ge s/p$, and put $e = g - \wp(z) = \wp(\theta - z)$. If $\nu(\theta - z) < 0$, then $\nu(e) = p\nu(\theta - z) \ge s$ by (W3). Otherwise $\nu(e) \ge 0 \ge s$. The extension $B(z)/B$ is separable, because its degree is less than $p$. Let $\operatorname{Tr}$ be its trace. Then $\operatorname{Tr}(z^p) = \operatorname{Tr}(z)^p$, so $dg - \wp(\operatorname{Tr}z) = \operatorname{Tr}(e)$. Since $d$ is a nonzero element of $\mathbb{F}_p$, $\wp(\operatorname{Tr}(z)/d) = \wp(\operatorname{Tr}z)/d$, and so
$$g - \wp(\operatorname{Tr}(z)/d) = \operatorname{Tr}(e)/d.$$
The field $B$ is henselian, so the conjugates of $e$ have the value $\nu(e)$, and $\nu(\operatorname{Tr}(e)/d) \ge \nu(e) \ge s$. But $\operatorname{Tr}(z)/d \in B$, so this element of the class has a value at least $s$. This is against the hypothesis that $s$ is not attained. So $\nu(\theta - z) < s/p$.

Now let $u = P(\theta)$ with $P \in B[X]$ of degree $n$ with $1 \le n < p$, and write $P = a\prod_{i=1}^n(X - z_i)$ in $\tilde\Omega[X]$. Each $z_i$ has degree less than $p$ over $B$, so $\nu(\theta - z_i) < s/p$. Take $c \in B$ with $\nu(\theta - c) > \nu(\theta - z_i)$ for each $i$. Then $\nu(c - z_i) = \nu(\theta - z_i)$, and
$$\frac{u}{P(c)} = \prod_{i=1}^n\Big(1 + \frac{\theta - c}{c - z_i}\Big),$$
where each fraction has a positive value. So $\nu(u) = \nu(P(c)) \in \Gamma$, and the residue of $u/P(c)$ is $1$. So the value group of $B(\theta)$ is $\Gamma$, and its residue field is $k$. So $B(\theta)/B$ is immediate.

For the converse, the class of $g$ is not trivial, because $\theta \notin B$. If it were ramified, with the supremum attained at $a' = g - \wp(c)$, then $\nu(a') \notin p\Gamma$ and $\nu(a') < 0$, so $\nu(\theta - c) = \nu(a')/p \notin \Gamma$ by (W3). Then $B(\theta)/B$ is not immediate. So the class is a defect class. $\square$

**Lemma 9.28.3 (algebraic elements at the two levels).** Let $\vartheta \in \tilde\Omega$ be algebraic over $N_1$.

1. For each $c \in N_2$ with $c \ne \vartheta$ there is $c' \in N_1$ with $\nu(\vartheta - c') = \nu(\vartheta - c)$.
2. $\operatorname{dist}(\vartheta, N_2) = \operatorname{dist}(\vartheta, N_1)$. If this distance is finite, then $\vartheta \notin N_2$.
3. Let $D \in N_1$, and let $[D]_{N_1}$ be a defect class with the supremum $s_D$. Then $[D]_{N_2}$ is a defect class with the supremum $s_D$, and the elements of $[D]_{N_2}$ have the same values as the elements of $[D]_{N_1}$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Put $\gamma = \nu(\vartheta - c) < \infty$. The field $N_1(t_2)$ has rank one, and its henselization is $N_2$. By (M2) of Section 3.55 there is $c'' \in N_1(t_2)$ with $\nu(c - c'') > \gamma$, so $\nu(\vartheta - c'') = \gamma$. Write $c'' = P(t_2)/Q(t_2)$ with $P, Q \in N_1[S]$ and $Q \ne 0$, and put $f = \vartheta Q - P \in N_1(\vartheta)[S]$. Then $f(t_2) = Q(t_2)(\vartheta - c'')$ is not $0$, so $f \ne 0$. By the approximating sequence (Setting), applied over $B' = N_1(\vartheta)$, there is $r$ with $\nu(f(a_r)) = \nu(f(t_2))$, $\nu(Q(a_r)) = \nu(Q(t_2))$ and $Q(a_r) \ne 0$. Put $c' = P(a_r)/Q(a_r) \in N_1$. Then $\vartheta - c' = f(a_r)/Q(a_r)$, and its value is $\nu(f(t_2)) - \nu(Q(t_2)) = \nu(\vartheta - c'') = \gamma$.

(2) By (1), each finite value $\nu(\vartheta - c)$ with $c \in N_2$ is also a value with $c \in N_1$. This gives the equality. If $\vartheta \in N_2$, then $c = \vartheta + x^\gamma \in N_2$ for each $\gamma \in \Gamma$, with $\nu(\vartheta - c) = \gamma$, so the distance is $\infty$.

(3) Let $\zeta \in \tilde\Omega$ with $\wp(\zeta) = D$. By Lemma 9.28.2 and its proof, $\nu(\zeta - c) = \frac1p\nu(D - \wp(c)) < s_D/p$ for each $c \in N_1$, and $\operatorname{dist}(\zeta, N_1) = s_D/p$ is finite. By (2), $\zeta \notin N_2$, and by (1) the sets $\nu(\zeta - N_2)$ and $\nu(\zeta - N_1)$ are equal. All these values are negative. For $c \in N_2$, (W3) gives $\nu(D - \wp(c)) = \nu(\wp(\zeta - c)) = p\nu(\zeta - c)$. So the values of the elements of $[D]_{N_2}$ are the values of the elements of $[D]_{N_1}$. The supremum is $s_D$ and it is not attained, so $[D]_{N_2}$ is a defect class by Lemma 9.28.1, part 3. $\square$

### Parity

**Definition 9.28.4 (the parity conditions).** Let $B \subseteq H$ be a henselian field with $K_0 \subseteq B$. The field $B$ has property *(Odd)* if each class $[a]_B$ contains an odd element of $B$. It has property *(Odd$^*$)* if each ramified class of $B$ contains an odd element of $B$. A field with (Odd) has no defect class: a defect class does not contain $0$, and a nonzero odd element has its value outside $p\Gamma$, against Lemma 9.28.1, part 3.

This statement is not in Lean.

**Proposition 9.28.5 (the closure of $K_0$ has (Odd)).** Let $B$ be a henselian field with $K_0 \subseteq B \subseteq \hat K_0$, where $\hat K_0$ is the closure of $K_0$ in $H$. Then $B$ has (Odd). Each $a \in B$ is congruent modulo $\wp(B)$ to a finite sum of monomials with exponents in $\Gamma \setminus p\Gamma$ and negative values. In particular $h(K_0)$ has (Odd), and if $\lambda_1 = \infty$, then $N_1$ has (Odd).

Status: a result of this project, with cited input Lemma 3.54.10. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $a \in B$. By Lemma 3.54.10, part 1, $\operatorname{acc}(a) = \infty$. So the support of $a$ has only finitely many points below $0$ (Definition 3.54.9), and the sum $a_-$ of the terms of $a$ with negative exponents is a finite sum of monomials. It lies in $K_0$. For $0 \ne \gamma \in \Gamma$ let $v_p(\gamma)$ be the largest $n$ with $\gamma \in p^n\Gamma$. It is finite, because $\Gamma$ is free of finite rank. Assume that the even part $e$ of $a_-$ is not $0$. Let $c$ be the sum of the monomials $r^{1/p}x^{\gamma/p}$ for the terms $rx^\gamma$ of $e$. Then $c \in K_0$, $c^p = e$, and
$$a - \wp(c) = (a - e) + c.$$
The negative part of the new element consists of the odd part of $a_-$ and of terms with exponents $\gamma/p$, for which $v_p(\gamma/p) = v_p(\gamma) - 1$. So the largest $v_p$ of a negative even exponent drops by $1$. After finitely many steps we get $a' \in [a]_B$ whose negative part $a'_-$ is odd. The element $a' - a'_-$ lies in $B$ and has a value at least $0$, so it lies in $\wp(B)$ by Lemma 9.28.1, part 1. So $a'_- \in [a]_B$.

If $\lambda_1 = \infty$, then $t_1 \in \hat K_0$ by Lemma 3.54.10, parts 1 and 2. The field $\hat K_0$ is complete of rank one, so it is henselian, and it contains $h(K_0)(t_1)$. So $N_1 \subseteq \hat K_0$. $\square$

**Proposition 9.28.6 ((Odd$^*$) is the same as (Odd)).** Let $B \subseteq H$ be a henselian field with $K_0 \subseteq B$, and let $[D]_B$ be a defect class with the supremum $s_D$. Let $\kappa \in K_0$ be a monomial with $\nu(\kappa) < s_D$ and $\nu(\kappa) \notin p\Gamma$. Such monomials exist, because the coset $\nu(x_1) + p\Gamma$ is not bounded below.

1. The class $[\kappa + D]_B$ is ramified, and its supremum $\nu(\kappa)$ is attained.
2. This class contains no odd element.

So (Odd$^*$) implies that $B$ has no defect class, and (Odd$^*$) is equivalent to (Odd).

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Since $\nu(\kappa) < s_D$, there is $c \in B$ with $\nu(D - \wp(c)) > \nu(\kappa)$. Then $\kappa + D - \wp(c)$ has the value $\nu(\kappa)$, which is negative and not in $p\Gamma$. By Lemma 9.28.1, part 3, the class is ramified with the supremum $\nu(\kappa)$.

(2) Assume that $z = \kappa + D - \wp(c)$ is odd for some $c \in B$. The monomial $\kappa$ is odd, so $D - \wp(c) = z - \kappa$ is odd. It is not $0$, because $D \notin \wp(B)$. So its value is not in $p\Gamma$. This is against Lemma 9.28.1, part 3, for the defect class $[D]_B$.

If $B$ has (Odd$^*$) and a defect class, (1) and (2) give a ramified class with no odd element, which is impossible. So $B$ has no defect class. Then each class is trivial, and contains $0$, or ramified, and contains an odd element by (Odd$^*$). This is (Odd). The other direction holds by definition. $\square$

### The exact form of (P1)

In this part a defect step $\wp(\theta) = g$ over $N_2$ is fixed, and we work in Setting H with (T).

**Lemma 9.28.7 (peeling at any index).** Let $f \in R$ with $\mu = \mu_f < 0$, and let $i \in M(f)$ with $i > 1$ and $\beta_i(f) \in p\Gamma$. Then $i = p^s$ with $s \ge 1$, and there is $D \in K_0$ with $\nu(f^{[i]}(t_2) - D^p) > \beta_i(f)$. Put
$$f_{new} = f - D^pS^i + DS^{i/p}.$$
Then $f_{new} \in R$. If $M(f) \ne \{i\}$, then $\mu_{f_{new}} = \mu$, $M(f_{new}) = M(f) \setminus \{i\}$, and $\beta_j(f_{new}) = \beta_j(f)$ for each $j \in M(f_{new})$. If $M(f) = \{i\}$, then $\mu_{f_{new}} > \mu$. In both cases, if $1 \notin M(f)$, then $1 \notin M(f_{new})$. So, if $\mu^* < 0$ and $f$ is a maximizer ($\mu_f = \mu^*$) with $1 \notin M(f)$, then there is a maximizer $f'$ with $M(f') = \{i \in M(f) : \beta_i(f) \notin p\Gamma\}$, this set is not empty, and $f'$ is odd dominant.

Status: a result of this project, from Proposition 9.26.23. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* By Proposition 9.26.18, part 2, $i$ is a power of $p$. The proof of Proposition 9.26.23 uses the index $J$ only through $J = p^s$ and $J \in M(f)$, so it applies to $i$. We repeat the points. The element $D$ exists as in Lemma 9.28.1, part 2. The identity $f_{new}(t_2) = f(t_2) - \wp(Dt_2^{i/p})$ gives $f_{new} \in R$. The Hasse derivatives of positive order change only at $i$ and at $i/p$. At $i$ the new weight is greater than $\mu$. At $i/p$ the added term $D$ has the weight $\nu(D) + (i/p)\lambda_2 = \mu/p > \mu$, because $\mu < 0$. So this term does not change $\beta_{i/p}$ if $i/p \in M(f)$, and it does not bring $i/p$ into the dominant set if $i/p \notin M(f)$. The claims on $\mu_{f_{new}}$, $M(f_{new})$ and $\beta_j$ follow, as in Proposition 9.26.23. The index $1$ can change only when $i = p$, and then it does not enter the dominant set.

For the last claim, peel the indices of $M(f)$ with values in $p\Gamma$ one at a time. Each step keeps $\mu^*$, removes one index and keeps the other values $\beta_j$. If all indices of $M(f)$ had values in $p\Gamma$, the last step would have $M = \{i\}$ and would give $\mu > \mu^*$, which is impossible. So the result $f'$ has the stated dominant set, $1 \notin M(f')$, and $f'$ is odd dominant. $\square$

Let $f \in R$ be odd dominant, and put $\mu = \mu_f$ and $J = J(f)$. By Proposition 9.26.18, part 2, each $i \in M(f)$ is a power of $p$ with $i \ge p$. For $i \in M(f)$ the element $f^{[i]}(t_2)$ has the value $\beta_i = \beta_i(f) \in \Gamma$, so there is a monomial $\kappa_i \in K_0$ with $\nu(f^{[i]}(t_2) - \kappa_i) > \beta_i$. Each $\kappa_i$ is odd, because $\beta_i \notin p\Gamma$. Put
$$\Phi(Z) = \sum_{i \in M(f)}\kappa_iZ^i \in K_0[Z].$$
This is an additive polynomial of degree $J$. For $u \in H$ the element $\Phi(u)$ is odd, because $\kappa_iu^i = \kappa_i(u^{i/p})^p$ is an odd monomial times an element of $H^p$.

**Lemma 9.28.8 (expansion and values).** Let $f$ and $\Phi$ be as above.

1. Let $u \in \tilde\Omega$ with $\nu(u) < \lambda_2$. Then $\nu(\Phi(u)) = \beta_J + J\nu(u) < \mu$. For $b \in N_1$ the number $\rho_b = \beta_J + J\nu(t_2 - b)$ is the value of $\Phi(t_2 - b)$, and it lies in $\Gamma \setminus p\Gamma$.
2. For all large $r$, with $b_1 = a_r$, we have $f(t_2) = f(b_1) + \Phi(t_2 - b_1) + \Delta_1$ with $\Delta_1 \in N_2$ and $\nu(\Delta_1) > \mu$.
3. For all $b, b_1 \in N_1$, $\Phi(t_2 - b_1) = \Phi(t_2 - b) + \Phi(b - b_1)$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) For $i \in M(f)$ the term $\kappa_iu^i$ has the value $\beta_i + i\nu(u) = \mu - i(\lambda_2 - \nu(u))$. These values decrease strictly in $i$, so the term of the index $J$ has the least value, and this value is less than $\mu$. For $u = t_2 - b$ we have $\nu(u) < \lambda_2$, because the distance is not attained, and $\nu(u) \in \Gamma$. Since $J$ is a power of $p$ with $J \ge p$, $J\nu(u) \in p\Gamma$, while $\beta_J \notin p\Gamma$.

(2) By Taylor's formula at $t_2$, $f(b_1) = \sum_{j \ge 0}f^{[j]}(t_2)(b_1 - t_2)^j$. For a power $i$ of $p$ we have $(b_1 - t_2)^i = -(t_2 - b_1)^i$, also for $p = 2$. So
$$\Delta_1 = \sum_{i \in M(f)}\big(f^{[i]}(t_2) - \kappa_i\big)(t_2 - b_1)^i - \sum_{j \ge 1,\, j \notin M(f)}f^{[j]}(t_2)(b_1 - t_2)^j.$$
A term of the first sum has the value $\nu(f^{[i]}(t_2) - \kappa_i) + i\gamma_r$, and this tends to $\nu(f^{[i]}(t_2) - \kappa_i) + i\lambda_2 > \mu$. A term of the second sum has the value $\beta_j + j\gamma_r$, and this tends to $w_j(f) > \mu$. There are finitely many terms, so for large $r$ each term has a value greater than $\mu$.

(3) $\Phi$ is additive. $\square$

**Lemma 9.28.9 (the dichotomy).** Let $r$ be large as in Lemma 9.28.8, part 2, and put $b_1 = a_r$. For $b \in N_1$ put $C_b = f(b_1) + \Phi(b - b_1) \in N_1$. Then for each $c \in N_1$ we have $\nu(C_b - \wp(c)) \le \rho_b$, and if $\nu(C_b - \wp(c)) < \rho_b$, then this value lies in $p\Gamma$. So $[C_b]_{N_1}$ is not trivial, its supremum is at most $\rho_b$, and if it is ramified, its supremum is $\rho_b$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $\theta' \in \tilde\Omega$ with $\wp(\theta') = f(t_2)$. Since $f(t_2) - g \in \wp(N_2)$, $\theta' \in N_2(\theta)$. By Lemma 9.28.8, parts 2 and 3,
$$\wp(\theta' - c) = f(t_2) - \wp(c) = (C_b - \wp(c)) + \Phi(t_2 - b) + \Delta_1,$$
with $\nu(\Phi(t_2 - b)) = \rho_b < \mu < \nu(\Delta_1)$. If $\nu(C_b - \wp(c)) > \rho_b$, then $\nu(\wp(\theta' - c)) = \rho_b$, a negative value outside $p\Gamma$. The field $N_2(\theta)$ has the value group $\Gamma$, because the step is immediate. So this is against Lemma 9.28.1, part 4. If $\nu(C_b - \wp(c)) < \rho_b$, then it is the value of $\wp(\theta' - c)$, which is negative, so it lies in $p\Gamma$ by Lemma 9.28.1, part 4. The last sentence follows with Lemma 9.28.1, part 3: an element of a ramified class with the attained supremum has its value outside $p\Gamma$. $\square$

**Theorem 9.28.10 (the exact form of (P1)).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $f \in R$ be odd dominant. Then for all large $r$ the class $\Xi_r = [f(a_r)]_{N_1}$ contains no odd element of $N_1$. So $\Xi_r$ is a defect class of $N_1$ with a supremum at most $\rho_{a_r}$, or a ramified class of $N_1$ with the supremum $\rho_{a_r}$ and no odd element. Consequently:

1. If $N_1$ has (Odd), then no element of $R$ is odd dominant, and (P1) holds for each defect step over $N_2$ with $\mu^* < 0$. By Proposition 9.28.5 this is so when $\lambda_1 = \infty$.
2. At the first level the same holds. Let $t \in H \setminus \hat K_0$, put $N = h(k(x, t))$, and let $\wp(\theta) = g$ be a defect step over $N$. Then no representative $f \in h(K_0)[S]$ of the step is odd dominant (with $t$ in the place of $t_2$ and $h(K_0)$ in the place of $N_1$), and each maximizer $f$ with $\mu_f < 0$ has $1 \in M(f)$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $r$ be large as in Lemma 9.28.8, part 2, put $b_1 = a_r$, and assume that $A_1 = f(b_1) - \wp(c_1)$ is odd for some $c_1 \in N_1$. For $r' > r$ put $b = a_{r'}$. The element $A_1 + \Phi(b - b_1) = C_b - \wp(c_1)$ of $N_1$ is odd, as a sum of odd elements. It is not $0$, because $[C_b]_{N_1}$ is not trivial (Lemma 9.28.9). So its value is not in $p\Gamma$, and Lemma 9.28.9 gives $\nu(A_1 + \Phi(b - b_1)) = \rho_b$. With Lemma 9.28.8, part 3,
$$\nu(A_1 + \Phi(t_2 - b_1)) \ge \min\big(\nu(A_1 + \Phi(b - b_1)), \nu(\Phi(t_2 - b))\big) = \rho_b.$$
As $r'$ grows, $\rho_b = \beta_J + J\gamma_{r'}$ tends to $\mu$. So $\nu(A_1 + \Phi(t_2 - b_1)) \ge \mu$. Let $z \in \tilde\Omega$ be a root of $\Phi(Z) + A_1$. It is algebraic over $N_1$, and by additivity $\Phi(t_2 - b_1 - z) = \Phi(t_2 - b_1) + A_1$ has a value at least $\mu$. If $\nu(t_2 - b_1 - z) < \lambda_2$, Lemma 9.28.8, part 1, gives a value less than $\mu$. So $\nu(t_2 - (b_1 + z)) \ge \lambda_2$, and $b_1 + z$ is algebraic over $N_1$. This is against the algebraic point test for $t_2$ (Lemma 9.6.1, part 1). So $\Xi_r$ has no odd element. In particular it is not trivial, since $0$ is odd. By Lemma 9.28.9 with $b = b_1$, where $C_{b_1} = f(a_r)$, its supremum is at most $\rho_{a_r}$, and it is $\rho_{a_r}$ if the class is ramified.

(1) If $N_1$ has (Odd), each $\Xi_r$ has an odd element, so no element of $R$ is odd dominant. If $\mu^* < 0$ and a maximizer $f$ has $1 \notin M(f)$, Lemma 9.28.7 gives an odd dominant maximizer. This is impossible, so (P1) holds.

(2) By Lemma 3.60.7, parts 3 and 4, $t$ is a t-element over $h(K_0)$. The proof above uses only these facts: the base is a henselian field inside $H$ that contains $K_0$; the element is a t-element over the base; the step is immediate over the henselization of the base and the element; and the classes $\Xi_r$ of the base. The base $h(K_0)$ has (Odd) by Proposition 9.28.5. So the proof of part 1 applies, and Lemma 9.28.7 applies at the first level with the same proof. $\square$

Part 2 extends Lemma X in the block on the irrational case after the proof of Theorem 4.4.4 from $M(f) = \{J\}$ to arbitrary dominant sets. It does not use Corollary 4.3.11, part 5, or the Frobenius reduction.

**Remark 9.28.11 (scope of Theorem 9.28.10).** The proof uses $t_2$ only through (T), the approximating sequence and the value group of $N_2(\theta)$. It does not use $t_2 \in H$: the elements that must be odd are $A_1$ and $\Phi(b - b_1)$, and they lie in $N_1 \subseteq H$.

The theorem is about representatives, and a representative that is not a maximizer can have $1 \notin M(f)$. Let $f_1 \in R$ with $M(f_1) = \{1\}$ and $\mu_{f_1} < 0$, and let $D \in K_0$ be a monomial with $\nu(D) + \lambda_2 < \mu_{f_1}/p$. Put $f = f_1 + D^pS^p - DS$, so that $f(t_2) = f_1(t_2) + \wp(Dt_2)$ and $f \in R$. Then $w_p(f) = p(\nu(D) + \lambda_2) < \mu_{f_1}$, and $w_1(f) \ge \min(\mu_{f_1}, \nu(D) + \lambda_2) > w_p(f)$, while the weights at the other indices are those of $f_1$. So $M(f) = \{p\}$, with $\beta_p(f) = p\nu(D) \in p\Gamma$.

In the cell $\lambda_1 = \infty$, part 1 gives (P1) for each step. There (P2), the case $\mu^* = 0$ and the attainment of $\mu^*$ stay open.

This statement is not in Lean.

**Proposition 9.28.12 (the argument with the index $1$).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $f \in R$ with $\mu = \mu_f < 0$, $1 \in M(f)$, $J = J(f) > 1$, and $\beta_i(f) \notin p\Gamma$ for each $i \in M(f)$ with $i > 1$. Define $\kappa_i$ for $i \in M(f)$ as above, and put $\Phi(Z) = \sum_{i \in M(f)}\kappa_iZ^i$, now with the term $\kappa_1Z$.

1. Lemmas 9.28.8 and 9.28.9 hold for $f$ and $\Phi$, with $\rho_b = \beta_J + J\nu(t_2 - b) \notin p\Gamma$.
2. Let $r$ be large and $b_1 = a_r$. If some $A_1 \in [f(b_1)]_{N_1}$ has $\nu(A_1 + \Phi(a_{r'} - b_1)) \notin p\Gamma$ for all large $r'$, then we get a contradiction.
3. The hypothesis of part 2 holds if $A_1$ is odd and $\kappa_1(a_{r'} - b_1)$ is odd for all large $r'$. Call this condition (Par). For example, (Par) holds for an odd $A_1$ if $\beta_1(f) \in p\Gamma$ and the differences $a_{r'} - b_1$ are odd.

So, if $N_1$ has (Odd) and (Par) holds for an odd element of the class, then no such $f$ exists.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The proofs of Lemmas 9.28.8 and 9.28.9 use only that $\Phi$ is additive, that each index of $M(f)$ is a power of $p$, that the term of the index $J$ has the least value, and that $\rho_b \notin p\Gamma$. All of this holds, since $J \ge p$ and $\beta_J \notin p\Gamma$.

(2) Write $A_1 = f(b_1) - \wp(c_1)$. Then $A_1 + \Phi(b - b_1) = C_b - \wp(c_1)$ for $b = a_{r'}$. Its value is not in $p\Gamma$, so by Lemma 9.28.9 it is $\rho_b$. The rest of the proof of Theorem 9.28.10 uses only additivity and Lemma 9.28.8, part 1, so it gives the same contradiction.

(3) The terms of $\Phi$ with $i \ge p$ give odd elements. If $A_1$ and $\kappa_1(a_{r'} - b_1)$ are odd, then $A_1 + \Phi(a_{r'} - b_1)$ is odd. It is not $0$, by Lemma 9.28.9, so its value is not in $p\Gamma$. If $\beta_1(f) \in p\Gamma$, then $\kappa_1$ is a monomial with an exponent in $p\Gamma$, and the product with an odd element is odd. $\square$

What fails without (Par). Let $A_1$ be odd. The only part of $A_1 + \Phi(b - b_1)$ that can be even is the even part of $\kappa_1(b - b_1)$, and its value is at least $\beta_1 + \gamma_r$. If the value of $A_1 + \Phi(b - b_1)$ lies in $p\Gamma$, then it is the value of this even part, and Lemma 9.28.9 says only that it lies in the interval $[\beta_1 + \gamma_r, \rho_b)$. As $b$ tends to $t_2$, this interval tends to $[\beta_1 + \gamma_r, \mu)$, which is not empty, since $\beta_1 + \lambda_2 = \mu$. So no contradiction follows. At the first level Theorem 4.4.2 closes this gap through Lemma 4.4.1, and we know no form of Lemma 4.4.1 over $N_1$.

**Proposition 9.28.13 (Frobenius conjugation).** Let $q = p^e$ with $e \ge 1$, and let $\varphi(u) = u^q$.

1. $\theta^q - \theta = \sum_{i < e}g^{p^i}$, and $\theta^{1/q} - \theta \in N_2^{1/q}$. So $[g]_{N_2^{1/q}} = \varphi^{-1}([g]_{N_2})$.
2. Let $P \in N_1^{1/q}[S]$ with $P(t_2) \in [g]_{N_2^{1/q}}$, and put $F(S) = P^\varphi(S^q)$, where $P^\varphi$ has the coefficients of $P$ raised to the power $q$. Then $F \in R$ and $F(t_2) = P(t_2)^q$. The Hasse derivatives of $F$ of the orders not divisible by $q$ vanish, $\beta_{qi}(F) = q\beta_i(P)$, $\mu_F = q\mu_P$ and $M(F) = qM(P)$. Here $\beta_i(P)$, $\mu_P$ and $M(P)$ are taken over the base $N_1^{1/q}$, where $t_2$ is a t-element with the same distance $\lambda_2$. Each $F \in R$ that is a polynomial in $S^q$ comes in this way from some $P$.
3. The supremum of $\operatorname{dist}(y, N_1^{1/q})$ over $y \in [g]_{N_2^{1/q}}$ is $1/q$ times the supremum of $\operatorname{dist}(y, N_1)$ over $y \in [g]_{N_2}$. Also $\mu_P \le \mu^*/q$ for each $P$ as in part 2.
4. $\varphi^{-1}$ maps the classes of $N_1$ onto the classes of $N_1^{1/q}$, it keeps the kind of a class, and it divides the suprema by $q$. In particular, if $[t_1]_{N_1}$ is a defect class, then $[t_1^{1/q}]_{N_1^{1/q}}$ is a defect class with the supremum $\lambda_1/q$.

Status: a result of this project, with cited input Lemma 9.6.1, part 3. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) From $\theta^p = \theta + g$ we get $\theta^{p^{j+1}} = \theta^{p^j} + g^{p^j}$, and so $\theta^q = \theta + \sum_{i < e}g^{p^i}$. Then $(\theta^{1/q} - \theta)^q = \theta - \theta^q \in N_2$, so $c_0 = \theta^{1/q} - \theta \in N_2^{1/q}$, and $g^{1/q} = \wp(\theta^{1/q}) = g + \wp(c_0)$. For $c \in N_2$ we have $\varphi^{-1}(g + \wp(c)) = g^{1/q} + \wp(c^{1/q}) = g + \wp(c_0 + c^{1/q})$. So $\varphi^{-1}([g]_{N_2}) = [g]_{N_2^{1/q}}$.

(2) $F(t_2) = P^\varphi(t_2^q) = \varphi(P(t_2))$, and this lies in $\varphi([g]_{N_2^{1/q}}) = [g]_{N_2}$. The coefficients of $F$ lie in $N_1$, so $F \in R$. By Lucas' theorem, $\binom{qj}{l} \equiv 0 \pmod p$ unless $q \mid l$, and $\binom{qj}{qi} \equiv \binom ji \pmod p$. So the Hasse derivatives of $F$ of the orders not divisible by $q$ vanish, and $F^{[qi]}(S) = (P^{[i]})^\varphi(S^q)$. Then $F^{[qi]}(t_2) = P^{[i]}(t_2)^q$, and $\beta_{qi}(F) = q\beta_i(P)$. By Lemma 9.6.1, part 3, $t_2$ is a t-element over $N_1^{1/q}$ with the distance $\lambda_2$. So $\beta_{qi}(F) + qi\lambda_2 = q(\beta_i(P) + i\lambda_2)$, and this gives $\mu_F$ and $M(F)$. For the converse, let $F = G(S^q) \in R$ with $G \in N_1[S]$, and let $P$ be $G$ with the coefficients raised to the power $1/q$. Then $P(t_2) = \varphi^{-1}(F(t_2)) \in \varphi^{-1}([g]_{N_2}) = [g]_{N_2^{1/q}}$.

(3) The map $\varphi$ is an injective ring homomorphism of $\tilde\Omega$ with $\nu(\varphi(u)) = q\nu(u)$. It maps $N_1^{1/q}$ onto $N_1$ and $[g]_{N_2^{1/q}}$ onto $[g]_{N_2}$. So $\operatorname{dist}(\varphi(y), N_1) = q\operatorname{dist}(y, N_1^{1/q})$, and the first claim follows. For the second, $q\mu_P = \mu_F \le \mu^*$.

(4) $\varphi^{-1}$ is a field isomorphism from $N_1$ onto $N_1^{1/q}$ that divides the values by $q$, and $\varphi^{-1}(\wp(u)) = \wp(\varphi^{-1}(u))$. So it maps classes to classes, it divides the suprema by $q$, and it keeps the attainment of the suprema and the trivial classes. $\square$

So the second level Frobenius base of Definition 9.6.16 is a conjugation of the problem over $N_1$. It carries the defect class $[t_1]$ to the defect class $[t_1^{1/q}]$, and it does not remove it.

### The test case of Proposition 4.4.5

In this part we use the common data of the worked examples of Section 4.4: $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, the element $s \in H$ with $\operatorname{acc}(s) = 1$, and $\sigma = x_1^{-2}s$ with $\operatorname{acc}(\sigma) = -1$. We put $t_1 = \wp(\sigma)$, the element $t$ of Proposition 4.4.5. By Lemma 4.2.15, parts 2 to 5, $\operatorname{dist}(\sigma, K_0) = -1$ and $\lambda_1 = \operatorname{dist}(t_1, K_0) = \min(-p, -1) = -p$. As in the proof of Proposition 4.4.5, $t_1$ is transcendental over $K_0$, and $(K_0, t_1)$ is admissible. We work in Setting H.

**Lemma 9.28.14 (the class of $t_1$).** We have $\sigma \notin N_1$ and $\operatorname{dist}(\sigma, N_1) = -1$, and the supremum is not attained. The class $[t_1]_{N_1}$ is a defect class with the supremum $\lambda_1 = -p$. If $t_2$ is a t-element over $N_1$, the same holds over $N_2$: $\operatorname{dist}(\sigma, N_2) = -1$, not attained, and $[t_1]_{N_2}$ is a defect class with the supremum $-p$.

Status: a result of this project, with cited input Lemmas 4.2.15, 4.2.26 and 4.2.29, as in the proof of Proposition 4.4.5. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* This is the proof of Proposition 4.4.5 with a threshold. Since $K_0 \subseteq N_1$, $\operatorname{dist}(\sigma, N_1) \ge \operatorname{dist}(\sigma, K_0) = -1$ (Lemma 4.2.15, part 2). Assume that $c \in N_1$ has $\nu(\sigma - c) > \eta$ with $-1 < \eta < 0$. By Lemma 4.2.29 there is $F \in K_0[T]$ with $\nu(c - F(t_1)) > \eta$, so $\nu(\sigma - F(t_1)) > \eta$. Put $h = F^p - F - T$. Then $h$ is not constant, and $h(t_1) = \wp(F(t_1) - \sigma)$ has a value greater than $p\eta$ by (W3). So $\operatorname{dist}(h(t_1), K_0) > p\eta$, and Lemma 4.2.26 gives $\beta_1(h) + \lambda_1 > p\eta$, that is, $\beta_1(h) > p(\eta + 1) > 0$. By (W2), $h^{[1]} = -F^{[1]} - 1$. So $\nu(F^{[1]}(t_1) + 1) > 0$, $\nu(F^{[1]}(t_1)) = 0$, and $F$ is not constant. Lemma 4.2.26 for $F$ gives $\operatorname{dist}(F(t_1), K_0) \le \beta_1(F) + \lambda_1 = -p$. But for $a \in K_0$ we have $\nu(\sigma - a) < -1 < \eta < \nu(F(t_1) - \sigma)$, so $\nu(F(t_1) - a) = \nu(\sigma - a)$, and $\operatorname{dist}(F(t_1), K_0) = -1 > -p$. This is a contradiction. So $\operatorname{dist}(\sigma, N_1) = -1$.

Assume that $\nu(\sigma - c) = -1$ for some $c \in N_1$. Then $t_1 - \wp(c) = \wp(\sigma - c)$ has the value $-p \in p\Gamma$. Lemma 9.28.1, part 2, gives $c' \in K_0$ with $\nu(\wp(\sigma - c - c')) > -p$, and then $\nu(\sigma - c - c') > -1$ by (W3). This is against the first paragraph. So the supremum is not attained, and $\sigma \notin N_1$. For $c \in N_1$, $\nu(t_1 - \wp(c)) = p\nu(\sigma - c) < -p$, so the supremum of $[t_1]_{N_1}$ is $-p$, and it is not attained. By Lemma 9.28.1, part 3, the class is a defect class. Lemma 9.28.3, parts 2 and 3, with $\vartheta = \sigma$ and $D = t_1$, gives the statement over $N_2$. $\square$

**Corollary 9.28.15 ($N_1$ does not have (Odd$^*$)).** For the $t_1$ of this part, $N_1$ does not have (Odd$^*$). The field $N_1$ has classes of both kinds without odd elements: the defect class $[t_1]_{N_1}$, and the ramified classes $[\kappa + t_1]_{N_1}$ for each monomial $\kappa$ with $\nu(\kappa) < -p$ and $\nu(\kappa) \notin p\Gamma$.

Status: a result of this project, from Lemma 9.28.14 and Proposition 9.28.6. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* A defect class contains no odd element (Definition 9.28.4), and Proposition 9.28.6 with $D = t_1$ and $s_D = -p$ gives the ramified classes. $\square$

The corollary does not say that a ramified class without odd element is a class $\Xi_r$ of Theorem 9.28.10 for some defect step over $N_2$. In the examples below the class that occurs is the defect class $[t_1]$.

**Proposition 9.28.16 (a family of defect steps over $N_2$).** Let $t_2$ be a t-element over $N_1$. Let $P \in N_1[S]$ with $\nu(P(t_2)) > \lambda_1$, and put $g = t_1 + P(t_2)$. Then $\wp(\theta) = g$ is a defect step over $N_2$, the supremum of $[g]_{N_2}$ is $-p$, and $f = t_1 + P \in R$. Let $\kappa \in K_0$ be a monomial with $\beta = \nu(\kappa) \notin p\Gamma$, and let $b_1 \in N_1$ with $\gamma_1 = \nu(t_2 - b_1)$.

1. Let $P = \kappa(S - b_1)^p$, and assume $\beta + p\gamma_1 > \lambda_1$ and $\mu_0 = \beta + p\lambda_2 < 0$. Then $M(f) = \{p\}$, $\beta_p(f) = \beta \notin p\Gamma$, and $\mu_f = \mu_0$. Such parameters exist when $p(\lambda_2 - \gamma_1) < |\lambda_1|$.
2. Let $\kappa_1 \in K_0$ be a monomial with $\nu(\kappa_1) + \lambda_2 = \beta + p\lambda_2 = \mu_0 < 0$, let $P = \kappa_1(S - b_1) + \kappa(S - b_1)^p$, and assume $\min(\nu(\kappa_1) + \gamma_1, \beta + p\gamma_1) > \lambda_1$. Then $M(f) = \{1, p\}$, $J(f) = p$, $\beta_p(f) = \beta \notin p\Gamma$ and $\mu_f = \mu_0$. Such a $\kappa_1$ exists only if $(p - 1)\lambda_2 = \nu(\kappa_1) - \beta \in \Gamma$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $c \in N_2$. Then $g - \wp(c) = (t_1 - \wp(c)) + P(t_2)$. By Lemma 9.28.14 the first summand has a value in $p\Gamma$ below $-p = \lambda_1$, and the second has a value greater than $\lambda_1$. So $\nu(g - \wp(c)) = \nu(t_1 - \wp(c))$, the supremum of $[g]_{N_2}$ is $-p$, and it is not attained. Lemma 9.28.2 gives the defect step. Since $f(t_2) = g$, $f \in R$.

(1) $\nu(P(t_2)) = \beta + p\gamma_1 > \lambda_1$. The Hasse derivatives of $(S - b_1)^p = S^p - b_1^p$ of the orders $1$ to $p - 1$ vanish, so $f^{[p]} = \kappa$ is the only nonzero derivative of positive order. So $M(f) = \{p\}$ and $\mu_f = \beta + p\lambda_2$. For the parameters, take $b_1$ with $p(\lambda_2 - \gamma_1) < |\lambda_1|$, which is possible because $\gamma_r$ tends to $\lambda_2$. Then the open interval $(\lambda_1 - p\gamma_1, -p\lambda_2)$ is not empty. The coset $1 + p\Gamma$ lies in $\Gamma \setminus p\Gamma$, and it is dense in $\mathbb{R}$, because $p\Gamma = p\mathbb{Z} + p\sqrt2\mathbb{Z}$ is dense. So the interval contains a value $\beta \notin p\Gamma$, and $\kappa = x^\beta$ works.

(2) $\nu(P(t_2)) \ge \min(\nu(\kappa_1) + \gamma_1, \beta + p\gamma_1) > \lambda_1$. The nonzero derivatives of positive order of $f$ are $f^{[1]} = \kappa_1$ and $f^{[p]} = \kappa$, both with the weight $\mu_0$. $\square$

**Proposition 9.28.17 (the exchange of $t_1$).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and assume that $[g]_{N_2}$ contains an element $ut_1 + v$ with $u, v \in h(k(x, t_2))$ and $u \ne 0$. Let $\theta' \in N_2(\theta)$ with $\wp(\theta') = ut_1 + v$. Then $N_2(\theta) = h(k(x, \theta', t_2))$, and $x, \theta', t_2$ are algebraically independent over $k$. In particular, in Proposition 9.28.16 with the coefficients of $P$ in $h(k(x, t_2))$, we have $N_2(\theta) = h(k(x, \theta, t_2))$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Put $L' = h(k(x, \theta', t_2))$, inside $N_2(\theta)$. It contains $h(k(x, t_2))$, so it contains $u$ and $v$, and it contains $\wp(\theta')$. So it contains $t_1 = (\wp(\theta') - v)/u$. So $L'$ contains $k(x, t_1, t_2)$, and it is henselian, so it contains $N_2$. Then it contains $\theta = \theta' - (\theta' - \theta)$, because $\theta' - \theta \in N_2$. So $N_2(\theta) \subseteq L'$. Conversely $N_2(\theta)$ is henselian and contains $x, \theta', t_2$, so $L' \subseteq N_2(\theta)$. The field $N_2(\theta)$ has the transcendence degree $m + 2$ over $k$, and it is algebraic over $k(x, \theta', t_2)$. So the $m + 2$ elements $x, \theta', t_2$ are algebraically independent. In Proposition 9.28.16, $g = t_1 + P(t_2)$ itself has this form with $u = 1$ and $v = P(t_2)$. $\square$

### No representative of the second kind

The next theorem is the main computation of the section. It needs no parity condition and no property of $N_1$ beyond the type of $t_2$, and it does not use that the step is a defect step. It is a statement about the polynomial representatives of the elements $D + \kappa w(t_2)^p$.

**Lemma 9.28.18 (the shape of all representatives).** Let $g = D + e(t_2)$ with $D \in N_1$ and $e \in N_1[S]$, and let $f \in R$. Then
$$f = D + e + \wp(h) + F_+,$$
where $h \in N_1[S]$, $\wp(h) = h^p - h$ is computed in $N_1[S]$, $F_+ \in N_1[S]$, $\nu(F_+(t_2)) > 0$, and $w_i(F_+) > 0$ for each $i \ge 1$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Write $f(t_2) = g + \wp(c)$ with $c \in N_2$. Lemma 9.6.9 gives $h \in N_1[S]$ with $\nu(c - h(t_2)) > 0$. Put $F_+ = f - D - e - \wp(h)$. Then $F_+(t_2) = \wp(c - h(t_2))$, and its value is $\nu(c - h(t_2)) > 0$ by (W3). If $F_+$ is constant, its derivatives of positive order are $0$. Otherwise (W1) gives $\min_{i \ge 1}w_i(F_+) = \operatorname{dist}(F_+(t_2), N_1) \ge \nu(F_+(t_2) - 0) > 0$. $\square$

**Theorem 9.28.19 (no representative of the second kind).** Let $D \in N_1$, and let $\kappa \in N_1$ with $\beta = \nu(\kappa) \notin p\Gamma$.

1. Let $w \in N_1[S]$ be nonconstant, put $\mu_w = \min_{j \ge 1}w_j(w)$ and $\mu_0 = \beta + p\mu_w$, and assume $\mu_0 < 0$. Let $g = D + \kappa w(t_2)^p$. Then each $f \in R$ is nonconstant, has $\mu_f \le \mu_0$, and has $1 \notin M(f)$. The polynomial $f_0 = D + \kappa w^p$ lies in $R$, with $\mu_{f_0} = \mu_0$ and $M(f_0) = pM(w)$. So $\mu^* = \mu_0 < 0$ is attained, and $f_0$ is a maximizer with $1 \notin M(f_0)$.
2. Let $b_1 \in N_1$, and let $\kappa_1 \in N_1$ with $\nu(\kappa_1) + \lambda_2 = \beta + p\lambda_2 = \mu_0 < 0$. Let $g = D + \kappa_1(t_2 - b_1) + \kappa(t_2 - b_1)^p$. Then each $f \in R$ is nonconstant, has $\mu_f \le \mu_0$, and has $M(f) \ne \{1\}$. The polynomial $f_0 = D + \kappa_1(S - b_1) + \kappa(S - b_1)^p$ is a maximizer, with $M(f_0) = \{1, p\}$, $J(f_0) = p$ and $\beta_p(f_0) = \beta \notin p\Gamma$.

In both cases no element of $[g]_{N_2}$ lies in $N_1$, and no element is $f_1(t_2)$ with $M(f_1) = \{1\}$. If $\wp(\theta) = g$ is a defect step over $N_2$, then it is of neither kind of Definition 9.26.17, (P1) fails at $f_0$ in case 1, and (P2) fails at $f_0$ in case 2.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Let $f \in R$, and write $f = D + \kappa w^p + \wp(h) + F_+$ as in Lemma 9.28.18, with $e = \kappa w^p$. By (W2), the derivatives of positive order of $f$ are
$$f^{[i]} = -h^{[i]} + F_+^{[i]} \quad (p \nmid i), \qquad f^{[pj]} = (h^{[j]})^p + \kappa(w^{[j]})^p - h^{[pj]} + F_+^{[pj]}.$$
Put $\eta_j = w_j(h)$, and $\mu_h = \min_{j \ge 1}\eta_j$, with $\mu_h = \infty$ if $h$ is constant. The four kinds of terms have these weights.

- $(h^{[j]})^p$ at the index $pj$ has the weight $p\eta_j$, and its value $p\beta_j(h)$ lies in $p\Gamma$.
- $\kappa(w^{[j]})^p$ at the index $pj$ has the weight $\beta + pw_j(w) \ge \mu_0$, and its value lies in $\beta + p\Gamma$, so it is not in $p\Gamma$.
- $h^{[i]}$ at the index $i$ has a weight at least $\mu_h$.
- $F_+^{[i]}$ at the index $i$ has a positive weight.

The terms of the first two kinds at the same index have their values in different cosets of $p\Gamma$, so their sum has the smaller of the two values. We call this the *coset rule*.

Case A: $\mu_h \ge 0$. Let $j_1 \in M(w)$. At the index $pj_1$ the term $\kappa(w^{[j_1]})^p$ has the weight $\mu_0 < 0$, and every other term has a weight at least $0$. So $w_{pj_1}(f) = \mu_0$. At an index $pj$ with $j \notin M(w)$ every term has a weight greater than $\mu_0$, and at an index $i$ with $p \nmid i$ every weight is at least $0$. So $\mu_f = \mu_0$ and $M(f) = pM(w)$. In particular $f$ is not constant, and $1 \notin M(f)$.

Case B: $\mu_h < 0$. Let $j_0 \in M(h)$. At the index $pj_0$ the coset rule gives the weight $\min(p\mu_h, \beta + pw_{j_0}(w)) \le p\mu_h$ for the sum of the first two terms. The other two terms have weights at least $\mu_h$, and $\mu_h > p\mu_h$, or positive weights. So $w_{pj_0}(f) \le p\mu_h$, $f$ is not constant, and $\mu_f \le p\mu_h$. At the index $1$, $f^{[1]} = -h^{[1]} + F_+^{[1]}$ has a weight at least $\mu_h > p\mu_h \ge \mu_f$. So $1 \notin M(f)$. If $p\mu_h \le \mu_0$, then $\mu_f \le \mu_0$. If $p\mu_h > \mu_0$, take $j_1 \in M(w)$. At the index $pj_1$ the term $\kappa(w^{[j_1]})^p$ has the weight $\mu_0$, the term $(h^{[j_1]})^p$ has the weight $p\eta_{j_1} \ge p\mu_h > \mu_0$, and by the coset rule their sum has the weight $\mu_0$. The terms $h^{[pj_1]}$ and $F_+^{[pj_1]}$ have weights at least $\mu_h > p\mu_h > \mu_0$. So $w_{pj_1}(f) = \mu_0$, and $\mu_f \le \mu_0$.

The polynomial $f_0$ lies in $R$, because $f_0(t_2) = g$. Case A with $h = 0$ and $F_+ = 0$ gives $\mu_{f_0} = \mu_0$ and $M(f_0) = pM(w)$.

(2) Put $e = \kappa_1(S - b_1) + \kappa(S - b_1)^p$. Its only nonzero derivatives of positive order are $e^{[1]} = \kappa_1$ and $e^{[p]} = \kappa$, both with the weight $\mu_0$. Let $f \in R$, and write $f = D + e + \wp(h) + F_+$ as in Lemma 9.28.18. Then
$$f^{[1]} = \kappa_1 - h^{[1]} + F_+^{[1]}, \qquad f^{[p]} = \kappa + (h^{[1]})^p - h^{[p]} + F_+^{[p]},$$
$f^{[pj]} = (h^{[j]})^p - h^{[pj]} + F_+^{[pj]}$ for $j \ge 2$, and $f^{[i]} = -h^{[i]} + F_+^{[i]}$ for $p \nmid i$ and $i \ge 2$.

Case B': $\mu_h \le \mu_0$. Then $p\mu_h < \mu_h \le \mu_0$, because $\mu_0 < 0$. Take $j_0 \in M(h)$. At the index $pj_0$ the term $(h^{[j_0]})^p$ has the weight $p\mu_h$. If $j_0 = 1$, the term $\kappa$ has the weight $\mu_0 > p\mu_h$. The other terms have weights at least $\mu_h > p\mu_h$, or positive weights. So $w_{pj_0}(f) = p\mu_h < \mu_0$, and $f$ is not constant. At the index $1$ the weight is at least $\min(\mu_0, \mu_h) = \mu_h > p\mu_h$. So $1 \notin M(f)$ and $\mu_f < \mu_0$.

Case A': $\mu_h > \mu_0$. At the index $1$ the term $\kappa_1$ has the weight $\mu_0$, and the other terms have larger weights. So $w_1(f) = \mu_0$, and $f$ is not constant. At the index $p$ the term $\kappa$ has the weight $\mu_0$ and a value outside $p\Gamma$, the term $(h^{[1]})^p$ has the weight $p\eta_1$ and a value in $p\Gamma$, and the terms $h^{[p]}$ and $F_+^{[p]}$ have weights greater than $\mu_0$. If $p\eta_1 > \mu_0$, then $w_p(f) = \mu_0$ and $\beta_p(f) = \beta$. The case $p\eta_1 = \mu_0$ does not occur: equal weights at the same index give equal values, $p\beta_1(h) = \beta$, and $\beta \notin p\Gamma$. If $p\eta_1 < \mu_0$, then $w_p(f) = p\eta_1 < \mu_0$. At the other indices the weights are greater than $\mu_0$, except at an index $pj$ with $j \ge 2$ and $p\eta_j \le \mu_0$. So $\mu_f \le w_1(f) = \mu_0$. If $\mu_f = \mu_0$, then $1 \in M(f)$, and $M(f)$ also contains $p$ (when $p\eta_1 > \mu_0$) or an index $pj$ with $p\eta_j = \mu_0$. So $M(f) \ne \{1\}$. If $\mu_f < \mu_0$, then $1 \notin M(f)$.

In both cases $f$ is not constant, $\mu_f \le \mu_0$ and $M(f) \ne \{1\}$. For $f_0$, that is $h = 0$ and $F_+ = 0$, we get $M(f_0) = \{1, p\}$, $\beta_p(f_0) = \beta$ and $\mu_{f_0} = \mu_0$, so $f_0$ is a maximizer.

For the last claims: an element of the class in $N_1$ would be a constant element of $R$, and an element $f_1(t_2)$ with $M(f_1) = \{1\}$ would give $f_1 \in R$. (P1) asks that no maximizer has $1 \notin M$, and (P2) asks that a maximizer with $1 \in M$ and $J > 1$ has $\beta_J \in p\Gamma$. $\square$

**Remark 9.28.20 (why the index $1$ never comes to the front).** A change of the representative by $\wp(h(t_2))$ puts the term $(h^{[j]})^p$, with the weight $p\mu_h$, at the index $pj$. The term $\kappa(w^{[j]})^p$ can never cancel it, by the coset rule. And when $\mu_h < 0$ the weight $p\mu_h$ is below the weight $\mu_h$ that $h$ can give at the index $1$. So no change of the representative brings the index $1$ into the dominant set. The defect plays no role in this argument. This is also why Theorem 9.28.19 needs no parity condition: the coset rule replaces the odd and even parts of Proposition 9.28.12.

This statement is not in Lean.

**Corollary 9.28.21 (the families of Proposition 9.28.16).** Let $t_1$ be as in Proposition 4.4.5, and let $t_2$ be a t-element over $N_1$.

1. In Proposition 9.28.16, part 1, the step $\wp(\theta) = t_1 + \kappa(t_2 - b_1)^p$ is a defect step over $N_2$ of neither kind. Its value $\mu^* = \mu_0 = \beta + p\lambda_2$ is attained by $f = t_1 + \kappa(S - b_1)^p$, with $M(f) = \{p\}$, and (P1) fails.
2. In Proposition 9.28.16, part 2, the step is a defect step over $N_2$ of neither kind. Its value $\mu^* = \mu_0$ is attained by $f$ with $M(f) = \{1, p\}$ and $\beta_p(f) \notin p\Gamma$, and (P2) fails.

Status: a result of this project, from Proposition 9.28.16 and Theorem 9.28.19. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* The defect step is Proposition 9.28.16. The rest is Theorem 9.28.19 with $D = t_1$. In part 1 take $w = S - b_1$, so that $w^{[1]} = 1$, $M(w) = \{1\}$ and $\mu_w = \lambda_2$. In part 2 take the given $\kappa_1$. $\square$

### A defect step of neither kind

**Lemma 9.28.22 (a t-element over $N_1$).** Let $t_1 \in H$ be transcendental over $K_0$, and let $N_1 = h(k(x, t_1))$. Let $\lambda_2$ be a real number, and let $\zeta_1 < \zeta_2 < \dots$ be elements of $\Gamma$ with the limit $\lambda_2$. For a sequence $\kappa = (\kappa_i)$ in $(k^\times)^{\mathbb{N}}$ put $t_\kappa = \sum_i\kappa_ix^{\zeta_i} \in H$. We say that $t_2 = t_\kappa$ has the properties (E) if: it is transcendental over $N_1$; $\operatorname{dist}(t_2, N_1) = \lambda_2$; it is a t-element over $N_1$; $\nu(t_2) = \zeta_1$; and the partial sums $a_r = \sum_{i \le r}\kappa_ix^{\zeta_i}$ lie in $K_0$, with $\nu(t_2 - a_r) = \zeta_{r + 1}$.

1. Let $k$ be countable. Then there is a countable set $X$ of sequences such that $t_\kappa$ has the properties (E) for each $\kappa \notin X$. Since $(k^\times)^{\mathbb{N}}$ is not countable, such $\kappa$ exist.
2. Let $k$ be any algebraically closed field of characteristic $p$, let $k_0$ be the algebraic closure of $\mathbb{F}_p$ in $k$, and put $H_0 = k_0((x^\Gamma)) \subseteq H$. Assume that $t_1 \in H_0$. Then there is $\kappa \in (k_0^\times)^{\mathbb{N}}$ such that $t_\kappa \in H_0$ has the properties (E). This applies to the $t_1$ of Proposition 4.4.5, whose coefficients lie in $\mathbb{F}_p$.

Status: a result of this project. The proof of part 1 is the proof of Theorem 3.60.26, part 2, with $x^{\zeta_i}$ in the place of $x^{p\zeta_i}$. Part 2 reduces to part 1 over $k_0$. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The support of $t_\kappa$ is a strictly increasing sequence, so it is well ordered, and $t_\kappa \in H$. The field $N_1$ is algebraic over the countable field $k(x, t_1)$, so the set $Z$ of the elements of $\tilde\Omega$ that are algebraic over $N_1$ is countable. If $\kappa \ne \kappa'$ and $j$ is the first index with $\kappa_j \ne \kappa'_j$, then $\nu(t_\kappa - t_{\kappa'}) = \zeta_j < \lambda_2$. So for each $z \in Z$ at most one $\kappa$ has $\nu(t_\kappa - z) \ge \lambda_2$: two such would give $\nu(t_\kappa - t_{\kappa'}) \ge \lambda_2$. Let $X$ be the set of these $\kappa$. It is countable. Let $\kappa \notin X$ and $t_2 = t_\kappa$. Then $t_2 \notin Z$, so $t_2$ is transcendental over $N_1$. The partial sums $a_r$ lie in $K_0 \subseteq N_1$, and $\nu(t_2 - a_r) = \zeta_{r + 1}$ increases to $\lambda_2$, so $\operatorname{dist}(t_2, N_1) \ge \lambda_2$. Each $c \in N_1$ lies in $Z$, so $\nu(t_2 - c) < \lambda_2$, and the distance is $\lambda_2$. Also $\nu(t_2 - z) < \lambda_2$ for each $z \in Z$, and by Lemma 9.6.1, part 1, this is the transcendental type. So $t_2$ is a t-element over $N_1$.

(2) The field $H_0$ contains $k_0[x]$, so it contains $k_0(x)$. The set $Z_0$ of the elements of $\tilde\Omega$ that are algebraic over $k_0(x, t_1)$ is countable. The proof of part 1, with $Z_0$ in the place of $Z$ and with $\kappa \in (k_0^\times)^{\mathbb{N}}$, gives $\kappa$ such that $t_2 = t_\kappa \in H_0$ has $\nu(t_2 - z) < \lambda_2$ for each $z \in Z_0$. The partial sums $a_r$ lie in $k_0(x)$, and $\nu(t_2 - a_r) = \zeta_{r + 1}$. So $t_2$ is a t-element over $k_0(x, t_1)$ with the distance $\lambda_2$, and by Lemma 9.26.3, part 1, $(a_r)$ is a pseudo Cauchy sequence of transcendental type over $k_0(x, t_1)$.

We use one fact. Let $e_1, \dots, e_n \in k$ be linearly independent over $k_0$, and let $u_1, \dots, u_n \in H_0$. Then $\nu(\sum_je_ju_j) = \min_j\nu(u_j)$. Indeed, the coefficient of $x^\gamma$ in the sum is $\sum_je_ju_{j, \gamma}$ with $u_{j, \gamma} \in k_0$, and it is $0$ only if each $u_{j, \gamma}$ is $0$. So the support of the sum is the union of the supports.

Let $G \in k[x, t_1][X]$ be nonzero. Let $e_1, \dots, e_n$ be a basis over $k_0$ of the $k_0$-span of the elements of $k$ that occur as coefficients of $G$, as a polynomial in $x$, $t_1$ and $X$. Then $G = \sum_je_jG_j$ with $G_j \in k_0[x, t_1][X]$, and some $G_j$ is not $0$. Each $G_j(a_r)$ lies in $H_0$, so $\nu(G(a_r)) = \min_j\nu(G_j(a_r))$. For each nonzero $G_j$ the value $\nu(G_j(a_r))$ is constant for all large $r$, so the same holds for $\nu(G(a_r))$. After we clear the denominators, this says that $(a_r)$ is of transcendental type over $k(x, t_1)$. Lemma 9.26.3, part 2, gives $\operatorname{dist}(t_2, k(x, t_1)) = \lambda_2$, and $t_2$ is a t-element over $k(x, t_1)$. The field $N_1$ is algebraic over $k(x, t_1)$, so by Proposition 9.26.5, part 2, $t_2$ is a t-element over $N_1$ with $\operatorname{dist}(t_2, N_1) = \lambda_2$. In particular $t_2$ is transcendental over $N_1$. $\square$

So a t-element $t_2$ with given $\zeta_i$ exists for each algebraically closed $k$ when $t_1 \in H_0$. Question 3.60.45 asks the same for Theorem 3.60.26, part 2. The argument of part 2 may apply there, but we do not treat it here.

**Theorem 9.28.23 (a defect step over $N_2$ of neither kind).** Let $p$ be any prime, let $k$ be any algebraically closed field of characteristic $p$, let $m = 2$ with $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so that $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, and let $t_1 = \wp(x_1^{-2}s)$ be the element of Proposition 4.4.5, so that $\lambda_1 = -p$. Let $\lambda_2 = 1/2$, and let $\zeta_i \in \Gamma$ with $0 = \zeta_1 < \zeta_2 < \dots$ and the limit $1/2$. Take $t_2 = t_\kappa$ as in Lemma 9.28.22, part 2. Put $\kappa_0 = x_1^{1 - p}$ if $p$ is odd and $\kappa_0 = x_1x_2^{-2}$ if $p = 2$, and
$$g = t_1 + \kappa_0t_2^p.$$
Then:

1. $\wp(\theta) = g$ is a defect step over $N_2 = h(k(x, t_1, t_2))$.
2. There is no $c \in N_2$ with $g - \wp(c) \in N_1$, and no $c \in N_2$ with $g - \wp(c) = f_1(t_2)$ and $f_1$ as in Proposition 9.6.10, part 2. So the step is of neither kind of Definition 9.26.17.
3. $\mu^* = \nu(\kappa_0) + p/2 < 0$, and it is attained by $f_0 = t_1 + \kappa_0S^p$, with $M(f_0) = \{p\}$ and $\beta_p(f_0) = \nu(\kappa_0) \notin p\Gamma$. So (P1) fails, and the hypothesis (P) of Theorem 9.26.25 fails.
4. $N_2(\theta) = h(k(x, \theta, t_2))$, and $x, \theta, t_2$ are algebraically independent over $k$. So T5-HR holds for $N_2(\theta)$.

The data $(x, t_1, t_2)$ are data of Target T5 (Definition 9.1.1).

Status: a result of this project, with cited input Proposition 4.4.5 and Lemmas 4.2.15, 4.2.26 and 4.2.29 (through Lemma 9.28.14). A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* The sequence $(\zeta_i)$ exists because $\Gamma$ is dense in $\mathbb{R}$. Put $\beta = \nu(\kappa_0)$. For $p$ odd, $\beta = 1 - p$. For $p = 2$, $\beta = 1 - 2\sqrt2$. In both cases the coefficient of $1$ in $\beta$ is $1$, which is not divisible by $p$, so $\beta \notin p\Gamma$. Also $\beta > -p = \lambda_1$, because $1 - p > -p$ and $1 - 2\sqrt2 > -2$. And $\mu_0 = \beta + p\lambda_2$ is $1 - p/2 < 0$ for $p$ odd and $2 - 2\sqrt2 < 0$ for $p = 2$. So the data meet Proposition 9.28.16, part 1, with $\kappa = \kappa_0$, $b_1 = 0$ and $\gamma_1 = \nu(t_2) = 0$: here $\beta + p\gamma_1 = \beta > \lambda_1$.

(1) This is Proposition 9.28.16. Explicitly, for $c \in N_2$ we have $g - \wp(c) = (t_1 - \wp(c)) + \kappa_0t_2^p$. By Lemma 9.28.14 the first summand has a value in $p\Gamma$ below $-p$, and the second summand has the value $\beta > -p$. So the supremum of $[g]_{N_2}$ is $-p$, it is not attained, and Lemma 9.28.2 applies.

(2) and (3) are Theorem 9.28.19, part 1, with $D = t_1$, $\kappa = \kappa_0$ and $w = S$, so that $\mu_w = \lambda_2$ and $M(w) = \{1\}$. The condition on $f_1$ in Proposition 9.6.10, part 2, is $M(f_1) = \{1\}$ (Definition 9.26.17).

(4) This is Proposition 9.28.17 with $u = 1$ and $v = \kappa_0t_2^p$, since $\kappa_0 \in K_0$.

For Definition 9.1.1: $k$ is algebraically closed, $\nu$ on $H$ has rank one, and $\nu(x_1), \nu(x_2)$ are linearly independent over $\mathbb{Q}$. The element $t_1$ is transcendental over $K_0$ (Proposition 4.4.5), and $t_2$ is transcendental over $N_1$ (Lemma 9.28.22, part 2). Each subfield of $H$ that contains $K_0$ has the value group $\Gamma$ and the residue field $k$, so the extensions $k(x, t_1)/K_0$ and $k(x, t_1, t_2)/k(x, t_1)$ are immediate. $\square$

**Example 9.28.24 (the two cases of the proof in the data of Theorem 9.28.23).** Let $p = 3$, so $\kappa_0 = x_1^{-2}$, $\beta = -2$ and $\mu_0 = -2 + 3/2 = -1/2$. Change the representative $f_0 = t_1 + \kappa_0S^3$ by $\wp(h)$.

1. Let $h = x_1^{-1}S$. Then $\mu_h = -1 + 1/2 = -1/2 < 0$, Case B. The new representative is $f = t_1 + (x_1^{-2} + x_1^{-3})S^3 - x_1^{-1}S$. At the index $3$ the values $-2$ and $-3$ lie in different cosets of $3\Gamma$, so $\beta_3(f) = -3$ and $w_3(f) = -3 + 3/2 = -3/2 = p\mu_h$. At the index $1$ the weight is $-1/2$. So $\mu_f = -3/2 < \mu_0$ and $M(f) = \{3\}$.
2. Let $h = x_1^{-2}x_2S$. Then $\mu_h = -2 + \sqrt2 + 1/2 = \sqrt2 - 3/2 < 0$, Case B with $p\mu_h = 3\sqrt2 - 9/2 > \mu_0$. At the index $3$ the coefficient is $x_1^{-2} + x_1^{-6}x_2^3$, with the values $-2$ and $3\sqrt2 - 6$. The first is smaller, so $\beta_3(f) = -2$ and $w_3(f) = -1/2$. At the index $1$ the weight is $\sqrt2 - 3/2 > -1/2$. So $\mu_f = \mu_0$ and $M(f) = \{3\}$.

For $p = 2$ the simpler choice $\kappa_0 = x_1^{-1}$ gives $\mu_0 = -1 + 2 \cdot 1/2 = 0$. Theorem 9.28.19 needs $\mu_0 < 0$, and this is why Theorem 9.28.23 takes $\kappa_0 = x_1x_2^{-2}$ for $p = 2$. Theorem 9.28.51 treats the choice $x_1^{-1}$.

Status: elementary. We give the computation, and we do not claim that it is new.

This statement is not in Lean.

**Corollary 9.28.25 (the answer to Question 9.6.11).** In the data of Theorem 9.28.23:

1. The first half of Question 9.6.11 has a negative answer: the defect step $\wp(\theta) = g$ over $N_2$ has no $c \in N_2$ with $g - \wp(c) \in N_1$, and no $c$ with $g - \wp(c) = f_1(t_2)$ and $f_1$ as in Proposition 9.6.10, part 2.
2. Let $L = N_2(\theta)$. Then $L$ is as in Definition 9.1.5, $L = L_s$, and in the proof of Proposition 9.6.7 we have $n_0 = 1$ and $y = x$. The chain is $L_0 = N_2 \subseteq L_1 = L$, with $N_1(y) = N_1$. For each Artin-Schreier generator $\theta_0$ of $L/N_2$, with $\wp(\theta_0) = g_0$, the class $[g_0]_{N_2}$ contains no element of $N_1$ and no element $f_1(t_2)$ with $M(f_1) = \{1\}$. So the second half of Question 9.6.11 fails at $i = 0$ with the coordinate $t_2$.
3. The step is henselian rational: $L = h(k(x, \theta, t_2))$.

So the route to T5-HR through the dominant index with the fixed generators $t_1, t_2$ fails, and T5-HR does not.

Status: a result of this project, from Theorem 9.28.23. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) is Theorem 9.28.23, part 2, and (3) is its part 4.

(2) The step is immediate of degree $p$, so $L$ is as in Definition 9.1.5. An Artin-Schreier extension is Galois, so $L/N_2$ is separable, $L_s = L$, and the Galois closure $M_1$ of $L$ over $N_2$ is $L$, with the group $G_1 \cong \mathbb{Z}/p$. Its $p$-Sylow subgroup $P$ is $G_1$, so $n_0 = |G_1/P| = 1$ and $y = x$. A chain of subgroups of index $p$ from $P$ to $1$ has one step, so the chain is $N_2 \subseteq L$. Let $\theta_0$ be an Artin-Schreier generator of $L/N_2$, and let $\sigma$ generate the Galois group with $\sigma(\theta) = \theta + 1$. Then $\sigma(\theta_0) - \theta_0$ is a root of $\wp(X) = 0$, so it is some $i \in \mathbb{F}_p$, and $i \ne 0$, because $\theta_0 \notin N_2$. The element $\theta_0 - i\theta$ is fixed by $\sigma$, so it lies in $N_2$. Since $i^p = i$, $\wp(i\theta) = i\wp(\theta)$, and so $g_0 = ig + \wp(\theta_0 - i\theta) \in [ig]_{N_2}$. Now $ig = it_1 + i\kappa_0t_2^p$, and Theorem 9.28.19, part 1, applies with $D = it_1$, $\kappa = i\kappa_0$ and $w = S$, since $\nu(i\kappa_0) = \nu(\kappa_0)$. $\square$

The second half of Question 9.6.11 asks about "a coordinate of $L_i$ over $N_1(y)$". Part 2 settles it for the coordinate $t_2$ of the data. We do not treat other coordinates here.

### The widened question

The steps of Theorem 9.28.23 are henselian rational after an exchange of $t_1$ for $\theta$. This part asks for such exchanges in general.

**Definition 9.28.26 (generators and the widened question).** Let $\wp(\theta) = g$ be a defect step over $N_2$.

1. $\mathrm{Gen}(N_2)$ is the set of the $w \in N_2$ such that $N_2 = h(k(x, w, z))$ for some $z \in N_2$. Such a $z$ is a *partner* of $w$. For a field $L_i$ of the chain of Proposition 9.6.7, $\mathrm{Gen}_y(L_i)$ is the set of the $w \in L_i$ with $L_i = h(k(y, w, z))$ for some $z \in L_i$.
2. Let $t'_1, t'_2 \in N_2$ with $N_2 = h(k(x, t'_1, t'_2))$, and put $N'_1 = h(k(x, t'_1))$, $\lambda'_1 = \operatorname{dist}(t'_1, K_0)$ and $\lambda'_2 = \operatorname{dist}(t'_2, N'_1)$. The three *alternatives* for the step are:
   - (Alt1') for some such pair, $[g]_{N_2}$ contains an element of $N'_1$;
   - (Alt2') for some such pair with $\lambda'_2 < \infty$, $[g]_{N_2}$ contains $f_1(t'_2)$ with $f_1 \in N'_1[S]$ and $M(f_1) = \{1\}$, where the weights are taken at $t'_2$ with $\lambda'_2$;
   - (Alt3) for some such pair, $[g]_{N_2}$ contains $ut'_1 + v$ with $u, v \in h(k(x, t'_2))$ and $u \ne 0$.
3. The *widened question* asks whether one of (Alt1'), (Alt2') and (Alt3) holds for each defect step over $N_2$, and over each field $L_i$ of the chain of Proposition 9.6.7, with $k(y)$ in the place of $k(x)$.

This statement is not in Lean.

**Theorem 9.28.27 (the widened question is a question on generators).** Let $\wp(\theta) = g$ be a defect step over $N_2$. The following are equivalent:

- (a) $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$;
- (b) there are $\theta'$ with $\theta' - \theta \in N_2$ and $z \in N_2$ such that $N_2(\theta) = h(k(x, \theta', z))$;
- (c) (Alt3).

If (b) holds, then $x, \theta', z$ are algebraically independent over $k$, so (b) is T5-HR for $N_2(\theta)$ in a special form. Moreover:

1. (Alt2') implies (a).
2. In Setting H, (Alt1') with $\lambda'_1 < \infty$ implies (a).
3. In Setting H, (Alt1') with $\lambda'_1 = \infty$ does not occur.

So in Setting H the widened question for one step is the question whether $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$. The equivalence of (a), (b) and (c) and item 1 hold with the same proofs over $k(y)$ for each field $L_i$ of the chain of Proposition 9.6.7. For item 2 outside Setting H, or over $k(y)$, Proposition 4.5.12 gives Theorem 4.4.4 over each henselian monomial base and each coordinate.

Status: a result of this project, with cited input Theorem 4.4.4 for item 2 and Lemma 3.54.10 for item 3. A second reader of the project checked the proof and found no error. No outside expert has read it.

Lean: the implication (a) $\Rightarrow$ (b) is `Singularity.T5FrobeniusReduction.isHenselizationIn_sup_of_isHenselizationIn` (tamnd/singularity-lean#967): if $N$ is a henselization of $k(S, u, z)$, $\wp(\theta') = u$ and $\theta' - \theta \in N$, then $N(\theta)$ is a henselization of $k(S, \theta', z)$. The implication (b) $\Rightarrow$ (a), the equivalence with (c), and items 1 to 3 are not in Lean.

*Proof.* Each henselian field that contains a field $E$ contains $h(E)$ (Lemma 3.52.1, part 1).

(a) implies (b). Let $w = g - \wp(c) \in \mathrm{Gen}(N_2)$ with $c \in N_2$ and the partner $z$. Put $\theta' = \theta - c$, so $\wp(\theta') = w$, and $M' = h(k(x, \theta', z))$. Then $M'$ contains $w$ and $z$, so it contains $h(k(x, w, z)) = N_2$, and it contains $\theta'$, so it contains $N_2(\theta') = N_2(\theta)$. Conversely $N_2(\theta)$ is henselian, being finite over $N_2$, and contains $x, \theta', z$, so $M' \subseteq N_2(\theta)$. The field $N_2(\theta)$ has the transcendence degree $m + 2$ over $k$, and it is algebraic over $k(x, \theta', z)$. So $x, \theta', z$ are algebraically independent.

(b) implies (a). Put $w = \wp(\theta')$. Since $\theta' - \theta \in N_2$, $w \in [g]_{N_2}$. Put $M = h(k(x, w, z)) \subseteq N_2$. The field $M(\theta')$ is henselian and contains $k(x, \theta', z)$, so it contains $N_2(\theta)$ and $N_2$. Now $[M(\theta') : M] \le p$, because $\theta'$ is a root of $X^p - X - w \in M[X]$, and $[N_2(\theta) : N_2] = p$. From $M \subseteq N_2 \subseteq N_2(\theta) \subseteq M(\theta')$,
$$p \ge [M(\theta') : M] \ge [N_2(\theta) : M] = p\,[N_2 : M].$$
So $N_2 = M$, and $w \in \mathrm{Gen}(N_2)$ with the partner $z$.

(a) implies (c): take $(t'_1, t'_2) = (w, z)$, $u = 1$ and $v = 0$. (c) implies (a): let $w = ut'_1 + v \in [g]_{N_2}$. The field $h(k(x, w, t'_2)) \subseteq N_2$ contains $h(k(x, t'_2))$, so it contains $u$, $v$ and $t'_1 = (w - v)/u$. So it contains $h(k(x, t'_1, t'_2)) = N_2$, and $w \in \mathrm{Gen}(N_2)$ with the partner $t'_2$.

These proofs use only that $N_2$ is henselian, that $[N_2(\theta) : N_2] = p$, and the transcendence degree. So they hold over $k(y)$ for the fields $L_i$.

(1) Let $g - \wp(c) = f_1(t'_2)$ as in (Alt2'), and put $\theta' = \theta - c$. The proof of Proposition 9.6.10, part 2, uses only that the base is henselian and lies in $h(k(x, t'_1, \theta'))$, that $\operatorname{dist}(t'_2, N'_1)$ is a finite supremum, the condition $M(f_1) = \{1\}$, and Krasner's lemma. The element $t'_2$ is transcendental over $N'_1$ by the transcendence degree, so $f_1^{[1]}(t'_2) \ne 0$. So the proof applies with $N'_1, t'_1, t'_2$ in the place of $N_1, t_1, t_2$, and it gives $N_2(\theta) = h(k(x, t'_1, \theta'))$. This is (b) with $z = t'_1$.

(2) Let $b = g - \wp(c) \in N'_1$, and put $\theta' = \theta - c$. Then $\theta' \notin N'_1$, because $\theta \notin N_2$, so $[N'_1(\theta') : N'_1] = p$. The extension is immediate, because $K_0 \subseteq N'_1 \subseteq N'_1(\theta') \subseteq N_2(\theta)$ and all these fields have the value group $\Gamma$ and the residue field $k$. So it is a defect step over $N'_1$. By Lemma 9.6.5, part 1, $t'_1$ is transcendental over $K_0$, and by Lemma 3.54.10, $t'_1 \in H \setminus \hat K_0$, because $\lambda'_1 < \infty$. Theorem 4.4.4 over $N'_1 = h(K_0)(t'_1)^h$ (with $m \ge 2$ by Remark 4.6.7) gives $c' \in N'_1$ with $N'_1(\theta') = h(k(x, \theta' - c'))$. Put $\theta'' = \theta' - c'$. The field $h(k(x, \theta'', t'_2))$ is henselian and contains $N'_1(\theta'')$, so it contains $t'_1$, $t'_2$, $N_2$ and $\theta$. It lies in $N_2(\theta)$. So $N_2(\theta) = h(k(x, \theta'', t'_2))$, and this is (b) with $z = t'_2$, because $\theta'' - \theta = -c - c' \in N_2$.

(3) If $\lambda'_1 = \infty$, then $t'_1 \in \hat K_0$ by Lemma 3.54.10, parts 1 and 2, so $N'_1 \subseteq \hat K_0$, and $N'_1$ has (Odd) by Proposition 9.28.5. A field with (Odd) has no defect class (Definition 9.28.4). But under (Alt1') the step $\wp(\theta') = b$ is a defect step over $N'_1$, as in (2), so $[b]_{N'_1}$ is a defect class by Lemma 9.28.2. This is a contradiction. $\square$

Condition (b) is stronger than T5-HR for $N_2(\theta)$: one generator must be an Artin-Schreier generator of the step, and the other must lie in $N_2$. So the widened question is a real question, and not a new form of T5-HR.

**Corollary 9.28.28 (a first level criterion).** Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $g = D + E$ with $D \in N_1$ and $E \in h(k(x, t_2))$. If there is $c \in N_1$ with $N_1 = h(k(x, D - \wp(c)))$, then $g - \wp(c) \in \mathrm{Gen}(N_2)$ with the partner $t_2$, and $N_2(\theta) = h(k(x, \theta - c, t_2))$. The same holds with the roles of $t_1$ and $t_2$ exchanged: if there is $c \in h(k(x, t_2))$ with $h(k(x, t_2)) = h(k(x, E - \wp(c)))$, then $N_2(\theta) = h(k(x, \theta - c, t_1))$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Put $w = D - \wp(c)$, so $g - \wp(c) = w + E$. The field $h(k(x, w + E, t_2))$ contains $E$, so it contains $w$, $h(k(x, w)) = N_1$ and then $N_2$. So $g - \wp(c) \in \mathrm{Gen}(N_2)$, and Theorem 9.28.27, (a) implies (b), with $\theta' = \theta - c$ gives the second claim. The exchanged form has the same proof. $\square$

The case $D = t_1$, $c = 0$ contains Theorem 9.28.23, part 4, and Proposition 9.28.17 with $u = 1$.

**Proposition 9.28.29 (defect classes of $N_1$ meet the generators).** Work in Setting H, and let $\lambda_1 < \infty$. Let $[D]_{N_1}$ be a defect class. Then there is $c \in N_1$ with $N_1 = h(k(x, D - \wp(c)))$. The same holds for $h(k(x, t_2))$ in the place of $N_1$ when $t_2$ is transcendental over $K_0$ and $\operatorname{dist}(t_2, K_0) < \infty$.

Status: a result of this project, from Theorem 4.4.4 and Lemma 4.5.10. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $\wp(\zeta) = D$. By Lemma 9.28.2 this is a defect step over $N_1$. By Lemma 3.54.10, $t_1 \in H \setminus \hat K_0$. Theorem 4.4.4 with $K = K_0$, $t = t_1$ and $N = N_1$ gives $c \in N_1$ and $f_1 \in h(K_0)[T]$ with $D - \wp(c) = f_1(t_1)$ and $M(f_1) = \{1\}$. Lemma 4.5.10 with $B = h(K_0)$, $W = t_1$, $\delta = \lambda_1$ (the distance to $K_0$ and to $h(K_0)$ is the same by Lemma 4.5.1) and $P = f_1$ says that $f_1(t_1)$ is a coordinate of $N_1$ over $h(K_0)$. So $N_1 = h(K_0)(f_1(t_1))^h = h(k(x, D - \wp(c)))$. The second claim has the same proof with $t_2$ in the place of $t_1$. $\square$

For general data, Proposition 4.5.12 gives the form of Theorem 4.4.4 that the proof needs.

**Corollary 9.28.30 (separated steps).** Work in Setting H, and let $t_2$ be a t-element over $N_1$. Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = D + E$, $D \in N_1$ and $E \in h(k(x, t_2))$. Assume that $[D]_{N_1}$ is trivial or a defect class, or that $[E]_{h(k(x, t_2))}$ is trivial or a defect class. Then $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$, and $N_2(\theta)$ is henselian rational in the form (b) of Theorem 9.28.27.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Put $N'_1 = h(k(x, t_2))$. We have $\operatorname{dist}(t_2, K_0) \le \operatorname{dist}(t_2, N_1) = \lambda_2 < \infty$, because $K_0 \subseteq N_1$.

$[D]_{N_1}$ is a defect class. Then $\lambda_1 < \infty$: otherwise $N_1$ has (Odd) by Proposition 9.28.5 and no defect class. Proposition 9.28.29 and Corollary 9.28.28 give the claim.

$[D]_{N_1}$ is trivial, $D = \wp(c)$ with $c \in N_1$. Then $g - \wp(c) = E \in N'_1$. This is (Alt1') for the pair $(t'_1, t'_2) = (t_2, t_1)$, with $\lambda'_1 = \operatorname{dist}(t_2, K_0) < \infty$. Theorem 9.28.27, part 2, gives (a).

$[E]_{N'_1}$ is trivial, $E = \wp(c)$ with $c \in N'_1$. Then $g - \wp(c) = D \in N_1$. This is (Alt1') for the pair $(t_1, t_2)$, and Theorem 9.28.27, parts 2 and 3, give (a).

$[E]_{N'_1}$ is a defect class. Proposition 9.28.29 for $N'_1$ gives $c \in N'_1$ with $N'_1 = h(k(x, E - \wp(c)))$, and the exchanged form of Corollary 9.28.28 gives the claim. $\square$

So among the separated steps $D + E$ only those with $[D]_{N_1}$ and $[E]_{h(k(x, t_2))}$ both ramified are not covered.

### Along the chain

Let $L$ be as in Definition 9.1.5, let $L_s$ be as in Lemma 9.6.6, and let $N_2(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = L_s(y)$ be the chain of Proposition 9.6.7, with $L_{i + 1} = L_i(\theta_i)$ and $\wp(\theta_i) = g_i \in L_i$.

**Lemma 9.28.31 (generators along the chain).** Assume that $n \ge 1$ and that $[g_{n - 1}]_{L_{n - 1}}$ meets $\mathrm{Gen}_y(L_{n - 1})$. Then there are $\theta'$ with $\theta' - \theta_{n - 1} \in L_{n - 1}$ and $z \in L_{n - 1}$ with $L_s(y) = h(k(y, \theta', z))$. If $[g_i]_{L_i}$ meets $\mathrm{Gen}_y(L_i)$ for each $i < n$, then each $L_{i + 1}$ is $h(k(y, \theta'_i, z_i))$ with $\theta'_i - \theta_i \in L_i$ and $z_i \in L_i$.

Status: a result of this project, from Theorem 9.28.27. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* The field $L_{n - 1}$ is henselian, and $[L_n : L_{n - 1}] = p$. So the proof of Theorem 9.28.27, (a) implies (b), applies over $k(y)$ at the step $n - 1$, and at each step $i$ for the second claim. $\square$

**Proposition 9.28.32 (descent of the exchanged form).** Let $L$ be as in Definition 9.1.5 with $L = L_s$. Assume the hypothesis of Lemma 9.28.31, with $n \ge 1$, and write $L(y) = h(k(y, \theta', z))$ as there. Put $B'_1 = h(k(y, z))$ and $G = \mathrm{Gal}(L(y)/L)$. Assume:

- (G) $\sigma(B'_1) = B'_1$ for each $\sigma \in G$;
- (D) $\operatorname{dist}(z, h(k(y))) < \infty$;
- (t) $\theta'$ is a t-element over $B'_1$.

Then there are $u, V \in L$ with $L = h(k(x, u, V))$, so T5-HR holds for $L$. If moreover $w = \wp(\theta')$ is a t-element over $B'_1$ with $\mu = \operatorname{dist}(w, B'_1)$, then (t) holds if and only if $p\operatorname{dist}(\theta', B'_1) = \mu$.

Status: a result of this project, from Corollary 9.26.14 and Proposition 9.26.8. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Corollary 9.26.14 with $s_1 = z$ and $s_2 = \theta'$ asks for $L(y) = h(k(y, s_1, s_2))$, which is Lemma 9.28.31, for (G), for $\operatorname{dist}(s_1, h(k(y))) < \infty$, which is (D), and for $s_2$ to be a t-element over $h(k(y, s_1)) = B'_1$, which is (t). Its conclusion is the first claim. For the second, apply Proposition 9.26.8 with $B = B'_1$, $B_2 = L_{n - 1}$, $\theta_0 = \theta'$ and $w = \wp(\theta')$. The field $B'_1$ lies in $L_{n - 1}$, because $y, z \in L_{n - 1}$. The field $L_{n - 1}$ is henselian with the residue field $k$, $w \in L_{n - 1}$, and $\theta' \notin L_{n - 1}$. So part 0 gives $\operatorname{dist}(\theta', B'_1) \le 0$, and part 2 gives the equivalence. $\square$

By Corollary 9.50.11, the first claim holds without (D), and also with (G) weakened to the condition (G$^*$) that each $\sigma(z)$ is algebraic over $k(y, z)$. Condition (G$^*$) holds when $z \in L$, and it can hold when (G) fails (Example 9.50.12).

**Remark 9.28.33 (when the conditions hold).**

- If $z \in L$, in particular if $z = t_2$, then (G) holds: this is Exercise 7 of Section 9.26 with $b = 0$.
- If $z = t_2$ and $\lambda_2 < \infty$, then (D) holds: $h(k(y)) \subseteq N_1(y)$, so $\operatorname{dist}(t_2, h(k(y))) \le \operatorname{dist}(t_2, N_1(y)) = \lambda_2$ by Proposition 9.6.7, part 3.
- So for a chain in which the last partner is $t_2$, as for the steps of Corollary 9.28.30 with $[D]_{N_1}$ a defect class and for Theorem 9.28.23, only the type condition (t) over $h(k(y, t_2))$ remains. For the step of Theorem 9.28.23, (t) holds with $\theta' = \theta$ (Theorem 9.28.41), and it holds along the chains of Corollary 9.28.50.
- If every step keeps $t_1$ as the first generator, Corollary 9.26.13 applies, and its hypothesis is a t-element over $N_1(y)$.
- For mixed chains, (G) for the last partner is not known in general. If the class of every step is $G$-invariant, Lemma 9.26.15 brings each step down to $B_i = L_i \cap L$, and then one can try Theorem 9.28.27 over $k(x)$ for the steps $B_{i + 1}/B_i$ directly, with no tame descent.

This statement is not in Lean.

**Target statement 9.28.34 (what remains for T5-HR along this route).** Let $L$ be as in Definition 9.1.5, and let $L_0 \subseteq \dots \subseteq L_n = L_s(y)$ be the chain of Proposition 9.6.7. The statement is:

1. each step of the chain satisfies (a) of Theorem 9.28.27 over $k(y)$, with a choice of partners such that the last partner $z$ satisfies (G) and (D);
2. the last Artin-Schreier generator $\theta'$ can be chosen to be a t-element over $h(k(y, z))$;
3. the purely inseparable part $L/L_s$ is henselian rational over the result: if $L_s = h(k(x, u, V))$, then $L = h(k(x, u', V'))$ for some $u', V' \in L$.

Parts 1 and 2 give T5-HR for $L_s$ by Proposition 9.28.32 (for $n = 0$ there is nothing to prove). For $n_0 = 1$, part 2 and the conditions (G) and (D) of part 1 can be dropped (Proposition 9.49.16). By Corollary 9.50.11, part 1 can be weakened: (D) can be dropped, and (G) can be weakened to (G$^*$). Part 1 cannot be replaced by Question 9.6.11: the steps of Theorem 9.28.23 satisfy part 1 with the partner $t_2$, and they have no representative of either kind. Part 2 holds for the step of Theorem 9.28.23 (Theorem 9.28.41) and along the chains of Corollary 9.28.50. Part 3 is the separate problem of Section 3.60 (Questions 3.60.42 and 3.60.43). Proposition 9.28.52 reduces it, one step at a time, to Question 9.28.53.

Status: open. This is a target statement, not a theorem.

This statement is not in Lean.

### The value $\mu^*$

**Proposition 9.28.35 (the range of $\mu^*$).** Let $\wp(\theta) = g$ be a defect step over $N_2$. Then $\mu^* \in (-\infty, 0]$ or $\mu^* = \infty$, and $\mu^* = \infty$ if and only if the step is of the first kind.

Status: a result of this project, from Theorem 9.26.25, part 1. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* The set $R$ is not empty (Lemma 9.6.9). For a nonconstant $f \in R$ the top Hasse derivative is a nonzero constant, so $\mu_f$ is a real number. So $\mu^* > -\infty$. If $R$ contains a constant, then $\mu^* = \infty$. If $R$ contains no constant, then no $f \in R$ has $\mu_f > 0$: the proof of Theorem 9.26.25, part 1, turns such an $f$ into a constant element of $R$. So $\mu^* \le 0$. $\square$

**Remark 9.28.36 (what Theorem 9.28.19 says about $\mu^*$).** In the families of Theorem 9.28.19, $\mu^* = \mu_0 < 0$ is attained by $f_0$. So the hypotheses $\mu^* < 0$ and attainment of Theorem 9.26.25, part 2, hold there, and (P1) in part 1, or (P2) in part 2, fails. So (P) is false for these steps, and not only unproved. Neither (P1) nor (P2) holds in general.

The boundary $\mu_0 \ge 0$. If $\mu_0 > 0$, then $f_0$ has $\mu_{f_0} > 0$, and the step is of the first kind by Theorem 9.26.25, part 1. If $\mu_0 = 0$, the proof of Theorem 9.28.19, part 1, fails at one place. In Case A the term $-h^{[pj]}$ can have the weight exactly $0$ and a value in $\beta + p\Gamma$, and then it can cancel $\kappa(w^{[j]})^p$ at the index $pj$. Case B still gives $\mu_f \le p\mu_h < 0$. So for $\mu_0 = 0$ either the step is of the first kind, or $\mu^* = 0$ and it is attained by $f_0$. For $w = S$, Theorem 9.28.51 decides it: $\mu^* = 0$, attained by $f_0$.

The general attainment of $\mu^*$ when $\mu^* < 0$ is not decided here. Theorem 9.28.19 gives it only in its families. Corollary 9.32.22 shows that attainment fails in general: it gives a defect step over $N_2$ of neither kind with $\mu^* = 1 - \sqrt2 < 0$ not attained. That step is still decided by another pair (the partner $t_2$).

This statement is not in Lean.

**Question 9.28.37 (the boundary $\mu_0 = 0$).** Let $\mu_0 = 0$ in Theorem 9.28.19, part 1, for example $g = t_1 + \kappa t_2^p$ with $\nu(\kappa) = -p\lambda_2 \notin p\Gamma$. This needs $p\lambda_2 \in \Gamma$ and $\lambda_2 \notin \Gamma$, and $\lambda_2 < 1$, so that $\nu(\kappa) > -p = \lambda_1$ and the step is a defect step by Proposition 9.28.16 (with $\nu(t_2) = 0$). An instance is $\lambda_2 = 1/p$ and $\kappa = x_1^{-1}$ in the other data of Theorem 9.28.23. For $p = 2$ this is the data of Theorem 9.28.23 with $x_1^{-1}$ in the place of $\kappa_0$. Is there $c \in N_2$ with $\kappa t_2^p - \wp(c) \in N_1$?

A positive answer makes the step of the first kind. A negative answer gives $\mu^* = 0$, attained by $f_0 = t_1 + \kappa S^p$ with $M(f_0) = \{p\}$.

Status: answered by Theorem 9.28.51. There is no such $c$, and $\mu^* = 0$ is attained by $f_0$.

This statement is not in Lean.

### Independent pairs and the symmetry lemma

The steps of Theorem 9.28.23 are henselian rational over $h(k(x, t_2))$. To use the tame descent of Section 9.26 for them, we need the type of $t_1$ and of $\theta$ over $h(k(y, t_2))$. The next lemma gives the type of $t_1$ from one condition on $t_2$. In this part and the next ones, $h(E)$ is the henselization of a subfield $E \subseteq \tilde\Omega$ inside $\tilde\Omega$, and $h(E) = h(E')$ when $E \subseteq E' \subseteq h(E)$ (Lemma 3.52.1).

**Definition 9.28.38 (independent pairs).** Let $A \subseteq \tilde\Omega$ be a subfield, and let $s_1, s_2 \in \tilde\Omega$. The pair $(s_1, s_2)$ is *independent* over $A$ if:

- $s_1$ is a t-element over $A$;
- $s_2$ is a t-element over $h(A(s_1))$;
- (H) $\operatorname{dist}(s_2, A) = \operatorname{dist}(s_2, h(A(s_1)))$.

This statement is not in Lean.

**Lemma 9.28.39 (symmetry of independent pairs).** Let $(s_1, s_2)$ be independent over $A$, and put $\delta_1 = \operatorname{dist}(s_1, A)$ and $\delta_2 = \operatorname{dist}(s_2, h(A(s_1)))$.

1. $s_2$ is a t-element over $A$, and $\operatorname{dist}(s_2, A) = \delta_2$.
2. $s_1$ is a t-element over $h(A(s_2))$, and $\operatorname{dist}(s_1, h(A(s_2))) = \delta_1$.

So the pair $(s_2, s_1)$ is independent over $A$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it. We have not searched the literature on immediate function fields of transcendence degree two (Kuhlmann) for an earlier version, so we do not claim that the lemma is new.

This statement is not in Lean.

*Proof.* Put $N = h(A(s_1))$.

(1) By (H), $\operatorname{dist}(s_2, A) = \delta_2$, and $\delta_2 < \infty$ because $s_2$ is a t-element over $N$. Let $\alpha \in \tilde\Omega$ be algebraic over $A$. Then $\alpha$ is algebraic over $N$, and the algebraic point test for $s_2$ over $N$ gives $\nu(s_2 - \alpha) < \delta_2 = \operatorname{dist}(s_2, A)$. So $s_2$ passes the algebraic point test over $A$, and it is a t-element over $A$ (Definition 9.26.2). In particular $s_2$ is transcendental over $A$.

(2) Since $A \subseteq h(A(s_2))$, we have $\operatorname{dist}(s_1, h(A(s_2))) \ge \delta_1$, and $\delta_1 < \infty$. We show that $\nu(s_1 - \alpha) < \delta_1$ for each $\alpha \in \tilde\Omega$ that is algebraic over $h(A(s_2))$. Applied to $\alpha \in h(A(s_2))$, this gives $\operatorname{dist}(s_1, h(A(s_2))) \le \delta_1$. So the distance is $\delta_1$, and $s_1$ passes the algebraic point test over $h(A(s_2))$.

Step 1: a polynomial in two variables. The field $h(A(s_2))$ is algebraic over $A(s_2)$, so $\alpha$ is algebraic over $A(s_2)$. We clear the denominators of a nonzero polynomial over $A(s_2)$ with the root $\alpha$. This gives $\Phi = \sum_{j = 0}^dc_j(X)Y^j$ with $c_j \in A[X]$, $d \ge 1$, $c_d \ne 0$ and $\Phi(s_2, \alpha) = 0$. By part 1, $s_2$ is transcendental over $A$, so $c_d(s_2) \ne 0$, and $\Phi(s_2, Y)$ has the degree $d$ in $Y$.

Step 2: the Taylor coefficients at $s_1$. For $0 \le j \le d$ let $\Phi^{[0, j]}$ be the Hasse derivative of order $j$ in $Y$, and put $G_j(X) = \Phi^{[0, j]}(X, s_1) \in N[X]$. For each $b \in \tilde\Omega$,
$$\Phi(b, Y) = \sum_{j = 0}^dG_j(b)(Y - s_1)^j.$$
The Hasse derivative of order $d$ of $Y^j$ is $0$ for $j < d$ and $1$ for $j = d$, so $G_d = c_d \ne 0$.

Step 3: the choice of $a \in A$. Let $Z$ be the finite set of the roots in $\tilde\Omega$ of the nonzero polynomials $G_j$. Each $z \in Z$ is algebraic over $N$, so $\nu(s_2 - z) < \delta_2$. By (H) there is $a \in A$ with $\nu(s_2 - a) > \nu(s_2 - z)$ for each $z \in Z$. Then $\nu(a - z) = \nu(s_2 - z)$ for each $z \in Z$. Write each nonzero $G_j$ as $e_j\prod_z(X - z)$, with the roots repeated by multiplicity. Then $\nu(G_j(a)) = \nu(G_j(s_2))$, and both values are finite. If $G_j = 0$, both sides are $\infty$. In particular $G_d(a) \ne 0$, so $\Phi(a, Y)$ also has the degree $d$ in $Y$.

Step 4: the Gauss valuation. For a nonzero $F = \sum_jF_j(Y - s_1)^j \in \tilde\Omega[Y]$ and a real number $\gamma$ put $v_\gamma(F) = \min_j(\nu(F_j) + j\gamma)$. Then $v_\gamma(FG) = v_\gamma(F) + v_\gamma(G)$. Indeed, let $i_0$ and $j_0$ be the least indices where the minima for $F$ and $G$ are attained. The coefficient of $(Y - s_1)^{i_0 + j_0}$ in $FG$ is $\sum_{i + j = i_0 + j_0}F_iG_j$. The term $F_{i_0}G_{j_0}$ has the value $v_\gamma(F) + v_\gamma(G) - (i_0 + j_0)\gamma$, and each other term has $i < i_0$ or $j < j_0$, so it has a larger value. This gives $v_\gamma(FG) \le v_\gamma(F) + v_\gamma(G)$, and the other inequality holds for each coefficient. For a linear factor, $Y - \alpha_l = (Y - s_1) + (s_1 - \alpha_l)$ gives $v_\gamma(Y - \alpha_l) = \min(\gamma, \nu(\alpha_l - s_1))$. So for $F = c\prod_{l = 1}^d(Y - \alpha_l)$,
$$\min_j\big(\nu(F_j) + j\gamma\big) = \nu(c) + \sum_{l = 1}^d\min\big(\gamma, \nu(\alpha_l - s_1)\big)$$
for each real number $\gamma$. The right side, as a function of $\gamma$, has the right slope $\#\{l : \nu(\alpha_l - s_1) > \gamma\}$ at $\gamma$. So the function determines the multiset of the numbers $\nu(\alpha_l - s_1)$.

Step 5: comparison. By Step 3 the coefficients of $\Phi(s_2, Y)$ and of $\Phi(a, Y)$ in powers of $Y - s_1$ have the same values, and the leading coefficients $G_d(s_2)$ and $G_d(a)$ have the same value. By Step 4, the roots of $\Phi(s_2, Y)$ and the roots of $\Phi(a, Y)$ give the same multiset of the numbers $\nu(\alpha_l - s_1)$. The roots of $\Phi(a, Y)$ are algebraic over $A$, because $a \in A$. By the algebraic point test for $s_1$ over $A$, each of them has $\nu(\alpha_l - s_1) < \delta_1$. The element $\alpha$ is a root of $\Phi(s_2, Y)$, so $\nu(\alpha - s_1) < \delta_1$.

By part 1 and part 2, $s_2$ is a t-element over $A$, $s_1$ is a t-element over $h(A(s_2))$, and $\operatorname{dist}(s_1, A) = \delta_1 = \operatorname{dist}(s_1, h(A(s_2)))$. This is the independence of $(s_2, s_1)$. $\square$

**Example 9.28.40 (the condition (H) is needed).** Let $t_1$ and $t_2$ be as in Theorem 9.28.23, so that $\nu(t_2) = 0$, and put $t'_2 = t_1 + t_2$. By Lemma 9.26.7, part 2, $t'_2$ is a t-element over $N_1$ with $\operatorname{dist}(t'_2, N_1) = \lambda_2 = 1/2$. The element $t_1$ is a t-element over $h(K_0)$ (Example 9.26.4, part 1), and $N_1 = h(h(K_0)(t_1))$. But (H) fails for $(t_1, t'_2)$ over $h(K_0)$. For $a \in h(K_0)$ we have $\nu(t_1 - a) \le \lambda_1 = -p < 0 = \nu(t_2)$, so $\nu(t'_2 - a) = \nu(t_1 - a)$, and $\operatorname{dist}(t'_2, h(K_0)) = \operatorname{dist}(t_1, h(K_0)) = -p$ by Lemma 4.5.1. The conclusion of Lemma 9.28.39, part 2, fails too: $\nu(t_1 - t'_2) = \nu(t_2) = 0$, so $\operatorname{dist}(t_1, h(k(x, t'_2))) \ge 0 > -p = \operatorname{dist}(t_1, h(K_0))$.

Status: elementary. We give the computation, and we do not claim that it is new.

This statement is not in Lean.

### Condition (t) for the counterexample

**Theorem 9.28.41 (condition (t) holds for the counterexample).** Take the data of Theorem 9.28.23, let $n_0 \ge 1$ be prime to $p$, let $y = (y_1, y_2)$ with $y_i^{n_0} = x_i$, and put $K' = h(k(y))$ and $B' = h(k(y, t_2))$. The case $n_0 = 1$, with $y = x$ and $K' = h(K_0)$, is allowed.

1. The pair $(t_1, t_2)$ is independent over $K'$, and so is $(t_2, t_1)$. In particular $t_1$ is a t-element over $B'$ with $\operatorname{dist}(t_1, B') = \lambda_1 = -p$.
2. The element $\theta$ with $\wp(\theta) = g = t_1 + \kappa_0t_2^p$ is a t-element over $B'$ with $\operatorname{dist}(\theta, B') = -1$.
3. $N_2(\theta)(y) = h(k(y, t_2, \theta))$. The conditions (G), (D) and (t) of Proposition 9.28.32 hold with $z = t_2$ and $\theta' = \theta$, and $\mathrm{HR}^t(N_2(\theta))$ of Definition 9.26.28 holds with $t'_1 = t_2$ and $T = \theta$. So T5-HR holds for $N_2(\theta)$ through the tame descent (Theorem 9.26.11, Corollary 9.26.14 and Proposition 9.26.29).

For $n_0 = 1$ the field equality $N_2(\theta) = h(k(x, t_2, \theta))$ is already Theorem 9.28.23, part 4 (through Proposition 9.28.17, or Theorem 9.28.27). The new content is the type of $t_1$ and of $\theta$ over $h(k(y, t_2))$, for each $n_0$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) We check the three conditions of Definition 9.28.38 over $A = K'$. The element $t_1$ is a coordinate of $N_1$ over the henselian monomial base $h(K_0)$: it is transcendental over $K_0$, $N_1/h(K_0)$ is immediate, and $\operatorname{dist}(t_1, h(K_0)) = \lambda_1 = -p$ by Lemma 4.5.1. By Example 9.26.4, part 1, $t_1$ is a t-element over $h(K_0)$. The field $K'$ is algebraic over $h(K_0)$, so by Proposition 9.26.5, part 2, $t_1$ is a t-element over $K'$ with $\operatorname{dist}(t_1, K') = -p$. Next, $h(K'(t_1)) = h(k(y, t_1)) = N_1(y)$ (Proposition 9.6.7, part 2). By Lemma 9.28.22, part 2, $t_2$ is a t-element over $N_1$ with $\lambda_2 = 1/2 < \infty$, so by Proposition 9.26.5, part 4, it is a t-element over $N_1(y)$ with $\operatorname{dist}(t_2, N_1(y)) = \lambda_2$. For (H), the partial sums $a_r$ of $t_2$ lie in $K_0 \subseteq K'$, and $\nu(t_2 - a_r) = \zeta_{r + 1}$ increases to $\lambda_2$ (the properties (E) of Lemma 9.28.22). So $\operatorname{dist}(t_2, K') \ge \lambda_2$. The other inequality holds because $K' \subseteq N_1(y)$. Lemma 9.28.39 with $s_1 = t_1$ and $s_2 = t_2$ gives the rest, because $h(K'(t_2)) = B'$.

(2) The upper bound and the type. Let $\alpha \in \tilde\Omega$ be algebraic over $B'$, and assume that $\nu(\theta - \alpha) \ge -1$. Put $u = \theta - \alpha$, so that $\wp(u) = g - \wp(\alpha)$. If $\nu(u) < 0$, then $\nu(\wp(u)) = p\nu(u) \ge -p$ by (W3). If $\nu(u) \ge 0$, then $\nu(\wp(u)) \ge 0$. In both cases
$$\nu\big(t_1 - (\wp(\alpha) - \kappa_0t_2^p)\big) = \nu(g - \wp(\alpha)) \ge -p.$$
The element $\wp(\alpha) - \kappa_0t_2^p$ is algebraic over $B'$, because $\kappa_0 \in K_0 \subseteq B'$ and $t_2 \in B'$. This contradicts the algebraic point test of part 1. So $\nu(\theta - \alpha) < -1$ for each $\alpha$ algebraic over $B'$.

The lower bound. Let $\sigma = x_1^{-2}s$, so that $\wp(\sigma) = t_1$, and put $\rho = \theta - \sigma$. Then $\wp(\rho) = \kappa_0t_2^p$, and its value is $\beta + p\nu(t_2) = \beta < 0$, where $\beta = \nu(\kappa_0)$. So $\nu(\rho) < 0$, and $\nu(\rho) = \beta/p$ by (W3). We have $\beta/p > -1$: for $p$ odd, $\beta/p = (1 - p)/p$, and for $p = 2$, $\beta/2 = 1/2 - \sqrt2 > -1$. Since $\operatorname{dist}(\sigma, K_0) = -1$, there are $c_n \in K_0$ with $\nu(\sigma - c_n)$ increasing to $-1$, and $\nu(\sigma - c_n) < -1$ by Lemma 9.28.14. Then $\nu(\sigma - c_n) < \nu(\rho)$, so $\nu(\theta - c_n) = \nu(\sigma - c_n)$. So $\operatorname{dist}(\theta, B') \ge -1$. The upper bound for $\alpha \in B'$ gives $\operatorname{dist}(\theta, B') \le -1$. So $\operatorname{dist}(\theta, B') = -1$, and $\theta$ passes the algebraic point test over $B'$.

(3) The field $M = h(k(y, t_2, \theta))$ contains $g = \wp(\theta)$, $t_2$ and $\kappa_0$, so it contains $t_1 = g - \kappa_0t_2^p$. So it contains $k(y, t_1, t_2)$ and $N_2(y) = h(k(y, t_1, t_2))$ (Proposition 9.6.7, part 2), and then $N_2(y)(\theta) = N_2(\theta)(y)$. Conversely $N_2(\theta)(y)$ is finite over the henselian field $N_2$, so it is henselian, and it contains $y$, $t_2$ and $\theta$. So the two fields are equal. Condition (G) holds because $t_2 \in N_2 \subseteq N_2(\theta)$ (Exercise 7 of Section 9.26 with $b = 0$, as in Remark 9.28.33). Condition (D) holds because $\operatorname{dist}(t_2, K') = \lambda_2 < \infty$ by part 1. Condition (t) is part 2. So Corollary 9.26.14 with $s_1 = t_2$ and $s_2 = \theta$ applies, and gives T5-HR for $N_2(\theta)$. For $\mathrm{HR}^t$, put $B = h(k(x, t_2))$, inside $N_2(\theta)$. The field $B(y)$ is henselian and contains $k(y, t_2)$, and $B' = h(k(y, t_2))$ contains $k(x, t_2)$ and $y$. So $B(y) = B'$. The field $N_2(\theta)(y)$ is immediate over $B'$, it is $h(B'(\theta))$ by the first claim, and $\theta$ is a t-element over $B'$ by part 2. So $\theta$ is a t-coordinate of $N_2(\theta)(y)$ over $B(y)$, as Definition 9.26.28 asks, and Proposition 9.26.29 gives $V \in N_2(\theta)$ with $N_2(\theta) = h(k(x, t_2, V))$. $\square$

Proposition 9.28.32 needs the type of $\theta$ over $h(k(y, t_2))$, and the choice of $t_2$ in Lemma 9.28.22 is generic with respect to $N_1$ only. The theorem shows that no second generic condition is needed: the partial sums of $t_2$ lie in $K_0$, this gives (H), and Lemma 9.28.39 carries the type of $t_1$ from $K'$ to $h(k(y, t_2))$.

### The widened question for steps with a first level defect part

In this part the pair $(t_1, t_2)$ is independent over $h(K_0)$. For the data of Theorem 9.28.23 this is Theorem 9.28.41, part 1, with $n_0 = 1$. Put $B_2 = h(k(x, t_2))$. By Lemma 9.28.39, $t_1$ is a t-element over $B_2$ with $\operatorname{dist}(t_1, B_2) = \lambda_1$. The field $N_2 = h(B_2(t_1))$ is immediate over $B_2$, because $N_2/K_0$ is immediate. So $t_1$ is a t-coordinate of $N_2$ over $B_2$, and Lemma 9.26.10 gives the statements of Section 4.5 over the base $B_2$ with the coordinate $t_1$.

The exchanged weights. For $F \in B_2[X]$ and $i \ge 1$ put $w'_i(F) = \nu(F^{[i]}(t_1)) + i\lambda_1$. Let $\mu'_F = \min_{i \ge 1}w'_i(F)$, and let $M'(F)$ be the set of the indices where the minimum is attained. For $F \in h(K_0)[X]$ these are the weights of Section 4.5 at the coordinate $t_1$ over the base $h(K_0)$, because $\operatorname{dist}(t_1, h(K_0)) = \lambda_1$ too.

Normalizations. Let $\lambda_1 < \infty$, let $A \in N_1$, and let $[A]_{N_1}$ be a defect class with the supremum $s_A$. Let $\wp(\zeta) = A$. By Lemma 9.28.2, $N_1(\zeta)/N_1$ is a defect step. Proposition 4.5.12 with the base $h(K_0)$, the coordinate $t_1$ and $L = N_1$ gives $c_0 \in N_1$ and $f_1 \in h(K_0)[X]$ with $A - \wp(c_0) = f_1(t_1)$ and $J_{t_1}(f_1) = 1$, such that $\zeta - c_0$ is a coordinate of $N_1(\zeta)$ over $h(K_0)$. Since $J$ is the largest element of the dominant set, $M(f_1) = \{1\}$. We call such a pair $(c_0, f_1)$ a *normalization* of $[A]_{N_1}$, and we put $\mu_A = w_1(f_1) = \nu(f_1^{[1]}(t_1)) + \lambda_1$, the weight at $t_1$ over $h(K_0)$. The number $\mu_A$ may depend on the normalization. Each statement below is for one fixed normalization.

**Lemma 9.28.42 (the normalized defect part).** Let $\lambda_1 < \infty$, let $[A]_{N_1}$ be a defect class with the supremum $s_A$, let $(c_0, f_1)$ be a normalization, and let $\zeta' = \zeta - c_0$, so that $\wp(\zeta') = f_1(t_1)$.

1. $\zeta'$ is a t-element over $h(K_0)$, and $\operatorname{dist}(\zeta', h(K_0)) = \mu_A/p$.
2. $\mu_A \le 0$.
3. $\mu_A \le s_A$.
4. In the data of Lemma 9.28.14, $(0, X)$ is a normalization of $[t_1]_{N_1}$, and $\mu_{t_1} = s_{t_1} = \lambda_1 = -p$.

Parts 1 and 2 hold with the same proof over each henselian monomial base $A_0$ in the place of $h(K_0)$, with a t-element $s_1$ over $A_0$ in the place of $t_1$ and $h(A_0(s_1))$ in the place of $N_1$, when $h(A_0(s_1))/A_0$ is immediate.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The element $\zeta'$ is a coordinate of $N_1(\zeta)$ over the henselian monomial base $h(K_0)$, so it is a t-element over $h(K_0)$ by Example 9.26.4, part 1. The element $t_1$ is a t-element over $h(K_0)$ for the same reason, and $f_1$ is not constant, because $M(f_1) = \{1\}$. By Proposition 9.26.6, $f_1(t_1)$ is a t-element over $h(K_0)$ with $\operatorname{dist}(f_1(t_1), h(K_0)) = \mu_{f_1} = w_1(f_1) = \mu_A$. Apply Proposition 9.26.8 with $B = h(K_0)$, $\theta_0 = \zeta'$ and $w = f_1(t_1)$. Its part 0, with $N_1$ as the henselian field that contains $w$, applies because $\zeta' \notin N_1$. It gives $\delta = \operatorname{dist}(\zeta', h(K_0)) \le 0$. Then its part 2, (a) implies (b), gives $p\delta = \mu_A$.

(2) $\mu_A = p\delta \le 0$.

(3) The class $[f_1(t_1)]_{N_1} = [A]_{N_1}$ is a defect class, so its elements have negative values (Lemma 9.28.1, part 3). For $c \in N_1$, (W3) gives $\nu(f_1(t_1) - \wp(c)) = \nu(\wp(\zeta' - c)) = p\nu(\zeta' - c)$. So $s_A = p\operatorname{dist}(\zeta', N_1) \ge p\operatorname{dist}(\zeta', h(K_0)) = \mu_A$.

(4) The polynomial $X$ has $M(X) = \{1\}$ and $w_1(X) = \lambda_1 = -p$. Let $\sigma = x_1^{-2}s$, so that $\wp(\sigma) = t_1$. The element $\sigma$ is transcendental over $h(K_0)$, because $t_1$ is. The field $h(h(K_0)(\sigma))$ contains $t_1$ and $\sigma$, so it is $N_1(\sigma)$. The extension $N_1(\sigma)/h(K_0)$ is immediate (Setting H), and $\operatorname{dist}(\sigma, h(K_0)) = \operatorname{dist}(\sigma, K_0) = -1$ by Lemma 4.5.1. So $\sigma - 0$ is a coordinate of $N_1(\sigma)$ over $h(K_0)$, and $(0, X)$ is a normalization. By Lemma 9.28.14, $s_{t_1} = -p$. $\square$

**Question 9.28.43 (the number $\mu_A$).** Does $\mu_A$ depend on the normalization? Is $\mu_A = s_A$ for each defect class $[A]_{N_1}$ and each normalization?

By Lemma 9.28.42, part 4, the answer to the second question is yes for $A = t_1$. A positive answer in general would make the cases (Res-r) and (Res-d) of Proposition 9.28.47 statements about the suprema of the two classes, with no choice. Remark 9.49.10 gives a positive answer for the classes $[A]_{N_1}$ that the gap lemma produces (Theorem 9.40.3, part 2, under (Ind)): $\mu_A = s_A = s_g$ for every normalization. The same holds over the framed fields of the chain. It is also positive for the classes $[a_0(b)]_{N_1}$ of a no gap configuration in $\mathcal{F}_2$ (Proposition 9.68.14, part 2), if such a configuration exists.

Status: open.

This statement is not in Lean.

**Proposition 9.28.44 (the second kind for the exchanged pair gives (Alt3)).** Let $(t_1, t_2)$ be independent over $h(K_0)$, and let $\wp(\theta) = g$ be a defect step over $N_2$. Assume that $[g]_{N_2}$ contains $F(t_1)$ with $F \in B_2[X]$ nonconstant and $M'(F) = \{1\}$.

1. $F(t_1)$ is a t-coordinate of $N_2$ over $B_2$ with $\operatorname{dist}(F(t_1), B_2) = \mu'_F$. So $N_2 = h(k(x, t_2, F(t_1)))$.
2. Let $c \in N_2$ with $g - \wp(c) = F(t_1)$, and put $\theta' = \theta - c$. Then $N_2(\theta) = h(k(x, t_2, \theta'))$, the elements $x, t_2, \theta'$ are algebraically independent over $k$, and (Alt3) holds for the pair $(F(t_1), t_2)$.
3. $\theta'$ is a t-element over $B_2$ if and only if $p\operatorname{dist}(\theta', B_2) = \mu'_F$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The condition $M'(F) = \{1\}$ says that $w'_1(F) < w'_i(F)$ for each $i \ge 2$ with $F^{[i]} \ne 0$. This is the hypothesis of Lemma 4.5.10 over the base $B_2$ with the coordinate $t_1$ and $\delta = \lambda_1$. Lemma 9.26.10, part 2, gives the claim, with $h(B_2(F(t_1))) = h(k(x, t_2, F(t_1)))$.

(2) By part 1, $F(t_1) \in \mathrm{Gen}(N_2)$ with the partner $t_2$. Theorem 9.28.27, (a) implies (b), gives the field and the independence, and (a) implies (c) gives (Alt3), with $u = 1$ and $v = 0$.

(3) By Proposition 9.26.6 over $B_2$, $F(t_1)$ is a t-element over $B_2$ with the distance $\mu'_F$. Apply Proposition 9.26.8 with $B = B_2$, $\theta_0 = \theta'$ and $w = F(t_1)$. Its part 0, with $N_2$ as the henselian field that contains $w$, applies because $\theta' \notin N_2$, and gives $\operatorname{dist}(\theta', B_2) \le 0$. Its part 2 gives the equivalence. $\square$

**Proposition 9.28.45 (a dominant first level defect part gives (Alt3)).** Let $(t_1, t_2)$ be independent over $h(K_0)$. Let $\wp(\theta) = g$ be a defect step over $N_2$ with $g = A + Y$, where $A \in N_1$, $[A]_{N_1}$ is a defect class, and $Y \in N_2$. Assume that for some normalization of $[A]_{N_1}$, with the number $\mu_A$, the following holds:

- (R') some $e \in [Y]_{N_2}$ has $\operatorname{dist}(e, B_2) > \mu_A$.

Then $[g]_{N_2}$ contains $F(t_1)$ with $F \in B_2[X]$, $M'(F) = \{1\}$ and $\mu'_F = \mu_A$. So Proposition 9.28.44 applies, (Alt3) holds with the partner $t_2$, and $N_2(\theta) = h(k(x, t_2, \theta'))$ for some $\theta'$ with $\theta' - \theta \in N_2$.

The condition (R') holds in each of these cases:

- (a) $[Y]_{N_2}$ meets $B_2$, for example $Y \in B_2$;
- (b) some $e \in [Y]_{N_2}$ has $\nu(e) > \mu_A$;
- (c) $Y = Bt_2^p + E$ with $B \in N_1$, $E \in B_2$ and $p\nu(t_2) + \operatorname{dist}(B, h(K_0)) > \mu_A$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Let $(c_0, f_1)$ be the normalization. Let $e = Y - \wp(c')$ with $c' \in N_2$ and $\operatorname{dist}(e, B_2) > \mu_A$. Fix a real number $\Lambda > 0$. By Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B_2$), there is $F_e \in B_2[X]$ with $\nu(e - F_e(t_1)) > \Lambda$. For $b \in B_2$, $\nu(F_e(t_1) - b) \ge \min(\nu(e - b), \nu(e - F_e(t_1)))$, so
$$\operatorname{dist}(F_e(t_1), B_2) \ge \min\big(\operatorname{dist}(e, B_2), \Lambda\big) > \mu_A,$$
because $\mu_A \le 0 < \Lambda$ (Lemma 9.28.42, part 2). If $F_e$ is not constant, Proposition 9.26.6 over $B_2$ gives $\mu'_{F_e} = \operatorname{dist}(F_e(t_1), B_2) > \mu_A$, so $w'_i(F_e) > \mu_A$ for each $i \ge 1$. If $F_e$ is constant, each $w'_i(F_e)$ is $\infty$.

Put $F = f_1 + F_e \in B_2[X]$. Since $M(f_1) = \{1\}$, $w'_1(f_1) = \mu_A$ and $w'_i(f_1) > \mu_A$ for $i \ge 2$. At the index $1$ the two summands have different values, so $w'_1(F) = \mu_A$. At an index $i \ge 2$, $w'_i(F) \ge \min(w'_i(f_1), w'_i(F_e)) > \mu_A$. So $F$ is not constant, $M'(F) = \{1\}$ and $\mu'_F = \mu_A$. Finally
$$g - \wp(c_0) - \wp(c') = f_1(t_1) + e = F(t_1) + \big(e - F_e(t_1)\big).$$
The last term has a positive value, so it lies in $\wp(N_2)$ by Lemma 4.2.19. So $F(t_1) \in [g]_{N_2}$.

(a) If $e \in B_2$, then $\operatorname{dist}(e, B_2) = \infty$. (b) $\operatorname{dist}(e, B_2) \ge \nu(e - 0) = \nu(e)$.

(c) Take a real number $\Lambda'$ with $\Lambda' > -p\nu(t_2)$ and $\Lambda' > \mu_A - p\nu(t_2)$. Lemma 4.5.8 over the base $h(K_0)$ with the coordinate $t_1$ gives $b \in h(K_0)[X]$ with $\nu(B - b(t_1)) > \Lambda'$. Then $(B - b(t_1))t_2^p$ has a positive value, so it lies in $\wp(N_2)$ (Lemma 4.2.19), and $e = b(t_1)t_2^p + E \in [Y]_{N_2}$. If $b$ is constant, then $e \in B_2$, and (a) applies. Otherwise $\operatorname{dist}(b(t_1), B_2) = \mu'_b = \mu_b = \operatorname{dist}(b(t_1), h(K_0))$ by Proposition 9.26.6 over $B_2$ and over $h(K_0)$, since the weights of $b$ over the two bases are the same. As for $F_e$ above, $\operatorname{dist}(b(t_1), h(K_0)) \ge \min(\operatorname{dist}(B, h(K_0)), \nu(B - b(t_1))) > \mu_A - p\nu(t_2)$. Multiplication by $t_2^p \in B_2^\times$ and the addition of $E \in B_2$ map $B_2$ onto $B_2$. So $\operatorname{dist}(e, B_2) = p\nu(t_2) + \operatorname{dist}(b(t_1), B_2) > \mu_A$. $\square$

Case (a) with $Y \in B_2$ gives again the separated steps of Corollary 9.28.30 with $[D]_{N_1}$ a defect class, now with the representative $F(t_1)$ of the exchanged second kind, whose type over $B_2$ Proposition 9.28.44, part 3, decides. Case (c) contains steps that are not linear in $t_1$ over $B_2$.

**Example 9.28.46 (a step of neither kind that is not linear in $t_1$).** Take the data of Theorem 9.28.23, with $\beta = \nu(\kappa_0)$. Let $\eta$ be an integer with $\eta \ge 3p$ if $p$ is odd and $\eta \ge 6$ if $p = 2$. Put
$$B = \kappa_0(1 + x_1^\eta t_1^2), \qquad g = t_1 + Bt_2^p.$$

1. $B \in N_1$ and $B \notin B_2$.
2. $\wp(\theta) = g$ is a defect step over $N_2$.
3. $[g]_{N_2}$ contains no element of $N_1$ and no element $f_1(t_2)$ with $M(f_1) = \{1\}$. So the step is of neither kind of Definition 9.26.17.
4. $g = F(t_1)$ with $F = X + \kappa_0t_2^p + \kappa_0x_1^\eta t_2^pX^2 \in B_2[X]$, $M'(F) = \{1\}$ and $\mu'_F = -p$. So Proposition 9.28.44 applies with $\theta' = \theta$, and $N_2(\theta) = h(k(x, t_2, \theta))$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* The element $s$ has the value $2 - \sqrt2$, the value of its first term (Section 4.4). So $\nu(\sigma) = -\sqrt2$ for $\sigma = x_1^{-2}s$, and $\nu(t_1) = p\nu(\sigma) = -p\sqrt2$ by (W3).

(1) Clearly $B \in N_1$. If $B \in B_2$, then $t_1^2 = (B/\kappa_0 - 1)x_1^{-\eta} \in B_2$, and $t_1$ is algebraic over $B_2$. But $t_1$ is a t-element over $B_2$ by Theorem 9.28.41, part 1, so it is transcendental over $B_2$.

(2) The value of $\kappa_0x_1^\eta t_1^2$ is $\beta + \eta - 2p\sqrt2 > \beta$, because $3 > 2\sqrt2$ for $p$ odd and $6 > 4\sqrt2$ for $p = 2$. So $\nu(B) = \beta$, and since $\nu(t_2) = 0$, the polynomial $P = BS^p \in N_1[S]$ has $\nu(P(t_2)) = \beta > -p = \lambda_1$ (proof of Theorem 9.28.23). Proposition 9.28.16 gives the defect step.

(3) This is Theorem 9.28.19, part 1, with $D = t_1$, $\kappa = B$ and $w = S$. Here $\nu(B) = \beta \notin p\Gamma$, $\mu_w = \lambda_2$, and $\mu_0 = \beta + p\lambda_2 < 0$ as in the proof of Theorem 9.28.23.

(4) Clearly $g = F(t_1)$. The Hasse derivatives are $F^{[1]} = 1 + 2\kappa_0x_1^\eta t_2^pX$, $F^{[2]} = \kappa_0x_1^\eta t_2^p$, and $F^{[i]} = 0$ for $i \ge 3$. Let $p$ be odd. The value of $2\kappa_0x_1^\eta t_2^pt_1$ is $1 - p + \eta - p\sqrt2 \ge 1 + p(2 - \sqrt2) > 0$, so $\nu(F^{[1]}(t_1)) = 0$ and $w'_1(F) = \lambda_1 = -p$. Also $w'_2(F) = 1 - p + \eta - 2p \ge 1 > -p$. Let $p = 2$. Then $F^{[1]} = 1$, so $w'_1(F) = -2$, and $w'_2(F) = 1 - 2\sqrt2 + \eta - 4 \ge 3 - 2\sqrt2 > -2$. In both cases $M'(F) = \{1\}$ and $\mu'_F = -p$. Proposition 9.28.44 applies with $c = 0$. $\square$

The example also satisfies (R') of Proposition 9.28.45 in the form (c), with $A = t_1$, the normalization $(0, X)$, $\mu_A = -p$ and $E = 0$. In the first test of the widened question on steps $A + Bt_2^p$ with $B \notin B_2$, the step has no representative of either kind for the pair $(t_1, t_2)$, and it has one of the second kind for the exchanged pair $(t_2, t_1)$.

**Proposition 9.28.47 (what is left at one step).** Let $(t_1, t_2)$ be independent over $h(K_0)$, and let $\wp(\theta) = g = A + Y$ be a defect step over $N_2$ as in Proposition 9.28.45, with a fixed normalization of $[A]_{N_1}$ and its number $\mu_A$. Assume that (R') fails for this normalization: $\operatorname{dist}(e, B_2) \le \mu_A$ for each $e \in [Y]_{N_2}$. Then $[Y]_{N_2}$ does not meet $B_2$, each $e \in [Y]_{N_2}$ has $\nu(e) \le \mu_A$, and exactly one of the following holds:

- (Res-r) $[Y]_{N_2}$ is a ramified class whose largest value $\gamma$ is $\mu_A = s_A$. Here $\gamma \notin p\Gamma$.
- (Res-d) $[Y]_{N_2}$ is a defect class with the supremum $s_Y = \mu_A$.
- (Y-dom) $[Y]_{N_2}$ is a defect class with the supremum $s_Y < \mu_A$.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* An element of $B_2$ has the distance $\infty$ to $B_2$, and $\nu(e) \le \operatorname{dist}(e, B_2)$. So the first two claims hold. In particular $0 \notin [Y]_{N_2}$, so the class is not trivial (Lemma 9.28.1, part 3, over $N_2$). Let it be ramified, with the largest value $\gamma$, attained at $e$. Then $\gamma < 0$, $\gamma \notin p\Gamma$, and $\gamma \le \mu_A$. Assume that $\gamma < s_A$. By Lemma 9.28.3, part 3, $[A]_{N_2}$ is a defect class with the supremum $s_A$, so it contains $a$ with $\nu(a) > \gamma$. Then $a + e \in [g]_{N_2}$ has the value $\gamma$, which is negative and not in $p\Gamma$. By Lemma 9.28.1, part 3, $[g]_{N_2}$ is then ramified. But it is a defect class by Lemma 9.28.2. So $\gamma \ge s_A$, and $s_A \le \gamma \le \mu_A \le s_A$ by Lemma 9.28.42, part 3. This is (Res-r). If $[Y]_{N_2}$ is a defect class, then $s_Y = \sup_e\nu(e) \le \mu_A$, which is (Res-d) or (Y-dom). The three cases exclude each other. $\square$

**Remark 9.28.48 (the open cases for steps with a first level defect part).** Let $(t_1, t_2)$ be independent over $h(K_0)$.

- For $A = t_1$ with the normalization $(0, X)$ in the data of Lemma 9.28.14, the case (Res-r) is empty, because it needs $\gamma = \mu_A \notin p\Gamma$, and $\mu_A = -p \in p\Gamma$. So only (Res-d) and (Y-dom) remain there.
- Linear steps do not need Proposition 9.28.47. If $[g]_{N_2}$ contains $ut_1 + v$ with $u, v \in B_2$ and $u \ne 0$, then (Alt3) holds by Proposition 9.28.17, in each of the three cases. For example, let $g = t_1 + c(t_1t_2)^p$ with $c = d^p$ and $d \in K_0$. Then $c(t_1t_2)^p = (dt_1t_2)^p \equiv dt_1t_2$ modulo $\wp(N_2)$, so $g \equiv t_1(1 + dt_2)$. The condition $c = d^p$ cannot be replaced by $\nu(c) \in p\Gamma$: the element $1 + x_1$ has the value $0$, and it is not a $p$-th power in $H$.
- Regrouping. Let $Y = A' + E$ with $A' \in N_1$ and $E \in B_2$, and write $g = (A + A') + E$. If $[A + A']_{N_1}$ is a defect class, Proposition 9.28.45, case (a), applies with $A + A'$ in the place of $A$. If one of the classes $[A + A']_{N_1}$ and $[E]_{B_2}$ is trivial, then $g$ is congruent to an element of $B_2$ or of $N_1$, and the class of this element over $B_2$ or over $N_1$ is a defect class: it is not trivial, since $\theta \notin N_2$, and it is not ramified, since an element of value outside $p\Gamma$ would make $[g]_{N_2}$ ramified. Then Proposition 9.28.45, case (a), applies, for the exchanged pair $(t_2, t_1)$ in the case of $B_2$, which is independent by Lemma 9.28.39. If $[A + A']_{N_1}$ is ramified and $[E]_{B_2}$ is a defect class, Proposition 9.28.45, case (a), for the pair $(t_2, t_1)$ applies with $A + A' \in N_1$ in the place of $Y$. The case where $[A + A']_{N_1}$ and $[E]_{B_2}$ are both ramified is not covered. Corollary 9.28.28 covers the part of it where $[A + A']_{N_1}$ contains a generator of $N_1$, for example the classes $[\kappa + t_1]_{N_1}$ of Corollary 9.28.15 (because $\kappa + t_1$ is a generator), but not all of it.
- So for the steps $A + Y$ with a first level defect part, the widened question is open only in these cases: (Res-r), (Res-d) and (Y-dom) when $[Y]_{N_2}$ does not meet $N_1 + B_2$; and the separated steps with two ramified classes that Corollary 9.28.28 does not cover. Theorem 9.28.23 and Example 9.28.46 avoid all of them.
- Proposition 9.28.44 asks only for $M'(F) = \{1\}$, and this is weaker than (R'). An example for an open case must also defeat Proposition 9.28.44 for each representative $F(t_1)$, and the same statements for the pair $(t_2, t_1)$.

This statement is not in Lean.

### Independent pairs along the chain

Let $K' = h(k(y))$ be the henselian monomial base of Proposition 9.6.7, and let $N_2(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = L_s(y)$ be the chain of defect steps there. The value group is $\Gamma'$. The next theorem keeps an independent pair along one step, with the second member fixed.

**Theorem 9.28.49 (an independent pair passes through one step).** Let $L_i = h(k(y, s_1, s_2))$ with $(s_1, s_2)$ independent over $K'$ and $L_i/K'$ immediate. Put $B_1 = h(K'(s_1))$, $B_2 = h(K'(s_2))$ and $\delta_1 = \operatorname{dist}(s_1, K')$. Let $L_{i + 1} = L_i(\theta)$ with $\wp(\theta) = g$ be a defect step over $L_i$, with $g = w + Y$, where $w \in B_1$, $\wp(\zeta) = w$ is a defect step over $B_1$, and $Y \in L_i$. Let $(c, f_1)$ be given by Proposition 4.5.12 with the base $K'$, the coordinate $s_1$ and $L = B_1$: $w - \wp(c) = f_1(s_1)$ with $c \in B_1$, $f_1 \in K'[X]$ and $M_{s_1}(f_1) = \{1\}$, and $\zeta - c$ is a coordinate of $B_1(\zeta)$ over $K'$. Put $\mu' = \nu(f_1^{[1]}(s_1)) + \delta_1$. Assume:

- (R*) some $e \in [Y]_{L_i}$ has $\nu(e) > \mu'$.

Then there is $\theta'$ with $\theta' - \theta \in L_i$ such that:

1. $L_{i + 1} = h(k(y, \theta', s_2))$;
2. $\theta'$ is a t-element over $B_2$, and $\operatorname{dist}(\theta', B_2) = \operatorname{dist}(\theta', K') = \mu'/p$;
3. $(\theta', s_2)$ is independent over $K'$, and $L_{i + 1}/K'$ is immediate.

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* Step 0. By Lemma 9.28.39, $s_1$ is a t-element over $B_2$ with $\operatorname{dist}(s_1, B_2) = \delta_1$. Also $L_i = h(B_2(s_1))$, and $L_i/B_2$ is immediate, because $L_i/K'$ is. So $s_1$ is a t-coordinate of $L_i$ over $B_2$. We use the weights at $s_1$ with $\delta_1$. For a polynomial in $K'[X]$ they are the same over $K'$ and over $B_2$.

Step 1: a representative $F(s_1)$. Let $e = Y - \wp(c')$ with $c' \in L_i$ and $\nu(e) > \mu'$. If $e = 0$, put $F_e = 0$. Otherwise Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B_2$), gives $F_e \in B_2[X]$ with $\nu(e - F_e(s_1)) > \max(0, \nu(e))$. Then $\nu(F_e(s_1)) = \nu(e)$, and $\operatorname{dist}(F_e(s_1), B_2) \ge \nu(F_e(s_1)) > \mu'$. As in the proof of Proposition 9.28.45, $F = f_1 + F_e$ has $M_{s_1}(F) = \{1\}$ and the weight $\mu'$ at the index $1$, over $B_2$. Put $y' = F(s_1)$. Then $g - \wp(c) - \wp(c') = f_1(s_1) + e = y' + (e - F_e(s_1))$, and the last term lies in $\wp(L_i)$ by Lemma 4.2.19. So $y' = g - \wp(c'')$ for some $c'' \in L_i$.

Step 2: the swap. By Lemma 9.26.10, part 2, $y'$ is a t-coordinate of $L_i$ over $B_2$ with $\operatorname{dist}(y', B_2) = \mu'$. Put $\theta' = \theta - c''$. Then $\wp(\theta') = y'$ and $\theta' - \theta \in L_i$.

Step 3: the type of $\theta'$. Let $\zeta' = \zeta - c$, so that $\wp(\zeta') = f_1(s_1)$. By Lemma 9.28.42, parts 1 and 2, over the base $K'$ (see the last sentence of the lemma), $\zeta'$ is a t-element over $K'$ with $\operatorname{dist}(\zeta', K') = \mu'/p$, and $\mu' \le 0$. The difference $\rho = \theta' - \zeta'$ satisfies $\wp(\rho) = y' - f_1(s_1) = F_e(s_1)$. The roots of $\wp(X) = F_e(s_1)$ are $\rho + j$ with $j \in \mathbb{F}_p$. Replacing $\zeta'$ by $\zeta' - j$, which changes neither its type nor its distance to $K'$ (Lemma 9.26.7, part 2), we may take $\rho$ to be the root of the largest value. We show $\nu(\rho) > \mu'/p$.

- If $\nu(e) < 0$, then each root has a negative value, because a root of value at least $0$ would give $\nu(F_e(s_1)) \ge 0$. So $\nu(\rho) = \nu(e)/p > \mu'/p$ by (W3).
- If $\nu(e) > 0$ (this includes $e = 0$), then no root has a negative value, by (W3). Two distinct roots differ by an element of $\mathbb{F}_p^\times$, so at most one root has a positive value. The product of the $p$ roots is $\pm F_e(s_1)$, of the value $\nu(e) > 0$. So exactly one root has the value $\nu(e)$, and $\nu(\rho) = \nu(e) > 0 \ge \mu'/p$.
- If $\nu(e) = 0$, then $\mu' < \nu(e) = 0$, and $\nu(\rho) \ge 0 > \mu'/p$, as in the second case.

Take $c_n \in K'$ with $\nu(\zeta' - c_n)$ increasing to $\mu'/p$. By the algebraic point test for $\zeta'$ over $K'$, $\nu(\zeta' - c_n) < \mu'/p < \nu(\rho)$, so $\nu(\theta' - c_n) = \nu(\zeta' - c_n)$, and $\operatorname{dist}(\theta', K') \ge \mu'/p$. Now let $\alpha \in \tilde\Omega$ be algebraic over $B_2$ with $\nu(\theta' - \alpha) \ge \mu'/p$. As in the proof of Theorem 9.28.41, part 2, (W3) gives $\nu(y' - \wp(\alpha)) \ge \min(\mu', 0) = \mu'$. The element $\wp(\alpha)$ is algebraic over $B_2$, so this contradicts the algebraic point test for $y'$ over $B_2$ (Step 2). So $\nu(\theta' - \alpha) < \mu'/p$ for each such $\alpha$. With $\alpha \in B_2$ we get $\operatorname{dist}(\theta', B_2) \le \mu'/p \le \operatorname{dist}(\theta', K') \le \operatorname{dist}(\theta', B_2)$. So the three numbers are equal, and $\theta'$ passes the algebraic point test over $B_2$.

Step 4: the field. The field $M = h(k(y, \theta', s_2))$ contains $B_2$ and $y' = \wp(\theta')$, so it contains $h(B_2(y')) = L_i$ (Step 2), and then $\theta = \theta' + c''$ and $L_{i + 1}$. Conversely $L_{i + 1}$ is henselian and contains $y$, $\theta'$ and $s_2$.

Step 5: independence. By Lemma 9.28.39, part 1, $s_2$ is a t-element over $K'$. By Step 3, $\theta'$ is a t-element over $h(K'(s_2)) = B_2$, and $\operatorname{dist}(\theta', K') = \operatorname{dist}(\theta', B_2)$. So $(s_2, \theta')$ is independent over $K'$, and by Lemma 9.28.39 so is $(\theta', s_2)$. The extension $L_{i + 1}/K'$ is immediate, because $L_{i + 1}/L_i$ is a defect step and $L_i/K'$ is immediate. $\square$

The condition (R*) is stronger than the condition (R') of Proposition 9.28.45 in the same place. Step 3 uses it in the form $\nu(e) > \mu'$, to get $\nu(\rho) > \mu'/p$. Under (R') alone, Proposition 9.28.45 still gives (Alt3), and Proposition 9.28.44, part 3, reduces the type of the new generator to the equation $p\operatorname{dist}(\theta', B_2) = \mu'$.

In the separated case $Y = E \in B_2$, (R*) holds if $\nu(E - \wp(b)) > \mu'$ for some $b \in B_2$. This is so if $E \in \wp(B_2)$, if $\wp(X) = E$ is a defect step over $B_2$ whose class has a supremum $s_E > \mu'$, or if the class $[E]_{B_2}$ has an element of value greater than $\mu'$. We use only this direction. When $\wp(X) = E$ is a defect step over $B_2$, the theorem with the roles of $s_1$ and $s_2$ exchanged applies with the partner $s_1$ if the supremum $s_w$ of $[w]_{B_1}$ is larger than the number $\mu_E$ of a normalization of $[E]_{B_2}$. Lemma 9.28.42, part 3, holds over $K'$ with the same proof, so $\mu' \le s_w$ and $\mu_E \le s_E$. So both forms fail only if $s_E \le \mu' \le s_w \le \mu_E \le s_E$, that is, only if the four numbers are equal.

**Corollary 9.28.50 (T5-HR for $L_s$ along a chain that keeps $t_2$).** Let $L$ be as in Definition 9.1.5 with $L = L_s$, and let $(t_1, t_2)$ be independent over $K'$, for example in the data of Theorem 9.28.23 (Theorem 9.28.41, part 1). Let $N_2(y) = L_0 \subseteq \dots \subseteq L_n = L(y)$ be the chain of Proposition 9.6.7 with $n \ge 1$. Put $s_1^{(0)} = t_1$. Assume that for each $i < n$ the step $L_{i + 1}/L_i$, with some Artin-Schreier generator, satisfies the hypotheses of Theorem 9.28.49 with $s_1 = s_1^{(i)}$ and $s_2 = t_2$, and let $s_1^{(i + 1)}$ be the element $\theta'$ that the theorem gives. Then:

1. $L(y) = h(k(y, s_1^{(n)}, t_2))$, and $s_1^{(n)}$ is a t-element over $h(k(y, t_2))$;
2. the conditions (G), (D) and (t) of Proposition 9.28.32 hold with $z = t_2$ and $\theta' = s_1^{(n)}$;
3. $\mathrm{HR}^t(L)$ holds with $t'_1 = t_2$ and $T = s_1^{(n)}$, and $L = h(k(x, t_2, V))$ for some $V \in L$ (Proposition 9.26.29). So T5-HR holds for $L$.

For $n = 0$, that is $L = N_2$, there is nothing to prove.

Status: a result of this project, from Theorem 9.28.49 by induction. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* We show by induction on $i \le n$ that $L_i = h(k(y, s_1^{(i)}, t_2))$, that $(s_1^{(i)}, t_2)$ is independent over $K'$, and that $L_i/K'$ is immediate. For $i = 0$, $L_0 = N_2(y) = h(k(y, t_1, t_2))$ and $L_0/K'$ is immediate (Proposition 9.6.7, part 2), and the pair is independent by hypothesis. The step from $i$ to $i + 1$ is Theorem 9.28.49, parts 1 and 3. At $i = n$, part 2 of the theorem at the last step says that $s_1^{(n)}$ is a t-element over $h(K'(t_2)) = h(k(y, t_2))$. This is (t). Condition (G) holds because $t_2 \in N_2 \subseteq L$ (Exercise 7 of Section 9.26 with $b = 0$). By (H) for the pair $(t_1, t_2)$, $\operatorname{dist}(t_2, K') = \operatorname{dist}(t_2, N_1(y)) < \infty$, and this is (D). Corollary 9.26.14 with $s_1 = t_2$ and $s_2 = s_1^{(n)}$ gives T5-HR for $L$. For $\mathrm{HR}^t$, put $B = h(k(x, t_2)) \subseteq L$. As in the proof of Theorem 9.28.41, part 3, $B(y) = h(k(y, t_2))$, and $s_1^{(n)}$ is a t-coordinate of $L(y)$ over $B(y)$ by part 1. Proposition 9.26.29 gives $V$. $\square$

So the type condition (t), which Proposition 9.28.32 needs as a hypothesis, follows along such chains from the start of the chain and from (R*) at each step. The partner is $t_2$ at each step, so the instability of the partner (Remark 9.28.33, last item) does not arise.

### The boundary $\mu^* = 0$

**Theorem 9.28.51 ($\mu^* = 0$ with a step of neither kind).** Let $t_2$ be a t-element over $N_1$, let $D \in N_1$, and let $\kappa \in N_1$ with $\beta = \nu(\kappa) \notin p\Gamma$ and $\mu_0 = \beta + p\lambda_2 = 0$. Let $g = D + \kappa t_2^p$.

1. Each $f \in R$ is nonconstant, has $\mu_f \le 0$, and has $1 \notin M(f)$. The polynomial $f_0 = D + \kappa S^p$ lies in $R$, with $\mu_{f_0} = 0$ and $M(f_0) = \{p\}$. So no element of $[g]_{N_2}$ lies in $N_1$, no element is $f_1(t_2)$ with $M(f_1) = \{1\}$, and $\mu^* = 0$ is attained by $f_0$.
2. An instance. Let $p$ be any prime and $k$ any algebraically closed field of characteristic $p$. In the data of Theorem 9.28.23 replace $\lambda_2 = 1/2$ by $\lambda_2 = 1/p$, keep $\zeta_1 = 0$, so that $\nu(t_2) = 0$, take $t_2$ from Lemma 9.28.22, part 2, and put $D = t_1$ and $\kappa = x_1^{-1}$. Then $\wp(\theta) = t_1 + x_1^{-1}t_2^p$ is a defect step over $N_2$ of neither kind of Definition 9.26.17, with $\mu^* = 0$ attained by $f_0 = t_1 + x_1^{-1}S^p$. It is linear in $t_1$ over $h(k(x, t_2))$, so $N_2(\theta) = h(k(x, \theta, t_2))$ by Proposition 9.28.17.

Part 2 answers Question 9.28.37: there is no $c \in N_2$ with $\kappa t_2^p - \wp(c) \in N_1$. For $p = 2$ it is the data of Theorem 9.28.23 with $x_1^{-1}$ in the place of $\kappa_0$ (Example 9.28.24).

Status: a result of this project. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Let $f \in R$, and write $f = D + \kappa S^p + \wp(h) + F_+$ as in Lemma 9.28.18, with $e = \kappa S^p$. As in the proof of Theorem 9.28.19 with $w = S$, the derivatives of positive order of $f$ are
$$f^{[i]} = -h^{[i]} + F_+^{[i]} \quad (p \nmid i), \qquad f^{[p]} = (h^{[1]})^p + \kappa - h^{[p]} + F_+^{[p]},$$
and $f^{[pj]} = (h^{[j]})^p - h^{[pj]} + F_+^{[pj]}$ for $j \ge 2$. Put $\eta_j = w_j(h)$ and $\mu_h = \min_{j \ge 1}\eta_j$, with $\mu_h = \infty$ if $h$ is constant. At the index $p$ the term $\kappa$ has the weight $\beta + p\lambda_2 = 0$ and a value outside $p\Gamma$. At the index $pj$ the term $(h^{[j]})^p$ has the weight $p\eta_j$ and a value in $p\Gamma$. The terms $F_+^{[i]}$ have positive weights.

Case $\mu_h < 0$. Take $j_0 \in M(h)$. At the index $pj_0$ the term $(h^{[j_0]})^p$ has the weight $p\mu_h$. If $j_0 = 1$, the term $\kappa$ also occurs there, with the weight $0 > p\mu_h$. The term $h^{[pj_0]}$ has a weight at least $\mu_h > p\mu_h$. So $w_{pj_0}(f) = p\mu_h$, $f$ is not constant, and $\mu_f \le p\mu_h < 0$. At the index $1$ the weight is at least $\mu_h > p\mu_h \ge \mu_f$. So $1 \notin M(f)$.

Case $\mu_h > 0$, including the case where $h$ is constant. At the index $p$ the term $\kappa$ has the weight $0$, and the terms $(h^{[1]})^p$, $h^{[p]}$ and $F_+^{[p]}$ have positive weights. So $w_p(f) = 0$, $f$ is not constant, and $\mu_f \le 0$. At the index $1$ the weight is positive, so $1 \notin M(f)$.

Case $\mu_h = 0$. First $1 \notin M(h)$: otherwise $\beta_1(h) + \lambda_2 = 0$, and $\beta = -p\lambda_2 = p\beta_1(h) \in p\Gamma$, against the hypothesis. Let $j_{max}$ be the largest element of $M(h)$, so $j_{max} \ge 2$. At the index $pj_{max}$ the term $(h^{[j_{max}]})^p$ has the weight $0$. The term $\kappa$ does not occur there, because $j_{max} \ge 2$. The index $pj_{max}$ is larger than $j_{max}$, so it is not in $M(h)$, and $h^{[pj_{max}]}$ has a positive weight. So $w_{pj_{max}}(f) = 0$, $f$ is not constant, and $\mu_f \le 0$. At the index $1$ the weight is at least $\min(\eta_1, w_1(F_+)) > 0$, because $\eta_1 > \mu_h = 0$. So $1 \notin M(f)$.

The polynomial $f_0$ lies in $R$, because $f_0(t_2) = g$. Its only nonzero derivative of positive order is $f_0^{[p]} = \kappa$, of the weight $0$. So $M(f_0) = \{p\}$ and $\mu_{f_0} = 0$. An element of $[g]_{N_2}$ in $N_1$ would be a constant element of $R$, and an element $f_1(t_2)$ with $M(f_1) = \{1\}$ would give $f_1 \in R$. Finally $\mu^* = \sup_{f \in R}\mu_f \le 0 = \mu_{f_0}$.

(2) The sequence $(\zeta_i)$ with $\zeta_1 = 0$ and the limit $1/p$ exists, because $\Gamma$ is dense in $\mathbb{R}$. By Lemma 9.28.22, part 2, $t_2$ is a t-element over $N_1$ with $\lambda_2 = 1/p$ and $\nu(t_2) = 0$. The value $\beta = -1$ is not in $p\Gamma$, and $\mu_0 = -1 + p \cdot 1/p = 0$. The polynomial $P = x_1^{-1}S^p$ has $\nu(P(t_2)) = -1 > -p = \lambda_1$, so Proposition 9.28.16 gives the defect step. Part 1 gives the rest of the claims on the kind and on $\mu^*$. Proposition 9.28.17 applies with $u = 1$ and $v = x_1^{-1}t_2^p$. $\square$

So both finite values that Proposition 9.28.35 allows for $\mu^*$ occur for steps of neither kind, and both are attained: $\mu^* < 0$ in Theorem 9.28.19, and $\mu^* = 0$ here. Theorem 9.26.25 assumes $\mu^* < 0$, so the exclusion of $\mu^* = 0$ there is a real restriction, and not a degenerate case.

### The purely inseparable part

By Lemma 9.6.6, part 2, $L/L_s$ is a tower of steps $L^{(i + 1)} = L^{(i)}(b_i^{1/p})$ with $b_i \in L^{(i)} \setminus (L^{(i)})^p$. None of the results above treats these steps. One step has an exact analogue of Theorem 9.28.27, with the class $g + \wp(N_2)$ replaced by the field $M^p[V']$.

Let $M$ be a field with $N_2 \subseteq M \subseteq \tilde\Omega$ and $[M : N_2] < \infty$. Then $M$ is henselian and has the transcendence degree $m + 2$ over $k$. Put $\mathrm{Gen}^2(M) = \{(u', V') \in M^2 : M = h(k(x, u', V'))\}$.

**Proposition 9.28.52 (one inseparable step).** Let $M$ be as above, and let $b \in M \setminus M^p$. The following are equivalent:

- (a') there is $(u', V') \in \mathrm{Gen}^2(M)$ with $b \in M^p[V']$, that is, $b = \sum_{i < p}a_i^pV'^i$ with $a_i \in M$;
- (b') $M(b^{1/p}) = h(k(x, u', W))$ for some $u' \in M$ and some $W \in M(b^{1/p})$ with $W^p \in M$.

If they hold, then $M(b^{1/p}) = h(k(x, u', V'^{1/p}))$ for the pair $(u', V')$ of (a'), and $x, u', V'^{1/p}$ are algebraically independent over $k$. In particular this holds when $b = a^pV' + d^p$ with $(u', V') \in \mathrm{Gen}^2(M)$, $a, d \in M$ and $a \ne 0$. For example $M(V^{1/p}) = h(k(x, u, V^{1/p}))$ for each $(u, V) \in \mathrm{Gen}^2(M)$ with $V \notin M^p$.

For $(u', V') \in \mathrm{Gen}^2(M)$, the condition $b \in M^p[V']$ holds if and only if $M^p[V'] = M^p[b]$, that is, if and only if $V' \in M^p[b] \setminus M^p$.

The proposition does not use that the step is immediate.

Status: a result of this project. It is field theory and a degree count, as in Theorem 9.28.27. A second reader of the project checked the proof and found no error. No outside expert has read it.

This statement is not in Lean.

*Proof.* We use one fact. For $c \in M \setminus M^p$, the element $c$ is a root of $X^p - c^p$ over $M^p$, it is purely inseparable over $M^p$, and its degree is a power of $p$ that is at most $p$ and larger than $1$. So $M^p[c] = M^p(c)$ is a field of degree $p$ over $M^p$. The map $u \mapsto u^{1/p}$ is a field isomorphism of $\tilde\Omega$, and it maps $M^p(c)$ onto $M(c^{1/p})$. So $[M(c^{1/p}) : M] = p$.

The last claim. Let $(u', V') \in \mathrm{Gen}^2(M)$. If $b \in M^p[V']$, then $V' \notin M^p$, since $b \notin M^p$, and $M^p[b] \subseteq M^p[V']$ are fields of degree $p$ over $M^p$, so they are equal. If $V' \in M^p[b] \setminus M^p$, then in the same way $M^p[V'] = M^p[b]$, and it contains $b$.

(a') implies (b'). By the last claim, $M^p(b) = M^p(V')$, and the $p$-th root map gives $M(b^{1/p}) = M(V'^{1/p})$. The field $h(k(x, u', V'^{1/p}))$ contains $V'$, so it contains $h(k(x, u', V')) = M$, and it contains $V'^{1/p}$. So it contains $M(V'^{1/p})$. Conversely $M(V'^{1/p})$ is finite over $M$, so it is henselian, and it contains $x$, $u'$ and $V'^{1/p}$. So $M(b^{1/p}) = h(k(x, u', V'^{1/p}))$, and (b') holds with $W = V'^{1/p}$.

(b') implies (a'). Put $V' = W^p \in M$ and $M'' = h(k(x, u', V')) \subseteq M$. The field $M''(W)$ is henselian and contains $x$, $u'$ and $W$, so it contains $M(b^{1/p})$. From $M'' \subseteq M \subseteq M(b^{1/p}) \subseteq M''(W)$ and $[M''(W) : M''] \le p$, because $W$ is a root of $X^p - V'$,
$$p \ge [M''(W) : M''] \ge [M(b^{1/p}) : M''] = p\,[M : M''].$$
So $M = M''$, and $(u', V') \in \mathrm{Gen}^2(M)$. Also $M(b^{1/p}) = M''(W) = M(V'^{1/p})$, so $b^{1/p} = \sum_{i < p}a_iV'^{i/p}$ with $a_i \in M$, and $b = \sum_{i < p}a_i^pV'^i \in M^p[V']$.

The field $M(b^{1/p})$ has the transcendence degree $m + 2$ over $k$, and it is algebraic over $k(x, u', V'^{1/p})$. So the $m + 2$ elements $x, u', V'^{1/p}$ are algebraically independent. If $b = a^pV' + d^p$ with $a \ne 0$, then $b \in M^p[V']$. The example is the case $b = V$. $\square$

**Question 9.28.53 (the inseparable analogue of the widened question).** In the setting of Proposition 9.28.52, let $b \in M \setminus M^p$ with $M(b^{1/p})/M$ immediate. Is there $(u', V') \in \mathrm{Gen}^2(M)$ with $b \in M^p[V']$? Equivalently, by the last claim of Proposition 9.28.52: is some element of $M^p[b] \setminus M^p$ the second member of a generating pair of $M$? The first test is $V' = b$: is there $u' \in M$ with $M = h(k(x, u', b))$?

A positive answer at each step of the tower of Lemma 9.6.6, part 2, gives T5-HR for $L$ from a generating pair of $L_s$: by Proposition 9.28.52, $L^{(i)} = h(k(x, u_i, V_i))$ gives $L^{(i + 1)} = h(k(x, u_{i + 1}, V_{i + 1}))$. This is part 3 of Target statement 9.28.34 in an exact form. For one step, a positive answer implies the henselian rational part of Question 3.60.42. It is not the same question: Question 3.60.42 allows generators of any form, and Proposition 9.28.52 asks for generators of a special form ($u' \in M$ and $W^p \in M$). So a negative answer would not decide Question 3.60.42.

Status: open. We have no counterexample and no proof.

This statement is not in Lean.

Section 9.32 gives a positive instance and a partial decision. Theorem 9.32.13 is a positive instance: $M = N_2$, $b = a_3$ and the pair $(t_2, V')$ with $V' = a_3 + c^2$. Propositions 9.32.15 and 9.32.25 decide the untwisted candidates $d^pb + E^p$ for representatives of degree at most $p$. The twisted candidates stay open.

### What is open

- The widened question of Definition 9.28.26. In Setting H, for one step, it asks whether $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$ (Theorem 9.28.27). For the steps $A + Y$ with a first level defect part it is open only in the cases (Res-r), (Res-d) and (Y-dom) of Proposition 9.28.47 when $[Y]_{N_2}$ does not meet $N_1 + h(k(x, t_2))$, and for the separated steps with two ramified classes that Corollary 9.28.28 does not cover (Remark 9.28.48). It is open for the steps with no first level defect part.
- Question 9.28.43: does $\mu_A$ depend on the normalization, and is $\mu_A = s_A$?
- Let $t_2$ be any t-element over $N_1$. Is there $c \in N_1$ such that the pair $(t_1, t_2 - c)$ is independent over $h(K_0)$? A positive answer would give the setting of Propositions 9.28.44 to 9.28.47 for all second level data with (T), and not only for the construction of Lemma 9.28.22.
- Is the step of Theorem 9.28.23 of neither kind for each t-coordinate $W$ of $N_2$ over $N_1$ in the place of $t_2$? This does not conflict with Example 9.28.46 and Theorem 9.28.41: there the base changes from $N_1$ to $h(k(x, t_2))$.
- The Target statement 9.28.34 in general: the type condition (t) of Proposition 9.28.32 along chains that do not satisfy (R*) at each step, or whose last partner changes.
- The second half of Question 9.6.11 for other coordinates than $t_2$, and over the fields $L_i$ of chains with $n_0 > 1$.
- A t-element $t_2$ over $N_1$ with given parameters when $k$ is not countable and $t_1$ is not in $k_0((x^\Gamma))$ (Question 3.60.45). Lemma 9.28.22, part 2, covers the $t_1$ of Proposition 4.4.5.
- The attainment of $\mu^*$ when $\mu^* < 0$ in general (it fails for the step of Corollary 9.32.22, which is still decided by the partner $t_2$), and the boundary $\mu_0 = 0$ of Theorem 9.28.19 for $w \ne S$.
- (P2) when (Par) of Proposition 9.28.12 fails, and in the cell $\lambda_1 = \infty$ the statement (P2), the case $\mu^* = 0$ and the attainment of $\mu^*$.
- The purely inseparable part $L/L_s$ of Lemma 9.6.6: Question 9.28.53. Section 9.32 decides its untwisted candidates for representatives of degree at most $p$ (Proposition 9.32.25).

### Exercises

1. Let $\wp(\theta) = g$. Show that the roots of $X^p - X - g$ are the elements $\theta + i$ with $i \in \mathbb{F}_p$, and that $\wp(i\theta) = i\wp(\theta)$ for $i \in \mathbb{F}_p$. *Hint:* $i^p = i$.
2. Let $p = 2$ and $h = aS^2 + bS + c$. Compute $h^2$ and its Hasse derivatives, and check (W2): $(h^2)^{[1]} = 0$, $(h^2)^{[2]} = (h^{[1]})^2$ and $(h^2)^{[4]} = (h^{[2]})^2$.
3. In Example 9.28.24 let $h = cS$ with a monomial $c \in K_0$, and put $\gamma = \nu(c)$. Compute $M(f)$ and $\mu_f$ for $f = f_0 + \wp(h)$ as functions of $\gamma$. Check that $1 \notin M(f)$ in each case. *Hint:* compare $3(\gamma + 1/2)$ with $-1/2$, and use the coset rule at the index $3$.
4. Show that a henselian field $B$ with $K_0 \subseteq B \subseteq H$ and the property (Odd) has no defect class. *Hint:* a nonzero odd element has its value outside $p\Gamma$.
5. Let $p = 2$ and $\kappa = x_1^{-1}$ in the data of Theorem 9.28.23. Check that $\mu_0 = 0$, and explain which step of the proof of Theorem 9.28.19 fails.
6. Find the one place in the proof of Theorem 9.28.27, (b) implies (a), where the degree $p$ of the step is used. Show that the argument gives $N_2 = M$ for any finite step $N_2(\theta)/N_2$ whose generator $\theta'$ has a minimal polynomial over $M$ of degree $[N_2(\theta) : N_2]$.
7. Let $B$ be as in Lemma 9.28.1, and let the class $[a]_B$ have a supremum $s > 0$. Show that the class is trivial. *Hint:* take an element with a positive value and use Lemma 9.28.1, part 1.
8. Let $F = c\prod_{l = 1}^d(Y - \alpha_l)$ and put $e_l = \nu(\alpha_l - s_1)$. Show that the function $\gamma \mapsto \nu(c) + \sum_l\min(\gamma, e_l)$ is continuous and piecewise linear, and that its right slope at $\gamma$ is $\#\{l : e_l > \gamma\}$. Conclude that it determines the multiset of the $e_l$, as in Step 4 of the proof of Lemma 9.28.39.
9. In Example 9.28.46 let $p = 3$ and $\eta = 9$. Compute $w'_1(F)$ and $w'_2(F)$, and check that $M'(F) = \{1\}$. Compute $\nu(B)$ and check that $\nu(B) = \beta = -2$.
10. Let $M$ be a field of characteristic $p$, and let $b, V' \in M \setminus M^p$. Show that $b \in M^p[V']$ if and only if $M^p[b] = M^p[V']$. *Hint:* both are fields of degree $p$ over $M^p$.
11. Let $B$ be as in Lemma 9.28.1, and let $b \in B$ with $\nu(b) > 0$. Show that $X^p - X - b$ has exactly one root of positive value, that this root has the value $\nu(b)$, and that the other roots have the value $0$. *Hint:* the roots differ by the elements of $\mathbb{F}_p$, and their product is $\pm b$.

### What this section does not prove

- It does not prove T5-HR in any new cell. Its new cases of T5-HR are the examples of Theorems 9.28.23 and 9.28.41 and Example 9.28.46, and the chains of Corollary 9.28.50 under (R*) at each step.
- It does not answer the widened question of Definition 9.28.26 in general. It answers it for the steps of Corollary 9.28.30, of Proposition 9.28.45 and of Proposition 9.28.17, and not in the open cases of Remark 9.28.48.
- It does not prove (t) of Proposition 9.28.32 outside Theorem 9.28.41 and Corollary 9.28.50, and it does not prove the Target statement 9.28.34.
- It does not decide Question 9.28.43, and it does not prove $\mu_A = s_A$ outside Lemma 9.28.42, part 4.
- It does not answer the second half of Question 9.6.11 for coordinates other than $t_2$, or for chains with $n_0 > 1$.
- It does not decide the attainment of $\mu^*$ in general (Corollary 9.32.22 later shows that it fails), the boundary $\mu_0 = 0$ for $w \ne S$, or (P2) in the cell $\lambda_1 = \infty$.
- It does not give a t-element $t_2$ with given parameters for an uncountable $k$ and a $t_1$ outside $k_0((x^\Gamma))$.
- It does not treat the purely inseparable part $L/L_s$ beyond one step (Proposition 9.28.52), and it does not decide Question 9.28.53.
- It does not prove M for any new field.

### The next step

The first task is the open cases of Proposition 9.28.47 for $A = t_1$ in the data of Theorem 9.28.23. There (Res-r) is empty, so the test cases are a class $[Y]_{N_2}$ that misses $N_1 + h(k(x, t_2))$ and is a defect class with the supremum at most $-p$. An example of an open case must also defeat Proposition 9.28.44 for each representative, for both orders of the pair. The second task is Question 9.28.43, which would remove the choice of the normalization. The third task is the type condition (t) along chains that do not satisfy (R*), where the step of Theorem 9.28.49 meets the resonance $s_E = \mu' = s_w = \mu_E$. In parallel, Question 9.28.53 tests the purely inseparable part, first with $V' = b$.

On the formal side, Theorem 9.28.19 is the best target: with (W1) and Lemma 9.28.18 as named hypotheses, it is a finite case analysis on weights, and Theorem 9.28.51 is the same analysis at the boundary. Next come Lemma 9.28.39, whose proof uses only the multiplicativity of the Gauss valuation and the algebraic point test, Lemma 9.28.1 and Proposition 9.28.6, and the field theory of Theorem 9.28.27, Corollary 9.28.28 and Proposition 9.28.52.

### Status

- Lemma 9.28.1 and Examples 9.28.24 and 9.28.40 are elementary, and we do not claim that they are new.
- Lemma 9.28.2 is a known fact of Artin-Schreier theory (Kuhlmann). We give a proof in this setting.
- Lemmas 9.28.3, 9.28.7, 9.28.8, 9.28.9, 9.28.14, 9.28.18, 9.28.22, 9.28.31, 9.28.39 and 9.28.42, Propositions 9.28.5, 9.28.6, 9.28.12, 9.28.13, 9.28.16, 9.28.17, 9.28.29, 9.28.32, 9.28.35, 9.28.44, 9.28.45, 9.28.47 and 9.28.52, Theorems 9.28.10, 9.28.19, 9.28.23, 9.28.27, 9.28.41, 9.28.49 and 9.28.51, Example 9.28.46, and Corollaries 9.28.15, 9.28.21, 9.28.25, 9.28.28, 9.28.30 and 9.28.50 are results of this project. A second reader of the project checked their proofs and found no error.
- We have not searched the literature on immediate function fields of transcendence degree two for an earlier form of Lemma 9.28.39, and we do not claim that it is new.
- Theorem 9.28.23 and Corollary 9.28.25 are unconditional for every algebraically closed field $k$ of characteristic $p$. Theorems 9.28.41 and 9.28.51 and Example 9.28.46 are unconditional too. Corollary 9.28.50 is conditional on (R*) at each step of the chain.
- Question 9.28.37 is answered by Theorem 9.28.51.
- Target statement 9.28.34 and Questions 9.28.43 and 9.28.53 are open.
- None of these statements is in Lean.
- No outside expert has read this section.

### Notes and references

Lemma 9.28.2 is the standard description of Artin-Schreier defect extensions through the distance of a generator, as in Kuhlmann's work on Artin-Schreier defect [Kuh-book]. The parity of Hahn series supports, (F3) of Section 3.60, is the tool of Theorem 9.28.10 and of Proposition 9.28.5. The main computation, Theorem 9.28.19, needs no parity: it replaces the odd and even parts by the coset rule for the values in $\Gamma / p\Gamma$. The counterexample of Theorem 9.28.23 uses the element $t$ of Proposition 4.4.5 as the first generator, and a generic second generator built as in Theorem 3.60.26. The widened question and Theorem 9.28.27 come from a referee of the project, who asked for a form of Question 9.6.11 that allows a change of the generators. The referee also gave the argument of Proposition 9.28.29 through Theorem 4.4.4 and Lemma 4.5.10, and the repairs that are in this text: the form of Lemma 9.28.3 without Theorem 9.4.10, the wording of Corollary 9.28.15, the scope of Theorem 9.28.27, the hypothesis of Lemma 9.28.31, and the parameters of Question 9.28.37. A referee of the project also checked the fourth part and asked for the repairs that are in it: part 1 of Lemma 9.28.39 and the remark on the literature, the dependence of $\mu_A$ on the normalization, with $\mu_A = s_A$ left as Question 9.28.43, the condition $c = d^p$ and the regrouping in Remark 9.28.48, with the separated case of two ramified classes listed as open, the observation that (Res-r) is empty for $A = t_1$, the root of the largest value in Theorem 9.28.49, the case $n \ge 1$ in Corollary 9.28.50, the value $\nu(t_2) = 0$ in Theorem 9.28.51, and the relation of Question 9.28.53 to Question 3.60.42, with its form through $M^p[b]$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences, their limits and the two types, through Lemmas 3.54.2 and 9.26.3, for the approximating sequence of $t_2$ and Lemma 9.28.3.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and the transcendental type (Definition 3.58.2), through Lemma 9.6.1.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, Hensel's lemma, Artin-Schreier defect extensions (Lemma 9.28.2), and Krasner's lemma.
