---
title: Arc charts in the complete case
nodes: []
sources: [Kap42, Kuh10, Kuh-book, KK09, Mat, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Arc charts in the complete case

Section 11.15 shows that a pair with an arc chart is in the complete case (Corollary 11.15.4), and it builds pairs with $\Gamma \cong \mathbb{Z}^r$, $r \ge 2$, that are not in the complete case and have no arc chart (Theorem 11.15.7). Problem 11.15.10 asks the converse question: does each pair in the complete case with $s \ge 1$ have an arc chart? A positive answer would give $\mathrm{MJ}(F, \nu)$ for each pair whose subfields of finite index are all in the complete case (Corollary 11.14.11). This section answers the question in the negative, and it describes exactly which pairs have an arc chart.

The idea is the following. A pair in the complete case has a valued embedding $\sigma$ into the field $S_\gamma$ of admissible series (Proposition 11.15.6). An arc chart needs more: the parameters $y_l$ must go to power series in the images of the $x_i$, after a monomial change of the variables. A monomial change of the variables turns the series with support in a translate of a rational cone of positive values into Laurent monomials times power series, and no other series. We call these series *conical*. They form a subfield of $S_\gamma$. We prove that a pair has an arc chart if and only if some separating transcendence basis over $k(x)$ goes to conical series (Theorem 11.16.6). The proof needs one new step: an arc chart lifts along a dense finite separable extension (Theorem 11.16.5). As a consequence, each subfield of finite index of a rational arc pair with the same value group has an arc chart, so $\mathrm{MJ}(F, \nu)$ holds for it (Corollary 11.16.8). This is a new case of Problem 11.14.16. On the other side, an element whose series comes close to the hyperplane $\beta \cdot \gamma = 0$ at a small angle blocks each arc chart (Theorem 11.16.9). For each $r \ge 2$ we build such an element in a pair of $\mathcal{C}(r + 1, k)$ in the complete case (Theorem 11.16.10). For $r = 2$ this pair lies in $\mathcal{C}(3, k)$ with $s = 1$.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1, arc charts (Definition 11.14.2), chart data (Definition 11.13.4), rational arc pairs (Proposition 11.14.14), and the notation of Section 11.15: the field $S_\gamma$ of admissible series with the valuation $\nu_S$, the truncation $a_{\le\lambda}$ (Lemma 11.15.3, part 3), valued embeddings, dense subfields (Definition 3.45.4) and the complete case. A pair $(F, \nu)$ has rank one, so we take its values in $\mathbb{R}$, and $\Gamma_M = \nu(M^\times)$ for a subfield $M$.

In this section $\gamma \in \mathbb{R}^r$ always has positive entries that are linearly independent over $\mathbb{Q}$. For $\beta \in \mathbb{R}^r$ we write $|\beta| = \sum_i|\beta_i|$ and $\beta \cdot \gamma = \sum_i\beta_i\gamma_i$. For vectors $g_1, \dots, g_m \in \mathbb{R}^r$ we write $\operatorname{cone}(g_1, \dots, g_m) = \mathbb{R}_{\ge 0}g_1 + \dots + \mathbb{R}_{\ge 0}g_m$, and for $\beta_0 \in \mathbb{R}^r$ and a set $\Delta$ we write $\beta_0 + \Delta = \{\beta_0 + \beta : \beta \in \Delta\}$. The support $\operatorname{supp}a$ of $a = \sum_\beta a_\beta X^\beta \in S_\gamma$ is the set of the $\beta \in \mathbb{Z}^r$ with $a_\beta \ne 0$. By Lemma 11.15.3, part 3, if $a$ is the limit of a sequence $(a_m)$ in $S_\gamma$, then each coefficient of $a$ is a coefficient of some $a_m$, so $\operatorname{supp}a \subseteq \bigcup_m\operatorname{supp}a_m$. We use this fact several times.

We use Volume 5, Lemma 2.1.4, the lattice lemma, in the form quoted in Section 11.13: if $\Gamma \cong \mathbb{Z}^r$ is an ordered group and $E \subseteq \Gamma$ is a finite set of elements $\ge 0$, then $\Gamma$ has a basis $m_1, \dots, m_r$ of positive elements such that each element of $E$ lies in $\mathbb{N}m_1 + \dots + \mathbb{N}m_r$.

### Conical series

**Definition 11.16.1 (positive cone, conical series).** A *positive cone* for $\gamma$ is a set $\Delta = \operatorname{cone}(g_1, \dots, g_m)$ with finitely many $g_j \in \mathbb{Z}^r$ such that $g_j \cdot \gamma > 0$ for each $j$ and $e_1, \dots, e_r$ are among the $g_j$. An element $a \in S_\gamma$ is *conical* if $a = 0$ or $\operatorname{supp}a \subseteq \beta_0 + \Delta$ for some $\beta_0 \in \mathbb{Z}^r$ and some positive cone $\Delta$. We write $S^c_\gamma$ for the set of the conical elements of $S_\gamma$.

This statement is not in Lean.

Each power series is conical, with $\beta_0 = 0$ and $\Delta = \operatorname{cone}(e_1, \dots, e_r)$. For $r = 1$ each admissible series is conical (Exercise 4). For $r \ge 2$ this fails (Theorem 11.16.10).

**Lemma 11.16.2 (positive cones).** Let $\Delta = \operatorname{cone}(g_1, \dots, g_m)$ be a positive cone for $\gamma$.

1. Let $c_\Delta = \min_jg_j \cdot \gamma / \max_j|g_j|$. Then $c_\Delta > 0$, and $\beta \cdot \gamma \ge c_\Delta|\beta|$ for each $\beta \in \Delta$. The set $\Delta \cap \mathbb{Z}^r$ is closed under addition. If $\Delta'$ is a second positive cone, then $\Delta + \Delta'$ is a positive cone that contains $\Delta$ and $\Delta'$, and $\Delta + \Delta = \Delta$.
2. Let $\beta_0 \in \mathbb{Z}^r$. For each $\lambda \in \mathbb{R}$ only finitely many $\beta \in (\beta_0 + \Delta) \cap \mathbb{Z}^r$ have $\beta \cdot \gamma \le \lambda$. So each formal sum with support in $\beta_0 + \Delta$ is admissible.
3. Let $\beta_0 \in \mathbb{Z}^r$. There is a positive cone $\Delta'$ that contains each $\beta \in (\beta_0 + \Delta) \cap \mathbb{Z}^r$ with $\beta \cdot \gamma \ge 0$.
4. There is a chart datum $b_1, \dots, b_r$ for $\gamma$ with $\Delta \cap \mathbb{Z}^r \subseteq \mathbb{N}b_1 + \dots + \mathbb{N}b_r$.

This statement is not in Lean. The lattice lemma that part 4 uses is `Singularity.latticeLemma`.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. Each $g_j$ is a nonzero vector of $\mathbb{Z}^r$, so $|g_j| \ge 1$, and $g_j \cdot \gamma > 0$. So $c_\Delta > 0$. Let $\beta = \sum_jt_jg_j$ with $t_j \ge 0$. Then $\beta \cdot \gamma = \sum_jt_j(g_j \cdot \gamma) \ge \min_j(g_j \cdot \gamma)\sum_jt_j$ and $|\beta| \le \sum_jt_j|g_j| \le \max_j|g_j|\sum_jt_j$. This gives the inequality. A sum of two elements of $\Delta$ lies in $\Delta$, and a sum of two integer vectors is an integer vector. The set $\Delta + \Delta'$ is the cone of the union of the two families of generators. These generators are integer vectors with positive values, and $e_1, \dots, e_r$ are among them. So it is a positive cone. It contains $\Delta$ and $\Delta'$, because $0$ lies in both. The equality $\Delta + \Delta = \Delta$ holds because $\Delta$ is closed under addition and contains $0$.

Part 2. Let $\beta \in \beta_0 + \Delta$ with $\beta \cdot \gamma \le \lambda$. By part 1, $c_\Delta|\beta - \beta_0| \le (\beta - \beta_0) \cdot \gamma \le \lambda - \beta_0 \cdot \gamma$. So $\beta$ lies in a bounded set, and this set contains only finitely many integer vectors. This is the definition of an admissible sum.

Part 3. Let $\beta \in (\beta_0 + \Delta) \cap \mathbb{Z}^r$, and write $\beta = \beta_0 + \sum_jt_jg_j$ with $t_j \ge 0$. Let $n_j = \lfloor t_j\rfloor$ and $\varphi = \beta_0 + \sum_j(t_j - n_j)g_j$. Then $\beta = \varphi + \sum_jn_jg_j$, and $\varphi = \beta - \sum_jn_jg_j$ is an integer vector. It lies in the bounded set $\beta_0 + \{\sum_jf_jg_j : 0 \le f_j < 1\}$. So $\varphi$ lies in a finite set $\Phi \subseteq \mathbb{Z}^r$ that depends only on $\beta_0$ and $\Delta$. For $\varphi \in \Phi$ let $N_\varphi$ be the set of the $n \in \mathbb{N}^m$ with $(\varphi + \sum_jn_jg_j) \cdot \gamma > 0$. If $n \in N_\varphi$ and $n' \in \mathbb{N}^m$ with $n' \ge n$ in each coordinate, then $n' \in N_\varphi$, because each $g_j$ has a positive value. By the lemma of Dickson (Lemma 11.14.1, part 4), $N_\varphi$ has finitely many minimal elements, and each element of $N_\varphi$ lies above one of them. Let $\Delta'$ be the cone of the vectors $g_1, \dots, g_m$ and of the vectors $\varphi + \sum_jn_jg_j$ for $\varphi \in \Phi$ and $n$ a minimal element of $N_\varphi$. These are finitely many integer vectors with positive values, and $e_1, \dots, e_r$ are among them. So $\Delta'$ is a positive cone. Let $\beta$ be as above with $\beta \cdot \gamma > 0$. Then $n \in N_\varphi$, and $n$ lies above a minimal element $n^0$. So $\beta = (\varphi + \sum_jn^0_jg_j) + \sum_j(n_j - n^0_j)g_j$ lies in $\Delta'$. If $\beta \cdot \gamma = 0$, then $\beta = 0$, because the $\gamma_i$ are linearly independent over $\mathbb{Q}$, and $0 \in \Delta'$.

Part 4. By Lemma 11.15.1, part 1, the map $\beta \mapsto \beta \cdot \gamma$ is an isomorphism of $\mathbb{Z}^r$ onto the ordered group $\Gamma' = \bigoplus_i\mathbb{Z}\gamma_i \subseteq \mathbb{R}$. The lattice lemma, applied to $\Gamma'$ and the values of $g_1, \dots, g_m$, gives a basis of $\Gamma'$ of positive elements such that each $g_j \cdot \gamma$ is a combination of the basis with coefficients in $\mathbb{N}$. Let $b_1, \dots, b_r \in \mathbb{Z}^r$ be the preimages of this basis. They are a basis of $\mathbb{Z}^r$, $b_j \cdot \gamma > 0$, and each $g_j$ lies in $\mathbb{N}b_1 + \dots + \mathbb{N}b_r$, because the map is injective. In particular each $e_i$ lies there, so $b_1, \dots, b_r$ is a chart datum for $\gamma$. Then $\Delta \subseteq \operatorname{cone}(b_1, \dots, b_r)$. Let $\beta \in \Delta \cap \mathbb{Z}^r$. Then $\beta = \sum_jt_jb_j$ with real $t_j \ge 0$, and $\beta = \sum_ja_jb_j$ with $a_j \in \mathbb{Z}$, because the $b_j$ are a basis of $\mathbb{Z}^r$. They are also a basis of $\mathbb{R}^r$, so $t_j = a_j$, and $a_j \in \mathbb{N}$. $\square$

**Proposition 11.16.3 (the field of conical series).** $S^c_\gamma$ is a subfield of $S_\gamma$. It contains $k[[X]]$ and the fraction field of $k[[X]]$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Let $a, b \in S^c_\gamma$ be nonzero, with $\operatorname{supp}a \subseteq \beta_a + \Delta_a$ and $\operatorname{supp}b \subseteq \beta_b + \Delta_b$. Let $\Delta = \Delta_a + \Delta_b$, a positive cone by Lemma 11.16.2, part 1.

Sums. Let $\beta_m \in \mathbb{Z}^r$ be the vector of the coordinatewise minima of $\beta_a$ and $\beta_b$. Then $\beta_a - \beta_m \in \mathbb{N}^r \subseteq \Delta$, so $\beta_a + \Delta_a \subseteq \beta_m + \Delta$. In the same way $\beta_b + \Delta_b \subseteq \beta_m + \Delta$. So $\operatorname{supp}(a \pm b) \subseteq \beta_m + \Delta$.

Products. Each point of $\operatorname{supp}(ab)$ is $\beta + \beta'$ with $\beta \in \operatorname{supp}a$ and $\beta' \in \operatorname{supp}b$. So $\operatorname{supp}(ab) \subseteq \beta_a + \beta_b + \Delta$.

Inverses. Let $\mu = \operatorname{lexp}a$ be the point of $\operatorname{supp}a$ of least value, with the coefficient $d \ne 0$. Then $a = dX^\mu(1 + \varepsilon)$ with $\varepsilon = (a - dX^\mu)/(dX^\mu)$. The support of $\varepsilon$ lies in $(\beta_a - \mu) + \Delta_a$, and each of its points has a positive value. By Lemma 11.16.2, part 3, there is a positive cone $\Delta'$ that contains $\operatorname{supp}\varepsilon$. The partial sums of $\sum_{m \ge 0}(-\varepsilon)^m$ have their supports in $\Delta' \cap \mathbb{Z}^r$, by the rule for products and Lemma 11.16.2, part 1. We have $\nu_S(\varepsilon^m) = m\nu_S(\varepsilon) \to \infty$, so the series converges in the complete field $S_\gamma$, and its limit is $(1 + \varepsilon)^{-1}$. By the remark on limits in the setting, $\operatorname{supp}(1 + \varepsilon)^{-1} \subseteq \Delta'$. So $\operatorname{supp}a^{-1} \subseteq -\mu + \Delta'$.

So $S^c_\gamma$ is a subfield. It contains $k[[X]]$ by the remark after Definition 11.16.1. So it contains the fraction field of $k[[X]]$, which lies in $S_\gamma$ by Lemma 11.15.3, part 2. $\square$

### Embeddings that fix the variables

**Lemma 11.16.4 (embeddings that fix the variables).** Let $(M, \nu) \in \mathcal{C}(n, k)$ with the transcendence defect $s$. Let $x_1, \dots, x_r \in M$ have the values $\gamma_i = \nu(x_i)$, and let $\sigma : M \to S_\gamma$ be a valued embedding with $\sigma(x_i) = X_i$ for each $i$.

1. For each $a \in M$ and each $\lambda \in \mathbb{R}$ there is a Laurent polynomial $P$ with $\nu(a - P(x)) > \lambda$. So $k(x_1, \dots, x_r)$ is dense in $M$. We have $\Gamma_M = \bigoplus_i\mathbb{Z}\gamma_i$ and $r = n - s$, and $(M, \nu)$ is in the complete case. The map $\sigma$ is the only valued embedding of $M$ into $S_\gamma$ with $\sigma(x_i) = X_i$.
2. The family $x_1, \dots, x_r$ is $p$-independent in $M$. So $M$ has elements $z_1, \dots, z_s$ such that $x, z$ is a separating transcendence basis of $M/k$. Then $z$ is a separating transcendence basis of $M/k(x)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Let $P = \sigma(a)_{\le\lambda}$, a Laurent polynomial by Lemma 11.15.3, part 3. Since $\sigma(x_i) = X_i$, we have $\sigma(P(x)) = P$, so $\nu(a - P(x)) = \nu_S(\sigma(a) - P) > \lambda$. So $k(x)$ is dense in $M$. The values of $M$ are values of $\nu_S$, so $\Gamma_M \subseteq \bigoplus_i\mathbb{Z}\gamma_i$, and $\Gamma_M$ contains each $\gamma_i$. So $\Gamma_M = \bigoplus_i\mathbb{Z}\gamma_i$, and $r$ is the rational rank of $\Gamma_M$, that is, $n - s$ (Definition 11.1.1). By Lemma 11.15.1, part 1, $x_1, \dots, x_r$ are algebraically independent, so $k(x)$ is a subfunction field of transcendence degree $r$ with a value group of rational rank $r$. So $\nu$ is an Abhyankar valuation on $k(x)$, and $(M, \nu)$ is in the complete case. A second valued embedding $\sigma'$ with $\sigma'(x_i) = X_i$ agrees with $\sigma$ on $k(x)$, because both are homomorphisms of $k$-algebras. By Lemma 11.15.3, part 4, applied to the dense subfield $k(x)$, $\sigma' = \sigma$.

Part 2. The Frobenius map. The map $a \mapsto a^p$ is a ring homomorphism of $S_\gamma$ with $\nu_S(a^p) = p\nu_S(a)$. For a Laurent polynomial $Q = \sum_\beta a_\beta X^\beta$ we have $Q^p = \sum_\beta a_\beta^pX^{p\beta}$. Let $a \in S_\gamma$. Then $\nu_S(a^p - (a_{\le\lambda})^p) = p\nu_S(a - a_{\le\lambda}) > p\lambda$, so $a^p$ is the limit of the $(a_{\le\lambda})^p$. By the remark on limits, $\operatorname{supp}a^p \subseteq p\mathbb{Z}^r$.

The $p$-independence. Let $c_\alpha \in M$, for $\alpha \in \mathbb{N}^r$ with $0 \le \alpha_i < p$, with $\sum_\alpha c_\alpha^px^\alpha = 0$. Apply $\sigma$: $\sum_\alpha X^\alpha\sigma(c_\alpha)^p = 0$. The support of $X^\alpha\sigma(c_\alpha)^p$ lies in the class $\alpha + p\mathbb{Z}^r$, and these classes are distinct for distinct $\alpha$. So no two terms have a common point of support, and each term is $0$. So $\sigma(c_\alpha) = 0$ and $c_\alpha = 0$ for each $\alpha$. This is the $p$-independence of $x_1, \dots, x_r$ over $M^p$.

The basis. By (F1) of Section 11.4, the elements $dx_1, \dots, dx_r$ are linearly independent in $\Omega_{M/k}$. By (F2), the family $x$ is contained in a $p$-basis $B$ of $M$, and by (F1) and (F3), the $db$ for $b \in B$ are a basis of $\Omega_{M/k}$, of dimension $n$. So $B = \{x_1, \dots, x_r, z_1, \dots, z_s\}$ for some $z_l \in M$. Let $E = k(x, z)$. The image of $\Omega_{E/k} \otimes_EM \to \Omega_{M/k}$ contains a basis of $\Omega_{M/k}$. By (F3) for $E$, $\Omega_{E/k}$ has the dimension $\operatorname{trdeg}_kE$, so $\operatorname{trdeg}_kE \ge n$. So $x, z$ are algebraically independent, and $M/E$ is algebraic and finitely generated, so finite. The exact sequence $\Omega_{E/k} \otimes_EM \to \Omega_{M/k} \to \Omega_{M/E} \to 0$ [Mat, Section 25] gives $\Omega_{M/E} = 0$. So the finite extension $M/E$ is separable [Mat, Section 26]. So $x, z$ is a separating transcendence basis of $M/k$. The elements $z$ are algebraically independent over $k(x)$, and $M/k(x)(z)$ is finite and separable, so $z$ is a separating transcendence basis of $M/k(x)$. $\square$

### Lifting an arc chart

**Theorem 11.16.5 (lifting along a dense separable extension).** Let $(M, \nu) \in \mathcal{C}(n, k)$, and let $E$ be a field with $k \subseteq E \subseteq M$ such that $M/E$ is finite and separable and $E$ is dense in $M$. Give $E$ the restriction of $\nu$, so that $(E, \nu) \in \mathcal{C}(n, k)$ by Proposition 11.2.5, part 1. Assume that $(E, \nu)$ has an arc chart. Then $(M, \nu)$ has an arc chart. More exactly, there are an arc chart $(R, x, y, \iota)$ of $(E, \nu)$, the local ring of an affine model $A_1$, and an element $\theta' \in M$ with $M = E(\theta')$, such that the local ring $R'$ of $A_2 = A_1[\theta']$ at the center of $\nu$ has the regular system of parameters $x, y$, and $(R', x, y, \iota')$ is an arc chart of $(M, \nu)$ for a homomorphism $\iota'$ that extends $\iota$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* If $M = E$ there is nothing to prove. Let $d = [M : E] \ge 2$.

Step 1: an integral generator. By the theorem of the primitive element, $M = E(\theta)$ for some $\theta$. Let $T^d + a_{d-1}T^{d-1} + \dots + a_0$ be its minimal polynomial over $E$. For $t \in E^\times$ the minimal polynomial of $t\theta$ is $T^d + ta_{d-1}T^{d-1} + \dots + t^da_0$. The group $\Gamma_E$ contains elements as large as we want, so we can choose $t$ with $\nu(t^{d-i}a_i) \ge 0$ for each $i < d$. We replace $\theta$ by $t\theta$. Now the minimal polynomial $G$ of $\theta$ is monic with coefficients in $\mathcal{O}_\nu \cap E$. Then $\nu(\theta) \ge 0$: otherwise $\theta^d$ has a smaller value than each other term of $G(\theta)$, and $G(\theta) \ne 0$. The polynomial $G$ is separable, so $G'(\theta) \ne 0$. Let $e = \nu(G'(\theta))$. Then $e \ge 0$, because $G'$ has coefficients in $\mathcal{O}_\nu$.

Step 2: a generator of positive value. The field $E$ is dense in $M$, so there is $b \in E$ with $\nu(\theta - b) > e$. Then $\nu(b) \ge 0$. We have $G'(b) - G'(\theta) = (b - \theta)Q(b, \theta)$ for a polynomial $Q$ with coefficients in $\mathcal{O}_\nu \cap E$, so $\nu(G'(b) - G'(\theta)) > e$. So $w = G'(b) \in E$ has $\nu(w) = e$, and $w \ne 0$. Let $\theta' = (\theta - b)/w$. Then $\nu(\theta') = \nu(\theta - b) - e > 0$, and $E(\theta') = E(\theta) = M$.

Step 3: the equation of $\theta'$. Write $G(b + U) = \sum_{i=0}^dG^{[i]}(b)U^i$, where $G^{[i]}$ is the $i$-th Hasse derivative of $G$. Its coefficients are integer multiples of the coefficients of $G$, so $G^{[i]}(b) \in \mathcal{O}_\nu \cap E$. We have $G^{[1]} = G'$. Put $U = wT$ and divide by $w^2$:
$$H(T) = \frac{G(b + wT)}{w^2} = h_0 + T + \sum_{i=2}^dh_iT^i, \qquad h_0 = \frac{G(b)}{w^2}, \qquad h_i = G^{[i]}(b)w^{i-2} \ (i \ge 2).$$
So $h_2, \dots, h_d \in \mathcal{O}_\nu \cap E$. We have $H(\theta') = G(\theta)/w^2 = 0$, so $h_0 = -\theta' - \sum_{i \ge 2}h_i\theta'^i$, and $\nu(h_0) \ge \nu(\theta') > 0$.

Step 4: a chart of $E$. Let $A_0$ be the affine model of some arc chart of $(E, \nu)$, and let $A = A_0[h_0, h_2, \dots, h_d]$. It is an affine model of $E/k$ in $\mathcal{O}_\nu$. By Proposition 11.14.10 there is an arc chart $(R, x, y, \iota)$ of $(E, \nu)$, the local ring of an affine model $A_1$ with $A \subseteq A_1 \subseteq \mathcal{O}_\nu$. Let $\mathfrak{m}$ be the maximal ideal of $R$, and $\gamma_i = \nu(x_i)$. Then $h_i \in R$ for each $i$, and $h_0 \in \mathfrak{m}$, because $\nu(h_0) > 0$.

Step 5: the regular ring $R'$. Let $A_2 = A_1[\theta']$. It lies in $\mathcal{O}_\nu$, it is generated over $k$ by finitely many elements, and its fraction field contains $E$ and $\theta'$, so it is $M$. So $A_2$ is an affine model of $M/k$. Let $R'$ be its local ring at the center of $\nu$, with the maximal ideal $\mathfrak{m}'$. The center of $\nu$ on $A_1$ is the trace of the center on $A_2$, so $R \subseteq R'$. Let $I = (x, y)R'$. Then $\mathfrak{m}R' = I$. Let $u = 1 + \sum_{i \ge 2}h_i\theta'^{i-1} \in A_2$. Then $\nu(u - 1) > 0$, so $\nu(u) = 0$, and $u$ is a unit of $R'$. The equation $H(\theta') = 0$ says $\theta'u = -h_0$. So $\theta' = -h_0u^{-1} \in I$. Each element of $A_2$ is a polynomial in $\theta'$ with coefficients in $A_1$, so it is an element of $A_1$ plus an element of $I$. The residue field of $R$ is $k$ by Proposition 11.2.5, part 4, so each element of $A_1$ is an element of $k$ plus an element of $\mathfrak{m}$. So each $g \in A_2$ is $c + g_1$ with $c \in k$ and $g_1 \in I$. If $g$ lies in the center of $\nu$, then $\nu(c) = \nu(g - g_1) > 0$, so $c = 0$ and $g \in I$. The ideal $\mathfrak{m}'$ is generated by the center of $\nu$ on $A_2$, so $\mathfrak{m}' \subseteq I \subseteq \mathfrak{m}'$. By Proposition 11.2.5, part 4, $\dim R' = n$. So $R'$ is regular, and its maximal ideal is generated by the $n$ elements $x, y$, which are a regular system of parameters [Mat, Section 14]. The values $\gamma_i$ are linearly independent over $\mathbb{Q}$. So $R'$ with $x, y$ satisfies conditions 1 to 3 of Definition 11.14.2.

Step 6: the valued embedding. By Corollary 11.15.4, part 1, $\iota$ extends to a valued embedding $\sigma_E : E \to S_\gamma$. By Lemma 11.15.3, part 4, $\sigma_E$ extends to a valued embedding $\sigma : M \to S_\gamma$, because $E$ is dense in $M$. Then $\sigma = \iota$ on $R$. Let
$$H^\iota(T) = \iota(h_0) + T + \sum_{i \ge 2}\iota(h_i)T^i \in k[[X]][T].$$
By Lemma 11.14.3, part 1, $\iota(h_0) \in (X)$. The element $\sigma(\theta')$ is a root of $H^\iota$ in $S_\gamma$, and $\nu_S(\sigma(\theta')) = \nu(\theta') > 0$.

Step 7: a root in $k[[X]]$. Let $\Psi(t) = -\iota(h_0) - \sum_{i \ge 2}\iota(h_i)t^i$ for $t \in (X)$. Then $\Psi(t) \in (X)$. For $t_1, t_2 \in (X)$,
$$\Psi(t_1) - \Psi(t_2) = -(t_1 - t_2)\sum_{i \ge 2}\iota(h_i)(t_1^{i-1} + t_1^{i-2}t_2 + \dots + t_2^{i-1}),$$
and the sum lies in $(X)$. So $t_1 - t_2 \in (X)^N$ gives $\Psi(t_1) - \Psi(t_2) \in (X)^{N+1}$. Let $t_0 = 0$ and $t_{m+1} = \Psi(t_m)$. Then $t_{m+1} - t_m \in (X)^{m+1}$, so $(t_m)$ converges in $k[[X]]$ to some $t_* \in (X)$ with $\Psi(t_*) = t_*$, that is, $H^\iota(t_*) = 0$.

Step 8: uniqueness of the root. Let $t_1, t_2 \in S_\gamma$ be roots of $H^\iota$ with $\nu_S(t_1) > 0$ and $\nu_S(t_2) > 0$. Then
$$0 = H^\iota(t_1) - H^\iota(t_2) = (t_1 - t_2)\Big(1 + \sum_{i \ge 2}\iota(h_i)(t_1^{i-1} + \dots + t_2^{i-1})\Big).$$
Each $\iota(h_i)$ has a value at least $0$, and each monomial in $t_1, t_2$ of positive degree has a positive value. So the second factor has the value $0$, and $t_1 = t_2$. The root $t_*$ has a positive value by Lemma 11.14.1, part 3, and Lemma 11.15.3, part 2. So $\sigma(\theta') = t_* \in (X)k[[X]]$.

Step 9: the arc chart. The map $\sigma$ sends $A_1$ into $\iota(R) \subseteq k[[X]]$ and $\theta'$ into $k[[X]]$, so it sends $A_2$ into $k[[X]]$. An element of $A_2$ outside the center of $\nu$ has the value $0$, so its image has the value $\nu_\gamma = 0$ and is a unit of $k[[X]]$ by Lemma 11.14.1, part 3. So $\sigma(R') \subseteq k[[X]]$. Let $\iota' = \sigma|_{R'}$. It is a homomorphism of $k$-algebras with $\iota'(x_i) = X_i$, it extends $\iota$, and $\nu(g) = \nu_S(\sigma(g)) = \nu_\gamma(\iota'(g))$ for $g \in R'$ by Lemma 11.15.3, part 2. So $(R', x, y, \iota')$ is an arc chart of $(M, \nu)$. $\square$

The proof uses the density of $E$ twice: in Step 2, to find a generator of positive value with a simple equation, and in Step 6, to extend the embedding. Step 8 then shows that the extended embedding sends $\theta'$ to a power series. We do not know if the theorem holds without the density.

### A criterion for an arc chart

**Theorem 11.16.6 (a criterion for an arc chart).** Let $(M, \nu) \in \mathcal{C}(n, k)$ with the transcendence defect $s$, and let $r = n - s$. The following are equivalent.

1. $(M, \nu)$ has an arc chart.
2. There are elements $x_1, \dots, x_r, y_1, \dots, y_s \in M$, whose values $\gamma_i = \nu(x_i)$ are positive and linearly independent over $\mathbb{Q}$, and a valued embedding $\sigma : M \to S_\gamma$, such that $\sigma(x_i) = X_i$, $\sigma(y_l) \in (X)k[[X]]$, and $M/k(x, y)$ is finite and separable.
3. There are elements $x_1, \dots, x_r \in M$, whose values $\gamma_i = \nu(x_i)$ are positive and linearly independent over $\mathbb{Q}$, a valued embedding $\sigma : M \to S_\gamma$ with $\sigma(x_i) = X_i$, and a separating transcendence basis $z_1, \dots, z_s$ of $M/k(x)$ such that each $\sigma(z_l)$ is conical.

In particular, if $\sigma : M \to S_\gamma$ is a valued embedding with $\sigma(x_i) = X_i$ for some $x_i \in M$ and $\sigma(M) \subseteq S^c_\gamma$, then $(M, \nu)$ has an arc chart, and Corollary 11.14.11, part 1, gives $\mathrm{MJ}(F, \nu)$ for $M$, for each $(F, \nu) \in \mathcal{C}(n, k)$ that contains $M$ with $[F : M] < \infty$.

This statement is not in Lean. The lattice lemma that the proof uses, through Lemma 11.16.2, part 4, is `Singularity.latticeLemma`.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* From 1 to 2. Let $(R, x, y, \iota)$ be an arc chart with the values $\gamma$ and the arc $\varphi$. By Lemma 11.14.3, part 2, it has $r = n - s$ parameters $x_i$, and their values are positive and linearly independent. By Corollary 11.15.4, part 1, $\iota$ extends to a valued embedding $\sigma$ with $\sigma(x_i) = X_i$ and $\sigma(y_l) = \varphi_l$, and $\varphi_l \in (X)$ by Lemma 11.14.3, part 1. By Corollary 11.15.4, part 3, $M/E$ is finite, where $E = k(x, y)$. By Lemma 11.4.1, parts 1 and 4, with $\tau = 0$, the elements $dx_1, \dots, dx_r, dy_1, \dots, dy_s$ are a basis of $\Omega_{M/k}$. So the map $\Omega_{E/k} \otimes_EM \to \Omega_{M/k}$ is surjective, and the exact sequence of [Mat, Section 25] gives $\Omega_{M/E} = 0$. So $M/E$ is separable [Mat, Section 26].

From 2 to 3. The extension $M/k(x)(y)$ is finite and separable, and $M/k(x)$ has the transcendence degree $s$. So $y$ is algebraically independent over $k(x)$, and $y$ is a separating transcendence basis of $M/k(x)$. Each $\sigma(y_l)$ is a power series, so it is conical.

From 3 to 1. The cone. Each $z_l$ is transcendental over $k(x)$, so $\sigma(z_l) \ne 0$. Write $\operatorname{supp}\sigma(z_l) \subseteq \beta_l + \Delta_l$ with $\beta_l \in \mathbb{Z}^r$ and a positive cone $\Delta_l$. Let $\Delta = \operatorname{cone}(e_1, \dots, e_r) + \Delta_1 + \dots + \Delta_s$, a positive cone by Lemma 11.16.2, part 1. Then $\operatorname{supp}\sigma(z_l) \subseteq \beta_l + (\Delta \cap \mathbb{Z}^r)$. By Lemma 11.16.2, part 4, there is a chart datum $b_1, \dots, b_r$ for $\gamma$ with $\Delta \cap \mathbb{Z}^r \subseteq \mathbb{N}b_1 + \dots + \mathbb{N}b_r$. Let $B$ be the matrix with the rows $b_j$, and $C = B^{-1}$, as after Definition 11.13.4. Let $\gamma'_j = b_j \cdot \gamma$ and $x'_j = x^{b_j}$. By Lemma 11.14.4, part 2, the entries of $\gamma'$ are positive and linearly independent over $\mathbb{Q}$, and by Lemma 11.14.4, part 5, $x_i = x'^{C_i}$. So $k(x') = k(x)$.

The change of variables. For each $\beta \in \mathbb{Z}^r$ we have $(C^{\mathsf{T}}\beta) \cdot \gamma' = \beta \cdot \gamma$, by the computation in the proof of Lemma 11.14.4, part 2. The map $\beta \mapsto C^{\mathsf{T}}\beta$ is an automorphism of the group $\mathbb{Z}^r$. So the map
$$\rho : S_\gamma \to S_{\gamma'}, \qquad \sum_\beta a_\beta X^\beta \mapsto \sum_\beta a_\beta X'^{C^{\mathsf{T}}\beta}$$
is well defined and bijective, and $\nu_{S}(\rho(a)) = \nu_S(a)$. It is additive, and it is multiplicative, because the coefficient of $X^v$ in $ab$ is $\sum_{\beta + \beta' = v}a_\beta b_{\beta'}$ and $C^{\mathsf{T}}$ is additive and injective. So $\rho$ is a valued isomorphism of fields over $k$. We have $\rho(X^{b_j}) = X'^{C^{\mathsf{T}}b_j} = X'_j$, because $C^{\mathsf{T}}B^{\mathsf{T}} = (BC)^{\mathsf{T}}$ is the identity. Let $\sigma' = \rho \circ \sigma$. It is a valued embedding of $M$ into $S_{\gamma'}$ with $\sigma'(x'_j) = X'_j$.

The new parameters. By Lemma 11.14.4, part 4, $C^{\mathsf{T}}\delta \in \mathbb{N}^r$ for each $\delta \in \Delta \cap \mathbb{Z}^r$. So $\operatorname{supp}\sigma'(z_l) \subseteq \mu_l + \mathbb{N}^r$ with $\mu_l = C^{\mathsf{T}}\beta_l$, and $\sigma'(z_l) = X'^{\mu_l}f_l$ with $f_l \in k[[X']]$. Let $y_l = x'^{-\mu_l}z_l - f_l(0) \in M$ and $\psi_l = f_l - f_l(0) \in (X')k[[X']]$. Then $\sigma'(y_l) = \psi_l$. Let $E = k(x', y)$. Then $E = k(x, z)$, because $k(x') = k(x)$ and $f_l(0) \in k$. So $M/E$ is finite and separable, and the $n$ generators $x', y$ of $E$ are algebraically independent.

The arc chart of $E$. Let $Q \in k[X', Y]$ with $Q(X', \psi) = 0$. Then $\sigma'(Q(x', y)) = 0$, so $Q(x', y) = 0$ and $Q = 0$. So $\psi_1, \dots, \psi_s$ are algebraically independent over $k(X')$. For $g \in E$ we have $\nu(g) = \nu_S(\sigma'(g)) = \nu_{\gamma'}(g(X', \psi))$, by Lemma 11.15.3, part 2. So $(E, \nu)$ is the rational arc pair with the parameters $x', y$, the values $\gamma'$ and the arc $\psi$. By Proposition 11.14.14 it has the arc chart $k[x', y]_{(x', y)}$.

The lift. The field $E$ contains $k(x)$, which is dense in $M$ by Lemma 11.16.4, part 1. So $E$ is dense in $M$. Theorem 11.16.5 gives an arc chart of $(M, \nu)$.

The last claim. By Lemma 11.16.4, part 2, $M/k(x)$ has a separating transcendence basis $z$, and each $\sigma(z_l)$ is conical. By Lemma 11.16.4, part 1, the $\gamma_i$ are linearly independent and $r = n - s$. So condition 3 holds. Corollary 11.14.11, part 1, gives $\mathrm{MJ}(F, \nu)$ for $M$. $\square$

By Lemma 11.16.4, part 1, the embedding $\sigma$ in condition 3 is determined by $x$. So condition 3 is a property of the elements $x$ and $z$ alone. It does not depend on a model. Condition 2 of Theorem 11.15.2 depends on a model and on its parameters (Example 11.15.13), but condition 3 does not.

### Subfields with the same value group

**Lemma 11.16.7 (twisted substitution).** Let $\varepsilon_1, \dots, \varepsilon_r \in S_\gamma$ and $\delta > 0$ with $\nu_S(\varepsilon_i) \ge \delta$ for each $i$. For $\beta \in \mathbb{Z}^r$ let $(1 + \varepsilon)^\beta = \prod_i(1 + \varepsilon_i)^{\beta_i}$.

1. For each $a = \sum_\beta a_\beta X^\beta \in S_\gamma$ the sum $\tau(a) = \sum_\beta a_\beta X^\beta(1 + \varepsilon)^\beta$ converges in $S_\gamma$. The map $\tau$ is an automorphism of the field $S_\gamma$ over $k$, with $\tau(X_i) = X_i(1 + \varepsilon_i)$ and $\nu_S(\tau(a) - a) \ge \nu_S(a) + \delta$. In particular $\nu_S(\tau(a)) = \nu_S(a)$.
2. If each $\varepsilon_i$ is conical, then $\tau(S^c_\gamma) = S^c_\gamma$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. The factors. We have $\nu_S(1 + \varepsilon_i) = 0$ and $(1 + \varepsilon_i)^{-1} = 1 - \varepsilon_i(1 + \varepsilon_i)^{-1}$. So each $(1 + \varepsilon_i)^{\pm 1}$ is $1$ plus an element of value at least $\delta$, as in the proof of Lemma 11.15.5, and so is each product of such factors. So $(1 + \varepsilon)^\beta = 1 + \eta_\beta$ with $\nu_S(\eta_\beta) \ge \delta$.

The definition. For a Laurent polynomial $P$ the sum $\tau(P)$ is finite, and $\tau(P) - P = \sum_\beta a_\beta X^\beta\eta_\beta$. Each term has a value at least $\beta \cdot \gamma + \delta \ge \nu_S(P) + \delta$, so $\nu_S(\tau(P) - P) \ge \nu_S(P) + \delta$ and $\nu_S(\tau(P)) = \nu_S(P)$. Let $a \in S_\gamma$, and let $\lambda < \lambda'$. Then $\tau(a_{\le\lambda'}) - \tau(a_{\le\lambda}) = \tau(a_{\le\lambda'} - a_{\le\lambda})$ has the value $\nu_S(a_{\le\lambda'} - a_{\le\lambda}) > \lambda$. So $(\tau(a_{\le\lambda}))_\lambda$ is a Cauchy sequence for $\lambda \to \infty$, and we let $\tau(a)$ be its limit. This is the sum of the statement. For $\lambda \ge \nu_S(a)$ we have $\nu_S(a_{\le\lambda}) = \nu_S(a)$, so $\nu_S(\tau(a_{\le\lambda}) - a_{\le\lambda}) \ge \nu_S(a) + \delta$. In the limit, $\nu_S(\tau(a) - a) \ge \nu_S(a) + \delta$, and so $\nu_S(\tau(a)) = \nu_S(a)$.

The homomorphism. The map $\tau$ is $k$-linear, because it is $k$-linear on the truncations. So $\nu_S(\tau(a) - \tau(b)) = \nu_S(a - b)$, and $\tau$ is continuous and injective. On monomials, $\tau(X^\beta X^{\beta'}) = X^{\beta + \beta'}(1 + \varepsilon)^{\beta + \beta'} = \tau(X^\beta)\tau(X^{\beta'})$. So $\tau(PQ) = \tau(P)\tau(Q)$ for Laurent polynomials $P$ and $Q$. Let $a, b \in S_\gamma$. Then $ab - a_{\le\lambda}b_{\le\lambda} = a(b - b_{\le\lambda}) + (a - a_{\le\lambda})b_{\le\lambda}$ tends to $0$. So $\tau(ab) = \lim\tau(a_{\le\lambda})\tau(b_{\le\lambda}) = \tau(a)\tau(b)$.

The surjectivity. Let $b \in S_\gamma$. Let $a_0 = 0$ and $a_{m+1} = a_m + (b - \tau(a_m))$, and let $d_m = b - \tau(a_m)$. Then $d_{m+1} = d_m - \tau(d_m)$, so $\nu_S(d_{m+1}) \ge \nu_S(d_m) + \delta$. So $d_m \to 0$, and $(a_m)$ is a Cauchy sequence, because $a_{m+1} - a_m = d_m$. Its limit $a$ has $\tau(a) = b$, because $\tau$ is continuous. So $\tau$ is an automorphism.

Part 2. By Lemma 11.16.2, part 3, the support of $\varepsilon_i$ lies in a positive cone $\Delta_i$, because its points have positive values. As in the proof of Proposition 11.16.3, $1 + \varepsilon_i$ and $(1 + \varepsilon_i)^{-1}$ have their supports in $\Delta_i$. Let $\Delta_0 = \Delta_1 + \dots + \Delta_r$. By the rule for products and Lemma 11.16.2, part 1, each $(1 + \varepsilon)^\beta$ has its support in $\Delta_0$. Let $a \in S^c_\gamma$ be nonzero, with $\operatorname{supp}a \subseteq \beta_0 + \Delta$. Let $\Delta^+ = \Delta + \Delta_0$. Then each term $a_\beta X^\beta(1 + \varepsilon)^\beta$ has its support in $\beta_0 + \Delta^+$, so each $\tau(a_{\le\lambda})$ does, and so does the limit $\tau(a)$. So $\tau(S^c_\gamma) \subseteq S^c_\gamma$. Conversely, let $b \in S^c_\gamma$ with $\operatorname{supp}b \subseteq \beta_0 + \Delta$, and let $a_m$ be as in the proof of the surjectivity. By induction on $m$, $\operatorname{supp}a_m \subseteq \beta_0 + \Delta^+$: this holds for $a_0 = 0$, and if it holds for $a_m$, then $\operatorname{supp}\tau(a_m) \subseteq \beta_0 + \Delta^+ + \Delta_0 = \beta_0 + \Delta^+$, by the first half and Lemma 11.16.2, part 1, and $\operatorname{supp}b \subseteq \beta_0 + \Delta^+$. So the limit $\tau^{-1}(b)$ has its support in $\beta_0 + \Delta^+$. So $\tau^{-1}(S^c_\gamma) \subseteq S^c_\gamma$. $\square$

**Corollary 11.16.8 (subfields with the same value group).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and let $M$ be a field with $k \subseteq M \subseteq F$, $[F : M] < \infty$ and $\Gamma_M = \Gamma_F$. Give $M$ the restriction of $\nu$.

1. If $(F, \nu)$ is in the complete case, then $(M, \nu)$ is in the complete case.
2. Let $\gamma$ be a basis of $\Gamma_F$ with positive entries, and let $\sigma_F : F \to S_\gamma$ be a valued embedding with $\sigma_F(F) \subseteq S^c_\gamma$. Then $(M, \nu)$ has an arc chart, and $\mathrm{MJ}(F, \nu)$ holds for $M$, each affine model $A$ and each $f$ of Definition 11.6.1.
3. If $(F, \nu)$ has an arc chart, then the hypothesis of part 2 holds. In particular part 2 applies to each rational arc pair $(F, \nu)$ and each such $M$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 1 rests on Proposition 11.15.6, and so on [Kuh10, Theorem 1.1], [Kap42, Theorem 3] and facts of [Kuh-book]. Parts 2 and 3 do not use these inputs.

*Proof.* The construction. Let $\gamma$ be a basis of $\Gamma_F$ with positive entries, and let $\sigma_F : F \to S_\gamma$ be a valued embedding. By Proposition 11.2.5, part 1, $(M, \nu) \in \mathcal{C}(n, k)$ with the same transcendence defect $s$ as $(F, \nu)$. Since $\Gamma_M = \Gamma_F$, there are $x_i \in M$ with $\nu(x_i) = \gamma_i$. Let $d_iX^{\beta_i}$ be the term of least value of $\sigma_F(x_i)$. Then $\beta_i \cdot \gamma = \gamma_i$, so $\beta_i = e_i$, because the $\gamma_i$ are linearly independent. We replace $x_i$ by $x_i/d_i$. Then $\sigma_F(x_i) = X_i(1 + \varepsilon_i)$ with $\nu_S(\varepsilon_i) > 0$. Let $\tau$ be the automorphism of Lemma 11.16.7 for these $\varepsilon_i$, and let $\sigma_M = \tau^{-1} \circ \sigma_F|_M$. It is a valued embedding of $M$ into $S_\gamma$ with $\sigma_M(x_i) = \tau^{-1}(X_i(1 + \varepsilon_i)) = X_i$.

Part 1. By Proposition 11.15.6, $\Gamma_F \cong \mathbb{Z}^r$, and for each basis $\gamma$ of $\Gamma_F$ with positive entries there is a valued embedding $\sigma_F$. The construction gives $\sigma_M$, and Lemma 11.16.4, part 1, shows that $(M, \nu)$ is in the complete case.

Part 2. Each $\sigma_F(x_i)$ is conical, so $\varepsilon_i = \sigma_F(x_i)/X_i - 1$ is conical by Proposition 11.16.3. By Lemma 11.16.7, part 2, $\sigma_M(M) \subseteq \tau^{-1}(S^c_\gamma) = S^c_\gamma$. The last claim of Theorem 11.16.6 gives an arc chart of $(M, \nu)$ and $\mathrm{MJ}(F, \nu)$ for $M$.

Part 3. Let $(R, x, y, \iota)$ be an arc chart of $(F, \nu)$, and let $\gamma_i = \nu(x_i)$. By Lemma 11.14.3, part 2, $\gamma$ is a basis of $\Gamma_F$ with positive entries. By Corollary 11.15.4, part 1, $\iota$ extends to a valued embedding $\sigma_F$, and $\sigma_F(g/h) = \iota(g)/\iota(h)$ lies in the fraction field of $k[[X]]$. This field lies in $S^c_\gamma$ by Proposition 11.16.3. A rational arc pair has an arc chart by Proposition 11.14.14. $\square$

Part 2 does not need the value groups of the other subfields. Proposition 11.15.9 treats the subfields $k(x_1^{q_1}, \dots, x_r^{q_r}, z_1^{q'_1}, \dots, z_s^{q'_s})$ with $q_i \le q'_l$. These have $\Gamma_M \ne \Gamma_F$ in general. Corollary 11.16.8 treats other subfields, for example $k(x_1^p, x_2, z)$ in Example 11.16.14, where $q_1 = p > q'_1 = 1$. The subfields with $\Gamma_M \ne \Gamma_F$ and without the form of Proposition 11.15.9 stay open (Problem 11.16.12).

### An obstruction

**Theorem 11.16.9 (an obstruction to arc charts).** Let $(M, \nu)$, $x_1, \dots, x_r$ and $\sigma$ be as in Lemma 11.16.4. Let $z \in M$ with $\nu(z) \ge 0$, and let $S = \operatorname{supp}\sigma(z)$. Assume the following condition.

(*) For each $c > 0$ there is $\beta_0 \in S$ with $\beta_0 \cdot \gamma < c|\beta_0|$, such that $(\beta_0 - \beta) \cdot \gamma < c|\beta_0 - \beta|$ for each $\beta \in S$ with $\beta \cdot \gamma < \beta_0 \cdot \gamma$.

Then $(M, \nu)$ has no arc chart.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Assume that $(M, \nu)$ has an arc chart. By Lemma 11.16.4, part 1, $r = n - s$.

A chart that contains $x$ and $z$. The elements $x_i$ and $z$ lie in $\mathcal{O}_\nu$. Let $A_0$ be the affine model of an arc chart, and let $A = A_0[x_1, \dots, x_r, z]$. By Proposition 11.14.10 there is an arc chart $(R, \tilde x, \tilde y, \iota)$, the local ring of an affine model that contains $A$. It has $r$ parameters $\tilde x_j$, by Lemma 11.14.3, part 2. The elements $h_i = \iota(x_i)$ are nonzero power series. Apply Lemma 11.14.8 to $h_1, \dots, h_r$ and $\eta = 0$. Then $c = 0$, and each $\Phi_l$ is $0$, because each exponent of $\varphi_l \in (X)$ has a positive value. So we get a standard transformation $(R'', x'', y'', \iota'')$ with the values $\gamma''$, an arc chart by Lemma 11.14.6, part 3. By Lemma 11.14.6, part 1, $R \subseteq R''$, so $x_i, z \in R''$. By Lemma 11.14.6, part 3, and Lemma 11.14.8, part 2, $\iota''(x_i) = X''^{\mu_i}v_i$ with $\mu_i \in \mathbb{Z}^r$ and a unit $v_i$ of $k[[X'']]$. Here $\mu_i \in \mathbb{N}^r$, because $\iota''(x_i)$ is a power series. Let $\sigma''$ be the valued embedding of $M$ into $S_{\gamma''}$ that extends $\iota''$ (Corollary 11.15.4, part 1). Then $\sigma''(z) = \iota''(z) \in k[[X'']]$.

The matrix. Let $U$ be the $r \times r$ matrix with the rows $\mu_i$. Then $\gamma_i = \nu(x_i) = \mu_i \cdot \gamma''$, that is, $U\gamma'' = \gamma$. If $q^{\mathsf{T}}U = 0$ for some $q \in \mathbb{Q}^r$, then $q \cdot \gamma = q^{\mathsf{T}}U\gamma'' = 0$, so $q = 0$. So $U$ is invertible over $\mathbb{Q}$. For a Laurent polynomial $P = \sum_\beta a_\beta X^\beta$ we have
$$\sigma''(P(x)) = \sum_\beta a_\beta X''^{U^{\mathsf{T}}\beta}v^\beta, \qquad v^\beta = \prod_iv_i^{\beta_i},$$
because $\prod_i(X''^{\mu_i})^{\beta_i} = X''^{U^{\mathsf{T}}\beta}$. Each $v^\beta$ is a unit of $k[[X'']]$ with the constant term $v^\beta(0) \ne 0$.

The cone of the chart. Let $D = \{\beta \in \mathbb{R}^r : U^{\mathsf{T}}\beta \in \mathbb{R}_{\ge 0}^r\}$. Then $D = \operatorname{cone}(d_1, \dots, d_r)$ with $d_j = (U^{\mathsf{T}})^{-1}e_j$, and $d_j \cdot \gamma = d_j \cdot U\gamma'' = e_j \cdot \gamma'' = \gamma''_j > 0$. As in the proof of Lemma 11.16.2, part 1, with $c_D = \min_j\gamma''_j/\max_j|d_j| > 0$, we have $\beta \cdot \gamma \ge c_D|\beta|$ for each $\beta \in D$.

The contradiction. Apply (*) with $c = c_D$, and let $\beta_0$ be the point it gives. Then $\beta_0 \notin D$, so $U^{\mathsf{T}}\beta_0 \notin \mathbb{N}^r$. For each $\beta \in S$ with $\beta \cdot \gamma < \beta_0 \cdot \gamma$ we have $\beta_0 - \beta \notin D$, so $U^{\mathsf{T}}\beta_0 \notin U^{\mathsf{T}}\beta + \mathbb{N}^r$. Let $\lambda = \beta_0 \cdot \gamma$ and $P = \sigma(z)_{\le\lambda} = \sum_{\beta \in S, \beta \cdot \gamma \le \lambda}a_\beta X^\beta$. Then $\sigma(P(x)) = P$, so $\nu(z - P(x)) = \nu_S(\sigma(z) - P) > \lambda$, and $\nu_S(\sigma''(z) - \sigma''(P(x))) > \lambda$. In $\sigma''(P(x))$ the term for $\beta_0$ is $a_{\beta_0}X''^{U^{\mathsf{T}}\beta_0}v^{\beta_0}$, and its coefficient at $X''^{U^{\mathsf{T}}\beta_0}$ is $a_{\beta_0}v^{\beta_0}(0) \ne 0$. Each other term has its support in $U^{\mathsf{T}}\beta + \mathbb{N}^r$ for some $\beta \in S$ with $\beta \cdot \gamma < \lambda$, and this set does not contain $U^{\mathsf{T}}\beta_0$. So the coefficient of $X''^{U^{\mathsf{T}}\beta_0}$ in $\sigma''(P(x))$ is not $0$. Its exponent has the value $(U^{\mathsf{T}}\beta_0) \cdot \gamma'' = \beta_0 \cdot U\gamma'' = \lambda$. By Lemma 11.15.3, part 3, in $S_{\gamma''}$, the coefficient of $X''^{U^{\mathsf{T}}\beta_0}$ in $\sigma''(z)$ is not $0$. But $\sigma''(z)$ is a power series, and $U^{\mathsf{T}}\beta_0 \notin \mathbb{N}^r$. This is a contradiction. $\square$

The condition (*) says that the support of $\sigma(z)$ comes close to the hyperplane $\beta \cdot \gamma = 0$ at angles that tend to $0$, also seen from each lower point of the support. A conical series cannot do this: by Lemma 11.16.2, part 1, the points of $\beta_0 + \Delta$ far from $\beta_0$ keep an angle at least $c_\Delta$ with the hyperplane.

### A pair in the complete case without an arc chart

**Theorem 11.16.10 (the answer to Problem 11.15.10).** Let $r \ge 2$, and let $\gamma \in \mathbb{R}^r$ have positive entries that are linearly independent over $\mathbb{Q}$.

1. There are vectors $\beta_1, \beta_2, \dots \in \mathbb{Z}^r \setminus \mathbb{N}^r$ with $j < \beta_j \cdot \gamma < j + 1$ and $|\beta_j| \ge N_j$ for each $j$, where $N_j = m_j + j(j + 1)$ and $m_j$ is the largest of the numbers $|\beta_i|$ for $i < j$ and $|\beta|$ for $\beta \in \mathbb{N}^r$ with $\beta \cdot \gamma \le j + 1$.
2. Let $h = \sum_{j \ge 1}X^{\beta_j}$, and let $\phi \in X_1k[[X_1]]$ be transcendental over $k(X_1)$. Then $h \in S_\gamma$, and one of $h$ and $h + \phi$ is transcendental over $k(X_1, \dots, X_r)$. Call it $\vartheta$.
3. Let $M = k(x_1, \dots, x_r, z)$ be a rational function field, and let $\nu(g) = \nu_S(g(X, \vartheta))$ for $g \in M$. Then $(M, \nu) \in \mathcal{C}(r + 1, k)$ with $s = 1$ and $\Gamma_M = \bigoplus_i\mathbb{Z}\gamma_i$. The field $k(x_1, \dots, x_r)$ is dense in $M$, and $(M, \nu)$ is in the complete case.
4. $(M, \nu)$ has no arc chart. So the answer to Problem 11.15.10 is negative, and Corollary 11.14.11 does not give $\mathrm{MJ}(M, \nu)$: its part 2 does not apply, and its part 1 does not apply to the subfield $M$ itself.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It does not use Proposition 11.15.6, so it does not rest on [Kuh10] or [Kap42]. It uses Volume 5, Lemma 4.5.1, through Lemma 11.15.3, the density of $\mathbb{Z}\gamma_1 + \mathbb{Z}\gamma_2$ from the proof of Theorem 11.15.7, the fact quoted in Example 11.2.11 that $k((t))$ has infinite transcendence degree over $k(t)$, and, through Theorem 11.16.9, the facts of [Mat] that Lemma 11.14.3, Lemma 11.14.6 and Proposition 11.14.10 use.

*Proof.* Part 1. The numbers $m_j$ exist, because only finitely many $\beta \in \mathbb{N}^r$ have $\beta \cdot \gamma \le j + 1$. The group $\mathbb{Z}\gamma_1 + \mathbb{Z}\gamma_2$ is dense in $\mathbb{R}$, by the proof of Theorem 11.15.7. So the interval $(j, j + 1)$ contains infinitely many values $\beta \cdot \gamma$ with $\beta \in \mathbb{Z}^r$, and each value comes from one $\beta$, because the $\gamma_i$ are linearly independent. Only finitely many $\beta \in \mathbb{Z}^r$ have $|\beta| < N_j$. So we can choose $\beta_j$ by induction on $j$. Each $\beta \in \mathbb{N}^r$ with $\beta \cdot \gamma \le j + 1$ has $|\beta| \le m_j < N_j$, so $\beta_j \notin \mathbb{N}^r$.

Part 2. For each $\lambda$, only the $j < \lambda$ can have $\beta_j \cdot \gamma \le \lambda$. So $h$ is admissible. The field $k((X_1))$ lies in $S_\gamma$, because each Laurent series in $X_1$ is admissible and the products agree. The elements $X_2, \dots, X_r$ are algebraically independent over $k((X_1))$: in a relation $\sum_\alpha c_\alpha X_2^{\alpha_2} \cdots X_r^{\alpha_r} = 0$ with $c_\alpha \in k((X_1))$, the terms have disjoint supports, so each $c_\alpha$ is $0$. Assume that $\phi$ is algebraic over $K = k(X_1)(X_2, \dots, X_r)$. Then $\operatorname{trdeg}_{k(X_1)}K(\phi) = r - 1$. But $\phi$ is transcendental over $k(X_1)$, and $X_2, \dots, X_r$ are algebraically independent over $k((X_1)) \supseteq k(X_1, \phi)$, so $\operatorname{trdeg}_{k(X_1)}K(\phi) = r$. This is a contradiction. So $\phi$ is transcendental over $k(X)$. If $h$ and $h + \phi$ were both algebraic over $k(X)$, then their difference $\phi$ would be algebraic.

Part 3. The map $x_i \mapsto X_i$, $z \mapsto \vartheta$ is an injective homomorphism of $M$ into $S_\gamma$, because $\vartheta$ is transcendental over $k(X)$. So $\nu$ is the restriction of $\nu_S$ to a subfield, and it is a valuation of $M/k$ with values in $\bigoplus_i\mathbb{Z}\gamma_i$. It has rank one, and its residue field lies between $k$ and the residue field $k$ of $S_\gamma$ (Lemma 11.15.3, part 1). The field $M$ is finitely generated over $k$ of transcendence degree $r + 1$. The map $\sigma(g) = g(X, \vartheta)$ is a valued embedding with $\sigma(x_i) = X_i$. Lemma 11.16.4, part 1, gives $\Gamma_M = \bigoplus_i\mathbb{Z}\gamma_i$, the density of $k(x)$ and the complete case. So $(M, \nu) \in \mathcal{C}(r + 1, k)$ with $s = r + 1 - r = 1$.

Part 4. We check the hypotheses of Theorem 11.16.9 for $z$. The support of $h$ is $\{\beta_j : j \ge 1\}$, and the support of $\phi$ lies in $\{me_1 : m \ge 1\} \subseteq \mathbb{N}^r$. These sets are disjoint. So $S = \operatorname{supp}\sigma(z)$ is $\{\beta_j\}$ or $\{\beta_j\} \cup \operatorname{supp}\phi$. Each point of $S$ has a positive value, so $\nu(z) > 0$. Let $c > 0$, choose an integer $j \ge 1/c$, and let $\beta_0 = \beta_j$. Then $\beta_0 \cdot \gamma < j + 1 \le |\beta_j|/j \le c|\beta_0|$, because $|\beta_j| \ge N_j \ge j(j + 1)$. Let $\beta \in S$ with $\beta \cdot \gamma < \beta_j \cdot \gamma$. Then either $\beta = \beta_i$ with $i < j$, because $\beta_i \cdot \gamma > i$, or $\beta \in \mathbb{N}^r$ with $\beta \cdot \gamma < j + 1$. In both cases $|\beta| \le m_j$. So $|\beta_j - \beta| \ge |\beta_j| - |\beta| \ge N_j - m_j = j(j + 1)$. Since $\beta \cdot \gamma > 0$, we get $(\beta_j - \beta) \cdot \gamma < \beta_j \cdot \gamma < j + 1 \le |\beta_j - \beta|/j \le c|\beta_j - \beta|$. So (*) holds, and Theorem 11.16.9 shows that $(M, \nu)$ has no arc chart. The field $M$ is a subfield of finite index of itself without an arc chart. So part 2 of Corollary 11.14.11 does not apply, and part 1 does not apply to $M$. $\square$

For $r = 2$ the pair lies in $\mathcal{C}(3, k)$ with $s = 1$ and $\Gamma_M \cong \mathbb{Z}^2$, and it is in the complete case. So local uniformization holds for it by Theorem 2.7.7, and also by [CP08], [CP09]. But $\mathrm{MJ}(M, \nu)$ is open (Problem 11.16.11). The pairs of Theorem 11.15.7 are not in the complete case. The pairs of Theorem 11.16.10 are in the complete case, so the complete case does not explain the failure of the method of Section 11.14. By Theorem 11.16.6, $\sigma(z)$ is not conical, and no separating transcendence basis of $M/k(x)$ has conical images.

### The open questions

**Problem 11.16.11 (MJ for the pairs of Theorem 11.16.10).** Let $(M, \nu)$ be a pair of Theorem 11.16.10. Prove $\mathrm{MJ}(M, \nu)$, or show that it fails.

Status: open in this handbook. We do not know a proof. This statement is not in Lean.

The method of Section 11.14 does not apply, by Theorem 11.16.10, part 4. For $r = 2$ the pair lies in $\mathcal{C}(3, k)$ with $s = 1$, so a solution decides $\mathrm{MJ}$ for a part of the pairs of $\mathcal{C}(3, k)$ with $s = 1$ (Problem 11.13.13). A proof would need a new kind of model: one whose parameters do not send the element $z$ to a power series in the parameters of value group rank $r$.

**Problem 11.16.12 (subfields with a smaller value group).** Let $(F, \nu)$ be a rational arc pair with $r \ge 2$ and $s \ge 1$, and let $M$ be a subfield of finite index with $\Gamma_M \ne \Gamma_F$. Decide whether $(M, \nu)$ is in the complete case, and whether it has an arc chart.

Status: open in this handbook. Corollary 11.16.8 proves both when $\Gamma_M = \Gamma_F$, and Proposition 11.15.9 proves both for the subfields of its form. This statement is not in Lean.

The method of Corollary 11.16.8 needs elements of $M$ whose images are $X_i$ times a unit. If $\Gamma_M \ne \Gamma_F$, the elements of $M$ with the values of a basis of $\Gamma_M$ go to series $d X^{\beta}(1 + \varepsilon)$ with $\beta$ in a proper sublattice of $\mathbb{Z}^r$, and the series $\varepsilon$ need not have its support in that sublattice. A positive answer to the question on arc charts for each such $M$ gives $\mathrm{MJ}(F, \nu)$ for each rational arc pair, by Corollary 11.14.11, part 2, and so solves Problem 11.14.16.

### Worked examples

**Example 11.16.13 (the pair for $\gamma = (1, \sqrt{2})$).** Let $r = 2$ and $\gamma = (1, \sqrt{2})$. Write $(1 + \sqrt{2})^m = P_m + Q_m\sqrt{2}$ with $P_m, Q_m \in \mathbb{N}$, as in Example 11.15.12. Then $(\sqrt{2} - 1)^m = (-1)^m(P_m - Q_m\sqrt{2})$. For $j \ge 1$ and $m \ge 1$ let
$$\beta_{j,m} = \big(j + (-1)^mP_m,\ (-1)^{m+1}Q_m\big), \qquad \beta_{j,m} \cdot \gamma = j + (\sqrt{2} - 1)^m \in (j, j + 1).$$
We choose $\beta_j = \beta_{j,m}$ for the least $m$ with $|\beta_{j,m}| \ge N_j$. The first steps are as follows.

| $j$ | $m_j$ | $N_j$ | $m$ | $\beta_j$ | $\beta_j \cdot \gamma$ | $\lvert\beta_j\rvert$ |
|---|---|---|---|---|---|---|
| 1 | 2 | 4 | 2 | $(4, -2)$ | $4 - 2\sqrt{2} \approx 1.17157$ | 6 |
| 2 | 6 | 12 | 4 | $(19, -12)$ | $19 - 12\sqrt{2} \approx 2.02944$ | 31 |

For $j = 1$, the points $\beta \in \mathbb{N}^2$ with $\beta_1 + \beta_2\sqrt{2} \le 2$ are $(0, 0)$, $(1, 0)$, $(2, 0)$ and $(0, 1)$, so $m_1 = 2$ and $N_1 = 4$. The vector $\beta_{1,1} = (0, 1)$ has $|\beta_{1,1}| = 1 < 4$, and $\beta_{1,2} = (4, -2)$ has $|\beta_{1,2}| = 6$. Exercise 1 checks the row $j = 2$. In this example we assume that $h$ is transcendental over $k(X_1, X_2)$, and we take $\vartheta = h$. Then
$$\vartheta = X_1^4X_2^{-2} + X_1^{19}X_2^{-12} + \dots, \qquad \nu(z) = 4 - 2\sqrt{2}, \qquad \nu(z - x_1^4/x_2^2) = 19 - 12\sqrt{2}.$$
If instead $\vartheta = h + \phi$, the support of $\vartheta$ also contains the points $(m, 0)$ of the support of $\phi$, and the values above change. The ratios $\beta_j \cdot \gamma/|\beta_j|$ are about $0.195$ and $0.065$, and they tend to $0$, because $\beta_j \cdot \gamma < j + 1$ and $|\beta_j| \ge j(j + 1)$.

The obstruction at work. Let $(R'', x'', y'', \iota'')$ be an arc chart with $x_1, x_2, z \in R''$ and $\iota''(x_i) = X''^{\mu_i}v_i$, as in the proof of Theorem 11.16.9, and let $U$ be the matrix with the rows $\mu_1, \mu_2 \in \mathbb{N}^2$. Then $U^{\mathsf{T}}$ maps $\mathbb{N}^2$ into $\mathbb{N}^2$. We show by induction on $j$ that $U^{\mathsf{T}}\beta_j \in \mathbb{N}^2$. Let $P = \sigma(z)_{\le\beta_j \cdot \gamma} = X^{\beta_1} + \dots + X^{\beta_j}$. In $\sigma''(P(x))$, the term for $\beta_i$ with $i < j$ has its support in $U^{\mathsf{T}}\beta_i + \mathbb{N}^2 \subseteq \mathbb{N}^2$, by the induction hypothesis. If $U^{\mathsf{T}}\beta_j \notin \mathbb{N}^2$, then these terms do not contribute to the coefficient of $X''^{U^{\mathsf{T}}\beta_j}$, and this coefficient is $v^{\beta_j}(0) \ne 0$. As in the proof, the same coefficient appears in the power series $\sigma''(z)$, which is impossible. So $U^{\mathsf{T}}\beta_j \in \mathbb{N}^2$, that is, $\beta_j \in D$, and $\beta_j \cdot \gamma \ge c_D|\beta_j|$ for each $j$. This contradicts $\beta_j \cdot \gamma/|\beta_j| \to 0$. For $j = 1$ the condition reads $4\mu_1 - 2\mu_2 \in \mathbb{N}^2$, and for $j = 2$ it reads $19\mu_1 - 12\mu_2 \in \mathbb{N}^2$. Each condition can hold alone, but not all of them together.

This statement is not in Lean.

**Example 11.16.14 (a subfield of a rational arc pair).** Let $\gamma = (1, \sqrt{2})$. Choose $e \in 1 + X_2k[[X_2]]$ that is transcendental over $k(X_2)$. It exists, because $k((X_2))$ has an infinite transcendence degree over $k(X_2)$ (Example 11.2.11). Let $\varphi = X_1e(X_2)$. Then $\varphi$ is transcendental over $k(X_1, X_2)$, by the argument of the proof of Theorem 11.16.10, part 2, with the roles of $X_1$ and $X_2$ exchanged. Let $(F, \nu)$ be the rational arc pair $F = k(x_1, x_2, z)$ with the values $\gamma$ and the arc $\varphi$, and let $M = k(x_1^p, x_2, z)$. Then $[F : M] = p$, and $\nu(z) = \nu_\gamma(X_1e) = 1$, $\nu(x_2) = \sqrt{2}$. So $\Gamma_M = \mathbb{Z} + \mathbb{Z}\sqrt{2} = \Gamma_F$, and Corollary 11.16.8 applies.

We follow the proof. The elements $z$ and $x_2$ of $M$ have the values $1$ and $\sqrt{2}$, and $\sigma_F(z) = X_1(1 + \varepsilon_1)$ with $\varepsilon_1 = e - 1$, and $\sigma_F(x_2) = X_2$ with $\varepsilon_2 = 0$. On power series, $\tau$ is the substitution $X_1 \mapsto X_1e(X_2)$, $X_2 \mapsto X_2$, and $\tau^{-1}$ is the substitution $X_1 \mapsto X_1e(X_2)^{-1}$, $X_2 \mapsto X_2$. So
$$\sigma_M(z) = X_1, \qquad \sigma_M(x_2) = X_2, \qquad \sigma_M(x_1^p) = X_1^pe(X_2)^{-p}.$$
So $(M, \nu)$ is the rational arc pair with the parameters $z, x_2$, the values $(1, \sqrt{2})$ and the arc $\psi = X_1^pe(X_2)^{-p}$. By Proposition 11.14.14 it has the arc chart $k[z, x_2, x_1^p]_{(z, x_2, x_1^p)}$, and $\mathrm{MJ}(F, \nu)$ holds for $M$. In $F$ this reflects the formal identity $x_1 = z/e(x_2)$.

Proposition 11.15.9 does not give this. Its subfields have the parameters $x_1^{q_1}, x_2^{q_2}$ and $z^{q'_1}$ with $q_i \le q'_1$. Here $M$ needs $q_1 = p$ and $q'_1 = 1$. In the arc chart of $F$, the element $x_1^p$ is a parameter, and $z$ goes to $X_1e(X_2)$, which is not a power series in $X_1^p$ and $X_2$.

This statement is not in Lean.

### Exercises

1. In Example 11.16.13, check the row $j = 2$ of the table: compute $m_2$ and $N_2$, check that $\beta_{2,1}$, $\beta_{2,2}$ and $\beta_{2,3}$ are too short, and compute $\beta_{2,4}$ and its value. Hint: $(P_3, Q_3) = (7, 5)$ and $(P_4, Q_4) = (17, 12)$.
2. Let $\gamma = (1, \sqrt{2})$ and $\Delta = \operatorname{cone}(e_1, e_2)$. Find a positive cone that contains each $\beta \in ((0, -1) + \Delta) \cap \mathbb{Z}^2$ with $\beta \cdot \gamma \ge 0$, as in Lemma 11.16.2, part 3. Then find a chart datum $b_1, b_2$ for this cone, as in Lemma 11.16.2, part 4.
3. Let $(F, \nu)$ be the rational arc pair $k(x_1, x_2, z)$ with the values $\gamma$ and the arc $\varphi = X_1u(X_1, X_2)$, where $u \in k[[X_1, X_2]]$ has $u(0) = 1$ and $\varphi$ is transcendental over $k(X_1, X_2)$. Let $M = k(x_1^p, x_2, z)$. Show that $(M, \nu)$ is the rational arc pair with the parameters $z, x_2$, the values $\gamma$ and the arc $w^p$, where $w \in (X)k[[X]]$ satisfies $w\,u(w, X_2) = X_1$. Hint: find $w$ as a fixed point of $t \mapsto X_1u(t, X_2)^{-1}$.
4. Let $r = 1$. Show that each $a \in S_\gamma$ is conical. Deduce from Theorem 11.16.6 and Proposition 11.15.6 that each pair $(M, \nu) \in \mathcal{C}(n, k)$ in the complete case with $\Gamma_M \cong \mathbb{Z}$ has an arc chart. Compare with Theorem 11.14.12.

### What this section does not prove

- It does not prove $\mathrm{MJ}(M, \nu)$ for the pairs of Theorem 11.16.10 (Problem 11.16.11). It does not show that $\mathrm{MJ}$ fails for any pair. It shows only that the method of Section 11.14 does not reach these pairs, although they are in the complete case.
- It does not give a test that decides condition 3 of Theorem 11.16.6 from one element. Theorem 11.16.9 gives a sufficient condition for the failure of condition 3. We do not know if a pair in the complete case without an arc chart always has an element that satisfies (*).
- It does not decide the subfields $M$ of finite index of a rational arc pair with $\Gamma_M \ne \Gamma_F$ that are not of the form of Proposition 11.15.9 (Problem 11.16.12). So Problem 11.14.16 stays open.
- It does not prove $\mathrm{MJ}(3, k)$. The pairs of $\mathcal{C}(3, k)$ with $s = 1$ stay open (Problem 11.13.13). Theorem 11.16.10 shows that arc charts do not cover all of them, also in the complete case.
- It does not touch Problem 11.15.11.
- It builds pairs in the complete case without an arc chart only with $s = 1$.
- It gives no new case of local uniformization or of Target T7. The pairs of Theorem 11.16.10 are in the complete case, where local uniformization is known (Theorem 2.7.7).
- It does not prove the theorem of Kaplansky [Kap42], the generalized stability theorem [Kuh10], the facts of [Kuh-book], or the facts on differentials and $p$-bases of [Mat]. It uses them.

### Status

- Lemma 11.16.2, Proposition 11.16.3 and Lemma 11.16.7 are proved here in full. They are elementary, and we do not claim that they are new.
- Lemma 11.16.4, Theorem 11.16.5, Theorem 11.16.6, Corollary 11.16.8, Theorem 11.16.9 and Theorem 11.16.10 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof.
- Corollary 11.16.8, part 1, rests on Proposition 11.15.6, and so on [Kuh10, Theorem 1.1], [Kap42, Theorem 3] and [Kuh-book]. The other statements do not use these inputs. Theorem 11.16.9 and Theorem 11.16.10 use [Mat] through Lemma 11.14.3, Lemma 11.14.6 and Proposition 11.14.10, and Theorem 11.16.10 uses the fact quoted in Example 11.2.11 for the existence of $\phi$.
- Theorem 11.16.10 answers Problem 11.15.10 in the negative. Theorem 11.16.6 replaces it by an exact criterion.
- Problems 11.16.11 and 11.16.12 are open in this handbook.
- A referee check of this section read each proof, both examples and the solutions of the exercises again. It checked that the pair of Theorem 11.16.10 is in $\mathcal{C}(r + 1, k)$ with $s = 1$, that its value group is $\bigoplus_i\mathbb{Z}\gamma_i$ and no larger group, that it is in the complete case, and that "no arc chart" holds for each model and each choice of parameters, because Theorem 11.16.9 starts from an arbitrary arc chart. It checked that Theorem 11.16.10 agrees with Corollary 11.15.4, which gives only the converse direction, and with Proposition 11.15.6. It found no error in the numbered statements. It corrected the list of minimal elements in the solution to Exercise 11.16.2, and it made the standing of Theorem 11.16.10 precise: it rests on [Mat] and on the fact of Example 11.2.11. This check is part of this project. It is not an outside referee.
- Examples 11.16.13 and 11.16.14 are elementary computations, checked by hand.
- Nothing in this section is in Lean. Definition 3.45.4 of a dense subfield, which Lemma 11.16.4 and Theorem 11.16.5 use, is in Lean as `Singularity.DenseSubfield`. The lattice lemma, which Lemma 11.16.2, part 4, uses, is in Lean as `Singularity.latticeLemma`.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Proposition 11.15.6, in Corollary 11.16.8, part 1.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Proposition 11.15.6, in Corollary 11.16.8, part 1.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through Proposition 11.15.6, in Corollary 11.16.8, part 1. Used: the transcendence degree of $k((t))$ over $k(t)$, through Example 11.2.11, in Theorem 11.16.10, part 2.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Mentioned: Theorem 1.5, the complete case, through Theorem 2.7.7. The pairs of Theorem 11.16.10 are in the complete case.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, in Theorem 11.16.5. Sections 25 and 26, the exact sequence of differentials, $p$-bases and the criterion of separability by differentials, in Lemma 11.16.4 and Theorem 11.16.6. Sections 7, 8, 14 and 29, through Lemma 11.14.3, Lemma 11.14.6 and Proposition 11.14.10, in Theorem 11.16.9 and Theorem 11.16.10.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization holds for the pairs of Theorem 11.16.10 with $r = 2$.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned with [CP08].
- Series with support in a translate of a rational cone of positive values are a standard tool for power series in several variables. We do not cite a source for Proposition 11.16.3, and we do not claim that it is new.
- The obstruction of Theorem 11.16.9 is an angle condition. The obstruction of Lemma 11.15.5 is a finite limit of values. The first works in the complete case, and the second only outside it.
