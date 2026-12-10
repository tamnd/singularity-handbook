---
title: The obstacle
nodes: [SG0V10190A, SG0V10190B, SG0V10190C, SG0V10190D, SG0V10190E, SG0V10190F]
sources: [Tem13, EP, BGR]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The obstacle

Theorem 19.2.6 produces a flow from a coordinate $y$ with three properties: $y$ stays at a positive distance from the closure $C$ of the algebraic closure of the other coordinates, the distance is not attained, and $K$ lies in the closure of $C(y)$. Statement F asks for a flow at every thick point of positive corank, and at such a point a given coordinate need not have any of the three properties. In this section we say what a proof of Statement F has to do, which parts of it are proved, and which are not. Everything stated as a proposition is proved here. What is not proved is said in prose, in a list of missing steps, or as a Question.

We first take hypotheses (a) and (b) of Theorem 19.2.6 for granted and look at what goes wrong without (c). The field $K$ then lies in a defect extension of the closure of $C(y)$, and the exact translation along $y$ has to be carried through a tower of Artin-Schreier extensions. Proposition 19.3.1 computes the radius of the lifted map when it is again a translation and the extension has no defect, and an example shows the other behaviour. We then describe the descent on levels by which the method plans to produce flows in general, prove what is known about its bottom level (Propositions 19.3.2 and 19.3.3), list what is missing, and explain how Statement F is meant to give Statement T of Chapter 17. Three Questions end the section.

As in Section 19.2, $t$ is the variable of Hasse-Schmidt maps, $\hat\Omega$ is the universal field of Definition 5.2.2, $\bar M$ is the algebraic closure of a subfield $M$ in $\hat\Omega$, and $\operatorname{dist}(y, S) = \inf_{c \in S}|y - c|$.

### Where hypothesis (c) fails

Keep the notation of Theorem 19.2.6: $K = k(x_1, \dots, x_{n-1}, y)$ up to a finite separable extension, $M = k(x_1, \dots, x_{n-1})$, $C$ the closure of $\bar M$ and $E$ the closure of $C(y)$ in $\hat\Omega$. Assume (a) and (b), and suppose that (c) fails, so that $K \not\subseteq E$. We describe where $K$ sits.

*The field $E$.* Part (i) of the remark after Theorem 19.2.6 shows, using only (b), that $E$ has the value group and the residue field of $C$. So the value group of $E$ is divisible and its residue field is algebraically closed. The field $E$ is complete with respect to a rank one absolute value, so it satisfies Hensel's lemma [EP, Theorem 1.3.1] and is henselian (Definition 4.5.1).

*The extension $EK/E$ is immediate of degree a power of $p$.* Let $EK$ be the compositum in $\hat\Omega$. The field $K$ is finite and separable over $k(x_1, \dots, x_{n-1}, y) \subseteq E$, so $EK$ is a finite separable extension of $E$. By Ostrowski's lemma (Theorem 4.4.4), $[EK : E] = d\,e\,f$ with $d = p^\nu$. Here $e = 1$: by the fundamental inequality (Theorem 4.4.3) the quotient $\Gamma_{EK}/\Gamma_E$ is finite, so every $\gamma \in \Gamma_{EK}$ has a multiple $m\gamma \in \Gamma_E$, and since $\Gamma_E$ is divisible, $m\gamma = m\gamma'$ for some $\gamma' \in \Gamma_E$, whence $\gamma = \gamma'$ because $\mathbb R$ is torsion-free. And $f = 1$, because the residue field of $EK$ is algebraic over the algebraically closed residue field of $E$. So $[EK : E] = p^\nu$ and $EK/E$ is immediate. Hypothesis (c) holds exactly when $\nu = 0$.

The same argument applies to the Galois closure $N$ of $EK/E$ in $\hat\Omega$: $N/E$ is immediate, so by Theorem 4.5.3(a) and (b) its Galois group equals its ramification group $G^V$ and is a $p$-group. A $p$-group has a chain of normal subgroups with quotients of order $p$, so $N$ is reached from $E$ by a tower of cyclic extensions of degree $p$, each an Artin-Schreier extension by Theorem 3.6.2(b), and each immediate (Exercise 19.5.10). So the failure of (c) is a matter of defect: $K$ lies in a tower of immediate Artin-Schreier extensions of $E$.

*The closure is again a disc.* The field $EK$ is a finite extension of the complete field $E$, so it is complete [BGR, Section 2.3.3], and it is closed in $\hat\Omega$. By the above it is an immediate extension of $C$, and it is finite over the closure $E$ of $C(y)$. In the terminology of Temkin [Tem13, Section 3.2], $EK$ is a one-dimensional analytic $C$-field of type 4. The field $C$ is algebraically closed (Theorem 5.3.5(b)) and not discretely valued, so it is deeply ramified in the sense of [Tem13, Section 3.1], which in characteristic $p$ means perfect and not discretely valued. [Temkin's theorem then gives a subfield $l \subseteq EK$ finite over $C$ and an element $T \in EK$ with $EK$ equal to the closure of $l(T)$]{.unproved latex-cmd="hbwarn"} [Tem13, Theorem 3.2.3]. Since $C$ is algebraically closed, $l = C$, and
$$EK = \text{the closure of } C(T) \text{ in } \hat\Omega.$$
The element $T$ is not in $C$, since $y \in EK$ and $y \notin C$ by (a). So $\rho_T = \operatorname{dist}(T, C) > 0$, because $C$ is closed. The distance is not attained: if $|T - c| = \rho_T$ for some $c \in C$, then, $EK/C$ being immediate, there is $c' \in C$ with $|c'| = |T - c|$ and then $d \in C$ with $|(T - c)/c' - d| < 1$, so $|T - (c + c'd)| < \rho_T$, a contradiction.

So $T$ satisfies (a) and (b) of Theorem 19.2.6 with the same $C$, and (c) in the strongest form. Steps 1 and 2 of the proof of Theorem 19.2.6, with $T$ in place of $y$, give an iterative Hasse-Schmidt map $\Theta_T$ of $EK$ that fixes $C$ and sends $T$ to $T + t$, and it satisfies (F1), (F3) and (F4) at $\rho_T$ (Exercise 19.5.14). Step 3 is where the argument stops. The map $\Theta_T$ fixes $k$ and the $x_i$, which lie in $C$, but $\Theta_T(y)$ is a series with coefficients in $EK$, and there is no reason for them to lie in $K$, let alone for $\Theta_T(y)$ to be a polynomial in $t$ with coefficients in $K$. So an exact translation exists on the complete field $EK$, and the problem is one of descent: to find $T$ in $K$, or to replace $\Theta_T$ by a Hasse-Schmidt map of $K$ that keeps a radius that is not attained.

One can also follow the tower $E \subseteq \dots \subseteq N$ one Artin-Schreier step at a time. Over $E$ the translation along $y$ exists, and by Proposition 18.5.4 a Hasse-Schmidt map lifts uniquely through each step. The question is what happens to the radius. The next proposition answers it when the lifted map is again a translation and the powers of the Artin-Schreier generator are orthogonal; part (c) shows that the second condition excludes immediate extensions.

**Proposition 19.3.1 (Artin-Schreier lifts of exact translations).** Let $K$ be a field of characteristic $p$ with a rank one absolute value $|\cdot|$, let $\theta$ be a Hasse-Schmidt map of $K$, let $h \in K$ be such that $Z^p - Z - h$ is irreducible over $K$, let $L = K(z)$ with $z^p - z = h$, and fix an extension of $|\cdot|$ to $L$, again written $|\cdot|$. Assume that $\theta(h) = h - \lambda t + \lambda^pt^p$ with $\lambda \in K^\times$, so that the extension $\Theta$ of $\theta$ to $L$ is given by $\Theta(z) = z + \lambda t$ (Proposition 18.5.4), and that the powers of $z$ are orthogonal:
$$\Bigl|\sum_{j = 0}^{p-1}g_jz^j\Bigr| = \max_j|g_j|\,|z|^j \quad \text{for all } g_0, \dots, g_{p-1} \in K. \tag{19.3.1}$$

(a) $r(\Theta) = \min\bigl(r(\theta), |z|/|\lambda|\bigr)$.

(b) Let $\Lambda > 0$ with $|\lambda|\Lambda < |z|$. Each of the conditions (F1), (F3), (F4) and (F5) at $\Lambda$ passes from $\theta$ to $\Theta$. If in addition $\theta(\lambda) = \lambda$ and $\theta$ satisfies (F1) and (F2) at $\Lambda$ with the constant $c_0$, then $\Theta$ satisfies (F2) with the same $c_0$; and if $\theta$ is iterative and $\theta(\lambda) = \lambda$, then $\Theta$ is iterative. In particular, if $\theta$ is an approximate additive flow of radius $\Lambda$ and $\theta(\lambda) = \lambda$, then so is $\Theta$.

(c) Write $w$ for the valuation of the extension and $v$ for its restriction to $K$. Condition (19.3.1) holds if $v(h) < 0$ and $v(h) \notin p\Gamma_v$, and then $w(z) = v(h)/p$. It also holds if $v(h) \ge 0$ and the reduction $Z^p - Z - \bar h$ has no root in $\kappa_v$. It fails if $e(w/v) = f(w/v) = 1$.

Node: SG0V10190A · Lean: in parts, below

Lean: for $L = K[Z]/(Z^p - Z - h)$: part (a) is `Singularity.HasseSchmidtMap.radius_artinSchreierExtend`; of part (b), (F1) is `Singularity.HasseSchmidtMap.artinSchreierExtend_lt`, (F2) is `Singularity.HasseSchmidtMap.artinSchreierExtend_almostAdditive`, (F3) is `Singularity.HasseSchmidtMap.artinSchreierExtend_sharp`, (F4) is `Singularity.HasseSchmidtMap.artinSchreierExtend_tendsto`, (F5) is `Singularity.HasseSchmidtMap.artinSchreierExtend_polynomial`, iterativity is `Singularity.HasseSchmidtMap.isIterative_artinSchreierExtend` and the lift of an approximate additive flow is `Singularity.HasseSchmidtMap.isApproximateAdditiveFlow_artinSchreierExtend`; of part (c), the first criterion is `Singularity.HasseSchmidtMap.orthogonal_of_one_lt`, the second is `Singularity.HasseSchmidtMap.orthogonal_of_le_one`, and the failure for $e = f = 1$ is `Singularity.HasseSchmidtMap.not_orthogonal_of_isImmediate`.

*Idea of the proof.* Every element of $L$ is $G = \sum_jg_jz^j$, and $\Theta(G) = \sum_j\theta(g_j)(z + \lambda t)^j$. At a radius $\Lambda$ with $|\lambda|\Lambda \le |z|$, the factor $z + \lambda t$ has Gauss norm $|z|$, so each term has norm at most $|g_j||z|^j$, and (19.3.1) says that the largest of these numbers is $|G|$. The element $z$ itself shows that the bound $|\lambda|\Lambda \le |z|$ cannot be relaxed.

*Proof.* Write $G = \sum_{j < p}g_jz^j$ with $g_j \in K$; every element of $L$ has this form. Since $\Theta$ is a ring map extending $\theta$,
$$\Theta(G) = \sum_{j < p}\theta(g_j)\,(z + \lambda t)^j, \qquad \Theta_m(G) = \sum_{j < p}\ \sum_{a + b = m}\binom jb\,\theta_a(g_j)\,\lambda^bz^{j - b}. \tag{19.3.2}$$
In the inner sum $b \le j \le p - 1$.

*Step 1: part (a).* Since $\lambda \ne 0$, $\theta$ is not the identity (otherwise $-\lambda t + \lambda^pt^p = 0$), so $r(\theta) < \infty$ by Lemma 18.3.3. Let $0 < \Lambda \le \min(r(\theta), |z|/|\lambda|)$; if the minimum is $0$ there is nothing to prove. By Lemma 18.3.3, $\Lambda$ lies in the set $S$ of Definition 18.3.2 for $\theta$, so $\lVert\theta(g)\rVert_\Lambda = |g|$ for $g \in K$. Also $\lVert z + \lambda t\rVert_\Lambda = \max(|z|, |\lambda|\Lambda) = |z|$. By the submultiplicativity of the Gauss norm (Definition 18.3.1(i)) and by (19.3.1),
$$\lVert\Theta(G)\rVert_\Lambda \le \max_j|g_j|\,|z|^j = |G|.$$
So $\Lambda$ lies in the set $S$ for $\Theta$, and $r(\Theta) \ge \min(r(\theta), |z|/|\lambda|)$. Conversely, $\Theta$ restricts to $\theta$ on $K$, so every $\Lambda$ in the set $S$ for $\Theta$ lies in the set for $\theta$, and $r(\Theta) \le r(\theta)$. On $G = z$ we have $\Theta_1(z) = \lambda$, so $\Lambda$ in the set for $\Theta$ forces $|\lambda|\Lambda \le |z|$, and $r(\Theta) \le |z|/|\lambda|$.

*Step 2: (F1), (F3), (F4) and (F5).* Let $|\lambda|\Lambda < |z|$ and put $q = |\lambda|\Lambda/|z| < 1$. A term of (19.3.2) with $g_j \ne 0$ satisfies
$$\Bigl|\binom jb\theta_a(g_j)\lambda^bz^{j-b}\Bigr|\Lambda^m \le |\theta_a(g_j)|\Lambda^a\cdot q^b\,|z|^j. \tag{19.3.3}$$
Assume (F1) for $\theta$ at $\Lambda$, and let $G \ne 0$ and $m \ge 1$. If $a \ge 1$, the right side of (19.3.3) is less than $|g_j||z|^j$ by (F1). If $a = 0$, then $b = m \ge 1$ and the right side is $q^m|g_j||z|^j < |g_j||z|^j$. So every term of the finite sum (19.3.2) is less than $\max_j|g_j||z|^j = |G|$ times $\Lambda^{-m}$, and $|\Theta_m(G)|\Lambda^m < |G|$. This is (F1) for $\Theta$.

Condition (F3) for $\theta$ provides, for each $\Lambda_1 > \Lambda$, elements $g \in K$ and $m \ge 1$ with $|\theta_mg|\Lambda_1^m \ge |g|$; since $\Theta_mg = \theta_mg$, the same elements work for $\Theta$.

For (F4), let $m \ge p$. Then $a = m - b \ge m - p + 1$ in every term of (19.3.2), and by (19.3.3) each term, times $\Lambda^m$, is at most $|\theta_a(g_j)|\Lambda^a|z|^j$. There are at most $p^2$ terms, and (F4) for the finitely many $g_j$ makes each of them tend to $0$ as $m \to \infty$.

For (F5), let $B$ be a $p$-basis of $K$ with $\theta(b) \in K[t]$ for $b \in B$. The extension $L/K$ is separable, so $B$ is a $p$-basis of $L$ (Lemma 3.2.6), and $\Theta(b) = \theta(b) \in L[t]$.

*Step 3: (F2) and iterativity.* Let $\theta(\lambda) = \lambda$. Apply $\Theta^{(s)}$ coefficientwise to $\Theta^{(t)}(G)$. It is a ring map, it agrees with $\theta^{(s)}$ on $K$, and it sends $z + \lambda t$ to $z + \lambda s + \theta^{(s)}(\lambda)t = z + \lambda(s + t)$. Hence
$$\Theta^{(s)}\Theta^{(t)}(G) - \Theta^{(s+t)}(G) = \sum_{j < p}\bigl(\theta^{(s)}\theta^{(t)}(g_j) - \theta^{(s+t)}(g_j)\bigr)\,\bigl(z + \lambda(s + t)\bigr)^j.$$
If $\theta$ is iterative, the right side is $0$, so $\Theta$ is iterative. In general, by Proposition 18.3.6(c) applied to $\theta$, the first factor has Gauss norm at most $c_0|g_j|$ in the two variables $s, t$, and the second has norm at most $\max(|z|, |\lambda|\Lambda)^j = |z|^j$ by submultiplicativity. So the left side has norm at most $c_0\max_j|g_j||z|^j = c_0|G|$. By Step 2, $\Theta$ satisfies (F1) at $\Lambda$, and Proposition 18.3.6(c) applied to $\Theta$ gives (F2) with the constant $c_0$.

The last sentence of (b) combines Steps 2 and 3.

*Step 4: part (c).* Suppose $v(h) < 0$. If $w(z) \ge 0$, then $w(z^p - z) \ge 0 > v(h)$, which is impossible; so $w(z) < 0$, $w(z^p) < w(z)$, and $pw(z) = v(h)$. If in addition $v(h) \notin p\Gamma_v$, then $w(z) \notin \Gamma_v$ while $pw(z) \in \Gamma_v$, so the class of $w(z)$ in $\Gamma_w/\Gamma_v$ has order exactly $p$. Hence the values $w(g_jz^j) = v(g_j) + jw(z)$, $0 \le j < p$, $g_j \ne 0$, lie in distinct cosets of $\Gamma_v$ and are pairwise distinct, and the ultrametric inequality is an equality: (19.3.1) holds.

Suppose $v(h) \ge 0$ and $Z^p - Z - \bar h$ has no root in $\kappa_v$. As above $w(z) \ge 0$, and the residue $\bar z$ is a root of $Z^p - Z - \bar h$, so $\bar z \notin \kappa_v$, and by Theorem 3.6.2(a) it has degree $p$ over $\kappa_v$. Then $f(w/v) \ge p = [L : K]$, so $e(w/v) = 1$ and $f(w/v) = p$ by Theorem 4.4.3, and $1, z, \dots, z^{p-1}$ have residues forming a basis of $\kappa_w/\kappa_v$. Lemma 4.4.7, with $a_1 = 1$ and $b_{j+1} = z^j$, gives $w(\sum_jg_jz^j) = \min_jv(g_j)$, and $|z| = 1$; this is (19.3.1).

Finally let $e(w/v) = f(w/v) = 1$. Then $|z| = |c|$ for some $c \in K^\times$, and the residue of $z/c$ is the residue of some $d \in K$, so $|z - cd| < |z|$. The element $G = z - cd$ has $g_1 = 1$, $g_0 = -cd$, and $|G| < |z| \le \max(|cd|, |z|)$, so (19.3.1) fails. $\square$

Part (a) needs no bound on $\lambda$, and the bound in (b) cannot be weakened: if $|\lambda|\Lambda = |z|$, then $|\Theta_1(z)|\Lambda = |z|$, and (F1) fails at $z$ (Exercise 19.5.7). Part (c) shows that (19.3.1) forces $e(w/v) = p$ or $f(w/v) = p$, since $e(w/v)f(w/v) \le p$. So Proposition 19.3.1 says nothing about the steps of the tower $E \subseteq \dots \subseteq N$ above, which are immediate. This is the point where defect enters: we do not know how to control the radius of a lifted map through an immediate Artin-Schreier extension.

*Example (a lift that stays a flow).* Let $K = k(x, y)$ be the corank one point of Example 19.2.7, $k$ F-finite, with the flow $\theta$ of radius $e^{-1}$ that fixes $k$ and $x$ and sends $y$ to $y + t$. Write $v = -\log|\cdot|$; by Example 19.2.8, $\Gamma_v = G = \sum_m\frac1{\ell_m}\mathbb Z$ and $G/pG \cong \mathbb F_p$, with $1 \notin pG$. Put
$$h = y^p - y + x^{-1}.$$
Then $\theta(h) = (y + t)^p - (y + t) + x^{-1} = h - t + t^p$, so $\lambda = 1$ and $\theta(\lambda) = \lambda$. The polynomial $Z^p - Z - h$ is irreducible: since $h - x^{-1} = y^p - y$, a root in $K$ would give $c \in K$ with $c^p - c = x^{-1}$; then $v(c) < 0$ and $pv(c) = -1$, but $-1/p \notin G$ because the elements of $G$ have denominators prime to $p$. By Theorem 3.6.2(a), $[L : K] = p$ for $L = K(z)$, $z^p - z = h$. Since $v(y) = q_1 > 0$, $v(h) = -1$, which is negative and not in $pG$. By Proposition 19.3.1(c), (19.3.1) holds for every extension of $v$ to $L$, and $|z| = e^{1/p}$. By (a), $r(\Theta) = \min(e^{-1}, e^{1/p}) = e^{-1}$, and by (b), since $|\lambda|e^{-1} < e^{1/p}$, the lift $\Theta$ with $\Theta(z) = z + t$ is an iterative approximate additive flow of radius $e^{-1}$ on $L$.

The example is less new than it looks. The element $u = z - y$ satisfies $u^p - u = x^{-1}$, so $x = (u^p - u)^{-1}$, $L = k(u, y)$, and $\Theta(u) = u$. So $\Theta$ is the translation along $y$ over $k(u)$, and Theorem 19.2.6 applies to $L$ directly, with $x_1 = u$: the fields $k(u)$ and $k(x)$ have the same algebraic closure.

*Example (the radius in Example 18.5.3).* Let $K$, $\theta$, $h = y/x^{p+1}$ and $L = K(z)$ be as in Example 18.5.3, and write $\Theta(z) = z + A(t)$ with
$$A(t) = -\sum_{i \ge 0}x^{-(p+1)p^i}t^{p^i},$$
the series called $\Lambda$ there. Here $\theta(h) - h = t/x^{p+1}$ has no term in $t^p$, so Proposition 19.3.1 does not apply. We show that $r(\Theta) = \Lambda_0 = e^{-(p+1)}$, that the radius is not attained, and that $\Theta$ is an iterative approximate flow of radius $\Lambda_0$ with (F5) that fails (F4).

The value $v(h) = -p - 1/\ell_1 = -(p\ell_1 + 1)/\ell_1$ is negative and not in $pG$, since $p \nmid p\ell_1 + 1$. By Proposition 19.3.1(c), (19.3.1) holds and $|z| = e^{1 + 1/(p\ell_1)} > 1$. The Gauss norm of $A$ at $\Lambda_0$ is $\sup_ie^{(p+1)p^i}e^{-(p+1)p^i} = 1$, so the coefficient of $t^c$ in $A(t)^r$ has absolute value at most $\Lambda_0^{-c}$ for every $r \ge 0$, by submultiplicativity. Let $G = \sum_{j < p}g_jz^j \ne 0$ and $m \ge 1$. Then $\Theta_m(G)$ is a sum of terms
$$\binom jr\,\theta_a(g_j)\,z^{j - r}\,[t^c]A(t)^r, \qquad a + c = m,\ 0 \le r \le j,$$
where $r \ge 1$ if $c \ge 1$, and $r = 0$ if $c = 0$, because $A(t) \in tK[[t]]$. Multiply by $\Lambda_0^m$. If $a \ge 1$, the term is at most $|\theta_a(g_j)|\Lambda_0^a|z|^j$, and $|\theta_a(g_j)|\Lambda_0^a \le (e\Lambda_0)^a|g_j| < |g_j|$ since $e^{-1} = r(\theta)$ lies in the set of Definition 18.3.2 for $\theta$. If $a = 0$, then $c = m \ge 1$, $r \ge 1$, and the term is at most $|g_j||z|^{j - r} < |g_j||z|^j$, since $|z| > 1$. By (19.3.1) every term is less than $|G|$, so $|\Theta_m(G)|\Lambda_0^m < |G|$. This is (F1) at $\Lambda_0$. In particular $r(\Theta) \ge \Lambda_0$, and with the bound $r(\Theta) \le e^{-(p+1)}$ of Example 18.5.3 we get $r(\Theta) = \Lambda_0$. Condition (F3) holds at $\Lambda_0$ because of $z$ itself: $|\Theta_{p^i}(z)|\Lambda_1^{p^i} = (e^{p+1}\Lambda_1)^{p^i} \to \infty$ for $\Lambda_1 > \Lambda_0$. So the radius is $\Lambda_0$ and it is not attained (Lemma 18.3.5).

The map $\Theta$ is iterative. The ring maps $G \mapsto \Theta^{(s)}\Theta^{(t)}(G)$ and $G \mapsto \Theta^{(s+t)}(G)$ from $L$ to $L[[s, t]]$ agree on $K$, because $\theta$ is iterative. On $z$ the first gives $z + A(s) + A(t)$, since the coefficients of $A$ lie in $k(x)$, which $\theta$ fixes; the second gives $z + A(s + t) = z + A(s) + A(t)$, since $A$ involves only the powers $t^{p^i}$. As $L = K[z]$, the two maps are equal. Condition (F5) holds for the $p$-basis of $K$, which is a $p$-basis of $L$ by Lemma 3.2.6. Condition (F4) fails: $|\Theta_{p^i}(z)|\Lambda_0^{p^i} = 1$ for every $i$. Since the radius of an approximate flow is determined by the map (Lemma 18.3.5), $\Theta$ is an approximate flow but not an approximate additive flow of any radius. So the radius of the translation drops from $e^{-1}$ to $e^{-(p+1)}$ through this extension, it is still not attained, and what is lost is convergence on the closed disc.

### The descent on levels

We now describe how the method plans to prove Statement F in general. Nothing in this subsection is stated as a result. The words introduced are explained only as far as is needed to say what is missing; their precise definitions belong with a proof.

*Levels.* Let $N = n + \operatorname{pdeg}k$, so that $[K : K^p] = p^N$, and let $g = e'(v) + s'(v) = N - \delta(v)$, with the Frobenius numbers of Definition 19.2.3. By Proposition 19.2.4, $g < N$ exactly at points of positive corank. The plan fixes a $p$-basis $\tau_1, \dots, \tau_N$ of $K$ whose first $g$ members form an initial-form $p$-basis, defined below (such $p$-bases exist by Proposition 19.3.2(c)), and runs a descending induction over the levels $j = N, N - 1, \dots, g$. At level $j$ the first $j$ members of the $p$-basis serve as coordinates.

*Presentations.* At level $j$ the completion $\hat K$ is to be presented as a point of a finite cover of a $j$-dimensional polydisc over a spherically complete field, for instance a Hahn field of Chapter 5. Algebraically, a presentation is an isometric embedding of $\hat K$ into a finite extension of the field of the generic point of the polydisc, the closure of $F(T_1, \dots, T_j)$ with a Gauss norm, where $F$ is spherically complete and $T_1, \dots, T_j$ correspond to the coordinates. At the top level $j = N$ the coordinates are the whole $p$-basis.

*Residue data.* The finite extension in a presentation is a normed vector space over the field of the polydisc. Its residue data are flags of subspaces with orthonormal bases adapted to them, called orthonormal flags, together with the reductions of these bases. The automorphisms of the cover over the polydisc that are isometries form a finite group, the deck group, which acts on the residue data.

*Winding.* A flag winds if its residue data cannot be made constant along the polydisc by a change of coordinates of the presentation, so that going around the polydisc moves the flag. An unwound flag is meant to give coordinates in which the cover is a product to first order, and then translating a coordinate is an approximate symmetry of $\hat K$.

*The dichotomy.* The step the plan needs at each level $j > g$ is a dichotomy: either the deck group and the unwound flags produce a one-parameter family of approximate symmetries of $\hat K$, from which an approximate additive flow is obtained, or the presentation descends to level $j - 1$. At level $g$ the residue data are not supposed to wind. The intended reason is that the initial-form $p$-basis is orthogonal (Proposition 19.3.2(b)), and that values and residues of the coordinates control the leading terms of all elements (Proposition 19.3.2(d)). So the descent should stop at level $g$ with a flow.

*The corank one point.* For the corank one point with $k$ perfect, $N = 2$ and $g = 1$. The $p$-basis is $x, y$ and the initial-form $p$-basis is $\{x\}$. Here the first alternative of the dichotomy already holds at the top level: the translation along $y$ is a flow by Theorem 19.2.6, and no descent is needed. The descent is meant for points where no coordinate satisfies the hypotheses of Theorem 19.2.6. We know no thick point of positive corank at which a flow has been found and no coordinate satisfies them.

The two results that follow are what is proved about the bottom level. Let $\tau = (\tau_1, \dots, \tau_N)$ be a finite $p$-basis of $K$, a field of characteristic $p$ with a rank one absolute value. By Theorem 3.2.3(c) every $g \in K$ has a unique expansion
$$g = \sum_I\tau^Ia_I^p, \qquad a_I \in K,\ I \in \{0, \dots, p - 1\}^N,$$
and we call the terms $\tau^Ia_I^p$ the *components* of $g$. For $c \ge 1$ we call $\tau$ *$c$-near-orthogonal* if $|\tau^Ia_I^p| \le c|g|$ for all $g$ and $I$, and *orthogonal* if this holds with $c = 1$, that is, if $|g| = \max_I|\tau^Ia_I^p|$ for all $g$. By Proposition 18.4.4(iii), a finite $p$-basis is $c$-near-orthogonal for some $c$ if and only if $|\cdot|$ is thick.

*Example.* For $(k(x), \operatorname{ord}_x)$ with $k$ perfect, the $p$-basis $\{x\}$ is orthogonal: the components $x^ia_i^p$, $0 \le i < p$, have values $i + pv(a_i)$ in distinct classes modulo $p$.

*Non-example.* At the corank one point with $k$ perfect, the $p$-basis $\{x, y\}$ is not orthogonal. Proposition 19.3.2(e) below shows this without computation, and Exercise 19.5.13 exhibits an element whose two nonzero components are both larger than the element.

Now let $v$ be a rank one valuation of $K$, trivial on $k$, where $K/k$ is a function field over an F-finite field, so that $e'(v)$ and $s'(v)$ are finite (Proposition 19.2.4(a)). Put $g = e'(v) + s'(v)$. Elements $\tau_1, \dots, \tau_g \in K^\times$ form an *initial-form $p$-basis* if the values $v(\tau_1), \dots, v(\tau_{e'})$ map to a basis of $\Gamma_v/p\Gamma_v$ over $\mathbb F_p$, and $\tau_{e'+1}, \dots, \tau_g$ are units whose residues form a $p$-basis of $\kappa_v$. The name refers to Proposition 19.3.2(d): these elements and $p$-th powers determine the leading terms of all elements. An initial-form $p$-basis need not be a $p$-basis of $K$; by Proposition 19.3.2(c) it is part of one, and all of one exactly when $\delta(v) = 0$.

*Example.* At the corank one point, $\Gamma_v/p\Gamma_v \cong \mathbb F_p$ is generated by the class of $v(x) = 1$ (Example 19.2.8), and $\kappa_v = k$. If $k$ is perfect, $\{x\}$ is an initial-form $p$-basis. If $k = \mathbb F_p(s)$, then $\{x, s\}$ is one (Exercise 19.5.4).

*Non-example.* At the same point $\{x^p\}$ is not an initial-form $p$-basis: $v(x^p) = p$ lies in $p\Gamma_v$.

**Proposition 19.3.2 (initial-form $p$-bases).** Let $k$ be F-finite, $K/k$ a function field of transcendence degree $n$, $v$ a rank one valuation of $K$ trivial on $k$, $N = n + \operatorname{pdeg}k$ and $g = e'(v) + s'(v)$.

(a) An initial-form $p$-basis $\tau_1, \dots, \tau_g$ exists.

(b) For an initial-form $p$-basis and $a_I \in K$, $I \in \{0, \dots, p - 1\}^g$,
$$\Bigl|\sum_I\tau^Ia_I^p\Bigr| = \max_I|\tau^Ia_I^p|.$$

(c) The elements of an initial-form $p$-basis are $p$-independent, and they extend to a $p$-basis of $K$.

(d) For every $f \in K^\times$ there are $a_I \in K$ with $\bigl|f - \sum_I\tau^Ia_I^p\bigr| < |f|$.

(e) $K$ has an orthogonal $p$-basis if and only if $\delta(v) = 0$. In particular, by Proposition 19.2.4, no $p$-basis of $K$ is orthogonal when $\operatorname{cork}(v) > 0$.

Node: SG0V10190B · Lean: in parts, below

Lean: (a) is `Singularity.exists_isInitialFormPBasis`, (b) is `Singularity.valuation_sum_initialMonomial`, and in (c) the $p$-independence is `Singularity.linearIndependent_initialMonomial` and the extension to a $p$-basis is `Singularity.exists_isPBasisSet_superset_initialForm`, for `Singularity.IsInitialFormPBasis`. (d) is `Singularity.exists_valuation_sub_sum_initialMonomial_lt`. (e) is `Singularity.exists_isOrthogonalPBasis_iff`, for the orthogonal $p$-bases `Singularity.IsOrthogonalPBasis`, and its last claim is `Singularity.not_isOrthogonalPBasis_of_corank_pos`.

*Idea of the proof.* A component $\tau^Ia_I^p$ has a value whose class modulo $p\Gamma_v$ is determined by the first $e'$ entries of $I$; components with different classes cannot cancel. Components in the same class are compared after division by the largest one, and then their residues cannot cancel because the residues of the last $s'$ elements form a $p$-basis of $\kappa_v$. For (e) the same two counts bound the number of components that an orthogonal $p$-basis can have.

*Proof.* We write $e' = e'(v)$, $s' = s'(v)$, and split $I = (I', I'')$ with $I' \in \{0, \dots, p - 1\}^{e'}$ and $I'' \in \{0, \dots, p - 1\}^{s'}$; similarly $\tau = (\tau', \tau'')$.

*Step 1: (a).* Since $\Gamma_v/p\Gamma_v$ has dimension $e'$, there are $\tau_1, \dots, \tau_{e'} \in K^\times$ whose values map to a basis. Since $\kappa_v$ has a $p$-basis of $s'$ elements (Theorem 3.2.3), there are units $\tau_{e'+1}, \dots, \tau_g$ with these residues.

*Step 2: (b).* For a component, $v(\tau^Ia_I^p) = \sum_{i \le e'}I_iv(\tau_i) + pv(a_I)$, since the last $s'$ elements are units. Its class modulo $p\Gamma_v$ is $\sum_{i \le e'}I_iv(\tau_i)$, and distinct $I'$ give distinct classes, because the $v(\tau_i)$ map to a basis. Group the sum as $\sum_{I'}S_{I'}$ with $S_{I'} = \tau'^{I'}\sum_{I''}\tau''^{I''}a_{I', I''}^p$. The nonzero components of $S_{I'}$ all have values in the class of $I'$, so the nonzero $S_{I'}$ have values in distinct classes, hence distinct values, and $|\sum_{I'}S_{I'}| = \max_{I'}|S_{I'}|$. It remains to show $|S_{I'}| = |\tau'^{I'}|\max_{I''}|a_{I', I''}|^p$ when some $a_{I', I''} \ne 0$. Choose $I''_0$ with $|a_{I', I''_0}|$ largest, and divide by $\tau'^{I'}a_{I', I''_0}^p$:
$$\frac{S_{I'}}{\tau'^{I'}a_{I', I''_0}^p} = \sum_{I''}\tau''^{I''}b_{I''}^p, \qquad b_{I''} = a_{I', I''}/a_{I', I''_0},\ |b_{I''}| \le 1.$$
Its residue is $\sum_{I''}\bar\tau''^{I''}\bar b_{I''}^p$, with $\bar b_{I''_0} = 1$. The residues $\bar\tau''$ form a $p$-basis of $\kappa_v$, so the monomials $\bar\tau''^{I''}$ are linearly independent over $\kappa_v^p$ (Definition 3.2.1), and the residue is not $0$. So the right side has absolute value $1$, as claimed.

*Step 3: (c).* By (b), if $\sum_I\tau^Ia_I^p = 0$ then all $a_I = 0$. So the $p^g$ monomials $\tau^I$ are linearly independent over $K^p$, which is $p$-independence (Definition 3.2.1). By Theorem 3.2.3(a) the set extends to a $p$-basis.

*Step 4: (d).* Since the $v(\tau_i)$, $i \le e'$, map to a basis of $\Gamma_v/p\Gamma_v$, there are $I'$ and $c \in K^\times$ with $v(f) = v(\tau'^{I'}) + pv(c)$. Then $u = f/(\tau'^{I'}c^p)$ is a unit. By Theorem 3.2.3(c), $\kappa_v = \kappa_v^p[\bar\tau'']$, so $\bar u = \sum_{I''}\bar\tau''^{I''}\bar b_{I''}^p$ with $b_{I''} \in \mathcal O_v$. Then $|u - \sum_{I''}\tau''^{I''}b_{I''}^p| < 1$, and multiplying by $\tau'^{I'}c^p$ gives $|f - \sum_{I''}\tau'^{I'}\tau''^{I''}(cb_{I''})^p| < |f|$.

*Step 5: (e).* Suppose $\delta(v) = 0$, so $g = N$. By (c) an initial-form $p$-basis is a $p$-independent set of $N$ elements. It generates a subfield $K^p(\tau)$ of degree $p^N = [K : K^p]$ over $K^p$, so it is a $p$-basis of $K$, and it is orthogonal by (b).

Conversely let $\sigma = (\sigma_1, \dots, \sigma_N)$ be an orthogonal $p$-basis. Sort the $p^N$ exponents $I$ by the class of $v(\sigma^I)$ in $\Gamma_v/p\Gamma_v$; there are at most $p^{e'}$ classes. Fix a class, choose $I_0$ in it, and for each $I$ in it choose $c_I \in K^\times$ with $v(\sigma^I) = v(\sigma^{I_0}) + pv(c_I)$, so that $u_I = \sigma^I/(\sigma^{I_0}c_I^p)$ is a unit. We claim that the residues $\bar u_I$ are linearly independent over $\kappa_v^p$. Otherwise there are $b_I \in \mathcal O_v$, not all of absolute value less than $1$, with $|\sum_Ib_I^pu_I| < 1$. Multiplying by $|\sigma^{I_0}|$, this says $|\sum_I\sigma^I(b_I/c_I)^p| < |\sigma^{I_0}|$, while the largest component on the left has absolute value $|\sigma^{I_0}|$; this contradicts orthogonality. So each class contains at most $[\kappa_v : \kappa_v^p] = p^{s'}$ exponents, and $p^N \le p^{e'}p^{s'}$. Hence $\delta(v) = N - e' - s' \le 0$, and $\delta(v) = 0$ by Proposition 19.2.4(b). $\square$

At a point of Statement F, then, every $p$-basis of $K$ has components that cancel. Thickness bounds the cancellation, and the next proposition turns that bound into a bound on all Hasse derivatives, and so on the radius of every translation along a $p$-basis. We use the Taylor map $T_\tau$, the Hasse derivatives $D^{(I)} = D^{(I)}_\tau$ and the translations $\theta_{b, \lambda}$ of Definition 18.2.5, and write $|\tau|^I = \prod_i|\tau_i|^{I_i}$ and $|I| = \sum_iI_i$.

**Proposition 19.3.3 (Taylor bound along a near-orthogonal $p$-basis).** Let $K$ be a field of characteristic $p$ with a rank one absolute value, let $c \ge 1$, and let $\tau = (\tau_1, \dots, \tau_N)$ be a $c$-near-orthogonal $p$-basis of $K$.

(a) For all $g \in K$ and all $I \in \mathbb N^N$ with $I \ne 0$,
$$|D^{(I)}g|\,|\tau|^I \le c^{2|I| - 1}|g|.$$

(b) If $|\cdot|$ is thick, every finite $p$-basis of $K$ is $c$-near-orthogonal for some $c \ge 1$.

(c) Let $b = \tau_i$ and $\lambda \in K^\times$. Then
$$\frac{|b|}{c^2|\lambda|} \le r(\theta_{b, \lambda}) \le \frac{|b|}{|\lambda|}.$$
If $\theta_{b, \lambda}(\lambda) = \lambda$, then $\theta_{b, \lambda}$ is iterative and satisfies (F5), and it is an approximate additive flow of radius $\Lambda$ if and only if $r(\theta_{b, \lambda}) = \Lambda$, no pair $(g, m)$ attains the supremum $\sigma(\theta_{b, \lambda})$ of Lemma 18.3.3, and (F4) holds at $\Lambda$.

Node: SG0V10190C · Lean: in parts, below

Lean: near-orthogonality is `Singularity.IsNearOrthogonalPBasis`. Part (a) is `Singularity.IsNearOrthogonalPBasis.taylor_bound`. In part (c), the lower bound on $r(\theta_{b, \lambda})$ is `Singularity.IsNearOrthogonalPBasis.le_radius` and the upper bound is `Singularity.HasseSchmidtMap.radius_le_of_translation`. Part (b) is `Singularity.IsAbsolutePBasis.exists_isNearOrthogonalPBasis`, and the last claim of (c), on approximate additive flows, is `Singularity.IsNearOrthogonalPBasis.isApproximateAdditiveFlow_iff`.

*Proof.* (a) Write $g = \sum_R\tau^Ra_R^p$ with $R \in \{0, \dots, p - 1\}^N$. Since $T_\tau$ is a ring map with $T_\tau(\tau_i) = \tau_i + X_i$, and the $p$-th power map is additive on $K[[X]]$,
$$T_\tau(g) = \sum_R(\tau + X)^R\Bigl(\sum_JD^{(J)}(a_R)X^J\Bigr)^p = \sum_R\sum_{R' \le R}\binom R{R'}\tau^{R - R'}X^{R'}\sum_J\bigl(D^{(J)}a_R\bigr)^pX^{pJ}.$$
Every $I \in \mathbb N^N$ is uniquely $I = pJ + R'$ with $R' \in \{0, \dots, p - 1\}^N$, and since $R' \le R \le (p - 1, \dots, p - 1)$, comparing coefficients of $X^I$ gives
$$D^{(I)}g = \sum_{R \ge R'}\binom R{R'}\tau^{R - R'}\bigl(D^{(J)}a_R\bigr)^p. \tag{19.3.4}$$
We prove (a) by induction on $|I| \ge 1$. If $J = 0$, then $I = R'$ and $D^{(0)} = \mathrm{id}$, so each term of (19.3.4) times $|\tau|^I$ is at most $|\tau^Ra_R^p| \le c|g| \le c^{2|I| - 1}|g|$. If $J \ne 0$, then $|J| < p|J| \le |I|$, and the induction hypothesis gives $|D^{(J)}a_R|\,|\tau|^J \le c^{2|J| - 1}|a_R|$. Each term of (19.3.4) times $|\tau|^I = |\tau|^{R'}|\tau|^{pJ}$ is then at most
$$|\tau|^{R - R'}|\tau|^{R'}\bigl(|D^{(J)}a_R|\,|\tau|^J\bigr)^p \le c^{p(2|J| - 1)}|\tau^Ra_R^p| \le c^{p(2|J| - 1) + 1}|g|.$$
Since $|I| = p|J| + |R'|$, the exponent satisfies $p(2|J| - 1) + 1 \le 2|I| - 1$ if and only if $2 - p \le 2|R'|$, which holds because $p \ge 2$. As $c \ge 1$, the term is at most $c^{2|I| - 1}|g|$, and the ultrametric inequality gives (a).

(b) This is the implication (i) $\Rightarrow$ (iii) of Proposition 18.4.4: there is $C$ with $|\tau^Ia_I^p| \le C|g|$ for all $g$ and $I$, and $c = \max(C, 1)$ works.

(c) By Definition 18.2.5, $\theta_{b, \lambda}(g) = \sum_m\lambda^mD^{(me_i)}(g)t^m$. For $m \ge 1$, (a) gives
$$|\lambda^mD^{(me_i)}g|\,\Lambda^m \le \Bigl(\frac{|\lambda|\Lambda}{|b|}\Bigr)^mc^{2m - 1}|g| \le \Bigl(\frac{c^2|\lambda|\Lambda}{|b|}\Bigr)^m|g|,$$
which is at most $|g|$ when $\Lambda \le |b|/(c^2|\lambda|)$. This is the lower bound. For the upper bound take $g = b$: $\theta_{b,\lambda}(b) = b + \lambda t$, so $\Lambda$ in the set of Definition 18.3.2 forces $|\lambda|\Lambda \le |b|$. If $\theta_{b, \lambda}(\lambda) = \lambda$, the map is iterative by Corollary 18.2.6(b), so (F2) holds with $c_0 = 0$, and its values on the $p$-basis $\tau$ are $b + \lambda t$ and $\tau_j$, polynomials in $t$, which is (F5). By Lemma 18.3.5, (F1) and (F3) at $\Lambda$ say that the radius is $\Lambda$ and is not attained, and the remaining condition is (F4). $\square$

So at a thick point every translation along a member of a finite $p$-basis has positive radius, and the Hasse derivatives along the $p$-basis grow at most geometrically. What decides whether such a translation is a flow is whether its radius is attained, and whether (F4) holds. Whether, at a thick point of positive corank, the constant $c$ can be chosen arbitrarily close to $1$ for a suitable $p$-basis we do not know; by Proposition 19.3.2(e) it cannot be $1$.

*Example (translations along an orthogonal $p$-basis).* Let $\delta(v) = 0$, for instance at an Abhyankar point (Proposition 19.2.4(c)). By Proposition 19.3.2(e), $K$ has an orthogonal $p$-basis $\tau$, and Proposition 19.3.3(c) with $c = 1$ gives $r(\theta_{\tau_i, \lambda}) = |\tau_i|/|\lambda|$ exactly. The radius is attained at $g = \tau_i$, $m = 1$: $|\theta_1(\tau_i)|\,r = |\lambda|\,|\tau_i|/|\lambda| = |\tau_i|$. By Lemma 18.3.5, no translation along a member of an orthogonal $p$-basis is an approximate flow of any radius. For the monomial point of E4 with $k$ perfect, $\{x, y\}$ is an initial-form $p$-basis, since $v(x) = 1$ and $v(y) = \sqrt2$ map to a basis of $\Gamma_v/p\Gamma_v \cong (\mathbb Z/p)^2$; so it is an orthogonal $p$-basis, and the translations along $x$ and $y$ have attained radii, in agreement with Example 19.1.4(a), where they are called exact and tight.

### What is missing

In the order in which a proof along the lines above would need them, the following steps are not known.

1. *Positive distance from thickness.* Whether at a thick point of positive corank some coordinate $y$ satisfies hypothesis (a) of Theorem 19.2.6. This is Question 19.3.4. It is known for the corank one point and the fields obtained from it by Gauss extensions, and in no other case. For the arc valuation, which is not thick, the distance is $0$ for the obvious coordinate (Exercise 19.5.1).

2. *Descent of the tame coordinate.* Under (a) and (b), whether some $T$ with $EK$ equal to the closure of $C(T)$ can be found in $K$, or whether the exact translation $\Theta_T$ on $EK$ can be replaced by an approximate additive flow on $K$. [By Temkin's theorem the translation exists on the complete field]{.unproved latex-cmd="hbwarn"}, and Proposition 19.3.1 controls a single Artin-Schreier step only when the step is not immediate, which is never the case in the tower $E \subseteq \dots \subseteq N$.

3. *The level descent.* The existence of presentations at each level, the finiteness of the residue data that wind, the passage from a family of approximate symmetries to a flow, and the absence of winding at level $g$ are not proved in any dimension.

4. *Overconvergence.* Whether every approximate additive flow converges on a slightly larger disc on a finitely generated algebra. This is Question 19.3.5, and the step from flows to terminal pairs below needs it.

5. *Non-attainment along a $p$-basis.* By Proposition 19.3.3, at a thick point every translation $\theta_{\tau_i, \lambda}$ along a finite $p$-basis has positive radius. Whether, for suitable $\tau$ and $\lambda$, its radius is not attained and (F4) holds is not known. By the last example this fails for every orthogonal $p$-basis, so at points of positive corank it would have to come from the cancellation that Proposition 19.3.2(e) forces.

### Statement F and Statement T

Theorem 17.5.1 proves Statement M over perfect fields assuming Statements O, X and T. Statement T (Statement 17.2.9) asks for a terminal pair (Definition 14.2.1) for every function field of positive corank with bounded derivations, that is, by Proposition 17.1.7, for every thick one of positive corank. These are the fields to which Statement F applies over a perfect field. In transcendence degree at most $3$ [terminal pairs exist]{.unproved latex-cmd="hbwarn"} by Corollary 17.2.14, which takes monomial charts from resolution theorems; from transcendence degree $4$ on that argument is circular (Remark 17.2.15), and the flows are meant to replace it. The method obtains terminal pairs from flows, as follows. This is an outline, and none of its steps is proved in general.

Let $\theta$ be an approximate additive flow of radius $\Lambda$ on $K$, overconvergent in the sense of Question 19.3.5, with $\Lambda$ not in the divisible hull of $|K^\times|$. First, the elements on which $\theta$ acts trivially, the constants of the flow, are to give a subfield $l$ of transcendence degree $n - 1$ with the same rational rank and residue transcendence degree as $K$. Second, the overconvergence gives an element of the algebra $A$ of Question 19.3.5 whose Weierstrass division at radius $\Lambda$ produces a coordinate $T$, and a coefficient field for $l$ then gives $l(T)^h = K^h$. If these steps were proved, they would give the theorem "assume $\mathrm F_n(k)$; then Statement T holds in transcendence degree at most $n$ over $k$". We do not state it as a theorem. Whether Statement F implies Statement T is Question 25.2.2, and until it is answered Theorem 17.5.1 rests on Statement T as a separate hypothesis in transcendence degree at least $4$.

At the corank one point the outline is visible. The flow is the translation along $y$, the constants include $k(x)$, and $(k(x), y)$ is a terminal pair (Example 17.2.6(4)). Here the terminal pair is obvious and the flow adds nothing. The outline is meant for fields that are not purely transcendental over a subfield with the same invariants, which is also where Question 17.2.11 places the difficulty. In transcendence degree $2$ [Corollary 17.2.14(a) settles that Question without flows]{.unproved latex-cmd="hbwarn"}.

### Three questions

**Question 19.3.4 (positive distance).** Let $k$ be F-finite, let $K/k$ be a separable function field of transcendence degree $n \ge 2$ with a valuation $v$ to which Statement F applies, embedded isometrically in $\hat\Omega$ (Theorem 5.2.5(a)). Is there a separating transcendence basis $x_1, \dots, x_{n-1}, y$ of $K/k$ with $\operatorname{dist}(y, C) > 0$, where $C$ is the closure of the algebraic closure of $k(x_1, \dots, x_{n-1})$ in $\hat\Omega$?

Node: SG0V10190D · Lean: `Singularity.QuestionPositiveDistance`

For $n = 2$ a positive answer gives hypotheses (a) and (b) of Theorem 19.2.6, by part (iii) of the remark after it, and leaves only the descent of item 2. The answer is yes for the corank one point (Example 19.2.7).

We call an approximate additive flow $\theta$ of radius $\Lambda$ on a function field $K/k$ *overconvergent* if there are $\Lambda' > \Lambda$ and a finitely generated $k$-subalgebra $A \subseteq K$ with fraction field $K$ such that $\lVert\theta(g)\rVert_{\Lambda'} < \infty$ for every $g \in A$. When $k$ is perfect, $\theta$ fixes $k$ (Lemma 18.2.3), and by submultiplicativity it suffices to check the condition on generators of $A$. For example, if in Theorem 19.2.6 the field is $K = k(x_1, \dots, x_{n-1}, y)$, the flow is overconvergent with $A = k[x_1, \dots, x_{n-1}, y]$ and every $\Lambda'$: $\theta$ fixes $k$ and the $x_i$ and $\theta(y) = y + t$, so $\theta(g)$ is a polynomial in $t$ for $g \in A$. On the other hand, the series $\Theta(z)$ in the example above on the radius in Example 18.5.3 has $\lVert\Theta(z)\rVert_{\Lambda'} = \infty$ for every $\Lambda' > r(\Theta)$, so for that map no algebra containing $z$ works; the map is not an approximate additive flow, and the example only shows what overconvergence excludes.

**Question 19.3.5 (overconvergence).** Let $k$ be perfect, and let $K/k$ be a function field with a valuation $v$ to which Statement F applies. Is every approximate additive flow on $K$ overconvergent?

Node: SG0V10190E · Lean: `Singularity.QuestionOverconvergent`

**Question 19.3.6 (no flows at Abhyankar points).** Let $k$ be F-finite, and let $v$ be a thick rank one valuation of a function field $K/k$, trivial on $k$, with $\operatorname{cork}(v) = 0$. Is it true that $K$ has no approximate additive flow of any radius?

Node: SG0V10190F · Lean: `Singularity.QuestionAbhyankarNoFlow`

Lean: `Singularity.QuestionAbhyankarNoFlow` states the Question.

The evidence is of two kinds. In transcendence degree one, for $(k(x), \operatorname{ord}_x)$ with $k$ perfect, the translation has an attained radius (Example 18.5.1), and so does every Hasse-Schmidt map with $\theta(x) \in k(x)[t]$ (Exercise 19.5.8); such a map is determined by $\theta(x)$, by Theorem 18.2.4 and Lemma 18.2.3, so this covers the maps that satisfy (F5) for the $p$-basis $\{x\}$. In every dimension, an Abhyankar point has an orthogonal $p$-basis, and no translation along one of its members is an approximate flow (the example after Proposition 19.3.3). A proof would have to treat Hasse-Schmidt maps that are not translations along an orthogonal $p$-basis, and we know no way to reduce to them.

We have one exact statement, Statement F, four proved cases of it from Section 19.2, the propositions above on the pieces of a proof, and a list of the steps that are missing. The book does not use an answer to any of the three Questions.
