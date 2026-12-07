---
title: "No seeds in the self-similar family"
nodes: []
sources: [EP, Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## No seeds in the self-similar family

Section 9.110 reduced the existence of a weak Artin-Schreier design at $p = 2$ to the seed problem, Question 9.110.28. A seed is a root in $H$ of negative depth over a base $L$ of the self-similar family of Lemma 9.110.21. By Theorem 9.110.22 one seed gives a whole weak design. This section answers the family part of Question 9.110.28 in the negative. For every pair $(\alpha, \beta)$ of the family, every Artin-Schreier root in $H$ over the base has depth exactly $0$. So no pair of the family has a seed, and Corollary 9.110.17 does not apply over any base of the family.

The proof splits a base $L \subseteq H$ by the classes of exponents modulo $2\Gamma$. Under a mild condition on $p$-bases, the index $[L \cap H^2 : L^2]$ is $1$ or $2$. If it is $1$, the base is *non-graded*, and the depths of the roots in $H$ are bounded below. With the scaling $\mu$ of Lemma 9.110.20 they are then at least $0$. If it is $2$, the base is *graded*, and its roots and depths are those of a field $L^{(1)}$ of the same kind, with the depths doubled. For the family we decide the grading by a parity condition on $\alpha$ and $\beta$, and we show that the chain of fields $L^{(j)}$ stops after finitely many steps. A germ lemma on the coefficients of the elements of the base does the main work.

We prove these things.

- Class components and the dichotomy (Lemma 9.123.1 and Proposition 9.123.2). Under (B0), $[L \cap H^2 : L^2]$ is $1$ or $2$. It is $2$ exactly when $L$ is graded, and then $L^{(1)}$ satisfies (B0) again, is closed if $L$ is, and is $\mu$-stable if $L$ is.
- Non-graded bases (Theorem 9.123.3 and Corollary 9.123.4). Over a closed non-graded base the depths of the roots in $H$ are bounded below. If the base is $\mu$-stable, every such root has depth at least $0$.
- Graded halving (Proposition 9.123.6). Over a graded base, $e \mapsto e^2$ induces a bijection from the roots over $L^{(1)}$ modulo $L^{(1)}$ onto the roots over $L$ modulo $L$, and the depths double.
- The germ lemma (Lemmas 9.123.7 to 9.123.9, Theorem 9.123.10 and Corollary 9.123.11). For $f$ in a base $L_{\alpha,\beta}$ of the family and $\gamma \in \Gamma$, the coefficient of $f$ at $\gamma + \zeta_N$ is eventually constant in $N$.
- The family (Lemmas 9.123.12 and 9.123.13, Theorem 9.123.14 and Corollary 9.123.15). $L_{\alpha,\beta}$ is graded if and only if $a_1$ is even and $b_1 \equiv a_2$ modulo $2$. The halving chain ends at a non-graded base. So no pair of the family has a seed. We work out the pairs $(1, 0)$ and $(\sqrt2, 1)$.
- General bases (Theorem 9.123.16 and Remark 9.123.17). For any $T$ as in Question 9.110.28, a root in $H$ of negative depth needs $[L \cap H^{2^j} : L^{2^j}] = 2^j$ for every $j \ge 1$. The base of Proposition 9.110.19 is graded.

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No statement of this section decides whether R_bi is empty or whether M holds on R_bi.

### Setting

We keep the Setting of Section 9.110 and the data of its Part D. So $p = 2$, $m = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $H = k((t^\Gamma))$, $x_1 = t$, $x_2 = t^{\sqrt2}$ and $K_0 = k(x_1, x_2)$. We put $\lambda = 1 + \sqrt2$ and $\varepsilon = \lambda^{-1} = \sqrt2 - 1$, so $0 < \varepsilon < 1$. The map $\mu$ is the scaling of Lemma 9.110.20. We write $\wp(Y) = Y^2 - Y$, which is $Y^2 + Y$ in characteristic $2$, and $\operatorname{dist}(b, E) = \sup\{\nu(b - e) : e \in E\}$. Closures are taken in $\mathbb{M}$. A closed subfield of $H$ is complete. For $f \in H$ and $\gamma \in \Gamma$, $f_\gamma$ is the coefficient of $t^\gamma$ in $f$.

Classes. Each $\gamma = g_1 + g_2\sqrt2 \in \Gamma$ has the class $[\gamma] = (g_1 \bmod 2, g_2 \bmod 2) \in \mathbb{F}_2^2 = \Gamma/2\Gamma$. We write $[\gamma]_i$ for its $i$-th coordinate. For $e = (e_1, e_2) \in \mathbb{F}_2^2$ we put $x^e = x_1^{e_1}x_2^{e_2}$ with $e_1, e_2 \in \{0, 1\}$, so $[\nu(x^e)] = e$. Let $P$ be the map $(y_1, y_2) \mapsto (y_1, y_1 + y_2)$ of $\mathbb{F}_2^2$. Then $P^2$ is the identity.

Bases. A subfield $L$ of $H$ satisfies (B0) if $x_1, x_2 \in L$ and $L$ has a $p$-basis $(x_1, x_2, s)$, that is, $L = L^2(x_1, x_2, s)$ and $[L : L^2] = 8$. We put $L_0 = L \cap H^2$. The class components $\pi_e$ are defined in Lemma 9.123.1. We call $L$ *graded* if $\pi_e(f) \in L$ for every $f \in L$ and every $e \in \mathbb{F}_2^2$, and *non-graded* if $L_0 = L^2$. By Proposition 9.123.2, part 3, a field with (B0) is graded or non-graded, and not both.

Roots and depths. For a subfield $L$ of $H$ we put
$$\Theta_L = \{b \in H \setminus L : \wp(b) \in L\}, \qquad \operatorname{Dep}(L) = \{\operatorname{dist}(b, L) : b \in \Theta_L\}.$$
The number $\operatorname{dist}(b, L)$ is the *depth* of $b$ over $L$, as in Question 9.110.28. If $L$ is closed and $b \notin L$, the depth is finite. If $\mu(L) = L$, then $\operatorname{dist}(\mu f, L) = \lambda\operatorname{dist}(f, L)$ for every $f \in H$. This is the computation in the proof of Theorem 9.110.22.

The family. As before Lemma 9.110.21, choose $\alpha, \beta \in \Gamma$ with $\beta < \lambda q$, where $q = \alpha/(\lambda - 1)$. We call $(\alpha, \beta)$ a *pair of the family*. We do not call it admissible, because Definition 9.105.37 uses that word for fields. We write $\zeta_n = \zeta_n(\alpha, \beta)$ for the exponents of Lemma 9.110.21, $T_{\alpha,\beta} = \sum_{n \ge 0}t^{\zeta_n}$, and $L_{\alpha,\beta}$ for the closure of $K_0(T_{\alpha,\beta})$. We write $\alpha = a_1 + a_2\sqrt2$ and $\beta = b_1 + b_2\sqrt2$ with integers $a_i, b_i$. Put
$$\Delta = \Delta(\alpha, \beta) = \lambda q - \beta > 0, \qquad \omega = \varepsilon\Delta = q - \varepsilon\beta.$$
Since $\alpha\varepsilon/(1 - \varepsilon) = \alpha/(\lambda - 1) = q$, the sum of the geometric series in the formula for $\zeta_n$ gives
$$\zeta_n = \varepsilon^{n+1}\beta + q(1 - \varepsilon^n) = q - \omega\varepsilon^n \qquad (n \ge 0).$$

Seeds. The word *seed* keeps the meaning of Theorem 9.110.22: an element of $\Theta_L$ of negative depth, where $L = L_{\alpha,\beta}$ is a base of the family. Over any other base we say *root in $H$ of negative depth*.

The constant of Theorem 9.123.3 is called $C_L$, because $C$ is $\operatorname{cl}(\emptyset)$ in Section 9.110.

### Part A. Class components and the dichotomy

The first lemma collects the facts on the classes of exponents that the proofs use.

**Lemma 9.123.1 (class components).** For $i = 1, 2$ and $f = \sum_\gamma f_\gamma t^\gamma \in H$ put $\mathcal{D}_i(f) = \sum_\gamma[\gamma]_if_\gamma t^\gamma$, where $[\gamma]_i \in \mathbb{F}_2 \subseteq k$. For $e \in \mathbb{F}_2^2$ put $\pi_e(f) = \sum_{[\gamma] = e}f_\gamma t^\gamma$. Write $\pi_0 = \pi_{00}$ and $\pi_{\mathrm{odd}}(f) = f - \pi_0(f)$.

1. $\mathcal{D}_i$ is a $k$-linear derivation of $H$, $\operatorname{supp}\mathcal{D}_i(f) \subseteq \operatorname{supp}f$, so $\nu(\mathcal{D}_if) \ge \nu(f)$, and $\mathcal{D}_i(x_j) = \delta_{ij}x_j$.
2. $H^2$ is the set of the $f \in H$ with $\operatorname{supp}f \subseteq 2\Gamma$. It is the common kernel of $\mathcal{D}_1$ and $\mathcal{D}_2$, and both maps are $H^2$-linear.
3. $f = \sum_e\pi_e(f)$ and $\nu(f) = \min_e\nu(\pi_e(f))$. So $\nu(f) \le \nu(\pi_0(f))$ and $\nu(f) \le \nu(\pi_{\mathrm{odd}}(f))$.
4. $\pi_{11}(f) = \mathcal{D}_1\mathcal{D}_2f$, $\pi_{10}(f) = \mathcal{D}_1f + \mathcal{D}_1\mathcal{D}_2f$, $\pi_{01}(f) = \mathcal{D}_2f + \mathcal{D}_1\mathcal{D}_2f$ and $\pi_{00}(f) = f + \mathcal{D}_1f + \mathcal{D}_2f + \mathcal{D}_1\mathcal{D}_2f$.
5. $\pi_e(f) = x^eh$ with $h \in H^2$. The maps $\pi_e$ and $\pi_{\mathrm{odd}}$ are $H^2$-linear.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It is elementary.

This statement is not in Lean.

*Proof.* (1) The class map is additive, so $[\gamma + \gamma']_i = [\gamma]_i + [\gamma']_i$ in $\mathbb{F}_2$. The coefficient of $fg$ at $\delta$ is the finite sum of the $f_\gamma g_{\gamma'}$ over $\gamma + \gamma' = \delta$. We multiply it by $[\delta]_i = [\gamma]_i + [\gamma']_i$ and get the coefficient of $\mathcal{D}_i(f)g + f\mathcal{D}_i(g)$ at $\delta$. The claim on supports is clear. The values follow from $[1] = (1, 0)$ and $[\sqrt2] = (0, 1)$.

(2) In characteristic $2$, $f^2 = \sum_\gamma f_\gamma^2t^{2\gamma}$, so $\operatorname{supp}f^2 \subseteq 2\Gamma$. Conversely, let $h \in H$ have its support in $2\Gamma$. The field $k$ is perfect, so $h$ is the square of $\sum_\gamma h_{2\gamma}^{1/2}t^\gamma$, whose support is well ordered. A series lies in the kernel of $\mathcal{D}_1$ and $\mathcal{D}_2$ exactly when every exponent of its support has the class $(0, 0)$, that is, lies in $2\Gamma$. A derivation $\mathcal{D}$ with $\mathcal{D}(H^2) = 0$ satisfies $\mathcal{D}(cf) = c\mathcal{D}(f)$ for $c \in H^2$.

(3) The supports of the $\pi_e(f)$ are pairwise disjoint.

(4) $\mathcal{D}_1\mathcal{D}_2f = \sum_\gamma[\gamma]_1[\gamma]_2f_\gamma t^\gamma = \pi_{11}(f)$, $\mathcal{D}_1f = \pi_{10}(f) + \pi_{11}(f)$ and $\mathcal{D}_2f = \pi_{01}(f) + \pi_{11}(f)$. This gives the first three formulas. The fourth follows from $f = \pi_{00}(f) + \pi_{10}(f) + \pi_{01}(f) + \pi_{11}(f)$, since $3\mathcal{D}_1\mathcal{D}_2f = \mathcal{D}_1\mathcal{D}_2f$ in characteristic $2$.

(5) The exponent $\nu(x^e)$ has the class $e$. So $x^{-e}\pi_e(f)$ has its support in $2\Gamma$, and it lies in $H^2$ by part 2. Let $c \in H^2$. Multiplication by $c$ does not change the class of an exponent, so $c\pi_e(f)$ has its support in the class $e$. The sum of the $c\pi_e(f)$ is $cf$, and the decomposition of part 3 is unique. So $\pi_e(cf) = c\pi_e(f)$, and $\pi_{\mathrm{odd}}(cf) = c\pi_{\mathrm{odd}}(f)$. $\square$

**Proposition 9.123.2 (the dichotomy).** Let $L$ satisfy (B0).

1. $L^2 \subseteq L_0$, $[L : L_0] \ge 4$, and $[L_0 : L^2]$ is $1$ or $2$.
2. If $[L_0 : L^2] = 2$, then $\mathcal{D}_1(L) \subseteq L$ and $\mathcal{D}_2(L) \subseteq L$, $L$ is graded, $L = \bigoplus_ex^eL_0$, and $L_0 = L^2(\eta)$ for every $\eta \in L_0 \setminus L^2$.
3. If $L$ is graded, then $[L_0 : L^2] = 2$. So $L$ is graded if and only if $L_0 \ne L^2$, and $L$ is non-graded if and only if it is not graded.
4. Let $L$ be graded, and put $L^{(1)} = \{h \in H : h^2 \in L_0\}$. Then $L^{(1)} = L(\eta^{1/2})$ for every $\eta \in L_0 \setminus L^2$, $[L^{(1)} : L] = 2$ and $(L^{(1)})^2 = L_0$. The field $L^{(1)}$ satisfies (B0) with the $p$-basis $(x_1, x_2, \eta^{1/2})$. If $L$ is closed, so is $L^{(1)}$. If $\mu(L) = L$, then $\mu(L^{(1)}) = L^{(1)}$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It is elementary.

This statement is not in Lean.

*Proof.* (1) Clearly $L^2 \subseteq L \cap H^2$. Let $\sum_ec_ex^e = 0$ with $c_e \in H^2$. The term $c_ex^e$ has its support in the class $e$, so each term is $0$. So the four monomials $x^e$ are linearly independent over $H^2$, and so over $L_0$. They lie in $L$, so $[L : L_0] \ge 4$. Since $8 = [L : L^2] = [L : L_0][L_0 : L^2]$, the index $[L_0 : L^2]$ is at most $2$.

(2) The eight monomials $x_1^{e_1}x_2^{e_2}s^{e_3}$ with $e \in \{0, 1\}^3$ generate $L$ over $L^2$, and $[L : L^2] = 8$. So they form a basis, and $L$ is the quotient of $L^2[X_1, X_2, S]$ by the ideal of $X_1^2 - x_1^2$, $X_2^2 - x_2^2$ and $S^2 - s^2$. The formal partial derivatives are $L^2$-linear derivations of the polynomial ring. In characteristic $2$ they kill the three generators of the ideal, so they map the ideal into itself. So they induce derivations $\partial_1, \partial_2, \partial_s$ of $L$ that kill $L^2$, with $\partial_a(b) = 1$ if $a = b$ and $\partial_a(b) = 0$ otherwise, for $a, b \in \{x_1, x_2, s\}$. An element of $L$ killed by all three lies in $L^2$, as we see from its coordinates in the basis.

Let $\mathcal{D} : L \to H$ be a derivation that kills $L^2$. Then $\mathcal{D} = \mathcal{D}(x_1)\partial_1 + \mathcal{D}(x_2)\partial_2 + \mathcal{D}(s)\partial_s$ on $L$, since both sides are derivations that kill $L^2$ and agree on $x_1, x_2, s$, and these elements generate $L$ over $L^2$. The restriction of $\mathcal{D}_i$ to $L$ kills $L^2 \subseteq H^2$. By Lemma 9.123.1, part 1, we get on $L$
$$\mathcal{D}_i = x_i\partial_i + g_i\partial_s, \qquad g_i = \mathcal{D}_i(s) \in H.$$
Let $\eta \in L_0 \setminus L^2$. Then $\mathcal{D}_i(\eta) = 0$, so $x_i\partial_i(\eta) = g_i\partial_s(\eta)$ in characteristic $2$. If $\partial_s(\eta) = 0$, then $\partial_1(\eta) = \partial_2(\eta) = 0$, and $\eta \in L^2$. This is false. So $\partial_s(\eta) \ne 0$, and $g_i = x_i\partial_i(\eta)/\partial_s(\eta)$ lies in $L$. So $\mathcal{D}_i(L) \subseteq L$. By Lemma 9.123.1, part 4, $\pi_e(f) \in L$ for every $f \in L$, so $L$ is graded. By Lemma 9.123.1, part 5, $x^{-e}\pi_e(f)$ lies in $L \cap H^2 = L_0$. So $L = \sum_ex^eL_0$, and the sum is direct by part 1. Since $[L_0 : L^2] = 2$ and $\eta \notin L^2$, $L_0 = L^2(\eta)$.

(3) Let $L$ be graded and $f \in L$. As in part 2, $x^{-e}\pi_e(f) \in L_0$, so $L = \bigoplus_ex^eL_0$ and $[L : L_0] = 4$. So $[L_0 : L^2] = 2$. Together with part 2, $L$ is graded if and only if the index is $2$. By part 1 the other case is $L_0 = L^2$.

(4) Squaring is a field isomorphism of $H$ onto $H^2$. So $L^{(1)}$ is a field, $L \subseteq L^{(1)}$, and $(L^{(1)})^2 = L_0$, because $L_0 \subseteq H^2$. By part 2, $L_0 = L^2 + L^2\eta$. Taking square roots gives $L^{(1)} = L + L\eta^{1/2} = L(\eta^{1/2})$. Since $\eta \notin L^2$, $\eta^{1/2} \notin L$, so $[L^{(1)} : L] = 2$. Then $[L^{(1)} : (L^{(1)})^2] = [L^{(1)} : L][L : L_0] = 8$. By part 2, $L_0(x_1, x_2)$ contains $\sum_ex^eL_0 = L$, so $(L^{(1)})^2(x_1, x_2, \eta^{1/2}) = L_0(x_1, x_2)(\eta^{1/2}) = L^{(1)}$. So $(x_1, x_2, \eta^{1/2})$ is a $p$-basis of $L^{(1)}$. Let $L$ be closed. The set $H^2$ is closed in $H$ by Lemma 9.123.1, part 2, so $L_0$ is closed. If $h_n \in L^{(1)}$ and $h_n \to h$, then $h_n^2 \to h^2$, so $h^2 \in L_0$ and $h \in L^{(1)}$. Let $\mu(L) = L$. The map $\mu$ is a field automorphism of $H$, so $\mu(H^2) = H^2$ and $\mu(L_0) = L_0$. For $h \in L^{(1)}$ we get $\mu(h)^2 = \mu(h^2) \in L_0$, so $\mu(L^{(1)}) \subseteq L^{(1)}$. The same argument with $\mu^{-1}$ gives equality. $\square$

### Part B. Non-graded bases

Over a non-graded base the odd part of an element controls its distance from the squares. This bounds the depths from below.

**Theorem 9.123.3 (depths over non-graded bases).** Let $L$ be a closed subfield of $H$ with $x_1 \in L$, $[L : L^2]$ finite and $L \cap H^2 = L^2$. Then there is a real number $C_L \ge 0$ with these properties.

1. $\nu(\pi_{\mathrm{odd}}(l)) \le \operatorname{dist}(l, L^2) + C_L$ for every $l \in L \setminus L^2$.
2. $\operatorname{dist}(f^2, L) \le 2\operatorname{dist}(f, L) + C_L$ for every $f \in H$.
3. Every $b \in \Theta_L$ satisfies $\operatorname{dist}(b, L) \ge -C_L$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It uses one outside fact: on a finite dimensional vector space over a complete field of rank one, all norms are equivalent [Kuh-book].

This statement is not in Lean.

*Proof.* (1) The field $L$ is closed in the complete field $H$, so it is complete. Squaring is a bijection of $L$ onto $L^2$ with $\nu(f^2) = 2\nu(f)$. So $L^2$ is complete, and it is closed in $L$. Its valuation is not trivial, since $\nu(x_1^2) = 2$. Let $W = L/L^2$. It is a finite dimensional vector space over $L^2$, and we use the absolute value $|c| = 2^{-\nu(c)}$ on $L^2$. We define two functions on $W$.

- $A([l]) = 2^{-\operatorname{dist}(l, L^2)}$. This is the quotient norm of the norm $2^{-\nu}$ on $L$. It is a norm, because $L^2$ is closed in $L$.
- $B([l]) = 2^{-\nu(\pi_{\mathrm{odd}}(l))}$. It is well defined, since $\pi_{\mathrm{odd}}(c) = 0$ for $c \in H^2$. It is ultrametric, since $\pi_{\mathrm{odd}}$ is additive. By Lemma 9.123.1, part 5, $B(c[l]) = |c|B([l])$ for $c \in L^2$. If $B([l]) = 0$, then $\pi_{\mathrm{odd}}(l) = 0$, so $l \in L \cap H^2 = L^2$ and $[l] = 0$. So $B$ is a norm.

All norms on $W$ are equivalent [Kuh-book]. So $A \le KB$ for some real $K \ge 1$. With $C_L = \log_2K$ this is part 1.

(2) If $f \in L$, both sides are $\infty$. Let $f \notin L$. Then $d = \operatorname{dist}(f, L)$ is finite, since $L$ is closed. Let $l \in L$. If $l = m^2$ with $m \in L$, then $\nu(f^2 - l) = 2\nu(f - m) \le 2d$. Otherwise $D = \operatorname{dist}(l, L^2)$ is finite. Since $\pi_{\mathrm{odd}}(f^2) = 0$, Lemma 9.123.1, part 3, and part 1 give
$$\nu(f^2 - l) \le \nu(\pi_{\mathrm{odd}}(l)) \le D + C_L.$$
Let $\epsilon > 0$, and take $c = m^2 \in L^2$ with $\nu(l - c) > D - \epsilon$. Then $\nu(f^2 - c) = 2\nu(f - m) \le 2d$. Suppose that $\nu(f^2 - l) > 2d$. Then $2d \ge \nu(f^2 - c) \ge \min(\nu(f^2 - l), \nu(l - c))$ forces $\nu(l - c) \le 2d$. So $D < 2d + \epsilon$, and $\nu(f^2 - l) \le D + C_L < 2d + C_L + \epsilon$. In all cases $\nu(f^2 - l) \le 2d + C_L + \epsilon$. We take the supremum over $l$, and then let $\epsilon \to 0$.

(3) Let $a = \wp(b) \in L$ and $d = \operatorname{dist}(b, L)$, which is finite. Since $b^2 = b + a$ with $a \in L$, $\operatorname{dist}(b^2, L) = d$. Part 2 gives $d \le 2d + C_L$, so $d \ge -C_L$. $\square$

**Corollary 9.123.4 (non-graded bases that are stable under $\mu$).** Let $L$ be as in Theorem 9.123.3.

1. If $\mu(L) = L$, then every $b \in \Theta_L$ has $\operatorname{dist}(b, L) \ge 0$.
2. If $\mu(L) = L$ and $L$ is the closure of $K_0(t_2)$ for some $t_2$ as in Lemma 9.110.16, then $\operatorname{Dep}(L) \subseteq \{0\}$. So no element of $L$ has a root in $H$ of negative depth over $L$.
3. If $L$ is the closure of $K_0(t_2)$ for some $t_2$ as in Lemma 9.110.16, then $\operatorname{Dep}(L)$ is bounded below by $-C_L$, so the hypothesis of Corollary 9.110.17 fails over $L$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It is relative to Theorem 9.123.3 and, in part 2, to Lemma 9.110.16, part 2.

This statement is not in Lean.

*Proof.* (1) Let $b \in \Theta_L$ have depth $d < 0$. For $n \ge 1$, $\mu^n(b) \in H$, and $\mu^n(b) \notin L$ since $\mu^{-n}(L) = L$. The map $\mu$ is a field automorphism, so $\wp(\mu^nb) = \mu^n(\wp(b)) \in L$. So $\mu^n(b) \in \Theta_L$, with the depth $\lambda^nd$ (Setting). For large $n$ this is less than $-C_L$, against Theorem 9.123.3, part 3.

(2) Part 1 and Lemma 9.110.16, part 2, which gives $\operatorname{dist}(b, L) \le 0$.

(3) This is Theorem 9.123.3, part 3. $\square$

**Remark 9.123.5 (comparison with the depth lemma).** Lemma 9.105.34 bounds the depth of a root that lies in a closed field $N$ with $N = N^p(y)$, where $y = (x, t_2)$. Theorem 9.123.3 assumes only that the roots lie in $H$. The field $H$ does not have the $p$-basis $y$: by Lemma 9.123.1, part 5, $H = \bigoplus_ex^eH^2$, so $[H : H^2] = 4$, with the $p$-basis $(x_1, x_2)$. The hypothesis $L \cap H^2 = L^2$ takes the place of $N = N^p(y)$. Theorem 9.123.3 does not use $x_2$ or a $p$-basis of $L$. Its constant comes from the equivalence of norms, so it is not explicit. No explicit value is needed below, because $\mu$ forces the depth up to $0$.

Status: a remark of this project from the cp3s research notes, checked by the referee report on them.

This statement is not in Lean.

### Part C. Graded bases

Over a graded base, the roots in $H$ are squares up to elements of the base. This reduces them to roots over $L^{(1)}$.

**Proposition 9.123.6 (graded halving).** Let $L$ satisfy (B0), and let $L$ be closed and graded. Let $L^{(1)}$ be as in Proposition 9.123.2, part 4.

1. For every $e \in H$, $\operatorname{dist}(e^2, L) = 2\operatorname{dist}(e, L^{(1)})$.
2. Let $b \in H$ with $\wp(b) = a \in L$. Then $\pi_{\mathrm{odd}}(b) = \pi_{\mathrm{odd}}(a)$ lies in $L$, $\pi_0(b) = e^2$ for a unique $e \in H$, and $\wp(e) = \pi_0(a)^{1/2} + \pi_{\mathrm{odd}}(a)$ lies in $L^{(1)}$. Also $b \in L$ if and only if $e \in L^{(1)}$, and $\operatorname{dist}(b, L) = 2\operatorname{dist}(e, L^{(1)})$.
3. If $e \in \Theta_{L^{(1)}}$, then $e^2 \in \Theta_L$, $\wp(e^2) = \wp(e)^2$, and $\operatorname{dist}(e^2, L) = 2\operatorname{dist}(e, L^{(1)})$.
4. The map $e \mapsto e^2$ induces a bijection from $\Theta_{L^{(1)}}$ modulo $L^{(1)}$ onto $\Theta_L$ modulo $L$, and $\operatorname{Dep}(L) = 2\operatorname{Dep}(L^{(1)})$. In particular some element of $L$ has a root in $H$ of negative depth over $L$ if and only if some element of $L^{(1)}$ has a root in $H$ of negative depth over $L^{(1)}$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It is elementary. The referee report asks for the form of part 4 with roots of negative depth over $L^{(1)}$, not seeds, and we state it in that form.

This statement is not in Lean.

*Proof.* (1) Let $l \in L$. By Lemma 9.123.1, part 3, $\nu(e^2 - l) \le \nu(\pi_0(e^2 - l)) = \nu(e^2 - \pi_0(l))$. Since $L$ is graded, $\pi_0(l) \in L \cap H^2 = L_0$, so $\pi_0(l) = m^2$ with $m \in L^{(1)}$. Then $\nu(e^2 - \pi_0(l)) = 2\nu(e - m) \le 2\operatorname{dist}(e, L^{(1)})$. So $\operatorname{dist}(e^2, L) \le 2\operatorname{dist}(e, L^{(1)})$. Conversely, for $m \in L^{(1)}$ we have $m^2 \in L_0 \subseteq L$ and $\nu(e^2 - m^2) = 2\nu(e - m)$.

(2) We compare the class components of the two sides of $b^2 + b = a$. Since $b^2 \in H^2$, the odd components give $\pi_{\mathrm{odd}}(b) = \pi_{\mathrm{odd}}(a)$, and this lies in $L$ because $L$ is graded. The component of class $(0, 0)$ gives $b^2 + \pi_0(b) = \pi_0(a)$. So $\pi_0(b) = \pi_0(a) + b^2$ lies in $H^2$, and $\pi_0(b) = e^2$ for a unique $e \in H$. Then $b = e^2 + \pi_{\mathrm{odd}}(a)$ and $b^2 = e^4 + \pi_{\mathrm{odd}}(a)^2$. So $e^4 + \pi_{\mathrm{odd}}(a)^2 + e^2 = \pi_0(a)$, that is, $(e^2 + e + \pi_{\mathrm{odd}}(a))^2 = \pi_0(a)$. This gives $\wp(e) = \pi_0(a)^{1/2} + \pi_{\mathrm{odd}}(a)$. Here $\pi_{\mathrm{odd}}(a) \in L \subseteq L^{(1)}$, and $\pi_0(a) \in L_0$, so $\pi_0(a)^{1/2} \in L^{(1)}$. Since $b - e^2 = \pi_{\mathrm{odd}}(a) \in L$, $b \in L$ if and only if $e^2 \in L$, that is, $e^2 \in L_0$, that is, $e \in L^{(1)}$. Also $\operatorname{dist}(b, L) = \operatorname{dist}(e^2, L) = 2\operatorname{dist}(e, L^{(1)})$ by part 1.

(3) $\wp(e^2) = \wp(e)^2$ lies in $(L^{(1)})^2 = L_0 \subseteq L$. Part 1 gives the depth. It is finite, since $L^{(1)}$ is closed (Proposition 9.123.2, part 4) and $e \notin L^{(1)}$. So $e^2 \notin L$.

(4) By part 3 the map sends $\Theta_{L^{(1)}}$ into $\Theta_L$. If $e - e' \in L^{(1)}$, then $e^2 - e'^2 = (e - e')^2 \in L_0 \subseteq L$. If $e^2 - e'^2 \in L$, then $(e - e')^2 \in L \cap H^2 = L_0$, so $e - e' \in L^{(1)}$. So the map is well defined and injective modulo $L^{(1)}$ and $L$. Let $b \in \Theta_L$, and let $e$ be as in part 2. Then $e \notin L^{(1)}$ and $\wp(e) \in L^{(1)}$, so $e \in \Theta_{L^{(1)}}$, and $b \equiv e^2$ modulo $L$. So the map is onto. The depth of an element depends only on its class modulo the base, and parts 2 and 3 give $\operatorname{Dep}(L) = 2\operatorname{Dep}(L^{(1)})$. $\square$

### Part D. The germ lemma

In this part we fix a pair $(\alpha, \beta)$ of the family, and we write $T = T_{\alpha,\beta}$ and $L = L_{\alpha,\beta}$. For an integer $k \ge 0$ put $T_k = \sum_{n < k}t^{\zeta_n} \in K_0$ and $r_k = T - T_k$. Then $\nu(r_k) = \zeta_k$. The exponents of $T$ are $\zeta_n = q - \omega\varepsilon^n$, so the exponents of a power of $r_k$ are sums of terms $q - \omega\varepsilon^n$. The next two lemmas count the solutions of the resulting equations.

**Lemma 9.123.7 (finiteness).** Let $S$ be a finite nonempty set, let $w_s > 0$ be real numbers for $s \in S$, and let $c$ be real. Then only finitely many tuples $(a_s)_{s \in S}$ of integers $a_s \ge 0$ satisfy $\sum_{s \in S}w_s\varepsilon^{a_s} = c$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It is elementary.

This statement is not in Lean.

*Proof.* Suppose that there are infinitely many solutions. Choose a sequence of pairwise distinct solutions. We pass to a subsequence along which each coordinate is either constant, with the value $b_s$ for $s \in S_1$, or tends to $\infty$, for $s \in S_2$. The solutions are distinct, so $S_2$ is not empty. Letting the index go to $\infty$ gives $\sum_{s \in S_1}w_s\varepsilon^{b_s} = c$. We subtract this from the equation for one member of the subsequence and get $\sum_{s \in S_2}w_s\varepsilon^{a_s} = 0$. All the terms are positive, and $S_2$ is not empty. This is false. $\square$

**Lemma 9.123.8 (splitting).** Let $S$ be a finite nonempty set of integers $s \ge 0$, let $\xi$ be real, and let $k \ge 0$ be an integer. For $N \ge 0$ let $\mathrm{Sol}(N)$ be the set of tuples $(n_s)_{s \in S}$ of integers $n_s \ge k$ with
$$\sum_{s \in S}2^s\varepsilon^{n_s} - \varepsilon^N = \xi. \qquad (*)$$
For $S_1 \subseteq S$ let $A_1(S_1)$ be the set of tuples $(b_s)_{s \in S_1}$ of integers $b_s \ge k$ with $\sum_{s \in S_1}2^s\varepsilon^{b_s} = \xi$. So $A_1(\emptyset)$ has one element if $\xi = 0$ and is empty otherwise. For $S_2 \subseteq S$ let $A_2(S_2)$ be the set of tuples $(a_s)_{s \in S_2}$ of integers $a_s \ge 0$ with $\sum_{s \in S_2}2^s\varepsilon^{a_s} = 1$. So $A_2(\emptyset)$ is empty. All these sets are finite, and there is $N_0$ such that for all $N \ge N_0$
$$|\mathrm{Sol}(N)| = \sum_{S = S_1 \sqcup S_2}|A_1(S_1)|\,|A_2(S_2)|.$$
In particular $|\mathrm{Sol}(N)|$ does not depend on $N$ for $N \ge N_0$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct, with one repair, which we apply: $N_0 \ge k$. It is elementary.

This statement is not in Lean.

*Proof.* The sets $A_1(S_1)$ and $A_2(S_2)$ are finite by Lemma 9.123.7, and so is each $\mathrm{Sol}(N)$, since $(*)$ says $\sum_s2^s\varepsilon^{n_s} = \xi + \varepsilon^N$. Choose $N_0 \ge k$ larger than every $b_s$ of every element of every $A_1(S_1)$. For $N \ge N_0$ define $\Psi_N$ on the disjoint union of the sets $A_1(S_1) \times A_2(S_2)$, over the partitions $S = S_1 \sqcup S_2$, by $n_s = b_s$ for $s \in S_1$ and $n_s = N + a_s$ for $s \in S_2$. Then $n_s \ge k$, because $b_s \ge k$ and $N + a_s \ge N_0 \ge k$. Also $(*)$ holds, since $\sum_{s \in S_2}2^s\varepsilon^{N + a_s} = \varepsilon^N$. So $\Psi_N$ maps into $\mathrm{Sol}(N)$. It is injective: on its image, $S_2 = \{s : n_s \ge N\}$, because $b_s < N_0 \le N$, and then $b$ and $a$ are read off.

We show that $\Psi_N$ is onto for large $N$. Otherwise there are infinitely many $N \ge N_0$ with a solution $n^{(N)} \in \mathrm{Sol}(N)$ outside the image of $\Psi_N$. We pass to a subsequence along which each coordinate is either constant, with the value $b_s$ for $s \in S_1$, or tends to $\infty$, for $s \in S_2$. Letting $N \to \infty$ in $(*)$ gives $\sum_{s \in S_1}2^s\varepsilon^{b_s} = \xi$, so $b \in A_1(S_1)$. Then $(*)$ gives $\sum_{s \in S_2}2^s\varepsilon^{n_s - N} = 1$ for each member of the subsequence. So $S_2$ is not empty. Each term is positive and at most $1$, so $\varepsilon^{n_s - N} \le 1$ and $n_s - N \ge 0$. So $a = (n_s - N)_{s \in S_2}$ lies in $A_2(S_2)$, and $n^{(N)} = \Psi_N(b, a)$. This is false. We enlarge $N_0$ so that $\Psi_N$ is onto for all $N \ge N_0$. $\square$

The next lemma writes an element of $K_0(T)$ as a power series in $r_k$. It is the only place where Kaplansky's lemma enters.

**Lemma 9.123.9 (Taylor expansion).** For every $f \in K_0(T)$ there are an integer $k \ge 1$ and elements $c_i \in K_0$, for $i \ge 0$, with $\nu(c_i) + i\zeta_k \to \infty$ and
$$f = \sum_{i \ge 0}c_ir_k^i,$$
where the series converges in $H$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct, with one repair, which we apply: the bound on the coefficients of the inverse contains the constant $-\nu(Q(T_k))$. It is relative to Lemma 3.58.3, part 4 ([Kap42]), and to Lemma 9.5.47, through Lemma 9.110.21, part 3.

This statement is not in Lean.

*Proof.* For $1 \le k < l$ we have $\nu(T_l - T_k) = \zeta_k$, and the $\zeta_k$ increase strictly. So $(T_k)_{k \ge 1}$ is a pCs in $K_0$ in the sense of Definition 3.58.1, with $\gamma_k = \zeta_k$. It has the limit $T$, since $\nu(T - T_k) = \zeta_k$. It is of transcendental type. Indeed, let $Q \in K_0[X]$ be nonzero. Then $Q(T_k) \to Q(T)$ in $H$, and $Q(T) \ne 0$, because $T$ is transcendental over $K_0$ (Lemma 9.110.21, part 3, through Lemma 9.5.47). So $\nu(Q(T_k))$ is eventually equal to $\nu(Q(T))$.

For $k \ge 1$ let $\mathcal{P}_k$ be the set of formal series $g = \sum_{i \ge 0}g_iR^i$ with $g_i \in K_0$ and $\nu(g_i) + i\zeta_k \to \infty$, and put $w_k(g) = \min_i(\nu(g_i) + i\zeta_k)$. Then $\mathcal{P}_k$ is a subring of $K_0[[R]]$, and $w_k(gh) \ge w_k(g) + w_k(h)$. The map $\mathrm{ev}(g) = \sum_ig_ir_k^i$ is well defined, since $\nu(g_ir_k^i) = \nu(g_i) + i\zeta_k \to \infty$. It is a ring homomorphism $\mathcal{P}_k \to H$ with $\nu(\mathrm{ev}(g)) \ge w_k(g)$, because products of convergent series in the complete ultrametric field $H$ are Cauchy products. For a polynomial $Q \in K_0[X]$, the Hasse derivatives of Definition 3.58.1, part 4, give $Q(T) = Q(T_k + r_k) = \mathrm{ev}(\tilde Q)$ with $\tilde Q = \sum_iQ^{[i]}(T_k)R^i$.

Write $f = P(T)/Q(T)$ with $P, Q \in K_0[X]$ and $Q \ne 0$, and let $d = \deg Q$. If $d = 0$, put $g = Q^{-1}$. Let $d \ge 1$. By Lemma 3.58.3, part 4, there is $k \ge 1$ with $\nu(Q(T_k)) < \nu(Q^{[i]}(T_k)) + i\zeta_k$ for each $i \ge 1$. Then $\tilde Q = Q(T_k)(1 + \eta)$, where $\eta = \sum_{i=1}^dQ(T_k)^{-1}Q^{[i]}(T_k)R^i$ has no constant term and $w_k(\eta) > 0$. Put
$$g = Q(T_k)^{-1}\sum_{m \ge 0}(-\eta)^m.$$
The coefficient of $R^i$ in $\eta^m$ is $0$ unless $m \le i \le md$. So each coefficient $g_i$ is a finite sum, and $g$ is a well defined element of $K_0[[R]]$ with $\tilde Qg = 1$. The coefficient of $R^i$ in $\eta^m$ has a value at least $mw_k(\eta) - i\zeta_k$, and $m \ge i/d$ when it is nonzero. So
$$\nu(g_i) + i\zeta_k \ge -\nu(Q(T_k)) + \frac{i}{d}\,w_k(\eta),$$
which tends to $\infty$. So $g \in \mathcal{P}_k$, and $\mathrm{ev}(g)\,Q(T) = \mathrm{ev}(g\tilde Q) = 1$. In both cases $f = \mathrm{ev}(\tilde P)\,\mathrm{ev}(g) = \mathrm{ev}(\tilde Pg)$ with $\tilde Pg \in \mathcal{P}_k$, and the coefficients $c_i$ of $\tilde Pg$ have the required form. $\square$

**Theorem 9.123.10 (the germ lemma).** Let $(\alpha, \beta)$ be a pair of the family, and let $L = L_{\alpha,\beta}$. For every $f \in L$ and every $\gamma \in \Gamma$, the sequence $N \mapsto f_{\gamma + \zeta_N}$ is eventually constant.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct, with one repair of notation, which we apply: the element of $K_0(T)$ in Step 1 is called $f'$. It is relative to Lemma 9.123.9 and Lemma 9.110.23.

This statement is not in Lean.

*Proof.* Step 1 (reduction to $K_0(T)$). The points $\gamma + \zeta_N$ all lie below $\gamma + q$. The field $L$ is the closure of $K_0(T)$, so there is $f' \in K_0(T)$ with $\nu(f - f') > \gamma + q$. Then $f$ and $f'$ have the same coefficients at all the points $\gamma + \zeta_N$. So it is enough to prove the claim for $f'$.

Step 2 (finitely many contributions). Let $f' = \sum_ic_ir_k^i$ as in Lemma 9.123.9. Let $F$ be the set of pairs $(i, \delta)$ with $\delta \in \operatorname{supp}(c_i)$ and $\delta + i\zeta_k \le \gamma + q$. The set $F$ is finite. Indeed, only finitely many $i$ have $\nu(c_i) + i\zeta_k \le \gamma + q$, and for each such $i$ the set $\operatorname{supp}(c_i) \cap [\nu(c_i), \gamma + q - i\zeta_k]$ is finite by Lemma 9.110.23. A term $t^\delta r_k^i$ with $(i, \delta) \notin F$ has all its exponents above $\gamma + q$. So for all $N$
$$f'_{\gamma + \zeta_N} = \sum_{(i, \delta) \in F}(c_i)_\delta\,[r_k^i]_{\gamma + \zeta_N - \delta},$$
where $[g]_Y$ denotes the coefficient of $t^Y$ in $g$.

Step 3 (the coefficients of $r_k^i$). Let $(i, \delta) \in F$. If $i = 0$, then $[r_k^0]_Y$ is $1$ for $Y = 0$ and $0$ otherwise. The $\zeta_N$ are pairwise distinct, so $\gamma + \zeta_N - \delta = 0$ for at most one $N$, and the term is eventually $0$. Let $i \ge 1$, and let $S$ be the set of the binary digits of $i$, so $i = \sum_{s \in S}2^s$. In characteristic $2$, squaring a series squares each term, so $r_k^{2^s} = \sum_{n \ge k}t^{2^s\zeta_n}$ and
$$r_k^i = \prod_{s \in S}\ \sum_{n \ge k}t^{2^s\zeta_n}.$$
So $[r_k^i]_Y$ is the number, modulo $2$, of the tuples $(n_s)_{s \in S}$ of integers $n_s \ge k$ with $\sum_{s \in S}2^s\zeta_{n_s} = Y$. Put $Y = \gamma + \zeta_N - \delta$ and $\zeta_n = q - \omega\varepsilon^n$. Since $\sum_s2^s = i$, the equation becomes
$$iq - \omega\sum_{s \in S}2^s\varepsilon^{n_s} = \gamma + q - \omega\varepsilon^N - \delta,$$
which is $(*)$ of Lemma 9.123.8 with $\xi = ((i - 1)q + \delta - \gamma)/\omega$. By Lemma 9.123.8, $[r_k^i]_{\gamma + \zeta_N - \delta}$ is constant for $N \ge N_0(i, \delta)$. The set $F$ is finite, so the sum of Step 2 is eventually constant. $\square$

**Corollary 9.123.11 (graded bases of the family).** Let $(\alpha, \beta)$ be a pair of the family. If $L_{\alpha,\beta}$ is graded, then the class $[\zeta_N]$ is eventually constant.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It is relative to Theorem 9.123.10.

This statement is not in Lean.

*Proof.* Let $T = T_{\alpha,\beta}$. Since $L_{\alpha,\beta}$ is graded, $\pi_e(T) \in L_{\alpha,\beta}$ for every $e$, so $\mathcal{D}_1(T) = \pi_{10}(T) + \pi_{11}(T)$ and $\mathcal{D}_2(T) = \pi_{01}(T) + \pi_{11}(T)$ lie in $L_{\alpha,\beta}$. The $\zeta_n$ are pairwise distinct, so the coefficient of $\mathcal{D}_i(T)$ at $\zeta_N$ is $[\zeta_N]_i$. Theorem 9.123.10 with $\gamma = 0$, for $i = 1$ and $i = 2$, gives the claim. $\square$

### Part E. The family

Now we decide the grading of each base of the family and follow the chain of halvings to its end.

**Lemma 9.123.12 (classes and grading in the family).** Let $(\alpha, \beta)$ be a pair of the family, and put $c_n = [\zeta_n]$.

1. $c_0 = P([\beta])$, and $c_n = P([\alpha] + c_{n-1})$ for $n \ge 1$.
2. These conditions are equivalent: $(c_n)$ is eventually constant; $(c_n)$ is constant; $a_1$ is even and $b_1 \equiv a_2$ modulo $2$. In that case $c_n = c = (b_1, b_1 + b_2)$ modulo $2$ for all $n$. We say that $(\alpha, \beta)$ has *type G* in this case, and *type NG* otherwise.
3. $L_{\alpha,\beta}$ is closed and lies in $H$, and it satisfies (B0) with the $p$-basis $(x_1, x_2, T_{\alpha,\beta})$. If $(\alpha, \beta)$ has type NG, then $L_{\alpha,\beta} \cap H^2 = L_{\alpha,\beta}^2$, so $L_{\alpha,\beta}$ is non-graded.
4. Let $(\alpha, \beta)$ have type G. Put $\gamma_c = c_1 + c_2\sqrt2$, where $c = (c_1, c_2)$ with $c_1, c_2 \in \{0, 1\}$, and put $\alpha' = \alpha + (1 - \lambda)\gamma_c$ and $\beta' = \beta - \lambda\gamma_c$. Then $\alpha', \beta' \in 2\Gamma$, $\zeta_n(\alpha', \beta') = \zeta_n(\alpha, \beta) - \gamma_c$, $T_{\alpha,\beta} = t^{\gamma_c}T_{\alpha',\beta'}$ and $T_{\alpha',\beta'} = (T_{\alpha'/2,\beta'/2})^2$. Both $(\alpha', \beta')$ and $(\alpha'/2, \beta'/2)$ are pairs of the family. The field $L_{\alpha,\beta} = L_{\alpha',\beta'}$ is graded, and its field $L^{(1)}$ of Proposition 9.123.2, part 4, is $L_{\alpha'/2,\beta'/2}$.
5. In part 4, $\Delta(\alpha', \beta') = \Delta(\alpha, \beta)$ and $\Delta(\alpha'/2, \beta'/2) = \Delta(\alpha, \beta)/2$.

So $L_{\alpha,\beta}$ is graded if and only if $a_1$ is even and $b_1 \equiv a_2$ modulo $2$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct, with one citation repair, which we apply: the identities $\lambda\zeta_0 = \beta$ and $\lambda\zeta_n = \alpha + \zeta_{n-1}$ are in the proof of Lemma 9.110.21, part 2, not in its statement. It is relative to Corollary 9.123.11, to Lemma 9.110.21, and to Lemma 9.101.3 through the paragraph after Definition 9.105.30.

This statement is not in Lean.

*Proof.* (1) By the proof of Lemma 9.110.21, part 2, $\lambda\zeta_0 = \beta$ and $\lambda\zeta_n = \alpha + \zeta_{n-1}$ for $n \ge 1$. So $\zeta_0 = \varepsilon\beta$ and $\zeta_n = \varepsilon(\alpha + \zeta_{n-1})$. The set $2\Gamma$ is an ideal of the ring $\Gamma = \mathbb{Z}[\sqrt2]$, and $\varepsilon = -1 + \sqrt2 \equiv 1 + \sqrt2$ modulo $2\Gamma$. Multiplication by $1 + \sqrt2$ sends $1$ to $1 + \sqrt2$ and $\sqrt2$ to $2 + \sqrt2 \equiv \sqrt2$. So it acts on $\Gamma/2\Gamma$ as $P$.

(2) The map $\phi(y) = P([\alpha] + y)$ is a bijection of $\mathbb{F}_2^2$, and $c_n = \phi(c_{n-1})$. Let $c_n = c$ for all $n \ge n_0$, with $n_0 \ge 1$. Then $\phi(c_{n_0-1}) = c = \phi(c)$, so $c_{n_0-1} = c$. Going down, $c_n = c$ for all $n$. A constant sequence satisfies $c = P([\alpha] + c)$. We apply $P$ and get $[\alpha] = P(c) + c = (0, c_1)$. So $a_1$ is even and $a_2 \equiv c_1$. Also $c = c_0 = P([\beta]) = (b_1, b_1 + b_2)$, so $c_1 = b_1 \equiv a_2$. Conversely, let $a_1$ be even and $b_1 \equiv a_2$, and put $c = P([\beta]) = (b_1, b_1 + b_2)$. Then $[\alpha] + c = (b_1, a_2 + b_1 + b_2) = (b_1, b_2) = [\beta]$, so $\phi(c) = c$. By induction $c_n = c$ for all $n$.

(3) By Lemma 9.110.21, part 3, $T_{\alpha,\beta}$ satisfies the hypotheses of Definition 9.105.30, and $L_{\alpha,\beta} \subseteq H$. By the paragraph after Definition 9.105.30, Lemma 9.101.3 holds for $L_{\alpha,\beta}$. So $(x_1, x_2, T_{\alpha,\beta})$ is a $p$-basis of $L_{\alpha,\beta}$, and $[L_{\alpha,\beta} : L_{\alpha,\beta}^2] = 8$. This is (B0). Let $(\alpha, \beta)$ have type NG. By part 2, $(c_n)$ is not eventually constant. By Corollary 9.123.11, $L_{\alpha,\beta}$ is not graded. Proposition 9.123.2, part 3, gives $L_{\alpha,\beta} \cap H^2 = L_{\alpha,\beta}^2$.

(4) Put $s_n = \sum_{i=1}^n\varepsilon^i$, so $(\lambda - 1)s_n = 1 - \varepsilon^n$. The formula $\zeta_n = \varepsilon^{n+1}\beta + \alpha s_n$ is linear in $(\alpha, \beta)$. So
$$\zeta_n(\alpha', \beta') = \zeta_n(\alpha, \beta) - \gamma_c\big((\lambda - 1)s_n + \lambda\varepsilon^{n+1}\big) = \zeta_n(\alpha, \beta) - \gamma_c\big(1 - \varepsilon^n + \varepsilon^n\big) = \zeta_n(\alpha, \beta) - \gamma_c.$$
All $\zeta_n(\alpha, \beta)$ have the class $c = [\gamma_c]$, so all $\zeta_n(\alpha', \beta')$ lie in $2\Gamma$. Then $\beta' = \lambda\zeta_0(\alpha', \beta')$ and $\alpha' = \lambda\zeta_1(\alpha', \beta') - \zeta_0(\alpha', \beta')$ lie in the ideal $2\Gamma$. The number $q$ of $(\alpha', \beta')$ is $q' = q - \gamma_c$, and $\lambda q' - \beta' = \lambda q - \beta > 0$. So $(\alpha', \beta')$ is a pair of the family. The pair $(\alpha'/2, \beta'/2)$ lies in $\Gamma^2$, its number $\Delta$ is half of $\Delta(\alpha', \beta') > 0$, and so it is a pair of the family too. By linearity, $\zeta_n(\alpha'/2, \beta'/2) = \zeta_n(\alpha', \beta')/2$. Squaring a series squares each term, so $(T_{\alpha'/2,\beta'/2})^2 = T_{\alpha',\beta'}$. Also $T_{\alpha,\beta} = t^{\gamma_c}T_{\alpha',\beta'}$, and $t^{\gamma_c} \in K_0$. So $K_0(T_{\alpha,\beta}) = K_0(T_{\alpha',\beta'})$, and the closures agree.

Put $L = L_{\alpha,\beta}$ and $T' = T_{\alpha',\beta'}$. Then $T' \in L \cap H^2 = L_0$. By part 3 for the pair $(\alpha', \beta')$, $(x_1, x_2, T')$ is a $p$-basis of $L$, so $T' \notin L^2$. By Proposition 9.123.2, parts 2 to 4, $L$ is graded and $L^{(1)} = L(T'^{1/2}) = L(T_{\alpha'/2,\beta'/2})$. Finally, $L(T_{\alpha'/2,\beta'/2})$ is the closure of $K_0(T_{\alpha'/2,\beta'/2})$. Indeed, this closure contains $K_0(T')$, so it contains $L$, and it contains $T_{\alpha'/2,\beta'/2}$. Conversely, $L(T_{\alpha'/2,\beta'/2})$ is finite over the complete field $L$, so it is complete [Kuh-book], and it contains $K_0(T_{\alpha'/2,\beta'/2})$.

(5) We saw $\lambda q' - \beta' = \lambda q - \beta$ in part 4. The pair $(\alpha'/2, \beta'/2)$ has the numbers $q'/2$ and $\Delta(\alpha', \beta')/2$.

The last sentence of the statement follows from parts 2 to 4. $\square$

**Lemma 9.123.13 (the chain ends).** Let $(\alpha_0, \beta_0)$ be a pair of the family. As long as $(\alpha_j, \beta_j)$ has type G, put $(\alpha_{j+1}, \beta_{j+1}) = (\alpha_j'/2, \beta_j'/2)$, with $\alpha_j'$ and $\beta_j'$ as in Lemma 9.123.12, part 4. Then there is $J \ge 0$ such that $(\alpha_J, \beta_J)$ has type NG. We call the least such $J$ the *length of the chain* of $(\alpha_0, \beta_0)$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. We give the shorter proof of the report. It is elementary.

This statement is not in Lean.

*Proof.* Since $q = \alpha/\sqrt2 = \alpha\sqrt2/2$, we have $\Delta(\alpha, \beta) = \alpha(1 + \sqrt2/2) - \beta$. So $2\Delta(\alpha, \beta) = \alpha(2 + \sqrt2) - 2\beta \in \Gamma$ for every pair. Suppose that the chain does not end. Put $\Delta_j = \Delta(\alpha_j, \beta_j)$. By Lemma 9.123.12, part 5, $\Delta_j = 2^{-j}\Delta_0$. So $2\Delta_0 = 2^j(2\Delta_j) \in 2^j\Gamma$ for every $j$. The group $\Gamma = \mathbb{Z} \oplus \mathbb{Z}\sqrt2$ is free of rank $2$, so the intersection of the $2^j\Gamma$ is $0$. So $\Delta_0 = 0$, against $\Delta_0 > 0$. $\square$

**Theorem 9.123.14 (no seeds in the family).** Let $(\alpha, \beta)$ be a pair of the family, and let $L = L_{\alpha,\beta}$. Every $b \in \Theta_L$ has $\operatorname{dist}(b, L) = 0$, that is, $\operatorname{Dep}(L) \subseteq \{0\}$. So there is no seed over $L$. The set of depths in Corollary 9.110.17 is $\{0\}$ or empty, so that corollary does not apply over $L$. The family part of Question 9.110.28 has a negative answer.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct. It is relative to Theorem 9.123.3, so to [Kuh-book], to Lemma 9.123.9, so to Lemma 3.58.3 ([Kap42]), and to Lemmas 9.110.16 and 9.110.21.

This statement is not in Lean.

*Proof.* Let $J$ be the length of the chain of $(\alpha, \beta)$ (Lemma 9.123.13), and put $L_j = L_{\alpha_j,\beta_j}$ for $0 \le j \le J$. Each $L_j$ is closed and satisfies (B0) (Lemma 9.123.12, part 3), and $\mu(L_j) = L_j$ (Lemma 9.110.21, part 3). For $j < J$ the pair $(\alpha_j, \beta_j)$ has type G, so $L_j$ is graded and $L_{j+1}$ is the field $L_j^{(1)}$ (Lemma 9.123.12, part 4). Proposition 9.123.6, part 4, applied $J$ times, gives $\operatorname{Dep}(L) = 2^J\operatorname{Dep}(L_J)$. The pair $(\alpha_J, \beta_J)$ has type NG, so $L_J \cap H^2 = L_J^2$ (Lemma 9.123.12, part 3). So $L_J$ satisfies the hypotheses of Theorem 9.123.3. The field $L_J$ is the closure of $K_0(T_{\alpha_J,\beta_J})$, and $T_{\alpha_J,\beta_J}$ is as in Lemma 9.110.16 by Lemma 9.110.21, part 3. Corollary 9.123.4, part 2, gives $\operatorname{Dep}(L_J) \subseteq \{0\}$. So $\operatorname{Dep}(L) \subseteq \{0\}$. A seed is an element of $\Theta_L$ of negative depth (Theorem 9.110.22), so there is none. $\square$

**Corollary 9.123.15 (the pairs $(1, 0)$ and $(\sqrt2, 1)$).**

1. Let $(\alpha, \beta) = (1, 0)$. Then $q = \omega = \sqrt2/2$ and $\zeta_n = (\sqrt2/2)(1 - \varepsilon^n)$. So $\zeta_0 = 0$, $\zeta_1 = -1 + \sqrt2$, $\zeta_2 = 2 - \sqrt2$, $\zeta_3 = -5 + 4\sqrt2$ and $\zeta_4 = 12 - 8\sqrt2$. The classes $[\zeta_n]$ are $(0, 0)$, $(1, 1)$, $(0, 1)$, $(1, 0)$ and repeat with period $4$. The pair has type NG, since $a_1 = 1$ is odd. So $L_{1,0} \cap H^2 = L_{1,0}^2$, the element $\mathcal{D}_1(T_{1,0}) = \sum_{n\ \mathrm{odd}}t^{\zeta_n}$ does not lie in $L_{1,0}$, and $\operatorname{Dep}(L_{1,0}) \subseteq \{0\}$.
2. Let $(\alpha, \beta) = (\sqrt2, 1)$. The pair has type G with $c = (1, 1)$ and $\gamma_c = \lambda$. Then $\alpha' = -2$ and $\beta' = -2 - 2\sqrt2$, and the halved pair $(-1, -1 - \sqrt2)$ has type NG. The number $\Delta$ goes from $\sqrt2$ to $\sqrt2/2$, and the chain has length $1$. So $L_{\sqrt2,1}$ is graded, its field $L^{(1)}$ is the non-graded field $L_{-1,-1-\sqrt2}$, and $\operatorname{Dep}(L_{\sqrt2,1}) \subseteq \{0\}$.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which recomputed every value. It is relative to Theorems 9.123.10 and 9.123.14.

This statement is not in Lean.

*Proof.* (1) $q = 1/(\lambda - 1) = \sqrt2/2$, $\Delta = \lambda q = 1 + \sqrt2/2$ and $\omega = \varepsilon\Delta = \sqrt2/2$. With $\varepsilon^2 = 3 - 2\sqrt2$, $\varepsilon^3 = -7 + 5\sqrt2$ and $\varepsilon^4 = 17 - 12\sqrt2$ the values of $\zeta_0, \dots, \zeta_4$ follow. Their classes are $(0, 0)$, $(1, 1)$, $(0, 1)$, $(1, 0)$ and $(0, 0)$. Since $c_4 = c_0$ and $c_n$ depends only on $c_{n-1}$ (Lemma 9.123.12, part 1), the classes repeat with period $4$. Lemma 9.123.12, parts 2 and 3, gives type NG and $L_{1,0} \cap H^2 = L_{1,0}^2$. The first coordinate of $[\zeta_n]$ is $n$ modulo $2$, so $\mathcal{D}_1(T_{1,0})$ is the sum of the $t^{\zeta_n}$ over odd $n$. Its coefficient at $\zeta_N$ is $0, 1, 0, 1, \dots$, which is not eventually constant. By Theorem 9.123.10 with $\gamma = 0$, $\mathcal{D}_1(T_{1,0}) \notin L_{1,0}$. Theorem 9.123.14 gives the depths.

(2) Here $a_1 = 0$, $a_2 = 1$, $b_1 = 1$ and $b_2 = 0$. So $a_1$ is even and $b_1 \equiv a_2$, and $c = (b_1, b_1 + b_2) = (1, 1)$, so $\gamma_c = 1 + \sqrt2 = \lambda$. With $\lambda^2 = 2\lambda + 1$ we get $\alpha' = \sqrt2 + \lambda - \lambda^2 = \sqrt2 - \lambda - 1 = -2$ and $\beta' = 1 - \lambda^2 = -2 - 2\sqrt2$. The halved pair $(-1, -1 - \sqrt2)$ has $a_1 = -1$, which is odd, so it has type NG. For $(\sqrt2, 1)$ we have $q = 1$ and $\Delta = \lambda - 1 = \sqrt2$. Lemma 9.123.12, parts 4 and 5, and Theorem 9.123.14 give the rest. $\square$

### Part F. General bases

The argument of Part E works for any base whose chain of halvings ends.

**Theorem 9.123.16 (bases with a finite graded chain).** Let $L$ be a closed subfield of $H$ that satisfies (B0). Put $L^{(0)} = L$, and as long as $L^{(j)}$ is graded put $L^{(j+1)} = (L^{(j)})^{(1)}$, as in Proposition 9.123.2, part 4. The *graded chain* of $L$ is *finite* of length $J$ if $L^{(0)}, \dots, L^{(J-1)}$ are graded and $L^{(J)}$ is non-graded. Otherwise it is *infinite*.

1. Each $L^{(j)}$ is closed and satisfies (B0), $[L^{(j)} : L] = 2^j$, and $(L^{(j)})^{2^j} = L \cap H^{2^j}$. For $j \ge 1$, the fields $L^{(0)}, \dots, L^{(j-1)}$ are graded if and only if $[L \cap H^{2^j} : L^{2^j}] = 2^j$. If the chain is finite of length $J$, then $[L \cap H^{2^j} : L^{2^j}] = 2^{\min(j, J)}$ for every $j \ge 0$.
2. If the chain is finite of length $J$, then $\operatorname{Dep}(L) = 2^J\operatorname{Dep}(L^{(J)})$, and $\operatorname{Dep}(L)$ is bounded below by $-2^JC_{L^{(J)}}$. So Corollary 9.110.17 does not apply over $L$, when $L$ is a base as in Lemma 9.110.16.
3. If the chain is finite and $\mu(L) = L$, then every element of $\Theta_L$ has depth at least $0$. If also $L$ is the closure of $K_0(t_2)$ for some $t_2$ as in Lemma 9.110.16, the depth is exactly $0$. In either case no element of $L$ has a root in $H$ of negative depth over $L$.
4. Let $T \in H$ satisfy the hypotheses of Definition 9.105.30, and let the closure $L$ of $K_0(T)$ satisfy $\mu(L) = L$. If some element of $L$ has a root in $H \setminus L$ of negative depth over $L$, then $[L \cap H^{2^j} : L^{2^j}] = 2^j$ for every $j \ge 1$. So a positive answer to Question 9.110.28 needs a base with an infinite graded chain.

Status: a result of this project from the cp3s research notes, checked by the referee report on them, which found the proof correct, with one repair of terminology, which we apply: over a base outside the family we speak of roots in $H$ of negative depth, not of seeds. It is relative to Theorem 9.123.3, so to [Kuh-book], and in parts 3 and 4 to Lemma 9.110.16 and to Lemma 9.101.3 through the paragraph after Definition 9.105.30.

This statement is not in Lean.

*Proof.* (1) The first claims follow by induction from Proposition 9.123.2, part 4. Since $(L^{(j+1)})^2 = L^{(j)} \cap H^2$ and squaring is injective on $H$,
$$(L^{(j+1)})^{2^{j+1}} = (L^{(j)} \cap H^2)^{2^j} = (L^{(j)})^{2^j} \cap H^{2^{j+1}} = L \cap H^{2^j} \cap H^{2^{j+1}} = L \cap H^{2^{j+1}}.$$
Each step has degree $2$, so $[L^{(j)} : L] = 2^j$. The map $f \mapsto f^{2^j}$ is a field isomorphism of $L^{(j)}$ onto $(L^{(j)})^{2^j}$ that carries $L$ onto $L^{2^j}$. So if $L^{(0)}, \dots, L^{(j-1)}$ are graded, then $[L \cap H^{2^j} : L^{2^j}] = [L^{(j)} : L] = 2^j$.

Conversely, let $i < j$ be least with $L^{(i)}$ non-graded. We show by induction on $r \ge 1$ that $L^{(i)} \cap H^{2^r} = (L^{(i)})^{2^r}$. For $r = 1$ this is the definition of non-graded. For the step, $L^{(i)} \cap H^{2^{r+1}} = (L^{(i)})^{2^r} \cap (H^2)^{2^r} = (L^{(i)} \cap H^2)^{2^r} = (L^{(i)})^{2^{r+1}}$. So
$$L \cap H^{2^j} = (L^{(i)})^{2^i} \cap (H^{2^{j-i}})^{2^i} = (L^{(i)} \cap H^{2^{j-i}})^{2^i} = (L^{(i)})^{2^j},$$
whose degree over $L^{2^j}$ is $[L^{(i)} : L] = 2^i < 2^j$. The same computation with $i = J$ gives the index $2^J$ for $j > J$, and the first part gives $2^j$ for $j \le J$.

(2) Proposition 9.123.6, part 4, applied $J$ times, gives $\operatorname{Dep}(L) = 2^J\operatorname{Dep}(L^{(J)})$. The field $L^{(J)}$ is closed, contains $x_1$, has $[L^{(J)} : (L^{(J)})^2] = 8$ and is non-graded. Theorem 9.123.3, part 3, bounds $\operatorname{Dep}(L^{(J)})$ below by $-C_{L^{(J)}}$. The hypothesis of Corollary 9.110.17 is that the depths are not bounded below.

(3) By Proposition 9.123.2, part 4, $\mu(L^{(j)}) = L^{(j)}$ for every $j \le J$. Corollary 9.123.4, part 1, gives $\operatorname{Dep}(L^{(J)}) \subseteq [0, \infty)$, so $\operatorname{Dep}(L) \subseteq [0, \infty)$ by part 2. If $L$ is the closure of $K_0(t_2)$ as in Lemma 9.110.16, part 2 of that lemma gives depth at most $0$.

(4) By Lemma 9.110.16, $L \subseteq H$, and $L$ is closed. By the paragraph after Definition 9.105.30, Lemma 9.101.3 holds for $L$, so $(x_1, x_2, T)$ is a $p$-basis of $L$ and $L$ satisfies (B0). By part 3 the chain of $L$ is infinite, and part 1 gives the indices. $\square$

For the family, Lemmas 9.123.12 and 9.123.13 show that the graded chain of $L_{\alpha,\beta}$ is the chain of pairs of Lemma 9.123.13. So $[L_{\alpha,\beta} \cap H^{2^j} : L_{\alpha,\beta}^{2^j}] = 2^{\min(j, J)}$, where $J$ is the length of the chain of $(\alpha, \beta)$. For example $J = 0$ at $(1, 0)$ and $J = 1$ at $(\sqrt2, 1)$. The number $\Delta$ halves at each step and lies in $\frac12\Gamma$, and this forces the chain to stop. For a general base that is stable under $\mu$ we know no such invariant.

**Remark 9.123.17 (the base of Proposition 9.110.19).** Keep Proposition 9.110.19, so $v = \sum_jt^{\beta_j}$, $u = v^2 + v$, $t_2 = u^2$, $\theta = v^2$, and $L$ is the closure of $K_0(t_2)$. By Proposition 9.110.19, part 1, $t_2$ satisfies the hypotheses of Definition 9.105.30. So Lemma 9.101.3 holds for $L$, $(x_1, x_2, t_2)$ is a $p$-basis of $L$, and $L$ satisfies (B0). The element $t_2 = u^2$ lies in $L \cap H^2$, and $t_2 \notin L^2$, since it belongs to a $p$-basis. So $L$ is graded, and its graded chain has length at least $1$. With $\eta = t_2$, Proposition 9.123.2, part 4, gives $L^{(1)} = L(u)$, and $L(u)$ is the closure of $K_0(u)$, as in the proof of Lemma 9.123.12, part 4. Proposition 9.123.6, part 2, with $b = \theta$ and $a = t_2$ gives $\pi_{\mathrm{odd}}(a) = 0$, $\pi_0(b) = v^2$, $e = v$ and $\wp(v) = u$. So the root $\theta$ of depth $2\beta^*$ over $L$ comes from the root $v$ of $Y^2 - Y - u$, which has depth $\beta^*$ over $L(u)$. Theorem 9.123.3 does not apply to $L$, because $L$ is graded. We do not know whether $L(u)$ is graded. Proposition 9.110.19 gives no stability under $\mu$, so Theorem 9.123.16, part 3, does not apply to this base.

Status: a remark of this project, from the referee report on the cp3s research notes. It is relative to Propositions 9.110.19, 9.123.2 and 9.123.6, and to Lemma 9.101.3 through the paragraph after Definition 9.105.30.

This statement is not in Lean.

### What stays open

1. Question 9.110.28 in general. Is there $T \in H$ with the hypotheses of Definition 9.105.30 and $\mu(L) = L$ for the closure $L$ of $K_0(T)$, such that $L$ has an infinite graded chain? If so, does some element of $L$ have a root in $H$ of negative depth? Theorem 9.123.16 shows that both must hold for a positive answer. Outside the family we know no invariant like $\Delta$ that stops the chain.
2. The graded chain of the base of Proposition 9.110.19. It has length at least $1$ (Remark 9.123.17). Whether the closure of $K_0(u)$ is graded is open.
3. Whether a weak Artin-Schreier design exists at $p = 2$ (Section 9.110, "What stays open", item 2). This section excludes only the designs that Corollary 9.110.17 would build over a base with a finite graded chain, and those that Theorem 9.110.22 would build from a seed of the family. Theorem 9.110.22 shows that a seed gives a weak design. The converse is not known, and a weak design need not come from a base in $H$.
4. Whether R_bi is empty, and whether M holds on R_bi (the leaf R-CP3). Nothing in this section decides either question.
5. An explicit value of the constant $C_L$ of Theorem 9.123.3, for example for $L_{1,0}$. No result here needs it.

### Exercises

1. Show that $P^2$ is the identity, and that multiplication by $\lambda$ and by $\lambda^{-1}$ both act on $\Gamma/2\Gamma$ as $P$. *Hint:* $\lambda^{-1} = \lambda - 2$.
2. For $(\alpha, \beta) = (1, 0)$ compute $\zeta_5$ and its class. *Hint:* $\varepsilon^5 = -41 + 29\sqrt2$, so $\zeta_5 = -29 + 21\sqrt2$, of class $(1, 1)$.
3. Check that $\varepsilon^2 + 2\varepsilon = 1$, and deduce that $(2, 1) \in A_2(\{0, 1\})$ in Lemma 9.123.8. *Hint:* $\varepsilon^2 = 3 - 2\sqrt2$.
4. Show that $A_2(\{0, 1\}) = \{(2, 1)\}$. *Hint:* apply the automorphism $\sqrt2 \mapsto -\sqrt2$ of $\Gamma$, which sends $\varepsilon$ to $-\lambda$, and compare absolute values.
5. Let $(\alpha, \beta) = (1, 0)$. Use Lemma 9.123.8 with $k = 0$, $S = \{0, 1\}$ and $\xi = 0$ to show that the coefficient of $T_{1,0}^3$ at $\sqrt2 + \zeta_N$ is $1$ for all large $N$. *Hint:* $\xi = (2q - \sqrt2)/\omega = 0$, $A_1(\emptyset)$ has one element and $A_1(S_1)$ is empty for $S_1 \ne \emptyset$.
6. Show that $T_{2,0} = T_{1,0}^2$ and that the chain of $(2, 0)$ has length $1$. *Hint:* $\zeta_n$ is linear in $(\alpha, \beta)$, and $\gamma_c = 0$.
7. Prove the formula for $\pi_{00}$ in Lemma 9.123.1, part 4, and check it on $f = 1 + t + t^{\sqrt2} + t^{1 + \sqrt2}$. *Hint:* in characteristic $2$ three copies of $\mathcal{D}_1\mathcal{D}_2f$ add up to one.
8. In Remark 9.123.17, check that $\wp(v) = u$ and that Proposition 9.123.6, part 2, gives $e = v$. *Hint:* $u^2 \in H^2$, so $\pi_{\mathrm{odd}}(t_2) = 0$.

### What this section does not prove

1. It does not decide Question 9.110.28 outside the family of Lemma 9.110.21. It reduces it to bases with an infinite graded chain.
2. It does not decide whether R_bi is empty, or whether M holds on R_bi. So it does not prove R-CP3, Target T5 or $\mathrm{Res}(p, 4)$ (Conjecture 2.2.2).
3. It does not exclude weak Artin-Schreier designs. It excludes only the two constructions named in item 3 of "What stays open".
4. It does not give an explicit value of $C_L$.
5. It does not decide whether the base of Proposition 9.110.19 has a finite graded chain.
6. It does not edit Section 9.110 or Section 9.119.
7. It does not formalize any statement in Lean.

### The next step

The seed problem now asks for a base with an infinite graded chain. The first task is to test the base of Proposition 9.110.19: decide whether the closure of $K_0(u)$ is graded, for instance with the germ method of Part D applied to $\mathcal{D}_1(u)$ and $\mathcal{D}_2(u)$. The second task is to look for an invariant of a base stable under $\mu$ that plays the role of $\Delta$, so that the chain must stop. A proof that every such chain stops would settle Question 9.110.28 negatively. A base with an infinite chain would be the first place to look for a seed outside the family.

### Status

- All the numbered results of this section are new in this handbook. They are results of this project from the cp3s research notes, checked by the referee report on them. The report found every claim correct, with no false claim and no gap. Status: proved here, relative to the results named in each status line.
- The repairs of the referee report, which we apply: $N_0 \ge k$ in the proof of Lemma 9.123.8; the constant $-\nu(Q(T_k))$ in the bound of Lemma 9.123.9; the name $f'$ for the element of $K_0(T)$ in Theorem 9.123.10; the identities $\lambda\zeta_0 = \beta$ and $\lambda\zeta_n = \alpha + \zeta_{n-1}$ cited from the proof of Lemma 9.110.21, part 2 (Lemma 9.123.12, part 1); the word seed only over a base of the family, and root in $H$ of negative depth over other bases (Proposition 9.123.6 and Theorem 9.123.16); the equivalence of norms cited as [Kuh-book]. From the report we also take the shorter proof of Lemma 9.123.13 and Remark 9.123.17.
- Relativity. Theorem 9.123.3 and every result that uses it are relative to [Kuh-book] for the equivalence of norms. Lemma 9.123.9 and every result that uses it are relative to Lemma 3.58.3, part 4 ([Kap42]), and to Lemma 9.5.47. Lemma 9.123.12 uses Lemma 9.101.3 through the paragraph after Definition 9.105.30. The depth $0$ in Corollary 9.123.4, part 2, Theorem 9.123.14 and Theorem 9.123.16, part 3, uses Lemma 9.110.16, part 2, which uses [EP].
- Elementary results, with no outside input: Lemma 9.123.1, Proposition 9.123.2, Proposition 9.123.6, Lemmas 9.123.7, 9.123.8 and 9.123.13.
- The research notes and the referee report also check the class recursion, the criterion for type G and the chain lengths by exact computation on all 25272 pairs with integer coordinates in $[-7, 7]$: 19380 pairs have type NG, and every chain ends with a length at most $4$. No proof depends on this computation.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

Section 9.110 turned one root of negative depth over a self-similar base into a whole weak design, and asked for such a root. Here the classes of exponents modulo $2\Gamma$ decide the answer. A base with a $p$-basis of three elements meets $H^2$ either in its own squares or in a field of index $2$ over them. In the first case the odd part of an element measures its distance from the squares, up to a constant, and squaring can then lower the depth of a root only by a bounded amount. The scaling by $\lambda$ multiplies depths by $\lambda$, so a negative depth is impossible. In the second case the base splits into four class components, and the roots over it are squares of roots over a field of the same kind. For the family the classes of the exponents $\zeta_n$ follow a linear recursion over $\mathbb{F}_2$, and the germ lemma shows that a graded base has exponents of constant class. The halving of $\Delta$ stops the chain. The germ lemma rests on Kaplansky's lemma, which gives a power series expansion in the tail $r_k$, and on the finiteness of the solutions of $\sum_s2^s\varepsilon^{n_s} = c$, which holds because $0 < \varepsilon < 1$.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: only through Lemma 9.110.16, part 2, in Corollary 9.123.4, Theorem 9.123.14 and Theorem 9.123.16.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: only through Lemma 3.58.3, part 4, in Lemma 9.123.9.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: on a finite dimensional vector space over a complete field of rank one all norms are equivalent, in Theorem 9.123.3, and a finite extension of a complete field of rank one is complete, in Lemma 9.123.12.

Cross-references: Section 2.2 (Conjecture 2.2.2), Section 3.58 (Definition 3.58.1, Lemma 3.58.3), Section 9.5 (Lemma 9.5.47), Section 9.101 (Lemma 9.101.3), Section 9.105 (Definitions 9.105.30 and 9.105.37, Lemma 9.105.34), Section 9.110 (Lemmas 9.110.16, 9.110.20, 9.110.21 and 9.110.23, Corollary 9.110.17, Proposition 9.110.19, Theorem 9.110.22, Question 9.110.28), Section 9.119.
