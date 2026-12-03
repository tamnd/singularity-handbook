---
title: The monomial Jacobian statement beyond dimension 2
nodes: []
sources: [KK05, Kuh10, Tem13, Mat, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement beyond dimension 2

Section 11.6 states the monomial Jacobian statement $\mathrm{MJ}(n, k)$, and Section 11.11 proves it for $n = 2$. This section proves $\mathrm{MJ}(F, \nu)$ for each pair $(F, \nu)$ of $\mathcal{C}(n, k)$ with the transcendence defect $s = 0$, in each dimension $n$ (Theorem 11.13.8). These pairs are the cell 2 for $n \ge 4$, and a part of the cell 1 for $n \le 3$. So the section proves $\mathrm{MJ}$ in the cell 2, and $\mathrm{MJ}(F, \nu)$ for the pairs of $\mathcal{C}(3, k)$ with $s = 0$. The proof has three steps. First, above each model there is a regular local ring whose regular parameters have values that form a basis of the value group. We call it a monomial ring. Second, on a monomial ring each element is a monomial in the parameters times a unit, after a chart of the lattice lemma. Third, the log Jacobian ideal changes in a simple way in such a chart. The first step uses an étale generator over a monomial subfield, as in the proof of Theorem 13.7.5. For $s \ge 1$ the method fails at the first step, and we prove why (Proposition 11.13.11). We reduce $\mathrm{MJ}$ for $s \ge 1$ to a condition on one model (Proposition 11.13.10), and we state the open cases as problems. The section gives no new case of local uniformization or of Target T7.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the cells of Definition 11.1.4, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2 and the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1. A pair $(F, \nu)$ has rank one, so we take its values in $\mathbb{R}$. For a field $M$ with $k \subseteq M \subseteq F$ and $[F : M] < \infty$ we give $M$ the restriction of $\nu$, and we write $\Gamma_M = \nu(M^\times)$. By Proposition 11.2.5, part 1, $(M, \nu) \in \mathcal{C}(n, k)$ with the same $s$. By Proposition 11.2.5, part 4, each local domain $R \subseteq M$ that is essentially of finite type over $k$, has the fraction field $M$ and is dominated by $\nu$, has the residue field $k$ and $\dim R = n$. So Lemma 11.4.1 applies to a regular such $R$ with $\tau = 0$: a regular system of parameters $u_1, \dots, u_n$ is a family of coordinates, and the derivations $\partial_{u_1}, \dots, \partial_{u_n}$ are a basis of $\operatorname{Der}_k(R)$.

We write $e_1, \dots, e_n$ for the standard basis of $\mathbb{Z}^n$. For elements $u_1, \dots, u_n \in M^\times$ and $\beta \in \mathbb{Z}^n$ we write $u^\beta = u_1^{\beta_1} \cdots u_n^{\beta_n}$, a Laurent monomial. The map $\beta \mapsto u^\beta$ is a homomorphism of groups from $\mathbb{Z}^n$ to $M^\times$. For $\gamma = (\gamma_1, \dots, \gamma_n) \in \mathbb{R}^n$ we write $\beta \cdot \gamma = \sum_i\beta_i\gamma_i$. If $\gamma_i = \nu(u_i)$, then $\nu(u^\beta) = \beta \cdot \gamma$. For $\beta \in \mathbb{N}^n$ we write $|\beta| = \beta_1 + \dots + \beta_n$. Each $\beta \in \mathbb{Z}^n$ is $\beta^+ - \beta^-$ with $\beta^+, \beta^- \in \mathbb{N}^n$ of disjoint supports.

We use these results of Volume 5. Lemma 1.1.1: if $A \subseteq A'$ are affine models in a valuation ring with centers $\mathfrak{p}$ and $\mathfrak{p}'$, and $A' \subseteq A_\mathfrak{p}$, then $A'_{\mathfrak{p}'} = A_\mathfrak{p}$. Theorem 2.1.5: the charts of a monomial valuation. Lemma 2.1.4, the lattice lemma: if $\Gamma \cong \mathbb{Z}^r$ is an ordered group and $E \subseteq \Gamma$ is a finite set of elements $\ge 0$, then $\Gamma$ has a basis $m_1, \dots, m_r$ of positive elements such that each element of $E$ lies in $\mathbb{N}m_1 + \dots + \mathbb{N}m_r$. Lemma 11.13.2 also uses Definition 1.3.2 (étale generator), Lemma 1.3.3 and the proof of Theorem 1.3.4.

### Monomial rings

**Definition 11.13.1 (monomial ring).** Let $(M, \nu) \in \mathcal{C}(n, k)$. A *monomial ring* of $(M, \nu)$ is the local ring $R$ at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$ such that $R$ is regular and has a regular system of parameters $u_1, \dots, u_n$ whose values $\gamma_i = \nu(u_i)$ are a basis of $\Gamma_M$ over $\mathbb{Z}$. Such a family $u_1, \dots, u_n$ is a *monomial system* of $R$.

This statement is not in Lean.

A monomial ring exists only if $\Gamma_M \cong \mathbb{Z}^n$, that is, only if $s = 0$. The next lemma proves the converse, above each given model.

**Lemma 11.13.2 (a monomial ring above each model).** Let $(F, \nu) \in \mathcal{C}(n, k)$ with $s = 0$. Let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$, and let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$. Then there is an affine model $A_1$ of $M/k$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$ whose local ring $R$ at the center of $\nu$ is a monomial ring of $(M, \nu)$.

This statement is not in Lean. Two of its inputs are in Lean: Volume 5, Lemma 1.3.3, first part, is `Singularity.IsEtaleGenerator.centerSubring_closure_eq`, and the inclusion of Proposition 13.7.4, part 1, is `Singularity.T6AbhyankarCell.le_henselization_adjoin`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Proposition 13.7.4, which is a result of this project that an outside expert has not read, and the facts on the henselization that Volume 5, Lemma 1.3.3, uses. The proof of Volume 5, Theorem 2.2.1, gives the same étale generator from [Kuh10, Theorem 1.1] (Volume 5, Theorem 2.2.2).

*Proof.* Step 1: a monomial subfield. By Proposition 11.2.5, part 1, $(M, \nu) \in \mathcal{C}(n, k)$ with $s = 0$. By Lemma 11.7.1, part 1, $\Gamma_M \cong \mathbb{Z}^n$. Choose $x_1, \dots, x_n \in M$ whose values are a basis of $\Gamma_M$, and let $K = k(x_1, \dots, x_n)$ with the restriction $\nu_0$ of $\nu$. The valuation $\nu$ of $M$ has rank one, residue field $k$ and rational rank $n = \operatorname{trdeg}_kM$, so it lies in the cell $(n, 0)$ of Definition 13.1.4. By Lemma 13.7.2, the elements $x_i$ are algebraically independent over $k$, $\nu_0$ is the monomial valuation of $K$ with the weights $\nu(x_i)$, the value group of $K$ is $\Gamma_M$, and $M/K$ is finite and immediate. So $e = f = 1$ for $M/K$.

Step 2: an étale generator. By Proposition 13.7.4, part 1, applied to $M$, the henselizations of $M$ and $K$ in an algebraic closure of $M$ are equal. So $M/K$ has the defect 1. The valuation $\nu$ is not trivial, because $n \ge 1$, and the residue extension $k/k$ is separable. By Volume 5, Lemma 1.3.3, second part, there is an étale generator $z$ of $M/K$ at $\nu$. This is the argument of the proof of Theorem 13.7.5. Let $P$ be the minimal polynomial of $z$ over $K$. By Definition 1.3.2 of Volume 5, $P$ is monic with coefficients in $\mathcal{O}_{\nu_0}$. By Volume 5, Lemma 1.3.3, first part, $\mathcal{O}_\nu \cap M = \mathcal{O}_{\nu_0}[z]_\mathfrak{q}$ with $\mathfrak{q} = \mathfrak{m}_\nu \cap \mathcal{O}_{\nu_0}[z]$.

Step 3: a monomial chart of $K$. Write $A = k[a_1, \dots, a_l]$. Each $a_j$ lies in $\mathcal{O}_\nu \cap M$, so $a_j = g_j/h_j$ with $g_j, h_j \in \mathcal{O}_{\nu_0}[z]$ and $h_j \notin \mathfrak{m}_\nu$. Write $g_j$ and $h_j$ as polynomials in $z$ with coefficients in $\mathcal{O}_{\nu_0}$. Let $T \subseteq \mathcal{O}_{\nu_0}$ be the finite set of these coefficients and of the coefficients of $P$. By Volume 5, Theorem 2.1.5, there are Laurent monomials $u_1, \dots, u_n$ in $x$ that form a basis of the group of Laurent monomials in $x$, with $\nu(u_i) > 0$ and $T \subseteq k[u]_{(u)}$, where $k[u] = k[u_1, \dots, u_n]$ is a polynomial ring. The map $\beta \mapsto \nu(x^\beta)$ is an isomorphism from $\mathbb{Z}^n$ onto $\Gamma_M$. The $u_i$ correspond to a basis of $\mathbb{Z}^n$, so their values $\gamma_i$ are a basis of $\Gamma_M$. Also $k(u) = k(x) = K$.

Step 4: the model of $K$. Let $A_0 = k[u][T]$, an affine model of $K/k$ with $k[u] \subseteq A_0 \subseteq k[u]_{(u)} \subseteq \mathcal{O}_{\nu_0}$. The center of $\nu$ on $k[u]$ contains $(u)$, and $(u)$ is a maximal ideal, so the center is $(u)$. By Volume 5, Lemma 1.1.1, the local ring $R_0$ of $A_0$ at the center of $\nu$ is $k[u]_{(u)}$. It is regular, and $u_1, \dots, u_n$ generate its maximal ideal.

Step 5: the model of $M$. Let $B = A_0[z]$. The coefficients of $P$ lie in $T \subseteq A_0$, and $z \in \mathcal{O}_\nu$, so $B$ is an affine model of $M/k$ in $\mathcal{O}_\nu$. The proof of Volume 5, Theorem 1.3.4, applies to $A_0$, $z$ and $P$, because $z$ is an étale generator and $R_0$ is regular. It shows that the local ring $R$ of $B$ at the center of $\nu$ is regular, and that its maximal ideal is $\mathfrak{m}_{R_0}R = (u_1, \dots, u_n)R$. By Proposition 11.2.5, part 4, $\dim R = n$. So $u_1, \dots, u_n$ is a regular system of parameters of $R$. Let $\mathfrak{q}_B$ be the center of $\nu$ on $B$, and let $A_1 = B[a_1, \dots, a_l]$. The elements $g_j$ and $h_j$ lie in $B$, because their coefficients lie in $T$, and $h_j \notin \mathfrak{q}_B$. So $B \subseteq A_1 \subseteq B_{\mathfrak{q}_B}$, and Volume 5, Lemma 1.1.1, shows that $R$ is the local ring of $A_1$ at the center of $\nu$. The ring $A_1$ is an affine model of $M/k$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$. Its local ring $R$ at the center is regular, with the regular system of parameters $u_1, \dots, u_n$, whose values are a basis of $\Gamma_M$. $\square$

**Lemma 11.13.3 (the valuation on a monomial ring).** Let $R$ be a monomial ring of $(M, \nu) \in \mathcal{C}(n, k)$ with a monomial system $u_1, \dots, u_n$, maximal ideal $\mathfrak{m}$ and values $\gamma_i = \nu(u_i)$. Let $\gamma_{\min} = \min_i\gamma_i$.

1. The map $\beta \mapsto \beta \cdot \gamma$ is an isomorphism of groups from $\mathbb{Z}^n$ onto $\Gamma_M$. In particular $\gamma_1, \dots, \gamma_n$ are linearly independent over $\mathbb{Q}$, and $\gamma_{\min} > 0$.
2. Let $P = \sum_\beta c_\beta U^\beta \in k[U_1, \dots, U_n]$ be nonzero. Then $\nu(P(u)) = \min\{\beta \cdot \gamma : c_\beta \ne 0\}$, and exactly one $\beta$ with $c_\beta \ne 0$ has this value.
3. For each $N \ge 1$ the ideal $\mathfrak{m}^N$ is generated by the $u^\alpha$ with $\alpha \in \mathbb{N}^n$ and $|\alpha| = N$, and each of its elements has a value $\ge N\gamma_{\min}$. For each $g \in R$ and $N \ge 1$ there is $P \in k[U_1, \dots, U_n]$ of degree less than $N$ with $g - P(u) \in \mathfrak{m}^N$.
4. Let $g \in R$ with $g \ne 0$, let $N \ge 1$ with $N\gamma_{\min} > \nu(g)$, and let $P$ be as in part 3. Then $P \ne 0$ and $\nu(P(u)) = \nu(g)$. The exponent $\beta_0$ of the term of $P$ of least value lies in $\mathbb{N}^n$, and it is the only $\beta \in \mathbb{Z}^n$ with $\beta \cdot \gamma = \nu(g)$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. The $\gamma_i$ are a basis of $\Gamma_M$, so the map is an isomorphism. A relation over $\mathbb{Q}$ gives a relation over $\mathbb{Z}$ after we clear the denominators, so it is trivial. Each $u_i$ lies in the maximal ideal of $R$, and $\nu$ dominates $R$, so $\gamma_i > 0$.

Part 2. For $c_\beta \ne 0$ we have $\nu(c_\beta) = 0$, so the term $c_\beta u^\beta$ has the value $\beta \cdot \gamma$. By part 1, distinct exponents give distinct values. In a finite sum of terms with distinct values, the value of the sum is the least value of a term, and only one term has it.

Part 3. The ideal $\mathfrak{m}$ is generated by $u_1, \dots, u_n$, so $\mathfrak{m}^N$ is generated by the products of $N$ of them. Such a product $u^\alpha$ has the value $\alpha \cdot \gamma \ge |\alpha|\gamma_{\min} = N\gamma_{\min}$. Each element of $R$ has a value $\ge 0$, so each element of $\mathfrak{m}^N$ has a value $\ge N\gamma_{\min}$. We prove the last claim by induction on $N$. The residue field of $R$ is $k$, so for $N = 1$ there is $c \in k$ with $g - c \in \mathfrak{m}$. Let $g - P(u) \in \mathfrak{m}^N$ with $\deg P < N$. Write $g - P(u) = \sum_{|\alpha| = N}r_\alpha u^\alpha$ with $r_\alpha \in R$, and choose $c_\alpha \in k$ with $r_\alpha - c_\alpha \in \mathfrak{m}$. Then $g - P(u) - \sum_\alpha c_\alpha u^\alpha$ lies in $\mathfrak{m}^{N+1}$, and $P + \sum_\alpha c_\alpha U^\alpha$ has degree less than $N + 1$.

Part 4. By part 3, $\nu(g - P(u)) \ge N\gamma_{\min} > \nu(g)$. So $\nu(P(u)) = \nu(g)$, and in particular $P(u) \ne 0$. By part 2, $\nu(g)$ is the value $\beta_0 \cdot \gamma$ of exactly one term of $P$. Its exponent lies in $\mathbb{N}^n$, because $P$ is a polynomial. By part 1, $\beta_0$ is the only element of $\mathbb{Z}^n$ with this value. $\square$

### Monomial charts

**Definition 11.13.4 (monomial chart).** Let $(M, \nu) \in \mathcal{C}(n, k)$, let $A_1 \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ whose local ring $R$ at the center of $\nu$ is regular, let $u_1, \dots, u_n$ be a regular system of parameters of $R$, and let $1 \le r \le n$. Assume that $\gamma_1 = \nu(u_1), \dots, \gamma_r = \nu(u_r)$ are linearly independent over $\mathbb{Q}$. A *chart datum* is a basis $b_1, \dots, b_r$ of $\mathbb{Z}^r$ such that $b_j \cdot \gamma > 0$ for each $j$, and each $e_i$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_r$. Here $b_j \cdot \gamma = \sum_{i \le r}b_{ji}\gamma_i$. For a chart datum we write $e_i = \sum_jc_{ij}b_j$ with $c_{ij} \in \mathbb{N}$, and we put
$$w_j = u^{b_j} = u_1^{b_{j1}} \cdots u_r^{b_{jr}}, \qquad A' = A_1[w_1, \dots, w_r], \qquad D = \{u_1, \dots, u_r\}, \qquad D' = \{w_1, \dots, w_r\}.$$
The *monomial chart* of the chart datum is $A'$ with its local ring $R'$ at the center of $\nu$ and the set $D'$.

This statement is not in Lean.

Let $B$ be the matrix whose rows are $b_1, \dots, b_r$, and let $C = (c_{ij})$. Then $CB$ is the identity matrix. Since $b_1, \dots, b_r$ is a basis of $\mathbb{Z}^r$, $B$ is invertible over $\mathbb{Z}$, and $C = B^{-1}$ is invertible over $\mathbb{Z}$. The ring $A'$ lies in $\mathcal{O}_\nu$, because $\nu(w_j) = b_j \cdot \gamma > 0$.

**Lemma 11.13.5 (the local ring of a monomial chart).** In Definition 11.13.4:

1. $A'$ is an affine model of $M/k$ with $A_1 \subseteq A' \subseteq \mathcal{O}_\nu$, and $R \subseteq R'$.
2. $u_i = w_1^{c_{i1}} \cdots w_r^{c_{ir}}$ for $i \le r$, and $(c_{i1}, \dots, c_{ir}) \ne 0$.
3. Let $\delta = \sum_ja_jb_j \in \mathbb{Z}^r$ with $a \in \mathbb{N}^r$. Then $u^\delta = w^a$ lies in $R'$. If $\delta \ne 0$, then $u^\delta$ lies in the maximal ideal $\mathfrak{m}'$ of $R'$.
4. $R'$ is a regular local ring of dimension $n$ with the regular system of parameters $w_1, \dots, w_r, u_{r+1}, \dots, u_n$. So $D'$ is a normal crossings divisor of $R'$.
5. The values $\nu(w_1), \dots, \nu(w_r)$ are linearly independent over $\mathbb{Q}$. If $r = n$ and $u_1, \dots, u_n$ is a monomial system of $R$, then $w_1, \dots, w_n$ is a monomial system of $R'$, so $R'$ is a monomial ring.

This statement is not in Lean.

Status: proved in this handbook. The ring $R'$ is a chart of a toric blow-up, and the statement is classical in that form. We give a full proof, and we do not claim that it is new.

*Proof.* Part 1. The ring $A'$ is generated over $k$ by finitely many elements, it contains $A_1$, and it lies in $M$, so its fraction field is $M$. It lies in $\mathcal{O}_\nu$ by the remark after Definition 11.13.4. The center of $\nu$ on $A_1$ is the trace of the center on $A'$, so $R \subseteq R'$.

Part 2. The map $\delta \mapsto u^\delta$ is a homomorphism, so $u_i = u^{e_i} = \prod_j(u^{b_j})^{c_{ij}}$. The vector $(c_{i1}, \dots, c_{ir})$ is not $0$, because $e_i \ne 0$.

Part 3. The first claim is the same computation. If $\delta \ne 0$, then $a \ne 0$, so $u^\delta$ is a product of elements $w_j$ of positive value, and it lies in $\mathfrak{m}_\nu \cap R' = \mathfrak{m}'$.

Part 4. Let $I = (w_1, \dots, w_r, u_{r+1}, \dots, u_n)R'$. Each $w_j$ and each $u_l$ has a positive value, so $I \subseteq \mathfrak{m}'$. By part 2, $u_i \in I$ for $i \le r$. So $\mathfrak{m}_RR' \subseteq I$. Let $y \in A'$. It is a polynomial in $w_1, \dots, w_r$ with coefficients in $A_1$, so $y = a + y_1$ with $a \in A_1$ and $y_1 \in I$. The residue field of $R$ is $k$, so $a = c + a_1$ with $c \in k$ and $a_1 \in \mathfrak{m}_R \subseteq I$. So $y - c \in I$. If $y$ lies in the center of $\nu$ on $A'$, then $c = y - (y - c) \in \mathfrak{m}' \cap k = 0$, and $y \in I$. Each element of $\mathfrak{m}'$ is $y/t$ with such a $y$ and $t \in A'$ outside the center. So $\mathfrak{m}' = I$. The ring $R'$ is a local domain, essentially of finite type over $k$, with fraction field $M$, and $\nu$ dominates it. By Proposition 11.2.5, part 4, $\dim R' = n$. Its maximal ideal is generated by the $n$ elements above, so $R'$ is regular, and these elements are a regular system of parameters [Mat, Section 14].

Part 5. Let $\sum_jq_j\nu(w_j) = 0$ with $q_j \in \mathbb{Q}$. Then $(\sum_jq_jb_j) \cdot \gamma = 0$. The $\gamma_i$ with $i \le r$ are linearly independent over $\mathbb{Q}$, so $\sum_jq_jb_j = 0$, and $q = 0$ because the $b_j$ are a basis. Let $r = n$ and let the $\gamma_i$ be a basis of $\Gamma_M$. By Lemma 11.13.3, part 1, $\beta \mapsto \beta \cdot \gamma$ is an isomorphism from $\mathbb{Z}^n$ onto $\Gamma_M$. It maps the basis $b_1, \dots, b_n$ to a basis $\nu(w_1), \dots, \nu(w_n)$ of $\Gamma_M$. With part 4 this shows that $w_1, \dots, w_n$ is a monomial system of $R'$. $\square$

**Lemma 11.13.6 (the log Jacobian ideal in a monomial chart).** In Definition 11.13.4, let $f \in R$. Then
$$J_{D'}(f) = J_D(f)R'.$$

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It extends the formula for the blow-up of a stratum (Lemma 11.6.6, part 1) and for one quadratic transform (Lemma 11.11.3) to the charts of the lattice lemma. The computation is elementary, and we do not claim that it is new.

*Proof.* Let $\delta_i = u_i\partial_{u_i}$ for $i \le r$, where $\partial_{u_1}, \dots, \partial_{u_n}$ are the derivations of $R$ for the coordinates $u$. Let $\partial'_{w_1}, \dots, \partial'_{w_r}, \partial'_{u_{r+1}}, \dots, \partial'_{u_n}$ be the derivations of $R'$ for the coordinates of Lemma 11.13.5, part 4, and let $\varepsilon_j = w_j\partial'_{w_j}$. By Lemma 11.4.1, part 4, all these derivations extend in a unique way to $k$-derivations of $M$, and $\operatorname{Der}_k(M)$ has the basis $\partial_{u_1}, \dots, \partial_{u_n}$ over $M$. So a $k$-derivation $\eta$ of $M$ is fixed by its values at $u_1, \dots, u_n$, and $\eta = \sum_i\eta(u_i)\partial_{u_i}$.

We compute these values. For $i \le r$, Lemma 11.13.5, part 2, gives $u_i = \prod_lw_l^{c_{il}}$, so $\varepsilon_j(u_i) = c_{ij}u_i$ and $\partial'_{u_l}(u_i) = 0$ for $l > r$. For $m > r$ the element $u_m$ is a coordinate of $R'$, so $\varepsilon_j(u_m) = 0$, and $\partial'_{u_l}(u_m)$ is $1$ for $l = m$ and $0$ otherwise. So
$$\varepsilon_j = \sum_{i=1}^rc_{ij}\,\delta_i \quad (1 \le j \le r), \qquad \partial'_{u_l} = \partial_{u_l} \quad (r < l \le n).$$
By Lemma 11.4.3, part 2, $J_{D'}(f)$ is generated by the elements $\varepsilon_j(f)$ and $\partial'_{u_l}(f)$, and $J_D(f)$ is generated by the elements $\delta_i(f)$ and $\partial_{u_l}(f)$. The vector of the $\varepsilon_j(f)$ is the transpose of $C$ times the vector of the $\delta_i(f)$. The matrix $C$ is invertible over $\mathbb{Z}$, so each $\delta_i(f)$ is a combination of the $\varepsilon_j(f)$ with integer coefficients. So both families generate the same ideal of $R'$. $\square$

### The statement for s = 0

**Lemma 11.13.7 (monomialization in a monomial ring).** Let $R$ be a monomial ring of $(M, \nu) \in \mathcal{C}(n, k)$, the local ring of an affine model $A_1$, with a monomial system $u_1, \dots, u_n$, and let $g_1, \dots, g_m \in R$ be nonzero, with $m \ge 1$. Then there is a chart datum $b_1, \dots, b_n$ with $r = n$ such that in its monomial chart $R'$ each $g_j$ is $w^{\alpha_j}v_j$ with $\alpha_j \in \mathbb{N}^n$ and a unit $v_j$ of $R'$. There is also an index $j_0$ with $\alpha_j - \alpha_{j_0} \in \mathbb{N}^n$ for each $j$, and
$$(g_1, \dots, g_m)R' = w^{\alpha_{j_0}}R'.$$

This statement is not in Lean. The lattice lemma that the proof uses is `Singularity.latticeLemma`.

Status: result of this project, not in a journal. No outside referee has read this proof. For one element it is close to the proof of Volume 5, Theorem 2.1.5, and we do not claim that it is new.

*Proof.* Let $\gamma_i = \nu(u_i)$ and $\gamma_{\min} = \min_i\gamma_i$. Choose $N \ge 1$ with $N\gamma_{\min} > \nu(g_j)$ for each $j$. By Lemma 11.13.3, part 4, for each $j$ there are a nonzero polynomial $P_j$ of degree less than $N$ with $g_j - P_j(u) \in \mathfrak{m}_R^N$, and an exponent $\beta_j \in \mathbb{N}^n$ of a term of $P_j$ with $\beta_j \cdot \gamma = \nu(g_j)$. The term of $P_j$ with the exponent $\beta_j$ is the only term of least value. Choose $j_0$ with $\nu(g_{j_0}) \le \nu(g_j)$ for each $j$. Let $E \subseteq \mathbb{Z}^n$ be the finite set of the following vectors:

- $e_1, \dots, e_n$;
- $\beta - \beta_j$, for each $j$ and each exponent $\beta$ of a term of $P_j$;
- $\alpha - \beta_j$, for each $j$ and each $\alpha \in \mathbb{N}^n$ with $|\alpha| = N$;
- $\beta_j - \beta_{j_0}$, for each $j$.

Each $\delta \in E$ has $\delta \cdot \gamma \ge 0$. For the first kind, $\gamma_i > 0$. For the second kind, $\beta_j$ has the least value among the exponents of $P_j$. For the third kind, $\alpha \cdot \gamma \ge N\gamma_{\min} > \nu(g_j) = \beta_j \cdot \gamma$. For the fourth kind, $\nu(g_j) \ge \nu(g_{j_0})$.

By Lemma 11.13.3, part 1, $\beta \mapsto \beta \cdot \gamma$ is an isomorphism of $\mathbb{Z}^n$ onto the ordered group $\Gamma_M \subseteq \mathbb{R}$. The lattice lemma, applied to $\Gamma_M$ and the image of $E$, gives a basis of $\Gamma_M$ of positive elements such that the image of each element of $E$ is a combination of the basis with coefficients in $\mathbb{N}$. Let $b_1, \dots, b_n \in \mathbb{Z}^n$ be the preimages of this basis. They are a basis of $\mathbb{Z}^n$, $b_l \cdot \gamma > 0$, and each $\delta \in E$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_n$, because the map is injective. In particular each $e_i$ lies there, so $b_1, \dots, b_n$ is a chart datum with $r = n$. Let $R'$ be its monomial chart, with maximal ideal $\mathfrak{m}'$.

Fix $j$, and write $P_j = \sum_\beta c_\beta U^\beta$ with $c_j = c_{\beta_j} \ne 0$. Then
$$P_j(u) = u^{\beta_j}\Big(c_j + \sum_{\beta \ne \beta_j}c_\beta u^{\beta - \beta_j}\Big).$$
Each $\beta - \beta_j$ in this sum is a nonzero element of $E$, so $u^{\beta - \beta_j} \in \mathfrak{m}'$ by Lemma 11.13.5, part 3. By Lemma 11.13.3, part 3, $g_j - P_j(u) = \sum_{|\alpha| = N}r_\alpha u^\alpha$ with $r_\alpha \in R \subseteq R'$. Here $u^\alpha = u^{\beta_j}u^{\alpha - \beta_j}$, and $\alpha - \beta_j$ is a nonzero element of $E$, because its value is positive. So $u^{\alpha - \beta_j} \in \mathfrak{m}'$. Together, $g_j = u^{\beta_j}v_j$ with $v_j \in c_j + \mathfrak{m}'$, and $v_j$ is a unit of $R'$, because $c_j \ne 0$.

The vector $\beta_j$ lies in $\mathbb{N}^n$, and each $e_i$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_n$. So $\beta_j = \sum_l\alpha_{jl}b_l$ with $\alpha_j \in \mathbb{N}^n$, and $u^{\beta_j} = w^{\alpha_j}$ by Lemma 11.13.5, part 3. The vector $\beta_j - \beta_{j_0} = \sum_l(\alpha_{jl} - \alpha_{j_0l})b_l$ lies in $E$, so its coordinates in the basis $b$ are in $\mathbb{N}$. So $\alpha_j - \alpha_{j_0} \in \mathbb{N}^n$. Then $g_j = w^{\alpha_{j_0}} \cdot w^{\alpha_j - \alpha_{j_0}}v_j$, and $g_{j_0} = w^{\alpha_{j_0}}v_{j_0}$ with a unit $v_{j_0}$. This gives the last claim. $\square$

**Theorem 11.13.8 (MJ for the pairs with $s = 0$).** Let $n \ge 1$, and let $(F, \nu) \in \mathcal{C}(n, k)$ with $s = 0$. Then $\mathrm{MJ}(F, \nu)$ holds. More exactly, let $M$, $A$ and $f$ be as in Definition 11.6.1, and let $A_1$ and $R$ be as in Lemma 11.13.2, with a monomial system $u_1, \dots, u_n$. Then there is a chart datum with $r = n$ whose monomial chart $A' = A_1[w_1, \dots, w_n]$, $R'$, $D' = \{w_1, \dots, w_n\}$ satisfies $J_{D'}(f) = w^\alpha R'$ for some $\alpha \in \mathbb{N}^n$. The ring $R'$ is again a monomial ring.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It proves Problem 11.6.5 for the pairs with $s = 0$, in each dimension. It rests on Lemma 11.13.2, and so on Proposition 13.7.4, or on [Kuh10] through Volume 5, Theorem 2.2.2. We do not know if the statement is in the literature.

*Proof.* Lemma 11.13.2 gives $A_1$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$ and a monomial ring $R$ with a monomial system $u_1, \dots, u_n$. Let $D = \{u_1, \dots, u_n\}$. It is a normal crossings divisor of $R$, and the coordinates $u$ are adapted to it, with no further coordinates. By Lemma 11.4.3, part 2, $J_D(f)$ is generated by $g_i = u_i\partial_{u_i}(f)$, $1 \le i \le n$. Here $f \in A \subseteq R$, the fraction field of $R$ is $M$, and $f \notin M^p$. By Lemma 11.4.3, part 4, $J_D(f) \ne 0$, so some $g_i$ is not $0$. Apply Lemma 11.13.7 to the nonzero $g_i$. It gives a chart datum with $r = n$ and $\alpha \in \mathbb{N}^n$ such that $J_D(f)R' = w^\alpha R'$. By Lemma 11.13.3, part 1, the values $\gamma_1, \dots, \gamma_n$ are linearly independent over $\mathbb{Q}$, so Lemma 11.13.6 applies with $r = n$, and $J_{D'}(f) = J_D(f)R' = w^\alpha R'$. By Lemma 11.13.5, $A'$ is an affine model of $M/k$ with $A \subseteq A' \subseteq \mathcal{O}_\nu$, its local ring $R'$ at the center of $\nu$ is a monomial ring, and $D'$ is a normal crossings divisor of $R'$. This is $\mathrm{MJ}(F, \nu)$ for $M$, $A$ and $f$. $\square$

The proof uses no property of the step $M(f^{1/p})/M$. By Lemma 11.7.1, part 3, each step with $s = 0$ is in case R, so the steps of defect of Section 11.6 do not occur. By Proposition 11.4.7, on $R'$ the element $f$ has the form (A) or (B): it is monomial modulo $p$-th powers.

**Corollary 11.13.9 (MJ in the cell 2 and for $n = 3$).**

1. $\mathrm{MJ}$ holds in the cell 2, for each $n \ge 4$.
2. $\mathrm{MJ}(F, \nu)$ holds for each pair $(F, \nu) \in \mathcal{C}(3, k)$ with $s = 0$.
3. Each pair of the cell 2 has local uniformization, and T7$^{\mathrm{rc}}$ and T7 hold in the cell 2.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1 and 2 are new in this handbook. The conclusions of part 3 are known: they are Theorem 11.7.4. The proof of part 3 here is a second proof. It uses Temkin's theorem [Tem13] through Proposition 11.6.2.

*Proof.* Parts 1 and 2 are Theorem 11.13.8, because the cell 2 is the set of the pairs with $n \ge 4$ and $s = 0$ (Definition 11.1.4). Part 3 follows from part 1 and Corollary 11.6.4, part 2. $\square$

Part 3 gives no new case. Theorem 11.13.8 uses the étale generator of Lemma 11.13.2, and this is the main step of the proof of local uniformization in Theorem 13.7.5. The new content is the statement $\mathrm{MJ}$ for these pairs. With Proposition 11.6.3 and Theorem 11.11.9, $\mathrm{MJ}(F, \nu)$ is now proved for each pair with $n \le 2$, and for each pair with $s = 0$.

### A reduction for s ≥ 1, and the obstacle

The proof of Theorem 11.13.8 has two parts. Lemma 11.13.7 makes the generators of $J_D(f)$ into monomials times units, and the lattice lemma then makes the ideal principal. The second part works for each $s$.

**Proposition 11.13.10 (a reduction of MJ).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $M$, $A$ and $f$ be as in Definition 11.6.1. Assume that there are an affine model $A_1$ of $M/k$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$ whose local ring $R$ at the center of $\nu$ is regular, a regular system of parameters $u_1, \dots, u_n$ of $R$ and $r$ with $0 \le r \le n$, such that:

1. the values $\nu(u_1), \dots, \nu(u_r)$ are linearly independent over $\mathbb{Q}$;
2. for $D = \{u_1, \dots, u_r\}$ the ideal $J_D(f)$ is generated by elements $u^{\beta_1}v_1, \dots, u^{\beta_m}v_m$ with $\beta_j \in \mathbb{N}^r$ and units $v_j$ of $R$.

Then $\mathrm{MJ}(F, \nu)$ holds for $M$, $A$ and $f$. A model with these properties has $r \le n - s$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Since $f \notin M^p$, Lemma 11.4.3, part 4, gives $J_D(f) \ne 0$, so $m \ge 1$. If $r = 0$, then $D = \emptyset$, each generator is a unit, and $J_\emptyset(f) = R$. This is $\mathrm{MJ}$ with $A' = A_1$, $D = \emptyset$ and $\alpha$ empty. Let $r \ge 1$, and let $\gamma_i = \nu(u_i)$. Choose $j_0$ with $\beta_{j_0} \cdot \gamma \le \beta_j \cdot \gamma$ for each $j$. By part 1, the group $\Gamma' = \mathbb{Z}\gamma_1 + \dots + \mathbb{Z}\gamma_r \subseteq \mathbb{R}$ is free with the basis $\gamma_1, \dots, \gamma_r$, and $\beta \mapsto \beta \cdot \gamma$ is an isomorphism from $\mathbb{Z}^r$ onto $\Gamma'$. Apply the lattice lemma to $\Gamma'$ and the image of $E = \{e_1, \dots, e_r\} \cup \{\beta_j - \beta_{j_0} : 1 \le j \le m\}$, whose elements have values $\ge 0$. As in the proof of Lemma 11.13.7, this gives a chart datum $b_1, \dots, b_r$ such that each element of $E$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_r$. In its monomial chart, $u^{\beta_j} = w^{\alpha_j}$ with $\alpha_j \in \mathbb{N}^r$ and $\alpha_j - \alpha_{j_0} \in \mathbb{N}^r$, by Lemma 11.13.5, part 3. So $J_D(f)R' = w^{\alpha_{j_0}}R'$. By Lemma 11.13.6, $J_{D'}(f) = w^{\alpha_{j_0}}R'$. By Lemma 11.13.5, parts 1 and 4, this is $\mathrm{MJ}(F, \nu)$ for $M$, $A$ and $f$. The last claim holds because $r$ elements of $\Gamma_M$ that are linearly independent over $\mathbb{Q}$ have $r \le \operatorname{rr}\Gamma_M = n - s$, by Proposition 11.2.5, part 1. $\square$

For $s = 0$ the proof of Theorem 11.13.8 reaches the hypothesis with $r = n$. For $s \ge 1$ the hypothesis allows at most $n - s$ parameters in $D$, and the generators $\partial_{u_l}(f)$ for $l > r$ must also become monomials in $D$ times units. This bound holds only for the divisor of Proposition 11.13.10. The divisor $D$ of Definition 11.6.1 may contain parameters whose values are linearly dependent over $\mathbb{Q}$. In Example 11.11.17, where $n = 2$ and $s = 1$, the divisor $D = \{t, u - c_0\}$ gives $J_D(u) = (t\partial_tu, (u - c_0)\partial_{u - c_0}u) = (u - c_0)R_0$, a monomial in $D$. The next proposition shows where the method of Lemma 11.13.7 breaks.

**Proposition 11.13.11 (parameters with dependent values).** Let $(M, \nu) \in \mathcal{C}(n, k)$, and let $R$ be a regular local ring at the center of $\nu$ on an affine model of $M/k$ in $\mathcal{O}_\nu$, with a regular system of parameters $u_1, \dots, u_n$ and values $\gamma_i = \nu(u_i)$.

1. Let $\beta \in \mathbb{Z}^n$ be nonzero with $\beta \cdot \gamma = 0$. Then $\beta^+ \ne \beta^-$, and there is $c \in k^\times$ such that the nonzero polynomial $P = U^{\beta^+} - cU^{\beta^-}$ has two terms of the value $\beta^+ \cdot \gamma$ and $\nu(P(u)) > \beta^+ \cdot \gamma$. So the conclusion of Lemma 11.13.3, part 2, fails for $R$, $u$ and $P$, and the uniqueness in Lemma 11.13.3, part 4, fails for $R$, $u$ and $g = u^{\beta^+}$.
2. If $s \ge 1$, then such a $\beta$ exists for each $R$ and each regular system of parameters. In particular $(M, \nu)$ has no monomial ring.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. Since $\beta \ne 0$ and $\beta^+$ and $\beta^-$ have disjoint supports, $\beta^+ \ne \beta^-$, so $P \ne 0$. The elements $u^{\beta^+}$ and $u^{\beta^-}$ of $R$ have the same value $\beta^+ \cdot \gamma = \beta^- \cdot \gamma$. So $q = u^{\beta^+}/u^{\beta^-}$ is a unit of $\mathcal{O}_\nu$. The residue field of $(M, \nu)$ is $k$, so there is $c \in k^\times$ with $\nu(q - c) > 0$. Then $P(u) = u^{\beta^-}(q - c)$ has a value larger than $\beta^- \cdot \gamma = \beta^+ \cdot \gamma$. The two terms of $P$ have this value, so $\nu(P(u))$ is not the least value of a term, and the least value is taken by two terms. Let $g = u^{\beta^+}$. Then $\nu(g) = \beta^+ \cdot \gamma = \beta^- \cdot \gamma$, and $\beta^+ \ne \beta^-$. So two elements of $\mathbb{Z}^n$ have the value $\nu(g)$, and the uniqueness in Lemma 11.13.3, part 4, fails.

Part 2. By Proposition 11.2.5, part 1, $\operatorname{rr}\Gamma_M = n - s < n$. So the $n$ values $\gamma_i$ are linearly dependent over $\mathbb{Q}$. A relation over $\mathbb{Q}$ gives a nonzero $\beta \in \mathbb{Z}^n$ with $\beta \cdot \gamma = 0$, after we clear the denominators. A monomial ring would have a monomial system with values that are linearly independent over $\mathbb{Q}$ (Lemma 11.13.3, part 1). $\square$

So for $s \ge 1$ the leading term of an element of $R$ is not defined by its value, and Lemma 11.13.7 has no analogue with this proof. The element $P(u)$ of part 1 is a binomial in the parameters, and its value is larger than the value of each of its two terms. So the proof of Lemma 11.13.7, which reads the monomial of an element off its term of least value, does not apply to it. To continue one must change the parameters, and the change is the approximation problem of Section 11.6.

**Problem 11.13.12 (MJ for $s \ge 1$).** Let $n \ge 3$, and let $(F, \nu) \in \mathcal{C}(n, k)$ with $s \ge 1$. Prove $\mathrm{MJ}(F, \nu)$. By Proposition 11.13.10 it is enough to find, for each $M$, $A$ and $f$ of Definition 11.6.1, a model $A_1$, parameters $u$ and $r \le n - s$ with the properties 1 and 2 of Proposition 11.13.10.

Status: open for $n \ge 4$, as a part of Problem 11.6.5. For $n = 3$ this handbook does not prove it, and we do not know a proof. For $n = 2$ the statement holds by Theorem 11.11.9. Theorem 11.14.12 proves it for each pair with $\Gamma_F \cong \mathbb{Z}$, and Corollary 11.14.11 reduces it to the existence of arc charts (Problem 11.14.15). Corollary 11.15.8 shows that arc charts do not exist for some pairs with $s = 1$ and a finitely generated value group, so this reduction does not cover all such pairs. This statement is not in Lean.

The cell 3, where $s = 1$ and the value group is finitely generated, is a part of Problem 11.13.12. Local uniformization and Target T7 are known there (Theorem 11.7.5), but $\mathrm{MJ}$ is not known to us. Proposition 11.13.11 applies to it, because $s = 1$.

**Problem 11.13.13 (the rest of $\mathrm{MJ}(3, k)$).** Prove $\mathrm{MJ}(F, \nu)$ for each pair $(F, \nu) \in \mathcal{C}(3, k)$ with $s \in \{1, 2\}$.

Status: open in this handbook. We do not know a proof. Corollary 11.14.13 proves the case $s = 2$ with $\Gamma_F \cong \mathbb{Z}$. The case $s = 1$, and the case $s = 2$ with a value group that is not finitely generated, stay open. Section 11.17 treats the second case: Theorem 11.17.5 gives the data of $\mathrm{MJ}$ along a curve of high contact, and Problem 11.17.8 states what stays open. This statement is not in Lean.

A pair of $\mathcal{C}(3, k)$ has $\operatorname{rr}\Gamma \ge 1$, so $s \le 2$. By Theorem 11.13.8, a solution of Problem 11.13.13 gives $\mathrm{MJ}(3, k)$, the case $n = 3$ of Problem 11.6.5. A solution of Problem 11.11.14 gives $\mathrm{MJ}(3, k)$ too, and so it solves Problem 11.13.13. We do not know whether the monomial charts of this section arise by the permitted blow-ups of Proposition 11.11.12, so we do not claim that Theorem 11.13.8 gives parts 1 and 2 of that proposition for $s = 0$.

### Worked examples

**Example 11.13.14 (a chart that is a blow-up of a stratum).** Let $F = M = k(x, y, z)$, and let $\nu$ be the monomial valuation with $\nu(x) = 1$, $\nu(y) = \sqrt{2}$ and $\nu(z) = \sqrt{3}$. These numbers are linearly independent over $\mathbb{Q}$, so the value group is $\mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3}$, the residue field is $k$, and $(F, \nu) \in \mathcal{C}(3, k)$ with $s = 0$. Let $A = k[x, y, z]$. Its center is $(x, y, z)$, and $R = k[x, y, z]_{(x, y, z)}$ is a monomial ring with the monomial system $x, y, z$. Let $f = x + y$. Then $\partial_yf = 1$, so $df \ne 0$ and $f \notin M^p$. For $D = \{x, y, z\}$, Lemma 11.4.3, part 2, gives $J_D(f) = (x, y, 0) = (x, y)R$. This prime ideal has height 2, so it is not principal. The nonzero generators $g_1 = x$ and $g_2 = y$ are monomials, so we can take $P_1 = X$ and $P_2 = Y$ in Lemma 11.13.7, with $\beta_1 = e_1$, $\beta_2 = e_2$ and $j_0 = 1$. Then $g_j = P_j(u)$, the vectors of the second kind in $E$ are $0$, and the vectors of the third kind are not needed, because $g_j - P_j(u) = 0$. So it is enough to put $e_1, e_2, e_3$ and $\beta_2 - \beta_1$ into the $\mathbb{N}$-span. A chart datum that puts $e_1, e_2, e_3$ and $e_2 - e_1$ into the $\mathbb{N}$-span is $b_1 = e_1$, $b_2 = e_2 - e_1$, $b_3 = e_3$, with the values $1$, $\sqrt{2} - 1$ and $\sqrt{3}$, all positive. Then $w_1 = x$, $w_2 = y/x$, $w_3 = z$, and $e_2 = b_1 + b_2$. The chart is $A' = k[x, y/x, z]$ with the center $(x, y/x, z)$. In $R'$ we have $f = w_1(1 + w_2)$. Directly, $w_1\partial_{w_1}f = w_1(1 + w_2)$, $w_2\partial_{w_2}f = w_1w_2$ and $w_3\partial_{w_3}f = 0$, so $J_{D'}(f) = w_1(1 + w_2, w_2)R' = w_1R'$, because $1 + w_2$ is a unit. Lemma 11.13.6 gives the same: $J_D(f)R' = (w_1, w_1w_2)R' = w_1R'$. This chart is the chart of the blow-up of the stratum $x = y = 0$ of $D$ that contains the center of $\nu$.

This statement is not in Lean.

**Example 11.13.15 (a chart that is not one blow-up).** Let $p \ge 5$, and let $F$, $\nu$, $A$ and $R$ be as in Example 11.13.14. Let $f = y^2 + x^3z$. Then $\partial_yf = 2y \ne 0$, so $f \notin M^p$. For $D = \{x, y, z\}$ the generators are $x\partial_xf = 3x^3z$, $y\partial_yf = 2y^2$ and $z\partial_zf = x^3z$. Since $2$ and $3$ are units, $J_D(f) = (y^2, x^3z)R$. The two generators have no common prime factor in the factorial ring $R$, and the ideal lies in the maximal ideal, so it is not principal. The values are $\nu(y^2) = 2\sqrt{2}$ and $\nu(x^3z) = 3 + \sqrt{3}$, so $\beta_{j_0} = (0, 2, 0)$, and the other exponent is $(3, 0, 1)$. We need a chart datum that puts $e_1, e_2, e_3$ and $(3, -2, 1)$ into the $\mathbb{N}$-span. Take
$$b_1 = (-1, 1, 0), \qquad b_2 = (3, -2, 0), \qquad b_3 = (0, 0, 1).$$
The determinant of the matrix with these rows is $(-1)(-2) - 1 \cdot 3 = -1$, so they are a basis of $\mathbb{Z}^3$. Their values are $\sqrt{2} - 1$, $3 - 2\sqrt{2}$ and $\sqrt{3}$, all positive. We have $e_1 = 2b_1 + b_2$, $e_2 = 3b_1 + b_2$, $e_3 = b_3$ and $(3, -2, 1) = b_2 + b_3$. So $w_1 = y/x$, $w_2 = x^3/y^2$, $w_3 = z$, with $x = w_1^2w_2$ and $y = w_1^3w_2$. The chart is $A' = k[w_1, w_2, w_3]$, because $x$ and $y$ are monomials in $w$. In $R'$,
$$f = w_1^6w_2^2 + w_1^6w_2^3w_3 = w_1^6w_2^2(1 + w_2w_3).$$
Lemma 11.13.6 gives $J_{D'}(f) = (y^2, x^3z)R' = (w_1^6w_2^2, w_1^6w_2^3w_3)R' = w_1^6w_2^2R'$. We check it directly. We get $w_1\partial_{w_1}f = 6f$, $w_2\partial_{w_2}f = w_1^6w_2^2(2 + 3w_2w_3)$ and $w_3\partial_{w_3}f = w_1^6w_2^3w_3$. The elements $6(1 + w_2w_3)$ and $2 + 3w_2w_3$ are units, because $p \ge 5$. So $J_{D'}(f) = w_1^6w_2^2R'$. The matrix $C$ has the rows $(2, 1, 0)$, $(3, 1, 0)$ and $(0, 0, 1)$, so Lemma 11.13.6 says $\varepsilon_1 = 2\delta_x + 3\delta_y$, $\varepsilon_2 = \delta_x + \delta_y$ and $\varepsilon_3 = \delta_z$. Indeed $\varepsilon_1f = 6x^3z + 6y^2 = 6f$. In the plane $z = 0$ this is the chart $k[y/x, x^3/y^2]$ of Example 11.11.15, which needed three quadratic transforms.

This statement is not in Lean.

**Example 11.13.16 (the choice of the monomial system).** Let $p$ be odd, and let $F = M = k(x, y, z)$. Let $s = y - x$, and let $\nu$ be the monomial valuation in $x, s, z$ with $\nu(x) = 1$, $\nu(s) = \sqrt{2}$ and $\nu(z) = \sqrt{3}$. Let $A = k[x, y, z]$ and $f = y^2 + x^3z$, as in Example 11.13.15. The center of $\nu$ on $A$ is $(x, y, z)$, and $R = k[x, y, z]_{(x, y, z)}$. The values of $x, y, z$ are $1, 1, \sqrt{3}$, so $x, y, z$ is not a monomial system: with $\beta = e_2 - e_1$ and $c = 1$, Proposition 11.13.11, part 1, gives $\nu(y - x) = \sqrt{2} > 1$. The system $x, s, z$ is a monomial system of the same ring $R$. In it $f = x^2 + 2xs + s^2 + x^3z$, and for $D = \{x, s, z\}$ the generators of $J_D(f)$ are
$$g_1 = x\partial_xf = 2x^2 + 2xs + 3x^3z, \qquad g_2 = s\partial_sf = 2xs + 2s^2, \qquad g_3 = z\partial_zf = x^3z.$$
Their leading exponents are $\beta_1 = (2, 0, 0)$, $\beta_2 = (1, 1, 0)$ and $\beta_3 = (3, 0, 1)$, with the values $2$, $1 + \sqrt{2}$ and $3 + \sqrt{3}$, so $j_0 = 1$. The differences that matter are $(-1, 1, 0)$ and $(1, 0, 1)$. The chart datum $b_1 = e_1$, $b_2 = e_2 - e_1$, $b_3 = e_3$ has the values $1$, $\sqrt{2} - 1$, $\sqrt{3}$, and it puts these vectors into the $\mathbb{N}$-span: $(-1, 1, 0) = b_2$ and $(1, 0, 1) = b_1 + b_3$. So $w = (x, t, z)$ with $t = s/x = y/x - 1$, and $A' = k[x, y/x, z]$. Its center is $(x, y/x - 1, z)$. This is not the origin of the chart of $y/x$. In $R'$,
$$g_1 = x^2(2 + 2t + 3xz), \qquad g_2 = 2x^2t(1 + t), \qquad g_3 = x^3z,$$
and $2 + 2t + 3xz$ is a unit. So $J_{D'}(f) = x^2R'$. Directly, $f = x^2((1 + t)^2 + xz)$. Since $x \in D'$, each log derivation $\delta$ of $R'$ maps $x^2R'$ into itself: $\delta(x) = xa$ with $a \in R'$, so $\delta(x^2h) = x^2(2ah + \delta h)$. So $J_{D'}(f) \subseteq x^2R'$. In the coordinates $x, t, z$ of $R'$ we get $x\partial_xf = x^2(2(1 + t)^2 + 3xz)$, which is $x^2$ times a unit. So $J_{D'}(f) = x^2R'$. The same $f$ and the same $R$ lead to two different charts in Examples 11.13.15 and 11.13.16, because the valuations differ and so the leading exponents differ.

This statement is not in Lean.

### Exercises

1. In Example 11.13.15, compute $\varepsilon_2f$ and $\varepsilon_3f$ from the formulas $\varepsilon_2 = \delta_x + \delta_y$ and $\varepsilon_3 = \delta_z$, and compare them with the direct computation in $R'$. Hint: $\varepsilon_2f = 3x^3z + 2y^2 = w_1^6w_2^2(2 + 3w_2w_3)$.
2. Let $R$ be the regular local ring at the center of $\nu$ on an affine model $A_1 \subseteq \mathcal{O}_\nu$, with a regular system of parameters $u_1, \dots, u_n$ such that $u_1 \in A_1$, and let $r = 2$ with $0 < \gamma_1 < \gamma_2$ and $\gamma_1, \gamma_2$ linearly independent over $\mathbb{Q}$. Show that $b_1 = e_1$, $b_2 = e_2 - e_1$ is a chart datum, that $A' = A_1[u_2/u_1]$, and that $D' = \{u_1, u_2/u_1\}$. Show that $b_1 = e_1 - e_2$, $b_2 = e_2$ is not a chart datum. Hint: $(e_1 - e_2) \cdot \gamma < 0$.
3. In Example 11.13.16, show directly that $P = Y - X$ has $\nu(P(x, y, z)) > \min(\nu(x), \nu(y))$, and explain why $y$ has no leading exponent in the system $x, y, z$. Then find the leading exponent of $y$ in the system $x, s, z$. Hint: $y = x + s$, and the leading exponent is $e_1$.
4. Let $(F, \nu) \in \mathcal{C}(n, k)$. Show that $s = 0$ if and only if $(F, \nu)$ has a monomial ring. Hint: for one direction use Lemma 11.13.2 with $M = F$ and any affine model in $\mathcal{O}_\nu$. For the other, a basis of $\Gamma_F$ with $n$ elements gives $\operatorname{rr}\Gamma_F = n$.
5. Let $t$, $u = \sum_{i \ge 0}c_it^{pi}$, $F = k(t, u)$, $\nu$ and $R_0$ be as in Example 11.11.17, so $s = 1$. Let $i_0 \ge 1$ be the least index with $c_{i_0} \ne 0$. Show that $\nu(u - c_0) = pi_0$, find $\beta$ and $c$ of Proposition 11.13.11 for the parameters $t, u - c_0$, and write down the element $P(u)$. Hint: $\beta = (pi_0, -1)$, $c = c_{i_0}^{-1}$, and $P(u) = t^{pi_0} - c_{i_0}^{-1}(u - c_0)$.

### What this section does not prove

- It does not prove $\mathrm{MJ}(3, k)$. It proves $\mathrm{MJ}(F, \nu)$ for the pairs of $\mathcal{C}(3, k)$ with $s = 0$. It does not prove the pairs with $s \in \{1, 2\}$ (Problem 11.13.13). Theorem 11.14.12 proves the pairs with $\Gamma \cong \mathbb{Z}$, and these have $s = 2$.
- It does not prove $\mathrm{MJ}(n, k)$ for any $n \ge 4$. It proves $\mathrm{MJ}$ in the cell 2. It does not prove $\mathrm{MJ}$ in the cells 3, 4 and 5 (Problems 11.13.12 and 11.6.5). Theorem 11.14.12 proves it in the part of the cell 5 with $\Gamma \cong \mathbb{Z}$. In particular it does not prove $\mathrm{MJ}$ for the pairs of rank one with a finitely generated value group and $s \ge 1$. Proposition 11.13.11 shows why the method fails there.
- It gives no new case of local uniformization or of Target T7. Corollary 11.13.9, part 3, reproves Theorem 11.7.4.
- It does not show that the models of Theorem 11.13.8 arise by blow-ups in regular centers, or by the permitted blow-ups of Proposition 11.11.12. It does not solve Problem 11.11.14.
- It does not prove Proposition 13.7.4, Volume 5, Lemmas 1.3.3 and 2.1.4, Volume 5, Theorem 2.1.5, or [Kuh10, Theorem 1.1]. It uses them.

### Status

- Definitions 11.13.1 and 11.13.4 are definitions of this section.
- Lemmas 11.13.3 and 11.13.5 and Proposition 11.13.11 are proved here in full. They are elementary, and we do not claim that they are new.
- Lemmas 11.13.2, 11.13.6 and 11.13.7, Theorem 11.13.8, Corollary 11.13.9 and Proposition 11.13.10 are results of this project, proved here in full. They are not in a journal. No outside referee has read these proofs. Lemma 11.13.2 rests on Proposition 13.7.4, which an outside expert has not read, or on [Kuh10] through Volume 5, Theorem 2.2.2.
- Theorem 11.13.8 proves Problem 11.6.5 for the pairs with $s = 0$, in each dimension. Corollary 11.13.9 proves $\mathrm{MJ}$ in the cell 2 and for the pairs of $\mathcal{C}(3, k)$ with $s = 0$.
- Problems 11.13.12 and 11.13.13 are open in this handbook.
- Examples 11.13.14, 11.13.15 and 11.13.16 are elementary computations, checked by hand.
- A referee check of this section read each proof again. It found no gap in Lemmas 11.13.2 to 11.13.7, Theorem 11.13.8, Corollary 11.13.9 or Proposition 11.13.10. It added the missing hypothesis $u_1 \in A_1$ to Exercise 2, completed the proof of Proposition 11.13.11, part 1, replaced an unproved claim in the remark after it, and completed the direct checks in Examples 11.13.14 and 11.13.16. It is not an outside referee.
- Nothing in this section is in Lean. The lattice lemma is in Lean as `Singularity.latticeLemma`.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Mentioned: local uniformization of Abhyankar valuations. For a residue field $k$, Theorem 11.13.8 is a refinement of the case $s = 0$: it makes the log Jacobian ideal of each element monomial.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727, arXiv 1003.5678. Used: Theorem 1.1, through Volume 5, Theorem 2.2.2, as one of two routes to the étale generator of Lemma 11.13.2.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: through Theorem 11.1.5 and Proposition 11.6.2, in Corollary 11.13.9, part 3.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, a local ring whose maximal ideal is generated by $\dim R$ elements is regular, in Lemma 11.13.5.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3 is known, and it does not give $\mathrm{MJ}(3, k)$.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned with [CP08].
- The charts of Definition 11.13.4 are the affine charts of the toric geometry of the lattice $\mathbb{Z}^r$, and the lattice lemma chooses a regular cone that contains the vector of values. In rank one the Perron algorithm of Volume 5, Section 2.3, gives such cones explicitly. Section 11.5 uses the same lattice lemma for the toric step.
