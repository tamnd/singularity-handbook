---
title: "The density of the move and the condition (Par)"
nodes: [SG0000001E]
sources: [Mat, Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The density of the move and the condition (Par)

Remark 14.31.9 left two questions on the condition (Par) of Section 14.30. Question (a) asks whether $F$ dense in $F^\natural$ gives (Par). Question (b) asks for an element of $F^p(c) \setminus F^p$ that is a monomial with exactly one exponent prime to $p$. In the named case of Theorem 14.31.6 the field $F$ is dense in $F^\natural$, but the proof there used more: a dense presentation of $F^\natural$ over a subfield of $F$. This section studies density by itself. We find the following.

1. The set $\nu(\eta - F)$ decides the shape of the move. Its supremum is at least $\lambda$, while $\nu(\eta - e) < \lambda$ for each $e \in E^h$. Exactly one of three cases holds: (D) the set $\nu(\eta - F)$ has no upper bound, (N) it is bounded and has no largest element, (R) it has a largest element. In the cases (D) and (N) the extension $F^\natural/F$ is immediate. In the case (R) it is ramified, so $\Gamma_{F^\natural} \ne \Gamma$ (Lemma 14.32.1). So the question of Remark 14.29.10, whether $\Gamma_{F^\natural} = \Gamma$, asks whether the case (R) occurs.
2. The field $F$ is dense in $F^\natural$ if and only if the case (D) holds, if and only if $E(t)$ is dense in $E(t, \eta)$, if and only if $c$ is a limit of $p$-th powers of elements of $E(t)$. Then $\Gamma_{F^\natural} = \Gamma$, and $(E^\natural, t)$ is again a step with the full group whenever $(F^\natural, \nu) \in \mathcal{K}_3(k)$ (Proposition 14.32.2). The named case is of type (D).
3. In the case (N) the deformation of Kuhlmann applies. For each $b \in E$ of large value, the separable polynomial $X^p - b^{p-1}X - c \in E[X]$ is a first witness of the step. Its roots are closer to $\eta$ than each element of $F$, they generate a dependent Artin-Schreier defect extension of $F$, and they do not lie in $h(F)$ (Proposition 14.32.3). In the case (D) no element of $\Omega_F$ other than $\eta$ is closer to $\eta$ than each element of $F$.
4. At a regular local ring $R$ of $F$, (Par) is a condition on one differential form. It holds at $R$ if and only if some $y \in F^p(c) \setminus F^p$ has $dy \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$. Each such $dy$ is $\theta\,dc$, with $\theta$ in the span $V$ of $1, c, \dots, c^{p-2}$ over $F^p$ (Theorem 14.32.4).
5. The candidates $(c - f^p)/\mu^p$ that density gives all have the differential $\mu^{-p}dc$. Write $dc = g\,\omega_0$ with a primitive form $\omega_0 \in \Omega_{R/k}$. Some candidate with this $\mu$ is a regular parameter of $R$ if and only if $g/\mu^p$ is a unit of $R$ and $\omega_0$ does not vanish at the closed point. The element $f$ plays no role (Corollary 14.32.5). So density, which controls the values $\nu(c - f^p)$, gives no control of (Par) at a given ring. The argument of Theorem 14.31.4 with $L = F$ is circular (Remark 14.32.8).
6. An example by hand in dimension $2$, outside $\mathcal{K}_3(k)$: for $p = 5$, the monomial valuation on $k(X_1, X_2)$ with the values $1$ and the golden ratio, and $c = X_1^2X_2$, no regular local ring dominated by $\nu$ that contains $X_1$ and $X_2$ has a regular parameter in $F_0^5(c) \setminus F_0^5$. The valuation has local uniformization below and above (Example 14.32.6). This move is ramified.

So the answer is the following. We could not settle question (a) for the pairs of $\mathcal{K}_3(k)$, and we found no named case beyond the dense presentations of Section 14.31. We proved what density is and what it gives. It is the case (D), it is equivalent to the density of $E(t)$ in $E(t, \eta)$, and it forces $\Gamma_{F^\natural} = \Gamma$. It gives no control of the one condition on $dc$ that (Par) needs at a fixed regular local ring. For the classes of Question 14.26.18 we could not decide whether $F$ is always dense, never dense, or both. The only known pair with a dependent step and $\eta \notin F$ is the named case, which is dense and lies in $\mathcal{D}_3$. A move of a pair of the classes that is not dense is of type (N) or (R), and in the case (N) it deforms into a separable dependent Artin-Schreier move outside $h(F)$ (Remark 14.32.9). Part 1 of Question 14.26.18 stays open, and no case of kernel K3 is proved.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$. We keep the setting of Sections 14.30 and 14.31. So $(F, \nu) \in \mathcal{K}_3(k)$, $(E, t)$ is a dependent step of the degree $p$ with $\lambda = \sup\nu(t - E)$, $c \in E$ has $\nu(t^p - c) \ge p\lambda$, $\eta \in \Omega_F$ has $\eta^p = c$, $\eta \notin F$, $F^\natural = F(\eta)$ and $E^\natural = E(\eta)$. All fields lie in $\Omega_F$, and $h(L)$ and $L^h$ denote henselizations inside $\Omega_F$. By Definition 14.14.3, $E \subseteq F$, $t \in F$ and $F \subseteq h(E(t))$. So $E(t) \subseteq F \subseteq h(E(t))$.

The valuation $\nu^\natural$ of $F^\natural$ is the only extension of $\nu$ to $F^\natural$. Indeed, for $z \in F^\natural$ we have $z^p \in F$ (Proposition 14.29.6, part 3), so each extension $w$ has $w(z) = \nu(z^p)/p$. We write $\Gamma^\natural = \Gamma_{F^\natural}$. By Proposition 14.29.6, part 3, $[F^\natural : F] = p$, $\Gamma \subseteq \Gamma^\natural \subseteq \frac{1}{p}\Gamma$, and the residue field of $F^\natural$ is $k$. Since $c \notin F^p$ (otherwise $\eta \in F$), the setting of Section 14.31 gives $F^p(c) = F^p \oplus F^pc \oplus \cdots \oplus F^pc^{p-1}$.

For a subfield $K \subseteq \Omega_F$ and $z \in \Omega_F$ we write $\nu(z - K) = \{\nu(z - a) : a \in K\}$, as Kuhlmann does before [Kuh10b, Theorem 2.19]. A *regular local ring of $F$*, its maximal ideal $\mathfrak{m}_R$, a regular system of parameters $x_1, \dots, x_4$, the derivations $\partial_{x_i}$ with $dg = \sum_i \partial_{x_i}(g)\,dx_i$, and the phrase *(Par) holds at $R$* are as in the setting of Section 14.31. The ring $R$ is a unique factorization domain [Mat, Theorem 20.3], so it is normal. We put
$$V = F^p + F^pc + \cdots + F^pc^{p-2} \subseteq F^p(c).$$
For $p = 2$ this is $V = F^2$.

### The three cases of the move

**Lemma 14.32.1 (the three cases).**

1. For each $e \in E^h$ we have $\nu(\eta - e) < \lambda$, and $\sup\nu(\eta - E^h) = \lambda$. The value $\nu(\eta - t)$ lies in $\nu(\eta - F)$ and is at least $\lambda$. So $\sup\nu(\eta - F) \ge \lambda$, and $E^h$ is not dense in $E^h(\eta)$.
2. The set $\nu(\eta - F)$ is a nonempty subset of $\mathbb{R}$, and exactly one of these cases holds. (D) It has no upper bound in $\mathbb{R}$. (N) It is bounded, and it has no largest element. (R) It has a largest element.
3. The extension $F^\natural/F$ is immediate if and only if $\Gamma^\natural = \Gamma$, and this holds if and only if the case (D) or the case (N) holds. In the case (R) the largest element $\gamma_0$ of $\nu(\eta - F)$ satisfies $\gamma_0 \notin \Gamma$ and $p\gamma_0 \in \Gamma$.

Status: proved here, given Lemma 14.26.2, Proposition 14.29.6, Lemma 3.45.5 and [Kuh10b, Lemma 2.21, part 1].

Lean: not in Lean.

*Proof.* (1) By the proof of Proposition 14.29.6, part 1, the polynomial $X^p - c$ is a first witness over $E^h$, and $\eta$ is a root of it. Lemma 14.26.2, part 4, gives $\nu(\eta - e) < \lambda$ for each $e \in E^h$ and $\sup\nu(\eta - E^h) = \lambda$. By Proposition 14.29.6, part 1, $\nu(t - \eta) \ge \lambda$, and $t \in F$. The field $E^h(\eta) \subseteq \Omega_F$ has rank one. If $E^h$ were dense in it, Lemma 3.45.5, part 4, would give $e \in E^h$ with $\nu(\eta - e) > \lambda$.

(2) We have $\eta \notin F$, so $\nu(\eta - a) \in \mathbb{R}$ for each $a \in F$. A nonempty subset of $\mathbb{R}$ is unbounded, or bounded with a largest element, or bounded without one. An unbounded set has no largest element, so the three cases exclude each other.

(3) The residue field of $F^\natural$ is the residue field $k$ of $F$, so $F^\natural/F$ is immediate if and only if $\Gamma^\natural = \Gamma$. Assume the case (R), and let $\gamma_0 = \nu(\eta - f_0)$ with $f_0 \in F$ be the largest element. Then $p\gamma_0 = \nu((\eta - f_0)^p) = \nu(c - f_0^p) \in \Gamma$. Assume $\gamma_0 \in \Gamma$, and choose $g \in F$ with $\nu(g) = \gamma_0$. The element $(\eta - f_0)/g$ of $F^\natural$ has the value $0$, so its residue is some $a \in k^\times$, and $k \subseteq F$. Then $\nu((\eta - f_0)/g - a) > 0$, so $\nu(\eta - (f_0 + ag)) > \gamma_0$ with $f_0 + ag \in F$. This contradicts the choice of $\gamma_0$. So $\gamma_0 \in \Gamma^\natural \setminus \Gamma$, and $F^\natural/F$ is not immediate. In the cases (D) and (N) the set $\nu(\eta - F)$ has no largest element. The extension $F^\natural/F$ has the degree $p$, which is the characteristic of the residue field $k$, and the extension of $\nu$ to $F^\natural$ is unique (the setting). So [Kuh10b, Lemma 2.21, part 1] shows that $F^\natural/F$ is immediate. $\square$

The argument for the case (R) is the proof of [Kuh10b, Theorem 2.19], which says that an immediate extension $L/K$ has no largest element in $\nu(z - K)$ for $z \in L \setminus K$. In the cases (D) and (N) the set $\nu(\eta - F)$ lies in $\Gamma$, so it is the lower cut set $\Lambda^{\mathrm{L}}(\eta, F)$ of [Kuh10b, Lemma 2.16], and Kuhlmann's distance $\operatorname{dist}(\eta, F)$ is the cut that it induces in the divisible hull of $\Gamma$. The case (D) is the case where $\eta$ lies in the completion of $F$, and the case (N) is the case of an immediate purely inseparable extension with $\eta$ outside the completion, the hypothesis of [Kuh10b, Proposition 4.3].

### Density

**Proposition 14.32.2 (the density criterion).** The following are equivalent.

- (a) $F$ is dense in $(F^\natural, \nu^\natural)$.
- (b) The case (D) holds: for each real number $\Lambda$ there is $f \in F$ with $\nu(\eta - f) > \Lambda$.
- (c) For each real number $\Lambda$ there is $g \in E(t)$ with $\nu(\eta - g) > \Lambda$.
- (d) $E(t)$ is dense in $E(t, \eta)$.
- (e) For each real number $\Lambda$ there is $g \in E(t)$ with $\nu(c - g^p) > \Lambda$.

If they hold, then $F^\natural/F$ is immediate and $\Gamma^\natural = \Gamma$. If in addition $(F^\natural, \nu) \in \mathcal{K}_3(k)$, then $(E^\natural, t)$ is a step with the full group of $(F^\natural, \nu)$. In each case no subfield of $E^h$ is dense in $F^\natural$.

Status: proved here, given Lemma 3.45.5, Theorem 4.2.11, part 3, Proposition 14.29.6 and Lemma 14.32.1.

Lean: not in Lean.

*Proof.* Step 1. Let $K \subseteq \Omega_F$ be a subfield with $\eta^p \in K$ and $\eta \notin K$. We show that $K$ is dense in $K(\eta)$ if and only if for each real $\Lambda$ there is $a \in K$ with $\nu(\eta - a) > \Lambda$. The field $K(\eta)$ has rank one, so the condition is necessary by Lemma 3.45.5, part 4. Conversely, assume the condition. As in the proof of Proposition 14.29.6, part 3, the polynomial $X^p - \eta^p$ is irreducible over $K$, so each $z \in K(\eta)$ has the form $z = \sum_{i < p} a_i\eta^i$ with $a_i \in K$. Let $\gamma \in \nu(K(\eta)^\times)$. If $a_i = 0$ for each $i \ge 1$, then $z \in K$. Otherwise put $N = \min\{\nu(a_i) + (i - 1)\nu(\eta) : 1 \le i < p, \ a_i \ne 0\}$. We have $\eta \ne 0$, because $\eta \notin K$. Choose $a \in K$ with $\nu(\eta - a) > \max(\nu(\eta), \gamma - N)$. Then $\nu(a) = \nu(\eta)$. For $1 \le i < p$,
$$\eta^i - a^i = (\eta - a)\sum_{j=0}^{i-1}\eta^ja^{i-1-j},$$
and each term of the sum has the value $(i - 1)\nu(\eta)$. So $\nu(\eta^i - a^i) \ge \nu(\eta - a) + (i - 1)\nu(\eta)$. The element $z' = \sum_i a_ia^i$ lies in $K$, and $\nu(z - z') \ge \nu(\eta - a) + N > \gamma$. So $K$ is dense in $K(\eta)$.

Step 2. Step 1 with $K = F$ gives (a) $\Leftrightarrow$ (b). We have $\eta^p = c \in E$, and $\eta \notin E(t)$ because $E(t) \subseteq F$. So Step 1 with $K = E(t)$ gives (c) $\Leftrightarrow$ (d). Since $E(t) \subseteq F$, (c) implies (b). Assume (b), and let $\Lambda$ be real. Choose $f \in F$ with $\nu(\eta - f) > \Lambda$. The field $h(E(t))$ has rank one, it contains $F$, and $E(t)$ is dense in it (Theorem 4.2.11, part 3). Lemma 3.45.5, part 4, gives $g \in E(t)$ with $\nu(f - g) > \Lambda$. Then $\nu(\eta - g) > \Lambda$. So (b) implies (c). In characteristic $p$ we have $c - g^p = (\eta - g)^p$, so $\nu(c - g^p) = p\,\nu(\eta - g)$, and (c) $\Leftrightarrow$ (e).

Step 3. If (a) holds, then $F^\natural/F$ is immediate by Lemma 3.45.5, part 2, so $\Gamma^\natural = \Gamma$. If in addition $(F^\natural, \nu) \in \mathcal{K}_3(k)$, Proposition 14.29.6, part 4, shows that $(E^\natural, t)$ is a step with the full group of $(F^\natural, \nu)$. Let $L \subseteq E^h$ be a subfield. If $L$ were dense in $F^\natural$, Lemma 3.45.5, part 4, would give $e \in L$ with $\nu(\eta - e) > \lambda$, against Lemma 14.32.1, part 1. $\square$

In rank one, (a) says that $\eta$ lies in the completion of $F$ (the remark after Definition 3.45.4). By (d), density depends only on $E$, $t$ and $c$: it asks whether $\eta$ is a limit of rational functions in $t$ over $E$, while no element of $E^h$ comes within $\lambda$ of $\eta$. The same holds with $\Gamma^\natural = \Gamma$ in the case (N), by Lemma 14.32.1. So Proposition 14.29.6, part 4, applies in the cases (D) and (N), and it fails exactly in the case (R).

### The case (N): a deformation

**Proposition 14.32.3 (the deformation of a move that is not dense).** Assume the case (N), and put $s = \sup\nu(\eta - F) \in \mathbb{R}$. Let $b \in E^\times$ with $(p - 1)\nu(b) + \nu(\eta) > ps$. Such elements exist. Put
$$P = X^p - b^{p-1}X - c \in E[X],$$
and let $a \in \Omega_F$ be a root of $P$.

1. We have $\nu(a) = \nu(\eta)$ and $\nu(a - \eta) = ((p - 1)\nu(b) + \nu(\eta))/p > s$. So $\nu(a - \eta) > \nu(\eta - f)$ for each $f \in F$, that is, $a \sim_F \eta$ in the notation of [Kuh10b]. The same holds for each root of $P$.
2. The element $\vartheta = a/b$ satisfies $\vartheta^p - \vartheta = c/b^p = (\eta/b)^p$. The extension $F(a)/F$ is an Artin-Schreier extension of degree $p$, the extension of $\nu$ to $F(a)$ is unique, $F(a)/F$ is immediate, and it is dependent in the sense of [Kuh10b, Section 4.1].
3. We have $\nu(t - a) = \nu(t - \eta) \ge \lambda$. The polynomial $P$ is a separable first witness of the step over $E^h$, and $\mu(P) = \nu(b) > \lambda$.
4. No root of $P$ lies in $h(F)$.

Status: proved here, given Lemma 14.26.2, Lemma 14.26.7, Theorem 14.26.5, Theorem 4.2.11, part 3, Lemma 3.45.5 and Lemma 14.32.1, and, for the uniqueness and the immediacy in part 2, [Kuh10b, Proposition 4.3 and its proof, with Lemma 2.31].

Lean: not in Lean.

*Proof.* The valuation of $E$ is not trivial, because $\Gamma_E = \Gamma \ne 0$. Take $b_0 \in E$ with $\nu(b_0) > 0$. Then $b = b_0^n$ satisfies the inequality for each large $n$.

(1) The value $\nu(\eta) = \nu(\eta - 0)$ lies in $\nu(\eta - F)$, and in the case (N) it is not the largest element. So $s > \nu(\eta)$, and $(p - 1)\nu(b) > ps - \nu(\eta) > (p - 1)\nu(\eta)$. So $\nu(b) > \nu(\eta)$. The root $a$ satisfies $a^p - b^{p-1}a = c = \eta^p$. If $\nu(a) < \nu(\eta)$, then $\nu(b^{p-1}a) > p\,\nu(a)$, and the left side has the value $p\,\nu(a) < p\,\nu(\eta)$. If $\nu(a) > \nu(\eta)$, then both terms on the left have values larger than $p\,\nu(\eta)$. Both cases are false, so $\nu(a) = \nu(\eta)$. In characteristic $p$, $(a - \eta)^p = a^p - c = b^{p-1}a$. So $p\,\nu(a - \eta) = (p - 1)\nu(b) + \nu(\eta) > ps$. Kuhlmann writes $a \sim_F \eta$ when $\nu(a - \eta)$ exceeds each element of $\Lambda^{\mathrm{L}}(\eta, F)$ (the text after [Kuh10b, Lemma 2.16]). Here $\Lambda^{\mathrm{L}}(\eta, F) = \nu(\eta - F)$, by the remark after Lemma 14.32.1.

(2) Divide $a^p - b^{p-1}a = c$ by $b^p$. For each $f \in F$ part 1 gives $\nu(a - f) = \nu(\eta - f)$, because $\nu(a - \eta) > \nu(\eta - f)$. So $a \ne f$, and $a \notin F$. The roots of $X^p - X - c/b^p$ are $\vartheta + i$ with $i \in \mathbb{F}_p$. A monic factor of degree $j$ with $0 < j < p$ in $F[X]$ would have the coefficient $-(j\vartheta + i')$ at $X^{j-1}$ for some $i' \in \mathbb{F}_p$, and this would give $\vartheta \in F$. So the polynomial is irreducible, and $F(a) = F(\vartheta)$ is an Artin-Schreier extension of degree $p$. This $\vartheta$ is the element of [Kuh10b, Proposition 4.3], with $K = F$ and the given $b$. Its hypothesis holds: $F^\natural/F$ is immediate and purely inseparable of degree $p$ (Lemma 14.32.1), and $\eta$ does not lie in the completion of $F$, because $\nu(\eta - F)$ is bounded. Our inequality implies the inequality (4.3) there, because $s$ is at least each element of the lower cut set of $\operatorname{dist}(\eta, F)$. The proof of [Kuh10b, Proposition 4.3] shows, with [Kuh10b, Lemma 2.31], that the extension of $\nu$ from $F$ to $F(\vartheta)$ is unique and that $F(\vartheta)/F$ is immediate. By [Kuh10b, Lemma 2.25], part 1 gives $\vartheta \sim_F \eta/b$. The extension $F(\eta/b) = F^\natural$ is immediate, purely inseparable and of degree $p$. So $F(\vartheta)/F$ is dependent by the definition in [Kuh10b, Section 4.1].

(3) By part 1, $\nu(a - \eta) > s \ge \nu(\eta - t)$, so $\nu(t - a) = \nu(t - \eta)$, and $\nu(t - \eta) \ge \lambda$ by Proposition 14.29.6, part 1. The polynomial $P$ is monic of degree $p$ with coefficients in $E \subseteq E^h$, and its root $a$ has $\nu(t - a) \ge \lambda$. The step has the degree $d = p$. So $P$ is a first witness by Lemma 14.26.7, part 3. Its derivative is the nonzero constant $-b^{p-1}$, so it is separable. Two roots differ by some $\delta \ne 0$ with $\delta^p = b^{p-1}\delta$, so $\delta^{p-1} = b^{p-1}$ and $\mu(P) = \nu(b)$. The step is dependent, so $\mu(P) > \lambda$ by Theorem 14.26.5, part 1.

(4) Let $y \in h(F)$ with $\nu(\eta - y) > s$. The field $h(F)$ has rank one, and $F$ is dense in it (Theorem 4.2.11, part 3). Lemma 3.45.5, part 4, gives $f \in F$ with $\nu(y - f) > s$. Then $\nu(\eta - f) \ge \min(\nu(\eta - y), \nu(y - f)) > s$, which is false. By part 1 each root of $P$ has $\nu(\eta - a) > s$, so it does not lie in $h(F)$. $\square$

In the case (D) the analogue of part 1 is empty. If $y \in \Omega_F$ has $\nu(\eta - y) > \nu(\eta - f)$ for each $f \in F$, then $\nu(\eta - y)$ exceeds each real number, so $y = \eta$. So a dense move admits no deformation of this kind, and Kuhlmann states the same thing in [Kuh10b, Section 4.2] for $\eta$ in the completion.

### The condition (Par) at one regular local ring

**Theorem 14.32.4 (the differential form of (Par)).** Let $R$ be a regular local ring of $F$ with a regular system of parameters $x_1, \dots, x_4$.

1. $R$ is a free $R^p$-module with the basis of the monomials $x^\alpha = x_1^{\alpha_1} \cdots x_4^{\alpha_4}$, $0 \le \alpha_i < p$. An element $g \in F$ has $dg = 0$ in $\Omega_{F/k}$ if and only if $g \in F^p$, and $R \cap F^p = R^p$.
2. For $y = \sum_{i < p} f_i^pc^i$ with $f_i \in F$ we have $dy = \theta(y)\,dc$ with $\theta(y) = \sum_{i=1}^{p-1} i f_i^pc^{i-1} \in V$. The map $y \mapsto \theta(y)$ is $F^p$-linear from $F^p(c)$ onto $V$ with the kernel $F^p$. So the forms $dy$ with $y \in F^p(c) \setminus F^p$ are the forms $\theta\,dc$ with $\theta \in V \setminus \{0\}$, and they are not $0$.
3. (Par) holds at $R$ if and only if some $y \in F^p(c) \setminus F^p$ has $dy \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$, that is, if and only if some $\theta \in V$ has $\theta\,dc \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$. For each such $y$ there is $f \in F$ with $y - f^p \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$, and $y - f^p \in F^p(c) \setminus F^p$.

Status: proved here, given Lemma 14.31.1, Volume 5, Lemma 4.4.13, Volume 1, Proposition 6.2.5, and the setting of Section 14.31.

Lean: not in Lean.

*Proof.* (1) Each $\partial_{x_i}$ is a $k$-derivation of $R$ with $\partial_{x_i}(x_j) = 1$ if $i = j$ and $0$ otherwise, because $g \mapsto dg$ is a $k$-derivation and taking a coefficient in the basis $dx_1, \dots, dx_4$ is $R$-linear. Let $D$ be a $k$-derivation of $R$ with $D(x_j) = 0$ for each $j$. By the universal property of $\Omega_{R/k}$ there is an $R$-linear map $\phi$ with $D = \phi \circ d$, so $D(g) = \sum_i \partial_{x_i}(g)D(x_i) = 0$ for each $g$. In characteristic $p$ the maps $\partial_{x_i}^p$ and $\partial_{x_i}\partial_{x_j} - \partial_{x_j}\partial_{x_i}$ are $k$-derivations, by the Leibniz rule and $\binom{p}{l} = 0$ for $0 < l < p$. They vanish on each $x_j$, so they are $0$. Volume 5, Lemma 4.4.13, with $A = R$, $\delta_i = \partial_{x_i}$ and $y_i = x_i$, shows that $R$ is a free module over $A' = \{g \in R : dg = 0\}$ with the basis $x^\alpha$, $0 \le \alpha_i < p$. The same derivations extend to $F$, because $dx_1, \dots, dx_4$ is a basis of $\Omega_{F/k}$, and the same argument shows that $F$ has the dimension $p^4$ over the field $F' = \{g \in F : dg = 0\}$. We have $F^p \subseteq F'$, because $d(f^p) = pf^{p-1}df = 0$, and $[F : F^p] = p^4$ by Volume 1, Proposition 6.2.5. So $F' = F^p$. Then $A' = R \cap F^p$. Let $f \in F$ with $f^p \in R$. Then $f$ is a root of $X^p - f^p \in R[X]$, so $f$ is integral over $R$, and $f \in R$ because $R$ is normal. So $R \cap F^p = R^p$, and $A' = R^p$.

(2) The element $y = \sum_i f_i^pc^i$ has $dy = \sum_{i \ge 1} f_i^p\,ic^{i-1}\,dc$, because $d(f_i^p) = 0$. The map $y \mapsto \theta(y)$ is $F^p$-linear. The elements $1, c, \dots, c^{p-2}$ are linearly independent over $F^p$ (the setting), and the coefficient $i$ is a unit of $\mathbb{F}_p$ for $1 \le i \le p - 1$. So the map is onto $V$, and $\theta(y) = 0$ if and only if $f_i = 0$ for each $i \ge 1$, that is, $y \in F^p$. We have $dc \ne 0$ by part 1, because $c \notin F^p$. So $\theta\,dc \ne 0$ for $\theta \ne 0$.

(3) Assume that (Par) holds at $R$, with $z \in F^p(c) \setminus F^p$ and $z \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$. Then $dz \in \Omega_{R/k}$, because $z \in R$, and $dz \notin \mathfrak{m}_R\Omega_{R/k}$ by Lemma 14.31.1. Conversely, let $y \in F^p(c) \setminus F^p$ with $dy \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$. Write $dy = \sum_i r_i\,dx_i$ with $r_i \in R$. Write $y = r/s$ with $r, s \in R$ and $s \ne 0$, and put $y_1 = s^py = s^{p-1}r \in R$. Then $y_1 \in F^p(c) \setminus F^p$, and $\partial_{x_i}(y_1) = s^pr_i$. By part 1 write $y_1 = \sum_\alpha a_\alpha^p x^\alpha$ and $r_i = \sum_\beta b_{i\beta}^p x^\beta$ with $a_\alpha, b_{i\beta} \in R$. Since $\partial_{x_i}(a^p) = 0$ and $\alpha_i \in \mathbb{F}_p$ satisfies $\alpha_i^p = \alpha_i$,
$$\sum_{\alpha_i \ge 1} (\alpha_i a_\alpha)^p\, x^{\alpha - e_i} = \partial_{x_i}(y_1) = \sum_\beta (s\,b_{i\beta})^p\, x^\beta,$$
where $e_i$ is the $i$-th unit vector. The exponents $\alpha - e_i$ have entries between $0$ and $p - 1$, so both sides are expansions in the basis of part 1. Its uniqueness gives $(\alpha_ia_\alpha)^p = (s\,b_{i,\alpha - e_i})^p$, and $\alpha_ia_\alpha = s\,b_{i,\alpha - e_i}$ because $R$ is a domain of characteristic $p$. For $\alpha \ne 0$ choose $i$ with $\alpha_i \ne 0$. Then $\alpha_i$ is a unit of $\mathbb{F}_p$, and $a_\alpha \in sR$. Put $f = a_0/s \in F$. Then
$$y - f^p = \frac{y_1 - a_0^p}{s^p} = \sum_{\alpha \ne 0}\Big(\frac{a_\alpha}{s}\Big)^p x^\alpha \in \mathfrak{m}_R,$$
because each coefficient lies in $R$ and each $x^\alpha$ with $\alpha \ne 0$ lies in $\mathfrak{m}_R$. We have $d(y - f^p) = dy \notin \mathfrak{m}_R\Omega_{R/k}$, so $y - f^p \notin \mathfrak{m}_R^2$ by Lemma 14.31.1. It lies in $F^p(c)$, and it does not lie in $F^p$, because $y \notin F^p$. So (Par) holds at $R$. The second form of the criterion follows from part 2. $\square$

Proposition 14.31.2 is the case where some element of $F^p(c) \setminus F^p$ is a monomial. For $p = 2$ we have $V = F^2$, and the criterion says: (Par) holds at $R$ if and only if $dc \in \mu^2(\Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k})$ for some $\mu \in F^\times$.

**Corollary 14.32.5 (what density can give at a fixed ring).** Let $R$ be a regular local ring of $F$. Since $R$ is a unique factorization domain and $dc \ne 0$, we can write $dc = g\,\omega_0$ with $g \in F^\times$ and $\omega_0 = \sum_i h_i\,dx_i$, where $h_1, \dots, h_4 \in R$ have no common prime factor. The class of $g$ modulo $R^\times$ and the form $\omega_0$ up to a unit do not depend on the choice.

1. If (Par) holds at $R$, then $\omega_0 \notin \mathfrak{m}_R\Omega_{R/k}$, and $\theta g \in R^\times$ for some $\theta \in V$. Conversely, if $\omega_0 \notin \mathfrak{m}_R\Omega_{R/k}$ and $\theta g \in R^\times$ for some $\theta \in V$, then (Par) holds at $R$.
2. Let $\mu \in F^\times$. There is $f \in F$ with $(c - f^p)/\mu^p \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$ if and only if $g/\mu^p \in R^\times$ and $\omega_0 \notin \mathfrak{m}_R\Omega_{R/k}$.

In particular, whether a candidate $(c - f^p)/\mu^p$ is a regular parameter of $R$ for some $f$ does not depend on how close $f$ is to $\eta$.

Status: proved here, given Theorem 14.32.4, Lemma 14.31.1 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* First, let $q \in F$ with $q\,\omega_0 \in \Omega_{R/k}$. Write $q = \alpha/\beta$ with $\alpha, \beta \in R$ without a common prime factor. Then $\beta$ divides $\alpha h_i$, so $\beta$ divides $h_i$ for each $i$. The $h_i$ have no common prime factor, so $\beta$ is a unit and $q \in R$. Next, for $q \in R$ we have $q\,\omega_0 \notin \mathfrak{m}_R\Omega_{R/k}$ if and only if $q \in R^\times$ and $\omega_0 \notin \mathfrak{m}_R\Omega_{R/k}$. Together: $q\,\omega_0 \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$ if and only if $q \in R^\times$ and $\omega_0 \notin \mathfrak{m}_R\Omega_{R/k}$. Applied to two factorizations $g\omega_0 = g'\omega_0'$, the first fact gives $g/g' \in R$ and $g'/g \in R$, which proves the claim on the choice.

(1) By Theorem 14.32.4, part 3, (Par) holds at $R$ if and only if $\theta g\,\omega_0 \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$ for some $\theta \in V$. Apply the fact above with $q = \theta g$.

(2) If $x = (c - f^p)/\mu^p \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$, then $dx = \mu^{-p}dc = (g/\mu^p)\,\omega_0$ lies in $\Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$ by Lemma 14.31.1, and the fact above gives the two conditions. Conversely, assume the two conditions, and put $y = c/\mu^p \in F^p(c) \setminus F^p$. Then $dy = (g/\mu^p)\,\omega_0 \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$. Theorem 14.32.4, part 3, gives $f' \in F$ with $y - f'^p \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$, and $y - f'^p = (c - (\mu f')^p)/\mu^p$. Take $f = \mu f'$. $\square$

### An example in dimension two

**Example 14.32.6 (a move with no parameter at any model).** Let $k$ be algebraically closed of characteristic $5$, let $F_0 = k(X_1, X_2)$, and let $\nu$ be the monomial valuation with $\nu(X_1) = 1$ and $\nu(X_2) = \phi = (1 + \sqrt{5})/2$, given by Volume 3, Lemma 1.6.1, as in Volume 5, Example 1.1.7, with $\phi$ in place of $\sqrt{2}$. Its value group is $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\phi$, and its residue field is $k$. Put $c = X_1^2X_2$, $\eta = c^{1/5}$ and $Z = \{X_1, X_2\}$. Let $L_0 = 2$, $L_1 = 1$ and $L_{n+1} = L_n + L_{n-1}$ be the Lucas numbers.

1. $c \notin F_0^5$, and $\nu(\eta) = (2 + \phi)/5 \notin \Gamma_0$. So $F_0(\eta)/F_0$ is purely inseparable of degree $5$ and ramified, and $F_0$ is not dense in $F_0(\eta)$.
2. Put $e_0 = X_2$, $e_1 = X_1$ and $e_{m+1} = e_{m-1}/e_m$ for $m \ge 1$. Then $\nu(e_m) = \phi^{1-m}$, the quadratic sequence of $R_0 = k[X_1, X_2]_{(X_1, X_2)}$ along $\nu$ is $R_m = k[e_m, e_{m+1}]_{(e_m, e_{m+1})}$, and $c = e_m^{L_{m+1}}e_{m+1}^{L_m}$. No Lucas number is divisible by $5$.
3. For each $m$, each element of $F_0^5(c) \cap \mathfrak{m}_{R_m}$ lies in $\mathfrak{m}_{R_m}^2$.
4. Each regular local ring $S$ of $F_0$ that is dominated by $\nu$ and contains $X_1$ and $X_2$ is one of the $R_m$. So no uniformizing model of $\nu$ for $Z$ has a regular parameter in $F_0^5(c) \setminus F_0^5$, and the same holds for each finite set that contains $Z$.
5. $\nu$ has local uniformization on $F_0$ and on $F_0(\eta)$.

Status: proved here, given Volume 5, Definition 1.1.2, Proposition 1.1.3 and Corollary 1.2.8, Theorem 12.5.4, and the proof of Proposition 14.31.2, part 2, in dimension $2$ (Remark 14.31.8).

Lean: not in Lean.

*Proof.* (1) Assume $c = f^5$ with $f \in F_0$. Then $f$ is integral over the normal ring $k[X_1, X_2]$, so $f \in k[X_1, X_2]$, and unique factorization gives $5 \mid 2$. This is false. We have $\nu(c) = 2 + \phi$. If $(2 + \phi)/5 = i + j\phi$ with $i, j \in \mathbb{Z}$, then $5i = 2$, because $1$ and $\phi$ are linearly independent over $\mathbb{Q}$. This is false. So $\nu(\eta) \notin \Gamma_0$, the extension is not immediate, and $F_0$ is not dense in $F_0(\eta)$ by Lemma 3.45.5, part 2.

(2) We have $\phi^2 = \phi + 1$, so $\phi - 1 = \phi^{-1}$. By induction $\nu(e_{m+1}) = \phi^{2-m} - \phi^{1-m} = \phi^{1-m}(\phi - 1) = \phi^{-m}$. So $0 < \nu(e_{m+1}) < \nu(e_m)$ for $m \ge 0$. Assume that $R_m = k[e_m, e_{m+1}]_{(e_m, e_{m+1})}$, with the regular system of parameters $e_m, e_{m+1}$; this holds for $m = 0$. In Volume 5, Definition 1.1.2, the parameter of smaller value is $e_{m+1}$, and $B = R_m[e_m/e_{m+1}] = R_m[e_{m+2}]$. Since $e_m = e_{m+1}e_{m+2}$ and $\nu(e_{m+2}) > 0$, the center of $\nu$ on $B$ is generated by $e_{m+1}$ and $e_{m+2}$, which is case 2 of Volume 5, Proposition 1.1.3, with $h = Y$. So $R_{m+1} = k[e_{m+1}, e_{m+2}]_{(e_{m+1}, e_{m+2})}$. For the exponents, $c = X_2X_1^2 = e_0^{L_1}e_1^{L_0}$, and $c = e_m^{L_{m+1}}e_{m+1}^{L_m}$ with $e_m = e_{m+1}e_{m+2}$ gives $c = e_{m+1}^{L_{m+1} + L_m}e_{m+2}^{L_{m+1}} = e_{m+1}^{L_{m+2}}e_{m+2}^{L_{m+1}}$. Modulo $5$ the Lucas numbers are $2, 1, 3, 4, 2, 1, \dots$, with the period $4$, because $L_4 = 7$ and $L_5 = 11$ are congruent to $L_0$ and $L_1$. None of them is $0$ modulo $5$.

(3) In $R_m$ the element $c \in F_0^5(c) \setminus F_0^5$ is the monomial $e_m^{L_{m+1}}e_{m+1}^{L_m}$ with the unit $1$, and both exponents are prime to $5$. So the set $S$ of Proposition 14.31.2 has two elements. Its part 2 holds in dimension $2$ with the same proof (Remark 14.31.8).

(4) Let $S$ be such a ring. Then $k[X_1, X_2] \subseteq S$, and $\mathfrak{m}_S \cap k[X_1, X_2] = \mathfrak{m}_\nu \cap k[X_1, X_2] = (X_1, X_2)$, because $\nu(X_1), \nu(X_2) > 0$ and $(X_1, X_2)$ is maximal. So $S$ dominates $R_0$. Its residue field is $k$, so $S$ has the dimension $2$ by the dimension formula, as in the setting of Section 14.31. Theorem 12.5.4 gives $S = R_m$ for some $m$. The local ring of a uniformizing model for $Z$ at the center of $\nu$ is such a ring, and part 3 applies to it.

(5) Volume 5, Corollary 1.2.8, applies to $F_0$. We have $X_2 = \eta^5/X_1^2$, so $F_0(\eta) = k(X_1, \eta)$, which is a field of rational functions in two variables, and Corollary 1.2.8 applies again. $\square$

In each $R_m$ the factorization of Corollary 14.32.5 is $dc = g\,\omega_0$ with $g = e_m^{L_{m+1} - 1}e_{m+1}^{L_m - 1}$ and $\omega_0 = L_{m+1}e_{m+1}\,de_m + L_me_m\,de_{m+1}$. The form $\omega_0$ is primitive, and it vanishes at the closed point. The blow-ups along $\nu$ never remove this zero, because the two exponents stay prime to $5$.

### Remarks

**Remark 14.32.7 (the named case).** In the pair of Theorem 14.27.4, $\eta$ lies in the closure of $k(t) \subseteq E(t)$ (Theorem 14.31.6, part 2). So it is of type (D), and condition (c) of Proposition 14.32.2 holds with elements of $k(t)$. Theorem 14.31.6, part 4, says that $\nu(c - c'^p) < 0$ for each $c' \in E$, which is Lemma 14.32.1, part 1, with $\lambda = 0$. The pair lies in $\mathcal{D}_3$ (Theorem 14.27.4). No other pair of $\mathcal{K}_3(k)$ with a dependent step and $\eta \notin F$ is known to us. So we know no pair of type (N) or (R).

**Remark 14.32.8 (why density does not close the argument).** Assume that $F$ is dense in $F^\natural$. Then for each real $\Lambda$ and each $\mu \in F^\times$ there is $f \in F$ with $\nu((c - f^p)/\mu^p) > \Lambda$, so the candidates of Theorem 14.31.4 exist in $\mathcal{O}$. Three things break. First, Corollary 14.32.5 shows that at a fixed regular local ring $R$ the success of such a candidate depends only on $\mu$, on the content $g$ of $dc$ at $R$, and on the zero of $\omega_0$ at the closed point. The approximation $f$ plays no role, so better approximations of $\eta$ cannot help. Second, the proof of Theorem 14.31.4 takes a state $R_L$ of $L$ from M($L$) and adjoins the variables $t_i = (y_i - c_i)/\mu$, which are transcendental over $L$. For $L = F$ there are no such variables, because $F^\natural/F$ is algebraic. The only candidate is $t_\eta = (\eta - f)/\mu$ with $t_\eta^p = (c - f^p)/\mu^p \in F$. A regular local ring of $F^\natural$ that contains $t_\eta$ and is stable under a multiple of $\partial$ is (Stab), which is equivalent to (Par) by Theorem 14.30.5. And a state of $F$ is a part of M($F$), which is open for the pairs of K3.a and K3.b and is a form of kernel K3 itself (Remark 14.31.7). So the argument with $L = F$ assumes what it should prove. Third, a bootstrap from a weaker model would have to change $R$ until $g/\mu^p$ becomes a unit for some $\mu$, up to $V$, and $\omega_0$ stops vanishing at the closed point. This is a problem of the same kind as local uniformization of $F$, and density gives no input to it. Example 14.32.6 shows that blow-ups along $\nu$ can fail at every step, even in dimension $2$ where local uniformization is known.

**Remark 14.32.9 (where the classes of Question 14.26.18 stand).** Let $(F, \nu)$ be a pair of the classes of Question 14.26.18 with a dependent step of the degree $p$ and $\eta \notin F$. Exactly one of the cases of Lemma 14.32.1 holds. (D) $F$ is dense in $F^\natural$, $E(t)$ is dense in $E(t, \eta)$, and $\Gamma^\natural = \Gamma$. Then (Par) at a ring $R$ is the condition of Theorem 14.32.4 on $dc$, and we cannot prove it. We also cannot prove that the case (D) puts the pair in $\mathcal{D}_3$. Proposition 14.31.5 does so only with a dense presentation and a separability hypothesis. (N) The move is immediate and not dense. Then $\Gamma^\natural = \Gamma$, and Proposition 14.32.3 gives a separable first witness $X^p - b^{p-1}X - c$ with $b \in E$ whose root $a$ satisfies $\nu(a - \eta) > \sup\nu(\eta - F)$. The extension $F(a)/F$ is a dependent Artin-Schreier defect extension outside $h(F)$, so the descent HD($F'/F$) of Definition 14.15.8, which is stated for finite extensions inside $h(F)$, does not apply to it, and we know no descent along it. (R) The move is ramified, $\Gamma^\natural \ne \Gamma$, the group $\Gamma$ is not $p$-divisible, and if $(F^\natural, \nu) \in \mathcal{K}_3(k)$, then $(E^\natural, t)$ is no step with the full group of $F^\natural$ (Proposition 14.29.6, part 4). We could not exclude any of the three cases for the pairs of the classes. So the precise open statement after this section is: for a pair of the classes with a dependent step and $\eta \notin F$, prove (Par) for each finite set in each of the cases (D), (N) and (R), or show that the case does not occur.

**Remark 14.32.10 (question (b) of Remark 14.31.9).** By Corollary 14.31.3, question (b) for a finite set $Z$ is equivalent to (Par) for $Z$. So by Theorem 14.32.4 it is equivalent to the following condition on one form: some uniformizing model of $\nu$ for $Z$, with the local ring $R$ at the center, and some $\theta \in V$ give $\theta\,dc \in \Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k}$. A monomial with exactly one exponent prime to $p$ is one way to produce such a $\theta$, and Corollary 14.32.5 shows which rings can carry one. Question (b) stays open.

### Exercises

1. In Lemma 14.32.1, show directly that in the case (R) the group $\Gamma^\natural$ is $\Gamma + \mathbb{Z}\gamma_0$. Hint: the index of $\Gamma$ in $\Gamma^\natural$ is at most $[F^\natural : F] = p$.
2. In Proposition 14.32.2, show that $E(t)$ can be replaced by each field $L$ with $E(t) \subseteq L \subseteq h(E(t))$.
3. In Proposition 14.32.3, show that the $p$ roots of $P$ have pairwise the distance $\nu(b)$, and that each of them satisfies $\nu(a - \eta) > s$.
4. For $p = 2$, show that (Par) holds at $R$ if and only if $dc \in \mu^2(\Omega_{R/k} \setminus \mathfrak{m}_R\Omega_{R/k})$ for some $\mu \in F^\times$.
5. Show that $L_n^2 - 5F_n^2 = 4(-1)^n$, where $F_n$ are the Fibonacci numbers, and deduce again that no Lucas number is divisible by $5$. Show that for $p = 2$ and for $p = 3$ some Lucas number is divisible by $p$, so Example 14.32.6 needs another $c$ for these primes.

### What this section does not prove

- It does not prove (Par), $\mathrm{D}^\natural$ or local uniformization for any pair of K3.a, K3.b or K3.c, or for any pair of the classes of Question 14.26.18. Part 1 of Question 14.26.18 stays open.
- It does not decide whether $F$ dense in $F^\natural$ gives (Par), and it does not decide which of the cases (D), (N) and (R) occur for the pairs of the classes. It does not prove that the case (D) puts a pair in $\mathcal{D}_3$.
- It does not give a descent along the extension $F(a)/F$ of Proposition 14.32.3.
- Example 14.32.6 lies outside $\mathcal{K}_3(k)$, and its move is ramified. It says nothing on dense moves.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six halves of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.32.1: proved here, given Lemma 14.26.2, Proposition 14.29.6, Lemma 3.45.5 and [Kuh10b, Lemma 2.21, part 1].
- Proposition 14.32.2: proved here, given Lemma 3.45.5, Theorem 4.2.11, part 3, Proposition 14.29.6 and Lemma 14.32.1.
- Proposition 14.32.3: proved here, given Lemmas 14.26.2 and 14.26.7, Theorem 14.26.5, Theorem 4.2.11, part 3, Lemma 3.45.5 and Lemma 14.32.1. The uniqueness of the extension and the immediacy in part 2 rest on [Kuh10b, Proposition 4.3 and Lemma 2.31].
- Theorem 14.32.4: proved here, given Lemma 14.31.1, Volume 5, Lemma 4.4.13, and Volume 1, Proposition 6.2.5.
- Corollary 14.32.5: proved here, given Theorem 14.32.4, Lemma 14.31.1 and [Mat, Theorem 20.3].
- Example 14.32.6: proved here, given Volume 5, Definition 1.1.2, Proposition 1.1.3 and Corollary 1.2.8, Theorem 12.5.4 and Remark 14.31.8. It lies outside $\mathcal{K}_3(k)$.
- Remarks 14.32.7 to 14.32.10: remarks. Question 14.26.18 stays open for each prime $p$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The three cases of Lemma 14.32.1 come from the study of the set $\nu(\eta - F)$ in [Kuh10b, Section 2], where Theorem 2.19 is credited to Kaplansky. The deformation of Proposition 14.32.3 is the one in the proof of [Kuh10b, Proposition 4.3], placed inside a dependent step, where it gives a separable first witness with coefficients in the base $E$. The criterion of Theorem 14.32.4 is the computation of Lemma 14.31.1 combined with the basis of Volume 5, Lemma 4.4.13. We know no source that treats the parameters of the move of a dependent step.

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Lemma 2.16 and the definitions of $\operatorname{dist}(z, K)$ and of $z \sim_K y$ after it, in Lemma 14.32.1 and Proposition 14.32.3; the set $v(z - K)$ and Theorem 2.19, in the remark after Lemma 14.32.1; Lemma 2.21, part 1, in Lemma 14.32.1; Lemma 2.25, Lemma 2.31, the definition of a dependent Artin-Schreier defect extension in Section 4.1, and Proposition 4.3 with its proof, in Proposition 14.32.3; Section 4.2, in the remark after Proposition 14.32.3.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 20.3, as recalled in Section 3.45, in Theorem 14.32.4 and Corollary 14.32.5.
