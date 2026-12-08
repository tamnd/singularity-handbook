---
title: "The coefficient criterion and the family C"
nodes: []
sources: [Ax70, EP, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The coefficient criterion and the family C

Lemma 9.9.1 is a cheap test for the transcendental type. Embed the field in a Hahn field, and look at the coefficients of a series. If infinitely many coefficients below some bound are algebraically independent over the coefficients of the base, then no element algebraic over the base comes close to the series. Section 9.9 uses this test on worked examples, and Theorem 9.53.18 uses it under the hypothesis (Gen) to build data with $\tau = 2$. This section turns the test into a general criterion for the data of T5-R, and it asks what the criterion says about the class (O2).

The main result is Theorem 9.64.1. Let $(x, t_1, t_2)$ be data of T5-R, embedded in $\mathbb{M}_\Gamma$. If the coefficients of $t_2$ below $\lambda_2$ have infinite transcendence degree over the coefficients of $t_1$, then $t_2$ has the transcendental type over $E$. So $F$ lies in cell 2, M($F$) holds, and $F$ is not in (O2). For generalized Hahn data this gives two necessary conditions on (O2) in Part B. On (O2) the coefficients of $Y$ have finite transcendence degree over those of $z$ (Corollary 9.64.4), and the coefficients of $z$ below $\operatorname{dist}(z, B)$ have finite transcendence degree over those of $Y$ (Corollary 9.64.5). These conditions need no decomposition of $z$ and no answer to (MS1).

The criterion has a clear limit. It says nothing when $k$ has finite transcendence degree over $\mathbb{F}_p$, for example over $k = \overline{\mathbb{F}}_p$, and nothing when the relevant coefficients lie in $\overline{\mathbb{F}}_p$ (Proposition 9.64.9). Part D studies an explicit family $\mathcal{C}$ of this kind. Its first generator is $Y = \varphi(A)$ with $A = \sum_ku^{-e_k}$, and its second generator is $z = \mu_1A + \mu_2A^2 + x'$. We compute the distances and types of the members, and we show that $A$ lies in $F^h$. So $F^h = h(K_0(A, x'))$ (Corollary 9.64.14), and the family $\mathcal{C}$ is, up to the henselization, the set of generalized Hahn data with the first generator $A$. So $\mathcal{C}$ is an example family. It is not a new candidate for (O2). It makes the open case concrete.

This section does not prove M for any field of (O2), and it does not decide whether (O2) is empty. Part E lists the necessary conditions on a field of (O2) that the handbook now proves (Remark 9.64.16). It states the remaining problem in two forms: a question for all generalized Hahn data with the coefficient tie (Question 9.64.17), and the case (S1) over the base $K_0(A)$ with all coefficients $1$ (Question 9.64.18).

### Setting

Let $p$ be a prime, and let $k$ be an algebraically closed field of characteristic $p$. We use the Setting of Section 9.37. So $(F, \nu, x, t_1, t_2)$ are data of Target T5, $x = (x_1, \dots, x_m)$, $K_0 = k(x)$ and $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$. We put $E = K_0(t_1)$, $U = K_0(t_2)$, $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$. The data are data of T5-R if $\lambda_2 < \infty$. The cells 1 to 4 are those of the table of Section 9.1. Cell 2 is the case where $t_2$ has the transcendental type over $E$, and then M($F$) holds (Theorem 9.3.3). The class (O2) is the class of the fields of cell 4 with $\tau(F) = 2$ on which M fails (Remark 9.19.1). Here $\tau$ is the topological transcendence degree of Definition 9.8.1, and $\operatorname{cl}(S)$ is the closure of Section 9.8.

Hahn fields. We put $H = k((u^\Gamma))$ and $\mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$, with the valuation given by the least exponent. The monomial embedding sends $x_i$ to $u^{\nu(x_i)}$. A *monomial* of $K_0$ is an element $u^g$ with $g \in \Gamma$. Its only coefficient is $1$. For a subfield $L$ of $\mathbb{M}_\Gamma$, $h(L)$ is its henselization in $\mathbb{M}_\Gamma$, $L^{ac}$ is its algebraic closure in $\mathbb{M}_\Gamma$, and $\hat L$ is its closure. By Lemma 3.57.1, part 1, $h(L) \subseteq \hat L$. By Theorem 9.23.1, the monomial embedding of $K_0$ extends to a valued embedding $\iota$ of $(F^h)^{ac}$ into $\mathbb{M}_\Gamma$. If $F$ is already a subfield of $\mathbb{M}_\Gamma$, as for the sharp and flat fields below, we take for $\iota$ the inclusion. We write $\varphi(X) = X^p - X$.

Coefficients. Each $\theta \in \mathbb{M}_\Gamma$ is a series $\theta = \sum_e\theta_eu^e$ with $\theta_e \in k$ and a well ordered support in $\mathbb{Q}\Gamma$. We call $\theta_e$ the *coefficient of $\theta$ at $e$*. For a real number $\Lambda$ we put $\operatorname{co}_{<\Lambda}(\theta) = \{\theta_e : e < \Lambda\}$. If $\nu(\theta - a) \ge \Lambda$, then $\theta_e = a_e$ for each $e < \Lambda$ (Exercise 1). For a set $S \subseteq \mathbb{M}_\Gamma$, $k_S$ is the algebraic closure in $k$ of the field generated over $\mathbb{F}_p$ by the coefficients of the elements of $S$. We write $k_{a, b}$ for $k_{\{a, b\}}$. The algebraic closure $\overline{\mathbb{F}}_p$ of $\mathbb{F}_p$ in $k$ lies in each $k_S$. For an algebraically closed subfield $k' \subseteq k$ we put $\mathbb{M}_{k'} = k'((u^{\mathbb{Q}\Gamma}))$. We use Lemma 9.9.1 in the form of Remark 9.53.17. It holds for every $p$ and every $\Gamma$ of the Setting, with $G = \mathbb{Q}\Gamma$, and its part 3 may be applied to a subsequence of exponents with the same limit.

Generalized Hahn data. A generalized Hahn datum $(Y, z)$ is as in Definition 9.37.1: $Y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to $\lambda \le 0$, $\nu(z) > 0$, $Y$ and $z$ are algebraically independent over $K_0$, and $K_0(Y, z)$ is immediate over $K_0$. We put $B = K_0(Y)$, $F^\sharp = K_0(Y, z)$ with the data $(x, Y, z)$, and $F^\flat = K_0(\varphi(Y), Y + z)$ with the data $(x, \varphi(Y), Y + z)$. The datum is in regime (A) if $z$ has the algebraic type over $B$ and is not dense over $B$. The fields $A(B) = B^{ac} \cap F^h$ and the properties (G1) to (G3) are those of Section 9.19 and of Proposition 9.37.10.

Pseudo Cauchy sequences. We use the facts (K3) and (H) of the Setting of Section 9.37, and Lemmas 3.58.3 and 3.58.4. By Theorem 9.37.2, part 3, a series $y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $\lambda$ is transcendental over $K_0$, it has the transcendental type over $K_0$, and $\operatorname{dist}(y, K_0) = \lambda$ is not attained. Its partial sums form a pseudo Cauchy sequence in $K_0$ with the limit $y$ and with values cofinal in $\nu(y - K_0)$. By Lemma 3.58.4, part 2, this sequence is of transcendental type.

One-class bases. A series $Y = \sum_nc_nu^{-\delta_n}$ with $\delta_n \in \Gamma$ decreasing strictly to $0$ is a series of the Setting of Section 9.33. Section 9.33 writes $\Gamma_0$ for $\Gamma$. A class of $\Gamma/p\Gamma$ is recurring if it contains $\delta_n$ for infinitely many $n$, and $R$ is the set of recurring classes. The setting (S1) of Section 9.44 is the case $R = \{\rho_0\}$ with $\rho_0 \ne 0$.

### Part A. The coefficient criterion

Lemma 9.9.1, part 3, asks for a sequence of algebraically independent coefficients whose exponents tend to a given bound. The next theorem asks only for an infinite transcendence degree below $\lambda_2$, and it measures the distance over $E$ and not over $K_0$.

**Theorem 9.64.1 (the coefficient criterion).** Let $(x, t_1, t_2)$ be data of T5-R, let $\iota$ be a valued embedding of $(F^h)^{ac}$ into $\mathbb{M}_\Gamma$ over $K_0$, and put $T_i = \iota(t_i)$. Assume that
$$\operatorname{trdeg}\big(k_{T_1}(\operatorname{co}_{<\lambda_2}(T_2))/k_{T_1}\big) = \infty.$$

1. $\nu(T_2 - a) < \lambda_2$ for every $a \in K_0(T_1)^{ac}$.
2. $t_2$ has the transcendental type over $E$. The distance $\operatorname{dist}(T_2, K_0(T_1)^{ac})$ is equal to $\lambda_2$, and it is not attained.
3. $F$ lies in cell 2, M($F$) holds, and $F$ does not lie in (O2).

Status: a result of this project from the o2 research notes, checked by the referee report on them, with its repair R1: part 3 cites the cell table of Section 9.1 for cell 2.

This statement is not in Lean.

*Proof.* (1) Let $a \in K_0(T_1)^{ac}$. By Lemma 9.9.1, part 2, with $S = \{T_1\}$, there is a finite set $A_0 \subseteq k$ such that $a \in \mathbb{M}_{k'}$, where $k'$ is the algebraic closure of $k_{T_1}(A_0)$ in $k$. So $\operatorname{trdeg}(k'/k_{T_1}) \le |A_0|$. Assume that $\nu(T_2 - a) \ge \lambda_2$. Then $T_2$ and $a$ have the same coefficient at each $e < \lambda_2$ (Exercise 1). So $\operatorname{co}_{<\lambda_2}(T_2) \subseteq k'$, and
$$\operatorname{trdeg}\big(k_{T_1}(\operatorname{co}_{<\lambda_2}(T_2))/k_{T_1}\big) \le \operatorname{trdeg}(k'/k_{T_1}) \le |A_0| < \infty.$$
This contradicts the hypothesis. So $\nu(T_2 - a) < \lambda_2$.

(2) The map $\iota$ is a valued isomorphism from $E(t_2)$ onto $K_0(T_1, T_2)$ over $K_0$. So $\operatorname{dist}(T_2, K_0(T_1)) = \lambda_2$, and the type of $T_2$ over $K_0(T_1)$ is the image of the type of $t_2$ over $E$. The field $\mathbb{M}_\Gamma$ is algebraically closed, and its valuation has rank one. By part 1, $\nu(T_2 - a) < \lambda_2$ for each $a \in \mathbb{M}_\Gamma$ algebraic over $K_0(T_1)$. Lemma 9.6.1, part 2, with $\Omega' = \mathbb{M}_\Gamma$ and $L = K_0(T_1)$, shows that the type of $T_2$ over $K_0(T_1)$ is transcendental. So the type of $t_2$ over $E$ is transcendental. Part 1 gives $\operatorname{dist}(T_2, K_0(T_1)^{ac}) \le \lambda_2$, and $K_0(T_1) \subseteq K_0(T_1)^{ac}$ gives the converse inequality. The supremum is not attained by part 1.

(3) By the table of Section 9.1, cell 2 is the case of the transcendental type of $t_2$ over $E$. So $F$ lies in cell 2 by part 2, and Theorem 9.3.3 gives M($F$). The fields of (O2) lie in cell 4, and M fails on them (Remark 9.19.1). So $F$ does not lie in (O2). $\square$

The coefficients of $T_2$ depend on the embedding $\iota$, and different embeddings can give different sets $\operatorname{co}_{<\lambda_2}(T_2)$. The theorem needs one embedding with the hypothesis. The conclusion does not depend on $\iota$.

**Remark 9.64.2 (the exponents tend to $\lambda_2$).** In Theorem 9.64.1 the hypothesis holds if and only if there are exponents $e'_1 < e'_2 < \cdots$ with the limit $\lambda_2$ such that the coefficients of $T_2$ at the $e'_j$ are algebraically independent over $k_{T_1}$. So Theorem 9.64.1, part 1, is also Lemma 9.9.1, part 3, with $S = \{T_1\}$ and $\Lambda = \lambda_2$, applied to such a sequence.

Status: new in this section; it is elementary. It is checked by the author of this section, not by a referee. It sharpens a remark of the o2 research notes, which says that such exponents need not tend to $\lambda_2$. That is true for a general series, but not for the coefficients below a distance to a field.

This statement is not in Lean.

*Proof.* The condition is sufficient, since the coefficients at the $e'_j$ form an infinite algebraically independent subset of $\operatorname{co}_{<\lambda_2}(T_2)$. Conversely, assume the hypothesis of Theorem 9.64.1. First let $\lambda' < \lambda_2$. Since $\lambda' < \operatorname{dist}(T_2, K_0(T_1))$, there is $c \in K_0(T_1)$ with $\nu(T_2 - c) > \lambda'$. So the coefficients of $T_2$ at the exponents $e < \lambda'$ are coefficients of $c$. By Lemma 9.9.1, part 2, $c \in \mathbb{M}_{k'}$ for a field $k'$ of finite transcendence degree over $k_{T_1}$. So the set $C_{\lambda'}$ of the coefficients of $T_2$ at the exponents $e < \lambda'$ has finite transcendence degree over $k_{T_1}$.

Now choose real numbers $\lambda'_1 < \lambda'_2 < \cdots$ with the limit $\lambda_2$, and put $\lambda'_0 = -\infty$ and $C_{\lambda'_0} = \emptyset$. The sets $C_{\lambda'_j}$ increase, and their union is $\operatorname{co}_{<\lambda_2}(T_2)$. Choose finite sets $T_0 = \emptyset \subseteq T_1' \subseteq T_2' \subseteq \cdots$ such that $T_j' \subseteq C_{\lambda'_j}$ is a transcendence basis of $k_{T_1}(C_{\lambda'_j})$ over $k_{T_1}$. This is possible, since an algebraically independent subset of a generating set extends to a transcendence basis inside the generating set. The union $T'$ of the $T_j'$ is algebraically independent over $k_{T_1}$, and each element of $\operatorname{co}_{<\lambda_2}(T_2)$ is algebraic over $k_{T_1}(T')$. So $T'$ is infinite, and $T_j' \ne T_{j-1}'$ for infinitely many $j$. An element $\gamma \in T_j' \setminus T_{j-1}'$ is not algebraic over $k_{T_1}(T_{j-1}')$, so it does not lie in $C_{\lambda'_{j-1}}$. So each exponent $e < \lambda'_j$ with $(T_2)_e = \gamma$ lies in $[\lambda'_{j-1}, \lambda'_j)$. For each element of $T'$ choose one such exponent. Distinct elements get distinct exponents, and each interval $[\lambda'_{j-1}, \lambda'_j)$ contains only finitely many of them. Order these exponents increasingly as $e'_1 < e'_2 < \cdots$. Infinitely many intervals contain one of them, so their limit is $\lambda_2$. $\square$

**Example 9.64.3 (a generic second generator).** Let $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Let $k$ be the algebraic closure of $\mathbb{F}_p(\alpha_n : n \ge 1)$ with independent indeterminates $\alpha_n$. Put
$$Y = \sum_{n \ge 1}u^{-(\sqrt2 - 1)^n}, \qquad z = \sum_{n \ge 1}\alpha_nu^{1 - (\sqrt2 - 1)^n}.$$
Then $(Y, z)$ is a generalized Hahn datum, $\operatorname{dist}(z, B) = 1$, and $z$ has the transcendental type over $B$. So the datum is not in regime (A), $F^\sharp$ lies in cell 2, and M($F^\sharp$) holds.

Status: an example of this section; it is elementary. It is checked by the author of this section, not by a referee.

This statement is not in Lean.

*Proof.* The numbers $(\sqrt2 - 1)^n$ lie in $\mathbb{Z}[\sqrt2] = \Gamma$, and they decrease strictly to $0$. So the exponents of $Y$ increase strictly to $\lambda = 0$, and the exponents $1 - (\sqrt2 - 1)^n$ of $z$ increase strictly to $1$. So $\nu(z) = 2 - \sqrt2 > 0$. The coefficients of $Y$ are $1$, so $k_Y = \overline{\mathbb{F}}_p$, and the $\alpha_n$ are algebraically independent over $k_Y$. Lemma 9.9.1, part 3, with $S = \{Y\}$ and $\Lambda = 1$, gives $\nu(z - a) < 1$ for every $a \in B^{ac}$, and $z$ is transcendental over $B$. By Theorem 9.37.2, part 3, $Y$ is transcendental over $K_0$. Both series lie in $H$, so $K_0(Y, z) \subseteq H$ has the value group $\Gamma$ and the residue field $k$, and it is immediate over $K_0$. So $(Y, z)$ is a generalized Hahn datum.

The coefficients $\alpha_n$ lie in $k$, so the partial sums $\sum_{n \le N}\alpha_nu^{1 - (\sqrt2 - 1)^n}$ lie in $K_0$. Their distances to $z$ increase to $1$. So $\operatorname{dist}(z, B) \ge \operatorname{dist}(z, K_0) \ge 1$, and the bound $\nu(z - a) < 1$ on $B^{ac}$ gives $\operatorname{dist}(z, B) = 1$. Lemma 9.6.1, part 2, gives the transcendental type of $z$ over $B$. So the datum is not in regime (A). By Theorem 9.37.5, part 4, $(x, Y, z)$ are data of Target T5, and $\lambda_2 = \operatorname{dist}(z, B) = 1 < \infty$. So they are data of T5-R in cell 2, and Theorem 9.3.3 gives M($F^\sharp$). The same follows from Theorem 9.64.1 with $\iota$ the inclusion, since $\operatorname{co}_{<1}(z)$ contains all the $\alpha_n$. $\square$

In this example we do not know $\tau(F^\sharp)$. The example only shows how the criterion detects the transcendental type from the coefficients alone.

### Part B. Generalized Hahn data

For a generalized Hahn datum with $\tau(F^\sharp) = 2$ both orders of the generators give data of T5-R (Lemma 9.39.11, part 2). So Theorem 9.64.1 applies twice. In the order $(x, z, Y)$ the coefficients below the distance are the coefficients $c_n$ of $Y$. In the order $(x, Y, z)$ they are the coefficients of $z$ below $\operatorname{dist}(z, B)$.

**Corollary 9.64.4 (the coefficients of $Y$).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$, and assume that $\operatorname{trdeg}(k_z(c_n : n \ge 1)/k_z) = \infty$.

1. $\nu(Y - a) < \lambda$ for every $a \in K_0(z)^{ac}$, and $\operatorname{dist}(Y, K_0(z)) = \lambda$.
2. $Y$ has the transcendental type over $K_0(z)$. The data $(x, z, Y)$ lie in cell 2, and M($F^\sharp$) and M($F^\flat$) hold.
3. Neither $F^\sharp$ nor $F^\flat$ lies in (O2).

So every generalized Hahn datum with $F^\sharp$ in (O2) has $\operatorname{trdeg}(k_{Y, z}/k_z) < \infty$.

Status: a result of this project from the o2 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 9.39.11, part 2, $(x, z, Y)$ are data of T5-R with the field $F^\sharp$. Here $E' = K_0(z)$ plays the role of $E$. The partial sums $Y_N = \sum_{n \le N}c_nu^{e_n}$ lie in $K_0 \subseteq E'$, and $\nu(Y - Y_N) = e_{N + 1}$ tends to $\lambda$. So $\operatorname{dist}(Y, E') \ge \lambda$.

(1) Let $a \in K_0(z)^{ac}$. By Lemma 9.9.1, part 2, with $S = \{z\}$, $a \in \mathbb{M}_{k'}$ for a field $k'$ with $\operatorname{trdeg}(k'/k_z) < \infty$. If $\nu(Y - a) \ge \lambda$, then each $c_n$ is the coefficient of $a$ at $e_n < \lambda$, so $c_n \in k'$ for all $n$, against the hypothesis. So $\nu(Y - a) < \lambda$. With the partial sums, $\operatorname{dist}(Y, K_0(z)) = \lambda$.

(2) By part 1, $\lambda$ is the number $\lambda_2$ of the data $(x, z, Y)$, and $\operatorname{co}_{<\lambda}(Y)$ consists of the $c_n$, and of $0$ if the support of $Y$ is not all of the $e_n$. So the hypothesis of Theorem 9.64.1 holds for these data, with $\iota$ the inclusion. Theorem 9.64.1 gives the transcendental type, cell 2 and M($F^\sharp$). Since $\tau(F^\sharp) = 2$, Theorem 9.37.5, part 4, gives M($F^\flat$).

(3) Theorem 9.64.1, part 3, shows that $F^\sharp$ does not lie in (O2). By Theorem 9.37.7, part 2, $F^\flat$ lies in (O2) if and only if $F^\sharp$ does.

Finally, $k_{Y, z}$ is the algebraic closure of $k_z(c_n : n \ge 1)$ in $k$. So on (O2) its transcendence degree over $k_z$ is finite. $\square$

**Corollary 9.64.5 (the coefficients of $z$).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$, and put $d = \operatorname{dist}(z, B)$. Then $d < \infty$. Assume that $\operatorname{trdeg}(k_Y(\operatorname{co}_{<d}(z))/k_Y) = \infty$. Then $z$ has the transcendental type over $B$, the datum is not in regime (A), $F^\sharp$ lies in cell 2, and M($F^\sharp$) and M($F^\flat$) hold. Neither $F^\sharp$ nor $F^\flat$ lies in (O2). So every generalized Hahn datum with $F^\sharp$ in (O2) has $\operatorname{trdeg}(k_Y(\operatorname{co}_{<d}(z))/k_Y) < \infty$.

Status: a result of this project from the o2 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 9.39.11, part 1, $\operatorname{dist}(z, B^{ac}) < \infty$, so $d \le \operatorname{dist}(z, B^{ac}) < \infty$. By Lemma 9.39.11, part 2, $(x, Y, z)$ are data of T5-R with $E = B$ and $\lambda_2 = d$. Theorem 9.64.1, with $\iota$ the inclusion, gives the transcendental type of $z$ over $B$, cell 2 and M($F^\sharp$). Regime (A) asks for the algebraic type, so the datum is not in regime (A). Theorem 9.37.5, part 4, gives M($F^\flat$), and Theorem 9.37.7, part 2, gives the claim on (O2). $\square$

Proposition 9.39.18, part 3, also uses generic coefficients. It treats the remainder $w$ of a decomposition $z = b + w$ with $b^q = \beta(Y)$, and it excludes (O2) only through (MS1) at the level $p$. The sharpening of Proposition 9.53.20, part 4, treats the centers $b = \mu\theta$. Corollaries 9.64.4 and 9.64.5 need no decomposition and no answer to (MS1).

**Corollary 9.64.6 (the generic subclasses).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$, and put $d = \operatorname{dist}(z, B)$. Assume one of the following.

1. Some infinite subfamily of $(c_n)$ is algebraically independent over $k_z$.
2. There are exponents $e'_1 < e'_2 < \cdots$ below $d$ such that the coefficients of $z$ at the $e'_j$ are algebraically independent over $k_Y$.

Then M($F^\sharp$) and M($F^\flat$) hold, and neither field lies in (O2).

Status: a result of this project from the o2 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Each hypothesis gives an infinite transcendence degree: in case 1 of $k_z(c_n : n \ge 1)$ over $k_z$, and in case 2 of $k_Y(\operatorname{co}_{<d}(z))$ over $k_Y$. Apply Corollary 9.64.4 or Corollary 9.64.5. $\square$

In case 2 the exponents $e'_j$ need not tend to $d$. By Remark 9.64.2, read for the data $(x, Y, z)$, some other sequence of exponents with independent coefficients does tend to $d$.

**Corollary 9.64.7 (both orders).** Let $F$ lie in (O2), and let $\iota$ and $T_i = \iota(t_i)$ be as in Theorem 9.64.1. Then $(x, t_2, t_1)$ are data of T5-R, with $\lambda'_2 = \operatorname{dist}(t_1, K_0(t_2)) < \infty$, and
$$\operatorname{trdeg}\big(k_{T_1}(\operatorname{co}_{<\lambda_2}(T_2))/k_{T_1}\big) < \infty, \qquad \operatorname{trdeg}\big(k_{T_2}(\operatorname{co}_{<\lambda'_2}(T_1))/k_{T_2}\big) < \infty.$$
This holds for every embedding $\iota$.

Status: a result of this project from the o2 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The field $F$ lies in cell 4. By Theorem 9.11.10, parts 1 and 3, the swapped data $(x, t_2, t_1)$ are data of T5-R for the same field, they lie in cell 4, and the class (O2) does not depend on the order. So $F$ lies in (O2) for both orders. If one of the two transcendence degrees were infinite, Theorem 9.64.1 for the data $(x, t_1, t_2)$ or for the data $(x, t_2, t_1)$ would show that $F$ is not in (O2). $\square$

**Remark 9.64.8 (the number of recurring classes for generic coefficients).** Let $Y = \sum_nc_nu^{-\delta_n}$ be a series of the Setting of Section 9.33, and assume that the $c_n$ are algebraically independent over $\mathbb{F}_p$. This needs $\operatorname{trdeg}(k/\mathbb{F}_p) = \infty$. Let $(Y, z)$ be a generalized Hahn datum with $F^\sharp$ in (O2). Then $|R| = 1$, and $\operatorname{trdeg}(k_z(c_n : n \ge 1)/k_z) < \infty$.

Status: a remark of this project from the o2 research notes, checked by the referee report on them. Its first claim rests on Corollary 9.57.5.

This statement is not in Lean.

*Proof.* The group $\Gamma/p\Gamma$ is finite, and there are infinitely many $\delta_n$, so $R$ is not empty. Assume that $|R| \ge 2$. The coefficients satisfy (GEN) of Definition 9.57.1. By Corollary 9.57.5, part 1, $h(B)$ is algebraically maximal. Proposition 9.39.7, or Corollary 9.57.5, part 2, then shows that no generalized Hahn datum with this $Y$ is in regime (A). But $F^\sharp$ lies in (O2), so $\tau(F^\sharp) = 2$ and $F^\sharp$ lies in cell 4, and Theorem 9.37.7, part 3, puts the datum in regime (A). This is a contradiction. So $|R| = 1$. The second claim is Corollary 9.64.4. $\square$

Compare Corollary 9.41.5, part 3. There $h(B)$ is algebraically maximal under the conditions (H1'), (H2) and (SEP) on the exponents, for all $c_n \in k^\times$.

### Part C. Where the coefficient method stops

The criterion needs transcendental coefficients. The next proposition shows that it says nothing in three natural situations.

**Proposition 9.64.9 (where the coefficient method stops).**

1. If $\operatorname{trdeg}(k/\mathbb{F}_p) < \infty$, then the hypotheses of Theorem 9.64.1 and of Corollaries 9.64.4, 9.64.5 and 9.64.6 never hold. In particular they never hold over $k = \overline{\mathbb{F}}_p$.
2. Let $(Y, z)$ be a generalized Hahn datum. If all $c_n$ lie in $\overline{\mathbb{F}}_p$, the hypotheses of Corollary 9.64.4 and of Corollary 9.64.6, part 1, fail. If the coefficients of $z$ below $\operatorname{dist}(z, B)$ lie in $\overline{\mathbb{F}}_p$, the hypotheses of Corollary 9.64.5 and of Corollary 9.64.6, part 2, fail. This holds for every $k$. The members of the family $\mathcal{C}$ of Part D satisfy both conditions. The literal series E2 and E8 of Example 9.44.4, with all $c_n = 1$, satisfy the first one.
3. The flat field gives nothing new. Let $(Y, z)$ be a generalized Hahn datum, and let $\iota$ be the inclusion.
   - (a) $k_{\varphi(Y)} = k_Y$.
   - (b) For the data $(x, \varphi(Y), Y + z)$ of $F^\flat$, the hypothesis of Theorem 9.64.1 never holds.
   - (c) If $(x, Y + z, \varphi(Y))$ are data of T5-R, the hypothesis of Theorem 9.64.1 never holds for them.

Status: a result of this project from the o2 research notes, checked by the referee report on them, with its repair R2: part 3 treats both orders, and part 3(a) has the proof of the report. Part 3(b) has a shorter proof than the report, which reduces it to Corollary 9.64.5.

This statement is not in Lean.

*Proof.* (1) Every subfield of $k$ has transcendence degree at most $\operatorname{trdeg}(k/\mathbb{F}_p)$ over each of its subfields. So no transcendence degree in these hypotheses is infinite.

(2) We have $\overline{\mathbb{F}}_p \subseteq k_z$. So if all $c_n$ lie in $\overline{\mathbb{F}}_p$, then $k_z(c_n : n \ge 1) = k_z$, and no $c_n$ is transcendental over $k_z$. In the same way $\overline{\mathbb{F}}_p \subseteq k_Y$ gives the second claim. For the family $\mathcal{C}$, the coefficients of $Y$ are $\pm1$, and the coefficients of $z$ below $\operatorname{dist}(z, B)$ are $1$ (Proposition 9.64.11, part 3).

(3)(a) The coefficients of $\varphi(Y) = Y^p - Y$ lie in $k_Y$, since $\mathbb{M}_{k_Y}$ is a ring that contains $Y$. So $k_{\varphi(Y)} \subseteq k_Y$. Conversely, put $k' = k_{\varphi(Y)}$. The polynomial $X^p - X - \varphi(Y)$ has its coefficients in $\mathbb{M}_{k'}$, which is algebraically closed by Lemma 9.9.1, part 1. So it has $p$ roots in $\mathbb{M}_{k'}$. Its $p$ roots in $\mathbb{M}_\Gamma$ are $Y + i$ with $i \in \mathbb{F}_p$, so $Y \in \mathbb{M}_{k'}$, and $k_Y \subseteq k'$.

(b) By Theorem 9.37.5, part 1, $\lambda_2(F^\flat) = \operatorname{dist}(Y + z, K_0(\varphi(Y)))$ is at most $0$. The support of $z$ lies in $[\nu(z), \infty)$ with $\nu(z) > 0$. So the coefficients of $Y + z$ at the exponents $e < \lambda_2(F^\flat)$ are coefficients of $Y$, and they lie in $k_Y = k_{\varphi(Y)}$ by part (a). So the transcendence degree in the hypothesis is $0$.

(c) The support of $Y$ lies below $\lambda \le 0$, and the support of $z$ lies above $0$. So the coefficients of $Y + z$ are those of $Y$ together with those of $z$, and $k_{Y + z} = k_{Y, z} \supseteq k_Y = k_{\varphi(Y)}$. All coefficients of $\varphi(Y)$ lie in $k_{\varphi(Y)} \subseteq k_{Y + z}$. So the transcendence degree in the hypothesis is $0$. $\square$

Part 3 is about the inclusion. Another embedding of $(F^\flat)^h$ gives other coefficients, and the proposition says nothing about it. Over $k = \overline{\mathbb{F}}_p$ all embeddings are covered by part 1.

### Part D. The family C

The family below has all its coefficients in $\mathbb{F}_p$ up to the part $x'$. So the coefficient method says nothing about it (Proposition 9.64.9, part 2). It is built over the base $B = K_0(\varphi(A))$ of an Artin-Schreier root $A$, so $h(B)$ is not algebraically maximal, and regime (A) is not empty (Theorem 9.57.7, parts 3 and 4, and Theorem 9.61.13, part 1). Section 9.61 studies the members $\mu A + mw$ over the same bases (Theorem 9.61.13). The family $\mathcal{C}$ has the extra term $\mu_2A^2$, which puts $A$ into the henselization (Proposition 9.64.13).

**Definition 9.64.10 (the family $\mathcal{C}$).** Let $p \ge 3$ and $m \ge 2$. Let $e_1 > e_2 > \cdots$ be positive elements of $\Gamma$ with $e_k > pe_{k + 1}$ for all $k$. Put
$$A = \sum_{k \ge 1}u^{-e_k} \in H, \qquad Y = \varphi(A) = A^p - A, \qquad B = K_0(Y).$$
Let $\mu_1$ and $\mu_2$ be monomials of $K_0$ with $\nu(\mu_1) > e_1$ and $\nu(\mu_2) > \nu(\mu_1) + 2e_1$, and put $b = \mu_1A + \mu_2A^2$. A *member* of the family $\mathcal{C}$ is a pair $(Y, z)$ with
$$z = b + x', \qquad x' \in \mathbb{M}_\Gamma, \qquad \nu(x') > \nu(\mu_1),$$
such that $x'$ is transcendental over $B$ and $K_0(Y, z)$ is immediate over $K_0$. The last condition holds if $x' \in H$, since then $K_0(Y, z) \subseteq H$.

Status: a definition of this project from the o2 research notes, checked by the referee report on them.

This statement is not in Lean.

The exponents of $Y$ are
$$-pe_1 < -e_1 < -pe_2 < -e_2 < -pe_3 < \cdots,$$
with the coefficients $1$ at $-pe_k$ and $-1$ at $-e_k$ (Exercise 3). The condition $e_k > pe_{k + 1}$ says exactly that $-e_k < -pe_{k + 1}$. So $Y$ is a series as in Definition 9.37.1 with $\lambda = 0$. The cross terms of $A^p$ vanish because the characteristic is $p$, so $A^p = \sum_ku^{-pe_k}$.

**Proposition 9.64.11 (distances and types).** Let $(Y, z)$ be a member of $\mathcal{C}$. Write $A_M = \sum_{k \le M}u^{-e_k} \in K_0$.

1. $\nu(A - c) < 0$ for every $c \in B$. So $\operatorname{dist}(A, B) = \operatorname{dist}(A, K_0) = 0$, and it is not attained. The polynomial $X^p - X - Y$ is irreducible over $B$, and $[K_0(A) : B] = p$.
2. $\operatorname{dist}(b, B) = \operatorname{dist}(b, K_0) = \nu(\mu_1)$, it is not attained on $B$, and $\nu(b) = \nu(\mu_1) - e_1$.
3. $\operatorname{dist}(z, B) = \operatorname{dist}(z, K_0) = \nu(\mu_1)$, it is not attained, and $\nu(z) = \nu(\mu_1) - e_1 > 0$. The coefficients of $z$ below $\nu(\mu_1)$ are those of $\mu_1A$, and they are all $1$. The pair $(Y, z)$ is a generalized Hahn datum in regime (A).
4. No nonzero additive polynomial $Q = \sum_{i = 0}^na_iX^{p^i}$ over $K_0$ has $Q(b) \in B$. In particular $b^q \notin B$ for every $q = p^e$, so $b$ is not the element $b$ of Theorem 9.37.12 or of Proposition 9.39.18.
5. $A \notin h(B)$, and $h(B)(A)$ is an immediate extension of $h(B)$ of degree $p$. So $h(B)$ is not algebraically maximal.

Status: a result of this project from the o2 research notes, checked by the referee report on them. Part 4 uses only part 1 for the degree $[K_0(A) : B] = p$, as the report asks. Parts 1 and 5 are already in the handbook. Theorem 9.57.7, part 2, gives $\nu(A - c) < 0$ for each $c$ in $h(B)$ and in the fields $L_\Delta$, so the distance claims of part 1, and Theorem 9.57.7, part 3, gives the immediate Artin-Schreier extension of degree $p$ and the failure of algebraic maximality, which is part 5. Theorem 9.61.13, part 1, gives the same for all coefficients $c_k \in k^\times$. We keep the short proofs below so that Part D can be read alone.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.37.2, part 3, the partial sums $(A_M)$ form a pseudo Cauchy sequence in $K_0$ of transcendental type with the limit $A$, and $\nu(A - A_M) = -e_{M + 1}$. It has no limit in $K_0$ (Lemma 3.58.4, part 1). The element $A + 1$ is also a limit, since $\nu(A + 1 - A_M) = \min(0, -e_{M + 1}) = -e_{M + 1}$. By (K3), $A \mapsto A + 1$ gives a valued isomorphism $s : K_0(A) \to K_0(A + 1) = K_0(A)$ over $K_0$. It fixes $\varphi(A + 1) = \varphi(A) = Y$, so it fixes $B$.

Let $c \in B$, and assume that $\nu(A - c) > 0$. Then $\nu(A + 1 - c) = \nu(s(A - c)) = \nu(A - c) > 0$, and so $\nu(1) = \nu((A + 1 - c) - (A - c)) > 0$. This is false. Next assume that $\nu(A - c) = 0$, and let $r \in k^\times$ be the coefficient of $A - c$ at $0$. Then $c + r \in B$ and $\nu(A - (c + r)) > 0$, which the first case excludes. So $\nu(A - c) < 0$ for every $c \in B$. The partial sums give $\operatorname{dist}(A, K_0) \ge 0$, so $\operatorname{dist}(A, B) = \operatorname{dist}(A, K_0) = 0$, and it is not attained.

The roots of $X^p - X - Y$ in $\mathbb{M}_\Gamma$ are $A + i$ with $i \in \mathbb{F}_p$. Assume that it has a monic factor over $B$ of degree $d$ with $0 < d < p$. Its roots are $A + i$ for $i$ in a set $I$ with $|I| = d$, and their sum $dA + \sum_{i \in I}i$ lies in $B$. Since $d$ is invertible in $\mathbb{F}_p$, $A \in B$, against $\nu(A - A) = \infty$. So the polynomial is irreducible, and $[K_0(A) : B] = [B(A) : B] = p$.

(2) Let $c \in B$. Then $c/\mu_1 \in B$, so $\nu(\mu_1A - c) = \nu(\mu_1) + \nu(A - c/\mu_1) < \nu(\mu_1)$ by part 1. Also $\nu(\mu_2A^2) = \nu(\mu_2) - 2e_1 > \nu(\mu_1)$. So $\nu(b - c) = \nu(\mu_1A - c) < \nu(\mu_1)$. On the other side, put $b_M = \mu_1A_M + \mu_2A_M^2 \in K_0$. Then
$$b - b_M = (A - A_M)\big(\mu_1 + \mu_2(A + A_M)\big).$$
For $M \ge 1$ the leading term of $A + A_M$ is $2u^{-e_1}$, and $2 \ne 0$ since $p \ne 2$. So $\nu(\mu_2(A + A_M)) = \nu(\mu_2) - e_1 > \nu(\mu_1)$, and $\nu(b - b_M) = \nu(\mu_1) - e_{M + 1}$. This tends to $\nu(\mu_1)$. So $\operatorname{dist}(b, K_0) \ge \nu(\mu_1) \ge \operatorname{dist}(b, B) \ge \operatorname{dist}(b, K_0)$, and the supremum is not attained on $B$. Finally $\nu(b) = \nu(\mu_1A) = \nu(\mu_1) - e_1$.

(3) Let $c \in B$. Then $\nu(b - c) < \nu(\mu_1) < \nu(x')$, so $\nu(z - c) = \nu(b - c) < \nu(\mu_1)$. For $c = b_M$ this value tends to $\nu(\mu_1)$. This gives the distances. Also $\nu(z) = \nu(b) = \nu(\mu_1) - e_1 > 0$. The support of $\mu_2A^2$ lies in $[\nu(\mu_2) - 2e_1, \infty)$, and the support of $x'$ lies in $[\nu(x'), \infty)$. Both bounds exceed $\nu(\mu_1)$. So below $\nu(\mu_1)$ the series $z$ agrees with $\mu_1A = \sum_ku^{\nu(\mu_1) - e_k}$.

The element $Y$ is transcendental over $K_0$ (Theorem 9.37.2, part 3). The element $b$ lies in $K_0(A) \subseteq B^{ac}$, and $x'$ is transcendental over $B$, so $z$ is transcendental over $B$. With $\nu(z) > 0$ and the immediate field $K_0(Y, z)$, the pair $(Y, z)$ is a generalized Hahn datum. Its distance $\operatorname{dist}(z, B) = \nu(\mu_1)$ is finite, so $z$ is not dense over $B$. Also, $\nu(z - b) = \nu(x') > \operatorname{dist}(z, B)$ with $b \in B^{ac}$. If the type of $z$ over $B$ were transcendental, Lemma 9.6.1, part 1, would give $\nu(z - b) < \operatorname{dist}(z, B)$. So the type is algebraic, and the datum is in regime (A).

(4) Put $Y_0 = 0$ and $Y_i = Y + Y^p + \cdots + Y^{p^{i - 1}}$ for $i \ge 1$. From $A^p = A + Y$ we get $A^{p^i} = A + Y_i$ by induction. So
$$b^{p^i} = \mu_2^{p^i}A^2 + \big(\mu_1^{p^i} + 2\mu_2^{p^i}Y_i\big)A + \big(\mu_1^{p^i}Y_i + \mu_2^{p^i}Y_i^2\big).$$
Let $Q = \sum_{i = 0}^na_iX^{p^i}$ with $a_i \in K_0$ and $a_n \ne 0$. Then $Q(b) = P_2A^2 + P_1A + P_0$ with $P_2 = \sum_ia_i\mu_2^{p^i} \in K_0$, $P_1 = \sum_ia_i(\mu_1^{p^i} + 2\mu_2^{p^i}Y_i) \in B$ and $P_0 \in B$. By part 1, $1, A, A^2$ are linearly independent over $B$, since $p \ge 3$. So $Q(b) \in B$ forces $P_2 = P_1 = 0$. If $n \ge 1$, read $P_1$ as a polynomial in $Y$ over $K_0$. This is legitimate, since $Y$ is transcendental over $K_0$. For $i \ge 1$ the polynomial $Y_i$ has degree $p^{i - 1}$, so only the term $i = n$ contributes to the degree $p^{n - 1} \ge 1$, with the coefficient $2a_n\mu_2^{p^n} \ne 0$. So $P_1 \ne 0$. If $n = 0$, then $P_2 = a_0\mu_2 \ne 0$. In both cases $Q(b) \notin B$. With $Q = X^q$ we get $b^q \notin B$, so $b^q \ne \beta(Y)$ for every Moebius transformation $\beta$ over $K_0$.

(5) By Lemma 3.57.1, part 1, $h(B) \subseteq \hat B$. Since $\operatorname{dist}(A, B) = 0 < \infty$, $A \notin \hat B$, so $A \notin h(B)$. The argument of part 1 with $h(B)$ in place of $B$ shows that $X^p - X - Y$ is irreducible over $h(B)$, so $[h(B)(A) : h(B)] = p$. The field $H$ is henselian and contains $B$ and $A$, so $h(B)(A) \subseteq H$ by (H). Every subfield of $H$ that contains $K_0$ has the value group $\Gamma$ and the residue field $k$. So $h(B)(A)$ is immediate over $h(B)$. $\square$

Part 4 shows that the center $b$ is not a $p^e$-th root of a Moebius image of $Y$. So the exchange of Theorem 9.37.12, the levels of Proposition 9.39.18 and the symmetric exchange of Theorem 9.61.10, which asks $Y = \beta(Q(b))$, do not apply to the decomposition $z = b + x'$. Other decompositions exist. The next lemma treats the centers that are affine in $A$.

**Lemma 9.64.12 (decompositions with a linear term in $A$).** Let $(Y, z)$ be a member of $\mathcal{C}$. Let $\mu' \in K_0^\times$ and $c \in K_0$, and put $b'' = \mu'A + c$ and $w'' = z - b''$.

1. $Y = Q(b'') - Q(c)$ with the additive polynomial $Q = \mu'^{-p}X^p - \mu'^{-1}X$ over $K_0$.
2. Put $\alpha = \mu_1 - \mu'$, $g = \alpha A + \mu_2A^2 - c \in B^{ac}$ and $\gamma = \nu(2\mu_2A + \alpha)$. Then $\gamma < \nu(\mu_2)$, and $\operatorname{dist}(g, K_0) = \gamma$ is not attained.
3. If $\nu(x') > \gamma$, then $\operatorname{dist}(w'', K_0) = \gamma$, and $\nu(w'' - g) = \nu(x') > \gamma$. This holds for all $\mu'$ and $c$ when $\nu(x') \ge \nu(\mu_2)$. For $b'' = \mu_1A$ we have $\gamma = \nu(\mu_2) - e_1$, and it holds when $\nu(x') > \nu(\mu_2) - e_1$.

Status: a result of this project from the referee report on the o2 research notes (its repair R3), with no second reading.

This statement is not in Lean.

*Proof.* (1) $Q(\mu'A + c) = A^p + \mu'^{-p}c^p - A - \mu'^{-1}c = Y + Q(c)$.

(2) We have $w'' = g + x'$, since $z = \mu_1A + \mu_2A^2 + x'$. Also $2\mu_2A + \alpha = 2\mu_2(A + \alpha/(2\mu_2))$ with $\alpha/(2\mu_2) \in K_0 \subseteq B$. By Proposition 9.64.11, part 1, $\nu(A + \alpha/(2\mu_2)) < 0$, so $\gamma < \nu(\mu_2)$. Put $f(X) = \mu_2X^2 + \alpha X - c \in K_0[X]$, so $g = f(A)$. Then
$$f(A) - f(A_M) = (A - A_M)\big((2\mu_2A + \alpha) - \mu_2(A - A_M)\big).$$
For large $M$, $\nu(\mu_2(A - A_M)) = \nu(\mu_2) - e_{M + 1} > \gamma$. So the second factor has the value $\gamma$, and $\nu(g - f(A_M)) = \gamma - e_{M + 1}$, which increases strictly to $\gamma$. So $\operatorname{dist}(g, K_0) \ge \gamma$.

Let $c'' \in K_0$, and put $f_1 = f - c''$. It is a nonzero polynomial, since $\mu_2 \ne 0$. The sequence $(A_M)$ is of transcendental type with the limit $A$. By Lemma 3.58.3, $\nu(f_1(A_M))$ is constant for large $M$, and this constant is $\nu(f_1(A))$. Assume that $\nu(f_1(A)) \ge \gamma$. Then $f_1(A_M) = f_1(A) - (f(A) - f(A_M))$, where the second term has the value $\gamma - e_{M + 1} < \gamma$. So $\nu(f_1(A_M)) = \gamma - e_{M + 1}$, which is not constant for large $M$. This is a contradiction. So $\nu(g - c'') = \nu(f_1(A)) < \gamma$ for every $c'' \in K_0$.

(3) Let $c'' \in K_0$. Then $\nu(g - c'') < \gamma < \nu(x')$, so $\nu(w'' - c'') = \nu(g - c'')$. By part 2, $\operatorname{dist}(w'', K_0) = \gamma$. Also $w'' - g = x'$. If $\nu(x') \ge \nu(\mu_2)$, then $\nu(x') > \gamma$ by part 2. For $b'' = \mu_1A$ we have $\mu' = \mu_1$ and $c = 0$, so $\alpha = 0$ and $\gamma = \nu(2\mu_2A) = \nu(\mu_2) - e_1$. $\square$

So for these decompositions the remainder $w''$ is closer to the element $g$ of $B^{ac}$ than to every element of $K_0$. By part 1, $Y = \beta(Q(b''))$ with the Moebius transformation $\beta(X) = X - Q(c)$. So these decompositions have the shape of Theorem 9.61.10, with $d = \operatorname{dist}(w'', K_0) = \gamma$. But $g \in B^{ac}$ and $\nu(w'' - g) > \gamma$, so condition (W) of Theorem 9.61.10 fails for them when $\nu(x') > \gamma$. This is case (β) of What stays open, item 1, of Section 9.61, and Corollary 9.61.15, part 5, then gives no restriction from these decompositions. The lemma treats only the centers in $K_0^\times A + K_0$. Other decompositions $z = b'' + w''$ with $Y = \beta(Q(b''))$, for a Moebius transformation $\beta$ and a nonzero additive polynomial $Q$ over $K_0$, are not classified.

The next proposition shows that the center $b$ lies in the henselization. This makes Proposition 9.53.20 available for every member of $\mathcal{C}$.

**Proposition 9.64.13 ($A$, $b$ and $x'$ lie in $F^h$).** Let $(Y, z)$ be a member of $\mathcal{C}$, and let $F^h$ be the henselization of $F^\sharp = K_0(Y, z)$ in $\mathbb{M}_\Gamma$.

1. $A \in F^h$. So $b \in F^h$ and $x' \in F^h$.
2. $A \in h(K_0(b))$, so $Y \in h(K_0(b))$.
3. $A$ lies in $A(B) = B^{ac} \cap F^h$ and not in $h(B)$. So side 1 of (G2) fails. Also $b \in A(B)$ and $\nu(z - b) > \operatorname{dist}(z, B)$, so (G3) fails. If $\tau(F^\sharp) = 2$, then by Proposition 9.37.10, part 4, no member of $\mathcal{C}$ is a counterexample to statement (b) of Corollary 9.19.6.
4. Let $F^\sharp$ lie in (O2). Then some $a \in K_0(x')^{ac}$ has $\nu(b - a) \ge \nu(\mu_1)$. Also, $z$ does not have the transcendental type over $K_0(x')$, and $x'$ does not have the transcendental type over $K_0(z)$.

Status: a result of this project from the referee report on the o2 research notes (its repair R4), with no second reading. Part 1 applies Krasner's lemma to $A$ directly. The report applies it to $b$, with the same result.

This statement is not in Lean.

*Proof.* (1) Apply Lemma 9.5.27 with $\Omega = \mathbb{M}_\Gamma$, the henselian field $F^h$, the subfield $B \subseteq F^h$, the separable polynomial $X^p - X - Y \in B[X]$ and its root $A$. The other roots are $A + i$ with $i \in \mathbb{F}_p^\times$, and $\nu((A + i) - A) = 0$. Put $y = z/\mu_1 \in F^\sharp \subseteq F^h$. Then $z - \mu_1A = \mu_2A^2 + x'$ has a value above $\nu(\mu_1)$, so $\nu(y - A) > 0$. Lemma 9.5.27 gives $A \in F^h$. Then $b = \mu_1A + \mu_2A^2 \in F^h$, and $x' = z - b \in F^h$.

(2) The element $A$ is a root of $g = \mu_2X^2 + \mu_1X - b \in K_0(b)[X]$. The other root is $A' = -\mu_1/\mu_2 - A$, and
$$\nu(A - A') = \nu(2A + \mu_1/\mu_2) = \nu(\mu_1) - \nu(\mu_2) < -2e_1,$$
since $\nu(2A) = -e_1$ is larger. So $g$ is separable. The monomial $y = u^{-e_1}$ lies in $K_0$, and $\nu(A - y) = -e_2 > -2e_1 > \nu(A' - A)$. Lemma 9.5.27, over the henselian field $h(K_0(b))$, gives $A \in h(K_0(b))$. So $Y = \varphi(A) \in h(K_0(b))$.

(3) By part 1 and Proposition 9.64.11, parts 1 and 5, $A \in B^{ac} \cap F^h$ and $A \notin h(B)$. So $A(B) \ne h(B)$, which is the failure of side 1 of (G2). By Proposition 9.64.11, part 3, $\nu(z - b) = \nu(x') > \nu(\mu_1) = \operatorname{dist}(z, B)$, and $b \in B^{ac} \cap F^h$ by part 1. So (G3) fails. Proposition 9.37.10, part 4, says that statement (b) of Corollary 9.19.6 holds if and only if no generalized Hahn datum with $F^\sharp$ in (O2) has (G2). The members of $\mathcal{C}$ do not have (G2).

(4) Let $F^\sharp$ lie in (O2). By parts 1 and 2, $z = b + x'$ with $b \in F^h$ and $Y \in h(K_0(b))$. So Proposition 9.53.20 applies with $w = x'$ and $\Lambda^* = \operatorname{dist}(b, K_0) = \nu(\mu_1)$ (Proposition 9.64.11, part 2). Its parts 1 and 2 give the two claims on the types. Its part 3 says that $\nu(x') < \Lambda^*$, or that $\nu(b - a) \ge \Lambda^*$ for some $a \in K_0(x')^{ac}$. Since $\nu(x') > \nu(\mu_1) = \Lambda^*$, the second case holds. $\square$

By part 2, $Y \in h(K_0(b))$. So if $x' \in \hat K_0$, Theorem 9.61.3 applies: $\tau(F^\sharp) = 1$, and $F^\sharp$ and $F^\flat$ lie in cell 3. The members with $\tau = 2$ have $x' \notin \hat K_0$, as Corollary 9.61.15, part 4, also requires for (O2). Part 3 is the analogue of Corollary 9.44.9, parts 3 and 4, for the family $\mathcal{C}$. Here Krasner's lemma decides the membership $A \in F^h$ directly. Theorem 9.53.2 only bounds $A(B)$ from above. Theorem 9.67.2, part 1, gives part 1 also for $p = 2$, and Theorem 9.67.1 makes the step general for every center of this kind. For (O2) it does not matter whether a member satisfies the hypotheses of Theorem 9.61.13: (W) for the remainder of one center in $F^h$ already gives M and excludes (O2) (Corollary 9.67.5, part 1).

The next corollary is the reason why $\mathcal{C}$ is an example family and not a new candidate for (O2).

**Corollary 9.64.14 ($F^h = h(K_0(A, x'))$).** Let $(Y, z)$ be a member of $\mathcal{C}$.

1. $F^\sharp \subseteq K_0(A, z) = K_0(A, x') \subseteq F^h$, and $F^h = h(K_0(A, x'))$.
2. $(A, x')$ is a generalized Hahn datum with $\lambda = 0$, and its sharp field $K_0(A, x')$ has the same $\tau$ as $F^\sharp$. If $\tau(F^\sharp) = 2$, then M($F^\sharp$) holds if and only if M($K_0(A, x')$) holds, and $F^\sharp$ lies in (O2) if and only if $K_0(A, x')$, with the data $(x, A, x')$, lies in (O2).
3. Conversely, let $(A, w)$ be a generalized Hahn datum with the first generator $A$, and let $\mu_3$ be a monomial of $K_0$ with $\nu(\mu_3) + \nu(w) > \nu(\mu_1)$. Then $x' = \mu_3w$ gives a member $(Y, b + x')$ of $\mathcal{C}$, with $K_0(A, x') = K_0(A, w)$. So, up to the henselization, the family $\mathcal{C}$ is the set of generalized Hahn data with the first generator $A$.

Status: a result of this project from the research notes on the family $\mathcal{C}$. It is checked by the author of this section, not by a referee. The proof uses only Proposition 9.64.13 and Corollary 9.60.6.

This statement is not in Lean.

*Proof.* (1) We have $Y = \varphi(A)$ and $z = \mu_1A + \mu_2A^2 + x'$, so $F^\sharp = K_0(Y, z) \subseteq K_0(A, z) = K_0(A, x')$. By Proposition 9.64.13, part 1, $A$ and $x'$ lie in $F^h$. So $F^\sharp \subseteq K_0(A, x') \subseteq F^h$. The field $F^h$ is henselian, so it contains $h(K_0(A, x'))$ (Lemma 3.57.1, part 3). And $h(K_0(A, x'))$ is henselian and contains $F^\sharp$, so it contains $F^h = h(F^\sharp)$. So $F^h = h(K_0(A, x'))$.

(2) The series $A$ has the coefficients $1$ and the exponents $-e_k \in \Gamma$, which increase strictly to $0$. Also $\nu(x') > \nu(\mu_1) > 0$. The element $A$ is transcendental over $K_0$ (Theorem 9.37.2, part 3). The field $K_0(A)$ is algebraic over $B$, and $x'$ is transcendental over $B$, so $x'$ is transcendental over $K_0(A)$. By part 1, $K_0(A, x') \subseteq F^h$, which is immediate over $K_0$ because $F^\sharp$ is. So $(A, x')$ is a generalized Hahn datum with $\lambda = 0$. The field $K_0(A, x')$ is algebraic over $F^\sharp$, so Lemma 9.60.1 gives the same $\tau$. Now let $\tau(F^\sharp) = 2$. The data $(x, Y, z)$ of $F^\sharp$ are data of Target T5 (Theorem 9.37.5, part 4), with $m \ge 2$. Apply Corollary 9.60.6 with $t'_1 = A$ and $t'_2 = x'$. Both lie in $F^h$, and $F^h = h(k(x, A, x'))$ by part 1. Parts 2 and 3 of that corollary give the claims.

(3) The element $x' = \mu_3w$ lies in $\mathbb{M}_\Gamma$, and $\nu(x') = \nu(\mu_3) + \nu(w) > \nu(\mu_1)$. It is transcendental over $K_0(A)$, since $w$ is, and so it is transcendental over $B \subseteq K_0(A)$. The field $K_0(Y, b + x')$ lies in $K_0(A, w)$, which is immediate over $K_0$ by Definition 9.37.1, part 3. So $K_0(Y, b + x')$ is immediate over $K_0$, and $(Y, b + x')$ is a member of $\mathcal{C}$. Clearly $K_0(A, x') = K_0(A, w)$. By part 1 its henselization is the henselization of the member. $\square$

So the question whether $\mathcal{C}$ meets (O2) is the question whether some generalized Hahn datum with the first generator $A$ has its sharp field in (O2). By Corollary 9.64.14, part 2, the passage from $(A, w)$ to the member of $\mathcal{C}$ changes neither M nor the membership in (O2) when $\tau = 2$. The family adds no new fields up to the henselization. What it adds is explicit coordinates: the generator $Y$ with coefficients $\pm1$, the center $b$ in $F^h$, and the remainder $x'$. Question 9.64.18 states the problem over the base $K_0(A)$. Theorem 9.61.13, parts 3 and 4, treats the data $\mu A + mw$ over the bases $\varphi(A)$ under (W). With generic coefficients $c_k$ and $r_n$ it puts them in cell 3, and for $c_k = 1$ it leaves open whether $A \notin \operatorname{cl}(w)$ (What stays open, item 2, of Section 9.61). Theorem 9.67.2, part 5, adds that the subfamily $\mathcal{C}_{\ge}$ of the members with $\nu(x') \ge \nu(\mu_2)$, to which Lemma 9.64.12, part 3, applies, meets (O2) if and only if $\mathcal{C}$ does. For the data $\mu A + mw$ of Theorem 9.61.13 over $\overline{\mathbb{F}}_p$, Theorem 9.67.10, part 5, gives (W) for uncountably many $w$ with $c_k = 1$, and these data satisfy M when $\tau = 2$.

**Example 9.64.14 (a member over the base E8).** Let $p = 3$, $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Put $\beta = 3 - 2\sqrt2$ and $e_k = \beta^{4k}$. Let $k$ be the algebraic closure of $\mathbb{F}_3(\alpha_n : n \ge 1)$ with independent indeterminates $\alpha_n$. Put $\mu_1 = x_1$, $\mu_2 = x_1^2$ and
$$x' = \sum_{n \ge 1}\alpha_nu^{3 - \beta^n} \in H.$$

1. $e_k/e_{k + 1} = 577 + 408\sqrt2 > 3$, and every $e_k$ lies in the class of $1$ in $\Gamma/3\Gamma$. So $A$ is the series E8 of Example 9.44.4 with all coefficients $1$, and its base $K_0(A)$ is a base of the setting (S1) with $R = \{[1]\}$.
2. $(Y, z)$ with $z = x_1A + x_1^2A^2 + x'$ is a member of $\mathcal{C}$. Here $\nu(x') = 3 - \beta \ge \nu(\mu_2)$, so Lemma 9.64.12, part 3, applies to every center in $K_0^\times A + K_0$.
3. $x' \notin \operatorname{cl}(Y)$ and $z \notin \operatorname{cl}(Y)$. Corollaries 9.64.4 and 9.64.5 say nothing about this member.
4. $\tau(F^\sharp) = 2$ needs $Y \notin \operatorname{cl}(z)$, and we do not know whether this holds. If $F^\sharp$ lies in (O2), then some $a \in K_0(x')^{ac}$ has $\nu(b - a) \ge 1$.

Status: an example of this project from the o2 research notes, checked by the referee report on them, made explicit in this section. The explicit choice of $e_k$, $\mu_1$, $\mu_2$ and $x'$, and the proof below, are checked by the author of this section, not by a referee.

This statement is not in Lean.

*Proof.* (1) We have $\beta^{-1} = 3 + 2\sqrt2$, $(3 + 2\sqrt2)^2 = 17 + 12\sqrt2$ and $(17 + 12\sqrt2)^2 = 577 + 408\sqrt2$. So $e_k/e_{k + 1} = \beta^{-4} = 577 + 408\sqrt2 > 3$, and $\beta^4 = 577 - 408\sqrt2$ is the number $\beta$ of E8. Modulo $3\Gamma$ we have $\beta \equiv \sqrt2$ and $\beta^2 = 17 - 12\sqrt2 \equiv -1$, so $\beta^4 \equiv 1$ and $e_k = (\beta^4)^k \equiv 1$. The class of $1$ is not $0$, so $R = \{[1]\}$ with $[1] \ne 0$.

(2) The $e_k$ are positive and lie in $\Gamma$, $\nu(\mu_1) = 1 > e_1$ and $\nu(\mu_2) = 2 > 1 + 2e_1$. The exponents $3 - \beta^n$ of $x'$ lie in $\Gamma$ and increase strictly to $3$, so $\nu(x') = 3 - \beta > 2$. The coefficients of $Y$ are $\pm1$, so $k_Y = \overline{\mathbb{F}}_3$, and the $\alpha_n$ are algebraically independent over $k_Y$. Lemma 9.9.1, part 3, with $S = \{Y\}$ and $\Lambda = 3$, shows that $x'$ is transcendental over $B$ and $x' \notin \operatorname{cl}(Y)$. Since $x' \in H$, $K_0(Y, z) \subseteq H$ is immediate over $K_0$.

(3) The field $\operatorname{cl}(Y)$ is algebraically closed and contains $B$ (Lemma 9.8.2, part 1), so it contains $b \in B^{ac}$. If $z \in \operatorname{cl}(Y)$, then $x' = z - b \in \operatorname{cl}(Y)$, which is false. The coefficients of $Y$ lie in $\overline{\mathbb{F}}_3$, and the coefficients of $z$ below $\operatorname{dist}(z, B) = 1$ are $1$ (Proposition 9.64.11, part 3). So Proposition 9.64.9, part 2, applies.

(4) The first claim is Lemma 9.39.11, part 1. The second claim is Proposition 9.64.13, part 4, with $\nu(\mu_1) = 1$. $\square$

Whatever $\tau$ is, this member does not lie in (O2). Its remainder $x'$ has the coefficients $\alpha_n$, algebraically independent over $k_A = \overline{\mathbb{F}}_3$, along exponents that increase to $3$, so Corollary 9.67.8, part 2, applies. Since $Y \notin \operatorname{cl}(\emptyset)$ (Remark 9.67.13) and $z \notin \operatorname{cl}(Y)$ (part 3), a failure $Y \in \operatorname{cl}(z)$ would be a failure of exchange for the closure operator $\operatorname{cl}$ at $(Y, z)$. Question 9.8.24 concerns the different relation "algebraic over $L_u$", and a positive answer to it does not decide this. Remark 9.53.21 applies here: the coefficients of $Y$ lie in $\overline{\mathbb{F}}_3$, and the automorphisms of $k$ over $\overline{\mathbb{F}}_3$ fix $Y$ and move $x'$. By Corollary 9.64.14, $\tau(F^\sharp) = \tau(K_0(A, x'))$, so $A \in \operatorname{cl}(x')$ would give $\tau(F^\sharp) \le 1$. Whether $A \notin \operatorname{cl}(x')$ is What stays open, item 2, of Section 9.61, with $w = x'$.

### Part E. Necessary conditions on (O2) and two questions

We collect what the handbook proves about a field of (O2). By Theorem 9.37.7, part 1, every field of (O2) is valued isomorphic over $K_0$ to the sharp field $F^\sharp$ of a generalized Hahn datum $(Y, z)$, and both $F^\sharp$ and $F^\flat$ lie in (O2). Whether a field lies in (O2) is a property of the valued field (Lemma 9.39.11, part 3), and for a fixed $x$ with $\tau = 2$ it depends only on $F^h$ (Corollary 9.60.6, part 3).

**Remark 9.64.15 (necessary conditions on (O2)).** Let $F$ lie in (O2), and let $(Y, z)$ be a generalized Hahn datum as above. Then the following hold.

1. $\tau(F) = 2$, $F$ lies in cell 4, and M($F$) fails. So $F$ lies in (O), and (SLE$_w$) fails at $F$ (Remark 9.19.1, Lemma 9.37.4, Corollary 9.46.2, part 3).
2. Condition (C) fails at every $V$ (Proposition 9.8.8, part 2).
3. $[\hat F : \hat F^p] = p^{m + 2}$, $(x, t_1, t_2)$ is a $p$-basis of $\hat F$, and the derivations $\partial_1$ and $\partial_2$ are bounded with finite constants $\delta_1$ and $\delta_2$ (Corollary 9.12.3, part 1).
4. $t_1$ is transcendental over $L_{t_2}$, and $t_2$ is transcendental over $L_{t_1}$ (Corollary 9.11.6, part 1). The field $F$ is algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$ (Theorem 9.10.16, part 3).
5. No datum $(B', \eta)$ of Theorem 9.4.6 with $F \subseteq h(B'(\eta))$ and M($B'(\eta)$) has $\operatorname{trdeg}(K_0(B')/K_0) \le 1$. Each such datum has $\operatorname{dist}(\eta, B'^{ac}) = \infty$ (Corollary 9.11.9, Theorem 9.10.16, part 5).
6. Condition H2 has no root on either side (Theorem 9.11.17, Theorem 9.11.10, part 4).
7. $F$ has no exchange pair (Proposition 9.46.1, part 3, Corollary 9.46.2, part 3).
8. $F$ lies in cell 4 in both orders of $t_1$ and $t_2$ (Theorem 9.11.10, part 3).
9. The datum $(Y, z)$ is in regime (A) (Theorem 9.37.7, part 3).
10. $z$ has the algebraic type over $B$ and over $h(B)$, and $Y$ has the algebraic type over $K_0(z)$ and over $h(K_0(z))$. Over $B$ this is cell 4 (Proposition 9.20.5, part 4). Over $h(B)$ it follows with $h(B) \subseteq \hat B$ and Lemma 9.6.1, parts 1 and 2. The other order is the same, by Lemma 9.39.11, part 2, and Theorem 9.11.10, part 3. Also $Y$ is not dense over $K_0(z)$ (Lemma 9.39.11, part 1).
11. Neither $h(B)$ nor $h(K_0(z))$ is algebraically maximal (Proposition 9.39.7 with item 9).
12. If $\lambda_i \in \Gamma$, the canonical series of side $i$ fails one of (H1'), (H2) and (SEP) (Corollary 9.41.5, parts 4 and 5, Example 9.48.11, part 3).
13. On the separable side: $\operatorname{dist}(t_1, N) < \delta^{ac}$ for every finite extension $N$ of $N(U)$ inside $A(U)$ (Lemma 9.18.10); $\operatorname{cl}(U) \cap F^h = A(U)$ (Lemma 9.19.15); $A(E)$ and $A(U)$ are separable over $E$ and $U$ (Proposition 9.48.1); no element of $B^{ac}$ that gives a purely inseparable extension of $h(B)$ lies in $F^h$ (Proposition 9.41.11, part 4); and $A(B)$ is bounded as in Theorem 9.53.2.
14. For every decomposition $z = b' + w$ with $b'^q = \beta(Y)$, $\beta$ a Moebius transformation over $K_0$ and $q = p^e$, $e \ge 1$: the conditions (P1), (P2) and (P3) of Theorem 9.37.12, part 2, fail, and (a) or (b) of its part 3 fails. Under (P3) in regime (A), $F^\sharp$ would lie in cell 3 (Proposition 9.37.13), where M holds (Corollary 3.59.11). The element $w^q$ has the algebraic type over $B$, unless (MS1) at the level $p$ has a negative answer on a field of (O2) (Proposition 9.39.18, parts 1 and 2, Corollary 9.39.16, part 2). If $w$ satisfies the condition (W) of Theorem 9.61.10, with $\Lambda^* < \operatorname{dist}(w, K_0) < \infty$, then condition (b) of Theorem 9.37.12 fails, since otherwise $F^\flat$ would lie in cell 3 (Corollary 9.61.12, part 4).
15. For every $b' \in F^h$ with $Y \in h(K_0(b'))$ and $w = z - b'$: $z$ does not have the transcendental type over $K_0(w)$, $w$ does not have the transcendental type over $K_0(z)$, and (a) or (b) of Theorem 9.39.17, part 4, fails (Proposition 9.53.20). For the centers $\mu Z$ of Proposition 9.44.11, $w^p$ has the algebraic type over $K_0(z)$ (Proposition 9.44.11, part 2). See also Corollary 9.44.9.
16. There is no decomposition $z = b' + x''$ with $b' \in B^{ac}$ and $x'' \in \hat K_0$, since it would give $\tau = 1$ (Proposition 9.51.11). More generally there is no decomposition $z = b' + x''$ with $x'' \in \hat K_0$ and $Y$ in the closure of $K_0(b')$ (Corollary 9.61.15, part 4, from Theorem 9.61.3).
17. Under a positive answer to (MS1) at the level $p$, every Frobenius level has the algebraic type, with $d_l < \delta^{ac}_1$, and under (G2) the $d_l$ tend to $\delta^{ac}_1$ without attaining it (Corollary 9.39.16, parts 2 and 3). (MS1) and (LV) are related to (O2) by Propositions 9.51.13 and 9.51.14. Under FIN at both bases there is a datum with (G1), (G2) and (G3) (Proposition 9.37.10, part 3), and under FIN at $U$ there is a change of generator (Proposition 9.19.3).
18. The coefficient tie: $\operatorname{trdeg}(k_{Y, z}/k_z) < \infty$ and $\operatorname{trdeg}(k_Y(\operatorname{co}_{<d}(z))/k_Y) < \infty$ with $d = \operatorname{dist}(z, B)$, and the same for every embedding of a pair of generators (Corollaries 9.64.4, 9.64.5 and 9.64.7).
19. $F$ has no henselian good pair, and (TERM) fails at $F$ (Corollary 9.60.7, part 3).
20. $Y$ has the algebraic type over $K_0(z)$, $z$ has the algebraic type over $U$, and none of the pairs $(z, Y)$, $(\zeta, t_2)$ with $\zeta = \varphi(z)$, and $(t_2, t_1)$ is good. For every decomposition $z = b' + w$ with $Y = \beta(Q(b'))$ as in Theorem 9.61.10 and $\operatorname{dist}(w, K_0) < \infty$, the condition (W) fails or $\operatorname{dist}(b', \operatorname{cl}(w)) \ge \operatorname{dist}(w, K_0)$ (Corollary 9.61.15, parts 2, 3 and 5).

Status: a list of results of the handbook, collected in the o2 research notes and checked by the referee report on them, with its repairs R5 to R7 of the citations. Item 18 is new in this section, item 19 comes from Section 9.60, and item 20 and the additions to items 14 and 16 that cite Section 9.61 come from Section 9.61.

This statement is not in Lean.

*Proof.* Each item is the cited statement, applied to $F$ or to the datum $(Y, z)$. For item 10 over $h(B)$: $h(B) \subseteq \hat B$, so $\operatorname{dist}(z, h(B)) = \operatorname{dist}(z, B)$. If the type of $z$ over $h(B)$ were transcendental, Lemma 9.6.1, part 1, would give $\nu(z - a) < \operatorname{dist}(z, B)$ for each $a$ algebraic over $h(B)$, hence for each $a \in B^{ac}$, and Lemma 9.6.1, part 2, would make the type over $B$ transcendental. This contradicts item 9. For item 11: an algebraically maximal $h(B)$ leaves regime (A) empty (Proposition 9.39.7), against item 9, and the same holds for $h(K_0(z))$ in the order $(x, z, Y)$. $\square$

The items other than item 18 do not mention coefficients. Item 18 is the only condition that sees them, and Proposition 9.64.9 shows that it is automatic over $k = \overline{\mathbb{F}}_p$. Every exclusion argument of the handbook for a generalized Hahn datum violates one of these conditions. The next question asks whether they are contradictory.

**Question 9.64.16 (the coefficient-tied form of (O2)).** Is M($F^\sharp$) true for every generalized Hahn datum $(Y, z)$ with $\tau(F^\sharp) = 2$ that has the following properties?

1. The datum is in regime (A) in both orders of $Y$ and $z$.
2. Neither $h(B)$ nor $h(K_0(z))$ is algebraically maximal. For a series of the Setting of Section 9.33 with coefficients algebraically independent over $\mathbb{F}_p$, this needs $|R| = 1$ (Remark 9.64.8).
3. The coefficient tie of Remark 9.64.16, item 18, holds.
4. The conditions of Remark 9.64.16, items 14 to 16 and 20, hold.

A positive answer shows that (O2) is empty, and so it answers Question 9.11.18.

Status: open.

This statement is not in Lean.

The family $\mathcal{C}$ meets conditions 2 to 4 of Question 9.64.17 in part: $h(B)$ is not algebraically maximal (Proposition 9.64.11, part 5), the coefficient tie holds (Proposition 9.64.9, part 2), and Proposition 9.53.20 applies to its center (Proposition 9.64.13). By Corollary 9.64.14 the family is the set of data over the base $K_0(A)$. So the following question is the concrete open case.

**Question 9.64.17 (the case (S1) over the base $K_0(A)$).** Take a series $A = \sum_ku^{-e_k}$ of the setting (S1) of Section 9.44 with all coefficients $1$, and its base $K_0(A)$. Is there a generalized Hahn datum $(A, w)$ with $\tau = 2$ whose sharp field $K_0(A, w)$ lies in (O2)?

When $p \ge 3$ and $e_k > pe_{k + 1}$ for all $k$, Corollary 9.64.14 shows that this is the same as a member of $\mathcal{C}$ in (O2). Example 9.64.15 is an instance over the literal series E8.

Status: open.

This statement is not in Lean.

Compare Corollary 9.44.9, which asks whether data with a separable center exist when the $c_n$ lie in $\overline{\mathbb{F}}_p$, for example for the literal E2 and E8. Compare also Theorem 9.53.18, which builds such data under (Gen). The hypothesis (Gen) fails here, since all coefficients of $A$ are $1$. Remark 9.53.21 explains what remains of the second use of (Gen): it is the statement $A \notin \operatorname{cl}(w)$. This is a question of exchange for the closure operator $\operatorname{cl}$, and Question 9.8.24, which concerns the relation "algebraic over $L_u$", does not decide it. Section 9.67 states the case of the literal series for $p = 2$ and $p = 3$ as Question 9.67.16 (Q$_C$). Proposition 9.64.9 shows that the coefficient method is silent over this base.

### What stays open

- Questions 9.64.17 and 9.64.18. In particular, whether the literal base E8 of Example 9.64.15 carries a generalized Hahn datum in (O2). This is Question 9.67.16 (Q$_C$) for $p = 3$, and by Theorem 9.67.2, part 5, it is also the question whether $\mathcal{C}_{\ge}$ meets (O2) over this base.
- The value of $\tau(F^\sharp)$ in Example 9.64.15, that is, whether $Y \notin \operatorname{cl}(z)$ there. Since $Y \notin \operatorname{cl}(\emptyset)$ (Remark 9.67.13) and $z \notin \operatorname{cl}(Y)$, this is a question of exchange for the closure operator $\operatorname{cl}$, and Question 9.8.24 does not decide it. It does not concern (O2), since the example is not in (O2) (Corollary 9.67.8, part 2).
- The decompositions $z = b'' + w''$ of a member of $\mathcal{C}$ with $Y = \beta(Q(b''))$, for a Moebius transformation $\beta$ and a nonzero additive polynomial $Q$ over $K_0$. Lemma 9.64.12 treats only the centers $b'' \in K_0^\times A + K_0$. Centers outside this set, and $Q$ of higher $p$-degree, are not classified. On (O2), Corollary 9.61.15, part 5, says that each such decomposition fails (W) or has $\operatorname{dist}(b'', \operatorname{cl}(w'')) \ge \operatorname{dist}(w'', K_0)$. For the centers of Lemma 9.64.12, (W) fails.
- The necessary conditions for $\mathcal{C}$ on (O2). Corollary 9.67.8, part 3, gives them: condition (b) fails for the center $\mu_1A$ (its part 5), and $A$ does not have the transcendental type over $K_0(w)$ (its part 3), which is stronger. On (O2), Proposition 9.64.13, part 4, gives $a \in K_0(x')^{ac}$ with $\nu(b - a) \ge \nu(\mu_1)$. A root $a'$ of $\mu_2X^2 + \mu_1X - a$ then has $\nu(A - a') \ge 0$ and $\nu(Y - \varphi(a')) \ge 0 = \lambda$ (Exercise 9). So $K_0(x')^{ac}$ approximates $Y$ to its distance from $K_0$, while $\tau = 2$ needs $Y \notin \operatorname{cl}(z)$.
- Heuristic, not a result: coefficient counting cannot decide whether (O2) is empty. If (O2) is not empty, nothing in Parts A to C prevents a member over $k = \overline{\mathbb{F}}_p$. An argument for (O2) $= \emptyset$ must work over $\overline{\mathbb{F}}_p$, where the generic coefficient tools of Sections 9.9, 9.39 and 9.53 and of this section are silent. Over a larger $k$, the action of the automorphisms of $k$ over $\overline{\mathbb{F}}_p$ (Remark 9.53.21) is the only extra structure, and it gives no contradiction by itself.

### Exercises

1. Let $\theta, a \in \mathbb{M}_\Gamma$ and $\Lambda \in \mathbb{R}$ with $\nu(\theta - a) \ge \Lambda$. Show that $\theta_e = a_e$ for every $e < \Lambda$. *Hint:* the support of $\theta - a$ lies in $[\nu(\theta - a), \infty)$.
2. In Remark 9.64.2, let $\lambda' < \lambda_2$. Show directly that the coefficients of $T_2$ at the exponents $e < \lambda'$ have finite transcendence degree over $k_{T_1}$. *Hint:* choose $c \in K_0(T_1)$ with $\nu(T_2 - c) > \lambda'$, and apply Lemma 9.9.1, part 2, to $c$.
3. Let $A = \sum_ku^{-e_k}$ with $e_k > pe_{k + 1}$. Show that $\varphi(A) = \sum_ku^{-pe_k} - \sum_ku^{-e_k}$, and that its exponents in increasing order are $-pe_1, -e_1, -pe_2, -e_2, \dots$. *Hint:* the Frobenius map is additive in characteristic $p$ and acts on series term by term.
4. Let $\beta = 3 - 2\sqrt2$. Show that $\beta^{-4} = 577 + 408\sqrt2$ and that $\beta^{4k} \equiv 1$ modulo $3(\mathbb{Z} + \mathbb{Z}\sqrt2)$ for all $k \ge 1$. *Hint:* $\beta \equiv \sqrt2$ and $\beta^2 \equiv -1$.
5. Let $p = 2$ in Definition 9.64.10. Show that $b = (\mu_1 + \mu_2)A + \mu_2Y$, and that $Q(b) \in B$ for $Q = X^2 - (\mu_1 + \mu_2)X$. So part 4 of Proposition 9.64.11 fails for $p = 2$. *Hint:* $A^2 = A + Y$ when $p = 2$.
6. Let $K$ be a field of characteristic $p$, and let $c \in K$. Show that $X^p - X - c$ either splits into linear factors over $K$ or is irreducible over $K$. *Hint:* the roots are $\eta + i$ with $i \in \mathbb{F}_p$. Look at the sum of the roots of a factor.
7. In Lemma 9.64.12, take $\mu' = \mu_1$ and $c = 0$. Show that $\gamma = \nu(\mu_2) - e_1$, and that $w'' = \mu_2A^2 + x'$. *Hint:* $\alpha = 0$.
8. Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$, and assume that $c_{n_1}, c_{n_2}, \dots$ are algebraically independent over $k_z$ for some $n_1 < n_2 < \cdots$. Prove part 1 of Corollary 9.64.4 from Lemma 9.9.1, part 3. *Hint:* Remark 9.53.17 allows the subsequence $(e_{n_j})$, whose limit is $\lambda$.
9. Let $(Y, z)$ be a member of $\mathcal{C}$, and let $a \in \mathbb{M}_\Gamma$ with $\nu(b - a) \ge \nu(\mu_1)$. Let $a'$ and $a''$ be the roots of $\mu_2X^2 + \mu_1X - a$, labelled so that $\nu(A - a') \ge \nu(A - a'')$. Show that $\nu(A - a') \ge 0$ and $\nu(Y - \varphi(a')) \ge 0$. *Hint:* $\mu_2(A - a')(A - a'') = b - a$ and $(A - a') + (A - a'') = 2A + \mu_1/\mu_2$, whose value is $\nu(\mu_1) - \nu(\mu_2)$.

### What this section does not prove

- It does not prove M for any field of (O2), and it does not decide whether (O2) is empty.
- It does not decide $\tau(F^\sharp)$ for Example 9.64.15 or for any other member of $\mathcal{C}$ over $k$ with coefficients tied to $A$. Section 9.67 shows that Example 9.64.15 is not in (O2) (Corollary 9.67.8, part 2), but it does not decide its $\tau$ either.
- It does not classify the decompositions $z = b'' + w''$ of the members of $\mathcal{C}$ beyond the centers in $K_0^\times A + K_0$.
- It gives no condition on (O2) over $k = \overline{\mathbb{F}}_p$ beyond those already in the handbook.

### The next step

The coefficient method is now complete in the sense of Proposition 9.64.9: all generic cases are excluded from (O2), and nothing is left for it over $\overline{\mathbb{F}}_p$. The open case is Question 9.64.18. A first step is to decide $\tau$ for Example 9.64.15, that is, whether $Y \in \operatorname{cl}(z)$. Corollary 9.67.8, part 2, settles the generic remainders: Example 9.64.15, and every member whose remainder has independent coefficients along exponents that increase to its distance to $K_0(A)$, is not in (O2), and it satisfies M when $\tau = 2$. What remains is the tied case over $\overline{\mathbb{F}}_p$, Question 9.67.16.

### Status

- Theorem 9.64.1, Corollaries 9.64.4 to 9.64.7, Remark 9.64.8, Proposition 9.64.9, Definition 9.64.10, Proposition 9.64.11 and Remark 9.64.16 are results of this project from the o2 research notes. The referee report on those notes checked them and found them correct, and we apply its repairs R1, R2 and R5 to R7.
- Lemma 9.64.12 and Proposition 9.64.13 come from the referee report on the o2 research notes (repairs R3 and R4). They have had no second reading.
- Corollary 9.64.14 comes from the research notes on the family $\mathcal{C}$. It is checked by the author of this section, not by a referee.
- Remark 9.64.2 and Example 9.64.3 are new in this section, and Example 9.64.15 makes an example of the o2 research notes explicit. They are checked by the author of this section, not by a referee.
- Remark 9.64.8 rests on Corollary 9.57.5.
- Questions 9.64.17 and 9.64.18 are open.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The coefficient argument goes back to the worked examples of Section 9.9, where Lemma 9.9.1 proves the transcendental type for series with generic coefficients. The new point of Theorem 9.64.1 is that the argument needs only an infinite transcendence degree below the distance, and that it applies to every datum of T5-R through an embedding into $\mathbb{M}_\Gamma$. The family $\mathcal{C}$ uses the Artin-Schreier root $A$ of the base, as the one-class bases of Section 9.44 use the root $Z$.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used it through Corollary 9.39.16, part 3, in Remark 9.64.16, item 17. That corollary now has a proof without it.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations and their uniqueness inside a henselian field, in Proposition 9.64.11, part 5, and Corollary 9.64.14, and Artin-Schreier extensions, in Proposition 9.64.11 and Exercise 6.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the algebraic closedness of the fields $\mathbb{M}_{k'}$, through Lemma 9.9.1, in Theorem 9.64.1 and Proposition 9.64.9, and pseudo Cauchy sequences of transcendental type, through (K3) and Lemmas 3.58.3 and 3.58.4, in Proposition 9.64.11 and Lemma 9.64.12.
