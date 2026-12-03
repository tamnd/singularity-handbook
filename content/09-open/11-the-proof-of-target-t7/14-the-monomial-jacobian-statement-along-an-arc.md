---
title: The monomial Jacobian statement along an arc
nodes: []
sources: [KK09, Mat, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement along an arc

Section 11.13 proves $\mathrm{MJ}(F, \nu)$ for each pair with the transcendence defect $s = 0$, and Section 11.11 proves it for $n = 2$. This section makes progress on the pairs with $n \ge 3$ and $s \ge 1$ (Problems 11.13.12 and 11.13.13). For $s \ge 1$ the values of a regular system of parameters are linearly dependent over $\mathbb{Q}$, so a monomial ring does not exist (Proposition 11.13.11). We replace it by an *arc chart*. It is a regular local ring with $r = n - s$ parameters $x_1, \dots, x_r$ of linearly independent values and $s$ further parameters $y_1, \dots, y_s$, together with a map of the ring into the power series ring $k[[X_1, \dots, X_r]]$ that sends each $x_i$ to $X_i$ and reads off the valuation. The images $\varphi_l$ of the $y_l$ form a formal arc. On an arc chart, a monomial chart of the lattice lemma together with a translation of the $y_l$ along the arc makes the log Jacobian ideal of each element a monomial (Theorem 11.14.9). An arc chart exists when the value group is $\mathbb{Z}$, by the $t$-adic expansion. So $\mathrm{MJ}(F, \nu)$ holds for each pair with $\Gamma_F \cong \mathbb{Z}$, in each dimension (Theorem 11.14.12). For $n = 3$ this is the case $s = 2$ with a discrete value group, the smallest new case. For $n \ge 4$ it is a part of the cell 5. For $s \ge 1$ and a value group $\Gamma \cong \mathbb{Z}^r$ with $r \ge 2$ we state the existence of arc charts as a problem. Section 11.15 shows that the answer is negative in general (Theorem 11.15.7). The results are new in this handbook. We give no new case of local uniformization or of Target T7, because these are known when $\Gamma \cong \mathbb{Z}$ (Proposition 11.9.2).

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the cells of Definition 11.1.4, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2, the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1 and the notation of Section 11.13. A pair $(F, \nu)$ has rank one, so we take its values in $\mathbb{R}$. For a field $M$ with $k \subseteq M \subseteq F$ and $[F : M] < \infty$ we give $M$ the restriction of $\nu$, and we write $\Gamma_M = \nu(M^\times)$. By Proposition 11.2.5, $(M, \nu) \in \mathcal{C}(n, k)$ with the same $s$, and each local domain $R \subseteq M$ that is essentially of finite type over $k$, has the fraction field $M$ and is dominated by $\nu$, has the residue field $k$ and $\dim R = n$.

We write $k[[X]] = k[[X_1, \dots, X_r]]$, and $X^\beta = X_1^{\beta_1} \cdots X_r^{\beta_r}$ for $\beta \in \mathbb{N}^r$. The *support* $\operatorname{supp}h$ of $h = \sum_\beta a_\beta X^\beta$ is the set of the $\beta$ with $a_\beta \ne 0$. We write $\delta_i = X_i\partial_{X_i}$ for the derivations of $k[[X]]$, so $\delta_iX^\beta = \beta_iX^\beta$. On $\mathbb{N}^r$ we use the order $\mu \le \mu'$ if $\mu' - \mu \in \mathbb{N}^r$. An element $\mu$ of a set $S \subseteq \mathbb{N}^r$ is *minimal* if no other element $\mu'$ of $S$ has $\mu' \le \mu$. A chart datum $b_1, \dots, b_r$ for values $\gamma_1, \dots, \gamma_r$ is as in Definition 11.13.4: a basis of $\mathbb{Z}^r$ with $b_j \cdot \gamma > 0$ and $e_i \in \mathbb{N}b_1 + \dots + \mathbb{N}b_r$ for each $i$. We write $B$ for the matrix with the rows $b_j$, and $C = (c_{ij}) = B^{-1}$. Its entries are in $\mathbb{N}$, and $C_i = (c_{i1}, \dots, c_{ir})$ is its row $i$.

We use these results of Volume 5. Lemma 1.1.1: if $A \subseteq A'$ are affine models in a valuation ring with centers $\mathfrak{p}$ and $\mathfrak{p}'$, and $A' \subseteq A_\mathfrak{p}$, then $A'_{\mathfrak{p}'} = A_\mathfrak{p}$. Lemma 2.1.4, the lattice lemma, in the form of Section 11.13.

### Where the earlier proofs stop

The proof of Theorem 11.13.8 reads the monomial of an element of a monomial ring off its term of least value (Lemma 11.13.7). This needs $n$ parameters with values that are linearly independent over $\mathbb{Q}$. For $s \ge 1$ the values of each regular system of parameters are dependent, and a binomial in the parameters can have a value larger than the values of its two terms (Proposition 11.13.11). The leading term is then not defined by the value.

The proof of Theorem 11.11.9 follows the sequence of quadratic transforms, and it uses dimension 2 at three places: the union of the sequence, the finite residual colength, and the two commuting derivations of Lemma 11.11.8. Example 11.11.13 shows that in dimension 3 the residual ideal can have infinite colength.

The method of this section keeps the lattice lemma of Section 11.13 for the $r = n - s$ parameters of independent values. It handles the other $s$ parameters by the arc: it subtracts from $y_l$ a polynomial in the $x_i$ that agrees with the arc to a high order. The leading term is then taken in $k[[X]]$, after the substitution of the arc, where it is defined by the value. The method needs an arc chart. An arc chart forces $\Gamma_M$ to be finitely generated (Lemma 11.14.3), so it does not reach the cell 4 or the pairs with a value group that is not finitely generated.

### The monomial valuation of power series

**Lemma 11.14.1 (the monomial valuation of power series).** Let $r \ge 1$, and let $\gamma \in \mathbb{R}^r$ have positive entries that are linearly independent over $\mathbb{Q}$. For a nonzero $h \in k[[X]]$ let $\nu_\gamma(h) = \min\{\beta \cdot \gamma : \beta \in \operatorname{supp}h\}$, and let $\nu_\gamma(0) = \infty$.

1. The minimum exists, and exactly one $\beta \in \operatorname{supp}h$ attains it. We call it the *leading exponent* $\operatorname{lexp}h$.
2. $\nu_\gamma(gh) = \nu_\gamma(g) + \nu_\gamma(h)$ and $\operatorname{lexp}(gh) = \operatorname{lexp}g + \operatorname{lexp}h$ for nonzero $g$ and $h$, and $\nu_\gamma(g + h) \ge \min(\nu_\gamma(g), \nu_\gamma(h))$. So $\nu_\gamma$ extends to a valuation of the fraction field of $k[[X]]$.
3. $\nu_\gamma(h) = 0$ if and only if $h$ is a unit, and $\nu_\gamma(h) > 0$ if and only if $h(0) = 0$.
4. Each subset $S$ of $\mathbb{N}^r$ has only finitely many minimal elements, and each element of $S$ lies above a minimal element.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new. Part 4 is the lemma of Dickson.

*Proof.* Part 1. Let $\gamma_{\min} = \min_i\gamma_i > 0$. Each $\beta$ with $\beta \cdot \gamma \le c$ has $|\beta| \le c/\gamma_{\min}$, so only finitely many $\beta \in \mathbb{N}^r$ have a value at most $c$. So the minimum exists. Two distinct $\beta$ have distinct values, because the $\gamma_i$ are linearly independent over $\mathbb{Q}$.

Part 2. Let $\beta = \operatorname{lexp}g$ and $\beta' = \operatorname{lexp}h$. Each exponent of $gh$ is $\mu + \mu'$ with $\mu \in \operatorname{supp}g$ and $\mu' \in \operatorname{supp}h$, so its value is at least $\beta \cdot \gamma + \beta' \cdot \gamma$. If $\mu + \mu' = \beta + \beta'$, then the values are equal, so $\mu \cdot \gamma = \beta \cdot \gamma$ and $\mu' \cdot \gamma = \beta' \cdot \gamma$, and part 1 gives $\mu = \beta$ and $\mu' = \beta'$. So the coefficient of $X^{\beta + \beta'}$ in $gh$ is the product of the two leading coefficients, and it is not $0$. The inequality for $g + h$ holds because $\operatorname{supp}(g + h) \subseteq \operatorname{supp}g \cup \operatorname{supp}h$. A map with these properties on a domain extends to the fraction field by $\nu_\gamma(g/h) = \nu_\gamma(g) - \nu_\gamma(h)$.

Part 3. Each $\gamma_i$ is positive, so $\nu_\gamma(h) = 0$ if and only if $0 \in \operatorname{supp}h$, that is, $h(0) \ne 0$. This is the condition for a unit of $k[[X]]$.

Part 4. This is the lemma of Dickson. Let $\mu^{(1)}, \mu^{(2)}, \dots$ be an infinite sequence in $\mathbb{N}^r$. A sequence in $\mathbb{N}$ has a subsequence that does not decrease. Apply this to the first coordinate, then to the second coordinate of the subsequence, and so on. The result is a subsequence that does not decrease in any coordinate. So the sequence has two terms $\mu^{(a)} \le \mu^{(b)}$ with $a < b$. Two distinct minimal elements of $S$ are not comparable, so a sequence of distinct minimal elements has no such pair, and $S$ has only finitely many minimal elements. Each element of $S$ lies above a minimal element, because a strictly decreasing chain in $\mathbb{N}^r$ is finite. $\square$

### Arc charts

**Definition 11.14.2 (arc chart).** Let $(M, \nu) \in \mathcal{C}(n, k)$. An *arc chart* of $(M, \nu)$ is a family $(R, x, y, \iota)$ of the following data.

1. $R$ is the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$, and $R$ is regular, with the maximal ideal $\mathfrak{m}$.
2. $x_1, \dots, x_r, y_1, \dots, y_{n-r}$ is a regular system of parameters of $R$, with $r \ge 1$.
3. The values $\gamma_i = \nu(x_i)$, $1 \le i \le r$, are linearly independent over $\mathbb{Q}$.
4. $\iota : R \to k[[X_1, \dots, X_r]]$ is a homomorphism of $k$-algebras with $\iota(x_i) = X_i$ and $\nu(g) = \nu_\gamma(\iota(g))$ for each $g \in R$.

We call $\varphi_l = \iota(y_l)$ the *arc* of the chart, and $D = \{x_1, \dots, x_r\}$ its divisor.

This statement is not in Lean.

**Lemma 11.14.3 (first properties of an arc chart).** Let $(R, x, y, \iota)$ be an arc chart of $(M, \nu) \in \mathcal{C}(n, k)$.

1. $\iota$ is injective and local, and $\varphi_l \in (X)$ for each $l$.
2. $\Gamma_M = \mathbb{Z}\gamma_1 + \dots + \mathbb{Z}\gamma_r$. So $\Gamma_M \cong \mathbb{Z}^r$, $r = n - s$, and the chart has $s$ further parameters $y_1, \dots, y_s$.
3. The completion $\hat R$ is $k[[X, Y]] = k[[X_1, \dots, X_r, Y_1, \dots, Y_s]]$, with $x_i \mapsto X_i$ and $y_l \mapsto Y_l$. The map $\iota$ extends to a continuous homomorphism $\hat\iota : \hat R \to k[[X]]$ with $\hat\iota(G) = G(X, \varphi(X))$.
4. Let $T_l = Y_l - \varphi_l(X)$. Then $k[[X, Y]] = k[[X, T]]$, and each $G \in \hat R$ has a unique expansion $G = \sum_{J \in \mathbb{N}^s}G_J(X)T^J$ with $G_J \in k[[X]]$. Here $G_0 = \hat\iota(G)$.
5. The derivations $\partial_{x_i}$ and $\partial_{y_l}$ of $R$ for the coordinates $x, y$ (Lemma 11.4.1) extend in a unique way to continuous derivations of $\hat R$, and these are the formal partial derivatives $\partial_{X_i}$ and $\partial_{Y_l}$ of $k[[X, Y]]$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. Each $\gamma_i$ is positive, because $x_i \in \mathfrak{m}$ and $\nu$ dominates $R$. If $\iota(g) = 0$, then $\nu(g) = \nu_\gamma(0) = \infty$, so $g = 0$. If $g \in \mathfrak{m}$, then $\nu(g) > 0$, so $\iota(g)(0) = 0$ by Lemma 11.14.1, part 3. So $\iota(\mathfrak{m}) \subseteq (X)$, and in particular $\varphi_l \in (X)$.

Part 2. Each value $\nu(g)$ of a nonzero $g \in R$ is $\beta \cdot \gamma$ for $\beta = \operatorname{lexp}\iota(g)$. The fraction field of $R$ is $M$, so $\Gamma_M \subseteq \sum_i\mathbb{Z}\gamma_i$. The converse inclusion holds because $\gamma_i = \nu(x_i)$. The $\gamma_i$ are linearly independent, so $\Gamma_M \cong \mathbb{Z}^r$ and $\operatorname{rr}\Gamma_M = r$. By Proposition 11.2.5, part 1, $\operatorname{rr}\Gamma_M = n - s$.

Part 3. By Proposition 11.2.5, part 4, the residue field of $R$ is $k$, and $k \subseteq R$. The ring $R$ is regular of dimension $n$, so the structure theorem of Cohen gives $\hat R = k[[X, Y]]$ with $x_i \mapsto X_i$ and $y_l \mapsto Y_l$ [Mat, Section 29]. By part 1, $\iota(\mathfrak{m}^N) \subseteq (X)^N$, so $\iota$ is continuous and extends to $\hat R$. The extension sends $X_i$ to $X_i$ and $Y_l$ to $\varphi_l$, and it is continuous, so it is the substitution $Y = \varphi(X)$.

Part 4. The map $Y_l \mapsto T_l + \varphi_l(X)$, $X_i \mapsto X_i$ is an automorphism of $k[[X, Y]]$, because $\varphi_l \in (X)$. Its inverse is $Y_l \mapsto Y_l - \varphi_l(X)$. So $X, T$ are formal coordinates, and the expansion exists and is unique. Setting $T = 0$ is the substitution $Y = \varphi(X)$, so $G_0 = \hat\iota(G)$.

Part 5. A derivation $\partial$ of $R$ satisfies $\partial(\mathfrak{m}^N) \subseteq \mathfrak{m}^{N-1}$ by the rule of Leibniz, so it is continuous and extends in a unique way to $\hat R$. The extension of $\partial_{x_i}$ and the formal derivative $\partial_{X_i}$ are continuous derivations that agree on the variables $X_j$ and $Y_l$. So they agree on the polynomials in $X$ and $Y$, which are dense, and so they are equal. The same holds for $\partial_{y_l}$. $\square$

By part 2, an arc chart exists only if $\Gamma_M$ is finitely generated. If $s = 0$, then $r = n$ and an arc chart has no arc. Exercise 3 shows that a monomial ring of Definition 11.13.1 is an arc chart with $r = n$.

**Lemma 11.14.4 (monomial substitution).** Let $\gamma$ be as in Lemma 11.14.1, let $b_1, \dots, b_r$ be a chart datum for $\gamma$, and let $X'_1, \dots, X'_r$ be new variables. Let $\sigma : k[[X]] \to k[[X']]$ be the continuous homomorphism with $\sigma(X_i) = X'^{C_i}$, and let $\gamma'_j = b_j \cdot \gamma$.

1. $\sigma(X^\beta) = X'^{C^{\mathsf{T}}\beta}$. The map $\sigma$ is injective and local, and $\operatorname{supp}\sigma(h) = C^{\mathsf{T}}\operatorname{supp}h$.
2. The entries of $\gamma'$ are positive and linearly independent over $\mathbb{Q}$. For each $h$ we have $\nu_{\gamma'}(\sigma(h)) = \nu_\gamma(h)$, and $\operatorname{lexp}\sigma(h) = C^{\mathsf{T}}\operatorname{lexp}h$ for $h \ne 0$.
3. Let $\varepsilon_j = X'_j\partial_{X'_j}$. Then $\varepsilon_j \circ \sigma = \sigma \circ \sum_ic_{ij}\delta_i$ and $\sigma \circ \delta_i = \sum_jB_{ji}\,\varepsilon_j \circ \sigma$. Each $\varepsilon_j$ maps each ideal $X'^\mu k[[X']]$ into itself.
4. A vector $\delta \in \mathbb{Z}^r$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_r$ if and only if $C^{\mathsf{T}}\delta \in \mathbb{N}^r$. In particular $C^{\mathsf{T}}\eta \in \mathbb{N}^r$ for each $\eta \in \mathbb{N}^r$.
5. If $x_1, \dots, x_r$ are elements of a field and $x'_j = x^{b_j}$, then $x'^{C^{\mathsf{T}}\eta} = x^\eta$ for $\eta \in \mathbb{Z}^r$, and $x_i = x'^{C_i}$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. $\sigma(X^\beta) = \prod_iX'^{\beta_iC_i} = X'^{C^{\mathsf{T}}\beta}$. Each $C_i$ is a nonzero vector of $\mathbb{N}^r$, because $C$ is invertible, so $X'^{C_i} \in (X')$, and $\sigma$ is defined and local. The matrix $C^{\mathsf{T}}$ is invertible, so $\beta \mapsto C^{\mathsf{T}}\beta$ is injective. So $\sigma$ maps the terms of $h$ to terms with distinct exponents, and no two of them cancel. This gives the claim on the support, and it shows that $\sigma$ is injective.

Part 2. The $\gamma'_j$ are positive by the definition of a chart datum, and linearly independent by the proof of Lemma 11.13.5, part 5. For each $\beta$ we have $(C^{\mathsf{T}}\beta) \cdot \gamma' = \sum_j\sum_i\beta_ic_{ij}(b_j \cdot \gamma) = \sum_i\beta_i(\sum_jc_{ij}b_j) \cdot \gamma = \beta \cdot \gamma$, because $\sum_jc_{ij}b_j = e_i$. With part 1 this gives both claims.

Part 3. On a monomial, $\varepsilon_j\sigma(X^\beta) = (C^{\mathsf{T}}\beta)_jX'^{C^{\mathsf{T}}\beta} = \sum_ic_{ij}\beta_i\,\sigma(X^\beta) = \sigma(\sum_ic_{ij}\delta_iX^\beta)$. Both sides are continuous and additive, so the first formula holds. Then $\sum_jB_{ji}\varepsilon_j \circ \sigma = \sigma \circ \sum_{i'}(\sum_jc_{i'j}B_{ji})\delta_{i'} = \sigma \circ \delta_i$, because $CB$ is the identity. The derivation $\varepsilon_j$ multiplies each monomial by an integer, so it preserves the support condition that defines $X'^\mu k[[X']]$.

Part 4. A vector $\delta = \sum_ja_jb_j$ has $\delta = B^{\mathsf{T}}a$, so $a = (B^{\mathsf{T}})^{-1}\delta = C^{\mathsf{T}}\delta$. Each $\eta \in \mathbb{N}^r$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_r$, because each $e_i$ does.

Part 5. $x'^a = \prod_jx^{a_jb_j} = x^{B^{\mathsf{T}}a}$, and $B^{\mathsf{T}}C^{\mathsf{T}} = (CB)^{\mathsf{T}}$ is the identity. For $\eta = e_i$ we get $x_i = x'^{C^{\mathsf{T}}e_i} = x'^{C_i}$. $\square$

### Standard transformations

**Definition 11.14.5 (standard transformation).** Let $(R, x, y, \iota)$ be an arc chart of $(M, \nu) \in \mathcal{C}(n, k)$, the local ring of the affine model $A_1$, with the arc $\varphi$. Let $b_1, \dots, b_r$ be a chart datum for $\gamma$, with $\sigma$ and $\gamma'$ as in Lemma 11.14.4, let $c \in \mathbb{N}^r$, and let $\Phi_1, \dots, \Phi_s \in k[X]$ be polynomials with no constant term such that
$$\sigma(\varphi_l - \Phi_l) \in X'^c(X')\,k[[X']] \quad (1 \le l \le s).$$
The *standard transformation* of these data is
$$x'_j = x^{b_j}, \qquad y'_l = \frac{y_l - \Phi_l(x)}{x'^c}, \qquad A'' = A_1[x'_1, \dots, x'_r, y'_1, \dots, y'_s],$$
with the local ring $R''$ of $A''$ at the center of $\nu$, the set $D'' = \{x'_1, \dots, x'_r\}$ and the series $\psi'_l = \sigma(\varphi_l - \Phi_l)/X'^c \in (X')k[[X']]$.

This statement is not in Lean.

For $c = 0$ and $\Phi_l = 0$ the condition holds, $y'_l = y_l$, and $A''$ is the monomial chart $A'$ of Definition 11.13.4. A standard transformation is a monomial chart in the $x_i$, followed by a translation of each $y_l$ by a polynomial in $x$, and a division by a monomial in $x'$.

**Lemma 11.14.6 (a standard transformation is an arc chart).** In Definition 11.14.5:

1. $A''$ is an affine model of $M/k$ with $A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$, and $R \subseteq R''$. We have $\nu(x'_j) = \gamma'_j$ and $\nu(y'_l) = \nu_{\gamma'}(\sigma(\varphi_l - \Phi_l)) - c \cdot \gamma' > 0$.
2. $R''$ is a regular local ring of dimension $n$ with the regular system of parameters $x'_1, \dots, x'_r, y'_1, \dots, y'_s$.
3. There is a homomorphism $\iota'' : R'' \to k[[X']]$ with $\iota''|_R = \sigma \circ \iota$ such that $(R'', x', y', \iota'')$ is an arc chart of $(M, \nu)$ with the values $\gamma'$ and the arc $\psi'$.
4. Let $T'_l = Y'_l - \psi'_l$ in $\hat R'' = k[[X', Y']]$. The map $\hat R \to \hat R''$ sends $X_i$ to $X'^{C_i}$, $Y_l$ to $\sigma(\Phi_l) + X'^cY'_l$ and $T_l$ to $X'^cT'_l$. So an element $G = \sum_JG_J(X)T^J$ of $\hat R$ maps to
$$\sum_JX'^{|J|c}\,\sigma(G_J)\,T'^J.$$

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. By Lemma 11.14.4, part 5, $\nu(x'_j) = b_j \cdot \gamma = \gamma'_j > 0$. The polynomial $\Phi_l$ has coefficients in $k$, so $\iota(\Phi_l(x)) = \Phi_l(X)$, and $\nu(y_l - \Phi_l(x)) = \nu_\gamma(\varphi_l - \Phi_l) = \nu_{\gamma'}(\sigma(\varphi_l - \Phi_l))$ by Lemma 11.14.4, part 2. The element $y_l - \Phi_l(x)$ is not $0$, because $y_l \notin (x_1, \dots, x_r)R$. Each exponent $\mu$ of $\sigma(\varphi_l - \Phi_l)$ has $\mu - c \in \mathbb{N}^r \setminus \{0\}$, so $\mu \cdot \gamma' > c \cdot \gamma'$. By Lemma 11.14.1, part 1, the least value is attained, so $\nu(y'_l) > 0$. So $A''$ lies in $\mathcal{O}_\nu$. It is generated over $k$ by finitely many elements, it contains $A_1$ and it lies in $M$, so it is an affine model of $M/k$. The center of $\nu$ on $A_1$ is the trace of the center on $A''$, so $R \subseteq R''$.

Part 2. Let $I = (x', y')R''$, and let $\mathfrak{m}''$ be the maximal ideal of $R''$. By part 1, $I \subseteq \mathfrak{m}''$. By Lemma 11.14.4, part 5, $x_i = x'^{C_i} \in I$, because $C_i \ne 0$. The polynomial $\Phi_l$ has no constant term, so $y_l = \Phi_l(x) + x'^cy'_l \in I$. So $\mathfrak{m}_RR'' \subseteq I$. Now the proof of Lemma 11.13.5, part 4, applies with $x'$ and $y'$ in place of $w$ and $u_{r+1}, \dots, u_n$. Each element of $A''$ is an element of $A_1$ plus an element of $I$, the residue field of $R$ is $k$, and so $\mathfrak{m}'' = I$. By Proposition 11.2.5, part 4, $\dim R'' = n$, so $R''$ is regular, and the $n$ generators of $I$ are a regular system of parameters [Mat, Section 14].

Part 3. The map $\rho = \sigma \circ \iota : R \to k[[X']]$ is injective, by Lemma 11.14.3, part 1, and Lemma 11.14.4, part 1. So it extends to an injective homomorphism $\rho_M$ from $M$, the fraction field of $R$, to the fraction field of $k[[X']]$. By Lemma 11.14.1, part 2, $\nu_{\gamma'} \circ \rho_M$ is a valuation of $M$. On $R$ it is $\nu_{\gamma'} \circ \sigma \circ \iota = \nu_\gamma \circ \iota = \nu$. Two valuations of $M$ that agree on $R$ agree on $M$, so $\nu = \nu_{\gamma'} \circ \rho_M$. The rule $\sigma(X^\beta) = X'^{C^{\mathsf{T}}\beta}$ holds for Laurent monomials too, so $\rho_M(x'_j) = X'^{C^{\mathsf{T}}b_j} = X'_j$, because $C^{\mathsf{T}}B^{\mathsf{T}}$ is the identity. Then $\rho_M(y'_l) = \sigma(\varphi_l - \Phi_l)/X'^c = \psi'_l$. So $\rho_M$ maps $A''$ into $k[[X']]$. An element of $A''$ outside the center of $\nu$ has the value $0$, so its image is a unit by Lemma 11.14.1, part 3. So $\rho_M(R'') \subseteq k[[X']]$. Let $\iota''$ be the restriction of $\rho_M$ to $R''$. It sends $x'_j$ to $X'_j$, and $\nu = \nu_{\gamma'} \circ \iota''$ on $R''$. With part 2 and Lemma 11.14.4, part 2, this is an arc chart.

Part 4. The inclusion $R \subseteq R''$ is local, so it extends to a continuous map $\hat R \to \hat R''$. By Lemma 11.14.4, part 5, $x_i = x'^{C_i}$, and $y_l = \Phi_l(x) + x'^cy'_l$. So $X_i \mapsto X'^{C_i}$, a series $G(X)$ maps to $\sigma(G)$, and $Y_l \mapsto \sigma(\Phi_l) + X'^cY'_l$. Then $T_l = Y_l - \varphi_l(X)$ maps to $X'^cY'_l - \sigma(\varphi_l - \Phi_l) = X'^c(Y'_l - \psi'_l) = X'^cT'_l$. The last formula follows, because the map is a continuous homomorphism. $\square$

### The log Jacobian ideal along the arc

**Lemma 11.14.7 (the log Jacobian ideal along the arc).** Let $(R, x, y, \iota)$ be an arc chart of $(M, \nu) \in \mathcal{C}(n, k)$, and let $f \in R$, with the expansion $f = \sum_Jf_J(X)T^J$ of Lemma 11.14.3, part 4. Write $e_l$ for the standard basis of $\mathbb{N}^s$.

1. $f_0 = \iota(f)$, $f_{e_l} = \iota(\partial_{y_l}f)$, and $\iota(x_i\partial_{x_i}f) = \delta_if_0 - \sum_l\delta_i(\varphi_l)\,f_{e_l}$.
2. Let $\delta^T_i$ be the derivation $X_i\partial_{X_i}$ of $k[[X, T]]$ for the coordinates $X, T$, and let $\partial_{T_l}$ be the derivation for these coordinates. Then $J_D(f)\hat R$ is generated by the elements $\delta^T_if$, $1 \le i \le r$, and $\partial_{T_l}f$, $1 \le l \le s$.
3. If $f \notin M^p$, then $\delta_if_0 \ne 0$ for some $i$, or $f_{e_l} \ne 0$ for some $l$.
4. Let $I \subseteq R$ be an ideal and $\alpha \in \mathbb{N}^r$ with $I\hat R = X^\alpha\hat R$. Then $I = x^\alpha R$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 2. By Lemma 11.4.3, part 2, $J_D(f)$ is generated by $x_i\partial_{x_i}f$ and $\partial_{y_l}f$. By Lemma 11.14.3, part 5, these are $X_i\partial_{X_i}f$ and $\partial_{Y_l}f$ in $k[[X, Y]]$, where $\partial_{X_i}$ keeps $Y$ fixed. The chain rule for the change of coordinates $Y = T + \varphi(X)$ gives
$$\partial_{Y_l} = \partial_{T_l}, \qquad X_i\partial_{X_i} = \delta^T_i - \sum_l\delta_i(\varphi_l)\,\partial_{T_l}.$$
Both sides of each formula are continuous derivations, and they agree on $X_j$ and $T_m$. So the two families of generators differ by an invertible matrix over $\hat R$, and they generate the same ideal.

Part 1. Lemma 11.14.3, part 4, gives $f_0 = \hat\iota(f) = \iota(f)$. Setting $T = 0$ commutes with $\delta^T_i$ and takes $\partial_{T_l}f$ to $f_{e_l}$. By part 2, $\iota(\partial_{y_l}f)$ is $\partial_{T_l}f$ at $T = 0$, which is $f_{e_l}$, and $\iota(x_i\partial_{x_i}f)$ is $\delta^T_if - \sum_l\delta_i(\varphi_l)\partial_{T_l}f$ at $T = 0$.

Part 3. Assume that $\delta_if_0 = 0$ and $f_{e_l} = 0$ for each $i$ and $l$. By part 1, $\iota$ maps each generator of $J_D(f)$ to $0$. By Lemma 11.14.3, part 1, $\iota$ is injective, so $J_D(f) = 0$. The fraction field of $R$ is $M$, so Lemma 11.4.3, part 4, gives $f \in M^p$.

Part 4. The ring $\hat R$ is faithfully flat over $R$, so $J\hat R \cap R = J$ for each ideal $J$ of $R$ [Mat, Sections 7 and 8]. So $x^\alpha \in I\hat R \cap R = I$, and $x^\alpha R \subseteq I$. Both ideals have the same extension $X^\alpha\hat R$, so $I = I\hat R \cap R = x^\alpha\hat R \cap R = x^\alpha R$. $\square$

**Lemma 11.14.8 (the choice of a standard transformation).** Let $(R, x, y, \iota)$ be an arc chart of $(M, \nu) \in \mathcal{C}(n, k)$ with the arc $\varphi$. Let $h_1, \dots, h_m \in k[[X]]$ be nonzero, with $\beta_j = \operatorname{lexp}h_j$, and let $\eta \in \mathbb{N}^r$. Let $\Phi_l$ be the sum of the terms of $\varphi_l$ whose exponents have a value at most $\eta \cdot \gamma$. Then there is a chart datum $b_1, \dots, b_r$ for $\gamma$ with the following properties, where $c = C^{\mathsf{T}}\eta$.

1. $c \in \mathbb{N}^r$, and $b$, $c$ and $\Phi$ define a standard transformation.
2. $\sigma(h_j) = X'^{C^{\mathsf{T}}\beta_j}v_j$ with a unit $v_j$ of $k[[X']]$, for each $j$.
3. If $\beta_j \cdot \gamma \le \beta_{j'} \cdot \gamma$, then $C^{\mathsf{T}}\beta_{j'} - C^{\mathsf{T}}\beta_j \in \mathbb{N}^r$.

This statement is not in Lean. The lattice lemma that the proof uses is `Singularity.latticeLemma`.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* By Lemma 11.14.1, part 1, $\Phi_l$ is a polynomial. It has no constant term, because $\varphi_l \in (X)$. Let $E \subseteq \mathbb{Z}^r$ be the finite set of the following vectors:

- $e_1, \dots, e_r$;
- $\mu - \beta_j$, for each $j$ and each minimal element $\mu$ of $\operatorname{supp}h_j$;
- $\mu - \eta$, for each $l$ and each minimal element $\mu$ of $\operatorname{supp}(\varphi_l - \Phi_l)$;
- $\beta_{j'} - \beta_j$, for each pair $j$, $j'$ with $\beta_j \cdot \gamma \le \beta_{j'} \cdot \gamma$.

The set $E$ is finite by Lemma 11.14.1, part 4. Each $\delta \in E$ has $\delta \cdot \gamma \ge 0$. For the second kind, $\beta_j$ is the exponent of least value. For the third kind, $\mu \cdot \gamma > \eta \cdot \gamma$ by the choice of $\Phi_l$. By Lemma 11.14.3, part 2, $\beta \mapsto \beta \cdot \gamma$ is an isomorphism of $\mathbb{Z}^r$ onto the ordered group $\Gamma_M \subseteq \mathbb{R}$. As in the proof of Lemma 11.13.7, the lattice lemma gives a chart datum $b_1, \dots, b_r$ such that each element of $E$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_r$. By Lemma 11.14.4, part 4, $C^{\mathsf{T}}\delta \in \mathbb{N}^r$ for each $\delta \in E$, and for each $\delta \in \mathbb{N}^r$.

Part 1. By Lemma 11.14.4, part 4, $c \in \mathbb{N}^r$. Let $\mu'$ be an exponent of $\varphi_l - \Phi_l$. By Lemma 11.14.1, part 4, it lies above a minimal element $\mu$. Then $C^{\mathsf{T}}\mu' - c = C^{\mathsf{T}}(\mu' - \mu) + C^{\mathsf{T}}(\mu - \eta) \in \mathbb{N}^r$. It is not $0$, because $\mu' \ne \eta$. So each term $X'^{C^{\mathsf{T}}\mu'}$ of $\sigma(\varphi_l - \Phi_l)$ lies in $X'^c(X')$, and so does the series.

Part 2. In the same way, each exponent $\mu'$ of $h_j$ has $C^{\mathsf{T}}\mu' - C^{\mathsf{T}}\beta_j \in \mathbb{N}^r$, and it is $0$ only for $\mu' = \beta_j$. So $\sigma(h_j) = X'^{C^{\mathsf{T}}\beta_j}v_j$, where $v_j$ has the leading coefficient of $h_j$ as its constant term.

Part 3. The vector $\beta_{j'} - \beta_j$ lies in $E$. $\square$

### The statement on an arc chart

**Theorem 11.14.9 (MJ on an arc chart).** Let $(R, x, y, \iota)$ be an arc chart of $(M, \nu) \in \mathcal{C}(n, k)$, the local ring of the affine model $A_1$, and let $f \in R \setminus M^p$. Then there is a standard transformation $A''$, $R''$, $D'' = \{x'_1, \dots, x'_r\}$ of Definition 11.14.5 and $\alpha \in \mathbb{N}^r$ with
$$J_{D''}(f) = x'^\alpha R''.$$
The ring $R''$ is again an arc chart.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Let $f = \sum_Jf_JT^J$ as in Lemma 11.14.7. For a standard transformation, Lemma 11.14.6, part 4, gives $f = \sum_JX'^{|J|c}\sigma(f_J)T'^J$ in $\hat R''$. By Lemma 11.14.6, part 3, $R''$ is an arc chart. So Lemma 11.14.7, part 2, applies to $R''$: the ideal $J_{D''}(f)\hat R''$ is generated by the elements $\varepsilon^{T'}_jf$ and $\partial_{T'_l}f$, where $\varepsilon^{T'}_j = X'_j\partial_{X'_j}$ keeps $T'$ fixed. These derivations act on the coefficients of $T'^J$. By Lemma 11.14.4, part 3,
$$\varepsilon^{T'}_jf = \sum_J\varepsilon_j\big(X'^{|J|c}\sigma(f_J)\big)T'^J, \qquad \text{with the coefficient } \sigma\Big(\sum_ic_{ij}\delta_if_0\Big) \text{ for } J = 0, \qquad \partial_{T'_l}f = \sum_{J_l \ge 1}J_lX'^{|J|c}\sigma(f_J)T'^{J - e_l}.$$
By Lemma 11.14.7, part 3, one of two cases holds. In each case we find $\alpha$ such that all these generators lie in $X'^\alpha\hat R''$ and one of their combinations is $X'^\alpha$ times a unit. Then $J_{D''}(f)\hat R'' = X'^\alpha\hat R''$, and Lemma 11.14.7, part 4, for the arc chart $R''$ gives $J_{D''}(f) = x'^\alpha R''$. A series $u + g$ with a unit $u$ of $k[[X']]$ and $g \in (T')$ is a unit of $k[[X', T']]$. We use this below.

Case 1: $\delta_if_0 \ne 0$ for some $i$. Let $\beta_0$ be the leading exponent of least value among the nonzero $\delta_if_0$, attained at $i = i_0$. Apply Lemma 11.14.8 to the nonzero $\delta_if_0$ and $\eta = \beta_0$, and let $\alpha = c = C^{\mathsf{T}}\beta_0$. By parts 2 and 3 of that lemma, $\sigma(\delta_if_0) \in X'^\alpha k[[X']]$ for each $i$, and $\sigma(\delta_{i_0}f_0) = X'^\alpha v$ with a unit $v$. The terms with $J \ne 0$ in the formulas above lie in $X'^{|J|c}k[[X', T']] \subseteq X'^\alpha k[[X', T']]$, by Lemma 11.14.4, part 3. So all the generators lie in $X'^\alpha\hat R''$. Let $G = \sum_jB_{ji_0}\varepsilon^{T'}_jf$. Its coefficient for $J = 0$ is $\sigma(\sum_i(CB)_{ii_0}\delta_if_0) = \sigma(\delta_{i_0}f_0) = X'^\alpha v$. So $G = X'^\alpha(v + g)$ with $g \in (T')$, and $v + g$ is a unit.

Case 2: $\delta_if_0 = 0$ for each $i$. By Lemma 11.14.7, part 3, some $f_{e_l}$ is not $0$. Let $\beta_1$ be the leading exponent of least value among the nonzero $f_{e_l}$, attained at $l = l_0$. Apply Lemma 11.14.8 to the nonzero $f_{e_l}$ and $\eta = \beta_1$, let $c = C^{\mathsf{T}}\beta_1$, and let $\alpha = 2c$. By parts 2 and 3 of that lemma, $\sigma(f_{e_l}) \in X'^ck[[X']]$ for each $l$, and $\sigma(f_{e_{l_0}}) = X'^cv$ with a unit $v$. In $\varepsilon^{T'}_jf$ the coefficient for $J = 0$ is $\sigma(\sum_ic_{ij}\delta_if_0) = 0$. The terms with $|J| = 1$ are $\varepsilon_j(X'^c\sigma(f_{e_l}))T'_l$, and $X'^c\sigma(f_{e_l}) \in X'^{2c}k[[X']]$. The terms with $|J| \ge 2$ lie in $X'^{2c}k[[X', T']]$. So $\varepsilon^{T'}_jf \in X'^\alpha\hat R''$. In $\partial_{T'_l}f$ the term with $J = e_l$ is $X'^c\sigma(f_{e_l}) \in X'^{2c}k[[X']]$, and the other terms have $|J| \ge 2$. So $\partial_{T'_l}f \in X'^\alpha\hat R''$. For $l = l_0$ the term with $J = e_{l_0}$ is $X'^{2c}v$, so $\partial_{T'_{l_0}}f = X'^\alpha(v + g)$ with $g \in (T')$, and $v + g$ is a unit. $\square$

The new model $A''$ adds both monomials in $x$ and the quotients $y'_l$. The quotients $y'_l$ are not monomials in the parameters of $R$, so $A''$ is not a monomial chart of $R$ in general. Example 11.14.18 shows that the translation by $\Phi_l$ is needed: the monomial chart alone does not make the ideal principal.

**Proposition 11.14.10 (arc charts above each model).** Let $(M, \nu) \in \mathcal{C}(n, k)$, and assume that $(M, \nu)$ has an arc chart. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$. Then $(M, \nu)$ has an arc chart that is the local ring of an affine model $A_1$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Step 1: one element. Let $(R, x, y, \iota)$ be an arc chart, the local ring of the affine model $A_1$ with the center $\mathfrak{q}$, and let $a \in \mathcal{O}_\nu \cap M$. We show that a standard transformation $R''$ of $R$ contains $a$. If $a = 0$ there is nothing to show. Otherwise write $a = g/h$ with nonzero $g, h \in R$. Then $\nu(g) \ge \nu(h)$. Apply Lemma 11.14.8 to $\iota(h)$ and $\iota(g)$ and $\eta = \operatorname{lexp}\iota(h)$. Then $c = C^{\mathsf{T}}\eta$, $\sigma(\iota(h)) = X'^cv$ with a unit $v$, and $\sigma(\iota(g)) \in X'^ck[[X']]$ by part 3 of the lemma, because $\nu(h) \le \nu(g)$. By Lemma 11.14.6, part 4, $h = X'^cv + \sum_{J \ne 0}X'^{|J|c}\sigma(h_J)T'^J$ in $\hat R''$. So $h$ is $X'^c$ times a unit of $\hat R''$. In the same way $g \in X'^c\hat R''$. So $g \in h\hat R'' \cap R'' = hR''$, by the faithful flatness of $\hat R''$ over $R''$ [Mat, Sections 7 and 8]. So $a \in R''$.

Step 2: the model. Let $A''$ be the model of $R''$ with the center $\mathfrak{q}''$, and let $A''' = A''[a]$. Then $A'' \subseteq A''' \subseteq A''_{\mathfrak{q}''} = R''$. By Volume 5, Lemma 1.1.1, the local ring of $A'''$ at the center of $\nu$ is $R''$. So $(R'', x', y', \iota'')$ is an arc chart that is the local ring of $A'''$, and $A_1 \cup \{a\} \subseteq A'''$.

Step 3: induction. Write $A = k[a_1, \dots, a_m]$ with $a_i \in \mathcal{O}_\nu \cap M$. Start with the given arc chart, and apply Steps 1 and 2 to $a_1, \dots, a_m$ in turn. Each model contains the one before, so the last model contains $a_1, \dots, a_m$, and so it contains $A$. $\square$

**Corollary 11.14.11 (MJ from an arc chart).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$.

1. If $(M, \nu)$ has an arc chart, then $\mathrm{MJ}(F, \nu)$ holds for $M$, each affine model $A$ and each $f$ of Definition 11.6.1. The model $A'$ can be a standard transformation of an arc chart, with $D = D''$.
2. If each such $M$ has an arc chart, then $\mathrm{MJ}(F, \nu)$ holds.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. By Proposition 11.14.10 there is an arc chart $R$, the local ring of an affine model $A_1$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$. Then $f \in A \subseteq R$ and $f \notin M^p$. Theorem 11.14.9 gives a standard transformation $A''$ with $A \subseteq A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$, a regular local ring $R''$ (Lemma 11.14.6, part 2), the normal crossings divisor $D''$ of $R''$, and $J_{D''}(f) = x'^\alpha R''$. This is $\mathrm{MJ}$ for $M$, $A$ and $f$ with $A' = A''$. Part 2 follows from part 1. $\square$

### A discrete value group

**Theorem 11.14.12 (MJ for a discrete value group).** Let $n \ge 1$, and let $(F, \nu) \in \mathcal{C}(n, k)$ with $\Gamma_F \cong \mathbb{Z}$. Then $\mathrm{MJ}(F, \nu)$ holds. More exactly, let $M$ be as in Definition 11.6.1, let $R$ be the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$, let $R$ be regular, and let $t \in R$ have the least positive value in $\Gamma_M$. Then $t$ is a member of a regular system of parameters $t, y_1, \dots, y_{n-1}$ of $R$, and $(R, t, y, \iota)$ is an arc chart with $r = 1$, where $\iota$ is the $t$-adic expansion.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on the local uniformization of Proposition 11.9.2, part 2, which is [KK09, Theorem 1.5].

*Proof.* Let $M$ be as in Definition 11.6.1. By Proposition 11.2.5, part 2, $\Gamma_M \cong \mathbb{Z}$. Let $\gamma_1 > 0$ be its generator, and choose $t \in M$ with $\nu(t) = \gamma_1$. By Proposition 11.9.2, part 2, applied to $(M, \nu)$, there is an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$ with $t \in A_1$ whose local ring $R$ at the center of $\nu$ is regular. By Corollary 11.14.11, part 2, it is enough to show that each such $R$ is an arc chart with $x_1 = t$.

The parameter. Let $\mathfrak{m}$ be the maximal ideal of $R$. Each element of $\mathfrak{m}$ has a positive value in $\mathbb{Z}\gamma_1$, so its value is at least $\gamma_1$. So each element of $\mathfrak{m}^2$ has a value at least $2\gamma_1$. Since $\nu(t) = \gamma_1$, $t \in \mathfrak{m} \setminus \mathfrak{m}^2$. So $t$ is a member of a regular system of parameters $t, y_1, \dots, y_{n-1}$ of $R$.

The expansion. Let $g \in R$. We choose $c_0, c_1, \dots \in k$ by induction, such that $G_j = \sum_{i < j}c_it^i$ satisfies $\nu(g - G_j) \ge j\gamma_1$. For $j = 0$ this holds, because $g \in \mathcal{O}_\nu$. If it holds for $j$, then $(g - G_j)/t^j \in \mathcal{O}_\nu$, and the residue field is $k$. So there is $c_j \in k$ with $\nu((g - G_j)/t^j - c_j) > 0$. The value is then at least $\gamma_1$, so $\nu(g - G_{j+1}) \ge (j + 1)\gamma_1$. The element $c_j$ is unique, because $\nu((c_j - c'_j)t^j) \ge (j + 1)\gamma_1$ forces $c_j = c'_j$. Let $\iota(g) = \sum_ic_iX^i \in k[[X]]$.

The map $\iota$ is a homomorphism of $k$-algebras. For a sum, the sum of the truncations satisfies the condition, so uniqueness gives additivity. For a product, $gh - G_jH_j = g(h - H_j) + H_j(g - G_j)$ has a value at least $j\gamma_1$, and the terms of $G_jH_j$ of degree at least $j$ have a value at least $j\gamma_1$. So the truncation of $\iota(g)\iota(h)$ below degree $j$ satisfies the condition for $gh$. Clearly $\iota(c) = c$ for $c \in k$, and $\iota(t) = X$.

The valuation. Let $g \ne 0$. If $\iota(g) = 0$, then $\nu(g) \ge j\gamma_1$ for each $j$, which is impossible, because $\nu(g)$ is a real number. Let $j$ be the order of $\iota(g)$. Then $\nu(g - c_jt^j) \ge (j + 1)\gamma_1$ and $\nu(c_jt^j) = j\gamma_1$, so $\nu(g) = j\gamma_1 = \nu_{\gamma_1}(\iota(g))$. So $(R, t, y, \iota)$ is an arc chart with $r = 1$. $\square$

**Corollary 11.14.13 (the new cases).**

1. $\mathrm{MJ}(F, \nu)$ holds for each pair $(F, \nu) \in \mathcal{C}(3, k)$ with $\Gamma_F \cong \mathbb{Z}$. These pairs have $s = 2$. This is a part of Problem 11.13.13.
2. For each $n \ge 4$, $\mathrm{MJ}(F, \nu)$ holds for each pair of the cell 5 with $\Gamma_F \cong \mathbb{Z}$.
3. With Proposition 11.6.3 and Theorems 11.11.9 and 11.13.8, $\mathrm{MJ}(F, \nu)$ is now proved for each pair of $\mathcal{C}(3, k)$ except the pairs with $s = 1$, and the pairs with $s = 2$ whose value group is not finitely generated.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. A pair of $\mathcal{C}(3, k)$ with $\Gamma_F \cong \mathbb{Z}$ has $\operatorname{rr}\Gamma_F = 1$, so $s = 2$. Theorem 11.14.12 applies. Part 2. Theorem 11.14.12 applies for each $n$. Part 3. Theorem 11.13.8 covers $s = 0$. A pair with $s = 2$ has $\operatorname{rr}\Gamma_F = 1$. Then $\Gamma_F$ is isomorphic to a subgroup of $\mathbb{Q}$, and it is isomorphic to $\mathbb{Z}$ if and only if it is finitely generated. Part 1 covers this case. $\square$

This gives no new case of local uniformization or of Target T7. These are known when $\Gamma \cong \mathbb{Z}$ (Proposition 11.9.2). For $n = 3$ local uniformization is known for each pair [CP08], [CP09]. The new content is the statement $\mathrm{MJ}$ for these pairs. Local uniformization enters the proof of Theorem 11.14.12 only to find one regular ring that contains $t$. After that, Theorem 11.14.9 makes the log Jacobian ideal a monomial by one explicit standard transformation.

### Rational arc pairs and the open cases

**Proposition 11.14.14 (rational arc pairs).** Let $r \ge 1$ and $s \ge 0$, let $\gamma \in \mathbb{R}^r$ be as in Lemma 11.14.1, and let $\varphi_1, \dots, \varphi_s \in (X)k[[X]]$ be algebraically independent over the field $k(X_1, \dots, X_r)$. Let $F = k(x_1, \dots, x_r, z_1, \dots, z_s)$ be a rational function field, and let $\nu(g) = \nu_\gamma(g(X, \varphi))$ for $g \in F$. Then $(F, \nu) \in \mathcal{C}(r + s, k)$ with the transcendence defect $s$ and $\Gamma_F = \sum_i\mathbb{Z}\gamma_i$. The ring $R = k[x, z]_{(x, z)}$ with $\iota(g) = g(X, \varphi)$ is an arc chart. So $\mathrm{MJ}(F, \nu)$ holds for $M = F$, for each $A$ and each $f$ of Definition 11.6.1.

We call $(F, \nu)$ a *rational arc pair*.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The elements $X_1, \dots, X_r, \varphi_1, \dots, \varphi_s$ of the fraction field $L$ of $k[[X]]$ are algebraically independent over $k$. So $x \mapsto X$, $z \mapsto \varphi$ defines an injective homomorphism $F \to L$, and by Lemma 11.14.1, part 2, $\nu$ is a valuation of $F/k$. Its values lie in $\sum_i\mathbb{Z}\gamma_i$, and they contain each $\gamma_i = \nu(x_i)$. So $\Gamma_F = \sum_i\mathbb{Z}\gamma_i$, the rank is one and $\operatorname{rr}\Gamma_F = r$. The residue field is $k$: let $g, h \in k[x, z]$ with $\nu(g) = \nu(h)$. The images have the same leading exponent $\beta$, by Lemma 11.14.1, part 1. Let $a \in k^\times$ be the quotient of their leading coefficients. Then the image of $g - ah$ has no term with the exponent $\beta$, and its other exponents have a value larger than $\beta \cdot \gamma$. So $\nu(g/h - a) > 0$. So $(F, \nu) \in \mathcal{C}(r + s, k)$ with the transcendence defect $r + s - r = s$.

The elements $x_i$ and $z_l$ have positive values, because $\varphi_l \in (X)$ and $\varphi_l \ne 0$. So the center of $\nu$ on $k[x, z]$ contains the maximal ideal $(x, z)$, and it is equal to it. The ring $R$ is regular with the regular system of parameters $x, z$. An element of $k[x, z]$ outside $(x, z)$ has a nonzero constant term, so its image is a unit of $k[[X]]$. So $\iota$ maps $R$ into $k[[X]]$, $\iota(x_i) = X_i$, and $\nu = \nu_\gamma \circ \iota$ on $R$ by the definition of $\nu$. So $(R, x, z, \iota)$ is an arc chart. Corollary 11.14.11, part 1, gives the last claim. $\square$

A rational arc pair with $r = 1$ has $\Gamma_F \cong \mathbb{Z}$, so Theorem 11.14.12 gives all of $\mathrm{MJ}(F, \nu)$ (Exercise 4). For $r \ge 2$ we know an arc chart only for $M = F$. A subfield $M$ of finite index has the value group $\Gamma_M \cong \mathbb{Z}^r$, but we do not know how to build an arc chart for it.

**Problem 11.14.15 (arc charts for $s \ge 1$).** Let $(M, \nu) \in \mathcal{C}(n, k)$ with $s \ge 1$ and a finitely generated value group. Show that $(M, \nu)$ has an arc chart.

Status: false in general. Theorem 11.15.7 and Corollary 11.15.8 give, for each $n \ge 3$, a pair with $s = 1$ and $\Gamma \cong \mathbb{Z}^{n-1}$ that has no arc chart. By Corollary 11.15.4 a pair with an arc chart is in the complete case. Problem 11.15.10 asks the question for the pairs in the complete case, and Theorem 11.16.10 answers it in the negative. This statement is not in Lean.

By Corollary 11.14.11, a positive answer would give $\mathrm{MJ}(F, \nu)$ for each pair with $s \ge 1$ and a finitely generated value group. For $n = 3$ it would give $\mathrm{MJ}$ for the pairs with $s = 1$ and $\Gamma \cong \mathbb{Z}^2$, and for $n \ge 4$ it would give $\mathrm{MJ}$ in the cell 3. Section 11.15 shows that this route is closed for the pairs outside the complete case. If $\Gamma_M$ is not finitely generated, then $(M, \nu)$ has no arc chart by Lemma 11.14.3, part 2. So the method of this section does not reach the cell 4, the pairs of $\mathcal{C}(3, k)$ with $s = 1$ and a value group that is not finitely generated, or the pairs with $s = 2$ and a value group that is not discrete. For these Problems 11.13.12 and 11.13.13 stay open.

**Problem 11.14.16 (MJ for rational arc pairs).** Let $(F, \nu)$ be a rational arc pair with $r \ge 2$ and $s \ge 1$. Prove $\mathrm{MJ}(F, \nu)$, that is, $\mathrm{MJ}$ for each subfield $M$ of finite index.

Status: open in this handbook. Proposition 11.14.14 proves the case $M = F$, and Proposition 11.15.9 proves the case of the subfields $k(x_1^{q_1}, \dots, x_r^{q_r}, z_1^{q'_1}, \dots, z_s^{q'_s})$ with $q_i \le q'_l$, for example $M = F^q$. Corollary 11.16.8 proves the case of the subfields with $\Gamma_M = \Gamma_F$. Problem 11.16.12 asks for the rest. This statement is not in Lean.

### Worked examples

**Example 11.14.17 (a discrete value group, $n = 3$, $s = 2$).** Let $p$ be odd. As in Example 11.9.10, choose $u, v \in t^pk[[t^p]]$ that are algebraically independent over $k(t)$. If we add $t^p$ to $u$, they stay independent, so we can assume $u = \sum_{i \ge 1}c_it^{pi}$ with $c_1 \ne 0$. Write $v = \sum_{i \ge 1}d_it^{pi}$. Let $F = k(t, u, v) \subseteq k((t))$ with the $t$-adic valuation. Then $\Gamma_F = \mathbb{Z}$ and $F\nu = k$, so $(F, \nu) \in \mathcal{C}(3, k)$ with $r = 1$ and $s = 2$. Let $A = k[t, u, v]$, $R = k[t, u, v]_{(t, u, v)}$, $D = \{t\}$ and $f = u^2 + t^pv$. The elements $t, u, v$ are a transcendence basis of $F$, and $df = 2u\,du + t^p\,dv \ne 0$, so $f \notin F^p$. By Lemma 11.4.3, part 2,
$$J_D(f) = (t\partial_tf, \partial_uf, \partial_vf) = (pt^pv, 2u, t^p) = (u, t^p)R,$$
because $pt^pv = 0$ and $2$ is a unit. The elements $u$ and $t^p$ have no common prime factor in the factorial ring $R$, and the ideal is proper, so it is not principal.

The ring $R$ is an arc chart with $x_1 = t$, $y = (u, v)$, and $\iota$ the inclusion into $k[[t]] = k[[X]]$. The arc is $\varphi = (u(X), v(X))$. We have $f_0 = u(X)^2 + X^pv(X) \in k[[X^p]]$, so $\delta_1f_0 = 0$, and we are in Case 2 of the proof of Theorem 11.14.9. The coefficients $f_{e_1} = 2u(X)$ and $f_{e_2} = X^p$ have the leading exponent $p$, so $\beta_1 = p$. For $r = 1$ the only chart datum is $b_1 = 1$, so $\sigma$ is the identity and $c = p$. The terms of value at most $p$ give $\Phi_1 = c_1X^p$ and $\Phi_2 = d_1X^p$, and $u - c_1X^p \in X^{2p}k[[X]]$. The standard transformation is
$$y'_1 = \frac{u - c_1t^p}{t^p}, \qquad y'_2 = \frac{v - d_1t^p}{t^p}, \qquad A'' = k[t, y'_1, y'_2],$$
because $u = t^p(c_1 + y'_1)$ and $v = t^p(d_1 + y'_2)$. The center is $(t, y'_1, y'_2)$. In $R''$,
$$f = t^{2p}\big((c_1 + y'_1)^2 + d_1 + y'_2\big).$$
The second factor lies in $k[y'_1, y'_2]$, so $t\partial_tf = 2pf = 0$. Then $\partial_{y'_1}f = 2t^{2p}(c_1 + y'_1)$ and $\partial_{y'_2}f = t^{2p}$, and $c_1 + y'_1$ is a unit. So $J_{D''}(f) = t^{2p}R''$ with $D'' = \{t\}$, and $\alpha = 2c = 2p$, as the proof predicts. The element $f$ lies in $k[[t^p]]$. As in Example 11.9.10, the truncations of its $p$-th root in $k((t))$ give $\delta(f) = \infty$, so the step $F(f^{1/p})/F$ is in case D.

This statement is not in Lean.

**Example 11.14.18 (a rational arc pair, $n = 3$, $s = 1$).** Let $p \ge 5$. Choose $g \in k[[X]]$ with $g(0) = 1$ that is transcendental over $k(X)$. It exists, because $k((X))$ has an infinite transcendence degree over $k(X)$ (Example 11.2.11). We use two variables $X, Y$, with $\gamma = (1, \sqrt{2})$, and the arc
$$\varphi = Y^2 + X^3 + X^6g(X) \in k[[X, Y]].$$
It is transcendental over $k(X, Y)$. Indeed, in the field $k((X))((Y))$ the element $Y$ is transcendental over $k((X))$, so $k(X, g, Y)$ has the transcendence degree 3 over $k$, and $g$ is transcendental over $k(X, Y)$. Then $\varphi$ is transcendental over $k(X, Y)$, because $g = (\varphi - Y^2 - X^3)/X^6$. Let $F = k(x, y, z)$ with $\nu(h) = \nu_\gamma(h(X, Y, \varphi))$. By Proposition 11.14.14, $(F, \nu) \in \mathcal{C}(3, k)$ with $s = 1$ and $\Gamma_F = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, and $R = k[x, y, z]_{(x, y, z)}$ is an arc chart. The values are $\nu(z) = 2\sqrt{2}$, $\nu(z - y^2) = 3$ and $\nu(z - y^2 - x^3) = 6$.

Let $A = k[x, y, z]$, $D = \{x, y\}$ and $f = z^2 - y^4$. Then $\partial_zf = 2z \ne 0$, so $f \notin F^p$. By Lemma 11.4.3, part 2, $J_D(f) = (x\partial_xf, y\partial_yf, \partial_zf) = (0, -4y^4, 2z) = (y^4, z)R$. It is not principal, as in Example 11.14.17.

Along the arc,
$$f_0 = \varphi^2 - Y^4 = (X^3 + X^6g)(2Y^2 + X^3 + X^6g) = 2X^3Y^2 + 2X^6gY^2 + X^6 + 2X^9g + X^{12}g^2.$$
Its exponents are $(3, 2)$, $(6, 0)$ and exponents above these two. The leading exponent of $\delta_1f_0$ and of $\delta_2f_0$ is $\beta_0 = (3, 2)$, with the value $3 + 2\sqrt{2}$ and the coefficients $6$ and $4$. So we are in Case 1. The minimal exponents give the vector $(6, 0) - (3, 2) = (3, -2)$, with the value $3 - 2\sqrt{2} > 0$. The terms of $\varphi$ of value at most $3 + 2\sqrt{2}$ give $\Phi = Y^2 + X^3$. The minimal exponent of $\varphi - \Phi = X^6g$ is $(6, 0)$, and it gives the same vector $(3, -2)$. The chart datum
$$b_1 = (3, -2), \qquad b_2 = (-1, 1)$$
has the determinant $1$ and the values $3 - 2\sqrt{2}$ and $\sqrt{2} - 1$, both positive. We have $e_1 = b_1 + 2b_2$ and $e_2 = b_1 + 3b_2$, so $C$ has the rows $(1, 2)$ and $(1, 3)$. So $x'_1 = x^3/y^2$ and $x'_2 = y/x$, with $x = x'_1x'^2_2$ and $y = x'_1x'^3_2$. Then $c = C^{\mathsf{T}}(3, 2) = (5, 12)$, $x'^c = x^3y^2$, and
$$y' = \frac{z - y^2 - x^3}{x^3y^2}, \qquad A'' = k[x, y, z][x'_1, x'_2, y'].$$
The condition of Definition 11.14.5 holds: $\sigma(X^{6+i}) = X'^{(6+i, 12+2i)}$, and $(6 + i, 12 + 2i) - (5, 12) = (1 + i, 2i)$ is a nonzero element of $\mathbb{N}^2$. We have $z - y^2 = x^3(1 + y^2y')$ and $z + y^2 = 2y^2 + x^3 + x^3y^2y'$. So in $R''$
$$f = x^3y^2\,(1 + y^2y')\,(2 + x'_1 + x^3y').$$
Let $U = (1 + y^2y')(2 + x'_1 + x^3y')$. It is a unit with the residue $2$. The log derivation $\varepsilon_2 = x'_2\partial_{x'_2}$ gives $\varepsilon_2f = x'^c(12U + \varepsilon_2U)$, and $\varepsilon_2U \in \mathfrak{m}''$, because $y^2$ and $x^3$ are monomials in $x'_1, x'_2$. Since $p \ge 5$, $12U + \varepsilon_2U$ is a unit. The other generators $\varepsilon_1f = x'^c(5U + \varepsilon_1U)$ and $\partial_{y'}f = x'^c\partial_{y'}U$ lie in $x'^cR''$. So
$$J_{D''}(f) = x^3y^2R'' = x'^5_1x'^{12}_2R'',$$
with $\alpha = c = (5, 12)$, as the proof predicts. Without the translation by $\Phi$, the monomial chart $R'$ of $k[x'_1, x'_2, z]$ with $D' = \{x'_1, x'_2\}$ gives $J_{D'}(f) = J_D(f)R' = (x'^4_1x'^{12}_2, z)R'$ by Lemma 11.13.6. It is not principal, because $z$ is a parameter of $R'$ and does not divide $x'^4_1x'^{12}_2$. The same is true for each chart datum: $y^4$ is a monomial in $x'_1, x'_2$, and $z$ is a parameter of each monomial chart.

This statement is not in Lean.

### Exercises

1. In Example 11.14.18, let $a = (z - y^2)/x^3$. Show that $a \in \mathcal{O}_\nu$ with the residue $1$, and that $a = 1 + y^2y'$ lies in $R''$. Hint: $\nu(z - y^2 - x^3) = 6 > 3$.
2. Show that for $r = 1$ the only chart datum is $b_1 = 1$, so that $\sigma$ is the identity. In Example 11.14.17 with $p = 2$, show that $J_D(f) = t^2R$ is already principal. Hint: a basis of $\mathbb{Z}$ is $\pm 1$, and $b_1 \cdot \gamma > 0$. For $p = 2$ we have $\partial_uf = 2u = 0$.
3. Let $R$ be a monomial ring of Definition 11.13.1 with a monomial system $u_1, \dots, u_n$. Show that $(R, u, \emptyset, \iota)$ is an arc chart with $r = n$, where $\iota : R \to \hat R = k[[X_1, \dots, X_n]]$ is the completion map. Hint: use Lemma 11.13.3, part 4. The series $\iota(g)$ and the polynomial $P$ agree modulo $(X)^N$, and the exponents of degree at least $N$ have values larger than $\nu(g)$.
4. Let $(F, \nu)$ be a rational arc pair with $r = 1$. Show that $\Gamma_F \cong \mathbb{Z}$, and conclude that $\mathrm{MJ}(F, \nu)$ holds for each subfield of finite index. Compare with Proposition 11.14.14, which gives only $M = F$. Hint: Theorem 11.14.12.

### What this section does not prove

- It does not prove $\mathrm{MJ}(3, k)$. For $n = 3$ the pairs with $s = 1$, and the pairs with $s = 2$ and a value group that is not finitely generated, stay open (Problem 11.13.13).
- It does not prove $\mathrm{MJ}(n, k)$ for any $n \ge 4$. It proves $\mathrm{MJ}$ in the part of the cell 5 with $\Gamma \cong \mathbb{Z}$. In the cells 3 and 4, and in the rest of the cell 5, $\mathrm{MJ}$ stays open (Problems 11.13.12 and 11.6.5).
- It does not prove that arc charts exist when $s \ge 1$ and the value group is finitely generated (Problem 11.14.15). Section 11.15 shows that they do not exist in general (Corollary 11.15.8). It does not prove $\mathrm{MJ}(F, \nu)$ for the rational arc pairs with $r \ge 2$ and $s \ge 1$, only $\mathrm{MJ}$ for $M = F$ (Problem 11.14.16).
- It gives no new case of local uniformization or of Target T7. These are known when $\Gamma \cong \mathbb{Z}$ (Proposition 11.9.2).
- It does not show that the standard transformations arise by blow-ups in regular centers, or by the permitted blow-ups of Proposition 11.11.12. It does not solve Problem 11.11.14.
- It does not prove [KK09, Theorem 1.5] or the structure theorem of Cohen. It uses them.

### Status

- Definitions 11.14.2 and 11.14.5 are definitions of this section.
- Lemmas 11.14.1, 11.14.3 and 11.14.4 are proved here in full. They are elementary, and we do not claim that they are new.
- Lemmas 11.14.6, 11.14.7 and 11.14.8, Theorem 11.14.9, Proposition 11.14.10, Corollary 11.14.11, Theorem 11.14.12, Corollary 11.14.13 and Proposition 11.14.14 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof. Theorem 11.14.12 rests on [KK09, Theorem 1.5] through Proposition 11.9.2, part 2.
- Theorem 11.14.12 proves Problem 11.6.5 for the pairs with $\Gamma \cong \mathbb{Z}$, in each dimension. Corollary 11.14.13 proves a part of Problem 11.13.13.
- Problem 11.14.16 is open in this handbook. Problem 11.14.15 is false in general, by Corollary 11.15.8, and its corrected form is Problem 11.15.10, which Theorem 11.16.10 answers in the negative.
- Examples 11.14.17 and 11.14.18 are elementary computations, checked by hand.
- A referee check of this section read each proof, both examples and the solutions of the exercises again. It found no mathematical error. It made three small additions to the examples: the term $pt^pv = 0$ in Example 11.14.17, the transcendence of $\varphi$ in Example 11.14.18, and the remark that no monomial chart alone makes $J(f)$ principal there. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. The lattice lemma is in Lean as `Singularity.latticeLemma`.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, through Proposition 11.9.2, part 2, in Theorem 11.14.12.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 29, the structure theorem of Cohen for a complete regular local ring, in Lemma 11.14.3. Sections 7 and 8, the faithful flatness of the completion, in Lemma 11.14.7 and Proposition 11.14.10. Section 14, regular systems of parameters, in Lemma 11.14.6.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3 is known, and it does not give $\mathrm{MJ}(3, k)$.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned with [CP08].
- The standard transformations of Definition 11.14.5 combine the toric charts of Section 11.13 with a translation of the other coordinates along a formal arc. The polynomial $\Phi_l$ approximates $y_l$ to the order that the next step needs. For $\Gamma \cong \mathbb{Z}$ the arc is the $t$-adic expansion. This matches Proposition 11.9.2, part 1: $k[t]$ is dense in $\mathcal{O}_\nu$.
