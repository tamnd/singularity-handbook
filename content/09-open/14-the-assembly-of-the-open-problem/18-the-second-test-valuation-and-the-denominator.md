---
title: "The second test valuation and the denominator of DM"
nodes: [SG0000001E, SG0000001H]
sources: [Mat, Har, NS14, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The second test valuation and the denominator of DM

Sections 14.16 and 14.17 studied the route through the controlled monomialization DM for the test valuation of Example 14.9.20. Its value group has rational rank one. The test valuation of Example 14.9.22 has the value group $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2)] + \mathbb{Z}\sqrt 2$ of rational rank two, and those sections did not treat it. This section treats it, and it studies Question 14.17.6. The results are these.

1. For each valued function field with a state, the property M is the statement DM without its denominator (Proposition 14.18.2). So DM gives M for each value group. This removes the hypothesis of rational rank one from Proposition 14.17.2.
2. In a finitely generated archimedean ordered group, a finite set of positive elements has all coordinates $\ge 1$ in a suitable basis of positive elements (Lemma 14.18.3). This gives a toric chart in each rational rank (Lemma 14.18.4) and the merging step of Theorem 14.16.4 for each valuation of rank one (Theorem 14.18.5). So Theorem 14.16.8 holds for each valuation of rank one, with no bound on the rational rank (Theorem 14.18.6).
3. For the second test valuation, DM($F_n$) gives Iso($F_n/F$), M($F_n$) and the local uniformization of $\nu$ on $F$ (Corollary 14.18.7). So the route through DM is circular for this pair too. Corollary 14.17.3 shows the same for the first pair.
4. For the second test valuation, each field $E_n$ of the Kummer tower and the field $E$ of the step with the full group satisfy the hypotheses of Theorem 5.1.1 (Proposition 14.18.8). Theorem 14.14.13 already gives M($E_n$) from Theorem 3.48.7, which depends on [CP19] and [CJS20]. Theorem 5.1.1 is a result of this project, and its conclusions are proved in Lean. So for this pair, Theorem 14.17.10 and Corollary 14.17.11 no longer need the outside input of Theorem 3.48.7. The class $\mathcal{D}_3$, a coarsening and a fixed level give nothing new (Remark 14.18.9).
5. The denominators that DM allows form a radical ideal, the denominator ideal. Its zero set is the set where the new model differs from the old one (Lemma 14.18.10). The property M gives DM up to one relative denominator, and DM is transitive (Proposition 14.18.11). Remark 14.18.13 names the obstruction: DM asks that the exceptional set of a regular model lie in a divisor with normal crossings, and the property M does not see the exceptional set.

Question 14.17.6 stays open. We state its form for valuations of rank one, which the second test valuation needs (Question 14.18.12). Section 14.19 answers both questions in transcendence degree at most 3 and states the rest as Question 14.19.14. Statements 1 and 2 of Remark 14.14.16, Iso($F_n/F$), DM($F_n$) and M($F_n$) stay open for both test valuations. The section does not prove local uniformization for either test valuation.

### The setting

We use the states, monomials and later states of Definition 3.45.2, the rules (U), (C) and (D) after it, and the property M of Definition 3.45.3. As in Section 14.17, an *affine model* of a valued function field $(K, \nu)$ over $k$ is a finitely generated $k$-subalgebra $C \subseteq \mathcal{O}_\nu$ with fraction field $K$, and its *local ring at the center* is $C_{\mathfrak{n}}$ with $\mathfrak{n} = \mathfrak{m}_\nu \cap C$. We use the rule of Section 14.16: if two subrings of $\mathcal{O}_\nu$ each lie in the local ring of the other at the center, then their local rings at the center are equal. The local ring of an affine model at the center is essentially of finite type over $k$, has fraction field $K$, and is dominated by $\nu$. So if it is regular, it gives a state with any part of a regular system of parameters as $D$. For $\alpha \in \mathbb{Z}^r$ and elements $z_1, \dots, z_r$ of $K^\times$ we write $z^\alpha = z_1^{\alpha_1} \cdots z_r^{\alpha_r}$, a *Laurent monomial* in the $z_i$.

An ordered abelian group is *archimedean* if for all positive $a$ and $b$ there is an integer $n$ with $na > b$. A subgroup of an archimedean group is archimedean, and an ordered group that is cyclic is archimedean. A nonzero archimedean group has exactly two convex subgroups, $0$ and itself (Volume 3, Lemma 1.2.6). We say that a valuation has *rank one* if its value group is archimedean and not $0$. A valuation of rational rank one has rank one.

For the isolation statement we keep the setting of Section 14.16: $F \subseteq F' \subseteq h(F)$ with $F'/F$ finite, the valuations $\nu$ and $\nu'$ with the common value group $\Gamma$, a finite $Z'$, an adapted affine model $A$ with center $\mathfrak{p}$, the integral closure $A'$, the center $\mathfrak{p}'$, the other primes over $\mathfrak{p}$, denominators (Definition 14.16.1) and separating elements. For the test valuations we keep the notation of the setting of Section 14.17: $\ell$, $y$, $E_n$, $F_n$, $w_n = u^{\ell^{-n}}$ and $\Delta_n$. In Example 14.9.22 we write $y_1 = y_{\ell_1}$ and $y_2 = y_{\ell_2} = y$.

### The property M is DM without the denominator

**Definition 14.18.1 (the statement DM$^0$).** Let $(K, \nu)$ be a valued function field over $k$. The statement DM$^0$($K$) is: for each affine model $C$ of $\nu$ whose local ring at the center is regular and each nonzero $f \in C$, there is an affine model $C_1 \supseteq C$ of $\nu$ whose local ring $T_1$ at the center is regular, such that $f$ is a unit of $T_1$ times a monomial in a regular system of parameters of $T_1$.

Status: a definition.

Lean: not in Lean.

DM$^0$($K$) is DM($K$) of Definition 14.16.7 without the denominator $d$. So DM($K$) implies DM$^0$($K$). The remark after Proposition 14.17.2 notes that its proof uses only DM$^0$.

**Proposition 14.18.2 (M is DM without the denominator).** Let $(K, \nu)$ be a valued function field over $k$ that has a state. Then M($K$) holds if and only if DM$^0$($K$) holds. In particular, DM($K$) implies M($K$). There is no hypothesis on the value group.

Status: proved here, given Proposition 3.48.8 and Lemma 3.48.2.

Lean: not in Lean.

*Proof.* Assume M($K$). Let $C$ be an affine model whose local ring $T$ at the center is regular, and let $f \in C$ be nonzero. The pair $(T, \emptyset)$ is a state of $K$. M($K$) for this state and $\Sigma = \{f\}$ gives a later state $(A, D)$ in which $f$ is a monomial. So $f = vx^e$ with $v \in A^\times$, $D = \{x_1, \dots, x_t\}$ and $e \in \mathbb{Z}^t$. Since $f \in T \subseteq A$, Lemma 3.48.2, part 2, gives $e \in \mathbb{N}^t$. Write $A = B_{\mathfrak{q}}$ with $B$ a finitely generated $k$-algebra. Then $B \subseteq A \subseteq \mathcal{O}_\nu$, and $C \subseteq T \subseteq A$. Put $C_1 = B[C]$. Then $B \subseteq C_1 \subseteq A = B_{\mathfrak{q}}$, so $C_1$ is an affine model of $\nu$, and its local ring at the center is $A$ by the rule of the setting. The set $D$ is part of a regular system of parameters of $A$. So DM$^0$($K$) holds.

Conversely, assume DM$^0$($K$). By hypothesis $K$ has a state, so condition 1 of Proposition 3.48.8 holds. We prove condition 2. Let $(A, D)$ be a state of $K$ with $D = \{x_1, \dots, x_s\}$, and let $g \in A$ be nonzero. Write $A = B_{\mathfrak{q}}$ with $B$ a finitely generated $k$-algebra. Since $\nu$ dominates $A$, we have $\mathfrak{m}_\nu \cap B = \mathfrak{q}$. Put $C = B[x_1, \dots, x_s, g]$. Then $B \subseteq C \subseteq A$. So $C$ is an affine model of $\nu$, and its local ring at the center is $A$, which is regular. Put $f = g x_1 \cdots x_s$. Then $f \in C$ and $f \ne 0$. DM$^0$($K$) gives an affine model $C_1 \supseteq C$ whose local ring $T_1$ at the center is regular, with a regular system of parameters $z_1, \dots, z_d$, such that $f = vz^e$ with $v \in T_1^\times$ and $e \in \mathbb{N}^d$ (Lemma 3.48.2, part 2). An element of $C$ of value $0$ lies in $C_1$ and has value $0$, so it is a unit of $T_1$ by rule (U). So $A \subseteq T_1$. Let $D_1 = \{z_i : e_i \ge 1\}$. The elements $g$ and $x_1, \dots, x_s$ lie in $T_1$ and divide $f$ in $T_1$. By Lemma 3.48.2, part 4, each of them is a unit of $T_1$ times a monomial in the $z_i$ with exponents at most $e$, so a monomial of $(T_1, D_1)$. So $(T_1, D_1)$ is a state of $K$, later than $(A, D)$, in which $g$ is a monomial. This is condition 2. Proposition 3.48.8 gives M($K$).

DM($K$) implies DM$^0$($K$), so it implies M($K$). $\square$

Proposition 14.17.2 is the case of rational rank one. Its toric chart, Lemma 14.17.1, now sits inside the proof of Proposition 3.48.8, which uses the toric chart of Lemma 3.48.6. That chart works for each value group, because it takes its basis from the lattice lemma (Lemma 3.48.5). So Question 14.17.6 asks exactly whether one can add a monomial denominator to DM$^0$. The rest of the section uses this form.

### A strict positive basis and the merging step

The merging step of Theorem 14.16.4 needs one parameter $z_i$ to lie in each new prime $E_qT_1$. So it needs a basis in which the value of $z_i$ has all coordinates $\ge 1$. The lattice lemma gives coordinates $\ge 0$ only. The next lemma gives coordinates $\ge 1$ in an archimedean group.

**Lemma 14.18.3 (a strict positive basis).** Let $\Gamma_0$ be an archimedean ordered abelian group that is free of finite rank $\rho \ge 1$, and let $S \subseteq \Gamma_0$ be a finite set of positive elements. Then there is a basis $g_1, \dots, g_\rho$ of $\Gamma_0$ with each $g_q > 0$, such that each $s \in S$ is $\sum_q n_{s,q}g_q$ with integers $n_{s,q} \ge 1$ for all $q$.

Status: proved here, given Lemma 3.48.5.

Lean: not in Lean.

*Proof.* If $S$ is empty, Lemma 3.48.5 for $S = \emptyset$ gives a basis of positive elements. So let $S$ be nonempty, and let $m$ be its smallest element.

Case $\rho = 1$. Let $g_1$ be the positive generator of $\Gamma_0$. Each $s \in S$ is $ng_1$ with $n \in \mathbb{Z}$, and $n \ge 1$ because $s > 0$.

Case $\rho \ge 2$. Step 1: $\Gamma_0$ has no smallest positive element. Assume that $\varepsilon$ is one, and let $\gamma \in \Gamma_0$. The archimedean property bounds the integers $n$ with $n\varepsilon \le \gamma$ from above, and the set of these integers is not empty. Let $n$ be its largest element. Then $0 \le \gamma - n\varepsilon < \varepsilon$, so $\gamma = n\varepsilon$ by the choice of $\varepsilon$. So $\Gamma_0 = \mathbb{Z}\varepsilon$ has rank one. This is false.

Step 2: the set $U = \{x \in \Gamma_0 : 0 < x < m\}$ generates $\Gamma_0$. The element $m$ is positive and, by Step 1, not the smallest positive element. So $U$ contains an element $\varepsilon$. Let $\gamma \in \Gamma_0$, and let $n$ be the largest integer with $n\varepsilon \le \gamma$, as in Step 1. Then $r = \gamma - n\varepsilon$ satisfies $0 \le r < \varepsilon < m$. So $r = 0$ or $r \in U$, and $\gamma = n\varepsilon + r$ lies in the subgroup generated by $U$.

Step 3: the basis. By Step 2, $U$ spans the $\mathbb{Q}$-vector space $\Gamma_0 \otimes \mathbb{Q}$, which has dimension $\rho$. So $U$ contains elements $u_1, \dots, u_\rho$ that are linearly independent over $\mathbb{Q}$. Put
$$S' = S \cup \{u_1, \dots, u_\rho\} \cup \{s - u_k : s \in S,\ 1 \le k \le \rho\}.$$
Each element of $S'$ is positive, because $u_k < m \le s$. Lemma 3.48.5 gives a basis $g_1, \dots, g_\rho$ of $\Gamma_0$ with each $g_q > 0$ and $S' \subseteq \sum_q \mathbb{N}g_q$. Write $u_k = \sum_q a_{kq}g_q$ with $a_{kq} \in \mathbb{N}$. The matrix $(a_{kq})$ is invertible over $\mathbb{Q}$, because the $u_k$ are linearly independent. So for each $q$ there is $k$ with $a_{kq} \ne 0$, that is, $a_{kq} \ge 1$. Let $s \in S$. The coordinates of $s$ are the sums of the coordinates of $u_k$ and of $s - u_k$, and both are $\ge 0$. So $n_{s,q} \ge a_{kq} \ge 1$. $\square$

The archimedean hypothesis is needed. In $\mathbb{Z}^2$ with the lexicographic order, the element $(0, 1)$ has no coordinates $\ge 1$ in any basis of positive elements (Exercise 2).

**Lemma 14.18.4 (a toric chart with a strict basis).** Let $(K, \nu)$ be a valued function field over $k$, and let $C$ be an affine model of $\nu$ whose local ring $T$ at the center is regular of dimension $d$, with a regular system of parameters $z_1, \dots, z_d$. Let $1 \le r \le d$, let $\varphi \colon \mathbb{Z}^r \to \nu(K^\times)$ be the map $\alpha \mapsto \sum_i\alpha_i\nu(z_i)$, and let $\Phi$ be its image. Assume that $\Phi$ is archimedean, and let $S \subseteq \Phi$ be a finite set of positive elements that contains $\nu(z_1), \dots, \nu(z_r)$. Let $\rho$ be the rank of $\Phi$. Then there are Laurent monomials $E_1, \dots, E_\rho$ in $z_1, \dots, z_r$ with $\nu(E_q) > 0$, and Laurent monomials $W_1, \dots, W_{r - \rho}$ in $z_1, \dots, z_r$ with $\nu(W_j) = 0$, with these properties. Put $C_1 = C[E_1, \dots, E_\rho, W_1^{\pm 1}, \dots, W_{r-\rho}^{\pm 1}]$, and let $T_1$ be its local ring at the center.

1. $C_1$ is an affine model of $\nu$, and $T \subseteq T_1$.
2. $T_1$ is regular, and $E_1, \dots, E_\rho$ are part of a regular system of parameters of $T_1$. So each $E_qT_1$ is a prime ideal, and $E_qT_1 \ne E_{q'}T_1$ for $q \ne q'$.
3. For each $\alpha \in \mathbb{Z}^r$ there are integers $n_1, \dots, n_\rho$ with $z^\alpha \in E_1^{n_1} \cdots E_\rho^{n_\rho}T_1^\times$ and $\varphi(\alpha) = \sum_qn_q\nu(E_q)$. If $\varphi(\alpha) \in S$, then $n_q \ge 1$ for each $q$. If $\varphi(\alpha) = 0$, then $z^\alpha \in T_1^\times$.

Status: proved here, given Lemma 14.18.3, Lemma 3.48.2 and Steps 1 to 4 of the proof of Lemma 3.48.6.

Lean: not in Lean.

*Proof.* The group $\Phi$ is a finitely generated subgroup of an ordered group, so it is torsion free and free, of a rank $\rho$. It is not $0$, because $\nu(z_1) > 0$. So $\rho \ge 1$. Lemma 14.18.3 for $\Phi$ and $S$ gives a basis $\delta_1, \dots, \delta_\rho$ of $\Phi$ with each $\delta_q > 0$, in which each element of $S$ has all coordinates $\ge 1$. Let $L$ be the kernel of $\varphi$. Choose $e_q \in \mathbb{Z}^r$ with $\varphi(e_q) = \delta_q$, and a basis $\lambda_1, \dots, \lambda_{r-\rho}$ of $L$. Then $e_1, \dots, e_\rho, \lambda_1, \dots, \lambda_{r - \rho}$ is a basis of $\mathbb{Z}^r$. Indeed, for $\alpha \in \mathbb{Z}^r$ write $\varphi(\alpha) = \sum_qn_q\delta_q$. Then $\alpha - \sum_qn_qe_q \in L$. A relation $\sum_qn_qe_q + \lambda = 0$ with $\lambda \in L$ gives $\sum_qn_q\delta_q = 0$ under $\varphi$, so each $n_q = 0$ and $\lambda = 0$. Put $E_q = z^{e_q}$ and $W_j = z^{\lambda_j}$. Then $\nu(E_q) = \delta_q > 0$ and $\nu(W_j) = 0$.

(1) The elements $E_q$, $W_j$ and $W_j^{-1}$ have values $\ge 0$, so they lie in $\mathcal{O}_\nu$. So $C_1$ is a finitely generated $k$-subalgebra of $\mathcal{O}_\nu$, and its fraction field is $K$. An element of $C$ of value $0$ lies outside the center of $C_1$, so it is a unit of $T_1$. So $T \subseteq T_1$.

(3) Write $\alpha = \sum_qn_qe_q + \sum_jm_j\lambda_j$. Then $z^\alpha = \prod_qE_q^{n_q}\prod_jW_j^{m_j}$ and $\varphi(\alpha) = \sum_qn_q\delta_q$. The $W_j$ are units of $T_1$. If $\varphi(\alpha) \in S$, then each $n_q \ge 1$ by the choice of the basis. If $\varphi(\alpha) = 0$, then each $n_q = 0$.

(2) The pair $(T, \{z_1, \dots, z_r\})$ is a state of $K$. Apply Steps 1 to 4 of the proof of Lemma 3.48.6 to this state, with $y_l = z_l$, $s = r$, $\Gamma_0 = \Phi$, $U = L$, $g_q = \delta_q$, $m_q = e_q$ for $q \le \rho$ and $m_{\rho + j} = \lambda_j$. That proof takes its basis from Lemma 3.48.5. Steps 2 to 4 use only that each $g_q$ is positive and that, for each $l$, the coordinates $\beta_{lq}$ of $\nu(z_l)$ with $q \le \rho$ are $\ge 0$ and not all $0$. Here $\nu(z_l) \in S$, so $\beta_{lq} \ge 1$. Those steps show that the local ring $A''$ of $T[E_1, \dots, E_\rho, W_1^{\pm 1}, \dots, W_{r-\rho}^{\pm 1}]$ at the center is regular, and that $E_1, \dots, E_\rho$ are part of a regular system of parameters of $A''$. The ring $C_1$ lies in $A''$. By part 1, $T$ lies in $T_1$, so the ring $T[E, W^{\pm 1}]$ lies in $T_1$ too. By the rule of the setting, $A'' = T_1$. By Lemma 3.48.2, part 1, each $E_q$ is a prime element of $T_1$, and $E_q$ and $E_{q'}$ are not associates for $q \ne q'$. $\square$

**Theorem 14.18.5 (merging with an archimedean group of values).** Let $C \supseteq A'$ be an affine model of $\nu'$ whose local ring $T$ at the center is regular of dimension $d$, and let $h$ be a denominator of $C$. Assume that $T$ has a regular system of parameters $z_1, \dots, z_d$ and that there is $1 \le r \le d$ with these three properties.

1. $h = vz_1^{a_1} \cdots z_r^{a_r}$ with $v \in T^\times$ and $a_1, \dots, a_r \ge 1$.
2. The values $\nu'(z_1), \dots, \nu'(z_r)$ generate an archimedean subgroup of $\Gamma$.
3. For some $i \le r$, the prime $z_iT \cap A'$ lies in no other prime over $\mathfrak{p}$.

Then there is a nonzero ideal $I' \subseteq A'$ with (Iso) such that $\mathcal{O}(A', I', \nu')$ is regular. So the conclusion of Iso($F'/F$) holds for $Z'$ and $A$.

Property 2 holds if the subgroup is cyclic, which is property 2 of Theorem 14.16.4. It holds for all choices of the $z_i$ if $\nu'$ has rank one.

Status: proved here, given Lemma 14.18.4, Lemma 14.16.2, Theorem 14.16.3 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* Step 1: the chart. Apply Lemma 14.18.4 to $(F', \nu')$, $C$, $z_1, \dots, z_r$ and $S = \{\nu'(z_1), \dots, \nu'(z_r)\}$. It gives Laurent monomials $E_1, \dots, E_\rho$ and $W_1, \dots, W_{r - \rho}$ in $z_1, \dots, z_r$. For $i \le r$ we have $z_i^{-1} = (h/z_i)/h$ with $h/z_i \in T$ by property 1. So each Laurent monomial in $z_1, \dots, z_r$ lies in $T[1/h]$. So $E_q$, $W_j$ and $W_j^{-1}$ lie in $T[1/h] \cap \mathcal{O}_{\nu'}$. Let $T_1$ be the local ring of $T[E, W^{\pm 1}]$ at the center. By the proof of Lemma 14.18.4, part 2, it is the local ring of $C[E, W^{\pm 1}]$ at the center. So $T_1$ is regular, and $E_1T_1, \dots, E_\rho T_1$ are distinct prime ideals.

Step 2: the denominator. Lemma 14.16.2 for the elements $E_q$, $W_j$ and $W_j^{-1}$ gives an affine model $C_1 \supseteq C$ of $\nu'$ with the local ring $T_1$ at the center and a denominator $h_1$ with $\sqrt{h_1T_1} = \sqrt{hT_1}$. Each $\nu'(z_i)$ lies in $S$. By Lemma 14.18.4, part 3, $z_i \in E_1^{n_{i1}} \cdots E_\rho^{n_{i\rho}}T_1^\times$ with all $n_{iq} \ge 1$. By rule (D), $v \in T_1^\times$. So $hT_1 = E_1^{b_1} \cdots E_\rho^{b_\rho}T_1$ with $b_q = \sum_ia_in_{iq} \ge 1$. The ring $T_1$ is a unique factorization domain [Mat, Theorem 20.3], and the $E_q$ are prime elements that are pairwise not associates. So an element $x$ of $T_1$ lies in $\sqrt{hT_1}$ if and only if each $E_q$ divides $x$. So $\sqrt{hT_1} = E_1T_1 \cap \dots \cap E_\rho T_1$. Each prime that contains $h_1$ contains this intersection, so it contains the product $E_1 \cdots E_\rho$ and one of the $E_qT_1$. The $E_qT_1$ are distinct primes of height one, so none of them contains another. So the minimal primes of $h_1T_1$ are $E_1T_1, \dots, E_\rho T_1$.

Step 3: the separating denominator. Take $i$ as in property 3. The prime $z_iT \cap A'$ lies in no other prime, so prime avoidance gives $g \in z_iT \cap A'$ that lies in no other prime. By Step 2, $z_i \in E_qT_1$ for each $q$, because $n_{iq} \ge 1$. So $g \in E_qT_1 \cap A'$ for each $q$, and $E_qT_1 \cap A'$ lies in no other prime. So $h_1$ is a separating denominator of $C_1$. Theorem 14.16.3, part 1, gives a nonzero $I'$ with (Iso) and $\mathcal{O}(A', I', \nu') = T_1$, which is regular. $\square$

Step 3 is where the strict basis enters. With the basis of Lemma 3.48.5 some coordinate $n_{iq}$ can be $0$. Then $g$ need not lie in $E_qT_1$, and $E_qT_1$ can be an exceptional divisor whose image runs into another prime, as in Theorem 14.16.3, part 3.

**Theorem 14.18.6 (Iso from DM for valuations of rank one).**

1. Corollary 14.16.5 and Proposition 14.16.6 hold with "generate a cyclic subgroup of $\Gamma$" replaced by "generate an archimedean subgroup of $\Gamma$". If $\nu$ has rank one, this hypothesis holds for all regular systems of parameters.
2. Assume that $\nu$ has rank one. If DM($F'$) holds, then Iso($F'/F$) holds.
3. Assume that $\nu$ has rank one. If $\nu$ has local uniformization on $F$ and DM($F$) holds, then Iso($F'/F$) holds.

Status: proved here, given Theorem 14.18.5 and the proofs of Corollary 14.16.5, Proposition 14.16.6 and Theorem 14.16.8.

Lean: not in Lean.

*Proof.* 1. The proof of Corollary 14.16.5 uses the hypothesis on the group only at its end, to apply Theorem 14.16.4 to $hg$ and to the $z_i$ that divide $hg$. Under the new hypothesis, Theorem 14.18.5 applies to the same data, and it has the same conclusion. The other steps of that proof use only unique factorization in $T$. The proof of Proposition 14.16.6 uses the hypothesis only to apply Corollary 14.16.5, to the same parameters $x_i$. So it holds with the new hypothesis. If $\nu$ has rank one, then $\Gamma$ is archimedean, and so is each subgroup of $\Gamma$.

2 and 3. The proof of Theorem 14.16.8 uses the rational rank one only through Corollary 14.16.5 and Proposition 14.16.6, to know that the values of the parameters that divide the monomial generate a cyclic subgroup. The valuations $\nu$ and $\nu'$ have the same value group $\Gamma$. If $\nu$ has rank one, part 1 gives the two results with the archimedean hypothesis, and that hypothesis holds. So the proof of Theorem 14.16.8 runs word for word. $\square$

Theorem 14.16.8 is the case of rational rank one. The remark after Theorem 14.16.8 holds in the same way for each valuation $\nu$ of rank one: if DM($F$) holds and $\nu'$ has local uniformization on $F'$, then HD($F'/F$) and Iso($F'/F$) are equivalent.

### The second test valuation

**Corollary 14.18.7 (DM on the second test valuation contains the goal).** Let $(F, \nu)$ be the pair of Example 14.9.22, and let $F_n$ be as in the setting.

1. $F$ and each $F_n$ have a state.
2. The valuation $\nu$ has rank one. So DM($F_n$) implies Iso($F_n/F$).
3. DM($F_n$) implies M($F_n$). So DM($F_n$) implies local uniformization of $\nu$ on $F_n$.
4. DM($F_n$) for one $n$ implies local uniformization of $\nu$ on $F$.
5. DM($F$) implies M($F$), and so local uniformization on $F$.

Status: proved here, given Theorem 14.18.6, Proposition 14.18.2, Theorem 14.14.13, Lemma 3.45.6 and Corollary 14.15.9.

Lean: not in Lean.

*Proof.* (1) Since $u = w_n^{\ell^n}$, we have $F_n = k(w_n, v, y_1, y_2)$. This field has transcendence degree 4 over $k$, so $w_n, v, y_1, y_2$ are algebraically independent, and $P = k[w_n, v, y_1, y_2]$ is a polynomial ring. The generators have the values $\ell^{-n}$, $\sqrt 2$, $1 - \ell_1^{-1}$ and $1 - \ell_2^{-1}$, which are positive. So $P \subseteq \mathcal{O}_\nu$, and the center $\mathfrak{m}_\nu \cap P$ contains the maximal ideal $\mathfrak{M} = (w_n, v, y_1, y_2)$, so it equals $\mathfrak{M}$. The ring $P_{\mathfrak{M}}$ is regular of dimension 4, and $(P_{\mathfrak{M}}, \emptyset)$ is a state of $F_n$. The case $n = 0$ is $F$.

(2) The valuation $\nu$ is the restriction to $F$ of the valuation of the Hahn field $k((u^G))$, and $G = \mathbb{Q} + \mathbb{Q}\sqrt 2$ lies in $\mathbb{R}$. So $\Gamma \subseteq \mathbb{R}$ is archimedean, and $\nu$ has rank one. By Theorem 14.14.13, part 1, $F_n$ lies in $h(F)$, and $F_n = F(w_n)$ is a finite extension of $F$. Theorem 14.18.6, part 2, for $F' = F_n$ gives the claim.

(3) Proposition 14.18.2 and part 1 give M($F_n$) from DM($F_n$). Lemma 3.45.6 gives local uniformization on $F_n$.

(4) By parts 2 and 3, DM($F_n$) gives Iso($F_n/F$) and local uniformization on $F_n$. Corollary 14.15.9 gives local uniformization on $F$.

(5) This is part 3 for $n = 0$. $\square$

So, as for the first test valuation (Corollary 14.17.3 and Remark 14.17.4), DM($F_n$) is at least as strong as the local uniformization of $\nu$ on $F$, and it contains M($F_n$), which is statement 1 for this pair. The route through DM is circular for both test valuations. Proposition 14.18.2 also proves Corollary 14.17.3, part 2, for the first test valuation without the use of the rational rank.

**Proposition 14.18.8 (Theorem 5.1.1 on the Kummer tower of the second test valuation).** Let $(F, \nu)$ be the pair of Example 14.9.22.

1. For each $n \ge 0$, $\Delta_n = \ell^{-n}\mathbb{Z}[1/\ell_1] \oplus \mathbb{Z}\sqrt 2$, and $\dim_{\mathbb{F}_p}\Delta_n/p\Delta_n = 2$.
2. Each $E_n$ satisfies the hypotheses of Theorem 5.1.1 with $m = 2$. So M($E_n$) holds.
3. The field $E = k(u, v, y_1 + y_2)$ of Corollary 14.14.5, part 2, satisfies the hypotheses of Theorem 5.1.1 with $m = 2$. So M($E$) holds.
4. Theorem 14.17.10, Corollary 14.17.11 and Proposition 14.17.14 hold for this pair with M($E_N$) from part 2 in place of Theorem 3.48.7. So for this pair they do not depend on [CP19] or [CJS20].

Status: proved here, given Theorem 5.1.1, Theorem 14.14.13 and Corollary 14.14.5. M($E_n$) and M($E$) have the status of Theorem 5.1.1, a result of this project whose conclusions are proved in Lean.

Lean: not in Lean.

*Proof.* (1) By definition $\Delta_n = \Delta_0 + \ell^{-n}\mathbb{Z} = \mathbb{Z}[1/\ell_1] + \ell^{-n}\mathbb{Z} + \mathbb{Z}\sqrt 2$. Clearly $\mathbb{Z}[1/\ell_1] + \ell^{-n}\mathbb{Z} \subseteq \ell^{-n}\mathbb{Z}[1/\ell_1]$. Conversely, let $a \in \mathbb{Z}$ and $j \ge 0$. The primes $\ell = \ell_2$ and $\ell_1$ are distinct, so $1 = c_1\ell^n + c_2\ell_1^j$ with $c_1, c_2 \in \mathbb{Z}$, and $\ell^{-n}a/\ell_1^j = c_1a/\ell_1^j + c_2a\ell^{-n}$. So the two groups are equal. The sum with $\mathbb{Z}\sqrt 2$ is direct, because $\sqrt 2$ is irrational. The group $\ell^{-n}\mathbb{Z}[1/\ell_1]$ is isomorphic to $\mathbb{Z}[1/\ell_1]$. The prime $\ell_1$ differs from $p$ (the conventions before Example 14.9.19). The map $\mathbb{Z} \to \mathbb{Z}[1/\ell_1]/p\mathbb{Z}[1/\ell_1]$ is onto, because $\ell_1$ is invertible modulo $p$: if $b\ell_1^j \equiv 1$ modulo $p$, then $a/\ell_1^j - ab = a(1 - b\ell_1^j)/\ell_1^j \in p\mathbb{Z}[1/\ell_1]$. Its kernel is $p\mathbb{Z}$: if $pa'/\ell_1^j$ is an integer, then $\ell_1^j$ divides $a'$, because $p \ne \ell_1$. So $\mathbb{Z}[1/\ell_1]/p\mathbb{Z}[1/\ell_1] \cong \mathbb{F}_p$, and $\Delta_n/p\Delta_n \cong \mathbb{F}_p^2$.

(2) The field $k$ is algebraically closed of characteristic $p$. The field $E_n = k(w_n, v, y_1)$ has transcendence degree 3: at most 3 because it has three generators, and at least 3 because $F_n = E_n(y)$ has transcendence degree 4. By Theorem 14.14.13, part 1, and its proof, $E_n \subseteq H_{\Delta_n} \subseteq k((u^G))$ and $\Gamma_{E_n} = \Delta_n$. So the valuation of $E_n$ has rank one, its residue field is $k$, because the Hahn field has the residue field $k$, and its value group $\Delta_n$ has rational rank 2. By part 1, $\dim_{\mathbb{F}_p}\Delta_n/p\Delta_n = 2$. These are the hypotheses of Theorem 5.1.1 with $m = 2$.

(3) By Corollary 14.14.5, part 2, $F = E(y_2)$ and $\Gamma_E = \Gamma$. So $E$ has transcendence degree 3: at least 3 because $F = E(y_2)$ has transcendence degree 4, and at most 3 because $E$ has three generators. The value group $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2)] \oplus \mathbb{Z}\sqrt 2$ has rational rank 2, and the argument of part 1, with $\ell_1\ell_2$ in place of $\ell_1$, gives $\Gamma/p\Gamma \cong \mathbb{F}_p^2$. The valuation has rank one and the residue field $k$, as in part 2.

(4) The proof of Theorem 14.17.10 uses Theorem 3.48.7 only once, for M($E_N$) in Step 1 of the proof of Theorem 3.58.7. That step uses M($E_N$) as in Definition 3.45.3, and not the additional claim of Theorem 3.48.7. Part 2 gives M($E_N$). Corollary 14.17.11 and Proposition 14.17.14 use Theorem 3.48.7 only through Theorem 14.17.10. $\square$

For the pair of Example 14.9.20 this does not work. There $E_n$ has transcendence degree 3 and rational rank 1, and Theorem 5.1.1 asks for transcendence degree $m + 1 = 2$. Theorem 5.1.1 applies to neither $F$ nor $F_n$ in either example: the transcendence degree is 4, and the rational rank is 1 or 2, never 3.

**Remark 14.18.9 (what stays as it was for the second test valuation).**

1. The class $\mathcal{D}_3$. Proposition 14.18.8, part 3, gives M($E$) for $E = k(u, v, y_1 + y_2)$ from Theorem 5.1.1. For $(E, y_2)$ to be a witness, so that Lemma 14.9.4 applies, Theorem 14.14.7 needs in addition that the approximation type of $y_2$ over $E$ is transcendental. Section 14.14 does not decide this, and M($E$) says nothing about it. So we still do not know whether the pair is in $\mathcal{D}_3$.
2. A coarsening. Let $\mathcal{O}_\nu \subsetneq \mathcal{O}_w \subsetneq F$ be a valuation ring between $\mathcal{O}_\nu$ and $F$. Then $\mathfrak{m}_w \subseteq \mathfrak{m}_\nu$, and $\Delta = \nu(\mathcal{O}_w^\times)$ is a subgroup of $\Gamma$. It is convex: if $0 \le \nu(b) \le \nu(a)$ with $a \in \mathcal{O}_w^\times$, then $b$ and $a/b$ lie in $\mathcal{O}_\nu \subseteq \mathcal{O}_w$, so $b$ is a unit of $\mathcal{O}_w$. It is not $0$: an element $x \in \mathcal{O}_w \setminus \mathcal{O}_\nu$ has $\nu(x) < 0$, so it is not in $\mathfrak{m}_w \subseteq \mathfrak{m}_\nu$, and it is a unit of $\mathcal{O}_w$. It is not $\Gamma$: otherwise each $b \in F^\times$ is a unit of $\mathcal{O}_w$ times a unit of $\mathcal{O}_\nu$, and $\mathcal{O}_w = F$. So $\Delta$ is a convex subgroup of $\Gamma$ other than $0$ and $\Gamma$. This contradicts the fact that $\Gamma$ is archimedean (Volume 3, Lemma 1.2.6). So $\nu$ has no coarsening other than $\nu$ and the trivial valuation. The reduction to rank one [NS14] gives nothing for this pair, and no coarsening lowers the rational rank. In Sections 14.16 and 14.17 the hypothesis of rational rank one entered only through the cyclic group of Theorem 14.16.4 and Lemma 14.17.1. Proposition 14.18.2 and Theorems 14.18.5 and 14.18.6 remove that hypothesis.
3. The fixed level. Lemma 14.17.8 and Example 14.17.12 hold for both pairs. So the proof of Theorem 3.58.7 does not run at a fixed level for this pair either, and M($F_n$) stays open. By Proposition 14.17.14, M($F_n$) is equivalent to SD($F_N/F_n$) for all $N > n$, and Proposition 14.18.8, part 4, gives this equivalence from Theorem 5.1.1.
4. Statement 2. By Corollary 14.18.7, part 2, and Corollary 14.15.9, statement 2 for $F_n/F$ follows from DM($F_n$) and local uniformization on $F_n$. DM($F_n$) is open, and by part 4 of that corollary it already contains the goal.

Status: a remark. Its claims are proved in the remark, in Corollary 14.18.7 and in Proposition 14.18.8, or cited with their numbers.

Lean: not in Lean.

### The denominator ideal

**Lemma 14.18.10 (the denominator ideal).** Let $(K, \nu)$ be a valued function field over $k$, and let $C \subseteq C_1$ be affine models of $\nu$. Let $\mathfrak{d}(C_1/C)$ be the set of $d \in C$ with $d = 0$ or $C_1 \subseteq C_d$. We call it the *denominator ideal* of $C_1$ over $C$.

1. Write $C_1 = C[c_1, \dots, c_m]$, and put $J_i = \{b \in C : bc_i \in C\}$. Then $\mathfrak{d}(C_1/C) = \sqrt{J_1 \cap \dots \cap J_m}$. So $\mathfrak{d}(C_1/C)$ is a nonzero radical ideal of $C$, and it does not depend on the generators.
2. Let $\mathfrak{P}$ be a prime of $C_1$, and put $\mathfrak{q} = \mathfrak{P} \cap C$. Then $\mathfrak{d}(C_1/C) \not\subseteq \mathfrak{q}$ if and only if $(C_1)_{\mathfrak{P}} = C_{\mathfrak{q}}$.
3. Let $C \subseteq C_1 \subseteq C_2$ be affine models. Then $\mathfrak{d}(C_2/C) \subseteq \mathfrak{d}(C_1/C)$. Let $d \in \mathfrak{d}(C_1/C)$ and $e \in \mathfrak{d}(C_2/C_1)$ be nonzero. Then $e = e'/d^N$ with $e' \in C$ and $N \ge 0$, and $de' \in \mathfrak{d}(C_2/C)$.
4. If the local rings of $C$ and $C_1$ at the center differ, then each element of $\mathfrak{d}(C_1/C)$ has a positive value.

Status: proved here.

Lean: not in Lean.

*Proof.* (1) Each $J_i$ is an ideal of $C$. Let $d \in C$ be nonzero. The ring $C_d$ contains $C$. So $C_1 \subseteq C_d$ if and only if each $c_i$ lies in $C_d$, that is, if and only if for each $i$ there is $N$ with $d^Nc_i \in C$. This says that $d \in \sqrt{J_i}$ for each $i$. The radical of a finite intersection of ideals is the intersection of the radicals. The element $0$ lies in both sets. So $\mathfrak{d}(C_1/C) = \sqrt{J_1 \cap \dots \cap J_m}$, a radical ideal. Write $c_i = a_i/b_i$ with $a_i, b_i \in C$ and $b_i \ne 0$. Then $b_i \in J_i$, so $b_1 \cdots b_m$ is a nonzero element of the intersection. The definition of $\mathfrak{d}(C_1/C)$ does not use the generators.

(2) Assume $(C_1)_{\mathfrak{P}} = C_{\mathfrak{q}}$. Then $c_i = a_i/s_i$ with $a_i \in C$ and $s_i \in C \setminus \mathfrak{q}$. So $s_i \in J_i$, and $s = s_1 \cdots s_m$ lies in $\mathfrak{d}(C_1/C)$ and not in $\mathfrak{q}$. Conversely, let $d \in \mathfrak{d}(C_1/C) \setminus \mathfrak{q}$. Then $d \ne 0$, and $C_1 \subseteq C_d \subseteq C_{\mathfrak{q}}$. Since $C \setminus \mathfrak{q} \subseteq C_1 \setminus \mathfrak{P}$, we have $C_{\mathfrak{q}} \subseteq (C_1)_{\mathfrak{P}}$. Let $x \in C_1 \setminus \mathfrak{P}$. Write $x = a/t$ with $a \in C$ and $t \in C \setminus \mathfrak{q}$. If $a \in \mathfrak{q}$, then $xt = a \in \mathfrak{P}$ and $t \notin \mathfrak{P}$, so $x \in \mathfrak{P}$. This is false. So $a \notin \mathfrak{q}$, and $x$ is a unit of $C_{\mathfrak{q}}$. So $(C_1)_{\mathfrak{P}} \subseteq C_{\mathfrak{q}}$.

(3) If $C_2 \subseteq C_d$, then $C_1 \subseteq C_d$. This gives the first claim. For the second, $e \in C_1 \subseteq C_d$, so $e = e'/d^N$ with $e' \in C$, and $e' \ne 0$. Then $C_1 \subseteq C_d \subseteq C_{de'}$ and $1/e = d^N/e' \in C_{de'}$. So $C_2 \subseteq (C_1)_e \subseteq C_{de'}$, and $de' \in \mathfrak{d}(C_2/C)$.

(4) Let $\mathfrak{P}$ be the center of $\nu$ on $C_1$. Then $\mathfrak{q} = \mathfrak{P} \cap C$ is the center on $C$. By part 2, $\mathfrak{d}(C_1/C) \subseteq \mathfrak{q} \subseteq \mathfrak{m}_\nu$. $\square$

So the nonzero elements of $\mathfrak{d}(C_1/C)$ are exactly the elements $d$ that DM allows for $C_1$ over $C$. By part 2, its zero set in $\operatorname{Spec} C_1$ is the set of primes at which $C_1$ and $C$ have different local rings, the *exceptional set* of $C_1$ over $C$.

**Proposition 14.18.11 (M gives DM up to one relative denominator).** Let $(K, \nu)$ be a valued function field over $k$. Let $C$ be an affine model of $\nu$ whose local ring at the center is regular, and let $f \in C$ be nonzero.

1. Assume that $K$ has a state and that M($K$) holds. Then there are affine models $C \subseteq C_1 \subseteq C_2$ of $\nu$ whose local rings $T_1 \subseteq T_2$ at the center are regular, and a nonzero $d \in \mathfrak{d}(C_1/C)$, such that $f$ and $d$ are units times monomials in one regular system of parameters $z$ of $T_2$.
2. Let $C_1$, $C_2$, $d$ and $z$ be as in part 1, without the hypothesis M($K$). If $\mathfrak{d}(C_2/C_1)$ contains a nonzero element $e$ that is a unit times a monomial in $z$, then the conclusion of DM($K$) holds for $C$ and $f$, with the model $C_2$.
3. Let $C_1 \supseteq C$ be an affine model whose local ring at the center is regular, and let $d \in \mathfrak{d}(C_1/C)$ be nonzero. If the conclusion of DM($K$) holds for $C_1$ and $fd$, then it holds for $C$ and $f$.

Status: proved here, given Proposition 14.18.2, Lemma 14.18.10 and Lemma 3.48.2.

Lean: not in Lean.

*Proof.* (1) Proposition 14.18.2 gives DM$^0$($K$). DM$^0$($K$) for $C$ and $f$ gives $C_1 \supseteq C$ with a regular local ring $T_1$ at the center. By Lemma 14.18.10, part 1, the ideal $\mathfrak{d}(C_1/C)$ is not $0$. Choose a nonzero $d$ in it. DM$^0$($K$) for $C_1$ and $fd$ gives $C_2 \supseteq C_1$ with a regular local ring $T_2$ at the center and a regular system of parameters $z$ of $T_2$, such that $fd$ is a unit times a monomial in $z$. The elements $f$ and $d$ lie in $T_2$ and divide $fd$. By Lemma 3.48.2, part 4, they are units times monomials in $z$.

(2) Lemma 14.18.10, part 3, gives $e = e'/d^N$ with $e' \in C$ and $de' \in \mathfrak{d}(C_2/C)$. In $T_2$ we have $e' = ed^N$, a unit times a monomial in $z$. So $de'$ is a nonzero element of $\mathfrak{d}(C_2/C)$ that is a unit times a monomial in $z$, and $C_2 \subseteq C_{de'}$. The element $f$ is a unit times a monomial in $z$, and $T_2$ is regular. This is the conclusion of DM($K$) for $C$ and $f$.

(3) The conclusion of DM($K$) for $C_1$ and $fd$ gives $C_2 \supseteq C_1$ with a regular local ring $T_2$ at the center, a regular system of parameters $z$ of $T_2$ and a nonzero $e \in C_1$ with $C_2 \subseteq (C_1)_e$, such that $fd$ and $e$ are units times monomials in $z$. So $e \in \mathfrak{d}(C_2/C_1)$. By Lemma 3.48.2, part 4, $f$ and $d$ are units times monomials in $z$. Part 2 applies. $\square$

So M gives all of DM except one monomial element of the relative denominator ideal $\mathfrak{d}(C_2/C_1)$, and by part 3 that element is the same question for $C_1$ in place of $C$. This is the regress of Remark 14.16.13 in an exact form.

**Question 14.18.12 (does M give DM in rank one?).** Let $(K, \nu)$ be a valued function field over $k$ that has a state, with a valuation of rank one. Does M($K$) imply DM($K$)? Equivalently, by Proposition 14.18.2, does DM$^0$($K$) imply DM($K$)?

Status: open. Section 14.19 answers it positively when $\operatorname{trdeg}_kK \le 3$ (Corollary 14.19.12), given [CJS20, Corollary 0.4]. Question 14.19.14 is an equivalent form that mentions no denominator.

Lean: not in Lean.

Question 14.17.6 is the case of rational rank one. The second test valuation needs the case of rational rank two. By Proposition 14.18.2, a positive answer would make DM and M equivalent for these fields.

**Remark 14.18.13 (the obstruction, and what a positive answer would give).**

1. The exceptional set. Let $C \subseteq C_2$ be affine models, let $T_2$ be regular with a regular system of parameters $z$, and let $d \in \mathfrak{d}(C_2/C)$ be a unit times $z^e$ with $e \ge 0$. Let $\mathfrak{P}$ be a prime of $C_2$ inside the center of $\nu$ on $C_2$ at which $C_2$ and $C$ have different local rings. By Lemma 14.18.10, part 2, $d \in \mathfrak{P}$. So the prime $\mathfrak{P}T_2$ contains $z^e$, and it contains some $z_i$ with $e_i \ge 1$. So near the center, the exceptional set of $C_2$ over $C$ lies in the union of the hyperplanes $V(z_i)$ with $z_i \mid d$. With $f$ a monomial in the same $z$, DM asks for a regular model over $C$ whose exceptional set and the set $V(f)$ lie, near the center, in one divisor with normal crossings. In characteristic 0 this is the kind of control that embedded resolution and principalization give. The property M asks of a later state only that $T \subseteq T_2$ and that some elements be monomials (Definition 3.45.2, part 5). It asks nothing about the set where $T_2$ differs from the local rings of $C$. This is the obstruction. Section 14.19 makes it exact: only the exceptional primes of height one of $T_2$ matter (Theorem 14.19.3 and Corollary 14.19.4).
2. Repeating M does not help. Let $C \subseteq C_1 \subseteq C_2 \subseteq C_3$ be affine models. By Lemma 14.18.10, part 3, $\mathfrak{d}(C_3/C) \subseteq \mathfrak{d}(C_2/C) \subseteq \mathfrak{d}(C_1/C)$. So each further model can only shrink the set of allowed denominators. The monomial denominator must already be a denominator of the first model, and the property M gives no means to choose that model. We do not have a counterexample to Question 14.18.12 either.
3. A positive answer. Assume that M($F_n$) implies DM($F_n$) for one test valuation and one $n$. Then M($F_n$), which is statement 1 at the level $n$, gives local uniformization of $\nu$ on $F$, by Corollary 14.17.3, part 3, for the first pair, and by Corollary 14.18.7, part 4, for the second. So the test valuation would not need statement 2. Statement 2 for $F_n/F$ would follow from M($F_n$), because its conclusion would hold. With Proposition 14.17.14, local uniformization on $F$ would follow from SD($F_N/F_n$) for all $N > n$. We do not get a converse. Local uniformization on $F$ gives local uniformization on $F_n$ (Proposition 14.15.3), and we do not know whether it gives M($F_n$).

Status: a remark. Its claims are proved in Lemma 14.18.10, Proposition 14.18.11 and the results it cites.

Lean: not in Lean.

### Exercises

1. In $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt 2 \subseteq \mathbb{R}$, show that $g_1 = \sqrt 2 - 1$ and $g_2 = 2 - \sqrt 2$ form a basis of positive elements with $1 = g_1 + g_2$ and $\sqrt 2 = 2g_1 + g_2$. In Lemma 14.18.4 with $r = 2$, $\nu(z_1) = 1$ and $\nu(z_2) = \sqrt 2$, take $E_1 = z_2/z_1$ and $E_2 = z_1^2/z_2$. Check that $z_1 = E_1E_2$ and $z_2 = E_1^2E_2$, and explain why there is no $W_j$.
2. Let $\Gamma_0 = \mathbb{Z}^2$ with the lexicographic order. Show that $(0, 1)$ is the smallest positive element. Conclude that for no basis $g_1, g_2$ of positive elements is $(0, 1) = n_1g_1 + n_2g_2$ with $n_1, n_2 \ge 1$. So Lemma 14.18.3 needs the archimedean hypothesis.
3. Let $C = k[x, y]$ and $C_1 = C[y/x]$. Show that $\mathfrak{d}(C_1/C) = xC$, and that the primes $\mathfrak{P}$ of $C_1$ with $(C_1)_{\mathfrak{P}} \ne C_{\mathfrak{P} \cap C}$ are those that contain $x$.
4. Show that an ordered group that is cyclic is archimedean, and that a subgroup of an archimedean group is archimedean.
5. Show that Theorem 5.1.1 applies to no field $E_n$ of the tower of Example 14.9.20. Hint: compare the transcendence degree with the rational rank.

### What this section does not prove

- It does not prove statement 1 or statement 2 of Remark 14.14.16 for either test valuation. It does not prove Iso($F_n/F$), DM($F_n$), M($F_n$) or SD($F_N/F_n$) for either test valuation.
- It does not prove local uniformization of $\nu$ on $F$ for either test valuation.
- It does not decide Question 14.17.6 or Question 14.18.12, and it gives no counterexample. Section 14.19 decides them in transcendence degree at most 3.
- It does not decide whether the second test valuation is in $\mathcal{D}_3$.
- Theorems 14.18.5 and 14.18.6 need an archimedean group of values, that is, a valuation of rank one. The section does not treat higher rank, where Lemma 14.18.3 fails (Exercise 2).
- It does not prove kernel K3, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Definition 14.18.1: a definition.
- Proposition 14.18.2: proved here, given Proposition 3.48.8 and Lemma 3.48.2.
- Lemma 14.18.3: proved here, given Lemma 3.48.5.
- Lemma 14.18.4: proved here, given Lemma 14.18.3, Lemma 3.48.2 and Steps 1 to 4 of the proof of Lemma 3.48.6.
- Theorem 14.18.5: proved here, given Lemma 14.18.4, Lemma 14.16.2, Theorem 14.16.3 and [Mat, Theorem 20.3].
- Theorem 14.18.6: proved here, given Theorem 14.18.5 and the proofs of Corollary 14.16.5, Proposition 14.16.6 and Theorem 14.16.8.
- Corollary 14.18.7: proved here, given Theorem 14.18.6, Proposition 14.18.2, Theorem 14.14.13, Lemma 3.45.6 and Corollary 14.15.9.
- Proposition 14.18.8: proved here, given Theorem 5.1.1, Theorem 14.14.13 and Corollary 14.14.5. Its conclusions M($E_n$) and M($E$) have the status of Theorem 5.1.1.
- Remarks 14.18.9 and 14.18.13: remarks.
- Lemma 14.18.10: proved here.
- Proposition 14.18.11: proved here, given Proposition 14.18.2, Lemma 14.18.10 and Lemma 3.48.2.
- Question 14.18.12: open. Question 14.17.6 stays open. Both have a positive answer in transcendence degree at most 3 (Corollary 14.19.12).
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The strict basis of Lemma 14.18.3 is the lattice lemma applied to a set enlarged by small elements. The toric chart of Lemma 14.18.4 is the chart of Lemma 3.48.6 with that basis. The denominator ideal of Lemma 14.18.10 is the radical of a conductor. We do not cite a source for these forms, and the proofs are complete.

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 20.3, a regular local ring is a unique factorization domain, in Theorem 14.18.5 and through Lemma 3.48.2.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter I, Theorem 1.8A, through Step 3 of the proof of Lemma 3.48.6 in Lemma 14.18.4.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Used: Theorem 1.1, in Remark 14.18.9, for comparison only.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: through Theorem 3.48.7, in Proposition 14.18.8, only to say which input Theorem 5.1.1 replaces.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: through Theorem 3.48.7, in Proposition 14.18.8, only to say which input Theorem 5.1.1 replaces.
