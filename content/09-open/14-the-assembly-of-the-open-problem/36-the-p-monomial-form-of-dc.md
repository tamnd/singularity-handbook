---
title: "The $p$-monomial form of the differential of $c$"
nodes: [SG0000001E]
sources: [KR23, Cut15]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The $p$-monomial form of the differential of $c$

Section 14.32 reduced the condition (Par) at one regular local ring $R$ to a condition on the forms $\theta\,dc$ with $\theta \in V$ (Theorem 14.32.4). This section turns that criterion into a statement about one $1$-form. We call a form $p$-monomial at $R$ if it is a unit times a $p$-th power times a form that is part of a basis of $\Omega_{R/k}$. We ask three questions. Is (Par) for a finite set $Z$ the same as a $p$-monomial form of $dc$ on some uniformizing model for $Z$? Does the literature give a model on which $dc$ is monomial in the sense of Cutkosky? Does a deeply ramified field, where $\rho = 0$, satisfy (Par)? We find the following.

1. The exact equivalence. (Par) holds at $R$ if and only if $dc'$ is $p$-monomial at $R$ for some generator $c'$ of $F^p(c)$ over $F^p$, and if and only if $\theta\,dc$ is $p$-monomial at $R$ for some $\theta \in V$. If $dc$ itself is $p$-monomial at $R$, then (Par) holds at $R$. For $p = 2$ the two conditions are equivalent. So (Par) for $Z$ is equivalent to a $p$-monomial form of $dc'$ for some generator $c'$ on some uniformizing model for $Z$, and for $p = 2$ we may take $c' = c$ (Theorem 14.36.3).
2. The normal form. Let $dc = u\,x^\beta \sum_i a_i\,dx_i/x_i$ in a regular system of parameters, with a unit $u$, and let $T$ be the set of the indices with $a_i$ a unit. Then the exponents and the residues satisfy $\beta_i\bar a_j = \beta_j\bar a_i$. The form $dc$ is $p$-monomial if and only if $T = \{j\}$ and $\beta_j \equiv 1 \pmod p$, and (Par) fails at $R$ if $T$ has two or more elements (Proposition 14.36.4). For a monomial $c = v\,x^\alpha$ this refines Proposition 14.31.2: (Par) holds if exactly one $\alpha_j$ is prime to $p$, and $dc$ is $p$-monomial if in addition $\alpha_j \equiv 1 \pmod p$ (Corollary 14.36.5).
3. For $p \ge 3$ the gap is real at a fixed ring. In an example in dimension $2$ with $p = 3$, (Par) holds at the first two rings of the quadratic sequence and $dc$ is not $p$-monomial there, (Par) fails at the next two rings, and $dc$ is $p$-monomial at the fifth ring (Example 14.36.6). Whether (Par) for $Z$ always gives a model for $Z$ on which $dc$ itself is $p$-monomial is open for $p \ge 3$ (Question 14.36.7). For the pair of Theorem 14.27.4 the answer is yes (Remark 14.36.12 and Section 14.37).
4. The literature. Cutkosky defines monomial maps for finite separable extensions [Cut15, Definition 1.1]. Read for the purely inseparable extension $F^p(c) \subseteq F$, they translate into the monomial test: for a monomial map from a regular local ring of $F^p(c)$ to $R$, one of the parameters lies in $F^p(c) \setminus F^p$, and Proposition 14.31.2 applies to it (Proposition 14.36.8). We know no theorem that gives such a model, or a model on which $dc$ is $p$-monomial, for the pairs of $\mathcal{K}_3(k)$. The vanishing theorems for Kähler differentials of deeply ramified fields in [CK23] concern Galois extensions. For the purely inseparable extension $F^\natural/F$ the module $\Omega_{\mathcal{O}_{F^\natural}|\mathcal{O}_F}$ is never $0$ (Proposition 14.36.9).
5. The deeply ramified case. If $F$ is deeply ramified, then $\rho = 0$, the move is of type (D), and $dc = dh$ for elements $h \in F$ of arbitrarily large value. The converse is false: the pair of Theorem 14.27.4 has $\rho = 0$ and a move of type (D), and it is not deeply ramified (Section 14.37). This gives nothing at a fixed ring: whether $h$ is a regular parameter depends only on $dc$, and the order of $h$ does not drop along a dominating ring (Theorem 14.36.10). The precise obstruction is the following. One needs a uniformizing model for $Z$ on which the content of $dc$ is a $p$-th power times a unit and the primitive part of $dc$ does not vanish at the center (Remark 14.36.11). Example 14.32.6 is a ramified move in dimension $2$ for which $\theta\,dc$ is $p$-monomial for no $\theta \in V \setminus \{0\}$ on any model for $Z$. There the condition on the primitive part fails, not the condition on the content.

So the answer is the following. The equivalence asked for holds in the form of part 1, with a generator $c'$ of $F^p(c)$ in place of $c$, and it holds with $c$ itself for $p = 2$. The normal form of part 2 gives the exact conditions on the exponents modulo $p$ and on the residues, and it explains the gap with Proposition 14.31.2. We could not prove (Par) in the deeply ramified case, and we found no example in that case where $dc$ has no $p$-monomial form. Deep ramification gives the case (D), $\rho = 0$ and the density of $F^p$ in $F$, and we could not use any of them to control the one condition on $dc$ at a fixed ring. Part 1 of Question 14.26.18 stays open, and no case of kernel K3 is proved.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$. We keep the setting of Sections 14.30, 14.31 and 14.32. So $(F, \nu) \in \mathcal{K}_3(k)$, $(E, t)$ is a dependent step of the degree $p$, $c \in E$, $\eta^p = c$, $\eta \notin F$, $F^\natural = F(\eta)$, and $F^p(c) = F^p \oplus F^pc \oplus \cdots \oplus F^pc^{p-1}$. We put $V = F^p + F^pc + \cdots + F^pc^{p-2}$, as in Section 14.32. A *regular local ring of $F$*, its maximal ideal $\mathfrak{m}_R$, a regular system of parameters $x_1, \dots, x_4$, the derivations $\partial_{x_i}$, and the phrase *(Par) holds at $R$* are as in the setting of Section 14.31. The cases (D), (N) and (R) are those of Lemma 14.32.1, and $\rho$ is as in Section 14.33.

For a regular local ring $R$ of $F$ we write $\Omega_R = \Omega_{R/k}$. It is free with the basis $dx_1, \dots, dx_4$, and it lies in $\Omega_{F/k}$. For $\beta \in \mathbb{Z}^4$ we write $x^\beta = x_1^{\beta_1} \cdots x_4^{\beta_4}$, and $e_i$ is the $i$-th unit vector. For a subset $T \subseteq \{1, \dots, 4\}$ we put $x_T = \prod_{i \in T} x_i$ and $e_T = \sum_{i \in T} e_i$. For $a \in R$ we write $\bar a$ for its class in $R/\mathfrak{m}_R = k$, and for $b \in \mathbb{Z}$ we write $\bar b$ for its class in $\mathbb{F}_p \subseteq k$.

Each nonzero $\omega \in \Omega_{F/k}$ has a *content*. By the first paragraph of the proof of Corollary 14.32.5, we can write $\omega = g\,\omega_0$ with $g \in F^\times$ and $\omega_0 = \sum_i h_i\,dx_i$, where $h_1, \dots, h_4 \in R$ have no common prime factor. The class of $g$ modulo $R^\times$ and the form $\omega_0$ up to a unit do not depend on the choice. We call $g$ the content and $\omega_0$ the primitive part of $\omega$. The proof of Corollary 14.32.5 shows, for each $q \in F$: $q\,\omega_0 \in \Omega_R \setminus \mathfrak{m}_R\Omega_R$ if and only if $q \in R^\times$ and $\omega_0 \notin \mathfrak{m}_R\Omega_R$. We use this fact as (C).

### The exact form of the equivalence

**Definition 14.36.1 ($p$-monomial forms).** Let $R$ be a regular local ring of $F$. A form $\omega \in \Omega_{F/k}$ is *$p$-monomial at $R$* if
$$\omega = u\,\mu^p\,\omega_1, \qquad u \in R^\times, \quad \mu \in F^\times, \quad \omega_1 \in \Omega_R \setminus \mathfrak{m}_R\Omega_R.$$
By the lemma of Nakayama, an element of the free module $\Omega_R$ is part of a basis if and only if it does not lie in $\mathfrak{m}_R\Omega_R$. So $\omega_1$ is part of a basis of $\Omega_R$. Let $A$ be a uniformizing model of $\nu$ with the local ring $R$ at the center of $\nu$. We say that $\omega$ *is $p$-monomial on $A$* if it is $p$-monomial at $R$.

The unit $u$ can be absorbed into $\omega_1$. So $\omega$ is $p$-monomial at $R$ if and only if $\omega \in \mu^p(\Omega_R \setminus \mathfrak{m}_R\Omega_R)$ for some $\mu \in F^\times$.

**Lemma 14.36.2 ($p$-monomial forms and the content).** Let $R$ be a regular local ring of $F$, and let $\omega \ne 0$ have the content $g$ and the primitive part $\omega_0$.

1. $\omega$ is $p$-monomial at $R$ if and only if $\omega_0 \notin \mathfrak{m}_R\Omega_R$ and $g \in \mu^pR^\times$ for some $\mu \in F^\times$.
2. If $\omega$ is $p$-monomial at $R$ and $q \in F^\times$ lies in $\mu^pR^\times$ for some $\mu \in F^\times$, then $q\,\omega$ is $p$-monomial at $R$.
3. Let $\gamma \in \mathbb{Z}^4$. Then $x^\gamma \in \mu^pR^\times$ for some $\mu \in F^\times$ if and only if $p$ divides each $\gamma_i$.

Status: proved here, given Corollary 14.32.5 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* (1) The form $\omega$ is $p$-monomial if and only if $\mu^{-p}\omega = (g/\mu^p)\,\omega_0$ lies in $\Omega_R \setminus \mathfrak{m}_R\Omega_R$ for some $\mu$. By (C) this holds if and only if $g/\mu^p \in R^\times$ and $\omega_0 \notin \mathfrak{m}_R\Omega_R$.

(2) If $\omega = u\mu_1^p\omega_1$ and $q = w\mu^p$ with $u, w \in R^\times$, then $q\,\omega = (wu)(\mu\mu_1)^p\omega_1$.

(3) If $p$ divides each $\gamma_i$, take $\mu = x^{\gamma/p}$. Conversely, let $x^\gamma = \mu^pw$ with $w \in R^\times$. The ring $R$ is a unique factorization domain, and the $x_i$ are pairwise non-associate prime elements (the setting of Section 14.31). Let $\operatorname{ord}_i$ be the valuation of $F$ given by the prime $x_i$. Then $\operatorname{ord}_i(x_l) = 0$ for $l \ne i$ and $\operatorname{ord}_i(w) = 0$, so $\gamma_i = \operatorname{ord}_i(x^\gamma) = p\operatorname{ord}_i(\mu)$. $\square$

**Theorem 14.36.3 (the exact equivalence).** Let $R$ be a regular local ring of $F$.

1. The following are equivalent. (a) (Par) holds at $R$. (b) $dy$ is $p$-monomial at $R$ for some $y \in F^p(c) \setminus F^p$. (c) $\theta\,dc$ is $p$-monomial at $R$ for some $\theta \in V \setminus \{0\}$. (d) $dc'$ is $p$-monomial at $R$ for some $c' \in F$ with $F^p(c') = F^p(c)$.
2. $dc$ is $p$-monomial at $R$ if and only if there are $f \in F$ and $\mu \in F^\times$ with $(c - f^p)/\mu^p \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$. If $dc$ is $p$-monomial at $R$, then (Par) holds at $R$.
3. If $p = 2$, then (Par) holds at $R$ if and only if $dc$ is $p$-monomial at $R$.
4. Let $Z \subseteq \mathcal{O}$ be finite. Then (Par) holds for $Z$ if and only if there are a uniformizing model $A$ of $\nu$ for $Z$ and $c' \in F$ with $F^p(c') = F^p(c)$ such that $dc'$ is $p$-monomial on $A$. If $dc$ is $p$-monomial on some uniformizing model for $Z$, then (Par) holds for $Z$. If $p = 2$, then (Par) holds for $Z$ if and only if $dc$ is $p$-monomial on some uniformizing model for $Z$.

Status: proved here, given Theorem 14.32.4, Corollaries 14.31.3 and 14.32.5, Lemma 14.31.1 and Lemma 14.36.2.

Lean: not in Lean.

*Proof.* (1) Assume (a), with $z \in F^p(c) \setminus F^p$ and $z \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$. By Lemma 14.31.1, $dz \in \Omega_R \setminus \mathfrak{m}_R\Omega_R$. So $dz$ is $p$-monomial with $u = \mu = 1$, and (b) holds. Assume (b), with $dy = u\mu^p\omega_1$. Put $y' = y/\mu^p$. Then $y' \in F^p(c)$, because $\mu^p \in F^p$, and $y' \notin F^p$, because $y \notin F^p$. We have $dy' = \mu^{-p}dy = u\,\omega_1 \in \Omega_R \setminus \mathfrak{m}_R\Omega_R$, since $d(\mu^{-p}) = 0$. Theorem 14.32.4, part 3, gives (a). By Theorem 14.32.4, part 2, the forms $dy$ with $y \in F^p(c) \setminus F^p$ are exactly the forms $\theta\,dc$ with $\theta \in V \setminus \{0\}$. So (b) and (c) are equivalent. By the setting of Section 14.31, an element $c' \in F$ has $F^p(c') = F^p(c)$ if and only if $c' \in F^p(c) \setminus F^p$. So (b) and (d) are the same statement.

(2) By Lemma 14.36.2, part 1, $dc$ is $p$-monomial at $R$ if and only if $\omega_0 \notin \mathfrak{m}_R\Omega_R$ and $g/\mu^p \in R^\times$ for some $\mu$, where $g$ and $\omega_0$ are the content and the primitive part of $dc$. By Corollary 14.32.5, part 2, this holds if and only if some $(c - f^p)/\mu^p$ lies in $\mathfrak{m}_R \setminus \mathfrak{m}_R^2$. The second claim is (c) of part 1 with $\theta = 1 \in F^p \subseteq V$.

(3) For $p = 2$ we have $V = F^2$. If $\theta = f^2 \ne 0$ and $\theta\,dc$ is $2$-monomial, then $dc = f^{-2}\theta\,dc$ is $2$-monomial by Lemma 14.36.2, part 2. So (c) of part 1 says that $dc$ is $2$-monomial.

(4) If (Par) holds for $Z$ with the model $A$, then (Par) holds at the local ring of $A$ at the center of $\nu$, and part 1 gives $c'$. Conversely, if $dc'$ is $p$-monomial on $A$, then part 1 gives (Par) at the local ring $R$ of $A$, with some $z \in R$. As in the proof of Corollary 14.31.3, $A[z]$ is a uniformizing model for $Z$ with the same local ring $R$, and $z$ is a parameter as in (Par). The last two claims follow from parts 2 and 3. $\square$

So the equivalence "(Par) for $Z$ if and only if $dc$ is $p$-monomial on some uniformizing model for $Z$" holds for $p = 2$. For $p \ge 3$ the direction from right to left holds. The direction from left to right holds with some generator $c'$ of $F^p(c)$ in place of $c$. With $c$ itself it fails at a fixed ring (Example 14.36.6), and at the level of models it is Question 14.36.7.

### The normal form in monomial coordinates

**Proposition 14.36.4 (the normal form).** Let $R$ be a regular local ring of $F$ with a regular system of parameters $x_1, \dots, x_4$. Let $y \in F$, and assume that
$$dy = u\,x^\beta\,\sigma, \qquad \sigma = \sum_{i=1}^4 a_i\,\frac{dx_i}{x_i},$$
with $u \in R^\times$, $\beta \in \mathbb{Z}^4$ and $a_i \in R$, where each $a_i$ lies in $R^\times$ or in $x_iR$. Let $T = \{i : a_i \in R^\times\}$, and assume $T \ne \emptyset$.

1. (Residues.) In $k$ we have $\bar\beta_i\,\bar a_j = \bar\beta_j\,\bar a_i$ for all $i, j$. So $p$ divides $\beta_i$ for each $i \notin T$. Either $p$ divides each $\beta_i$, or $p$ divides no $\beta_i$ with $i \in T$ and there is $\lambda \in k^\times$ with $\bar a_i = \lambda\bar\beta_i$ for each $i \in T$.
2. (Content.) The form $\omega_0 = x_T\,\sigma$ lies in $\Omega_R$, and it is the primitive part of $dy$. The content of $dy$ is $u\,x^{\beta - e_T}$. We have $\omega_0 \notin \mathfrak{m}_R\Omega_R$ if and only if $T$ has one element.
3. ($p$-monomial forms.) $dy$ is $p$-monomial at $R$ if and only if $T = \{j\}$ for some $j$ and $\beta \equiv e_j \pmod p$. By part 1 this holds if and only if $T = \{j\}$ and $\beta_j \equiv 1 \pmod p$.
4. ((Par) at $R$.) Let $y = c$. If $T$ has two or more elements, then (Par) does not hold at $R$. If $T = \{j\}$, then (Par) holds at $R$ if and only if $\theta\,x^{\beta - e_j} \in R^\times$ for some $\theta \in V$.

Status: proved here, given Lemma 14.36.2, Corollary 14.32.5, Lemma 4.4.1 and the de Rham complex of $F$ over $k$.

Lean: not in Lean.

*Proof.* (1) The exterior derivative of the de Rham complex of $F$ over $k$ satisfies $d \circ d = 0$ and $d(f\omega) = df \wedge \omega + f\,d\omega$. The module $\Omega^2_{F/k}$ has the basis $dx_i \wedge dx_l$ with $i < l$, because $dx_1, \dots, dx_4$ is a basis of $\Omega_{F/k}$. Put $\kappa = du/u + \sum_l \beta_l\,dx_l/x_l$, so that $d(u\,x^\beta) = u\,x^\beta\kappa$. From $d(dy) = 0$ we get $u\,x^\beta(\kappa \wedge \sigma + d\sigma) = 0$, so $\kappa \wedge \sigma + d\sigma = 0$. Fix $i < j$, and multiply the coefficient at $dx_i \wedge dx_j$ by $x_ix_j$. With $du = \sum_l \partial_{x_l}(u)\,dx_l$, the form $\kappa \wedge \sigma$ gives
$$\beta_ia_j - \beta_ja_i + \frac{x_i\,\partial_{x_i}(u)}{u}\,a_j - \frac{x_j\,\partial_{x_j}(u)}{u}\,a_i.$$
We have $d\sigma = \sum_l d(a_l/x_l) \wedge dx_l$ and $\partial_{x_i}(1/x_j) = 0$ for $i \ne j$, so $d\sigma$ gives $x_i\,\partial_{x_i}(a_j) - x_j\,\partial_{x_j}(a_i)$. All terms except $\beta_ia_j - \beta_ja_i$ lie in $\mathfrak{m}_R$, because $a_l, \partial_{x_m}(a_l), \partial_{x_m}(u) \in R$ and $u \in R^\times$. So $\bar\beta_i\bar a_j = \bar\beta_j\bar a_i$. For $i \notin T$ we have $\bar a_i = 0$, because $a_i \in x_iR \subseteq \mathfrak{m}_R$. Choose $j \in T$. Then $\bar a_j \ne 0$, and $\bar\beta_i\bar a_j = \bar\beta_j\bar a_i = 0$ gives $\bar\beta_i = 0$. If $\bar\beta_i \ne 0$ for some $i \in T$, put $\lambda = \bar a_i/\bar\beta_i \in k^\times$. For $j \in T$ we get $\bar a_j = \lambda\bar\beta_j$, and $\bar\beta_j \ne 0$ because $\bar a_j \ne 0$.

(2) We have
$$\omega_0 = x_T\,\sigma = \sum_{i \in T} a_i\,\frac{x_T}{x_i}\,dx_i + \sum_{i \notin T} x_T\,\frac{a_i}{x_i}\,dx_i,$$
and all coefficients lie in $R$, because $a_i/x_i \in R$ for $i \notin T$. If $T = \{j\}$, the coefficient at $dx_j$ is the unit $a_j$, so the coefficients have no common prime factor and $\omega_0 \notin \mathfrak{m}_R\Omega_R$. Let $T$ have two or more elements, and let $\pi$ be a prime factor of all coefficients. For $i \in T$ the element $a_i$ is a unit, so $\pi$ divides $x_T/x_i$. Fix $i_0 \in T$. Then $\pi$ divides $x_T/x_{i_0}$, so $\pi$ is associate to some $x_l$ with $l \in T$. But $\pi$ also divides $x_T/x_l$, which is a product of primes that are not associate to $x_l$. This is false. So $\omega_0$ is primitive. Each coefficient lies in $\mathfrak{m}_R$: for $i \in T$ the element $x_T/x_i$ is a product of at least one $x_l$, and for $i \notin T$ the coefficient is a multiple of $x_T$. So $\omega_0 \in \mathfrak{m}_R\Omega_R$. In both cases $dy = u\,x^\beta x_T^{-1}\omega_0 = u\,x^{\beta - e_T}\omega_0$, so the content is $u\,x^{\beta - e_T}$.

(3) By Lemma 14.36.2, part 1, and part 2, $dy$ is $p$-monomial if and only if $T = \{j\}$ and $x^{\beta - e_j} \in \mu^pR^\times$ for some $\mu$. By Lemma 14.36.2, part 3, the second condition says that $\beta \equiv e_j \pmod p$. By part 1, $\beta_i \equiv 0 \pmod p$ for each $i \ne j$ in any case.

(4) This is Corollary 14.32.5, part 1, with the content and the primitive part of part 2. $\square$

The form $\sigma$ is a logarithmic form with poles along the divisors $x_i = 0$. Part 1 says that the residue vector $(\bar a_i)$ of $\sigma$ is proportional to the exponent vector $\bar\beta$ modulo $p$, whenever $\bar\beta \ne 0$. This is the closedness of $dy$, read at the closed point. Not every exact form has a normal form: the content must be a unit times a monomial, and the primitive part must be $x_T$ times a logarithmic form. Also a $p$-monomial form $u\mu^p\omega_1$ has a normal form in the given coordinates only if $\mu$ is a unit times a monomial in them. Definition 14.36.1 does not depend on coordinates, and Proposition 14.36.4 does.

**Corollary 14.36.5 (the monomial case).** Let $R$ be a regular local ring of $F$ with a regular system of parameters $x_1, \dots, x_4$. Let $c = v\,x^\alpha$ with $v \in R^\times$ and $\alpha \in \mathbb{Z}^4$, and let $S = \{i : p \nmid \alpha_i\}$ be the set of Proposition 14.31.2. Assume $S \ne \emptyset$.

1. $dc$ has the normal form of Proposition 14.36.4 with $u = v$, $\beta = \alpha$, $a_i = \alpha_i + x_i\,\partial_{x_i}(v)/v$ and $T = S$. Its residues are $\bar a_i = \bar\alpha_i$, so $\lambda = 1$.
2. (Par) holds at $R$ if and only if $S$ has one element. This is Proposition 14.31.2, parts 1 and 2.
3. $dc$ is $p$-monomial at $R$ if and only if $S = \{j\}$ and $\alpha_j \equiv 1 \pmod p$.
4. Let $S = \{j\}$ with $\alpha_j \not\equiv 1 \pmod p$, which needs $p \ge 3$. Let $b \in \{2, \dots, p - 1\}$ with $b\alpha_j \equiv 1 \pmod p$. Then $\theta = b\,c^{b-1} \in V$, and $\theta\,dc = d(c^b)$ is $p$-monomial at $R$, while $dc$ is not.

Status: proved here, given Proposition 14.36.4 and Proposition 14.31.2.

Lean: not in Lean.

*Proof.* (1) We have $dc = c\,(dv/v + \sum_i \alpha_i\,dx_i/x_i)$ and $dv = \sum_i \partial_{x_i}(v)\,dx_i$, so $dc = v\,x^\alpha\sum_i a_i\,dx_i/x_i$ with the given $a_i$. For $i \in S$ the element $\alpha_i$ is a unit of $k$ and $x_i\partial_{x_i}(v)/v \in \mathfrak{m}_R$, so $a_i \in R^\times$. For $i \notin S$ we have $\alpha_i = 0$ in $k$, so $a_i = x_i\,\partial_{x_i}(v)/v \in x_iR$. So $T = S$, and $\bar a_i = \bar\alpha_i$ for each $i$.

(2) If $S = \{j\}$, part 1 of Proposition 14.31.2 applies to $x = c$. If $S$ has two or more elements, part 2 applies, or part 4 of Proposition 14.36.4.

(3) This is Proposition 14.36.4, part 3, with $\beta = \alpha$.

(4) Such $b$ exists because $\alpha_j$ is a unit modulo $p$ different from $1$. We have $c^{b-1} \in F^pc^{b-1} \subseteq V$, because $1 \le b - 1 \le p - 2$, and $d(c^b) = b\,c^{b-1}dc$. The element $c^b = v^bx^{b\alpha}$ is again monomial, with the same set $S = \{j\}$ and $b\alpha_j \equiv 1 \pmod p$. Part 3 for $c^b$ in place of $c$ shows that $d(c^b)$ is $p$-monomial. The proof of part 3 does not use that $c$ generates the step, only Proposition 14.36.4, parts 1 to 3, which hold for each $y \in F$. $\square$

So the gap between Proposition 14.31.2 and a $p$-monomial form of $dc$ is exactly the case $S = \{j\}$ with $\alpha_j \not\equiv 0, 1 \pmod p$. It is empty for $p = 2$. The element $z = v^bx_j$ of Proposition 14.31.2, part 1, is the parameter that the $p$-monomial form $d(c^b)$ gives through Theorem 14.32.4, part 3.

### An example with $p = 3$

**Example 14.36.6 (the gap at a fixed ring).** Let $k$ be algebraically closed of characteristic $3$, let $F_0 = k(X_1, X_2)$, and let $\nu$ be the monomial valuation with $\nu(X_1) = 1$ and $\nu(X_2) = \phi = (1 + \sqrt 5)/2$, as in Example 14.32.6. Put $c = X_1^2$, $\eta = c^{1/3}$ and $Z = \{X_1, X_2\}$. Let $e_m$ and $R_m = k[e_m, e_{m+1}]_{(e_m, e_{m+1})}$ be as in Example 14.32.6, part 2, and let $\Phi_{-1} = 1$, $\Phi_0 = 0$, $\Phi_{n+1} = \Phi_n + \Phi_{n-1}$ be the Fibonacci numbers. We read the definitions of this section in dimension $2$.

1. $c \notin F_0^3$, and $\nu(\eta) = 2/3 \notin \mathbb{Z} + \mathbb{Z}\phi$. So $F_0(\eta)/F_0$ is purely inseparable of degree $3$ and ramified.
2. In $R_m$ we have $c = e_m^{2\Phi_m}e_{m+1}^{2\Phi_{m-1}}$ for each $m \ge 0$.
3. (Par) holds at $R_m$ if and only if $m \equiv 0$ or $1 \pmod 4$. The form $dc$ is $3$-monomial at $R_m$ if and only if $m \equiv 4$ or $5 \pmod 8$.
4. At $R_0$ and $R_1$, (Par) holds and $dc$ is not $3$-monomial. There $d(c^2) = X_1^3\,dX_1$ is $3$-monomial, and $X_1 = c^2/X_1^3$ is a regular parameter in $F_0^3(c) \setminus F_0^3$.
5. $A = k[e_4, e_5]$ is a uniformizing model of $\nu$ for $Z$ with the local ring $R_4$, and $dc = (e_4^2e_5)^3\,de_5$ on it. So (Par) holds for $Z$, and $dc$ is $3$-monomial on a model for $Z$.

Status: proved here, given Example 14.32.6, Corollary 14.36.5 and Proposition 14.31.2, read in dimension $2$ (Remark 14.31.8).

Lean: not in Lean.

*Proof.* (1) If $X_1^2 = f^3$ with $f \in F_0$, then $f \in k[X_1, X_2]$ by normality, and unique factorization gives $3 \mid 2$. This is false. If $2/3 = i + j\phi$ with $i, j \in \mathbb{Z}$, then $3i = 2$, because $1$ and $\phi$ are linearly independent over $\mathbb{Q}$. This is false.

(2) We show $e_1 = e_m^{\Phi_m}e_{m+1}^{\Phi_{m-1}}$ in $R_m$ by induction. For $m = 0$ it reads $e_1 = e_0^0e_1^1$. If it holds for $m$, then $e_m = e_{m+1}e_{m+2}$ gives $e_1 = e_{m+1}^{\Phi_m + \Phi_{m-1}}e_{m+2}^{\Phi_m} = e_{m+1}^{\Phi_{m+1}}e_{m+2}^{\Phi_m}$. Square it, because $c = X_1^2 = e_1^2$.

(3) The exponents of part 2 are monomial exponents in the regular system $e_m, e_{m+1}$, with the unit $1$. Modulo $3$ the numbers $\Phi_{-1}, \Phi_0, \Phi_1, \dots$ are $1, 0, 1, 1, 2, 0, 2, 2, 1, 0, \dots$, with the period $8$. So the pair $(2\Phi_m, 2\Phi_{m-1})$ modulo $3$ is, for $m = 0, 1, \dots, 7$,
$$(0, 2),\ (2, 0),\ (2, 2),\ (1, 2),\ (0, 1),\ (1, 0),\ (1, 1),\ (2, 1),$$
and then it repeats. Corollary 14.36.5 applies in dimension $2$ with the same proof. (Par) holds if and only if exactly one entry is nonzero, that is, for $m \equiv 0, 1, 4, 5 \pmod 8$. The form $dc$ is $3$-monomial if and only if one entry is $1$ and the other is $0$, that is, for $m \equiv 4, 5 \pmod 8$.

(4) At $R_0$ and $R_1$ the pair is $(0, 2)$ or $(2, 0)$. Corollary 14.36.5, part 4, applies with $b = 2$. Directly, $d(c^2) = d(X_1^4) = 4X_1^3\,dX_1 = X_1^3\,dX_1$ in characteristic $3$, and $X_1 = e_1$ is a regular parameter of $R_0$ and of $R_1$.

(5) By part 2, $c = e_4^6e_5^4$ in $R_4$. In characteristic $3$, $dc = 6e_4^5e_5^4\,de_4 + 4e_4^6e_5^3\,de_5 = e_4^6e_5^3\,de_5$. Each $e_l$ with $l \le 4$ is a monomial in $e_4$ and $e_5$ with nonnegative exponents, by $e_l = e_{l+1}e_{l+2}$. So $X_1 = e_1$ and $X_2 = e_0$ lie in $A$. The ring $A$ is a polynomial ring in two variables, so it is regular, it lies in $\mathcal{O}$ because $\nu(e_4), \nu(e_5) > 0$, and its local ring at the center $(e_4, e_5)$ of $\nu$ is $R_4$. The element $e_5 = c/(e_4^2e_5)^3$ lies in $F_0^3(c) \setminus F_0^3$ and is a regular parameter of $R_4$. $\square$

The example shows two things. At $R_0$ and $R_1$ the condition (Par) holds and $dc$ is not $3$-monomial, so the equivalence fails at a fixed ring for $p = 3$. The condition (Par) at $R$ is not stable under blowing up: it holds at $R_1$ and fails at $R_2$, which dominates $R_1$. So (Par) for $Z$ asks for one good model, and a model that dominates a good model can be bad. Theorem 14.30.5 does not change this. It shows that (Par) for $Z$ and (Stab) for $Z$ are equivalent, and each of them asks for one model only.

**Question 14.36.7 (a fixed generator).** Let $p \ge 3$ and let $Z \subseteq \mathcal{O}$ be finite. Assume that (Par) holds for $Z$. Is there a uniformizing model of $\nu$ for $Z$ on which $dc$ itself is $p$-monomial?

Status: open in general. Theorem 14.36.3, part 4, answers it for $p = 2$. For the pair of Theorem 14.27.4, which lies in the setting, the answer is yes for each $p$ and each $Z$, with the status of Theorem 3.48.7 (Remark 14.36.12). Section 14.37 gives an explicit model for the sets $Z$ in a fixed polynomial ring, with no use of Theorem 3.48.7, and a model in the setting where (Par) holds and $dc$ is not $p$-monomial. In Example 14.36.6, which lies outside the setting, the answer is yes for $Z = \{X_1, X_2\}$, after more blow-ups than (Par) needs. For the pairs of the classes of Question 14.26.18 it is open.

### Monomial maps and the literature

Cutkosky defines a monomial map of regular local rings [Cut15, Definition 1.1] for an extension $R \to S$ of excellent local rings whose fraction fields form a finite separable extension [Cut15, Section 1.1]. The extension $F^p(c) \subseteq F$ is purely inseparable, so it lies outside his setting. We use only the formula of the definition, in the following form. Let $R' \to S$ be an inclusion of regular local rings of the same dimension $n$, essentially of finite type over $k$, with $S$ dominating $R'$. It is *monomial* if there are regular systems of parameters $x'_1, \dots, x'_n$ of $R'$ and $x_1, \dots, x_n$ of $S$, units $\delta_1, \dots, \delta_n$ of $S$ and a matrix $(A_{il})$ of natural numbers with nonzero determinant such that $x'_i = \delta_i\prod_l x_l^{A_{il}}$ for each $i$. A local monomialization along a valuation is a commutative square of sequences of monoidal transforms that ends in a monomial map [Cut15, Definition 1.2]. The notion applies to maps, and the natural map attached to $dc$ is the extension $F^p(c) \subseteq F$ of degree $p^3$.

**Proposition 14.36.8 (monomial maps from $F^p(c)$).** Let $R$ be a regular local ring of $F$ with a regular system of parameters $x_1, \dots, x_4$. Let $R' \subseteq R$ be a regular local ring, essentially of finite type over $k$, with the fraction field $F^p(c)$, such that $R$ dominates $R'$ and $R' \to R$ is monomial in the sense of the formula of [Cut15, Definition 1.1], read as above, with $x'_i = \delta_i\,x^{A_i}$, where $A_i$ is the $i$-th row of the matrix.

1. Some $x'_i$ lies in $F^p(c) \setminus F^p$.
2. For such an $i$ let $S_i = \{l : p \nmid A_{il}\}$. If $S_i$ has one element, then (Par) holds at $R$. If $S_i$ has two or more elements, then (Par) does not hold at $R$. If $S_i = \{j\}$ and $A_{ij} \equiv 1 \pmod p$, then $dx'_i$ is $p$-monomial at $R$.

Status: proved here, given Lemma 4.4.1, Proposition 14.31.2 and Corollary 14.36.5.

Lean: not in Lean.

*Proof.* (1) The field $k$ is perfect, so $k = k^p \subseteq F^p$. The field $K = F^p(c)$ is $F^p[X]/(X^p - c)$, and the derivative $d/dX$ preserves the ideal $(X^p - c)$, because $(X^p - c)' = 0$. So there is a derivation $D$ of $K$ with $D(F^p) = 0$ and $D(c) = 1$. It is a $k$-derivation. The ring $R'$ is dominated by $\nu$ through $R$, so its residue field lies between $k$ and $k$, and it has the dimension $4$ by the dimension formula. Lemma 4.4.1, with $\tau = 0$, shows that $\Omega_{R'/k}$ is free with the basis $dx'_1, \dots, dx'_4$, so these form a basis of $\Omega_{K/k}$. By the universal property of $\Omega_{K/k}$, $D(g) = \sum_i \partial_{x'_i}(g)\,D(x'_i)$ for each $g \in K$. If each $x'_i$ lay in $F^p$, then $D = 0$, which contradicts $D(c) = 1$.

(2) The element $x'_i \in F^p(c) \setminus F^p$ is a unit of $R$ times a monomial in $x_1, \dots, x_4$, and $S_i$ is the set $S$ of Proposition 14.31.2 for it. Parts 1 and 2 of that proposition give the first two claims. The third is Corollary 14.36.5, part 3, for $x'_i$ in place of $c$, which uses only Proposition 14.36.4, parts 1 to 3. $\square$

So a monomial map in the sense of Cutkosky from a regular local ring of $F^p(c)$ decides (Par) at $R$ through one row of its matrix, unless that row is $0$ modulo $p$. Its existence on a model for $Z$ is a local monomialization of the purely inseparable extension $F^p(c) \subseteq F$ of degree $p^3$ along $\nu$. Section 1 of [Cut15] recalls that local monomialization exists for algebraic function fields over a field of characteristic $0$. Theorem 1.4 of [Cut15] gives a counterexample to local and weak local monomialization in positive characteristic, and [Cut15, Section 1] notes that the defect is $2$ in that example. All these results concern finite separable extensions. We know no theorem for purely inseparable extensions, and no theorem that gives a model for $Z$ on which $dc$ is $p$-monomial, or on which the content of $dc$ is a unit times a monomial, for the pairs of $\mathcal{K}_3(k)$. To make the content a monomial on a model for $Z$ needs a part of M($F$), as in Remark 14.31.7, and for a pair of K3.a or K3.b this is open.

Cutkosky and Kuhlmann [CK23] study the module $\Omega_{\mathcal{O}_L|\mathcal{O}_K}$ for algebraic extensions of valued fields. Their Theorem 1.2 quotes the theorem of Gabber and Ramero: $\Omega_{\mathcal{O}_{K^{\mathrm{sep}}}|\mathcal{O}_K} = 0$ if and only if $K$ satisfies (DRvg) and (DRvr). Their Theorem 1.3 says that, in residue characteristic $p$ (with $p$-th roots of unity in characteristic $0$), $K$ is deeply ramified if and only if $\Omega_{\mathcal{O}_L|\mathcal{O}_K} = 0$ for all unibranched Galois extensions $L/K$ of degree $p$. Their Theorem 1.4 says that for a deeply ramified $K$ each Galois defect extension of degree $p$ has $\Omega_{\mathcal{O}_L|\mathcal{O}_K} = 0$. All three statements concern separable extensions. The next proposition shows that the step $F^\natural/F$ behaves in the opposite way.

**Proposition 14.36.9 (the inseparable step has differentials).** Let $K$ be a field of characteristic $p$ with a valuation ring $\mathcal{O}_K$, let $a \in K \setminus K^p$, let $L = K(a^{1/p})$, and let $\mathcal{O}_L$ be a valuation ring of $L$ that lies over $\mathcal{O}_K$. Then $\Omega_{\mathcal{O}_L|\mathcal{O}_K} \otimes_{\mathcal{O}_L} L \cong \Omega_{L|K}$ is a vector space of dimension $1$ over $L$. In particular $\Omega_{\mathcal{O}_{F^\natural}|\mathcal{O}}$ is not $0$, whether $F$ is deeply ramified or not.

Status: proved here, elementary.

Lean: not in Lean.

*Proof.* Kähler differentials commute with localization: for a multiplicative set $U$ of $\mathcal{O}_L$ we have $U^{-1}\Omega_{\mathcal{O}_L|\mathcal{O}_K} = \Omega_{U^{-1}\mathcal{O}_L|\mathcal{O}_K}$, and $\Omega_{B|A} = \Omega_{B|U'^{-1}A}$ if the elements of a multiplicative set $U' \subseteq A$ are units in $B$. Take $U = \mathcal{O}_L \setminus \{0\}$ and $U' = \mathcal{O}_K \setminus \{0\}$. Then $\Omega_{\mathcal{O}_L|\mathcal{O}_K} \otimes L = \Omega_{L|\mathcal{O}_K} = \Omega_{L|K}$. Now $L = K[X]/(X^p - a)$, and $d(X^p - a) = pX^{p-1}dX = 0$. So $\Omega_{L|K} = L\,dX$ is free of rank $1$. Apply this to $K = F$, $a = c$ and $L = F^\natural$. $\square$

### The deeply ramified case

**Theorem 14.36.10 (the deeply ramified case).** Assume that $F$ is deeply ramified in the sense of [KR23].

1. $\rho = 0$, and the move is of type (D).
2. For each real number $\Lambda$ there is $h \in F$ with $\nu(h) > \Lambda$ and $dh = dc$. For $h \in F$ we have $dh = dc$ if and only if $h = c - f^p$ with $f \in F$. So the case (D) holds if and only if $dc$ is the differential of elements of arbitrarily large value.
3. Let $R$ be a regular local ring of $F$, and let $h \in \mathfrak{m}_R$ with $dh = dc$. Then $h$ is a regular parameter of $R$ if and only if $dc \notin \mathfrak{m}_R\Omega_R$, and this does not depend on $\nu(h)$. If $h \in \mathfrak{m}_R^2$ and $R'$ is a regular local ring of $F$ that dominates $R$, then $h \in \mathfrak{m}_{R'}^2$.
4. (Par) holds for $Z$ if and only if the condition of Theorem 14.36.3, part 4, holds. This criterion does not use the hypothesis on $F$.

Status: proved here, given Corollary 14.35.15, Lemma 14.32.1, Proposition 14.32.2, Theorem 14.32.4, Lemma 14.31.1, Theorem 14.36.3 and [KR23, Theorem 1.2, part 3].

Lean: not in Lean.

*Proof.* (1) By Corollary 14.35.15, part 4, $\rho \ge 1$ implies that $F$ is not deeply ramified. So $\rho = 0$. By [KR23, Theorem 1.2, part 3], the completion $\hat F$ of $F$ is perfect. Take $\hat F$ inside a completion of $\Omega_F$, as in the proof of Corollary 14.35.15, part 2. Then $\hat F$ contains the $p$-th root $\eta$ of $c$. So $\eta$ is a limit of elements of $F$, the set $\nu(\eta - F)$ is unbounded, and the case (D) holds (Lemma 14.32.1 and Proposition 14.32.2).

(2) By Proposition 14.32.2, (b), there is $f \in F$ with $\nu(\eta - f) > \Lambda/p$. Put $h = c - f^p = (\eta - f)^p$. Then $\nu(h) > \Lambda$, and $dh = dc$ because $d(f^p) = 0$. Conversely, if $dh = dc$, then $d(c - h) = 0$, and $c - h \in F^p$ by Theorem 14.32.4, part 1. If $dc$ is the differential of elements $h = c - f^p$ of arbitrarily large value, then $\nu(\eta - f) = \nu(h)/p$ is unbounded, which is the case (D).

(3) By Lemma 14.31.1, $h \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$ if and only if $dh \notin \mathfrak{m}_R\Omega_R$, and $dh = dc$. For the second claim, $R \subseteq R'$ and $\mathfrak{m}_R = \mathfrak{m}_{R'} \cap R \subseteq \mathfrak{m}_{R'}$, so $\mathfrak{m}_R^2 \subseteq \mathfrak{m}_{R'}^2$.

(4) Theorem 14.36.3, part 4, does not use the hypothesis on $F$. $\square$

The theorem does not say that deep ramification is the same as the case (D) with $\rho = 0$. By [KR23, Theorem 1.2, part 3], $F$ is deeply ramified if and only if $F^p$ is dense in $F$. This is a condition on each element of $F$, and the case (D) is the same condition for the one element $c$. The pair of Theorem 14.27.4 has $\rho = 0$ and a move of type (D), and it is not deeply ramified (Section 14.37). So parts 1 and 2 do not use all of the hypothesis. We could not use the density of $F^p$ in $F$ for the condition on $dc$ at a fixed ring.

Part 3 is the reason why density does not help, as Corollary 14.32.5 already noted. An element $h = c - f^p$ of large value that lies in $R$ is a regular parameter of $R$ exactly when $dc$ does not vanish at the closed point of $R$. If $h$ fails at $R$, then it fails at each ring that dominates $R$. A parameter on a finer model must be a new element, such as $(c - f^p)/\mu^p$ with $\mu \notin R^\times$, and then Theorem 14.36.3, part 2, applies to it.

**Remark 14.36.11 (the precise obstruction).** Let $p = 2$. The criterion below uses no hypothesis on the move, so it holds in the deeply ramified case. By Theorem 14.36.3, part 4, and Lemma 14.36.2, part 1, (Par) holds for $Z$ if and only if there is a uniformizing model for $Z$, with the local ring $R$ at the center of $\nu$, such that the content $g$ of $dc$ at $R$ lies in $F^{\times 2}R^\times$ and the primitive part $\omega_0$ of $dc$ at $R$ does not lie in $\mathfrak{m}_R\Omega_R$. Along a ring $R'$ that dominates $R$, the form $\omega_0$ stays in $\mathfrak{m}_{R'}\Omega_{R'}$ if it lies in $\mathfrak{m}_R\Omega_R$, because $\Omega_R \subseteq \Omega_{R'}$ and $\mathfrak{m}_R \subseteq \mathfrak{m}_{R'}$. So the zero of $\omega_0$ can disappear only into the content: at $R'$ we have $\omega_0 = g'\omega_0'$ with $g' \in R'$, the new content is $gg'$, and one needs $gg' \in F^{\times 2}R'^\times$ and $\omega_0' \notin \mathfrak{m}_{R'}\Omega_{R'}$. This is a local uniformization of the pair $(\nu, dc)$ with a parity condition on the content. For $p \ge 3$ the same holds with $dc$ replaced by $\theta\,dc$ for some $\theta \in V$. The data of a deeply ramified field (the case (D), $\rho = 0$, a perfect completion) are values and limits, and they say nothing about the content of $dc$ at a ring. Example 14.32.6 is ramified and of dimension $2$, and there $p = 5$. The local ring of each uniformizing model for $Z$ is some $R_m$ (Example 14.32.6, part 4). At each $R_m$ the element $c$ is a monomial with two exponents prime to $5$. So by Corollary 14.36.5, part 1, and Proposition 14.36.4, part 2, read in dimension $2$, the primitive part of $dc$ lies in $\mathfrak{m}_{R_m}\Omega_{R_m}$. It is the condition on the primitive part that fails on every model for $Z$, not the condition on the content. By Theorem 14.36.3, part 1, read in dimension $2$, $\theta\,dc$ is $p$-monomial on no uniformizing model for $Z$, for each $\theta \in V \setminus \{0\}$. We know no example of this kind with a move of type (D), and no deeply ramified example in either direction. The pair of Theorem 14.27.4 has a move of type (D) and $\rho = 0$, $dc$ is $p$-monomial on a model for each $Z$ (Remark 14.36.12), and it is not deeply ramified (Section 14.37).

**Remark 14.36.12 (the named case).** In the pair of Theorem 14.27.4, for each finite $Z$ Theorem 14.31.6, part 3, gives a uniformizing model for $Z$ with the regular parameter $x = (c - c_1^p)/\mu^p$. By Theorem 14.36.3, part 2, $dc = \mu^p\,dx$ is $p$-monomial on that model. So in the named case $dc$ itself is $p$-monomial on a model for each $Z$, with the status of Theorem 3.48.7. This answers Question 14.36.7 for this pair. The pair lies in $\mathcal{D}_3$, so it is outside the classes of Question 14.26.18. Section 14.37 gives an explicit chain of models for this pair, and it shows that the pair is not deeply ramified.

**Remark 14.36.13 (where part 1 of Question 14.26.18 stands).** The open list of Remark 14.35.13 stays as it is. Section 14.36 adds a reformulation and no new case. (Par) for $Z$ is the existence of a uniformizing model for $Z$ on which $dc'$ is $p$-monomial for some generator $c'$ of $F^p(c)$, and for $p = 2$ on which $dc$ is $p$-monomial (Theorem 14.36.3). For a pair of the classes that is deeply ramified, the move is of type (D) and $\rho = 0$, and the question is the local uniformization of Remark 14.36.11. For $\rho \ge 1$ the field is not deeply ramified (Corollary 14.35.15, part 4), and Theorem 14.36.3 still applies.

### Exercises

1. Let $p = 2$, $R = k[x_1, x_2]_{(x_1, x_2)}$ and $c = x_1^3x_2^2$. Compute the content and the primitive part of $dc$, and check with Corollary 14.36.5 that $dc$ is $2$-monomial at $R$. Find $f$ and $\mu$ with $(c - f^2)/\mu^2$ a regular parameter.
2. Let $p = 5$ and $c = x_1^3$ in $R = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$. Find $b$ and $\theta = b\,c^{b-1}$ as in Corollary 14.36.5, part 4, and write $\theta\,dc$ as a $p$-monomial form.
3. In Proposition 14.36.4, let $dy = u\,x^\beta\sigma$ with $T = \{1, 2\}$ and $p \nmid \beta_1\beta_2$. Show that $\bar a_1/\bar a_2 = \bar\beta_1/\bar\beta_2$, and compute it for $y = x_1^2x_2^5$ and $p = 7$.
4. In Example 14.36.6, list the rings $R_m$ with $m \le 12$ at which (Par) holds, and those at which $dc$ is $3$-monomial.
5. Show that Proposition 14.36.9 fails for $L = K(\vartheta)$ with $\vartheta^p - \vartheta = a$ and $K$ a field, in the sense that $\Omega_{L|K} = 0$. Explain why this does not contradict [CK23, Theorem 1.3].

### What this section does not prove

- It does not prove (Par), (Stab), local uniformization or $\mathrm{D}^\natural$ for any pair of the classes, deeply ramified or not. Part 1 of Question 14.26.18 stays open.
- It does not decide Question 14.36.7 for any $p \ge 3$ and any pair of the setting other than the pair of Theorem 14.27.4.
- It does not give a uniformizing model on which $dc$ is $p$-monomial, or monomial in the sense of Cutkosky, for any pair of $\mathcal{K}_3(k)$ other than the named case.
- It gives no deeply ramified example in either direction. The pair of Theorem 14.27.4 is not deeply ramified (Section 14.37).
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six halves of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Definition 14.36.1: a definition.
- Lemma 14.36.2: proved here, given Corollary 14.32.5 and [Mat, Theorem 20.3].
- Theorem 14.36.3: proved here, given Theorem 14.32.4, Corollaries 14.31.3 and 14.32.5, Lemma 14.31.1 and Lemma 14.36.2.
- Proposition 14.36.4: proved here, given Lemma 14.36.2, Corollary 14.32.5 and Lemma 4.4.1.
- Corollary 14.36.5: proved here, given Propositions 14.31.2 and 14.36.4.
- Example 14.36.6: proved here, given Example 14.32.6, Proposition 14.31.2 and Corollary 14.36.5, in dimension $2$. It lies outside the setting.
- Question 14.36.7: open in general for $p \ge 3$. Yes for the pair of Theorem 14.27.4, with the status of Theorem 3.48.7 (Remark 14.36.12 and Section 14.37).
- Proposition 14.36.8: proved here, given Lemma 4.4.1, Proposition 14.31.2 and Corollary 14.36.5.
- Proposition 14.36.9: elementary.
- Theorem 14.36.10: proved here, given Corollary 14.35.15, Lemma 14.32.1, Proposition 14.32.2, Theorem 14.32.4, Lemma 14.31.1, Theorem 14.36.3 and [KR23, Theorem 1.2, part 3].
- Remarks 14.36.11 to 14.36.13: remarks. Remark 14.36.12 has the status of Theorem 3.48.7. Question 14.26.18 stays open for each prime $p$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The content and the primitive part of a $1$-form on a regular local ring, and the logarithmic forms of Proposition 14.36.4, are standard tools of resolution in positive characteristic. We know no source that treats the $p$-monomial form of $dc$ for a purely inseparable step, or the residue relation of Proposition 14.36.4, part 1, in this form. Proposition 14.36.9 is a standard computation.

- [Cut15] S. D. Cutkosky, Counterexamples to local monomialization in positive characteristic, Math. Ann. 362 (2015), 321-334, arXiv 1404.7459. Used: Section 1.1, the setting of a finite separable extension; Definition 1.1, a monomial map of regular local rings, in Proposition 14.36.8; Definition 1.2, a local monomialization along a valuation; Section 1, the existence of local monomialization in characteristic $0$, which it attributes to Theorem 1.1 of its reference [11], and the remark that the defect is $2$ in its example; Theorem 1.4, a counterexample to local and weak local monomialization in positive characteristic. All for comparison, after Proposition 14.36.8.
- [CK23] S. D. Cutkosky and F.-V. Kuhlmann, Kähler differentials of extensions of valuation rings and deeply ramified fields, arXiv 2306.04967 (version 6, 2025). Used: Theorem 1.2, the theorem of Gabber and Ramero that $\Omega_{\mathcal{O}_{K^{\mathrm{sep}}}|\mathcal{O}_K} = 0$ if and only if (DRvg) and (DRvr) hold; Theorem 1.3, a field of residue characteristic $p$ is deeply ramified if and only if $\Omega_{\mathcal{O}_L|\mathcal{O}_K} = 0$ for all unibranched Galois extensions of degree $p$; Theorem 1.4, for a deeply ramified field each Galois defect extension of degree $p$ has $\Omega_{\mathcal{O}_L|\mathcal{O}_K} = 0$. All for comparison, before Proposition 14.36.9 and in Exercise 5.
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used, with the numbering of the arXiv version: Theorem 1.2, part 3, a field of characteristic $p$ is deeply ramified if and only if its completion is perfect, in Theorem 14.36.10, part 1, directly and through Corollary 14.35.15.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 20.3, a regular local ring is a unique factorization domain, in Lemma 14.36.2.
