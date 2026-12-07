---
title: "Stable models from a dense presentation of the move"
nodes: [SG0000001E]
sources: [Mat, Kuh10b, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Stable models from a dense presentation of the move

Section 14.30 studied the descent along the move $F^\natural = F(\eta)$ of a dependent step. At a fixed finite set $Z$, it reduced the strong form of the descent to the condition (Par): a uniformizing model of $\nu$ for $Z$ with a regular parameter in $F^p(c) \setminus F^p$ (Theorem 14.30.5). It did not decide whether (Par) holds for any pair of $\mathcal{K}_3(k)$, and it left three questions (Remark 14.30.13). This section tests (Par) in three ways: with monomials at one regular local ring, with a dense presentation of $F^\natural$, and on the pair of Theorem 14.27.4. We find the following.

1. At one regular local ring $R$ of $F$, the condition is a condition on differentials (Lemma 14.31.1). Let an element of $F^p(c) \setminus F^p$ be a monomial $v x_1^{a_1} \cdots x_4^{a_4}$ in a regular system of parameters of $R$. If exactly one exponent $a_i$ is prime to $p$, then $R$ has a regular parameter in $F^p(c) \setminus F^p$. If two or more exponents are prime to $p$, then each element of $F^p(c)$ in the maximal ideal of $R$ lies in its square (Proposition 14.31.2). So (Par) for $Z$ says that some uniformizing model for $Z$ makes an element of $F^p(c) \setminus F^p$ a monomial with exactly one exponent prime to $p$ (Corollary 14.31.3).
2. Assume that $F^\natural = L(y_1, \dots, y_s)$ for a subfield $L \subseteq F$, with $y_1, \dots, y_s$ algebraically independent over $L$, and that $L$ is dense in $F^\natural$. Then (Stab) and (Par) hold for each finite set $Z$. The regular parameter is $t_j^p$, where $t_j = (y_j - c_j)/\mu$ is one of the variables of the Taylor bound, Lemma 3.45.9 (Theorem 14.31.4). The proof moves the derivation of the step onto the dense variables. It kills the base ring of the state, because $L \subseteq F$.
3. If in addition $F$ is separably generated over $L$, then $(F, \nu) \in \mathcal{D}_3$ (Proposition 14.31.5). So under this hypothesis Theorem 14.31.4 gives nothing on the pairs of K3.a, K3.b and K3.c, and nothing on the pairs of Question 14.26.18.
4. The pair of Theorem 14.27.4, with $c = u^{-1}$, satisfies the hypotheses with $L = k(w, t)$ and $y = (\eta, \varphi)$. So (Par) and (Stab) hold for each finite set $Z$, with the explicit parameter $x = (c - c_1^p)/\mu^p$ for some $c_1, \mu \in k(w, t)$. The property M holds on $F^\natural$ (Theorem 14.31.6). This is the first pair of $\mathcal{K}_3(k)$ with a dependent step and $\eta \notin F$ for which (Par) is known. For this pair the three questions of Remark 14.30.13 have the answers yes, no and yes. The answer to (b) is no because each element $c - c'^p$ with $c' \in E$ has a negative value.

So the answer is the following. (Par) holds in a named case, the dependent step of the pair of Theorem 14.27.4, for each finite set $Z$. The useful parameters come from $F$. They have the form $(c - f^p)/\mu^p$ with $f, \mu \in k(w, t) \subseteq F$, and the natural candidates $c - c'^p$ with $c' \in E$ of Remark 14.30.11 all fail. The method needs a subfield $L \subseteq F$ that is dense in $F^\natural$, and with a separability hypothesis such a subfield puts the pair in $\mathcal{D}_3$. So part 1 of Question 14.26.18 stays open, and no case of kernel K3 is proved.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$. We keep the setting of Section 14.30. So $(F, \nu) \in \mathcal{K}_3(k)$, $(E, t)$ is a dependent step of the degree $p$ with $\lambda = \sup\nu(t - E)$, $c \in E$ has $\nu(t^p - c) \ge p\lambda$, $\eta^p = c$, $\eta \notin F$, and $F^\natural = F(\eta)$ with the valuation $\nu^\natural$. The derivation $\partial$ of $F^\natural$ has $\partial(F) = 0$ and $\partial(\eta) = 1$, as in (P3). The conditions (Par) and (Stab) are those of Theorem 14.30.5.

By (P1), $F^p(c) = F^{\natural p}$. The Frobenius map is an isomorphism of $F^\natural$ onto $F^{\natural p}$ that maps $F$ onto $F^p$. So $[F^p(c) : F^p] = [F^\natural : F] = p$. If $x \in F^p(c) \setminus F^p$, then $F^p \subsetneq F^p(x) \subseteq F^p(c)$, and $F^p(x) = F^p(c)$ because $p$ is prime. So $1, x, \dots, x^{p-1}$ is a basis of $F^p(c)$ over $F^p$.

A *regular local ring of $F$* is a regular local ring $R \subseteq F$ that is essentially of finite type over $k$, has the fraction field $F$ and is dominated by $\nu$ (Definition 3.45.2, part 1). We write $\mathfrak{m}_R$ for its maximal ideal. Its residue field lies between $k$ and the residue field $k$ of $\nu$, so it is $k$. By the dimension formula of Section 4.4, $\dim R = \operatorname{trdeg}_k F = 4$. We say that *(Par) holds at $R$* if some $z \in R$ lies in $F^p(c) \setminus F^p$ and in $\mathfrak{m}_R \setminus \mathfrak{m}_R^2$.

Let $x_1, \dots, x_4$ be a regular system of parameters of $R$. By Lemma 4.4.1, with $\tau = 0$, the module $\Omega_{R/k}$ is free with the basis $dx_1, \dots, dx_4$, and $dg = \sum_i \partial_{x_i}(g)\, dx_i$ with $\partial_{x_i}(g) \in R$ for each $g \in R$. The module $\Omega_{R/k}$ is a submodule of $\Omega_{F/k} = \Omega_{R/k} \otimes_R F$, and $dx_1, \dots, dx_4$ is a basis of $\Omega_{F/k}$ over $F$. A regular local ring is a unique factorization domain [Mat, Theorem 20.3], as recalled in Section 3.45. Each $x_i$ is a prime element, because $R/(x_i)$ is a regular local ring and so a domain. Two different $x_i$ are not associate, because their classes in $\mathfrak{m}_R/\mathfrak{m}_R^2$ are linearly independent.

### The local test

**Lemma 14.31.1 (the differential test).** Let $R$ be a regular local ring of $F$ with a regular system of parameters $x_1, \dots, x_4$, and let $z \in \mathfrak{m}_R$. Then $z \in \mathfrak{m}_R^2$ if and only if $dz \in \mathfrak{m}_R\Omega_{R/k}$, that is, if and only if $\partial_{x_i}(z) \in \mathfrak{m}_R$ for $i = 1, \dots, 4$.

Status: proved here, given Lemma 4.4.1.

Lean: not in Lean.

*Proof.* The proof of Lemma 4.4.1 uses the exact sequence $\mathfrak{m}_R/\mathfrak{m}_R^2 \to \Omega_{R/k} \otimes_R k \to \Omega_{k/k} \to 0$, where the first map sends the class of $g$ to $dg \otimes 1$. Here $\Omega_{k/k} = 0$, so the first map is surjective. Both spaces have the dimension $4$ over $k$: the first because $R$ is regular of dimension $4$, the second because $\Omega_{R/k}$ is free of rank $4$. So the first map is an isomorphism. Thus $z \in \mathfrak{m}_R^2$ if and only if $dz \otimes 1 = 0$, that is, if and only if $dz \in \mathfrak{m}_R\Omega_{R/k}$. The coefficients of $dz$ in the basis $dx_1, \dots, dx_4$ are the $\partial_{x_i}(z)$. $\square$

**Proposition 14.31.2 (the monomial test).** Let $R$ be a regular local ring of $F$ with a regular system of parameters $x_1, \dots, x_4$. Let $x \in F^p(c) \setminus F^p$ with $x = v x_1^{a_1} \cdots x_4^{a_4}$, where $v \in R^\times$ and $a_i \in \mathbb{Z}$. Let $S$ be the set of the indices $i$ with $p \nmid a_i$.

1. Let $S = \{j\}$. Choose an integer $b \ge 1$ with $ba_j \equiv 1 \pmod p$, and put $z = v^b x_j$. Then $z \in F^p(c) \setminus F^p$ and $z \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$. So (Par) holds at $R$.
2. Let $S$ have two or more elements. Then each $z \in F^p(c) \cap \mathfrak{m}_R$ lies in $\mathfrak{m}_R^2$. So (Par) does not hold at $R$.
3. Let $S = \emptyset$. Then $v \in F^p(c) \setminus F^p$, and $v$ is a unit of $R$.

Status: proved here, given Lemma 14.31.1, Lemma 4.4.1 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* (1) Write $ba_j = 1 + pe$ with $e \in \mathbb{Z}$, and $a_i = pa_i'$ for $i \ne j$. Then
$$v^b x_j = x^b \cdot \Big(x_j^{-e} \prod_{i \ne j} x_i^{-ba_i'}\Big)^p.$$
The first factor lies in the field $F^p(c)$, and the second lies in $F^p$. So $z = v^b x_j \in F^p(c)$. The element $v^b$ is a unit and $x_j$ is a regular parameter, so $z \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$. Assume $z = f^p$ with $f \in F$. Then $f$ is a root of $X^p - z \in R[X]$, so $f$ is integral over $R$. The ring $R$ is a unique factorization domain, so it is normal, and $f \in R$. If $f$ were a unit, then $z$ would be a unit. So $f \in \mathfrak{m}_R$, and $z = f^p \in \mathfrak{m}_R^2$, because $p \ge 2$. This is false. So $z \notin F^p$.

(2) Let $z \in F^p(c) \cap \mathfrak{m}_R$. By the setting, $z = \sum_{i=0}^{p-1} f_i^p x^i$ with $f_i \in F$. We have $d(f^p) = pf^{p-1}df = 0$ in $\Omega_{F/k}$. So $dz = \big(\sum_i i f_i^p x^{i-1}\big)\, dx$. In $\Omega_{F/k}$ we have
$$dx = x\,\omega, \qquad \omega = \frac{dv}{v} + \sum_{i=1}^4 a_i \frac{dx_i}{x_i},$$
and the terms with $i \notin S$ vanish, because then $a_i = 0$ in $k$. Let $P = \prod_{i \in S} x_i$ and $\omega' = P\omega$. With $dv = \sum_l \partial_{x_l}(v)\, dx_l$, the coefficient of $\omega'$ at $dx_l$ is
$$\frac{P}{x_l}\Big(\frac{x_l\,\partial_{x_l}(v)}{v} + a_l\Big) \text{ for } l \in S, \qquad \frac{P\,\partial_{x_l}(v)}{v} \text{ for } l \notin S.$$
For $l \in S$ the factor in the brackets is a unit of $R$, because $a_l \in k^\times$ and $x_l\partial_{x_l}(v)/v \in \mathfrak{m}_R$. So $\omega' \in \Omega_{R/k}$, and its coefficients at the $dx_l$ with $l \in S$ are the elements $P/x_l$ times units. Each coefficient of $\omega'$ lies in $\mathfrak{m}_R$: for $l \notin S$ it is a multiple of $P$, and for $l \in S$ the element $P/x_l$ is a product of at least one $x_i$, since $S$ has two or more elements. So $\omega' \in \mathfrak{m}_R\Omega_{R/k}$.

If $dz = 0$, then $dz \in \mathfrak{m}_R\Omega_{R/k}$. Otherwise $dz = \theta\,\omega'$ with $\theta \in F^\times$. Write $\theta = \alpha/\beta$ with $\alpha, \beta \in R$ without a common prime factor. Since $z \in R$, $dz \in \Omega_{R/k}$, and $\beta\, dz = \alpha\,\omega'$. Compare the coefficients at $dx_l$ for $l \in S$: $\beta$ divides $\alpha P/x_l$, so $\beta$ divides $P/x_l$ for each $l \in S$. A prime factor $\pi$ of all these elements is associate to some $x_i$ with $i \in S$, and then $\pi$ does not divide $P/x_i$. So $\beta$ is a unit, $\theta \in R$, and $dz = \theta\omega' \in \mathfrak{m}_R\Omega_{R/k}$. By Lemma 14.31.1, $z \in \mathfrak{m}_R^2$.

(3) Here $a_i = pa_i'$ for each $i$, and $v = x\cdot\big(\prod_i x_i^{-a_i'}\big)^p \in F^p(c)$. If $v \in F^p$, then $x \in F^p$, which is false. $\square$

Parts 1 and 2 do not depend on the choice of $x$. If two elements of $F^p(c) \setminus F^p$ are monomials of the regular system $x_1, \dots, x_4$, then part 1 for one of them and part 2 for the other would contradict each other.

**Corollary 14.31.3 (the monomial form of (Par)).** Let $Z \subseteq \mathcal{O}$ be finite. Then (Par) holds for $Z$ if and only if there are a uniformizing model $A$ of $\nu$ for $Z$, with the local ring $R$ at the center of $\nu$, a regular system of parameters $x_1, \dots, x_4$ of $R$, and an element $x \in F^p(c) \setminus F^p$ of the form $v x_1^{a_1} \cdots x_4^{a_4}$ with $v \in R^\times$ and exactly one $a_i$ prime to $p$.

Status: proved here, given Proposition 14.31.2.

Lean: not in Lean.

*Proof.* If (Par) holds with the model $A$ and the parameter $x$, extend $x$ to a regular system of parameters $x = x_1, x_2, x_3, x_4$ of $R$. Then $x = 1 \cdot x_1^1$ is a monomial with $S = \{1\}$. Conversely, Proposition 14.31.2, part 1, gives $z \in R$ with $z \in F^p(c) \setminus F^p$ and $z \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$. Put $A_1 = A[z]$. It is a finitely generated $k$-algebra with $Z \subseteq A \subseteq A_1 \subseteq R \subseteq \mathcal{O}$ and the fraction field $F$. As in the proof of Lemma 3.45.6, its local ring at the center of $\nu$ is $R$: it contains the local ring $R$ of $A$, and each element of $A_1$ of the value $0$ is a unit of $R$ by rule (U). So $A_1$ is a uniformizing model for $Z$, and $z$ is a parameter as in (Par). $\square$

### A dense presentation of the move

**Theorem 14.31.4 (stable models from a dense presentation).** Assume that there are a field $L$ with $k \subseteq L \subseteq F$ and elements $y_1, \dots, y_s \in F^\natural$, algebraically independent over $L$, with $F^\natural = L(y_1, \dots, y_s)$ and $L$ dense in $(F^\natural, \nu^\natural)$.

1. We have $s \ge 1$ and $\operatorname{trdeg}_k L = 4 - s \le 3$. The properties M($L$) and M($F^\natural$) hold.
2. Let $Z \subseteq \mathcal{O}$ be finite. There are $\mu \in L^\times$ with $\nu(\mu) > 0$, elements $c_1, \dots, c_s \in L$, an index $j$, a uniformizing model $A'$ of $\nu^\natural$ for $Z$ and a derivation $G_1$ of $F^\natural$ with $G_1(F) = 0$, such that $t_j = (y_j - c_j)/\mu$ lies in $A'$, $G_1(A') \subseteq A'$ and $G_1(t_j) = 1$. So (Stab) holds for $Z$.
3. For each finite $Z \subseteq \mathcal{O}$, (Par) holds with the model $A = A' \cap F$ and the parameter $x = t_j^p$, and $A' = A[t_j]$. In particular $\nu$ has local uniformization on $F$, and $\mathrm{D}^\natural(Z)$ holds for this step and this $c$.

Status: proved here, given Theorem 3.48.7, Lemmas 3.45.6 and 3.45.9, Proposition 3.45.10 and the proofs of these two results, and Theorem 14.30.5. Through Theorem 3.48.7 it rests on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4], and it has the status of Theorem 3.48.7.

Lean: not in Lean.

*Proof.* (1) We have $L \subseteq F \subsetneq F^\natural$, so $L \ne F^\natural$ and $s \ge 1$. The field $F^\natural$ is algebraic over $F$, so $\operatorname{trdeg}_k F^\natural = 4$ and $\operatorname{trdeg}_k L = 4 - s \le 3$. By Definition 3.45.1, part 3, $(L, \nu)$ is a valued function field over $k$, and Theorem 3.48.7 gives M($L$). The field $F^\natural = F(\eta)$ is finitely generated over $k$, and its value group lies between $\Gamma$ and $\frac{1}{p}\Gamma$. So $(F^\natural, \nu^\natural)$ is a valued function field of rank one. Proposition 3.45.10, with $F^\natural$ in place of $F$ and $L$ in place of $E$, gives M($F^\natural$).

(2) Step 1: the derivation in the variables. Since $L \subseteq F$, we have $\partial(L) = 0$. Each $\partial(y_i)$ lies in $L(y)$. Choose $q_0, q_1, \dots, q_s \in L[Y_1, \dots, Y_s]$ with $q_0 \ne 0$ and $\partial(y_i) = q_i(y)/q_0(y)$. If all $q_i$ were $0$, then $\partial$ would vanish on $L[y]$ and so on $L(y) = F^\natural$, but $\partial(\eta) = 1$. So the set $I$ of the indices $i \ge 1$ with $q_i \ne 0$ is not empty. Choose $j \in I$ with $\nu(q_j(y)) \le \nu(q_i(y))$ for each $i \in I$.

Step 2: the state. Write each nonzero $z \in Z$ as $z = a_z(y)/b_z(y)$ with $a_z, b_z \in L[Y] \setminus \{0\}$. Let $Z_P$ be the finite set of the polynomials $q_0$, $q_i$ for $i \in I$, and $a_z$, $b_z$ for $z \in Z \setminus \{0\}$. The field $(L(y), \nu^\natural)$ has rank one, and $L$ is dense in it, so Lemma 3.45.9 applies to $Z_P$. It gives $\mu \in L^\times$ with $\nu(\mu) > 0$ and $c = (c_1, \dots, c_s) \in L^s$, and $t_i = (y_i - c_i)/\mu$. Take the set $\Sigma_L$, the state $(R_L, D_L)$ of $L$ and the ring $R' = R_L[t_1, \dots, t_s]_{(\mathfrak{m}, t_1, \dots, t_s)}$ of Step 1 of the proof of Proposition 3.45.10, with $L$ in place of $E$ and $Z_P$ in place of $Z$. By Step 2 there, $R'$ is a regular local ring of $F^\natural$ with the regular system of parameters $x_1, \dots, x_d, t_1, \dots, t_s$, where $x_1, \dots, x_d$ is a regular system of parameters of $R_L$. By Step 3 there, $g(y)/g(c) \in R'^\times$ for each $g \in Z_P$. As in Step 5 there, $Z \subseteq R'$: for $z \in Z \setminus \{0\}$ we have $z = (a_z(c)/b_z(c))$ times a unit of $R'$, the elements $a_z(c)$ and $b_z(c)$ lie in $\Sigma_L$, and $\nu(a_z(c)) - \nu(b_z(c)) = \nu(z) \ge 0$ by Lemma 3.45.9, part 3, so rule (C) gives $a_z(c)/b_z(c) \in R_L$.

Step 3: a derivation that preserves $R'$. By Lemma 3.45.9, part 3, $q_0(c) \ne 0$ and $q_j(c) \ne 0$. Put
$$h = \frac{\mu\, q_0(c)}{q_j(c)} \in L^\times, \qquad G = h\partial.$$
Then $G(F) = 0$. In particular $G(R_L) = 0$, $G(\mu) = 0$ and $G(c_i) = 0$. So
$$G(t_i) = \frac{h\,\partial(y_i)}{\mu} = \frac{q_0(c)}{q_0(y)} \cdot \frac{q_i(y)}{q_i(c)} \cdot \frac{q_i(c)}{q_j(c)} \quad\text{for } i \in I,$$
and $G(t_i) = 0$ for $i \notin I$. The first two factors are units of $R'$ by Step 2. The elements $q_i(c)$ and $q_j(c)$ lie in $\Sigma_L$, so they are comparable for divisibility in $R_L$. By Lemma 3.45.9, part 3, and the choice of $j$, $\nu(q_i(c)) = \nu(q_i(y)) \ge \nu(q_j(y)) = \nu(q_j(c))$. Rule (C) gives $q_i(c)/q_j(c) \in R_L$. So $G(t_i) \in R'$ for each $i$, and $G(t_j)$ is a unit of $R'$. By the Leibniz rule $G(R_L[t]) \subseteq R'$. For $a \in R_L[t]$ and $b \in R_L[t] \setminus (\mathfrak{m}, t)$ we get $G(a/b) = (G(a)b - aG(b))/b^2 \in R'$. So $G(R') \subseteq R'$. Put $G_1 = G(t_j)^{-1}G$. It is a multiple of $\partial$, so $G_1(F) = 0$, and $G_1(R') \subseteq R'$ and $G_1(t_j) = 1$.

Step 4: an affine model. As in the proof of Lemma 3.45.6, there is a finitely generated $k$-algebra $B \subseteq R'$ whose local ring at $\mathfrak{m}^\natural \cap B$ is $R'$. Put $B' = B[Z \cup \{t_j\}] = k[g_1, \dots, g_r]$. Then $B' \subseteq R'$, and as in that proof the local ring of $B'$ at $\mathfrak{q}' = \mathfrak{m}^\natural \cap B'$ is $R'$. By Step 3, $G_1(g_i) \in R'$, so $G_1(g_i) = a_i/b_i$ with $a_i \in B'$ and $b_i \in B' \setminus \mathfrak{q}'$. Put $b = b_1 \cdots b_r$ and $A' = B'[1/b]$. Each $b_i$ has the value $0$, so $A' \subseteq R' \subseteq \mathcal{O}^\natural$. The ring $A'$ is a finitely generated $k$-algebra with the fraction field $F^\natural$, and $Z \cup \{t_j\} \subseteq A'$. Its local ring at the center of $\nu^\natural$ contains the local ring $R'$ of $B'$, and it lies in $R'$ by rule (U). So it is $R'$, which is regular, and $A'$ is a uniformizing model of $\nu^\natural$ for $Z$. We have $G_1(k) = 0$ and $G_1(g_i) \in A'$. By the Leibniz rule $G_1(b) \in A'$ and $G_1(1/b) = -G_1(b)/b^2 \in A'$. So $G_1(A') \subseteq A'$. This proves part 2, with $y = t_j$ in (Stab).

(3) Theorem 14.30.5 turns (Stab) into (Par). Its proof gives $A' = A[t_j]$ with $A = A' \cap F$, and the parameter $x = t_j^p - a^p$, where $a \in k$ is the residue of $t_j^p$. By Lemma 3.45.9, part 1, $\nu(t_j) > 0$, so $a = 0$ and $x = t_j^p$. Each finite set $Z$ has a uniformizing model, so $\nu$ has local uniformization on $F$. Then the conclusion of $\mathrm{D}^\natural(Z)$ holds, and so does $\mathrm{D}^\natural(Z)$. $\square$

The proof uses M($L$) once, in Step 2. The key point is that $\partial$ kills $R_L$, because $L \subseteq F$. So on the regular local ring $R'$ the derivation is fixed by its values on the variables $t_i$, and the Taylor bound controls these values. For a dense subfield $L$ of $F^\natural$ that is not contained in $F$, the derivation $\partial$ does not vanish on $R_L$, and its values there depend on the state $R_L$. This state is chosen after $\mu$, so the same argument does not close.

**Proposition 14.31.5 (a dense presentation gives a witness).** Assume the hypothesis of Theorem 14.31.4, and assume that $F$ is separably generated over $L$ (Definition 3.45.1, part 4). Then $(F, \nu) \in \mathcal{D}_3$. So $(F, \nu)$ is not a pair of K3.a, K3.b or K3.c, and not a pair of the classes of Question 14.26.18.

Status: proved here, given Lemmas 3.45.5 and 3.45.11 and Definitions 14.9.3 and 14.9.8.

Lean: not in Lean.

*Proof.* The field $F^\natural$ is algebraic over $F$, so $\operatorname{trdeg}_L F = s$. Since $F$ is separably generated over $L$, there are $z_1, \dots, z_s \in F$, algebraically independent over $L$, such that $F$ is a finite separable extension of $K = L(z_1, \dots, z_s)$. Put $E_1 = L(z_1, \dots, z_{s-1})$ and $t_1 = z_s$. Then $\operatorname{trdeg}_k E_1 = (4 - s) + (s - 1) = 3$, and $t_1$ is transcendental over $E_1$. The field $L$ is dense in $F^\natural$, so it is dense in $F$, and $E_1$ and $K$ are dense in $F$ (Lemma 3.45.5, part 3). So $t_1$ lies in the closure of $E_1$ in $\hat F$. The field $F$ is a finite separable extension of $K$, $K$ is dense in $F$, and $\nu$ has rank one. By Lemma 3.45.11 and its proof, $F \subseteq h(K) = h(E_1(t_1))$ inside $\hat F$. So $(E_1, t_1)$ is a witness, and $(F, \nu) \in \mathcal{D}_3$ (Definition 14.9.3). The classes K3.a, K3.b and K3.c contain no pair of $\mathcal{D}_3$ (Definition 14.9.8), and the classes of Question 14.26.18 lie in them. $\square$

We expect the separability hypothesis to hold always. The field $F$ lies in the purely transcendental extension $L(y)$ of $L$, and this is the situation of the classical theory of separable extensions. We did not check a reference for this case, so we keep the hypothesis. In the named case below it holds, because $F$ is purely transcendental over $L$.

### The named case

**Theorem 14.31.6 (the pair of Theorem 14.27.4).** Let $k = \bar{\mathbb{F}}_p$, and let $(F, \nu)$, $E$, $t$, $u$, $w$, $\varphi$, $\psi$ and $\eta = u^{-1/p}$ be as in Theorem 14.27.4 and Example 14.27.3. Put $c = u^{-1}$ and $L = k(w, t)$.

1. $\eta \notin F$, and $(E, t)$, $c$ and $\eta$ satisfy the setting of Section 14.30, with $\lambda = 0$ and $F^\natural = F(\eta)$.
2. The elements $\eta$ and $\varphi$ are algebraically independent over $L$, $F^\natural = L(\eta, \varphi)$, and $L$ is dense in $F^\natural$. More precisely $\eta$ and $\varphi$ lie in the closure of $k(t)$ in $H = H_{\mathbb{Z}[1/p]}$.
3. Let $Z \subseteq \mathcal{O}$ be finite. Then (Stab) and (Par) hold for $Z$. There are $c_1, \mu \in L$ with $\nu(\mu) > 0$ and a uniformizing model $A$ of $\nu$ for $Z$ such that
$$x = \frac{c - c_1^p}{\mu^p} = \Big(\frac{\eta - c_1}{\mu}\Big)^p$$
lies in $A$ and in $F^p(c) \setminus F^p$, and is a regular parameter of the local ring of $A$ at the center of $\nu$. The derivation $G_1 = \mu\partial$ and the element $(\eta - c_1)/\mu$ give (Stab).
4. For each $c' \in E$ we have $\nu(c - c'^p) < 0$. So no element $c - c'^p$ of Remark 14.30.11 lies in $\mathcal{O}$, and none is a regular parameter of a model.
5. M($F^\natural$) holds, and $\nu^\natural$ has local uniformization on $F^\natural$.
6. $F = L(u, \varphi)$ is purely transcendental over $L$, and Proposition 14.31.5 gives the witness $(L(u), \varphi) = (E', \varphi)$ of Theorem 14.27.4, part 6.

Status: proved here, given Example 14.27.3, Theorem 14.27.4 and its proof, Lemma 14.27.1, Theorem 14.31.4 and Proposition 14.31.5. Parts 3 and 5 have the status of Theorem 3.48.7.

Lean: not in Lean.

*Proof.* (1) By the proof of Theorem 14.27.4, $u, w, \varphi, t$ are algebraically independent over $k$, and $F = k(u, w, \varphi, t)$. Put $M = k(w, \varphi, t)$, so $F = M(u)$ with $u$ transcendental over $M$. Assume $\eta \in F$. Then $u = (\eta^{-1})^p$ is a $p$-th power in $M(u)$. Write $\eta^{-1} = a/b$ with $a, b \in M[u]$ coprime and $b \ne 0$. Then $ub^p = a^p$. The degree in $u$ of the left side is $1$ modulo $p$, and that of the right side is $0$ modulo $p$. This is false, so $\eta \notin F$. The pair $(F, \nu)$ lies in $\mathcal{K}_3(k)$, and $(E, t)$ is a dependent step of the degree $p$ with $\lambda = 0$ (Theorem 14.27.4, parts 1, 3 and 4). We have $c = u^{-1} \in E$ and $t^p - c = \eta^p + \psi^p - u^{-1} = \psi^p$, with $\nu(\psi^p) \ge p > 0 = p\lambda$. So the setting of Section 14.30 holds.

(2) All fields lie in $H$, as in Section 14.27. Let $C$ be the closure of $k(t)$ in $H$. By Lemma 14.27.1, part 1, it is a complete subfield of $H$, so it is closed in $H$. We have $\nu(\eta) = -1/p$ and $\nu(\psi) \ge 1$, so $\nu(t) = -1/p$. Put $\tau = t^{-1} \in k(t)$. Then $\nu(\tau^p) = 1$. From $t^p = u^{-1} + \psi^p$ we get
$$u = \tau^p(1 + u\psi^p).$$
Write $\psi = \sum_{n \ge 1}\psi_n u^n$ with $\psi_n \in k$. For $x \in H$ with $\nu(x) \ge 1$ the partial sums of $\Psi(x) = \sum_{n \ge 1}\psi_n x^n$ form a Cauchy sequence, because $\nu(\psi_n x^n) \ge n$. Since $H$ is complete, $\Psi(x) \in H$, and $\nu(\Psi(x)) \ge 1$. By Lemma 14.27.1, part 2, $\Psi(u) = \psi$. If $x \in C$, then the partial sums lie in $k[x] \subseteq C$, so $\Psi(x) \in C$. For $x, x'$ with $\nu(x), \nu(x') \ge 1$ we have $x^n - x'^n = (x - x')\sum_{i < n} x^ix'^{n-1-i}$, so $\nu(x^n - x'^n) \ge \nu(x - x')$, and the limit gives $\nu(\Psi(x) - \Psi(x')) \ge \nu(x - x')$. Put $f(x) = \tau^p(1 + x\Psi(x)^p)$. Then $\nu(f(x)) \ge 1$ and $f(u) = u$. In characteristic $p$,
$$f(x) - f(x') = \tau^p\big((x - x')\Psi(x)^p + x'(\Psi(x) - \Psi(x'))^p\big).$$
The first term has a value at least $1 + \nu(x - x') + p$. The second has a value at least $2 + p\,\nu(x - x') \ge 2 + \nu(x - x')$, because $\nu(x - x') \ge 1 > 0$. So $\nu(f(x) - f(x')) \ge \nu(x - x') + 2$. Put $x_0 = \tau^p$ and $x_{n+1} = f(x_n)$. By induction $x_n \in C$, $\nu(x_n) \ge 1$, and $\nu(x_n - u) = \nu(f(x_{n-1}) - f(u)) \ge \nu(x_0 - u) + 2n \ge 1 + 2n$. So $x_n \to u$, and $u \in C$. Then $\psi = \Psi(u) \in C$ and $\eta = t - \psi \in C$. By Lemma 14.27.1, part 2, $\varphi$ lies in the closure of $k(u) \subseteq C$, so $\varphi \in C$. Now $F^\natural = k(u, w, \varphi, t, \eta) = k(w, t, \eta, \varphi)$, because $u = \eta^{-p}$. So $F^\natural = L(\eta, \varphi)$. It has the transcendence degree $4$, and it is generated over $k$ by the four elements $w, t, \eta, \varphi$, so they are algebraically independent, and $\eta, \varphi$ are algebraically independent over $L$. The closure of $L$ in $H$ is a field that contains $L$ and $C$, so it contains $F^\natural$. So each element of $F^\natural$ is a limit of elements of $L$, and $L$ is dense in $F^\natural$.

(3) By parts 1 and 2, Theorem 14.31.4 applies with $y_1 = \eta$ and $y_2 = \varphi$. Here $\partial(\eta) = 1$ and $\partial(\varphi) = 0$, because $\varphi \in F$. So we can take $q_0 = q_1 = 1$ and $q_2 = 0$. Then $I = \{1\}$, $j = 1$, $h = \mu$, $G(t_1) = 1$ and $G_1 = \mu\partial$. The parameter is $x = t_1^p = ((\eta - c_1)/\mu)^p = (c - c_1^p)/\mu^p$, with $c_1, \mu \in L$ from Lemma 3.45.9. It lies in $F^p(c) \setminus F^p$ by Theorem 14.31.4, part 3, and Theorem 14.30.5.

(4) By the proof of Theorem 14.27.4, part 5, $\nu(\eta - b) < 0$ for each $b \in E^h$, and $E \subseteq E^h$. So $\nu(c - c'^p) = p\,\nu(\eta - c') < 0$ for each $c' \in E$. A model lies in $\mathcal{O}$, so it contains no such element.

(5) This is Theorem 14.31.4, part 1, with Lemma 3.45.6.

(6) We have $F = k(u, w, \varphi, t) = L(u, \varphi)$, and $u, \varphi$ are algebraically independent over $L$ by the proof of part 1. So $F$ is separably generated over $L$, with $z_1 = u$ and $z_2 = \varphi$ in the proof of Proposition 14.31.5. It gives the witness $(L(u), \varphi)$, and $L(u) = k(u, w, t) = E'$. $\square$

So the pair of Theorem 14.27.4 answers the three questions of Remark 14.30.13. (a) Local uniformization on $F$ holds (Theorem 14.27.4, part 6), and (Par) holds for each $Z$. (b) No element $c - c'^p$ with $c' \in E$ is a regular parameter of a model, by part 4. (c) $\nu^\natural$ has local uniformization on $F^\natural$, by part 5. The descent $\mathrm{D}^\natural(F, \nu)$ itself holds for this pair for a trivial reason: its conclusion holds for each $Z$, because $\nu$ has local uniformization on $F$. The new content of Theorem 14.31.6 is the strong form (Par), the stable models upstairs, and the explicit parameter.

### Remarks

**Remark 14.31.7 (the route through the base).** The data of the step give the candidates $x' = c - c'^p \in E$ with $c' \in E$ (Remark 14.30.11). The base $E$ has the transcendence degree $3$, so M($E$) holds (Theorem 3.48.7), and some state of $E$ makes $x'$ a monomial. But a state of $E$ is a local ring with the fraction field $E$, and it is no state of $F$. To make $x'$ a monomial at a regular local ring of $F$ that contains a given finite set $Z$, we need a part of M($F$). For a pair of K3.a or K3.b, M($F$) is open, and it is a form of kernel K3 itself. Even at a regular local ring of $F$ where $x'$ is a monomial, Corollary 14.31.3 needs exactly one exponent prime to $p$, and the data of the step give no control of the exponents. In the named case the route fails earlier, because $\nu(x') < 0$ (Theorem 14.31.6, part 4). The route that works uses elements of $F$: the parameter $(c - c_1^p)/\mu^p$ has $c_1 \in k(w, t)$ with $\nu(\eta - c_1) > \nu(\mu) > 0$, while $\nu(\eta - c') < 0$ for each $c' \in E$. This works because $\eta$ lies in the closure of $k(t) \subseteq F$. It does not lie in the closure of $E$.

**Remark 14.31.8 (an example by hand).** The monomial test is easy to apply at a single regular local ring, and a blow-up can change its answer. The proof of Proposition 14.31.2 works in each dimension. Let $p = 2$, let $F_0 = k(X_1, X_2)$ with the monomial valuation $\nu(X_1) = 1$ and $\nu(X_2) = \sqrt{2}$, let $R$ be the local ring of $k[X_1, X_2]$ at the origin, and let $x = X_1X_2$. Then $x \notin F_0^2$, $S = \{1, 2\}$, and by part 2 no element of $F_0^2(x)$ is a regular parameter of $R$. The center of $\nu$ on the blow-up lies in the chart $k[X_1, X_2']$ with $X_2' = X_2/X_1$, because $\nu(X_2') = \sqrt{2} - 1 > 0$. Its local ring $R_1$ there is regular with the parameters $X_1, X_2'$, and $x = X_1^2X_2'$. Now $S = \{2\}$, and by part 1 the element $X_2' = x/X_1^2$ lies in $F_0^2(x) \setminus F_0^2$ and is a regular parameter of $R_1$. This example lies outside $\mathcal{K}_3(k)$. In the named case Theorem 14.31.6 is the check by hand in transcendence degree $4$.

**Remark 14.31.9 (where part 1 of Question 14.26.18 stands).** Let $(F, \nu)$ be a pair of the classes of Question 14.26.18 with a dependent step of the degree $p$ and $\eta \notin F$. By Proposition 14.31.5, $F^\natural$ has no dense presentation $L(y)$ over a subfield $L \subseteq F$ over which $F$ is separably generated. So Theorem 14.31.4 does not apply, and (Par) stays open. Two questions remain on the way. (a) In the named case $\eta$ lies in the completion of $F$, so $F$ is dense in $F^\natural$. Does $F$ dense in $F^\natural$ give (Par) without a dense presentation? (b) Does each pair with a dependent step and $\eta \notin F$ have a regular local ring of $F$, containing a given finite set $Z$, at which some element of $F^p(c) \setminus F^p$ is a monomial with exactly one exponent prime to $p$ (Corollary 14.31.3)? A positive answer to (b) for all such pairs, together with local uniformization on $F^\natural$, would give part 1 of Question 14.26.18. We cannot answer either question.

### Exercises

1. In Theorem 14.31.6, show directly that $u$ and $\varphi$ are algebraically independent over $L = k(w, t)$ and that $F = L(u, \varphi)$.
2. In Theorem 14.31.6, show that $\psi^p = t^p - c$ lies in $F^p(c) \setminus F^p$ and that $\nu(\psi^p) \ge p$.
3. In Theorem 14.31.4, show that $t_j \notin F$, and that the residue of $t_j$ is $0$.
4. In Theorem 14.31.6, show that $\eta$ does not lie in the closure of $E$ in $H$. Deduce that $E$ is not dense in $F^\natural$.
5. In Remark 14.31.8, let $p = 3$ and $\nu(X_2) = \sqrt{5}$. Show that two blow-ups along $\nu$ give the chart $k[X_1, X_2'']$ with $X_2'' = X_2/X_1^2$, that $x = X_1^3X_2''$, and that $X_2''$ is a regular parameter in $F_0^3(x) \setminus F_0^3$.

### What this section does not prove

- It does not prove (Par), $\mathrm{D}^\natural$ or local uniformization for any pair of K3.a, K3.b or K3.c, or for any pair of the classes of Question 14.26.18. Part 1 of Question 14.26.18 stays open.
- It does not prove that $F$ is separably generated over $L$ under the hypothesis of Theorem 14.31.4. Proposition 14.31.5 keeps this as a hypothesis.
- It does not decide whether local uniformization on $F$ gives (Par) in general, or whether $F$ dense in $F^\natural$ gives (Par).
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six statements of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.31.1: proved here, given Lemma 4.4.1.
- Proposition 14.31.2: proved here, given Lemma 14.31.1, Lemma 4.4.1 and [Mat, Theorem 20.3].
- Corollary 14.31.3: proved here, given Proposition 14.31.2.
- Theorem 14.31.4: proved here, given Theorem 3.48.7, Lemmas 3.45.6 and 3.45.9, Proposition 3.45.10 and Theorem 14.30.5. It has the status of Theorem 3.48.7.
- Proposition 14.31.5: proved here, given Lemmas 3.45.5 and 3.45.11. It has a separability hypothesis.
- Theorem 14.31.6: proved here, given Example 14.27.3, Theorem 14.27.4, Lemma 14.27.1, Theorem 14.31.4 and Proposition 14.31.5. Parts 3 and 5 have the status of Theorem 3.48.7. This is the first pair of $\mathcal{K}_3(k)$ with a dependent step and $\eta \notin F$ for which (Par) is known. The pair lies in $\mathcal{D}_3$.
- Remarks 14.31.7 to 14.31.9: remarks. Question 14.26.18 stays open for each prime $p$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The proof of Theorem 14.31.4 follows the proof of Proposition 3.45.10 and adds one derivation to it. The test of Proposition 14.31.2 is the computation of the log Jacobian ideal of Section 4.4 for one monomial, in the form of Lemma 4.4.1. We know no source that treats the parameters of the move of a dependent step.

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 20.3, as recalled in Section 3.45, in Proposition 14.31.2; Sections 25 and 26, only through Lemma 4.4.1.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Example 4.19, only through Example 14.27.3, where its claims are proved, in Theorem 14.31.6.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: only through Theorem 3.48.7, in Theorems 14.31.4 and 14.31.6.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, Lecture Notes in Math. 2270. Used: only through Theorem 3.48.7, in Theorems 14.31.4 and 14.31.6.
