---
title: "Center reduction, the family C and the question Q_C"
nodes: []
sources: [EP, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Center reduction, the family C and the question Q_C

Section 9.64 studied an explicit family $\mathcal{C}$ of generalized Hahn data. Its first generator is $Y = \varphi(A)$ with $A = \sum_ku^{-e_k}$, and its second generator is $z = \mu_1A + \mu_2A^2 + x'$. Corollary 9.64.14 showed that $A$ lies in $F^h$ and that only the field $h(K_0(A, x'))$ matters. This section makes that step general, and it uses the step to cut down the open part of the class (O2) over the algebraic closure of $\mathbb{F}_p$.

The general step is Theorem 9.67.1, the center reduction. Let $\theta$ be algebraic over the base $B = K_0(Y)$, with $Y \in K_0(\theta)$. If $z/\mu$ is closer to $\theta$ than the other roots of a separable polynomial of $\theta$, then Krasner's lemma puts $\theta$ in $F^h$. Then $F^h$ is the henselization of $K_0(\theta, z - \mu\theta)$, and the true base of the datum is $K_0(\theta)$, not $B$. For the family $\mathcal{C}$ this gives the base $K_0(A)$ (Theorem 9.67.2).

An element $b \in F^h$ with $Y \in h(K_0(b))$ is called a center. Part B applies Corollary 9.60.7 at a center. If the remainder $w = z - b$ has the transcendental type over $K_0(b)$, or $b$ has it over $K_0(w)$, then $(b, w)$ or $(w, b)$ is a henselian good pair, and M holds (Proposition 9.67.4). So a datum of (O2) is tied on both sides at each of its centers. This sharpens Corollary 9.44.9 and Proposition 9.53.20, and it removes the generic members of $\mathcal{C}$ from the search for (O2) (Corollary 9.67.8).

Part C works over $k = \overline{\mathbb{F}}_p$. There the coefficient criterion of Section 9.64 says nothing, because no coefficient is transcendental over $\overline{\mathbb{F}}_p$. Theorem 9.67.10 replaces genericity by counting: $k$ is countable, so $B^{ac}$ is countable, and all but countably many choices of the coefficients in a two-element set give data with a center in $F^h$ and M whenever $\tau = 2$. Part D states the remaining question Q$_C(p)$ for one explicit series $Y_p$, with $p = 2$ and $p = 3$, and it collects the necessary conditions on a positive answer.

This section does not prove that (O2) is empty, and it does not answer Q$_C(p)$. It does not prove $\tau = 2$ for any datum over $\overline{\mathbb{F}}_p$.

### Setting

We use the Setting of Section 9.64. So $p$ is a prime, $k$ is an algebraically closed field of characteristic $p$, $(F, \nu, x, t_1, t_2)$ are data of Target T5, $x = (x_1, \dots, x_m)$, $K_0 = k(x)$ and $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$. We use $H = k((u^\Gamma))$, $\mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$, the monomials $u^g$ of $K_0$, the henselization $h(L)$ and the algebraic closure $L^{ac}$ inside $\mathbb{M}_\Gamma$, the coefficient fields $k_S$, and Lemma 9.9.1 in the form of Remark 9.53.17. We write $\varphi(X) = X^p - X$.

Generalized Hahn data. A generalized Hahn datum $(Y, z)$ is as in Definition 9.37.1. So $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to $\lambda \le 0$, $\nu(z) > 0$, $Y$ and $z$ are algebraically independent over $K_0$, and $K_0(Y, z)$ is immediate over $K_0$. We put $B = K_0(Y)$, $L = h(B)$, $F^\sharp = K_0(Y, z)$ with the data $(x, Y, z)$, $F^\flat = K_0(\varphi(Y), Y + z)$, and $F^h = h(F^\sharp)$. Theorem 9.37.5, part 4, says that $(x, Y, z)$ are data of Target T5. We write $A(B) = B^{ac} \cap F^h$. The cells, data of T5-R and the class (O2) are as in Section 9.64. By Lemma 9.37.4, (O2) is the class of the fields of data of T5-R with $\tau = 2$ on which M fails.

Closures. The closure $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ in $\mathbb{M}_\Gamma$ (Definition 9.8.1), and $L_u$ is the closure of $K_0(u)$. By Lemma 9.8.2, $\operatorname{cl}(S)$ is complete and algebraically closed, and $y \in \operatorname{cl}(S)$ if and only if $\operatorname{dist}(y, K_0(S)^{ac}) = \infty$. We say that *exchange fails at* $(y, w)$ if $y \in \operatorname{cl}(w) \setminus \operatorname{cl}(\emptyset)$ and $w \notin \operatorname{cl}(y)$. Question 9.8.24 asks about a different relation, namely "algebraic over $L_u$". So a positive answer to it does not exclude a failure of exchange for $\operatorname{cl}$. Exchange for $\operatorname{cl}$ can fail in general (the paragraph after Question 9.8.24), and it fails in some data of T5-R with $\tau = 1$ (Theorem 9.71.8).

Types. Let $K_0 \subseteq L' \subseteq \mathbb{M}_\Gamma$, and let $y \in \mathbb{M}_\Gamma$ be transcendental over $L'$. Then $y$ is *dense* over $L'$ if it lies in the closure of $L'$. If $y \in F^h$ and $y$ is not dense over $L'$, then $y$ has the transcendental type or the algebraic type over $L'$ (the opening paragraph of Section 9.7). An element is *good* over $L'$ if it is dense or of transcendental type over $L'$. A *henselian good pair* for $N_2 = F^h$ is as in Definition 9.24.17, part 1.

Centers. Let $(Y, z)$ be a generalized Hahn datum. A *center* of the datum is an element $b \in F^h$ with $Y \in h(K_0(b))$. Its *remainder* is $w = z - b$. We put $\Lambda^* = \operatorname{dist}(b, K_0)$. The conditions (a) and (b) of Theorem 9.39.17, part 4, for the center $b$ are

- (a) $\nu(w) \ge \Lambda^*$;
- (b) $\nu(b - a) < \Lambda^*$ for every $a \in K_0(w)^{ac}$.

For an element $w$ with $d = \operatorname{dist}(w, K_0) < \infty$, the condition (W) of Theorem 9.61.10 reads: $\nu(w - a) < d$ for every $a \in B^{ac}$.

One-class settings. The one-class settings (S1), (S2) and (S3) are those of Section 9.44, with the element $Z$, the number $D$ and the relation (44.1), $Z^p = a_0Y + a_1$ with $a_0 \in K_0^\times$ and $a_1 \in K_0$. In each of them $Z = \sum_nc'_nu^{f_n}$ with $c'_n \in k^\times$ and $f_n \in \Gamma$ increasing strictly to $D$, and $pD = \nu(a_0) + \lambda$. Let $t$ be a monomial of $K_0$ with (44.2) for $\eta = Z$, and let $\theta = tZ + \theta_1$ be the root of Theorem 9.44.2. We write $\theta^{(t)}$ for $\theta$ when the choice of $t$ matters. Theorem 9.44.2 writes $w$ for the number $\nu(t) + \nu(Z)$. We write $\omega = \nu(t) + \nu(Z)$ for it, since $w$ is the remainder here. So $\omega < 0$, $\nu(\theta_1) = \omega/p$ and $\nu(t) + D \le \omega/p$ (Theorem 9.44.2, part 1). Also $\varphi(\theta) = t^p(a_0Y + a_1) \in B$ and $\operatorname{dist}(\theta, L) = \nu(t) + D$ (Corollary 9.44.3).

The family $\mathcal{C}$. Let $e_1 > e_2 > \cdots$ be positive elements of $\Gamma$ with $e_k > pe_{k + 1}$, put $A = \sum_ku^{-e_k}$, $Y = \varphi(A)$ and $B = K_0(Y)$, and let $\mu_1$ and $\mu_2$ be monomials of $K_0$ with $\nu(\mu_1) > e_1$ and $\nu(\mu_2) > \nu(\mu_1) + 2e_1$. For $p \ge 3$, the family $\mathcal{C}$ is that of Definition 9.64.10. Its members are the pairs $(Y, z)$ with $z = \mu_1A + \mu_2A^2 + x'$, $\nu(x') > \nu(\mu_1)$, $x'$ transcendental over $B$ and $K_0(Y, z)$ immediate over $K_0$. For $p = 2$ the same formulas define the family $\mathcal{C}_2$. There $A^2 = A + Y$, so $z = (\mu_1 + \mu_2)A + \mu_2Y + x'$. We write $\mathcal{C}_{\ge}$ for the set of the members of $\mathcal{C}$ with $\nu(x') \ge \nu(\mu_2)$. By Lemma 9.64.12, part 3, these are the members for which the remainder of every center $\mu'A + c$ with $\mu' \in K_0^\times$ and $c \in K_0$ has the distance $\gamma$ of that lemma to $K_0$. Theorem 9.61.13, part 1, gives the basic facts on $A$ for all coefficients: $Y$ satisfies Definition 9.37.1, part 1, with $\lambda = 0$, and $\nu(A - c) < 0$ for each $c \in B$. The base $K_0(\varphi(A))$ also appears in Theorem 9.57.7 and Example 9.57.8, part 1.

We use these results of other sections by number.

- Lemma 2.6.11, Lemma 3.57.1, Definition 3.58.2 and Lemma 3.58.4.
- Lemma 9.4.5, Lemma 9.5.27 (Krasner's lemma over a henselian field), Lemma 9.6.1, the opening paragraph of Section 9.7, Definition 9.8.1, Lemmas 9.8.2 and 9.8.5, Theorem 9.8.4, Proposition 9.8.6, Question 9.8.24 and Lemma 9.9.1 with Remark 9.53.17.
- Lemma 9.18.10, Lemma 9.24.15 and Definition 9.24.17.
- Example 9.33.38, Theorem 9.37.2, Lemma 9.37.4, Theorem 9.37.5, Theorem 9.37.7, Definition 9.37.1 and Theorem 9.39.17.
- Theorems 9.44.2, 9.44.6 and 9.44.8, Corollary 9.44.3, Example 9.44.4 and Corollary 9.44.9.
- Lemma 9.53.1, Corollary 9.53.7, Theorems 9.53.18 and 9.53.19, Proposition 9.53.20 and Remark 9.53.21.
- Theorem 9.57.7 and Example 9.57.8.
- Lemma 9.60.1 and Corollaries 9.60.6 and 9.60.7.
- Theorem 9.61.10, Corollary 9.61.12, Theorem 9.61.13 and Corollary 9.61.15.
- Proposition 9.62.4, Propositions 9.63.6 and 9.63.9 and Corollary 9.63.10.
- Definition 9.64.10, Proposition 9.64.11, Lemma 9.64.12, Proposition 9.64.13, Corollary 9.64.14, Example 9.64.15 and Questions 9.64.17 and 9.64.18.
- Corollary 9.65.7 and Theorem 9.71.8.

### Part A. Center reduction

Krasner's lemma moves an algebraic element into a henselian field when some element of the field is close enough to it. Corollary 9.44.9 used it for the Artin-Schreier centers $\mu\theta$, and Corollary 9.64.14 used it for the family $\mathcal{C}$. Here is the common form.

**Theorem 9.67.1 (center reduction).** Let $(Y, z)$ be a generalized Hahn datum. Let $g \in B[X]$ be a separable polynomial, and let $\theta \in B^{ac}$ be a root of $g$ with $Y \in K_0(\theta)$. Put $\delta = \max\nu(\theta' - \theta)$ over the roots $\theta' \ne \theta$ of $g$, with $\delta = -\infty$ if $g$ has degree $1$. Let $\mu \in K_0^\times$, put $w = z - \mu\theta$, and assume $\nu(w) > \nu(\mu) + \delta$.

1. $\theta \in F^h$ and $w \in F^h$. Also $K_0(\theta, w) = K_0(\theta, z)$, $F^\sharp \subseteq K_0(\theta, z) \subseteq F^h$, and $F^h = h(K_0(\theta, z))$.
2. $\theta$ is transcendental over $K_0$, and $\theta$ and $w$ are algebraically independent over $K_0$. The field $K_0(\theta, w)$ is immediate over $K_0$, and $\tau(K_0(\theta, w)) = \tau(F^\sharp)$.
3. Let $\tau(F^\sharp) = 2$. Then $(x, \theta, w)$ are data of T5-R for $G = K_0(\theta, w)$, M($F^\sharp$) holds if and only if M($G$) holds, and $F^\sharp$ lies in (O2) if and only if $G$ lies in (O2).

Status: a result of this project from the research notes on the family $\mathcal{C}$, checked by the referee report on them. Part 3 cites Corollary 9.60.6, as the report asks. The notes also give a proof through Lemma 9.37.4, which we do not repeat.

This statement is not in Lean.

*Proof.* (1) Put $y = z/\mu$. Then $y \in F^\sharp \subseteq F^h$, and $\nu(y - \theta) = \nu(w) - \nu(\mu) > \delta \ge \nu(\theta' - \theta)$ for every root $\theta' \ne \theta$ of $g$. The field $F^h$ is henselian, and $B \subseteq F^h$. Lemma 9.5.27, with $\Omega = \mathbb{M}_\Gamma$, $H = F^h$, the polynomial $g$ and the element $y$, gives $\theta \in F^h$. Then $w = z - \mu\theta \in F^h$. Since $\mu \in K_0$, $K_0(\theta, w) = K_0(\theta, z)$. Since $Y \in K_0(\theta)$, $F^\sharp = K_0(Y, z) \subseteq K_0(\theta, z)$, and $K_0(\theta, z) \subseteq F^h$. The henselization $h(K_0(\theta, z))$ is the smallest henselian subfield of $\mathbb{M}_\Gamma$ that contains $K_0(\theta, z)$, so $h(K_0(\theta, z)) \subseteq F^h$. Conversely $F^h = h(F^\sharp) \subseteq h(K_0(\theta, z))$.

(2) The field $F^h$ is algebraic over $F^\sharp$, so it has transcendence degree $2$ over $K_0$. By part 1 it is algebraic over $K_0(\theta, w)$. So $\theta$ and $w$ are algebraically independent over $K_0$, and in particular $\theta$ is transcendental over $K_0$. The field $F^\sharp$ is immediate over $K_0$, and $F^h$ is immediate over $F^\sharp$. So $F^h$ is immediate over $K_0$, and so is every field between $K_0$ and $F^h$, in particular $K_0(\theta, w)$. Both $F^\sharp$ and $K_0(\theta, w)$ lie in $F^h$, and $F^h$ is algebraic over each of them. Lemma 9.60.1 gives, for every $S$: $F^\sharp \subseteq \operatorname{cl}(S)$ if and only if $F^h \subseteq \operatorname{cl}(S)$, if and only if $K_0(\theta, w) \subseteq \operatorname{cl}(S)$. So the two fields have the same $\tau$.

(3) The data $(x, Y, z)$ have $\tau(F^\sharp) = 2$. The elements $\theta, w \in F^h$ satisfy $F^h = h(K_0(\theta, w))$ by part 1. Corollary 9.60.6, part 1, with $t'_1 = \theta$ and $t'_2 = w$, says that $(x, \theta, w)$ are data of Target T5 for $G$, with $\tau(G) = 2$ and finite distances. So they are data of T5-R. Parts 2 and 3 of Corollary 9.60.6 give the two equivalences. $\square$

Theorem 9.67.1 is Lemma 9.5.27 together with Theorem 9.44.8 for $q = 1$ and $\gamma = b = \mu\theta$, and with Theorem 9.39.17, parts 1 and 2. What is new is the point of view. The base $B$ is only a choice. If $z/\mu$ is Krasner close to an algebraic generator $\theta$ of $B$ with $Y \in K_0(\theta)$, then the datum is really a datum over the base $K_0(\theta)$.

For the family $\mathcal{C}$ the root is $A$. The polynomial $X^p - X - Y$ has the roots $A + i$ with $i \in \mathbb{F}_p$. So $\delta = 0$, and the reduction needs only $\nu(z - \mu_1A) > \nu(\mu_1)$.

**Theorem 9.67.2 (the family $\mathcal{C}$ is a family over the base $K_0(A)$).** Let $(Y, z)$ be a member of $\mathcal{C}$ or of $\mathcal{C}_2$, and put $G = K_0(A, x')$.

1. $A \in F^h$, $b = \mu_1A + \mu_2A^2 \in F^h$ and $x' \in F^h$. Also $G = K_0(A, z)$, $F^\sharp \subseteq G \subseteq F^h$, $F^h = h(G)$, and $L(A) \subseteq F^h$.
2. $\tau(F^\sharp) = \tau(G)$. If $\tau(F^\sharp) = 2$, then M($F^\sharp$) holds if and only if M($G$) holds, and $F^\sharp$ lies in (O2) if and only if $G$, with the data $(x, A, x')$, lies in (O2).
3. $\tau(F^\sharp) = 2$ if and only if $A \notin \operatorname{cl}(x')$ and $x' \notin \operatorname{cl}(A)$.
4. $(A, x')$ is a generalized Hahn datum with $\lambda = 0$, and its sharp field is $G$.
5. Let $(A, w)$ be a generalized Hahn datum, and let $\gamma \in \Gamma$ with $\gamma + \nu(w) > \nu(\mu_1)$. Then $x' = u^\gamma w$ gives a member $(Y, \mu_1A + \mu_2A^2 + x')$ of $\mathcal{C}$, or of $\mathcal{C}_2$ when $p = 2$, with $F^h = h(K_0(A, w))$. If $\tau(F^\sharp) = 2$, then $F^\sharp$ lies in (O2) if and only if $K_0(A, w)$ lies in (O2). If $\gamma + \nu(w) \ge \nu(\mu_2)$, the member lies in $\mathcal{C}_{\ge}$. So, for fixed $\mu_1$ and $\mu_2$, each of the families $\mathcal{C}$, $\mathcal{C}_{\ge}$ and $\mathcal{C}_2$ meets (O2) if and only if some generalized Hahn datum with the first generator $A$ has its sharp field in (O2).

Status: a result of this project from the research notes on the family $\mathcal{C}$, checked by the referee report on them. For $p \ge 3$, parts 1, 2 and 4 and the first claim of part 5 are Corollary 9.64.14. New are the family $\mathcal{C}_2$, part 3, and the subfamily $\mathcal{C}_{\ge}$ in part 5. Part 3 uses Proposition 9.8.6 for $\tau \ge 1$, as the report asks.

This statement is not in Lean.

*Proof.* (1) Apply Theorem 9.67.1 with $\theta = A$, $g = X^p - X - Y$ and $\mu = \mu_1$. The polynomial $g$ is separable, since $g' = -1$, and its roots are $A + i$ with $i \in \mathbb{F}_p$. So $\delta = 0$. Also $Y = \varphi(A) \in K_0(A)$. The remainder is $z - \mu_1A = \mu_2A^2 + x'$, and $\nu(\mu_2A^2) = \nu(\mu_2) - 2e_1 > \nu(\mu_1)$ and $\nu(x') > \nu(\mu_1)$. So $\nu(z - \mu_1A) > \nu(\mu_1) + \delta$. For $p = 2$ the remainder is the same element, $\mu_2(A + Y) + x' = \mu_2A^2 + x'$. Theorem 9.67.1, part 1, gives $A \in F^h$ and $F^h = h(K_0(A, z))$. Then $b \in K_0(A) \subseteq F^h$, and $x' = z - b \in F^h$. Since $b \in K_0(A)$, $K_0(A, z) = K_0(A, x') = G$. Finally $L = h(B) \subseteq F^h$ and $A \in F^h$, so $L(A) \subseteq F^h$.

(2) The remainder $\mu_2A^2 + x'$ differs from $x'$ by an element of $K_0(A)$. So $K_0(A, \mu_2A^2 + x') = G$, and parts 2 and 3 of Theorem 9.67.1 give part 2.

(3) The elements $A$ and $x'$ lie in $F^h$, so they lie in $\operatorname{cl}(F^\sharp)$, and $F^\sharp \subseteq G \subseteq \operatorname{cl}(A, x')$. Lemma 9.8.5, with $s_1 = A$ and $s_2 = x'$, gives: $F^\sharp \subseteq \operatorname{cl}(u)$ for some $u$ if and only if $A \in \operatorname{cl}(x')$ or $x' \in \operatorname{cl}(A)$. By Proposition 9.8.6, $\tau(F^\sharp) \ge 1$. So $\tau(F^\sharp) = 2$ exactly when neither inclusion holds.

(4) We check Definition 9.37.1. The exponents $-e_k$ of $A$ lie in $\Gamma$ and increase strictly to $0$, and the coefficients are $1$. Next $\nu(x') > \nu(\mu_1) > e_1 > 0$. The elements $A$ and $x'$ are algebraically independent over $K_0$, since $F^h$ is algebraic over $G$ and has transcendence degree $2$. Finally $G \subseteq F^h$ is immediate over $K_0$.

(5) Put $x' = u^\gamma w$. Then $\nu(x') = \gamma + \nu(w) > \nu(\mu_1)$. The element $A$ is algebraic over $B$ and $Y \in K_0(A)$, so $K_0(A)^{ac} = B^{ac}$. Since $w \notin K_0(A)^{ac}$, also $x' \notin B^{ac}$, so $x'$ is transcendental over $B$. The field $K_0(Y, \mu_1A + \mu_2A^2 + x')$ is a subfield of $K_0(A, w)$, and $K_0(A, w)$ is immediate over $K_0$. So the pair is a member. By part 1, $F^h = h(K_0(A, x')) = h(K_0(A, w))$, because $K_0(A, x') = K_0(A, w)$. If $\tau(F^\sharp) = 2$, then Corollary 9.60.6, part 3, gives the equivalence for (O2), since the two fields have the same henselization and the same $x$. If $\gamma + \nu(w) \ge \nu(\mu_2)$, then $\nu(x') \ge \nu(\mu_2)$, and the member lies in $\mathcal{C}_{\ge}$. For the last claim, a member of (O2) has $\tau = 2$, and part 2 turns it into the datum $(A, x')$ of part 4. Conversely, a datum $(A, w)$ in (O2) gives, by the first claims of part 5 with a large $\gamma$, a member of $\mathcal{C}_{\ge}$, or of $\mathcal{C}_2$, in (O2). Its $\tau$ is $2$ by Theorem 9.67.1, part 2. $\square$

**Remark 9.67.3 (what the reduction removes).**

1. The shape of $b$ plays no role. Every member of $\mathcal{C}$ has the decomposition $z = \mu_1A + w$ with $w = \mu_2A^2 + x'$, and $Y = Q(\mu_1A)$ with the additive polynomial $Q(X) = \mu_1^{-p}X^p - \mu_1^{-1}X$ (Lemma 9.64.12, part 1, with $\mu' = \mu_1$ and $c = 0$). So it is a decomposition as in Theorem 9.61.10, with $\beta$ the identity. Whether this decomposition has (W) depends on $x'$. For example, let $\operatorname{dist}(x', K_0) < \nu(\mu_2) - e_1$, and let the coefficients of $x'$ along exponents in $\Gamma$ that increase to $\operatorname{dist}(x', K_0)$ be algebraically independent over $k_A$. The partial sums of $A^2$ give $\operatorname{dist}(\mu_2A^2, K_0) \ge \nu(\mu_2) - e_1$, so $\operatorname{dist}(w, K_0) = \operatorname{dist}(x', K_0)$. For $a \in B^{ac} = K_0(A)^{ac}$ we have $a - \mu_2A^2 \in K_0(A)^{ac}$, so Lemma 9.9.1, part 3, with $S = \{A\}$ gives $\nu(w - a) < \operatorname{dist}(w, K_0)$. So $w$ has (W). All decompositions of all members with the same field $h(K_0(A, x'))$ decide (O2) together.
2. Theorem 9.67.1 applies in the same way to the members $\mu A + mw$ of Theorem 9.61.13, part 3, with $\theta = A$ and $\delta = 0$, whenever $\nu(mw) > \nu(\mu)$. It also applies to the Artin-Schreier centers $\mu\theta$ of Corollary 9.44.9 and Theorem 9.53.18. There $\theta$ is a root of $X^p - X - t^p(a_0Y + a_1)$, whose roots are $\theta + i$ with $i \in \mathbb{F}_p$, so $\delta = 0$. Also $Y \in K_0(\theta)$, since $a_0 \ne 0$. The conclusion $F^h = h(K_0(\theta, w'))$ is Corollary 9.44.9, part 1, because $K_0(z, w') = K_0(\theta, w')$.

Status: a result of this project from the research notes on the family $\mathcal{C}$, checked by the referee report on them, with its repair R4 in part 2. The example of (W) in part 1 is the repair R11 of that report.

This statement is not in Lean.

### Part B. Henselian good pairs at a center

Corollary 9.60.7 says that a field of (O2) has no henselian good pair. A center $b$ and its remainder $w$ generate $F^h$ over $K_0$ up to the henselization. So each center gives two candidate pairs, $(b, w)$ and $(w, b)$. This part makes that remark precise. It gives necessary conditions on (O2) that hold at every center.

**Proposition 9.67.4 (pairs at a center).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$. Let $b$ be a center, with the remainder $w = z - b$, and put $\Lambda^* = \operatorname{dist}(b, K_0)$.

1. $w \in F^h$ and $F^h = h(K_0(b, w))$. The elements $b$ and $w$ are algebraically independent over $K_0$. The element $b$ is algebraic over $B$, so $K_0(b)^{ac} = B^{ac}$. The element $w$ is not dense over $K_0(b)$, and $b$ is not dense over $K_0(w)$. So each of them has the transcendental type or the algebraic type over the other field, with a finite distance.
2. If $w$ has the transcendental type over $K_0(b)$, then M($F^\sharp$) holds, and $F^\sharp$ does not lie in (O).
3. If $b$ has the transcendental type over $K_0(w)$, then M($F^\sharp$) holds, and $F^\sharp$ does not lie in (O).
4. If (b) holds, that is $\nu(b - a) < \Lambda^*$ for every $a \in K_0(w)^{ac}$, then M($F^\sharp$) holds. Condition (a) is not needed.
5. So, if $F^\sharp$ lies in (O2), then:
   - (N1) $w$ has the algebraic type over $K_0(b)$;
   - (N2) $b$ has the algebraic type over $K_0(w)$;
   - (b) fails.

Status: a result of this project from the research notes on the question Q$_C$, checked by the referee report on them. The sentence on $K_0(b)^{ac}$ in part 1 is added as the report asks.

This statement is not in Lean.

*Proof.* (1) Since $z \in F^h$ and $b \in F^h$, $w \in F^h$. Also $Y \in h(K_0(b)) \subseteq h(K_0(b, w))$ and $z = b + w$, so $F^\sharp \subseteq h(K_0(b, w)) \subseteq F^h$, and so $F^h = h(K_0(b, w))$. The field $F^h$ has transcendence degree $2$ over $K_0$ and is algebraic over $K_0(b, w)$. So $b$ and $w$ are algebraically independent over $K_0$. In particular $b$ is transcendental over $K_0$. The element $Y$ is algebraic over $K_0(b)$ and transcendental over $K_0$. So $K_0(b, Y)$ has transcendence degree $1$ over $K_0$, $b$ is algebraic over $K_0(Y) = B$, and $K_0(b)^{ac} = B^{ac}$.

Suppose that $w$ is dense over $K_0(b)$. Then $w \in \operatorname{cl}(b)$. Also $h(K_0(b))$ lies in the closure of $K_0(b)$ (Lemma 3.57.1, part 1), so $Y \in \operatorname{cl}(b)$. Hence $z = b + w \in \operatorname{cl}(b)$, $F^\sharp \subseteq \operatorname{cl}(b)$, and $\tau(F^\sharp) \le 1$. This is false. Suppose that $b$ is dense over $K_0(w)$. Then $b \in \operatorname{cl}(w)$. Since $\operatorname{cl}(w)$ is complete and algebraically closed (Lemma 9.8.2, part 1), it contains the closure of $K_0(b)$, and so it contains $Y$. Also $z = b + w \in \operatorname{cl}(w)$. Again $\tau(F^\sharp) \le 1$, which is false. Both $b$ and $w$ lie in $F^h$. By the opening paragraph of Section 9.7, each of them has the transcendental type or the algebraic type over the other field. The distances are finite, because neither element is dense.

(2) By Corollary 9.60.6, part 1, with $t'_1 = b$ and $t'_2 = w$, the distances of $F^\sharp$ are finite, so the data $(x, Y, z)$ are data of T5-R with $\tau = 2$. By part 1, $w$ is transcendental over $k(x, b) = K_0(b)$ and $N_2 = F^h = h(k(x, b, w))$. The element $w$ is good over $K_0(b)$, so it is good over $h(K_0(b))$ (Lemma 9.24.15). So $(b, w)$ is a henselian good pair for $N_2$ (Definition 9.24.17, part 1). Corollary 9.60.7, part 1, gives M($F^\sharp$), and $F^\sharp$ does not lie in (O).

(3) The same argument with the pair $(w, b)$. The condition $N_2 = h(k(x, w, b))$ is symmetric.

(4) By part 1, $\lambda_b = \operatorname{dist}(b, K_0(w))$ is finite. Since $K_0 \subseteq K_0(w)$, $\Lambda^* \le \lambda_b$. If (b) holds, then $\nu(b - a) < \Lambda^* \le \lambda_b$ for every $a \in \mathbb{M}_\Gamma$ algebraic over $K_0(w)$. Lemma 9.6.1, part 2, with $\Omega' = \mathbb{M}_\Gamma$, gives the transcendental type of $b$ over $K_0(w)$. Part 3 concludes.

(5) A field of (O2) does not have M. So the hypotheses of parts 2, 3 and 4 fail. By part 1, "not the transcendental type" means "the algebraic type". $\square$

Part 2 is the one-step case of the proof of Proposition 9.63.6, part 2: the center chain stops at once with $V = b$. That proposition is relative to Theorem 4.1.2 through Proposition 9.24.26, but the one-step case does not use Proposition 9.24.26. So Proposition 9.67.4 needs no Theorem 4.1.2. Compare Proposition 9.63.9, which moves the first coordinate of a henselian good pair up along first levels. On (O2), and for $b \in A(B)$, part 2 is also a case of Lemma 9.18.10, part 2, side $E$, with $N = h(K_0(b))$. Parts 2 to 4 sharpen Proposition 9.53.20, parts 1 to 3, which treat the pair $(w, z)$, and Corollary 9.44.9, part 2, whose third condition "(a) and (b)" can be weakened to "(b)". The relation to Corollary 9.61.15, part 5, is this. For a center $b$, the condition (N1) is stronger than the failure of (W): if (W) held for $w$, then $\operatorname{dist}(w, K_0(b)) = \operatorname{dist}(w, K_0)$, every element of $K_0(b)^{ac} = B^{ac}$ would stay below this distance, and $w$ would have the transcendental type over $K_0(b)$ by Lemma 9.6.1, part 2. For decompositions $z = b + w$ with $b \notin F^h$, only Corollary 9.61.15, part 5, applies.

**Corollary 9.67.5 ((W) at a center, and the general exclusion).**

1. Let $(Y, z)$ be a generalized Hahn datum, and let $z = b + w$ with $b \in F^h \cap B^{ac}$ and $Y \in h(K_0(b))$. Assume (W) for $w$: $d = \operatorname{dist}(w, K_0) < \infty$, and $\nu(w - a) < d$ for every $a \in B^{ac}$. Then $F^\sharp$ does not lie in (O2). If $\tau(F^\sharp) = 2$, then M($F^\sharp$) holds.
2. Let $(Y, z)$, $\theta$, $\mu$ and $w = z - \mu\theta$ satisfy the hypotheses of Theorem 9.67.1, and let $\tau(F^\sharp) = 2$. Assume (T1) $w$ has the transcendental type over $K_0(\theta)$, or (T2) $\theta$ has the transcendental type over $K_0(w)$. Then M($F^\sharp$) holds, and $F^\sharp$ does not lie in (O).
3. Take the base of Theorem 9.61.13 with any $c_k \in k^\times$, and a monomial $\mu$ of $K_0$ with $\nu(\mu) > e_1$. Let $w = \sum_nr_nu^{l_n} \in H$ with $r_n \in k^\times$ and $l_n \in \Gamma$ increasing strictly to $L_w < \infty$, with $l_1 > \nu(\mu)$, and assume (W): $\nu(w - a) < L_w$ for each $a \in B^{ac}$. Let $m$ be a monomial of $K_0$ with $\nu(m) \ge 0$, and put $z_m = \mu A + mw$. Then $(Y, z_m)$ is a generalized Hahn datum, $K_0(Y, z_m)$ does not lie in (O2), and M holds for it when $\tau = 2$.

Status: part 1 is proved in the referee report on the research notes on the family $\mathcal{C}$, with no second reading. Parts 2 and 3 are results of this project from the research notes on the family $\mathcal{C}$, checked by the referee report on them, in the general form that the report asks for.

This statement is not in Lean.

*Proof.* (1) If $\tau(F^\sharp) \le 1$, then $F^\sharp$ is not in (O2), since (O2) consists of fields with $\tau = 2$. Let $\tau(F^\sharp) = 2$. Then $b$ is a center. By Proposition 9.67.4, part 1, $K_0(b)^{ac} = B^{ac}$. Since $K_0 \subseteq K_0(b)$, $\operatorname{dist}(w, K_0(b)) \ge d$, and (W) gives $\nu(w - a) < d$ for each $a \in K_0(b) \subseteq B^{ac}$. So $\operatorname{dist}(w, K_0(b)) = d$, and every element of $\mathbb{M}_\Gamma$ algebraic over $K_0(b)$ has $\nu(w - a) < d$. Lemma 9.6.1, part 2, gives the transcendental type of $w$ over $K_0(b)$, and Proposition 9.67.4, part 2, gives M($F^\sharp$).

(2) By Theorem 9.67.1, part 1, $b = \mu\theta$ lies in $F^h$, and $Y \in K_0(\theta) = K_0(b)$. So $b$ is a center with the remainder $w$. The types over $K_0(\theta) = K_0(b)$ do not change, and $\theta$ has the transcendental type over $K_0(w)$ if and only if $\mu\theta$ has it, since $\mu \in K_0^\times$. Proposition 9.67.4, parts 2 and 3, concludes.

(3) Theorem 9.61.13, part 3, says that $(Y, z_m)$ is a generalized Hahn datum. The element $A$ is a root of $X^p - X - Y$, with $\delta = 0$, and $Y \in K_0(A)$. Also $\nu(mw) = \nu(m) + l_1 > \nu(\mu)$. So Theorem 9.67.1 applies with $\theta = A$, and $b = \mu A \in F^h \cap B^{ac}$. The partial sums of $w$ lie in $K_0$, so $\operatorname{dist}(w, K_0) \ge L_w$, and (W) gives $\operatorname{dist}(w, K_0) = L_w$. Since $m \in K_0^\times$, the element $mw$ satisfies (W) with $d = \nu(m) + L_w$. Part 1 concludes. $\square$

Part 2 under (T2) is also Theorem 9.39.17, part 3, read through Theorem 9.44.8. Part 3 is the step that Section 9.61 left open in What stays open, item 1($\gamma$): the members with (W) and $\nu(m) + L_w \le \nu(\mu) + \rho_A$ have M whenever $\tau = 2$. Their cell, 3 or 4, stays open, and it does not matter for (O2). The alternative $A \in \operatorname{cl}(w)$ or $A \notin \operatorname{cl}(w)$ of Theorem 9.61.13, part 3, does not matter for (O2) either.

The pairs at a center also constrain the first levels. Corollary 9.63.10 says that on (O2) no coordinate of a pair of generators of $N_2$ has an algebraically maximal first level. A center and its remainder are such coordinates.

**Corollary 9.67.6 (first levels at a center on (O2)).** Let $F^\sharp$ lie in (O2), let $b$ be a center, and let $w = z - b$.

1. Neither $h(K_0(b))$ nor $h(K_0(w))$ is algebraically maximal. Relative to Lemma 2.6.11, neither is separable-algebraically maximal.
2. Let the base be a one-class base, and let $b = \mu\theta^{(t)}$ with a monomial $\mu$ of $K_0$. Then $h(K_0(b)) = L(\theta)$. Relative to Lemma 2.6.11, $L$ has a finite immediate separable extension of degree at least $p^2$, and $E = L(Z)$ is not separably defectless.

Status: a result of this project from the referee report on the research notes on the question Q$_C$ (its necessary condition (C6)), with no second reading.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.67.4, part 1, $b$ and $w$ are transcendental over $K_0$, and $N_2 = F^h = h(k(x, b, w))$. Apply Corollary 9.63.10, part 1, with $s_1 = b$. If $h(k(x, b))$ were algebraically maximal, or, relative to Lemma 2.6.11, separable-algebraically maximal, then no $s \in N_2$ would satisfy $N_2 = h(k(x, b, s))$. But $s = w$ does. The same argument with $s_1 = w$ and $s = b$ gives the claim for $h(K_0(w))$.

(2) The element $\theta$ is algebraic over $B$, and $Y \in K_0(\theta)$, since $\varphi(\theta) = t^p(a_0Y + a_1)$ with $a_0 \ne 0$. So $K_0(b) = K_0(\theta) = B(\theta)$, and $h(K_0(b)) = h(B(\theta)) = L(\theta)$, because $L(\theta)$ is a finite extension of the henselian field $L$. By part 1, relative to Lemma 2.6.11, $L(\theta)$ is not separable-algebraically maximal. So it has a proper immediate separable algebraic extension, and then also a proper finite one, $L''$. The extension $L(\theta)/L$ is immediate and separable of degree $p$ (Corollary 9.44.3). So $L''/L$ is finite, immediate and separable, of degree $p[L'' : L(\theta)] > p$. By Corollary 9.53.7, part 2, $E$ is not separably defectless. The degree of a finite immediate extension of the henselian field $L$ is a power of $p$, so $[L'' : L] \ge p^2$. $\square$

So a datum of (O2) with a center $\mu\theta^{(t)}$ would answer Section 9.53, What stays open, item 1, relative to Lemma 2.6.11. Without Lemma 2.6.11 it still gives that $L(\theta)$ is not algebraically maximal.

For the Artin-Schreier centers, condition (b) is a condition on $Y$ alone. This is the next lemma. It holds in every one-class setting, with the threshold $\lambda$.

**Lemma 9.67.7 (condition (b) at an Artin-Schreier center).** Take a one-class setting, with any coefficients $c_n \in k^\times$. Let $t$ be a monomial of $K_0$ with (44.2) for $\eta = Z$, let $\theta = \theta^{(t)}$, and let $\mu$ be a monomial of $K_0$. Put $\Lambda^* = \operatorname{dist}(\mu\theta, K_0)$.

1. $\Lambda^* = \nu(\mu) + \nu(t) + D$, and $\nu(\mu\theta_1) \ge \Lambda^*$.
2. Let $\Omega \subseteq \mathbb{M}_\Gamma$ be a perfect field with $K_0 \subseteq \Omega$. Then $\nu(\mu\theta - a) \ge \Lambda^*$ for some $a \in \Omega$ if and only if $\nu(Y - c) \ge \lambda$ for some $c \in \Omega$.
3. Let $w \in \mathbb{M}_\Gamma$ with $Y \notin K_0(w)^{ac}$. Then condition (b) for the center $\mu\theta$ and the field $K_0(w)^{ac}$ holds if and only if $\operatorname{dist}(Y, K_0(w)^{ac}) \le \lambda$.

Status: a result of this project from the research notes on the question Q$_C$, checked by the referee report on them. The notes state it in (S1). The form with the threshold $\lambda$ in all one-class settings is the repair R3 of the report.

This statement is not in Lean.

*Proof.* (1) Let $d \in K_0$. Theorem 9.44.2, part 3, with $L = h(B) \supseteq K_0$, gives $\nu(\theta - d) = \nu(t) + \nu(Z - d/t)$, and $d/t$ runs through $K_0$ with $d$. The partial sums of $Z = \sum_nc'_nu^{f_n}$ lie in $K_0$, and $\nu(Z - \sum_{n \le N}c'_nu^{f_n}) = f_{N + 1}$, which tends to $D$. So $\operatorname{dist}(Z, K_0) \ge D$. Also $\operatorname{dist}(Z, K_0) \le \operatorname{dist}(Z, L) = D$. Hence $\operatorname{dist}(\theta, K_0) = \nu(t) + D$, and $\Lambda^* = \nu(\mu) + \nu(t) + D$. By Theorem 9.44.2, part 1, $\nu(\mu\theta_1) = \nu(\mu) + \omega/p \ge \nu(\mu) + \nu(t) + D = \Lambda^*$.

(2) By part 1 and the ultrametric inequality, $\nu(\mu\theta - a) \ge \Lambda^*$ if and only if $\nu(\mu tZ - a) \ge \Lambda^*$. Put $a' = a/(\mu t)$. Since $\mu t \in K_0^\times \subseteq \Omega$, the map $a \mapsto a'$ is a bijection of $\Omega$, and $\nu(\mu tZ - a) \ge \Lambda^*$ if and only if $\nu(Z - a') \ge D$. Since $(Z - a')^p = Z^p - a'^p$, this holds if and only if $\nu(Z^p - a'^p) \ge pD$. By (44.1), $Z^p - a'^p = a_0(Y - c)$ with $c = (a'^p - a_1)/a_0 \in \Omega$, and $pD = \nu(a_0) + \lambda$. So the condition is $\nu(Y - c) \ge \lambda$. The map $a' \mapsto (a'^p - a_1)/a_0$ is a bijection of $\Omega$ onto $\Omega$, because $\Omega$ is perfect and $a_0, a_1 \in K_0 \subseteq \Omega$.

(3) The field $\Omega = K_0(w)^{ac}$ is perfect. By part 2, (b) holds if and only if $\nu(Y - c) < \lambda$ for every $c \in \Omega$. Since $Y \notin \Omega$, Lemma 9.53.1 says that $\operatorname{dist}(Y, \Omega)$ is not attained. So this is the statement $\operatorname{dist}(Y, \Omega) \le \lambda$. $\square$

In (S1) and (S2), $\lambda = 0$. The remainder $w = z - b$ depends on the center. So for each center $\mu\theta^{(t)}$, $\mu Z$ or $\mu'Y$ over a one-class base, condition (b) is the statement $\operatorname{dist}(Y, K_0(w)^{ac}) \le \lambda$ for the remainder $w$ of that center. For $\mu Z$ the proof is the same with $t = 1$ and $\theta_1 = 0$, and for $\mu'Y$ it is direct. Lemma 9.67.7 does not cover condition (b) of Theorem 9.39.17, part 4, for other centers.

**Corollary 9.67.8 (necessary conditions at a center).**

1. Let $F^\sharp$ lie in (O2), let $b$ be a center with the remainder $w$, and put $\Lambda^* = \operatorname{dist}(b, K_0)$.
   - (3$'$) Condition (b) fails: $\nu(b - a) \ge \Lambda^*$ for some $a \in K_0(w)^{ac}$.
   - (4$'$) Let the base be a one-class base, and let $b = \mu\theta$ with $t$, $\theta$ and $\mu$ as in Theorem 9.44.6. Then $\operatorname{dist}(Y, K_0(w)^{ac}) > \lambda$ and $\operatorname{trdeg}(k_w(c_n : n \ge 1)/k_w) < \infty$, with no hypothesis on $\nu(w)$. If moreover $\nu(w) > \nu(\mu)$, then (a) holds.
2. Let $(Y, z)$ be a member of $\mathcal{C}$ or of $\mathcal{C}_2$, and let $w \in F^h$ with $F^h = h(K_0(A, w))$. Assume that $\operatorname{supp}(w) \cap (-\infty, L_w) = \{l_1 < l_2 < \cdots\}$ with $l_n \in \Gamma$ increasing strictly to a real number $L_w$, and that the coefficients of $w$ at the $l_n$ are algebraically independent over $k_A$. Then $\operatorname{dist}(w, K_0(A)) = L_w$, $w$ has the transcendental type over $K_0(A)$, and $F^\sharp$ does not lie in (O2). If $\tau(F^\sharp) = 2$, then M($F^\sharp$) holds.
3. Let $(Y, z)$ be a member of $\mathcal{C}$ or of $\mathcal{C}_2$ with $F^\sharp$ in (O2), and let $w \in F^h$ with $F^h = h(K_0(A, w))$. Then:
   1. $w \notin \operatorname{cl}(A)$ and $A \notin \operatorname{cl}(w)$. So $\lambda_w = \operatorname{dist}(w, K_0(A))$ and $\operatorname{dist}(A, K_0(w))$ are finite.
   2. $w$ does not have the transcendental type over $K_0(A)$. Equivalently, some $a \in K_0(A)^{ac}$ has $\nu(w - a) \ge \lambda_w$, and then $\operatorname{dist}(w, K_0(A)^{ac}) > \lambda_w$.
   3. $A$ does not have the transcendental type over $K_0(w)$. So $\operatorname{dist}(A, K_0(w)^{ac}) > \operatorname{dist}(A, K_0(w)) \ge 0 = \operatorname{dist}(A, K_0)$.
   4. (The coefficient tie.) $\operatorname{trdeg}(k_A(w_e : e \in \operatorname{supp}(w), e < \lambda_w)/k_A) < \infty$.
   5. Condition (b) fails for the center $\mu_1A$ with the remainder $z - \mu_1A$: some $a \in K_0(z - \mu_1A)^{ac}$ has $\nu(\mu_1A - a) \ge \nu(\mu_1)$.

Status: part 1 is a result of this project from the research notes on the question Q$_C$, checked by the referee report on them, in the form of its repair R7. Parts 2 and 3 are results of this project from the research notes on the family $\mathcal{C}$, checked by the referee report on them, with its repairs R6 to R8.

This statement is not in Lean.

*Proof.* (1) Part (3$'$) is Proposition 9.67.4, part 5. For (4$'$), the center $\mu\theta$ has $Y \in K_0(\theta)$, as in the proof of Corollary 9.67.6, part 2. By (3$'$) and Lemma 9.67.7, part 2, with $\Omega = K_0(w)^{ac}$, some $c \in K_0(w)^{ac}$ has $\nu(Y - c) \ge \lambda$. By Proposition 9.67.4, part 1, $b$ is algebraic over $B$ and $b, w$ are algebraically independent, so $Y \notin K_0(w)^{ac}$. Lemma 9.53.1 gives $\operatorname{dist}(Y, K_0(w)^{ac}) > \lambda$. In the proof of Proposition 9.53.20, part 4, the hypothesis $\nu(w) > \nu(\mu)$ is used only to get (a), and (a) is used only to get the failure of (b). The rest of that proof uses only the failure of (b), the value $\Lambda^* = \Lambda_\theta$ of Theorem 9.53.19, part 2, which does not use (Gen), and Lemma 9.9.1, part 3. With (3$'$), the same proof gives the bound on the transcendence degree. Finally, by Lemma 9.67.7, part 1, and Theorem 9.44.2, part 1, $\Lambda^* = \nu(\mu) + \nu(t) + D \le \nu(\mu) + \omega/p < \nu(\mu)$. So $\nu(w) > \nu(\mu)$ gives (a).

(2) Put $w_N = \sum_{n \le N}w_{l_n}u^{l_n} \in K_0$. Since the support of $w$ below $L_w$ is $\{l_n\}$, $\nu(w - w_N) = l_{N + 1}$, so $\operatorname{dist}(w, K_0) \ge L_w$. Lemma 9.9.1, part 3, with $S = \{A\}$, gives $\nu(w - a) < L_w$ for every $a \in K_0(A)^{ac}$. In particular $w$ is transcendental over $K_0(A)$ and $\operatorname{dist}(w, K_0(A)) = L_w$. Lemma 9.6.1, part 2, gives the transcendental type of $w$ over $K_0(A)$. If $\tau(F^\sharp) \le 1$, $F^\sharp$ is not in (O2). Let $\tau(F^\sharp) = 2$. By Theorem 9.67.2, part 1, $A \in F^h$. So $(A, w)$ is a pair of elements of $N_2 = F^h$ with $w$ transcendental over $k(x, A)$, $N_2 = h(k(x, A, w))$ and $w$ good over $k(x, A)$. The data are data of T5-R by Corollary 9.60.6, part 1. So $(A, w)$ is a henselian good pair, and Corollary 9.60.7, part 1, gives M($F^\sharp$).

(3.1) The field $\operatorname{cl}(A)$ is complete and algebraically closed. If $w \in \operatorname{cl}(A)$, then it contains $K_0(A, w)$, its closure, and so $h(K_0(A, w)) = F^h \supseteq F^\sharp$. Then $\tau(F^\sharp) \le 1$, which is false. The case $A \in \operatorname{cl}(w)$ is the same. Lemma 9.8.2, part 3, gives finite distances to $K_0(A)^{ac}$ and to $K_0(w)^{ac}$, so also to $K_0(A)$ and to $K_0(w)$.

(3.2) By part 2 of this corollary, read for the pair $(A, w)$ in its proof, the transcendental type of $w$ over $K_0(A)$ gives M($F^\sharp$). So $w$ does not have it. By Lemma 9.6.1, part 2, some $a$ algebraic over $K_0(A)$ has $\nu(w - a) \ge \lambda_w$. Since $w \notin K_0(A)^{ac}$, Lemma 9.53.1 says that $\operatorname{dist}(w, K_0(A)^{ac})$ is not attained, so it is larger than $\lambda_w$. The converse direction is Lemma 9.6.1, part 1.

(3.3) The same argument with the pair $(w, A)$. Also $\operatorname{dist}(A, K_0(w)) \ge \operatorname{dist}(A, K_0) = 0$ by Proposition 9.64.11, part 1, or Theorem 9.61.13, part 1.

(3.4) Suppose that the transcendence degree is infinite. Choose infinitely many points $e < \lambda_w$ of the support of $w$ whose coefficients are algebraically independent over $k_A$. The support is well ordered, so these points contain a strictly increasing sequence $e'_1 < e'_2 < \cdots$. It is bounded by $\lambda_w$, so it has a limit $\lambda' \le \lambda_w$. Lemma 9.9.1, part 3, with $S = \{A\}$, gives $\nu(w - a) < \lambda'$ for every $a \in K_0(A)^{ac}$. If $\lambda' < \lambda_w$, this contradicts $\operatorname{dist}(w, K_0(A)) = \lambda_w$. If $\lambda' = \lambda_w$, it contradicts part 3.2.

(3.5) The center $b = \mu_1A$ lies in $F^h$ by Theorem 9.67.2, part 1, and $Y \in K_0(A) = K_0(b)$. By Theorem 9.61.13, part 1, $\Lambda^* = \operatorname{dist}(\mu_1A, K_0) = \nu(\mu_1)$. The remainder $\mu_2A^2 + x'$ has a value larger than $\nu(\mu_1)$, so (a) holds. Proposition 9.53.20, part 3, says that (a) or (b) fails. So (b) fails. $\square$

Part 3.3 with $w = z - \mu_1A$ gives some $a \in K_0(w)^{ac}$ with $\nu(A - a) > 0$, which is stronger than part 3.5. Part 2 excludes Example 9.64.15 from (O2). There $w = x' = \sum_n\alpha_nu^{3 - \beta^n}$, the exponents $3 - \beta^n$ lie in $\Gamma$ and increase strictly to $3$, the support of $x'$ is exactly this set, $k_A = \overline{\mathbb{F}}_3$, and the $\alpha_n$ are algebraically independent over it. By Corollary 9.64.14, part 1, $F^h = h(K_0(A, x'))$. The value $\tau$ of that example stays unknown.

By Theorem 9.67.2, the choice of $x'$ in $\mathcal{C}$ is a choice of a generalized Hahn datum $(A, x')$ over the base $K_0(A)$, up to the moves $x' \mapsto u^\gamma x'$ and $x' \mapsto x' + e$ with $e \in h(K_0(A))$. Part 2 removes every $x'$ whose coefficients are generic along a sequence of exponents that tends to its distance to $K_0$. If $x' \in \operatorname{cl}(A)$, for example $x' = a + c$ with $a \in K_0(A)^{ac}$ and $c \in \hat K_0$, then $\tau \le 1$ by Theorem 9.67.2, part 3. An infinite independent family of coefficients of $x'$ below its distance to $K_0(A)$ is impossible on (O2), by part 3.4. What part 3 leaves is a tied $x'$: it has the algebraic type over $K_0(A)$, $A$ has the algebraic type over $K_0(x')$, and the coefficients of $x'$ below $\lambda_{x'}$ have finite transcendence degree over $k_A$. When $k = \overline{\mathbb{F}}_p$, part 3.4 is empty, and no member of $\mathcal{C}$ is excluded by a coefficient argument. Part C treats this case by counting.

### Part C. The bases of Q$_C$ and counting over $\overline{\mathbb{F}}_p$

From now on we fix two explicit bases, one for $p = 2$ and one for $p = 3$. Both use the same exponents. For $p = 3$ the base is the literal E8 base with all coefficients $1$. Over $k = \overline{\mathbb{F}}_p$ every coefficient of every series is algebraic over $\mathbb{F}_p$, so Lemma 9.9.1 gives nothing. We replace it by a counting argument.

Let $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, and write $x_1 = u$ and $x_2 = u^{\sqrt2}$. So $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $K_0 = k(u, u^{\sqrt2})$. Put $\beta = 3 - 2\sqrt2$, $\delta_n = \beta^{4n}$ for $n \ge 1$, and
$$Y_p = \sum_{n \ge 1}u^{-\delta_n} \in H.$$

**Proposition 9.67.9 (the two bases).**

1. $\beta^4 = 577 - 408\sqrt2$ and $\beta^{-4} = 577 + 408\sqrt2 > 3$. The $\delta_n$ lie in $\Gamma$ and decrease strictly to $0$, and $\delta_n \equiv 1$ modulo $24\Gamma$. So, for $p = 2$ and for $p = 3$, every $\delta_n$ lies in the class of $1$ modulo $p\Gamma$, and $B = K_0(Y_p)$ is a one-class base of type (S1) with $g = 1$. The element $Z = \sum_nu^{f_n}$ with $f_n = (1 - \delta_n)/p \in \Gamma$ has $Z^p = uY_p$, and the $f_n$ increase strictly to $D = 1/p$.
2. Let $p = 3$. Then the $\delta_n$ are the sequence E8 of Example 9.33.38, and $Y_3$ is E8 with $c_n = 1$. With $t = u^{-1}$, Example 9.44.4, part 2, gives $\theta^3 - \theta = u^{-2}Y_3$, $\omega = -193 + 136\sqrt2 \notin 3\Gamma$ and $\operatorname{dist}(\theta, L) = -2/3$.
3. Let $p = 2$. Then the $\delta_n$ are the terms of index $4n$ of the sequence E2, $\delta_n = \beta^n$, of Example 9.44.4, part 1. With $t = u^{-1}$: $\nu(Z) = -288 + 204\sqrt2$, which lies in $(0.49, 0.5)$; condition (44.2) holds; $\theta^2 - \theta = u^{-1}Y_2$; $\omega = -289 + 204\sqrt2 \notin 2\Gamma$; and $\operatorname{dist}(\theta, L) = -1/2$.
4. In both cases $\mu = u$ satisfies $\nu(\mu) = 1 > -\omega$. Also $e_k = \delta_k$ satisfies $e_k > pe_{k + 1}$, so $A = Y_p$ is a series of the family $\mathcal{C}$ for $p = 3$, of the family $\mathcal{C}_2$ for $p = 2$, and of Theorem 9.61.13 with $c_k = 1$. For $p = 3$ it is the series $A$ of Example 9.57.8, part 1, and of Example 9.64.15.

Status: a result of this project from the research notes on the family $\mathcal{C}$ and on the question Q$_C$, checked by the referee reports on them. The numbers for $p = 2$ are the repair R9 of the report on the family $\mathcal{C}$.

This statement is not in Lean.

*Proof.* (1) We have $\beta^2 = 17 - 12\sqrt2$ and $(17 - 12\sqrt2)^2 = 289 + 288 - 408\sqrt2 = 577 - 408\sqrt2$. Also $(577 - 408\sqrt2)(577 + 408\sqrt2) = 577^2 - 2 \cdot 408^2 = 332929 - 332928 = 1$, and $577 + 408\sqrt2 > 3$. So $0 < \beta^4 < 1$, and the $\delta_n$ decrease strictly to $0$. Next $\beta^4 - 1 = 576 - 408\sqrt2 = 24(24 - 17\sqrt2) \in 24\Gamma$. The group $\Gamma = \mathbb{Z}[\sqrt2]$ is a ring, and $\beta^{4n} - 1 = (\beta^4 - 1)(\beta^{4(n - 1)} + \dots + 1)$. So $\delta_n \equiv 1$ modulo $24\Gamma$, hence modulo $2\Gamma$ and modulo $3\Gamma$. All exponents of $Y_p$ lie in the class of $1 = 1 \cdot 1 + 0 \cdot \sqrt2$, so $R$ has one element, $g = 1$, and the normalization of Section 9.33 changes nothing. Then $f_n = (1 - \delta_n)/p \in \Gamma$. In characteristic $p$ the Frobenius map raises each coefficient to the power $p$ and multiplies each exponent by $p$. All coefficients are $1$, so $Z^p = \sum_nu^{1 - \delta_n} = uY_p$. The $f_n$ increase strictly to $1/p$.

(2) The sequence E8 of Example 9.33.38 has $p = 3$ and $\delta_n = (577 - 408\sqrt2)^n = \beta^{4n}$. Example 9.44.4, part 2, allows any $c_n \in k^\times$, so it applies with $c_n = 1$. There $\nu(Z) = -192 + 136\sqrt2$, so $\omega = \nu(t) + \nu(Z) = -193 + 136\sqrt2$. Its coordinate at $1$ is $-193$, which is not divisible by $3$, so $\omega \notin 3\Gamma$. By Corollary 9.44.3, $\operatorname{dist}(\theta, L) = -1 + 1/3 = -2/3$.

(3) Put $\lambda_0 = \sqrt2 - 1$. Then $\lambda_0^2 = 3 - 2\sqrt2 = \beta$, so E2 has $\delta_n = \lambda_0^{2n} = \beta^n$, and its terms of index $4n$ are $\beta^{4n}$. Now $\nu(Z) = f_1 = (1 - 577 + 408\sqrt2)/2 = -288 + 204\sqrt2$. We have $(204\sqrt2)^2 = 83232$, and $288.49^2 < 83232 < 288.5^2$ (Exercise 1). So $288.49 < 204\sqrt2 < 288.5$, and $\nu(Z) \in (0.49, 0.5)$. With $\nu(t) = -1$ and $D = 1/2$, (44.2) reads $-1 \le \nu(Z) - 1$, which holds since $\nu(Z) > 0$. By Corollary 9.44.3, $\varphi(\theta) = t^2Z^2 = u^{-2} \cdot uY_2 = u^{-1}Y_2$ and $\operatorname{dist}(\theta, L) = -1 + 1/2 = -1/2$. Finally $\omega = -1 + \nu(Z) = -289 + 204\sqrt2$, and its coordinate at $1$ is odd, so $\omega \notin 2\Gamma$.

(4) For $p = 3$, $-\omega = 193 - 136\sqrt2$, which is about $0.667$. For $p = 2$, $-\omega = 289 - 204\sqrt2 \in (0.5, 0.51)$ by part 3. In both cases $-\omega < 1$. Next $e_k/e_{k + 1} = \beta^{-4} > 3 \ge p$. The exponents $-e_k$ lie in $\Gamma$ and the coefficients are $1$, so $Y_p$ is a series $A$ as in the Setting and in Theorem 9.61.13. Example 9.57.8, part 1, and Example 9.64.15 use $p = 3$, the same $\Gamma$ and $e_k = \beta^{4k}$, with coefficients $1$. $\square$

So for $p = 3$ the series $Y_3$ plays two roles. It is the base series of a one-class base of type (S1), with the separable center $\mu\theta$. It is also the root $A$ of the base $K_0(\varphi(Y_3))$ of the family $\mathcal{C}$ and of Theorem 9.61.13. The same holds for $Y_2$ with $\mathcal{C}_2$. The next theorem uses the first role, and its part 5 uses the second.

**Theorem 9.67.10 (data with a center and M over a countable field).** Take a one-class setting, with $\lambda \le 0$ in (S3), and any coefficients $c_n \in k^\times$. Assume that $k$ is countable, for example $k = \overline{\mathbb{F}}_p$. Let $t$, $\theta$, $\omega$ and $\mu$ be as in Theorem 9.53.18: $t$ is a monomial with (44.2) for $\eta = Z$, $\theta = \theta^{(t)}$, and $\mu$ is a monomial with $\nu(\mu) > -\omega$. Put $\Lambda_\theta = \nu(\mu) + \nu(t) + D$. Let $l_1 < l_2 < \cdots$ be elements of $\Gamma$ with the limit $\Lambda_w < \infty$ and $l_1 > \nu(\mu)$. Let $S \subseteq k^\times$ have at least two elements. For $\alpha = (\alpha_n) \in S^{\mathbb{N}}$ put
$$w'_\alpha = \sum_n\alpha_nu^{l_n} \in H, \qquad z_\alpha = \mu\theta + w'_\alpha, \qquad F_\alpha = K_0(Y, z_\alpha),$$
and let $\mathcal{N}$ be the set of the $\alpha$ for which some $a \in B^{ac}$ has $\nu(w'_\alpha - a) \ge \Lambda_w$.

1. $\mathcal{N}$ is countable, and $S^{\mathbb{N}} \setminus \mathcal{N}$ is uncountable. For $\alpha \notin \mathcal{N}$, (W) holds for $w'_\alpha$ with $d = \Lambda_w$.
2. Let $\alpha \notin \mathcal{N}$. Then parts 1 to 3 of Theorem 9.53.18 and parts 1 and 2 of Theorem 9.53.19 hold for $(Y, z_\alpha)$. So $(Y, z_\alpha)$ is a generalized Hahn datum in regime (A), $\nu(z_\alpha) = \nu(\mu) + \omega > 0$, $\mu\theta \in F^h$, $A(B) = L(\theta)$, FIN holds at $B$, and $\Lambda^* = \operatorname{dist}(\mu\theta, K_0) = \Lambda_\theta$. Condition (a) of Theorem 9.53.19, part 3, also holds: $\nu(w'_\alpha) > \Lambda_\theta$.
3. Let $\alpha \notin \mathcal{N}$. Then $F_\alpha$ does not lie in (O2). If $\tau(F_\alpha) = 2$, then M($F_\alpha$) and M($F_\alpha^\flat$) hold.
4. Let $\alpha \notin \mathcal{N}$. Then $\tau(F_\alpha) = 2$ if and only if $Y \notin \operatorname{cl}(z_\alpha)$. This holds if $Y \notin \operatorname{cl}(w'_\alpha)$, that is, if $\operatorname{dist}(Y, K_0(w'_\alpha)^{ac}) < \infty$.
5. (The same counting for the bases of Theorem 9.61.13.) Take the base of Theorem 9.61.13 with any $c_k \in k^\times$, with $k$ countable. Let $\mu$ be a monomial with $\nu(\mu) > e_1$, let $l_1 < l_2 < \cdots$ be elements of $\Gamma$ with the limit $L_w < \infty$ and $l_1 > \nu(\mu)$, and let $S$ be as above. Put $w_\alpha = \sum_n\alpha_nu^{l_n}$. Then for all $\alpha \in S^{\mathbb{N}}$ outside a countable set, (W) holds for $w_\alpha$. For such $\alpha$ and each monomial $m$ with $\nu(m) \ge 0$, the pair $(Y, \mu A + mw_\alpha)$ is a generalized Hahn datum in regime (A), $\tau(F^\sharp) = 2$ if and only if $A \notin \operatorname{cl}(w_\alpha)$, and $F^\sharp$ does not lie in (O2). If $\tau(F^\sharp) = 2$, then M($F^\sharp$) and M($F^\flat$) hold.

Status: parts 1 to 4 are a result of this project from the research notes on the question Q$_C$, checked by the referee report on them. Part 5 is proved in the referee report on the research notes on the question Q$_C$, with no second reading. Of Theorems 9.53.18 and 9.53.19, exactly the following hold for these data: parts 1 to 3 of Theorem 9.53.18, parts 1 and 2 of Theorem 9.53.19, and condition (a) of Theorem 9.53.19, part 3. Part 4 of Theorem 9.53.18 and condition (b) of Theorem 9.53.19, part 3, are not proved. M comes from Corollary 9.67.5 instead.

This statement is not in Lean.

*Proof.* (1) Let $\alpha \in \mathcal{N}$, with a witness $a \in B^{ac}$. Then $\nu(w'_\alpha - a) \ge \Lambda_w > l_n$ for every $n$. So the coefficient $a_{l_n}$ of $a$ at $l_n$ equals the coefficient $\alpha_n$ of $w'_\alpha$ at $l_n$ (Exercise 1 of Section 9.64). Hence $\alpha = (a_{l_n})_n$, and $\mathcal{N}$ lies in the image of the map $a \mapsto (a_{l_n})_n$ on $B^{ac}$. The field $K_0 = k(x)$ is countable, so $B = K_0(Y)$ is countable. A countable field has only countably many polynomials, and each has finitely many roots. So $B^{ac}$ is countable, and so is $\mathcal{N}$. The set $S^{\mathbb{N}}$ has at least the cardinality of $\{0, 1\}^{\mathbb{N}}$, so it is uncountable. Let $\alpha \notin \mathcal{N}$. Then $\nu(w'_\alpha - a) < \Lambda_w$ for each $a \in B^{ac}$. The partial sums $\sum_{n \le N}\alpha_nu^{l_n}$ lie in $K_0$, and their distances to $w'_\alpha$ are $l_{N + 1}$, which increase to $\Lambda_w$. So $\operatorname{dist}(w'_\alpha, K_0) = \Lambda_w$, and (W) holds with $d = \Lambda_w$.

(2) In the proofs of Theorems 9.53.18 and 9.53.19, the hypothesis (Gen) enters only through the steps (i) and (ii). Step (i) states that $\nu(w' - a) < \Lambda_w$ for every $a \in B^{ac}$, that $w'$ is transcendental over $B$, that $w' \notin \operatorname{cl}(Y)$, and that $\operatorname{dist}(w', B^{ac}) = \operatorname{dist}(w', K_0) = \Lambda_w$. For $\alpha \notin \mathcal{N}$, the first claim is part 1. It gives the second, since an element $a = w'_\alpha$ of $B^{ac}$ would have $\nu(w'_\alpha - a) = \infty$. With part 1 it gives the fourth, and then the third by Lemma 9.8.2, part 3. So step (i) holds. Parts 1 to 3 of Theorem 9.53.18 use only step (i), Theorem 9.44.2, the proof of Theorem 9.44.6, Lemma 9.6.1, Lemma 9.2.2 and Lemma 9.5.27. Parts 1 and 2 of Theorem 9.53.19 use only step (i) and results without (Gen). So all these parts hold. Step (ii) is used only in part 4 of Theorem 9.53.18 and in condition (b) of Theorem 9.53.19, part 3. Condition (a) reads $\nu(w'_\alpha) \ge \Lambda^*$. It holds since $\nu(w'_\alpha) = l_1 > \nu(\mu) > \Lambda_\theta$, where the last inequality is $\nu(t) + D \le \omega/p < 0$ (Theorem 9.44.2, part 1).

(3) By part 2, $b = \mu\theta$ lies in $F^h$. It is algebraic over $B$, and $Y \in K_0(\theta) = K_0(b)$, since $\varphi(\theta) = t^p(a_0Y + a_1)$ with $a_0 \ne 0$. By part 1, (W) holds for the remainder $z_\alpha - b = w'_\alpha$. Corollary 9.67.5, part 1, gives that $F_\alpha$ does not lie in (O2), and M($F_\alpha$) when $\tau(F_\alpha) = 2$. Theorem 9.37.5, part 4, then gives M($F_\alpha^\flat$).

(4) By Proposition 9.8.6, $\tau(F_\alpha) \ge 1$. By Lemma 9.8.5 with $(s_1, s_2) = (Y, z_\alpha)$, $\tau(F_\alpha) \le 1$ if and only if $z_\alpha \in \operatorname{cl}(Y)$ or $Y \in \operatorname{cl}(z_\alpha)$. The field $\operatorname{cl}(Y)$ contains $B^{ac}$, so it contains $\mu\theta$. If $z_\alpha \in \operatorname{cl}(Y)$, then $w'_\alpha \in \operatorname{cl}(Y)$, against step (i). So $\tau(F_\alpha) = 2$ if and only if $Y \notin \operatorname{cl}(z_\alpha)$. Now let $Y \notin \operatorname{cl}(w'_\alpha)$, and suppose that $Y \in \operatorname{cl}(z_\alpha)$. The field $\operatorname{cl}(z_\alpha)$ is algebraically closed and contains $K_0(Y)$, so it contains $\mu\theta$ and $w'_\alpha = z_\alpha - \mu\theta$. Theorem 9.8.4 with $(s_1, s_2) = (Y, w'_\alpha)$ and $u = z_\alpha$ gives $Y \in \operatorname{cl}(w'_\alpha)$ or $w'_\alpha \in \operatorname{cl}(Y)$. Both are false. The last claim is Lemma 9.8.2, part 3.

(5) The field $B = K_0(\varphi(A))$ is countable, and so is $B^{ac} = K_0(A)^{ac}$. As in part 1, the $\alpha$ for which some $a \in B^{ac}$ has $\nu(w_\alpha - a) \ge L_w$ lie in the image of $a \mapsto (a_{l_n})_n$, which is countable. For the other $\alpha$, (W) holds for $w_\alpha$. Theorem 9.61.13, part 3, gives the datum and regime (A), and its cases (i) and (ii) give $\tau(F^\sharp) = 2$ if and only if $A \notin \operatorname{cl}(w_\alpha)$. Corollary 9.67.5, part 3, gives that $F^\sharp$ does not lie in (O2), and M($F^\sharp$) when $\tau = 2$. Theorem 9.37.5, part 4, gives M($F^\flat$). $\square$

Part 3 gives M without condition (E) of Theorem 9.61.10. That theorem would also give cell 3, but only under (E): $\rho = \operatorname{dist}(\mu\theta, \operatorname{cl}(w'_\alpha)) < \Lambda_w$. For the members of Theorem 9.67.10 over $\overline{\mathbb{F}}_p$, condition (E) is not known. So their cell stays open. This does not matter for (O2), since they are not in (O2) whatever $\tau$ is.

What part 4 leaves is the statement $Y \notin \operatorname{cl}(z_\alpha)$ for one $\alpha \notin \mathcal{N}$. Here $Y \notin \operatorname{cl}(\emptyset)$ (Remark 9.67.13) and $z_\alpha \notin \operatorname{cl}(Y)$ (step (i)). So a failure $Y \in \operatorname{cl}(z_\alpha)$ would be a failure of exchange for the closure operator $\operatorname{cl}$ at $(Y, z_\alpha)$. Question 9.8.24 concerns the different relation "algebraic over $L_u$", and a positive answer to it does not decide this. Exchange for $\operatorname{cl}$ can fail in general (the paragraph after Question 9.8.24), and it fails in some data of T5-R with $\tau = 1$ (Theorem 9.71.8). The same holds for $A \notin \operatorname{cl}(w_\alpha)$ in part 5.

The next two remarks explain why the counting cannot be replaced by an explicit choice or by a limit argument. The third remark removes a hypothesis on $Y$ that part 4 seems to need.

**Remark 9.67.11 (the instance of Section 9.53 with coefficients $1$).** In the instance after Theorem 9.53.18 we have $t = u^{-1}$, $\mu = u$ and $l_n = 2 - \delta_n$. Take $c_n = 1$ and $\alpha_n = 1$ for all $n$. Then
$$w' = \sum_nu^{2 - \delta_n} = u^2Y \in B.$$
So $z = u\theta + u^2Y$ is algebraic over $B$, and $(Y, z)$ is not a generalized Hahn datum. In Theorem 9.67.10, $\alpha = (1, 1, \dots)$ lies in $\mathcal{N}$, with the witness $a = u^2Y$. The instance in Section 9.53 assumes generic $c_n$, so it is correct. The remark shows that the genericity is needed for that choice of the $l_n$.

Status: a result of this project from the research notes on the question Q$_C$, checked by the referee report on them.

This statement is not in Lean.

**Remark 9.67.12 (no limit argument on this family).** Let $\alpha \ne \alpha'$ in $S^{\mathbb{N}}$, and let $n$ be the first index with $\alpha_n \ne \alpha'_n$. Then $w'_\alpha - w'_{\alpha'}$ has the leading term $(\alpha_n - \alpha'_n)u^{l_n}$, so $\nu(w'_\alpha - w'_{\alpha'}) = l_n < \Lambda_w$. So every ball $\{y : \nu(y - c) \ge \Lambda_w\}$ contains at most one of the points $w'_\alpha$: the image of $S^{\mathbb{N}}$ is uniformly discrete. In particular the map $\alpha \mapsto w'_\alpha$ is not continuous from the product topology to the valuation topology. So we cannot show that the bad sets of $\alpha$ are closed, and a Baire category argument gives nothing beyond the counting. The finiteness of $\Lambda_w$ is needed: if $l_n \to \infty$, then $w'_\alpha \in \hat K_0 \subseteq \operatorname{cl}(Y)$, so $z_\alpha \in \operatorname{cl}(Y)$ and $\tau \le 1$ (Exercise 5).

Status: a result of this project from the research notes on the question Q$_C$, checked by the referee report on them.

This statement is not in Lean.

**Remark 9.67.13 ($Y \notin \operatorname{cl}(\emptyset)$).** Let $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $\lambda$, with no bound on $\lambda$. Definition 9.37.1, part 1, is the case $\lambda \le 0$, and (S3) allows any $\lambda$. Then $Y \notin \operatorname{cl}(\emptyset)$. In particular $Y_2, Y_3 \notin \operatorname{cl}(\emptyset)$, and the base series of every one-class setting lies outside $\operatorname{cl}(\emptyset)$.

Status: checked by the author of this section, not by a referee. The referee report on the question Q$_C$ lists $Y_p \notin \operatorname{cl}(\emptyset)$ as open. The proof below uses only Theorem 9.37.2, part 3, Lemma 9.6.1, part 1, and Lemma 9.8.2, part 3, so we state it as proved.

This statement is not in Lean.

*Proof.* By Theorem 9.37.2, part 3, $Y$ is transcendental over $K_0$, of transcendental type over $K_0$, and $\operatorname{dist}(Y, K_0) = \lambda < \infty$. Lemma 9.6.1, part 1, with the algebraically closed field $\Omega' = \mathbb{M}_\Gamma$ of rank one and $L = K_0$, gives $\nu(Y - a) < \lambda$ for each $a \in K_0^{ac}$. So $\operatorname{dist}(Y, K_0^{ac}) \le \lambda < \infty$, and Lemma 9.8.2, part 3, gives $Y \notin \operatorname{cl}(\emptyset)$. When $Y$ lies in the completion $\hat F$ of the field of a datum, for example $Y \in F^\sharp$, this is also Proposition 9.8.6. $\square$

A positive instance of Q$_C(p)$ would therefore need no extra hypothesis on $Y_p$ alone: the implication "$Y_p \in \operatorname{cl}(\emptyset)$ gives a negative answer to Q$_C(p)$" has a hypothesis that never holds. The remark also answers the first question of Section 9.53, What stays open, item 3. The second question there, on $\operatorname{cl}(w') \cap \operatorname{cl}(w'')$, stays open.

**Example 9.67.14 (explicit members over $\overline{\mathbb{F}}_p$).** Let $k = \overline{\mathbb{F}}_p$ with $p \in \{2, 3\}$, and use Proposition 9.67.9.

1. The family $\mathcal{C}$ over the base $K_0(\varphi(Y_3))$, with $A = Y_3$, $\mu_1 = u$ and $\mu_2 = u^2$: $z = uA + u^2A^2 + x'$. The family $\mathcal{C}_2$ over the base $K_0(\varphi(Y_2))$, with $A = Y_2$: $z = (u + u^2)A + u^2\varphi(A) + x'$. Here $\nu(\mu_1) = 1 > e_1 = \beta^4$ and $\nu(\mu_2) = 2 > 1 + 2\beta^4$. By Theorem 9.67.2, part 5, the choice of $x'$ is, up to henselization, the choice of a generalized Hahn datum $(Y_p, w)$. Whether one of these members lies in (O2) is the question Q$_C(p)$ below.
2. The data $z_\alpha = u\theta + w'_\alpha$ of Theorem 9.67.10 over the base $K_0(Y_p)$, with $t = u^{-1}$, $\mu = u$, $l_n = 2 - \delta_n$ and $S = \{1, \zeta\}$. Here $\zeta \in \mathbb{F}_4 \setminus \mathbb{F}_2$ for $p = 2$, and $\zeta = -1$ for $p = 3$. The $l_n$ lie in $\Gamma$ and increase strictly to $\Lambda_w = 2$, and $l_1 = 2 - \beta^4 > 1 = \nu(\mu)$. For all $\alpha \in \{1, \zeta\}^{\mathbb{N}}$ outside the countable set $\mathcal{N}$, which contains $(1, 1, \dots)$ by Remark 9.67.11, the pair $(Y_p, z_\alpha)$ is a generalized Hahn datum in regime (A) with a center $u\theta \in F^h$. It is not in (O2), and M holds for it if $\tau = 2$. The proof gives no explicit $\alpha$ outside $\mathcal{N}$.
3. The data $uA + mw_\alpha$ of Theorem 9.67.10, part 5, over the base $K_0(\varphi(Y_p))$, with the same $l_n$ and $S$. They are the flat counterpart of part 2 over the same series.

Status: a result of this project from the research notes on the family $\mathcal{C}$ and on the question Q$_C$, checked by the referee reports on them.

This statement is not in Lean.

*Proof.* Part 1: the inequalities hold since $\beta^4 < 0.03$, and Theorem 9.67.2 applies by Proposition 9.67.9, part 4. Part 2: Proposition 9.67.9 gives (44.2) for $t = u^{-1}$ and $\nu(\mu) > -\omega$. The values of $l_n$ are those of Proposition 9.67.9, part 1. The set $S$ has two elements of $k^\times$, and $k$ is countable. Theorem 9.67.10, parts 1 to 3, gives the claims. Part 3 is Theorem 9.67.10, part 5, with $\nu(\mu) = 1 > e_1$ and $l_1 > 1$. $\square$

### Part D. The question Q$_C$

We now state the question that remains over these bases. For $p \in \{2, 3\}$ and $k = \overline{\mathbb{F}}_p$, the question Q$_C(p)$ asks whether some generalized Hahn datum $(Y_p, z)$ has $\tau = 2$ and fails M. Question 9.67.16 below states it in full. By Lemma 9.37.4 and Theorem 9.37.5, part 4, a generalized Hahn datum with $\tau = 2$ on which M fails is exactly a datum whose sharp field lies in (O2). So Q$_C(p)$ asks whether some datum over the base $K_0(Y_p)$ has its sharp field in (O2).

The next proposition relates Q$_C(p)$ to the statement that (O2) is empty. Let (E-S1) be the statement: no generalized Hahn datum $(Y, z)$ has $F^\sharp$ in (O2) when $Y$ is the series of a one-class setting of type (S1), for any $k$, $p$, $\Gamma$, $\delta_n$ and $c_n$ as in Section 9.44.

**Proposition 9.67.15 (Q$_C$ and the emptiness of (O2)).**

1. A positive answer to Q$_C(2)$ or to Q$_C(3)$ refutes (E-S1), and so it shows that (O2) is not empty (Question 9.11.18).
2. Q$_C(p)$ has a positive answer if and only if one of the following holds, and then all of them hold.
   - (a) For some datum $(Y_p, z)$, the flat field $F^\flat$ lies in (O2).
   - (b) For any fixed monomials $\mu_1$ and $\mu_2$ as in the Setting, some member of $\mathcal{C}$, of $\mathcal{C}_{\ge}$ (for $p = 3$) or of $\mathcal{C}_2$ (for $p = 2$) over the base $K_0(\varphi(Y_p))$, with $A = Y_p$, lies in (O2).
   - (c) There are data of T5-R with $m = 2$ and $x = (u, u^{\sqrt2})$ for a field $G$ with $\tau(G) = 2$ on which M fails, and a valued embedding of $G$ into $\mathbb{M}_\Gamma$ over $K_0$ whose image is $K_0(Y_p, z)$ for some $z$.

Status: a result of this project from the research notes on the question Q$_C$, checked by the referee report on them, with its repair R1 in part 2(c).

This statement is not in Lean.

*Proof.* (1) By Proposition 9.67.9, part 1, $Y_p$ is the series of a one-class setting of type (S1). So a positive instance is a counterexample to (E-S1), and its sharp field lies in (O2).

(2)(a) Theorem 9.37.5, parts 3 and 4: if $\tau(F^\sharp) = 2$, then $F^\sharp$ lies in (O2) if and only if $F^\flat$ does, and $\tau(F^\flat) = \tau(F^\sharp)$.

(2)(b) By Proposition 9.67.9, part 4, $A = Y_p$ is a series of the Setting. Theorem 9.67.2, part 5, says that each of the families meets (O2) if and only if some generalized Hahn datum with the first generator $Y_p$ has its sharp field in (O2). That is Q$_C(p)$.

(2)(c) If $(Y_p, z)$ answers Q$_C(p)$, take $G = F^\sharp$ with the data $(x, Y_p, z)$ and the inclusion. These are data of T5-R by Theorem 9.37.5, part 4. Conversely, let $G$ and the embedding $\iota$ be given, with the image $K_0(Y_p, z)$. If $\nu(z) \le 0$, choose $\gamma \in \Gamma$ with $\gamma > -\nu(z)$, and replace $z$ by $u^\gamma z$. This does not change the field $K_0(Y_p, z)$. The field is immediate over $K_0$, since $G$ is, and it has transcendence degree $2$ over $k(x)$, so $Y_p$ and $z$ are algebraically independent over $K_0$. So $(Y_p, z)$ is a generalized Hahn datum. M is invariant under valued isomorphisms over $k$ (Lemma 9.4.5), and $\tau$ is invariant by Lemma 9.8.2, part 2. So $\tau(F^\sharp) = 2$ and M($F^\sharp$) fails. $\square$

The converse of part 1 is not known. Q$_C(p)$ fixes five things: $k = \overline{\mathbb{F}}_p$, $p \in \{2, 3\}$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ with $m = 2$, the exponents $\delta_n = \beta^{4n}$, and the coefficients $c_n = 1$. The statement (E-S1) lets all five vary, with every rational rank $m \ge 2$. The fields of (O2) have $m \ge 2$, since $\tau = 2$ gives finite distances (Corollary 9.60.6, part 1) and $m = 1$ gives infinite distances (Theorem 9.2.4). No transfer result of the following kinds is known.

- Base change in $k$: a result that compares (O2) over $k$ and over a larger algebraically closed field $k'$.
- Change of the series: a result that moves M between data over two different series of type (S1). Theorem 9.37.7 gives, for an arbitrary field of (O2), the canonical series of a generator of $E$, and nothing makes this series of type (S1), let alone equal to $Y_p$.
- Change of $\Gamma$ and $m$.

Part of (E-S1) is already closed, and this part does not separate Q$_C$ from it. Every datum whose second generator has, along exponents that increase to its distance to $K_0$, coefficients algebraically independent over $k_Y$ is excluded by the coefficient criterion of Section 9.64 (Corollary 9.64.5). Every datum with a center and (W) for its remainder is excluded by Corollary 9.67.5, part 1, and Theorem 9.67.10 gives such data over $\overline{\mathbb{F}}_p$. So the open part of (E-S1) is the part where the coefficients are tied, and Q$_C(p)$ is the case where the tie is total, since every coefficient of every element of $\mathbb{M}_\Gamma$ lies in $\overline{\mathbb{F}}_p$.

**Question 9.67.16 (Q$_C(p)$).** Let $p \in \{2, 3\}$, $k = \overline{\mathbb{F}}_p$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $K_0 = k(u, u^{\sqrt2})$, and let $Y_p$ be the series of Proposition 9.67.9. Is there $z \in \mathbb{M}_\Gamma$ with $\nu(z) > 0$ such that $(Y_p, z)$ is a generalized Hahn datum, $\tau(F^\sharp) = 2$ for $F^\sharp = K_0(Y_p, z)$, and M($F^\sharp$) fails?

Status: open.

This statement is not in Lean.

The last two conditions say that $F^\sharp$ lies in (O2) (Lemma 9.37.4, or Remark 9.19.1, with Theorem 9.37.5, part 4). For $p = 3$, Q$_C(3)$ is Question 9.64.18 for the series $A = Y_3$, and so it is the case of Example 9.64.15. It contains the open part of Corollary 9.44.9 for the literal E8 with coefficients $1$. By Proposition 9.67.15, a positive answer shows that (O2) is not empty. The next corollary collects what such an answer must satisfy.

**Corollary 9.67.17 (necessary conditions for a positive answer to Q$_C(p)$).** Let $(Y_p, z)$ be a generalized Hahn datum with $F^\sharp$ in (O2). Then the following hold.

- (C1) $Y_p \notin \operatorname{cl}(\emptyset)$, $z \notin \operatorname{cl}(Y_p)$ and $Y_p \notin \operatorname{cl}(z)$.
- (C2) $z$ has the algebraic type over $B$, so the datum is in regime (A). Moreover, for every $V \in F^h \cap B^{ac}$ with $Y_p \in h(K_0(V))$, $\operatorname{dist}(z, h(K_0(V))) < \operatorname{dist}(z, B^{ac})$.
- (C3) For every monomial $t$ with (44.2) and every monomial $\mu$ with $\mu\theta^{(t)} \in F^h$, put $w_t = z - \mu\theta^{(t)}$. Then $w_t$ has the algebraic type over $K_0(\theta^{(t)})$ (N1), $\mu\theta^{(t)}$ has the algebraic type over $K_0(w_t)$ (N2), and $\operatorname{dist}(Y_p, K_0(w_t)^{ac}) > 0$.
- (C4) The conditions of Corollary 9.67.8, part 3, hold with $A = Y_p$, for every $w \in F^h$ with $F^h = h(K_0(Y_p, w))$, in particular for $w = z$. Its part 3.4 is empty over $\overline{\mathbb{F}}_p$.
- (C5) $F^\sharp$ has no henselian good pair, and no dense subfield of transcendence degree at most $m + 1 = 3$ over $k$. Every dense subfield $E'$ with $k \subseteq E'$ has $\operatorname{trdeg}_kE' = 4$.
- (C6) The conclusions of Corollary 9.67.6 hold at every center. In particular, relative to Lemma 2.6.11, if some $\mu\theta^{(t)}$ lies in $F^h$, then $L$ has a finite immediate separable extension of degree at least $p^2$, and $L(Z)$ is not separably defectless.
- (C7) $Y_p$ has the algebraic type over $K_0(z)$. There is no decomposition $z = b + x'$ with $x' \in \hat K_0$ and $Y_p$ in the closure of $K_0(b)$. For every decomposition $z = b + w$ with $Y_p = \beta'(Q(b))$, with a Moebius transformation $\beta'$ and an additive polynomial $Q$ as in Theorem 9.61.10, and with $d = \operatorname{dist}(w, K_0) < \infty$: (W) fails, or $\operatorname{dist}(b, \operatorname{cl}(w)) \ge d$. This applies to every $b = \mu\theta^{(t)}$, with $Q(X) = \mu^{-p}X^p - \mu^{-1}X$, also when $\mu\theta^{(t)} \notin F^h$.

Status: a result of this project from the research notes on the question Q$_C$, checked by the referee report on them, with its repairs R5 and R6. Condition (C5) cites Corollary 9.65.7, parts 1 and 4, as the report asks. The first claim of (C1) is Remark 9.67.13.

This statement is not in Lean.

*Proof.* (C1) The first claim is Remark 9.67.13. Since $\tau(F^\sharp) = 2$, Lemma 9.8.5 with $(s_1, s_2) = (Y_p, z)$ gives the other two.

(C2) Theorem 9.37.7, part 3, says that the datum is in regime (A), since $F^\sharp$ lies in cell 4 (Remark 9.19.1). For the second claim, let $V$ be given, and suppose that $\operatorname{dist}(z, h(K_0(V))) = \Lambda^{ac} = \operatorname{dist}(z, B^{ac})$. The field $h(K_0(V))$ lies in $B^{ac}$, so the distance cannot be larger. Since $z \notin \operatorname{cl}(Y_p)$ by (C1), $\Lambda^{ac} < \infty$ (Lemma 9.8.2, part 3). By Lemma 9.24.15, $\operatorname{dist}(z, K_0(V)) = \Lambda^{ac}$. Also $K_0(V)^{ac} = B^{ac}$, because $V \in B^{ac}$ and $Y_p$ is algebraic over $K_0(V)$. By Lemma 9.53.1, $\nu(z - a) < \Lambda^{ac}$ for every $a \in B^{ac} = K_0(V)^{ac}$. Lemma 9.6.1, part 2, gives the transcendental type of $z$ over $K_0(V)$. So $V$ is a center for which $(V, z)$ is a henselian good pair: $z$ is transcendental over $K_0(V)$, and $F^h = h(K_0(V, z))$ since $Y_p \in h(K_0(V))$. This contradicts Corollary 9.60.7, part 3.

(C3) The center $b = \mu\theta^{(t)}$ has $Y_p \in K_0(b)$. Proposition 9.67.4, part 5, gives (N1) and (N2), since $K_0(b) = K_0(\theta^{(t)})$. Corollary 9.67.8, part 1, with $\lambda = 0$, gives the distance.

(C4) Let $\mu_1$ and $\mu_2$ be as in the Setting, and choose $\gamma \in \Gamma$ with $\gamma + \nu(z) > \nu(\mu_1)$. By Theorem 9.67.2, part 5, with $A = Y_p$ and $w = z$, the member $(\varphi(Y_p), \mu_1Y_p + \mu_2Y_p^2 + u^\gamma z)$ of $\mathcal{C}$ or of $\mathcal{C}_2$ has the henselization $F^h$ and lies in (O2). Corollary 9.67.8, part 3, applies to it. Over $\overline{\mathbb{F}}_p$ every coefficient lies in $k_A = \overline{\mathbb{F}}_p$, so part 3.4 says nothing.

(C5) The first claim is Corollary 9.60.7, part 3. The field $F^\sharp$ lies in (O), since (O2) is part of (O). So Corollary 9.65.7, part 1, gives the second claim with $m = 2$, and part 4 gives the third.

(C6) This is Corollary 9.67.6.

(C7) Apply Corollary 9.61.15 to $F = F^\sharp$ with the data $(x, Y_p, z)$. Theorem 9.37.7, part 1, holds for this $F$ with $m_1 = 1$ and the identity map: $Y_p$ is its own canonical series by Theorem 9.37.2, part 2, since all its exponents lie below $\lambda = 0$. So parts 2, 4 and 5 of Corollary 9.61.15 apply to $(Y_p, z)$. For $b = \mu\theta^{(t)}$ we have $Q(b) = \varphi(\theta^{(t)}) = t^p(a_0Y_p + a_1)$, so $Y_p = \beta'(Q(b))$ with $\beta'(X) = (t^{-p}X - a_1)/a_0$. This does not use $b \in F^h$. $\square$

The conditions (C1) to (C7) are all of the kind "no good pair" or "no transcendental type". None of them is known to contradict $\tau = 2$ over $\overline{\mathbb{F}}_p$. The next remark explains why combining (N1) and (N2) gives nothing new by itself.

**Remark 9.67.18 (two-sided algebraic type, the Krasner gap and dense subfields).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$, let $b$ be a center with the remainder $w$, and put $G = K_0(b, w)$.

1. The data $(x, b, w)$ are data of T5-R for $G$, with $\tau(G) = 2$ and $h(G) = F^h$, and $G$ lies in (O2) if and only if $F^\sharp$ does. This is Corollary 9.60.6, parts 1 and 3, with Proposition 9.67.4, part 1. If $G$ lies in (O2), then it lies in cell 4 (Remark 9.19.1). By Proposition 9.20.6, no good pair generates $G$. Both $(b, w)$ and $(w, b)$ generate $G$, and neither second coordinate is dense over the first (Proposition 9.67.4, part 1). So (N1) and (N2) follow from the definition of cell 4 directly. They carry no information beyond "$G$ lies in cell 4 in both orders".
2. To turn (N1) and (N2) into a henselian good pair is (TERM) (Definition 9.24.17, part 2) for the data $(x, b, w)$ of $G$. Indeed (N1) is the hypothesis of (TERM) for these data: $\lambda_1 = \operatorname{dist}(b, K_0) < \infty$, and $w$ has the algebraic type over $K_0(b)$, which is the same as over $N_1 = h(K_0(b))$ by Lemma 9.24.15. And (N2) adds nothing to this hypothesis, since if (N2) fails, then $(w, b)$ is a henselian good pair (Proposition 9.67.4, part 3). By Corollary 9.60.7, part 3, (TERM) on all data of T5-R with $\tau = 2$ gives that (O2) is empty. So a proof that (N1) and (N2) are contradictory is, datum by datum, as hard as (TERM).
3. (The Krasner gap.) The second claim of (C2) holds for every generalized Hahn datum with $F^\sharp$ in (O2), with the same proof. With FIN at $B$, Lemma 9.18.10, part 1, side $E$, gives $A(B) = h(K_0(V))$, and the gap is Lemma 9.18.10, part 2, side $E$, in the form of a distance. For the members of Theorem 9.67.10, $A(B) = L(\theta)$ and $\operatorname{dist}(z_\alpha, L(\theta)) = \operatorname{dist}(z_\alpha, B^{ac})$. This is why they are excluded.
4. If $A(B) = h(B)$, then $V = Y$ in part 3, and the gap $\operatorname{dist}(z, B) < \operatorname{dist}(z, B^{ac})$ is the algebraic type of $z$ over $B$, that is regime (A). It says nothing new.
5. (Dense subfields.) Let $E' \subseteq F^\sharp$ be a dense subfield with $K_0 \subseteq E'$ and $\operatorname{trdeg}_kE' \le m + 1$. Then $\tau(F^\sharp) \le 1$. So for $\tau = 2$ the dense subfields of transcendence degree at most $m + 1$ do not contain $K_0$. Proposition 9.62.4, part 1, gives only $K_0 \not\subseteq E'$, and the definition of (O) does not exclude such subfields (the paragraph after Theorem 9.62.10). Corollary 9.65.7, part 1, excludes all dense subfields of transcendence degree at most $m + 1$ on (O), and its part 4 gives $\operatorname{trdeg}_kE' = m + 2$ for every dense $E' \supseteq k$. This is relative to Theorem 4.1.2, part 1, and Section 9.10. The conditions (N1) and (N2) concern fields that contain $K_0$, so they cannot produce a dense subfield that is not already excluded.

Status: a result of this project from the research notes on the question Q$_C$, checked by the referee report on them. Part 1 uses the definition of cell 4 in place of the swap symmetry of the notes, and part 2 is in the per-datum form of the report. Part 5 cites Corollary 9.65.7, parts 1 and 4, as the report asks.

This statement is not in Lean.

*Proof.* Parts 1 to 4 are proved in the text of each part, with (C2) for part 3. For part 5, the transcendence degree of $E'$ over $K_0$ is at most $1$, since $\operatorname{trdeg}_kK_0 = m$. If it is $0$, then $E' \subseteq K_0^{ac}$, and $F^\sharp$ lies in the closure of $E'$, which lies in $\operatorname{cl}(\emptyset)$. Then $\tau(F^\sharp) = 0$, against Proposition 9.8.6. Otherwise take $v \in E'$ transcendental over $K_0$. Then $E'$ is algebraic over $K_0(v)$, so $E' \subseteq \operatorname{cl}(v)$, which is complete (Lemma 9.8.2, part 1). Since $E'$ is dense in $F^\sharp$, $F^\sharp \subseteq \operatorname{cl}(v)$, and $\tau(F^\sharp) \le 1$. This is the case $K_0 \subseteq E'$ of the proof of Proposition 9.62.4, part 1. $\square$

### What stays open

1. (U1) Data over $Y_p$ with no center of the form $\mu\theta^{(t)}$ in $F^h$. This happens, for example, when $A(B) = L$, or when every center in $F^h$ is separable over $B$ with $[L(b) : L] > p$. Theorem 9.67.10 says nothing about them. They are constrained by (C7), which holds also for the centers $\mu\theta^{(t)}$ outside $F^h$, and by (C1), (C2) and (C5). A separable center $b \in F^h$ with $[L(b) : L] > p$ gives an immediate separable extension $L(b)$ of $L$ of degree at least $p^2$, and such extensions are Section 9.53, What stays open, item 1. This case matches Section 9.61, What stays open, item 1($\alpha$).
2. (U2) $\tau = 2$ for one member of Theorem 9.67.10: the statement $Y \notin \operatorname{cl}(z_\alpha)$ for one $\alpha \notin \mathcal{N}$ in parts 1 to 4, or $A \notin \operatorname{cl}(w_\alpha)$ for one admissible $\alpha$ in part 5. Since $Y \notin \operatorname{cl}(\emptyset)$ (Remark 9.67.13) and $z_\alpha \notin \operatorname{cl}(Y)$, the failure $Y \in \operatorname{cl}(z_\alpha)$ would be a failure of exchange for the closure operator $\operatorname{cl}$ at $(Y, z_\alpha)$. Question 9.8.24 concerns the different relation "algebraic over $L_u$", and a positive answer to it does not decide this. Exchange for $\operatorname{cl}$ can fail in general (the paragraph after Question 9.8.24), and it fails in some data of T5-R with $\tau = 1$ (Theorem 9.71.8). This question does not concern (O2), since these members are not in (O2) whatever $\tau$ is.
3. (U3) Data with a center whose remainder is tied, that is, the data that satisfy (C3). No such datum is known, and none is excluded beyond those where condition (b) holds for some center. By (C6), a datum of this kind with a center $\mu\theta^{(t)}$ would answer Section 9.53, What stays open, item 1, relative to Lemma 2.6.11. This case matches Section 9.61, What stays open, item 1($\beta$).
4. The cell of the members of Theorem 9.67.10 over $\overline{\mathbb{F}}_p$. It needs condition (E) of Theorem 9.61.10, which is not known there. It does not concern (O2).
5. Heuristic, not a result: we expect Q$_C(p)$ to have a negative answer. A positive answer would show that (O2) is not empty (Proposition 9.67.15, part 1). Every datum over $Y_p$ that we can write down either has a center with (W) for its remainder, and then satisfies M, or has an unknown $\tau$. The conditions (C1) to (C7) ask for a tie on both sides at every center, and we know no construction that gives such a tie. The family $\mathcal{C}$ adds no new evidence beyond the base $K_0(Y_p)$, by Proposition 9.67.15, part 2(b).
6. Q$_C(2)$ and Q$_C(3)$ (Question 9.67.16), and Questions 9.64.17 and 9.64.18 in general.

### Exercises

1. Show that $288.49^2 < 83232 < 288.5^2$ and that $(204\sqrt2)^2 = 83232$. Deduce that $\nu(Z) = -288 + 204\sqrt2$ lies in $(0.49, 0.5)$ and that $-\omega = 289 - 204\sqrt2$ lies in $(0.5, 0.51)$ for $p = 2$. *Hint:* $288.5^2 = 83232.25$ and $288.49^2 = 83226.4801$.
2. Let $\beta = 3 - 2\sqrt2$. Show that $\beta^4 - 1 = 24(24 - 17\sqrt2)$, and deduce that $\beta^{4n} \equiv 1$ modulo $24\Gamma$ for every $n \ge 1$. *Hint:* $\Gamma = \mathbb{Z}[\sqrt2]$ is a ring, and $X - 1$ divides $X^n - 1$.
3. Let $p = 3$ in Proposition 9.67.9. Show that $-\omega = 193 - 136\sqrt2$ lies in $(0.66, 0.67)$, and that $\omega \notin 3\Gamma$. *Hint:* $(136\sqrt2)^2 = 36992$, $192.33^2 < 36992 < 192.34^2$, and $193$ is not divisible by $3$.
4. Let $k$ be countable. Show that $B^{ac}$ is countable, and that $\{1, \zeta\}^{\mathbb{N}}$ is uncountable. *Hint:* a countable field has countably many polynomials, each with finitely many roots. For the second claim use the diagonal argument.
5. In Theorem 9.67.10, replace the $l_n$ by elements of $\Gamma$ that increase to $\infty$. Show that $w'_\alpha \in \hat K_0$, and that $\tau(F_\alpha) \le 1$. *Hint:* the partial sums converge to $w'_\alpha$, and $\operatorname{cl}(Y)$ is complete and contains $K_0$ and $\mu\theta$.
6. Let $\Omega \subseteq \mathbb{M}_\Gamma$ be a perfect field with $K_0 \subseteq \Omega$, and let $a_0 \in K_0^\times$ and $a_1 \in K_0$. Show that $a' \mapsto (a'^p - a_1)/a_0$ is a bijection of $\Omega$ onto itself. Where is this used in Lemma 9.67.7? *Hint:* the inverse map is $c \mapsto (a_0c + a_1)^{1/p}$.
7. Let $p = 2$ in the family $\mathcal{C}_2$. Show that $z = (\mu_1 + \mu_2)A + \mu_2Y + x'$ and $z - \mu_1A = \mu_2A^2 + x'$. Show that $\nu(\mu_2A^2) > \nu(\mu_1)$. *Hint:* $A^2 = A + Y$, and $\nu(A) = -e_1$.
8. Let $\mu \in K_0^\times$, and put $Q(X) = \mu^{-p}X^p - \mu^{-1}X$. Show that $Q$ is additive and that $Q(\mu\theta) = \varphi(\theta)$. Deduce the shape $Y = \beta'(Q(b))$ used in (C7). *Hint:* in characteristic $p$, $(X + X')^p = X^p + X'^p$.
9. In Remark 9.67.12, let $\alpha^{(j)} \to \alpha$ in the product topology, with $\alpha^{(j)} \ne \alpha$. Show that $\nu(w'_{\alpha^{(j)}} - w'_\alpha) < \Lambda_w$ for all $j$, so that $w'_{\alpha^{(j)}}$ does not converge to $w'_\alpha$. *Hint:* the first difference of $\alpha^{(j)}$ and $\alpha$ sits at some index $n_j$, and the value of the difference is $l_{n_j}$.

### What this section does not prove

- It does not prove that (O2) is empty, and it does not prove M for any field of (O2).
- It does not answer Q$_C(2)$ or Q$_C(3)$.
- It does not prove $\tau = 2$ for any datum over $\overline{\mathbb{F}}_p$, in particular for no member of Theorem 9.67.10 or of Example 9.67.14.
- It decides no cell for the members over $\overline{\mathbb{F}}_p$.
- It gives no answer to Question 9.8.24.

### The next step

The most concrete open point is (U2): show $Y_p \notin \operatorname{cl}(z_\alpha)$ for one $\alpha \notin \mathcal{N}$ in Example 9.67.14, part 2, or $Y_p \notin \operatorname{cl}(w_\alpha)$ in part 3. Remark 9.67.13 removes the first obstacle, since $Y_p \notin \operatorname{cl}(\emptyset)$. This would give data with $\tau = 2$ and M over $\overline{\mathbb{F}}_p$, but it would not touch (O2). For (O2) itself the next step is (U3): show that a center with a tied remainder over $Y_p$ is impossible, or find one. By (C6), one route is to show that $L$ has no finite immediate separable extension of degree $p^2$ for E2 and E8, which is Section 9.53, What stays open, item 1.

### Status

- Theorem 9.67.1, Theorem 9.67.2, Remark 9.67.3, Corollary 9.67.5, parts 2 and 3, and Corollary 9.67.8, parts 2 and 3, are results of this project from the research notes on the family $\mathcal{C}$. The referee report on those notes checked them and found them correct, and we apply its repairs R0 to R11.
- Proposition 9.67.4, Lemma 9.67.7, Corollary 9.67.8, part 1, Theorem 9.67.10, parts 1 to 4, Remarks 9.67.11, 9.67.12 and 9.67.18, Proposition 9.67.15 and Corollary 9.67.17 are results of this project from the research notes on the question Q$_C$. The referee report on those notes checked them and found them correct, and we apply its repairs R1 to R8.
- Proposition 9.67.9 and Example 9.67.14 come from both sets of notes, checked by both reports.
- Corollary 9.67.5, part 1, Corollary 9.67.6 and Theorem 9.67.10, part 5, are proved in the referee reports, with no second reading.
- Remark 9.67.13 is checked by the author of this section, not by a referee. The referee report on the question Q$_C$ lists $Y_p \notin \operatorname{cl}(\emptyset)$ as open, and its consequence "if $Y_p \in \operatorname{cl}(\emptyset)$, then Q$_C(p)$ has a negative answer". The short proof by Theorem 9.37.2, part 3, Lemma 9.6.1, part 1, and Lemma 9.8.2, part 3, shows that the hypothesis never holds. So we do not list it as open.
- Left out: a specialization heuristic of the notes on Q$_C$ (from generic coefficients to coefficients $1$ by a place of $k$), which is not a result. We use no computer checks: every number is checked by hand in the proofs and in the exercises.
- Reading status. Proposition 9.67.4, parts 2 to 4, Corollary 9.67.5, Corollary 9.67.8, part 2, and Theorem 9.67.10, parts 3 and 5, rest on Corollary 9.60.7, part 1, which goes through Theorem 9.60.4, Proposition 9.24.20 and Proposition 9.46.1, part 3. None of them uses Theorem 4.1.2. Corollary 9.67.6 is relative to Lemma 2.6.11 in its separable form. Condition (C5) of Corollary 9.67.17 and part 5 of Remark 9.67.18 are relative to Theorem 4.1.2, part 1, and Section 9.10, through Corollary 9.65.7, parts 1 and 4.
- Question 9.67.16 is open.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The center reduction is Krasner's lemma in the form of Lemma 9.5.27, used as in Corollary 9.44.9 and Corollary 9.64.14. The pairs at a center use the henselian good pairs of Section 9.24 and the descent of Section 9.60. The counting argument of Theorem 9.67.10 replaces the generic coefficients of Lemma 9.9.1 by the countability of $\overline{\mathbb{F}}_p$. The exponents $\beta^{4n}$ come from the unit $3 - 2\sqrt2$ of $\mathbb{Z}[\sqrt2]$, as in Example 9.33.38.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Krasner's lemma and henselizations inside a henselian field, through Lemma 9.5.27 and Lemma 3.57.1, in Theorem 9.67.1 and Proposition 9.67.4, and Artin-Schreier extensions, in Proposition 9.67.9 and Corollary 9.67.6.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: pseudo Cauchy sequences of transcendental type, through Theorem 9.37.2 and Lemma 9.6.1, in Proposition 9.67.4, Corollaries 9.67.5 and 9.67.8 and Remark 9.67.13, and the algebraic closedness of $\mathbb{M}_\Gamma$.
