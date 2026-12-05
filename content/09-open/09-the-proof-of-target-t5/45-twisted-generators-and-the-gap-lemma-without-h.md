---
title: "Twisted generators and the gap lemma without (H)"
nodes: []
sources: [Kap42, KV, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Twisted generators and the gap lemma without (H)

Sections 9.42 and 9.43 study one way to keep the chain of Proposition 9.6.7 henselian rational. At a defect step $\wp(\theta) = g$ over $N_2$ they look for a partner: an element $z \in N_2$ and an element $\theta'$ with $\theta' - \theta \in N_2$ such that $N_2(\theta) = h(k(x, \theta', z))$. This is the form (b) of Theorem 9.28.27. Remark 9.43.19, item 6, says that the handbook has only two mechanisms that produce a generating pair of the next field, and that both give pairs of this form. This section gives a third mechanism, and it gives a gap lemma that does not need the condition (H).

The new mechanism is simple. Let $(E, N, W)$ be a frame, and let the class of $g$ contain the element $a_1W + uW^p$ with $a_1, u \in E$. Choose $\theta'$ with $\wp(\theta') = a_1W + uW^p$ and put $s = \theta'/W$. Then $s$ and the base $E$ generate the extension (Lemma 9.45.1). If $E = h(k(x, z))$, the pair $(z, s)$ generates $N(\theta)$, also when $z$ is not a partner. The element $s$ is linear in $\theta'$, but its coefficient $1/W$ is not in the base. We call $s$ a *twisted generator*. The twisted pair is new exactly in the unattained obstruction of Theorem 9.32.19, part 2 (Proposition 9.45.5), and it occurs in all three steps of Theorem 9.32.21 (Example 9.45.6).

The main negative result says that the new mechanism never helps the descent at the last step. In the unattained obstruction, $s$ is very close to the purely inseparable element $u^{1/p}$, closer than the distance from $s$ to the base. So $s$ is not a t-element, and the extension has no t-coordinate over $E$ at all, also after the tame base change to $k(y)$ (Theorem 9.45.7). So no pair whose first generator has this base satisfies the condition (t) of the lifted descent hypothesis (LD) of Remark 9.43.19 (Corollary 9.45.9).

In the configuration (D-aa) the twisted mechanism gives no pair over the standard bases $B_2$ and $N_1$, and in (D-33) it gives no pair over any base with a frame (Proposition 9.45.11 and Corollary 9.45.12). Over a base with an independent complement in (D-aa), the value arithmetic does not exclude it (Proposition 9.45.13).

The last part proves the gap lemma of Theorem 9.40.3 without the condition (H), at a loss. The loss is $\Delta = \operatorname{dist}(t_1, B_2) - \operatorname{dist}(t_1, h(K_0))$. If $D_{N_1}(g) > s_g + \Delta$, the partner $t_2$ exists (Theorem 9.45.14). This answers in part item 4 of What stays open in Section 9.43. In (D-aa) it gives a bound on the frame supremum over the base of each dependent candidate $t_1 - v$ of Corollary 9.43.9, part 3, but it does not decide these candidates (Corollary 9.45.15).

The section has four parts. Part A proves the twisted generator lemma and says when the twisted pair is new. Part B proves that twisted generators are not t-elements, and it draws the consequence for (LD). Part C treats the configurations (D-aa) and (D-33). Part D proves the gap lemma at the loss $\Delta$.

The section does not decide (D-aa) or (D-33). It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Sections 9.40, 9.42 and 9.43. So $k$ is algebraically closed of characteristic $p$, $\nu$ has rank one, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $N_1 = h(k(x, t_1))$, $B_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$. We write $\wp(u) = u^p - u$ and $[a]_L = a + \wp(L)$. For $z \in N_2$ we put $E_z = h(k(x, z))$. Frames, weights, frame suprema and polynomial representatives are those of Definition 9.32.1. For a defect step $\wp(\theta) = g$ over $N_2$, $s_g$ is the supremum of the values of $[g]_{N_2}$. A defect step is immediate of degree $p$.

The hypothesis (Imm) says that $N_2/K_0$ is immediate. The hypotheses (Ind) and (SHI) are those of Section 9.40, and the configurations (D-aa) and (D-33) carry the hypotheses of Propositions 9.40.12 and 9.40.13. Partners, complements and independent complements are as in the Setting of Section 9.43. By Lemma 9.43.1, if (Imm) holds and $(E_z, N_2, W)$ is a frame, then $z$ is a partner if and only if $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_z$. The distance coset $\mathcal{C}(E)$ is that of Definition 9.43.2.

Representatives of degree $p$ form. Let $(E, N, W)$ be a frame, and let $g \in N$. A *representative of degree $p$ form* is an element $a_0 + a_1W + uW^p$ of $[g]_N$ with $a_0, a_1, u \in E$. Its numbers are those of Definition 9.35.1, part 1:
$$\vartheta = u^{1/p}, \qquad \delta = \operatorname{dist}(\vartheta, E), \qquad \lambda = \operatorname{dist}(W, E), \qquad \chi = p(\delta + \lambda), \qquad \xi = \nu(\vartheta + a_1) + \lambda.$$
The *unattained obstruction* means: $\delta$ is finite and not attained, $\chi < 0$ and $\xi \ge \chi$ (Definition 9.35.1, part 2). The cases 0 and (i) to (iv) are those of Theorem 9.35.4. We also put $\omega = \nu(W)$ and $\psi = \vartheta + a_1$, so that $\xi = \nu(\psi) + \lambda$. In this section the letter $c$ never denotes $\vartheta + a_1$, because Theorem 9.32.21 uses $c = x_2^{-2}$.

We use Lemma 9.38.1, part 1, often. If $L/B$ is immediate and $e \in L \setminus B$, then $\operatorname{dist}(e, B)$ is not attained and $\operatorname{dist}(e, B) > \nu(e)$. In a frame $(E, N, W)$ this gives $\lambda > \omega$.

The lifted descent hypothesis (LD), with its clauses (G), (D) and (t), is that of Remark 9.43.19. There $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$ and $n_0$ prime to $p$, as in Lemma 4.5.4.

### Part A. The twisted generator

A partner $z$ gives a generating pair $(\theta', z)$ in which $\theta'$ differs from $\theta$ by an element of $N_2$. We now look for a generating pair in which the second generator is $\theta'$ divided by an element of $N_2$. The idea comes from plane curves. The curve $\Theta^p - \Theta = a_1X + uX^p$ over $E$ passes through the point $(0, 0)$. A line $\Theta = SX$ through this point meets the curve where
$$X\big(S^pX^{p - 1} - S - a_1 - uX^{p - 1}\big) = 0,$$
so the second point of intersection has $X^{p - 1} = (S + a_1)/(S^p - u)$. For $p = 2$ this is a rational parametrization of the curve by the slope $S$. For $p > 2$ there is a root of order $p - 1$ left, and the henselization takes care of it. This paragraph is motivation only. The lemma below is the precise statement.

**Lemma 9.45.1 (the twisted generator).** Let $E \subseteq N$ be henselian subfields of $\tilde\Omega$ with $N/E$ immediate and $N = E(W)^h$ for some $W \in N$ with $W \ne 0$. Let $\wp(\theta) = g$ with $[N(\theta) : N] = p$, and put $L' = N(\theta)$. Assume that $[g]_N$ contains $a_1W + uW^p$ with $a_1, u \in E$. Choose $\theta' \in \theta + N$ with $\wp(\theta') = a_1W + uW^p$, and put $s = \theta'/W$.

1. $W^{p - 1}(s^p - u) = s + a_1$, and $s^p \ne u$. So $W^{p - 1} = (s + a_1)/(s^p - u)$ lies in $E(s)$.
2. $L' = E(s)^h$.
3. If $E = E_z$ for some $z \in N$, then $L' = h(k(x, z, s))$. If moreover $x_1, \dots, x_m, z$ are algebraically independent over $k$ and $W$ is transcendental over $E_z$, then $x_1, \dots, x_m, z, s$ are algebraically independent over $k$.
4. If $p = 2$, then $W = (s + a_1)/(s^2 - u)$ and $\theta' = sW$, so $E(W, \theta') = E(s)$.

Status: a result of this project from the research notes p13, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) We have $\theta' = sW$, so
$$(sW)^p - sW = a_1W + uW^p.$$
Divide by $W \ne 0$. This gives $W^{p - 1}s^p - s = a_1 + uW^{p - 1}$, that is, $W^{p - 1}(s^p - u) = s + a_1$. If $s^p = u$, then $s + a_1 = 0$, so $s = -a_1 \in E \subseteq N$. Then $\theta' = sW \in N$, and $\theta \in N$, against $[N(\theta) : N] = p$. So $s^p \ne u$, and we can divide.

(2) Put $M = h(E(W^{p - 1}))$. The field $M(W)$ is a finite extension of the henselian field $M$, so it is henselian. It contains $E(W)$, so it contains $N = h(E(W))$ by Lemma 3.52.1, part 1. Also $M(W) \subseteq N$. So $N = M(W)$. The element $W$ is a root of $X^{p - 1} - W^{p - 1} \in M[X]$, so $[N : M] \le p - 1$. Since $E \subseteq M \subseteq N$ and $N/E$ is immediate, $N/M$ is immediate. The field $M$ is henselian, so the valuation extends uniquely from $M$ to $N$. By the theorem of Ostrowski (Volume 3, Theorem 3.1.4), $[N : M]$ is the product of the ramification index, the residue degree and a power of $p$. The first two numbers are $1$. So $[N : M]$ is a power of $p$ and at most $p - 1$. Hence $N = M$.

By part 1, $W^{p - 1} \in E(s)$. So $M = h(E(W^{p - 1})) \subseteq E(s)^h$, by Lemma 3.52.1, part 1. Hence $N \subseteq E(s)^h$. The element $s$ lies in $L'$, and $L'$ is henselian, because it is finite over $N$. So $E(s)^h \subseteq L'$. The element $s$ is not in $N$, because $\theta' = sW$ is not in $N$. So $N \subsetneq E(s)^h \subseteq L'$. Since $[L' : N] = p$ is prime, $E(s)^h = L'$.

(3) The field $h(k(x, z, s))$ is henselian and contains $k(x, z)$, so it contains $E_z$ (Lemma 3.52.1, part 1). Hence it contains $E_z(s)^h = L'$. The field $L'$ is henselian and contains $x$, $z$ and $s$, so $h(k(x, z, s)) \subseteq L'$. This proves the equality. Under the extra hypotheses, $L'$ is algebraic over $k(x, z, W)$, which has the transcendence degree $m + 2$ over $k$. The field $L'$ is also algebraic over $k(x, z, s)$. So $k(x, z, s)$ has the transcendence degree $m + 2$, and $x_1, \dots, x_m, z, s$ are algebraically independent.

(4) This is part 1 with $p - 1 = 1$. $\square$

The extra hypotheses of part 3 hold in every application below. There $N = N_2$, and $N_2 = E_z(W)^h$ is algebraic over $k(x, z, W)$. The field $N_2$ has the transcendence degree $2$ over $k(x)$, and $x_1, \dots, x_m$ are algebraically independent over $k$. So $x_1, \dots, x_m, z$ are algebraically independent over $k$, and $W$ is transcendental over $E_z$.

A representative may have a constant term. A translation of the coordinate removes it when the curve has a point over the base.

**Lemma 9.45.2 (an $E$-point of a representative).** Let $(E, N, W)$ be a frame, and let $[g]_N$ contain $a_0 + a_1W + uW^p$ with $a_0, a_1, u \in E$. An *$E$-point* of this representative is a pair $(b, c)$ with $b, c \in E$ and $\wp(c) = a_0 + a_1b + ub^p$.

1. Let $(b, c)$ be an $E$-point, and put $W' = W - b$. Then $(E, N, W')$ is a frame with $\operatorname{dist}(W', E) = \lambda$, and $[g]_N$ contains $a_1W' + uW'^p$. The numbers $\vartheta$, $\delta$, $\lambda$, $\chi$ and $\xi$ of the new representative are those of the old one.
2. If $\nu(a_0 + a_1b + ub^p) \ge 0$ for some $b \in E$, then the representative has an $E$-point $(b, c)$. In particular $(0, c)$ is an $E$-point for some $c$ when $\nu(a_0) \ge 0$, and $(0, 0)$ is an $E$-point when $a_0 = 0$.

Status: a remark of this project from the research notes p13, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.26.7, part 2, $W'$ is a t-element over $E$ with $\operatorname{dist}(W', E) = \lambda$. Also $E(W')^h = E(W)^h = N$. So $W'$ is a t-coordinate of $N$ over $E$. In characteristic $p$, $(W' + b)^p = W'^p + b^p$, so
$$a_0 + a_1W + uW^p = (a_0 + a_1b + ub^p) + a_1W' + uW'^p = \wp(c) + a_1W' + uW'^p.$$
So $a_1W' + uW'^p \in [g]_N$. The coefficients $a_1$ and $u$ do not change, and neither does $\lambda$. So $\vartheta$, $\delta$, $\chi$ and $\xi$ do not change.

(2) The field $E$ is henselian, contains $K_0$, and has the value group $\Gamma$ and the residue field $k$. By Lemma 9.28.1, part 1, every element of $E$ of value at least $0$ lies in $\wp(E)$. $\square$

The value $\omega = \nu(W)$ may change under the translation. In Part B we always use the value $\nu(W')$ of the coordinate in which the representative has no constant term.

**Remark 9.45.3 (what is twisted about $s$).**

1. A generator that is linear in $\theta$ with a coefficient in the base gives nothing new. Let $s_1 = n + d\theta$ with $n \in N_2$ and $d \in E_z \setminus \{0\}$. Then $s_1/d \in \theta + N_2$, and $h(k(x, z, s_1)) = h(k(x, z, s_1/d))$, because $d \in E_z$. So a pair $(z, s_1)$ that generates $N_2(\theta)$ is a pair of the form (b) of Theorem 9.28.27 with the partner $z$. The twisted generator $s = \theta'/W$ is also linear in $\theta'$, but its coefficient $1/W$ lies in $N_2 \setminus E_z$. Part F of Section 9.35 uses the same words for the purely inseparable step: there $V = v_0 + d\theta$ with $d \in N_1$ is untwisted, and the other elements are twisted.
2. "Both generators new" is not a property of a field. Let $(\theta', z)$ be a pair of the form (b) for $N_2(\theta)$. Then the pair $(z + x_1\theta', z + x_1^2\theta')$ generates the same field. Indeed the difference $(x_1^2 - x_1)\theta'$ gives $\theta'$, because $x_1^2 - x_1 \in k(x) \setminus \{0\}$, and then $z$ follows. Neither generator lies in $N_2$ or in $\theta + N_2$, because $\theta' \notin N_2$ and $x_1 - 1 \ne 0$. So the useful question is whether the next field has a generating pair whose first generator $z \in N_2$ is not a partner. The twisted pairs of Proposition 9.45.5, case 3, are such pairs.

Status: a remark of this project from the research notes p13, checked by the referee report on them.

This statement is not in Lean.

The field $N$ can be read off from the twisted generator. For $p = 2$ the Galois action is a Möbius map with coefficients in $E$.

**Proposition 9.45.4 (the base of a twisted generator, and the case $p = 2$).**

1. Let $E \subseteq N \subseteq L'$ be subfields of $\tilde\Omega$ with $E$ and $N$ henselian and $[L' : N] = p$. Let $s \in L' \setminus N$ with $L' = E(s)^h$. Let $N_0$ be the henselization of the field that $E$ and the coefficients of the minimal polynomial of $s$ over $N$ generate. Then $N_0 = N$.
2. Let $p = 2$, and take the data of Lemma 9.45.1. The minimal polynomial of $s$ over $N$ is
$$X^2 + \frac{1}{W}X + \Big(u + \frac{a_1}{W}\Big).$$
The nontrivial automorphism of $L'/N$ maps $s$ to
$$s + \frac{1}{W} = \frac{a_1s + u}{s + a_1}.$$
This is the Möbius map of the matrix $\begin{pmatrix} a_1 & u \\ 1 & a_1 \end{pmatrix}$ with entries in $E$ and the trace $0$. Its only fixed point is $\vartheta = u^{1/2}$. In the unattained obstruction $\vartheta \notin E$.

Status: part 1 is a result of this project from the research notes p13, checked by the referee report on them. Part 2 is a remark of that report on the notes, where the notes had only an analogy.

This statement is not in Lean.

*Proof.* (1) The coefficients lie in $N$, and $N$ is henselian, so $N_0 \subseteq N$ (Lemma 3.52.1, part 1). The field $N_0(s)$ is a finite extension of $N_0$, so it is henselian. It contains $E(s)$, so it contains $E(s)^h = L'$. Also $N_0(s) \subseteq L'$. So $L' = N_0(s)$, and $[L' : N_0] \le p$, because $s$ is a root of a polynomial of degree $p$ over $N_0$. Since $[L' : N_0] = [L' : N][N : N_0] = p[N : N_0]$, we get $N_0 = N$.

(2) In characteristic $2$, $\wp(X) = X^2 + X$, and the identity of Lemma 9.45.1, part 1, reads $W(s^2 + u) = s + a_1$. Divide by $W$. Then $s$ is a root of the displayed polynomial. It is irreducible over $N$, because it has degree $2$ and $s \notin N$. The extension $L'/N$ is an Artin-Schreier extension, and its nontrivial automorphism maps $\theta'$ to $\theta' + 1$. So it maps $s$ to $s + 1/W$, which is the other root, since the sum of the roots is $1/W$. Now
$$\Big(s + \frac1W\Big)(s + a_1) = s^2 + \frac{s}{W} + a_1s + \frac{a_1}{W} = u + a_1s,$$
because $s^2 + s/W = u + a_1/W$ and $2a_1/W = 0$. Since $s + a_1 \ne 0$, this gives the formula. The trace of the matrix is $2a_1 = 0$. A fixed point $S$ satisfies $S(S + a_1) = a_1S + u$, that is, $S^2 = u$, so $S = \vartheta$. In the unattained obstruction $\delta$ is finite, so $\vartheta \notin E$. $\square$

In part 2 the coefficients of the minimal polynomial generate $E(W)$ over $E$, and $h(E(W)) = N$, as part 1 says. For an odd prime $p$ we do not claim a similar description.

The next result says when the twisted pair is new. It uses the classification of Theorem 9.35.4.

**Proposition 9.45.5 (when the twisted pair is new).** Assume (Imm). Let $\wp(\theta) = g$ be a defect step over $N_2$, let $z \in N_2$, and let $(E_z, N_2, W)$ be a frame. Assume that $[g]_{N_2}$ has a representative $a_0 + a_1W + uW^p$ of degree $p$ form with $a_0 = 0$, or with an $E_z$-point. In the second case, replace $W$ by $W'$ as in Lemma 9.45.2. Then at least one of the following holds, and case 3 excludes cases 1 and 2.

1. The class contains a t-coordinate of $N_2$ over $E_z$, and $z$ is a partner. This is case 0 with $\psi \ne 0$, or case (i).
2. The class meets $E_z$, and $z$ is a partner. This is case 0 with $\psi = 0$, or case (ii).
3. The unattained obstruction. Then $D_{E_z}(g) = \chi$, it is not attained, the class contains no $V$ with $N_2 = E_z(V)^h$, and $z$ is not a partner. The pair $(z, s)$ of Lemma 9.45.1 generates $N_2(\theta)$: $N_2(\theta) = h(k(x, z, s))$, and $x_1, \dots, x_m, z, s$ are algebraically independent over $k$.

Case (iii) of Theorem 9.35.4 and the attained obstruction do not occur. Cases 1 and 2 can hold together: in case (i) of Theorem 9.35.4 with $\xi > 0$, and in case 0 with $\psi \ne 0$ and $\xi > 0$, the class contains a t-coordinate and meets $E_z$ (Theorem 9.35.4, last sentence, and Proposition 9.32.3, part 2).

Status: a result of this project from the research notes p13, checked by the referee report on them. We use two repairs of the report: the notes claimed that exactly one case holds, and the report showed that cases 1 and 2 can overlap; and the notes did not prove that case 2 gives a partner, and the report gave the proof below.

This statement is not in Lean.

*Proof.* By Lemma 9.45.2 we may assume $a_0 = 0$. Theorem 9.35.4 lists the cases. If $\delta = \infty$, case 0 gives case 1 when $\psi \ne 0$ and case 2 when $\psi = 0$. Let $\delta$ be finite. Then exactly one of the cases (i) to (iv) holds. Case (i) gives a t-coordinate in the class, and case (ii) gives an element of the class in $E_z$. Since $a_0 = 0$ and $\delta$ is finite, (Sm) holds (Definition 9.35.1, part 3). In case (iii), Lemma 9.35.5, part 3, makes the class ramified. In case (iv) with $\delta$ attained, Lemma 9.35.6 makes it ramified. Both contradict a defect step. Case (iv) with $\delta$ not attained is the unattained obstruction. So at least one of the three cases holds.

Case 1. Lemma 9.43.1 in the frame $(E_z, N_2, W)$ gives the partner $z$.

Case 2. Take $b \in [g]_{N_2} \cap E_z$. The value group of $E_z$ is $\Gamma$, which is not $0$. So there is $b' \in E_z$ with $\nu(b') + \lambda > 0$. Put
$$e = b + \wp(b'W) = F(W), \qquad F = b - b'X + b'^pX^p \in E_z[X].$$
Then $e \in [g]_{N_2}$. The Hasse derivatives of $F$ are $F^{[1]} = -b'$, $F^{[p]} = b'^p$, and $F^{[i]} = 0$ for $1 < i < p$, because $\binom{p}{i} \equiv 0$ modulo $p$. So the only weights are $w_1(F) = \nu(b') + \lambda$ and $w_p(F) = p(\nu(b') + \lambda)$. Since $w_1(F) > 0$, $w_1(F) < w_p(F)$, and $M(F) = \{1\}$. By Lemma 9.26.10, part 2, $e$ is a t-coordinate of $N_2$ over $E_z$ in the class. Lemma 9.43.1 gives the partner $z$.

Case 3. Theorem 9.32.19, part 2, gives $D_{E_z}(g) = \chi$, not attained, and no $V$ in the class with $N_2 = E_z(V)^h$. In particular the class contains no t-coordinate over $E_z$, and Lemma 9.43.1 shows that $z$ is not a partner. Since $D_{E_z}(g) = \chi$ is finite, the class does not meet $E_z$ (Proposition 9.32.3, part 2). So case 3 excludes cases 1 and 2. The pair $(z, s)$ generates $N_2(\theta)$ by Lemma 9.45.1, part 3. Its extra hypotheses hold by the remark after the proof of Lemma 9.45.1.

The overlap. In case (i) with $\xi > 0$ this is the last sentence of Theorem 9.35.4. In case 0 with $\psi \ne 0$ and $\xi > 0$, the class contains a t-coordinate with the distance $\xi > 0$, so $D_{E_z}(g) > 0$. Then $D_{E_z}(g) = \infty$, and the class meets $E_z$ by Proposition 9.32.3, part 2. $\square$

Remark 9.43.16 also shows that a class that meets $E_z$ gives a partner, but it works in Setting H and passes through (Alt1'). The proof of case 2 above needs neither.

So the twisted pair is new exactly in case 3. There it is not of the form $(\theta'', z)$ with $\theta'' \in \theta + N_2$, for any $\theta''$, because $z$ is not a partner. Proposition 9.45.5 is the analogue of Corollary 9.35.7 for the field $E_z$, and it has the same repair: "at least one" in the place of "exactly one".

**Example 9.45.6 (twisted pairs in Theorem 9.32.21).** Take the data of Theorem 9.32.21, so $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $c = x_2^{-2}$, and $B = x_2^{-1}t_1 = v^2$. The values are $\nu(v) = \nu(\tau) = 1 - \sqrt2$, $\nu(t_1) = 2 - \sqrt2$ and $\nu(t_2) = 2 - 2\sqrt2$. The frames are $(N_1, N_2, t_2)$ and $(B_2, N_2, t_1)$ of Lemma 9.32.11, parts 5 and 4. In each step below the representative has no constant term.

- (a) The step $\wp(\theta) = g = Bt_2^2$ in the frame $(N_1, N_2, t_2)$. Here $a_1 = 0$, $u = x_2^{-1}t_1$, $\vartheta = v$, $\lambda = 0$, $\delta = (1 - \sqrt2)/2$, not attained, and $\chi = \xi = 1 - \sqrt2 < 0$. So this is the unattained obstruction. Put $s = \theta/t_2$. Lemma 9.45.1, parts 3 and 4, gives
$$t_2 = \frac{s}{s^2 - x_2^{-1}t_1}, \qquad N_2(\theta) = h(k(x, t_1, s)).$$
By Theorem 9.32.21 (a), (Alt3) with the partner $t_1$ fails.
- (b) The step $\wp(\theta') = g' = (c^2t_2)t_1^2$ in the frame $(B_2, N_2, t_1)$. Here $a_1 = 0$, $u = c^2t_2$, $\vartheta = c\tau$, $\lambda = 1$, $\delta = -2\sqrt2$, not attained, $\chi = 2 - 4\sqrt2 < 0$ and $\xi = 2 - 3\sqrt2 \ge \chi$. Put $s' = \theta'/t_1$. Then
$$t_1 = \frac{s'}{s'^2 - c^2t_2}, \qquad N_2(\theta') = h(k(x, t_2, s')).$$
By Theorem 9.32.21 (b), (Alt3) with the partner $t_2$ fails.
- (c) The step $\wp(\theta'') = g + g' = (x_2^{-1}t_2^2)t_1 + (c^2t_2)t_1^2$ in the frame $(B_2, N_2, t_1)$. Here $a_1 = x_2^{-1}t_2^2$ and $u = c^2t_2$. We have $\nu(a_1) = 4 - 5\sqrt2 \approx -3.071$ and $\nu(c\tau) = 1 - 3\sqrt2 \approx -3.243$. So $\nu(\psi) = 1 - 3\sqrt2$, and $\delta$, $\lambda$, $\chi$ and $\xi$ are as in (b). Put $s'' = \theta''/t_1$. Then
$$t_1 = \frac{s'' + x_2^{-1}t_2^2}{s''^2 - c^2t_2}, \qquad N_2(\theta'') = h(k(x, t_2, s'')).$$
By Theorem 9.32.21 (c), (Alt3) with the partner $t_2$ fails.

Status: a result of this project from the research notes p13, checked by the referee report on them. The report checked the numbers again with exact arithmetic in $\mathbb{Q}(\sqrt2)$. No proof rests on that check.

This statement is not in Lean.

*Proof.* The numbers $\lambda$, $\delta$, $\chi$ and $\xi$ for (a) and (b) are in the proof of Theorem 9.32.21. For (c) only $\nu(\psi)$ changes, and we computed it above. The values $\nu(a_1) = -\sqrt2 + 2(2 - 2\sqrt2)$ and $\nu(c\tau) = -2\sqrt2 + (1 - \sqrt2)$ follow from the values of $x_2$, $t_2$ and $\tau$. In each step the formula for the coordinate is Lemma 9.45.1, part 4, and the field is Lemma 9.45.1, part 3, with $E = N_1 = E_{t_1}$ in (a) and $E = B_2 = E_{t_2}$ in (b) and (c). $\square$

In each step the other standard partner holds (Theorem 9.32.21). So these steps do not refute the widened question. They show that the twisted mechanism occurs in real defect steps, and that it gives a pair $(z, s)$ exactly where the partner $z$ fails.

### Part B. Twisted generators are not t-elements

The descent of Section 9.26 needs more than a generating pair. The clause (t) of (LD) asks that the second generator is a t-element over the base of the first. We show that a twisted generator never is.

**Theorem 9.45.7 (twisted generators are not t-elements).** Let $(E, N, W)$ be a frame with $\lambda = \operatorname{dist}(W, E)$ and $\omega = \nu(W)$. Let $\wp(\theta) = g$ be a defect step over $N$, and put $L' = N(\theta)$. Assume that $[g]_N$ contains $a_1W + uW^p$ with $a_1, u \in E$, in the unattained obstruction. Let $\theta'$ and $s = \theta'/W$ be as in Lemma 9.45.1, put $\psi = \vartheta + a_1$, and put
$$\varepsilon = \frac{\nu(\psi) - (p - 1)\omega}{p}.$$

1. $\nu(s - \vartheta) = \varepsilon$, and $\varepsilon > \delta$. This holds for each of the $p$ choices of $\theta'$.
2. $\operatorname{dist}(s, E) = \delta$, and it is not attained. The element $s$ fails the algebraic point test over $E$ with $\alpha = \vartheta$, so it is not a t-element over $E$.
3. $L'$ has no t-coordinate over $E$. If $E = E_z$ for some $z \in N$, then no $s_2 \in L'$ with $L' = h(k(x, z, s_2))$ is a t-element over $E_z$.
4. Let $E = E_z$ for some $z \in N$, let $n_0 \ge 1$ be prime to $p$, and let $y$ be as in the Setting. Then $E(y) = h(k(y, z))$. The distances $\operatorname{dist}(\vartheta, E(y))$ and $\operatorname{dist}(s, E(y))$ are equal to $\delta$ and not attained, and $s$ is not a t-element over $h(k(y, z))$. The extension $L'(y)/E(y)$ is immediate, and $L'(y)$ has no t-coordinate over $h(k(y, z))$. So no $s_2$ with $L'(y) = h(k(y, z, s_2))$ is a t-element over $h(k(y, z))$. The same holds for every $s_1$ with $h(k(y, s_1)) = h(k(y, z))$ in the place of $z$.

Status: a result of this project from the research notes p13, checked by the referee report on them. We use the repair of the report on part 4: the notes assumed that $L'(y)/E(y)$ is immediate, and the report showed that this follows from Lemma 4.5.4. We also use its remark that only the base $h(k(y, z))$ enters.

This statement is not in Lean.

*Proof.* (1) Put $\eta = s - \vartheta$. In characteristic $p$, $s^p - u = s^p - \vartheta^p = \eta^p$, and $s + a_1 = \eta + \psi$. So Lemma 9.45.1, part 1, reads
$$W^{p - 1}\eta^p - \eta = \psi.$$
We collect four facts.

- $\psi \ne 0$, because $\delta$ is finite, so $\vartheta \notin E$, while $-a_1 \in E$.
- $\nu(\psi) = \nu(\vartheta - (-a_1)) < \delta$, because $-a_1 \in E$ and $\delta$ is not attained.
- $\omega < \lambda$, by Lemma 9.38.1, part 1.
- So $\nu(\psi) + \omega < \delta + \lambda = \chi/p < 0$.

Since $\psi \ne 0$, also $\eta \ne 0$. In the sum $W^{p - 1}\eta^p - \eta - \psi = 0$ the three terms have the values $(p - 1)\omega + p\nu(\eta)$, $\nu(\eta)$ and $\nu(\psi)$. The minimum of the three values is attained at least twice. There are three possible pairs.

- $(p - 1)\omega + p\nu(\eta) = \nu(\eta) \le \nu(\psi)$. Then $\nu(\eta) = -\omega$, and $-\omega \le \nu(\psi)$ contradicts $\nu(\psi) + \omega < 0$.
- $\nu(\eta) = \nu(\psi) \le (p - 1)\omega + p\nu(\eta)$. Then $0 \le (p - 1)(\omega + \nu(\psi))$, a contradiction.
- $(p - 1)\omega + p\nu(\eta) = \nu(\psi) \le \nu(\eta)$. Then $\nu(\eta) = \varepsilon$.

So $\nu(\eta) = \varepsilon$. The argument uses only the equation, so it holds for each choice of $\theta'$. Finally
$$\nu(\psi) = \xi - \lambda \ge \chi - \lambda = p\delta + (p - 1)\lambda > p\delta + (p - 1)\omega,$$
so $p\varepsilon = \nu(\psi) - (p - 1)\omega > p\delta$, and $\varepsilon > \delta$.

(2) Let $b \in E$. Then $\nu(\vartheta - b) < \delta < \varepsilon = \nu(s - \vartheta)$, so $\nu(s - b) = \nu(\vartheta - b)$. Hence $\operatorname{dist}(s, E) = \operatorname{dist}(\vartheta, E) = \delta$, and it is not attained. The element $\vartheta$ is algebraic over $E$, and $\nu(s - \vartheta) > \operatorname{dist}(s, E)$. So $s$ fails the algebraic point test (Definition 9.26.2, part 3). By Lemma 9.6.1, as recalled after Definition 9.26.2, $s$ is not a t-element over $E$.

(3) The extension $L'/N$ is immediate, because it is a defect step, and $N/E$ is immediate. So $L'/E$ is immediate, and $L'$ is henselian. Assume that $V$ is a t-coordinate of $L'$ over $E$. Then $(E, L', V)$ is a frame. By Lemma 9.32.2, part 1, every element of $L'$ with a finite distance to $E$ is a t-element over $E$. The element $s \in L'$ has the finite distance $\delta$, and this contradicts part 2. For the second claim, let $s_2 \in L'$ with $L' = h(k(x, z, s_2))$. By Lemma 3.52.1, part 1, applied in both directions, $E_z(s_2)^h = h(k(x, z, s_2)) = L'$. If $s_2$ were a t-element over $E_z$, it would be a t-coordinate of $L'$ over $E_z$ (Definition 9.26.2, part 2).

(4) The field $E(y)$ is finite over $E$, so it is henselian. It contains $k(y, z)$, so it contains $h(k(y, z))$. Conversely $h(k(y, z))$ is henselian and contains $k(x, z)$, because $x_i = y_i^{n_0}$. So it contains $E_z = E$, and also $y$, hence $E(y)$. So $E(y) = h(k(y, z))$.

Next we compute $\operatorname{dist}(\vartheta, E(y))$. By Lemma 4.5.4, $E(y)/E$ is Galois, and its group $G$ has the order $n_0^m$, which is prime to $p$. For each $\sigma \in G$ choose an automorphism $\tilde\sigma$ of $\tilde\Omega$ over $E$ that extends $\sigma$. The field $E$ is henselian, so $\nu \circ \tilde\sigma = \nu$. Each $\tilde\sigma$ fixes $\vartheta$, the only $p$-th root of $u$. Let $b' \in E(y)$, and put
$$b = \frac{1}{|G|}\sum_{\sigma \in G}\sigma(b').$$
This element is fixed by $G$, so $b \in E$. Then $\vartheta - b = |G|^{-1}\sum_{\sigma}\tilde\sigma(\vartheta - b')$, and $|G|$ is a unit of value $0$. So $\nu(\vartheta - b) \ge \nu(\vartheta - b')$. Since $\nu(\vartheta - b) < \delta$, also $\nu(\vartheta - b') < \delta$. Since $E \subseteq E(y)$, we get $\operatorname{dist}(\vartheta, E(y)) = \delta$, not attained. The number $\varepsilon = \nu(s - \vartheta)$ does not depend on the base. So the argument of part 2 gives $\operatorname{dist}(s, E(y)) = \delta$, not attained, and $s$ fails the algebraic point test over $E(y)$.

The fields $E$ and $L'$ are henselian, contain $h(K_0)$, and have the value group $\Gamma$ and the residue field $k$, because $L'/E$ is immediate. By Lemma 4.5.4, $E(y)$ and $L'(y)$ both have the value group $\Gamma'$ and the residue field $k$. So $L'(y)/E(y)$ is immediate. The proof of Lemma 9.32.2, part 1, uses Lemma 9.26.10, part 1, the fact (D-close) of Section 9.32, Proposition 9.26.6 and Lemma 9.6.1. Lemma 9.26.10, part 1, needs only a henselian base, a henselian immediate extension and a t-coordinate, and the other three facts hold over any subfield. None of them uses the value group. So the argument of part 3 works for $E(y)$ and $L'(y)$: a t-coordinate of $L'(y)$ over $E(y)$ would make $s$ a t-element over $E(y)$. The claim on $s_2$ follows as in part 3. Only the field $h(k(y, z))$ enters the argument, so $z$ may be replaced by any $s_1$ with $h(k(y, s_1)) = h(k(y, z))$. $\square$

The root values have a picture. The Newton polygon of $W^{p - 1}X^p - X - \psi$ has the points $(0, \nu(\psi))$, $(1, 0)$ and $(p, (p - 1)\omega)$. The condition $\nu(\psi) + \omega < 0$ says that the middle point lies above the segment between the outer points. So the polygon is one segment of the slope $-\varepsilon$, and all $p$ roots have the value $\varepsilon$ (Exercise 4).

**Example 9.45.8 (the root values in Theorem 9.32.21).** In Example 9.45.6 the numbers of Theorem 9.45.7 are these.

| Step | $\omega$ | $\nu(\psi)$ | $\nu(\psi) + \omega$ | $\varepsilon$ | $\delta$ |
|---|---|---|---|---|---|
| (a) | $2 - 2\sqrt2$ | $1 - \sqrt2$ | $3 - 3\sqrt2$ | $(\sqrt2 - 1)/2 \approx 0.207$ | $(1 - \sqrt2)/2 \approx -0.207$ |
| (b), (c) | $2 - \sqrt2$ | $1 - 3\sqrt2$ | $3 - 4\sqrt2$ | $-(1 + 2\sqrt2)/2 \approx -1.914$ | $-2\sqrt2 \approx -2.828$ |

So $N_2(\theta)$ in (a) has no t-coordinate over $N_1$, and $N_2(\theta')$ and $N_2(\theta'')$ in (b) and (c) have none over $B_2$. The partners that exist in these steps use the other standard base.

The Hahn data of Lemma 9.32.20 give a second computation of $\varepsilon$. In characteristic $2$, $y^2 = \wp(y) + y$. In (a), $g = \wp(vt_2) + vt_2$, so $\zeta = \theta - vt_2$ satisfies $\wp(\zeta) = vt_2$. Since $\nu(vt_2) = 3 - 3\sqrt2 < 0$, $\nu(\zeta) = (3 - 3\sqrt2)/2$. Then $s - v = \zeta/t_2$ has the value $(3 - 3\sqrt2)/2 - (2 - 2\sqrt2) = (\sqrt2 - 1)/2$. In (b), $s' - c\tau = \zeta'/t_1$ with $\wp(\zeta') = c\tau t_1$, and its value is $(3 - 4\sqrt2)/2 - (2 - \sqrt2) = -(1 + 2\sqrt2)/2$. In (c), $s'' - c\tau = vt_2/t_1 + \zeta''/t_1$ with $\wp(\zeta'') = vt_2 + c\tau t_1$. The two terms have the values $1 - 2\sqrt2 \approx -1.828$ and $-(1 + 2\sqrt2)/2 \approx -1.914$, so the sum has the second value. All three agree with the table.

Status: a computation of this project from the research notes p13, checked by the referee report on them. The second computation is from the report. The report checked the numbers with exact arithmetic in $\mathbb{Q}(\sqrt2)$, and no proof rests on that check.

This statement is not in Lean.

We now draw the consequence for (LD). The chain of Remark 9.43.19 lives over $k(y)$. We read frames there as in Lemma 9.28.31, with $k(y)$ in the place of $k(x)$. So a *frame over $k(y)$* is a triple $(E', L, W)$ with $E'$ henselian, $h(k(y)) \subseteq E' \subseteq L$, $L$ henselian and immediate over $E'$, and $W$ a t-coordinate of $L$ over $E'$. Representatives of degree $p$ form, $E'$-points and the unattained obstruction are defined as before. The proofs of Lemma 9.45.2, part 1, and of Theorem 9.45.7, parts 1 to 3, use only these properties, not the value group. So they hold for frames over $k(y)$.

**Corollary 9.45.9 (twisted pairs and the lifted descent hypothesis).** Let $L_0 \subseteq \dots \subseteq L_n = L_s(y)$ be the chain of Remark 9.43.19, with $n \ge 1$ and the last step $L_n = L_{n - 1}(\theta_{n - 1})$, where $\wp(\theta_{n - 1}) = g_{n - 1}$ is a defect step over $L_{n - 1}$. Let $s_1 \in L_{n - 1}$, put $E' = h(k(y, s_1))$, and let $(E', L_{n - 1}, W)$ be a frame over $k(y)$. Assume that $[g_{n - 1}]_{L_{n - 1}}$ has a representative of degree $p$ form in this frame in the unattained obstruction, with $a_0 = 0$ or with an $E'$-point. Then no $s_2$ with $L_n = h(k(y, s_1, s_2))$ satisfies (t). The same holds for each $s'_1$ with $h(k(y, s'_1)) = E'$ in the place of $s_1$.

So a pair $(s_1, s_2)$ for (LD) needs a first generator whose base $h(k(y, s_1))$ carries no representative of the class of the last step of degree $p$ form in the unattained obstruction with $a_0 = 0$ or with an $E'$-point. Examples of such bases are a base over which the frame supremum is attained or infinite, a base over which the class has a representative of degree $p$ form of another kind, and a base over which the class has no representative of degree $p$ form. This list is not complete. The bases over which every representative in the unattained obstruction has $a_0 \ne 0$ and no $E'$-point are not excluded.

Status: a result of this project from the research notes p13, checked by the referee report on them. We use the repair of the report: the notes listed four kinds of good bases, and the report replaced the list by the plain contrapositive above, with the case $a_0 \ne 0$ without an $E'$-point named as not excluded.

This statement is not in Lean.

*Proof.* By Lemma 9.45.2, part 1, read over $k(y)$, we may assume $a_0 = 0$. The extension $L_n/L_{n - 1}$ is immediate, because it is a defect step. Theorem 9.45.7, part 3, read over $k(y)$, shows that $L_n$ has no t-coordinate over $E'$. Let $s_2$ satisfy $L_n = h(k(y, s_1, s_2))$. By Lemma 3.52.1, part 1, applied in both directions, $E'(s_2)^h = h(k(y, s_1, s_2)) = L_n$. The extension $L_n/E'$ is immediate, because $L_{n - 1}/E'$ and $L_n/L_{n - 1}$ are immediate. If $s_2$ were a t-element over $E'$, it would be a t-coordinate of $L_n$ over $E'$. So (t) fails. Only $E'$ enters, so $s_1$ may be replaced by $s'_1$. $\square$

If the last step comes from a step at the level of $k(x)$, with $L' = N(\theta)$ and a frame $(E_z, N, W)$ as in Theorem 9.45.7, then $E' = h(k(y, z)) = E_z(y)$, and the conclusion is part 4 of that theorem.

**Remark 9.45.10 (the twisted pair and the chain).**

1. In the unattained obstruction the twisted pair $(z, s)$ is not independent over $h(K_0)$, in either order. By Theorem 9.45.7, part 2, $s$ is not a t-element over $E_z$, so the second condition of Definition 9.28.38 fails for $(z, s)$. If $(s, z)$ were independent, Lemma 9.28.39 would make $(z, s)$ independent.
2. By Theorem 9.45.7, part 3, no generating pair of $L' = N_2(\theta)$ with the first generator $z$ has a second generator that is a t-element over $E_z$. So at the next step, with $L'$ in the role of $N_2$, there is no frame over $E_z$, and the tools of frames and of the gap lemma cannot use $z$ as a generator of $L'$.
3. The twisted mechanism keeps $L_{i + 1}$ henselian rational over $k(y)$ at a step where the partner $z$ fails. This is the condition for asking the widened question at the step $i + 1$ (Definition 9.28.26, Theorem 9.28.27 and Lemma 9.28.31; Remark 9.43.19, item 5). We do not show that a usable generating pair of $L_{i + 1}$ exists.
4. Remark 9.43.19, item 6, lists two mechanisms that give generating pairs of the form (b). Lemma 9.45.1 is a third mechanism, and in case 3 of Proposition 9.45.5 its pair is not of the form (b) with the generator $z$. It keeps the old generator $z \in L_i$, so it does not touch item 7 of that remark, on pairs in which both generators are new. By Theorem 9.45.7 it never gives the clause (t) of (LD) with $s_1 = z$.

Status: a remark of this project from the research notes p13, checked by the referee report on them. We use the repair of the report: the notes said that twisted pairs keep the chain henselian rational "which matters at later steps", and the report asked for the qualification in items 2 and 3.

This statement is not in Lean.

### Part C. Twisted pairs in (D-aa) and (D-33)

The new twisted pairs need the unattained obstruction. This is a strong condition on the frame supremum, and the balanced configurations of Section 9.40 do not allow it over the standard bases.

**Proposition 9.45.11 (a new twisted pair needs a low class supremum).** Assume (Imm). Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $(E, N_2, W)$ be a frame.

1. Assume that $[g]_{N_2}$ has a representative of degree $p$ form in the unattained obstruction, with the number $\chi_E$. Then $D_E(g) = \chi_E < 0$, it is not attained, and $s_g \le \chi_E$.
2. If $s_g = 0$, then $[g]_{N_2}$ has no representative of degree $p$ form in the unattained obstruction, in any frame $(E, N_2, W)$. In particular, in (D-33) the case 3 of Proposition 9.45.5 never occurs, for any $z$ with a frame over $E_z$.

Status: a result of this project from the research notes p13, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Theorem 9.32.19, part 2, gives $\operatorname{dist}(e, E) < \chi_E$ for every $e \in [g]_{N_2}$, and $D_E(g) = \chi_E$, not attained. For each $e$, $\nu(e) = \nu(e - 0) \le \operatorname{dist}(e, E)$, because $0 \in E$. So $\nu(e) < \chi_E$, and $s_g \le \chi_E < 0$.

(2) Part 1 would give $0 = s_g \le \chi_E < 0$. In (D-33), $s_g = 0$ by Proposition 9.40.13, part 1. $\square$

In Theorem 9.32.21 the bound holds: $s_g = 5 - 5\sqrt2 \le 1 - \sqrt2$ in (a), and the class supremum $4 - 6\sqrt2$ is at most $2 - 4\sqrt2$ in (b) and (c). At a near point $b$ the class supremum is exactly $p(\delta + \nu(W - b))$ (Theorem 9.56.10, part 1), and in Theorem 9.32.21 this gives the values above.

**Corollary 9.45.12 (no twisted pair over the standard bases in (D-aa)).** Assume (D-aa). Let $E \in \{B_2, N_1\}$, let $W$ be a t-coordinate of $N_2$ over $E$, and let $a_0 + a_1W + uW^p$ be a representative of $[g]_{N_2}$ of degree $p$ form in the frame $(E, N_2, W)$. Put $a_0(b) = a_0 + a_1b + ub^p$ for $b \in E$.

1. For every $b \in E$, $a_0(b) \notin \wp(E)$. So the representative has no $E$-point, and $a_0 \ne 0$.
2. For every $b \in E$, $\nu(a_0(b)) < 0$.
3. So Lemma 9.45.1, with Lemma 9.45.2, gives no twisted pair over $B_2$ or over $N_1$.

Status: a result of this project from the research notes p13, checked by the referee report on them. We use the repairs of the report: part 1 is now a consequence of Corollary 9.43.5, part 1, and the route through Proposition 9.45.5 is the second proof; and part 2 has the strict inequality.

This statement is not in Lean.

*Proof.* (1) Let $b \in E$. By Lemma 9.26.7, part 2, $W - b$ is a t-element over $E$, and $E(W - b)^h = N_2$. So $W - b$ is a t-coordinate of $N_2$ over $E$. As in the proof of Lemma 9.45.2, the class contains
$$a_0(b) + a_1(W - b) + u(W - b)^p,$$
a representative of degree $p$ form in the frame $(E, N_2, W - b)$. By Corollary 9.43.5, part 1, it is in case $(\beta)$. So $[a_0(b)]_E$ is ramified (Definition 9.43.3), and a ramified class is not trivial. So $a_0(b) \notin \wp(E)$. With $b = 0$ and $c = 0$ this excludes $a_0 = 0$.

A second proof. Assume that $(b, c)$ is an $E$-point. By Lemma 9.45.2 the class contains $a_1W' + uW'^p$ with $W' = W - b$. The hypotheses of (D-aa) include (SHI), so (Imm) holds. Apply Proposition 9.45.5 in the frame $(E, N_2, W')$, with $z = t_2$ if $E = B_2$ and $z = t_1$ if $E = N_1$. Case 1 gives a standard partner, which fails in (D-aa) (Proposition 9.40.12, part 1). Case 2 gives $D_E(g) = \infty$ (Proposition 9.32.3, part 2), but $D_E(g) = s_g$ is finite (Proposition 9.40.12, part 2). Case 3 makes $D_E(g)$ not attained, but $D_{B_2}(g)$ and $D_{N_1}(g)$ are attained in (D-aa) (Proposition 9.40.12, part 2). So no case holds, a contradiction.

(2) The field $E$ is henselian, contains $K_0$, and has the value group $\Gamma$ and the residue field $k$. By Lemma 9.28.1, part 1, an element of $E$ of value at least $0$ lies in $\wp(E)$. Part 1 excludes this.

(3) Lemma 9.45.1 needs a representative without a constant term, and Lemma 9.45.2 needs an $E$-point. Part 1 excludes both. $\square$

Part 2 is a constraint for anyone who tries to build a step in (D-aa): every representative of degree $p$ form over $B_2$ or $N_1$ has a negative value at every point $b$ of the base.

Over a base $E_z$ with an independent complement the value arithmetic allows the unattained obstruction.

**Proposition 9.45.13 (twisted pairs over a base with an independent complement in (D-aa)).** Assume (D-aa). Let $z \in N_2$ have the independent complement $t_k$, with $k \in \{1, 2\}$. Let $(E_z, N_2, W)$ be a frame in which $[g]_{N_2}$ has a representative of degree $p$ form in the unattained obstruction, with the numbers $\delta_E$, $\lambda_E$ and $\chi_E$.

1. $D_{E_z}(g) = s_g = \chi_E = \chi_1 = \chi_2$, and $\lambda_E \in \mathcal{C}(E_z) = \lambda_k + \Gamma$.
2. $p\delta_E \in \Gamma$.

Status: a result of this project from the research notes p13, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The standard partner $t_k$ fails (Proposition 9.40.12, part 1). So Proposition 9.43.7, part 2, with $w = t_k$ gives $D_{E_z}(g) = s_g$. Theorem 9.32.19, part 2, gives $D_{E_z}(g) = \chi_E$. Proposition 9.40.12, part 2, gives $s_g = \chi_1 = \chi_2$. By the Setting of Section 9.43, $(E_z, N_2, t_k)$ is a frame. The condition (H) of Definition 9.28.38 for the pair $(z, t_k)$ gives $\operatorname{dist}(t_k, E_z) = \operatorname{dist}(t_k, h(K_0)) = \lambda_k$. So $\mathcal{C}(E_z) = \lambda_k + \Gamma$, and $\lambda_E = \operatorname{dist}(W, E_z)$ lies in it (Definition 9.43.2 and Lemma 9.40.5).

(2) By part 1, $p\delta_E = s_g - p\lambda_E$. By Proposition 9.40.12, parts 2 and 3, $s_g = p\delta_k + p\lambda_k$ with $p\delta_k \in \Gamma$. So $p\delta_E = p\delta_k + p(\lambda_k - \lambda_E)$, and $\lambda_k - \lambda_E \in \Gamma$ by part 1. Hence $p\delta_E \in \Gamma$. $\square$

Observation. Parts 1 and 2 give no contradiction. Proposition 9.56.13 adds the constraint $p\delta_E \in \Gamma \setminus p\Gamma$. For an attained distance, Lemma 9.38.1, part 2, gives $\delta \notin \Gamma$ and $p\delta \in \Gamma \setminus p\Gamma$. For a distance that is not attained the handbook has no such statement. An unattained $\delta$ with $p\delta \in \Gamma$ does occur: in Example 9.45.6 (b), $\delta = -2\sqrt2$. The coset test of Proposition 9.43.7, part 3, and Corollary 9.43.9, part 1, also does not apply here. It needs $z$ to be a partner, and in the unattained obstruction $z$ is not one (Proposition 9.45.5, case 3). So the test is absent for a structural reason. Such twisted pairs do not occur in (D-aa): the representative has no near point (Corollary 9.56.12).

### Part D. The gap lemma without (H)

The gap lemma, Theorem 9.40.3, part 2, needs the independence of $(t_1, t_2)$. Its proof uses the independence at one place: the weights of the normalized polynomial $f_1$ over $h(K_0)$ and over $B_2$ are the same, because $\operatorname{dist}(t_1, B_2) = \operatorname{dist}(t_1, h(K_0))$. Without (H) the weights over $B_2$ are larger, and the difference grows with the index. The index $1$ stays dominant, and the proof goes through with a loss in the threshold.

For a henselian field $E \subseteq N_2$ and $g \in N_2$ we write $D_E(g) = \sup_{e \in [g]_{N_2}}\operatorname{dist}(e, E)$, as in Definition 9.32.1, part 3. The formula makes sense also when no frame over $E$ is known. For $P \in B_2[X]$ we write $w'_i(P)$, $M'(P)$ and $\mu'_P$ for the weights, the dominant set and the minimum in the frame $(B_2, N_2, t_1)$, with $\lambda'_1 = \operatorname{dist}(t_1, B_2)$, as in Definition 9.32.1, part 2. For $f \in h(K_0)[X]$ we write $w_i(f)$, $M(f)$ and $\mu_f$ for the weights over $h(K_0)$ at $t_1$, with $\lambda_1^0 = \operatorname{dist}(t_1, h(K_0))$. A normalization of a defect class $[A]_{N_1}$ is as in the paragraph before Lemma 9.28.42, with $\lambda_1^0$ in the place of $\lambda_1$, and $\mu_A = w_1(f_1)$.

**Theorem 9.45.14 (the gap lemma at the loss $\Delta$).** Assume (Imm), and assume that $(B_2, N_2, t_1)$ is a frame. Put $\lambda_1^0 = \operatorname{dist}(t_1, h(K_0))$, $\lambda'_1 = \operatorname{dist}(t_1, B_2)$ and $\Delta = \lambda'_1 - \lambda_1^0$. Let $\wp(\theta) = g$ be a defect step over $N_2$ with the class supremum $s_g$.

0. $\lambda_1^0 \le \lambda'_1 < \infty$, so $\Delta$ is a real number and $\Delta \ge 0$. The element $t_1$ is a coordinate of $N_1$ over $h(K_0)$.
1. Let $D_{N_1}(g) > s_g + \Delta$. Then there is $A \in N_1$ such that $[A]_{N_1}$ is a defect class with the supremum $s_A \le s_g$ and, for a normalization, $\mu_A \le s_A$. The class $[g]_{N_2}$ contains $F(t_1)$ with $F \in B_2[X]$, $M'(F) = \{1\}$ and $\mu'_F = \mu_A + \Delta \le s_g + \Delta$. So $F(t_1)$ is a t-coordinate of $N_2$ over $B_2$, and (Alt3) holds with the partner $t_2$.
2. Let $z, w \in N_2$ with $N_2 = h(k(x, z, w))$, and assume that $(E_w, N_2, z)$ is a frame. Put $d_z = \operatorname{dist}(z, h(K_0))$ and $\Delta_z = \operatorname{dist}(z, E_w) - d_z$. If $D_{E_z}(g) > s_g + \Delta_z$, then $[g]_{N_2}$ contains a t-coordinate of $N_2$ over $E_w$, and $w$ is a partner.
3. If $(t_1, t_2)$ is independent over $h(K_0)$, then $\Delta = 0$, and part 1 is Theorem 9.40.3, part 2.

Status: a result of this project from the research notes p13, checked by the referee report on them. We use the repairs of the report: the finiteness of $\lambda_1^0$ and the coordinate property of $t_1$ are not hypotheses but follow (part 0), and part 3 says "independent" where the notes said "(H)".

This statement is not in Lean.

*Proof.* (0) Since $h(K_0) \subseteq B_2$, $\lambda_1^0 \le \lambda'_1$, and $\lambda'_1 < \infty$ because $t_1$ is a t-element over $B_2$. The element $t_1$ is transcendental over $B_2$ (the remark after Definition 9.26.2), so it is transcendental over $h(K_0)$. By (Imm), $N_1/h(K_0)$ is immediate, and $N_1 = h(h(K_0)(t_1))$. So $t_1$ is a coordinate of $N_1$ over $h(K_0)$ in the sense of Section 4.5.

(1) Steps 1 and 2. Since $D_{N_1}(g) > s_g + \Delta$, some $e \in [g]_{N_2}$ has $\operatorname{dist}(e, N_1) > s_g + \Delta$. So there is $b \in N_1$ with $\nu(e - b) > s_g + \Delta$. Write $e = g - \wp(c_1)$ with $c_1 \in N_2$, and put $A = b$ and $Y = e - b$. Then $e = A + Y$ with $A \in N_1$ and $\nu(Y) > s_g + \Delta \ge s_g$. Steps 1 and 2 of the proof of Theorem 9.40.3, part 2, use only $\nu(Y) > s_g$, (Imm) and Lemma 9.28.1 over $N_1$ and over $N_2$. They give: $[A]_{N_1}$ is a defect class with the supremum $s_A \le s_g$.

Step 3, the normalization. By part 0, Proposition 4.5.12 applies with the base $h(K_0)$, the coordinate $t_1$ and $L = N_1$. As in the paragraph before Lemma 9.28.42, it gives a normalization $(c_0, f_1)$: $c_0 \in N_1$ and $f_1 \in h(K_0)[X]$ with $A - \wp(c_0) = f_1(t_1)$ and $M(f_1) = \{1\}$, and $\mu_A = w_1(f_1)$. The proof of Lemma 9.28.42 uses only $h(K_0)$, $N_1$ and the coordinate $t_1$. So parts 2 and 3 of that lemma give $\mu_A \le 0$ and $\mu_A \le s_A \le s_g$.

Step 4, the shift of the weights. The number $\beta_i(f_1) = \nu(f_1^{[i]}(t_1))$ does not depend on the base. So, for $f_1$ read as an element of $B_2[X]$,
$$w'_i(f_1) = \beta_i(f_1) + i\lambda'_1 = w_i(f_1) + i\Delta.$$
Hence $w'_1(f_1) = \mu_A + \Delta$. For $i \ge 2$ with $f_1^{[i]} \ne 0$, $w'_i(f_1) > \mu_A + i\Delta \ge \mu_A + \Delta$, because $M(f_1) = \{1\}$ and $\Delta \ge 0$. So $M'(f_1) = \{1\}$ and $\mu'_{f_1} = \mu_A + \Delta$.

Step 5, the polynomial $F$. Fix a real number $\Lambda > \max(0, \mu_A + \Delta)$. Lemma 9.26.10, part 1 (Lemma 4.5.8 over $B_2$), in the frame $(B_2, N_2, t_1)$ gives $F_Y \in B_2[X]$ with $\nu(Y - F_Y(t_1)) > \Lambda$. For $b'' \in B_2$, $\nu(F_Y(t_1) - b'') \ge \min(\nu(Y - b''), \nu(Y - F_Y(t_1)))$. So
$$\operatorname{dist}(F_Y(t_1), B_2) \ge \min\big(\operatorname{dist}(Y, B_2), \Lambda\big) > \mu_A + \Delta,$$
because $\operatorname{dist}(Y, B_2) \ge \nu(Y) > s_g + \Delta \ge \mu_A + \Delta$. If $F_Y$ is not constant, Proposition 9.26.6 over $B_2$ gives $\mu'_{F_Y} = \operatorname{dist}(F_Y(t_1), B_2) > \mu_A + \Delta$, so $w'_i(F_Y) > \mu_A + \Delta$ for each $i \ge 1$. If $F_Y$ is constant, each $w'_i(F_Y)$ is $\infty$. Put $F = f_1 + F_Y \in B_2[X]$. At the index $1$ the two summands have different values, so $w'_1(F) = \mu_A + \Delta$. At an index $i \ge 2$, $w'_i(F) \ge \min(w'_i(f_1), w'_i(F_Y)) > \mu_A + \Delta$. So $F$ is not constant, $M'(F) = \{1\}$ and $\mu'_F = \mu_A + \Delta$.

Step 6, the class. We have
$$g - \wp(c_1) - \wp(c_0) = f_1(t_1) + Y = F(t_1) + \big(Y - F_Y(t_1)\big).$$
The last term has a positive value, so it lies in $\wp(N_2)$ by Lemma 4.2.19. So $F(t_1) \in [g]_{N_2}$. By Lemma 9.26.10, part 2 (Lemma 4.5.10 over $B_2$), $F(t_1)$ is a t-coordinate of $N_2$ over $B_2$, as in the proof of Proposition 9.28.44, part 1. By Lemma 9.32.2, part 4, with $z = t_2$ and $B_{t_2} = B_2$, (Alt3) holds with the partner $t_2$.

(2) Use the proof of part 1 with $z$, $w$, $E_z$ and $E_w$ in the place of $t_1$, $t_2$, $N_1$ and $B_2$. The inputs are these. By (Imm), $E_z$ and $E_w$ are henselian with the value group $\Gamma$ and the residue field $k$, so Lemma 9.28.1 applies over $E_z$ and $N_2$. As in part 0, $d_z \le \operatorname{dist}(z, E_w) < \infty$, and $z$ is a coordinate of $E_z$ over $h(K_0)$, so Proposition 4.5.12 applies with the coordinate $z$. The proof of Lemma 9.28.42 works for $z$ and $E_z$. Steps 4 to 6 use the frame $(E_w, N_2, z)$. The result is a t-coordinate of $N_2$ over $E_w$ in the class, and Lemma 9.43.1 in the frame $(E_w, N_2, z)$ shows that $w$ is a partner.

(3) By Lemma 9.28.39, part 2, $t_1$ is a t-element over $B_2$ with $\operatorname{dist}(t_1, B_2) = \operatorname{dist}(t_1, h(K_0))$. So $\Delta = 0$. Under (Ind), $(B_2, N_2, t_1)$ is the frame $\mathcal{F}_1$, and part 1 states Theorem 9.40.3, part 2. $\square$

The proof cannot lower the threshold $s_g + \Delta$. Step 5 needs every weight of $F_Y$ above $w'_1(f_1) = \mu_A + \Delta$, and the only bound on these weights comes from $\nu(Y)$. So a gap $0 < D_{N_1}(g) - s_g \le \Delta$ is not covered. Theorem 9.54.1 lowers it to $s_g$, at the price of the alternative $D_{B_2}(g) > s_g$.

**Corollary 9.45.15 (the dependent candidates in (D-aa)).** Assume (D-aa). Let $W$ be a t-coordinate of $N_2$ over $B_2$, and put $d_W = \operatorname{dist}(W, h(K_0))$ and $\Delta_W = \operatorname{dist}(W, B_2) - d_W$. Then $0 \le \Delta_W < \infty$ and
$$s_g \le D_{E_W}(g) \le s_g + \Delta_W.$$
The same holds for a t-coordinate $W$ of $N_2$ over $N_1$, with $\Delta_W = \operatorname{dist}(W, N_1) - d_W$. In particular, let $v \in B_2$ with $d = \operatorname{dist}(v, h(K_0)) < \lambda_1$, and put $W_v = t_1 - v$. Then
$$s_g \le D_{E_{W_v}}(g) \le s_g + \lambda_1 - d.$$

Status: a result of this project from the research notes p13, checked by the referee report on them. We use the repair of the report: three hypotheses of the notes follow from the others, so the corollary holds for every t-coordinate over $B_2$.

This statement is not in Lean.

*Proof.* The hypotheses of (D-aa) include (SHI), so (Imm) holds. Since $h(K_0) \subseteq B_2$, $d_W \le \operatorname{dist}(W, B_2) < \infty$, so $0 \le \Delta_W < \infty$. By Lemma 3.52.1, part 1, $N_2 = B_2(W)^h = h(k(x, t_2, W))$. So $(W, t_2)$ generates $N_2$, and $(E_{t_2}, N_2, W) = (B_2, N_2, W)$ is a frame. If $D_{E_W}(g) > s_g + \Delta_W$, Theorem 9.45.14, part 2, with $(z, w) = (W, t_2)$ shows that $t_2$ is a partner. This contradicts Proposition 9.40.12, part 1. The lower bound holds because $\nu(e) = \nu(e - 0) \le \operatorname{dist}(e, E_W)$ for each $e$ in the class, as in the proof of Theorem 9.40.3, part 1. Over $N_1$ the proof is the same with $(z, w) = (W, t_1)$.

For $W_v$, Lemma 9.42.10, part 1, shows that $W_v$ is a t-coordinate of $N_2$ over $B_2$. Corollary 9.43.9, part 3, gives $\operatorname{dist}(W_v, h(K_0)) = d$ and $\operatorname{dist}(W_v, B_2) = \lambda_1$. So $\Delta_{W_v} = \lambda_1 - d$. $\square$

The corollary bounds the frame supremum over $E_{W_v}$, but it does not decide whether $W_v$ is a partner. By Lemma 9.43.1, that needs a frame over $E_{W_v}$ and a t-coordinate over $E_{W_v}$ in the class, and we know neither. The case $\operatorname{dist}(v, h(K_0)) = \lambda_1$ is not covered by the second display. Corollary 9.54.3 sharpens the bound to $D_{E_W}(g) = s_g$, and Proposition 9.54.5 decides the case $\lambda_1$.

The loss $\Delta$ can be large.

**Example 9.45.16 ($\Delta$ can be at least $p$).** Take the data of Theorem 9.28.23 and the pair $(t_1, t'_2)$ with $t'_2 = t_1 + t_2$ of Example 9.28.40. It generates $N_2$. Put $B'_2 = h(k(x, t'_2))$. By Example 9.28.40, $\operatorname{dist}(t_1, B'_2) \ge \nu(t_1 - t'_2) = \nu(t_2) = 0$ and $\operatorname{dist}(t_1, h(K_0)) = \lambda_1 = -p$. So the loss of Theorem 9.45.14, part 2, for $(z, w) = (t_1, t'_2)$ is $\Delta_{t_1} = \operatorname{dist}(t_1, B'_2) + p \ge p$. Assume (Imm), as Theorem 9.45.14 does. The pair $(t_1, t_2)$ is independent over $h(K_0)$ (Theorem 9.28.41, part 1, with $n_0 = 1$), so $t_2$ is a t-element over $N_1$, and $(N_1, N_2, t_2)$ is a frame. By Proposition 9.32.3, part 2, a finite $D_{N_1}(g)$ is at most $0$. So, when $s_g > -p$, the hypothesis $D_{N_1}(g) > s_g + \Delta_{t_1}$ of Theorem 9.45.14, part 2, for this pair holds only when $D_{N_1}(g) = \infty$, that is, when the class meets $N_1$.

Status: a computation of this project from the research notes p13, checked by the referee report on them. We use the repair of the report: the notes called this a check of sharpness, and the report showed that it is only an example of a large loss. The theorem also needs $(B'_2, N_2, t_1)$ to be a frame, that is, $t_1$ a t-element over $B'_2$. This holds, and the loss is exactly $\Delta_{t_1} = p + 1/2$ (Lemma 9.56.1).

This statement is not in Lean.

The example does not show that the threshold $s_g + \Delta$ is sharp. Nothing here shows that it cannot be lowered. In this example $t'_2 - t_1 = t_2$, so the same field has the independent pair $(t_1, t_2)$, and Theorem 9.40.3 applies to that pair with no loss.

Example 9.52.18 sharpens the bound: $\Delta_{t_1} \ge p + 1/2$, so the conclusion of the example holds for every $s_g > -p - 1/2$.

### What stays open

1. Whether a step in (D-aa) exists, and whether such a step has a partner (Question 9.43.12).
2. Whether twisted pairs over a base $E_z$ with an independent complement occur in (D-aa) (Proposition 9.45.13). Answered NO for an independent standard complement by Corollary 9.56.12, part 3; whether the no gap configuration occurs there is open (Question 9.56.16).
3. Whether a gap $0 < D_{N_1}(g) - s_g \le \Delta$ still forces the partner $t_2$ (Theorem 9.45.14). Answered in part by Theorem 9.54.1 and Corollary 9.54.2. The doubly gapped case occurs for a pair that is not independent (Theorem 9.56.2 and Corollary 9.56.3), so the answer for the second generator of a pair is NO.
4. Whether the dependent candidates $W_v$ with $\operatorname{dist}(v, h(K_0)) < \lambda_1$ are partners. Corollary 9.45.15 bounds their frame suprema and does not decide them. The case $\operatorname{dist}(v, h(K_0)) = \lambda_1$ is also open. The case $\lambda_1$ is decided by Proposition 9.54.5, and for every $W_v$ the frame supremum is $s_g$ (Corollary 9.54.3).
5. Whether (LD) holds at a step in (D-aa) without a partner, through a pair whose first generator has a base of another kind than in Corollary 9.45.9. This includes the bases over which a representative in the unattained obstruction has no near point (Corollary 9.56.17). In (D-aa), over a base with an independent standard complement, no near point exists (Proposition 9.56.19).
6. Pairs of $L_{i + 1}$ in which both generators are new (Remark 9.43.19, item 7). The twisted pair keeps the old generator $z$. Lemma 9.54.9 states this item in a form that does not depend on a pair.
7. Whether, after a twisted step, the next field has a generating pair that the frame tools can use (Remark 9.45.10, items 2 and 3).
8. For an odd prime $p$, a description of the automorphisms of $L'/N$ in terms of $s$, as Proposition 9.45.4, part 2, gives for $p = 2$.

### Exercises

1. Check the identity $(sW)^p - sW - a_1W - uW^p = W\big(W^{p - 1}(s^p - u) - s - a_1\big)$ of the proof of Lemma 9.45.1, part 1. *Hint:* expand both sides.
2. In Example 9.45.6 (a), derive $t_2 = s/(s^2 - x_2^{-1}t_1)$ directly from $\theta^2 - \theta = x_2^{-1}t_1t_2^2$ and $\theta = st_2$. Do the same for (c). *Hint:* divide by $t_2$, and note that the signs do not matter in characteristic $2$.
3. For $p = 2$, show that $s$ and $s + 1/W$ are the roots of $X^2 + X/W + (u + a_1/W)$, and that the Möbius map of Proposition 9.45.4, part 2, has order $2$. *Hint:* the square of the matrix is $(a_1^2 + u)$ times the identity matrix.
4. In Theorem 9.45.7, part 1, draw the Newton polygon of $W^{p - 1}X^p - X - \psi$. Show that the point $(1, 0)$ lies above the segment from $(0, \nu(\psi))$ to $(p, (p - 1)\omega)$ if and only if $\nu(\psi) + \omega < 0$. *Hint:* the segment has the height $\nu(\psi) + ((p - 1)\omega - \nu(\psi))/p$ at the abscissa $1$.
5. Show that two roots $s$ and $s + i/W$, with $i \in \mathbb{F}_p^\times$, differ by an element of value $-\omega$, and that $-\omega > \varepsilon$ is equivalent to $\nu(\psi) + \omega < 0$. *Hint:* $p\varepsilon = \nu(\psi) - (p - 1)\omega$.
6. Compute $\varepsilon$ and $\delta$ for the three steps of Example 9.45.6 from the formula of Theorem 9.45.7, and compare with Example 9.45.8. *Hint:* $\omega = \nu(t_2)$ in (a) and $\omega = \nu(t_1)$ in (b) and (c).
7. Show that the pair $(z + x_1\theta', z + x_1^2\theta')$ of Remark 9.45.3, part 2, generates the same field as $(\theta', z)$. Find a similar pair with coefficients in $k$ when $k \ne \mathbb{F}_2$. *Hint:* take $a, b \in k$ with $a \ne b$, and use $(z + a\theta', z + b\theta')$; check when neither generator lies in $\theta + N_2$.
8. In Theorem 9.45.14, let $f = X + bX^p$ with $b \in h(K_0)$. Write down $w_1(f)$, $w_p(f)$, $w'_1(f)$ and $w'_p(f)$, and show that $M(f) = \{1\}$ implies $M'(f) = \{1\}$. Give a polynomial with $M'(f) = \{1\}$ and $M(f) \ne \{1\}$. *Hint:* $w'_i = w_i + i\Delta$; for the second claim take $\nu(b)$ with $w_p(f) = w_1(f)$ and $\Delta > 0$.

### What this section does not prove

1. It does not decide (D-aa) or (D-33), and it gives no example of either.
2. It does not find a partner outside $\{t_1, t_2\}$, and it does not exclude one beyond the results of Section 9.43.
3. It does not show that the twisted pairs help the descent. They never give the clause (t) of (LD) with the first generator $z$ (Theorem 9.45.7 and Corollary 9.45.9).
4. It does not prove the gap lemma without a frame over $B_2$, and it does not prove it without the loss $\Delta$. Example 9.45.16 shows only that $\Delta$ can be large. It does not show that the threshold is sharp. Theorem 9.54.1 removes the loss at the price of an alternative. Theorem 9.56.2 shows that a gap below $\Delta$ need not give a partner in the pair.
5. It does not decide the dependent candidates $W_v$ of Corollary 9.43.9, part 3. Corollary 9.54.3 and Propositions 9.54.5 and 9.54.6 decide part of them.
6. It does not describe the Galois action on a twisted generator for an odd prime $p$.

### The next step

The proved part is this. The twisted mechanism keeps a step henselian rational where the partner $z$ fails, and it occurs in every step of Theorem 9.32.21 (Proposition 9.45.5 and Example 9.45.6). It never gives the clause (t) of (LD) with $s_1 = z$ (Theorem 9.45.7). In (D-aa) it gives nothing over $B_2$ and $N_1$, and in (D-33) it gives nothing over any base with a frame (Proposition 9.45.11 and Corollary 9.45.12). The gap lemma holds without (H) at the loss $\Delta$ (Theorem 9.45.14), and in (D-aa) it confines the frame supremum over the base of each dependent candidate to an interval of length $\Delta$ (Corollary 9.45.15).

So the remaining route to (LD) at a step in (D-aa) without a partner goes through a first generator whose base carries no representative in the unattained obstruction with a near point (Corollaries 9.45.9 and 9.56.17). The first test case is the base $E_{W_v}$ of a dependent candidate. There $D_{E_{W_v}}(g) = s_g$ (Corollary 9.54.3). One must decide whether the class contains a t-coordinate over $E_{W_v}$. This needs a frame over $E_{W_v}$, that is, a t-coordinate of $N_2$ over $E_{W_v}$, and we do not know one.

The rest of this paragraph states expectations, not results. We expect that a smaller loss needs a finer normalization than Proposition 4.5.12 over $h(K_0)$: a normalization over a base between $h(K_0)$ and $B_2$ that sees the part of $t_1$ that $B_2$ approximates better. We see no such normalization with the present tools.

### Status

- Lemmas 9.45.1 and 9.45.2, Remark 9.45.3, Propositions 9.45.4 and 9.45.5, Example 9.45.6, Theorem 9.45.7, Example 9.45.8, Corollary 9.45.9, Remark 9.45.10, Proposition 9.45.11, Corollary 9.45.12, Proposition 9.45.13, Theorem 9.45.14, Corollary 9.45.15 and Example 9.45.16 come from the research notes p13. A referee report checked the notes. It found every proved result of the notes correct in substance. It found one statement wrong as written, one step missing, one heuristic claim false, and one list of alternatives incomplete. Part 2 of Proposition 9.45.4 and the second computation in Example 9.45.8 are from the report. The notes and the report ran checks of the arithmetic by computer, including exact arithmetic in $\mathbb{Q}(\sqrt2)$ for Theorem 9.32.21. No proof rests on these checks.
- The section uses every repair of the report that concerns its content: "at least one" in Proposition 9.45.5, with the overlap of cases 1 and 2; the proof that case 2 gives a partner; the name $\psi$ in the place of the letter $c$ of the notes; the exact form for $p = 2$ in Proposition 9.45.4; the strict inequality in Corollary 9.45.12, part 2; the observation after Proposition 9.45.13 in the place of a claim of the notes; the hypotheses that follow from the others in Theorem 9.45.14 and Corollary 9.45.15, and "independent" in part 3 of the theorem; the example of a large loss in Example 9.45.16 in the place of a check of sharpness; the immediacy of $L'(y)/E(y)$ in Theorem 9.45.7, part 4; the qualification in Remark 9.45.10; the numbers of Section 9.43 for the results of the earlier notes, with Corollary 9.45.12 as a consequence of Corollary 9.43.5; and the contrapositive form of Corollary 9.45.9.
- Left out: the Möbius heuristic of the notes for odd $p$; the part of the notes on the existence of a step in (D-aa) without a partner, with its trials and its plan, which are heuristic; the claim there that a defect step needs an infinite cancellation of odd parts, which the report found false in general; the claim that nothing in Proposition 9.45.13 is contradictory, as a theorem; the claim of sharpness for Example 9.28.40; and the summary of the notes on the effect on T5 and their recommendation for the handbook.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is a change of variable: dividing the Artin-Schreier generator by the coordinate gives a generator that, together with the base, generates the extension, even where the partner fails. The price is that this generator is too close to a purely inseparable element of the base, so it is never a t-element. The second is a bookkeeping of weights: without the condition (H) the weights over $B_2$ shift by $i\Delta$ at the index $i$, the index $1$ stays dominant, and the gap lemma holds with the threshold raised by $\Delta$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences and the Hahn embedding over a monomial base, through Proposition 4.5.12 in the normalization of Theorem 9.45.14.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types and t-elements, through Lemma 9.6.1, Lemma 9.26.7, Lemma 9.28.39 and Lemma 9.32.2, in Theorem 9.45.7.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier defect extensions and the kinds of Artin-Schreier classes over a henselian base, through Lemma 9.28.1, and the defect in the theorem of Ostrowski, in Lemma 9.45.1.
