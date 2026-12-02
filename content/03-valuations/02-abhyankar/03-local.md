---
title: The local form
nodes: []
sources: [Abh56, Har, AM69, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The local form

Abhyankar stated his inequality for a valuation that dominates a Noetherian local domain [Abh56]. The dimension of the ring replaces the transcendence degree. In this section we prove this local form with the Hilbert-Samuel function of Volume 1, Chapter 3, and an induction on the dimension. Then we compare it with the field form of Section 2.1.

*Why a local form.* The field form of Section 2.1 needs a field $k$ on which the valuation is trivial, and it compares $v$ with $\operatorname{trdeg}(K/k)$. Many valuations have no such field. The $p$-adic valuation is not trivial on $\mathbb{Q}$, and a valuation that dominates a local ring of mixed characteristic, such as $\mathbb{Z}[x]_{(p, x)}$, is not trivial on any subfield (Example 2.3.7). The local form replaces the field $k$ by a Noetherian local domain $R$ that $v$ dominates. The residue field $\kappa$ of $R$ replaces $k$, and $\dim R$ replaces the transcendence degree. In geometry, $R$ is the local ring of the center of $v$ on a model, so the local form measures $v$ at its center. Corollary 2.3.4 shows that for varieties the two forms give the same number $\operatorname{trdeg}(K/k) - \operatorname{rr} \Gamma_v - \operatorname{trdeg}(Kv/k)$ at each center. Abhyankar used this form in his work on surfaces [Abh56], and it is the form that applies to arithmetic surfaces and to the local rings of excellent schemes. It has the same shape as the dimension inequality for an extension of Noetherian domains [Mat, Theorem 15.5], and the proof uses the lengths $\ell(R/\mathfrak{m}^N)$ of Volume 1.

*Why composite valuations.* A valuation of rank 2 measures a function first by its order along a subvariety and then by a finer order on it (Example 1.1.11). Lemma 2.3.2 makes this precise. A convex subgroup $\Delta$ splits $v$ into a coarser valuation $v_W$ with value group $\Gamma_v/\Delta$, and a valuation $\bar{v}$ of the residue field of $W$ with value group $\Delta$ and residue field $Kv$. The rational rank is additive, and the residue field of $v$ is the residue field of $\bar{v}$. So an inequality for each of the two pieces gives the inequality for $v$. This is the induction step of the proof of Theorem 2.3.3, and Example 2.3.6 computes a composite in full.

In this section $(R, \mathfrak{m}, \kappa)$ is a Noetherian local domain with field of fractions $K$, and $v$ is a valuation of $K$ that dominates $R$. So $R \subseteq \mathcal{O}_v$ and $\mathfrak{m}_v \cap R = \mathfrak{m}$, and $\kappa$ is a subfield of $Kv$. For $\gamma \in \Gamma_v$ we put
$$P_\gamma = \{x \in R : v(x) \ge \gamma\}, \qquad P_\gamma^+ = \{x \in R : v(x) > \gamma\}.$$
These are ideals of $R$, and $P_\gamma^+ \subseteq P_\gamma$.

**Lemma 2.3.1.** Let $\gamma \in \Gamma_v$ and let $z_1, \dots, z_n \in R$ with $v(z_k) = \gamma$ for each $k$. Assume that the residues of $z_1/z_1, z_2/z_1, \dots, z_n/z_1$ in $Kv$ are linearly independent over $\kappa$. Then the classes of $z_1, \dots, z_n$ in $P_\gamma/P_\gamma^+$ are linearly independent over $\kappa$. Here $P_\gamma/P_\gamma^+$ is a $\kappa$-vector space, because $\mathfrak{m}P_\gamma \subseteq P_\gamma^+$.

Lean: `Singularity.mem_maximalIdeal_of_valuation_sum_lt`

*Proof.* Each element of $\mathfrak{m}$ has positive value, so $\mathfrak{m}P_\gamma \subseteq P_\gamma^+$. Let $c_1, \dots, c_n \in R$, not all in $\mathfrak{m}$, and assume that $\sum c_kz_k \in P_\gamma^+$. We divide by $z_1$. Then $\sum c_k(z_k/z_1)$ has positive value, so $\sum \bar{c}_k\overline{z_k/z_1} = 0$ in $Kv$, with $\bar{c}_k \in \kappa$ not all 0. This contradicts the assumption. $\square$

The Lean statement is the elementary form of the lemma. It does not construct the $\kappa$-vector space $P_\gamma/P_\gamma^+$. It states that if $v(\sum c_kz_k) > v(z_j)$, then each $c_k$ is in $\mathfrak{m}$. This is the linear independence of the classes. The hypotheses are weaker than above. The ring $R$ is a local ring that need not be Noetherian, the map $R \to K$ need not be injective, any index $j$ can replace $1$, and the condition $v(z_k) = \gamma$ is replaced by $z_k/z_j \in \mathcal{O}_v$.

### Composite valuations

The proof of the local form uses an induction that splits a valuation into two. Let $v$ be a valuation of $K$, let $\Delta \subseteq \Gamma_v$ be a convex subgroup, and let $\mathfrak{p} = \mathfrak{p}_\Delta$ be the prime ideal of $\mathcal{O}_v$ of Proposition 1.2.3.

**Lemma 2.3.2.** Let $W = \{x \in K : v(x) \ge \delta \text{ for some } \delta \in \Delta\}$.

1. $W$ is a valuation ring of $K$ with $\mathcal{O}_v \subseteq W$ and maximal ideal $\mathfrak{p}$. Its group of units is $\{x : v(x) \in \Delta\}$, so $\Gamma_{v_W} \cong \Gamma_v/\Delta$ as groups.
2. The ring $\mathcal{O}_v/\mathfrak{p}$ is a valuation ring of the field $W/\mathfrak{p}$. Its valuation $\bar{v}$ has value group $\Delta$ and residue field $Kv$.

Lean: `Singularity.le_coarsening`, `Singularity.mem_coarsening_and_inv_mem_iff`, `Singularity.mem_nonunits_coarsening_iff` (part 1, the ring $W$, its units and its maximal ideal), `Singularity.ker_unitsMap_mapOfLE_coarsening`, `Singularity.nonempty_mulEquiv_valueGroup_coarsening` (part 1, $\Gamma_W \cong \Gamma_v/\Delta$), `Singularity.ValuationSubring.reductionOfLE` and `Singularity.ValuationSubring.residue_mem_reductionOfLE_iff` (part 2, the image of $\mathcal{O}_v$ in the residue field $W/\mathfrak{p}$ of $W$ is a valuation ring), `Singularity.ValuationSubring.residueFieldEquivReductionOfLE` (part 2, its residue field is $Kv$), `Singularity.nonempty_mulEquiv_valueGroup_reductionOfLE_coarsening` (part 2, its value group is $\Delta$). Part 2 is in Lean for each pair of valuation rings $\mathcal{O} \subseteq W$: `Singularity.ValuationSubring.valueGroupReductionOfLEEquiv` gives the value group as the kernel of $\Gamma_{\mathcal{O}} \to \Gamma_W$, and `Singularity.ValuationSubring.orderIsoReductionOfLE` gives the bijection between the valuation rings of $K$ inside $W$ and the valuation rings of the residue field of $W$.

*Proof.* Since $\Delta$ is convex, an element $x$ is in $W$ if and only if $v(x) \in \Delta$ or $v(x) > \Delta$. This set is closed under sums and products, it contains $\mathcal{O}_v$, and for $x \ne 0$ it contains $x$ or $x^{-1}$. So $W$ is a valuation ring. The element $x \in W$ is a unit of $W$ if and only if $x^{-1} \in W$, that is, if and only if $v(x) \in \Delta$. So the maximal ideal of $W$ is $\{x : v(x) > \Delta\} = \mathfrak{p}$, and $v$ induces an isomorphism $K^\times/W^\times \cong \Gamma_v/\Delta$.

For part 2, note that $\mathfrak{p} \subseteq \mathcal{O}_v \subseteq W$. Let $z \in W/\mathfrak{p}$ be nonzero, with a lift $\hat{z} \in W \setminus \mathfrak{p}$. Then $\hat{z}$ is a unit of $W$, and $\hat{z} \in \mathcal{O}_v$ or $\hat{z}^{-1} \in \mathcal{O}_v$. So $z$ or $z^{-1}$ is in $\mathcal{O}_v/\mathfrak{p}$. The units of $W/\mathfrak{p}$ are the classes of the units of $W$. Put $\bar{v}(z) = v(\hat{z})$ for $z \ne 0$. This is well defined: two lifts of $z$ differ by an element $q \in \mathfrak{p}$, and $v(q) > \Delta$ while $v(\hat{z}) \in \Delta$, so $v(\hat{z} + q) = v(\hat{z})$ by Lemma 1.1.3. The product $\hat{z}\hat{z}'$ is a lift of $zz'$, so $\bar{v}(zz') = \bar{v}(z) + \bar{v}(z')$. If $z + z' \ne 0$, then $\hat{z} + \hat{z}'$ is a lift of $z + z'$, so $\bar{v}(z + z') \ge \min(\bar{v}(z), \bar{v}(z'))$. So $\bar{v}$ is a valuation of $W/\mathfrak{p}$ with values in $\Delta$. Each $\delta \in \Delta$ is the value of a unit of $W$, so its value group is $\Delta$. Since $\mathfrak{p} \subseteq \mathcal{O}_v$, a class $z$ lies in $\mathcal{O}_v/\mathfrak{p}$ if and only if each lift lies in $\mathcal{O}_v$, that is, if and only if $\bar{v}(z) \ge 0$. So the ring of $\bar{v}$ is $\mathcal{O}_v/\mathfrak{p}$. In the same way its maximal ideal is $\mathfrak{m}_v/\mathfrak{p}$, so its residue field is $(\mathcal{O}_v/\mathfrak{p})/(\mathfrak{m}_v/\mathfrak{p}) = \mathcal{O}_v/\mathfrak{m}_v = Kv$. $\square$

### The theorem

**Theorem 2.3.3 (Abhyankar).** Let $(R, \mathfrak{m}, \kappa)$ be a Noetherian local domain with field of fractions $K$, and let $v$ be a valuation of $K$ that dominates $R$. Then
$$\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/\kappa) \le \dim R.$$

Lean: `Singularity.abhyankar_local_of_isDiscreteValuationRing` (the case of a discrete valuation ring), `Singularity.add_le_of_choose_mul_choose_le` (the numerical step of the proof). The length bounds for a general ring are not in Lean yet.

*Proof.* We use induction on $d = \dim R$. If $d = 0$, then $R = K$ is a field. Then $\mathfrak{m}_v \cap K = 0$, so $v$ is trivial and $Kv = K = \kappa$. Let $d \ge 1$. Choose generators of $\mathfrak{m}$, and let $\mu > 0$ be the least value of one of them. Then $v(x) \ge \mu$ for each $x \in \mathfrak{m}$. Let $\Delta$ be the set of $\gamma \in \Gamma_v$ with $|\gamma| \le k\mu$ for some integer $k$. It is the smallest convex subgroup that contains $\mu$. Let $\mathfrak{q} = \{x \in R : v(x) > \Delta\}$. This is $\mathfrak{p}_\Delta \cap R$, a prime ideal of $R$. It is not $\mathfrak{m}$, since $\mathfrak{m}$ has an element of value $\mu \in \Delta$.

Case A: $\mathfrak{q} = 0$. Then each nonzero element of $R$ has its value in $\Delta$. Let $r, s \ge 0$ be integers such that $\Gamma_v$ has $r$ elements that are linearly independent over $\mathbb{Z}$, and $Kv$ has $s$ elements that are algebraically independent over $\kappa$. We show that $r + s \le d$.

Step 1: the choice of elements. Each element of $K^\times$ is a quotient of elements of $R$, so $v(R \setminus 0)$ generates $\Gamma_v$. Thus we can choose $x_1, \dots, x_r \in R$ whose values $\gamma_1, \dots, \gamma_r$ are linearly independent. Next, each element of $\mathcal{O}_v$ is a quotient of two elements of $R$. We choose algebraically independent residues $\bar{u}_1, \dots, \bar{u}_s$ with $u_i = f'_i/g'_i$ and $f'_i, g'_i \in R$. Put $g = g'_1 \cdots g'_s$ and $f_i = f'_i\prod_{j \ne i} g'_j$. Then $u_i = f_i/g$, and $f_1, \dots, f_s, g$ all have the same value $\beta = v(g)$, since $v(u_i) = 0$. All these values are in $\Delta$, so there is an integer $k_0 \ge 1$ with $\gamma_i \le k_0\mu$ for each $i$ and $\beta \le k_0\mu$.

Step 2: many independent classes. Let $D \ge 0$ be an integer. For $b \in \mathbb{N}^s$ with $|b| = b_1 + \dots + b_s \le D$ put $h_b = f_1^{b_1} \cdots f_s^{b_s}g^{D - |b|} \in R$. Then $v(h_b) = D\beta$, and $h_b/g^D = u^b$. For $a \in \mathbb{N}^r$ the elements $x^ah_b$ with $|b| \le D$ all have the value $\delta_a = a \cdot \gamma + D\beta$. The quotient of $x^ah_b$ by $x^ag^D$ is $u^b$, and the residues $\bar{u}^b$ are distinct monomials in algebraically independent elements. So they are linearly independent over $\kappa$. By Lemma 2.3.1,
$$\dim_\kappa P_{\delta_a}/P_{\delta_a}^+ \ge \#\{b \in \mathbb{N}^s : |b| \le D\} = \binom{D + s}{s}.$$
For a fixed $D$, distinct $a$ give distinct values $\delta_a$, because the $\gamma_i$ are linearly independent.

Step 3: a lower bound for the length. For $N \ge 1$ we have $\mathfrak{m}^N \subseteq P_{N\mu}$. Let $\delta_1 < \delta_2 < \dots < \delta_t$ be values in $\Gamma_v$ with $0 \le \delta_j < N\mu$. Then
$$R \supseteq P_{\delta_1} \supseteq P_{\delta_1}^+ \supseteq P_{\delta_2} \supseteq P_{\delta_2}^+ \supseteq \dots \supseteq P_{\delta_t}^+ \supseteq P_{N\mu} \supseteq \mathfrak{m}^N.$$
The module $R/\mathfrak{m}^N$ has finite length. By Lemmas 3.1.2 and 3.1.4 of Volume 1,
$$\ell(R/\mathfrak{m}^N) \ge \sum_{j=1}^t \dim_\kappa P_{\delta_j}/P_{\delta_j}^+.$$
Let $M = \lfloor (N - 1)/(2k_0) \rfloor$ and $D = M$. Let $a \in \mathbb{N}^r$ with $|a| \le M$. Then $2a \cdot \gamma \le 2Mk_0\mu < N\mu$ and $2D\beta \le 2Mk_0\mu < N\mu$, so $2\delta_a < 2N\mu$ and $\delta_a < N\mu$. We apply the inequality to the distinct values $\delta_a$ with $|a| \le M$, and we use Step 2:
$$\ell(R/\mathfrak{m}^N) \ge \binom{M + r}{r}\binom{M + s}{s} \ge \frac{M^{r+s}}{r!\,s!}.$$
Since $M \ge N/(2k_0) - 1$, there is a constant $C > 0$ with $\ell(R/\mathfrak{m}^N) \ge CN^{r+s}$ for all large $N$.

Step 4: an upper bound. By Theorem 1.1.2 of Volume 1, there is an $\mathfrak{m}$-primary ideal $I$ generated by $d$ elements. Then $I^N \subseteq \mathfrak{m}^N$, so $\ell(R/\mathfrak{m}^N) \le \ell(R/I^N)$. By Theorem 3.3.6 of Volume 1, $\ell(R/I^N)$ is a polynomial in $N$ of degree at most $d$ for large $N$. Together with Step 3 this gives $r + s \le d$. So $\operatorname{rr} \Gamma_v$ and $\operatorname{trdeg}(Kv/\kappa)$ are finite, and their sum is at most $d$.

Case B: $\mathfrak{q} \ne 0$. Let $W$, $\mathfrak{p} = \mathfrak{p}_\Delta$ and $\bar{v}$ be as in Lemma 2.3.2, and let $w = v_W$ and $L = W/\mathfrak{p}$. Then $R \subseteq W$ and $\mathfrak{p} \cap R = \mathfrak{q}$. As in Lemma 1.4.2, $W$ dominates the local ring $R_\mathfrak{q}$. Its dimension is $\operatorname{ht} \mathfrak{q} < d$, because $\mathfrak{q} \ne \mathfrak{m}$. By induction,
$$\operatorname{rr}(\Gamma_v/\Delta) + \operatorname{trdeg}(L/\kappa(\mathfrak{q})) \le \operatorname{ht} \mathfrak{q}.$$
The domain $R/\mathfrak{q}$ is a subring of $L$, and its field of fractions is $\kappa(\mathfrak{q}) \subseteq L$. Let $v'$ be the restriction of $\bar{v}$ to $\kappa(\mathfrak{q})$, with value group $\Delta' \subseteq \Delta$ and residue field $\kappa' \subseteq Kv$. An element of $R/\mathfrak{q}$ has positive value for $\bar{v}$ if and only if it comes from $\mathfrak{m}$. So $v'$ dominates $R/\mathfrak{q}$, and $\kappa \subseteq \kappa'$. Since $\mathfrak{q} \ne 0$, we have $\dim R/\mathfrak{q} \le d - \operatorname{ht} \mathfrak{q} < d$. By induction,
$$\operatorname{rr} \Delta' + \operatorname{trdeg}(\kappa'/\kappa) \le \dim R/\mathfrak{q}.$$
Theorem 2.1.4 for the extension $(L/\kappa(\mathfrak{q}), \bar{v})$ gives
$$\operatorname{rr}(\Delta/\Delta') + \operatorname{trdeg}(Kv/\kappa') \le \operatorname{trdeg}(L/\kappa(\mathfrak{q})).$$
The rational rank is additive in short exact sequences, because $- \otimes \mathbb{Q}$ is exact: $\mathbb{Q} \otimes_\mathbb{Z} M$ is the localization of $M$ at $\mathbb{Z} \setminus \{0\}$, and localization is exact [AM69, Propositions 3.3 and 3.5]. So $\operatorname{rr} \Gamma_v = \operatorname{rr}(\Gamma_v/\Delta) + \operatorname{rr}(\Delta/\Delta') + \operatorname{rr} \Delta'$. The transcendence degree is additive in the tower $\kappa \subseteq \kappa' \subseteq Kv$. We add the three inequalities and get
$$\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/\kappa) \le \operatorname{ht} \mathfrak{q} + \dim R/\mathfrak{q} \le d. \qquad \square$$

In Case A with $r = 0$ or $s = 0$, the corresponding binomial coefficient is 1, and the proof works without change.

Abhyankar also proves that in the case of equality $\Gamma_v \cong \mathbb{Z}^r$ as a group and $Kv$ is a finitely generated extension of $\kappa$ [Abh56]. We do not prove this for a general $R$. For the local rings of varieties it follows from Theorem 2.2.2, as we show now.

### Comparison with the field form

**Corollary 2.3.4.** Let $X$ be an integral variety over a field $k$ with function field $K$, let $v$ be a valuation of $K/k$ with center $x$ on $X$, and let $R = \mathcal{O}_{X,x}$ with residue field $\kappa = \kappa(x)$. Then
$$\operatorname{trdeg}(K/k) - \operatorname{rr} \Gamma_v - \operatorname{trdeg}(Kv/k) = \dim R - \operatorname{rr} \Gamma_v - \operatorname{trdeg}(Kv/\kappa).$$
In particular Theorem 2.3.3 for $R$ gives Theorem 2.1.5 for $v$, and $v$ is an Abhyankar valuation if and only if equality holds in Theorem 2.3.3.

Lean: `Singularity.trdeg_sub_eq_dim_sub`, `Singularity.add_trdeg_eq_dim_iff` (with the dimension formula for varieties as a hypothesis). The dimension formula is not in Lean yet.

*Proof.* Let $\operatorname{Spec} B$ be an affine open set that contains $x$, and let $\mathfrak{p} \subseteq B$ be the prime of $x$. Then $B$ is a domain of finite type over $k$ with field of fractions $K$, and $R = B_\mathfrak{p}$. By [Har, Chapter I, Theorem 1.8A], $\dim B = \operatorname{trdeg}(K/k)$ and $\operatorname{ht} \mathfrak{p} + \dim B/\mathfrak{p} = \dim B$. Also $\dim B/\mathfrak{p} = \operatorname{trdeg}(\kappa/k)$ by the same theorem applied to $B/\mathfrak{p}$. So $\dim R + \operatorname{trdeg}(\kappa/k) = \operatorname{trdeg}(K/k)$. Since $k \subseteq \kappa \subseteq Kv$, transcendence degrees add: $\operatorname{trdeg}(Kv/k) = \operatorname{trdeg}(Kv/\kappa) + \operatorname{trdeg}(\kappa/k)$. Subtract the two equations. $\square$

By Proposition 1.4.4 each valuation of $K/k$ has a center on a projective model, so Theorem 2.3.3 implies Theorem 2.1.5 for function fields. The proof of Section 2.1 is shorter, and it needs no model.

Theorem 2.3.3 is [Abh56, Theorem 1].

### Worked examples

The first example follows the proof of Theorem 2.3.3 for the divisorial valuation of Example 2.1.9, where all the numbers are exact. The second example computes a composite valuation with Lemma 2.3.2. The third example is in mixed characteristic, where Theorem 2.1.5 does not apply.

**Example 2.3.5 (the proof of Theorem 2.3.3 for the exceptional curve).** Let $R = k[x, y]_{(x, y)}$, with $\mathfrak{m} = (x, y)$, $\kappa = k$ and $\dim R = 2$. Let $v = \operatorname{ord}_E$ be the valuation of Example 2.1.9, so $v(f)$ is the order of $f$ at the origin. It dominates $R$, since its center on $\mathbb{A}^2_k$ is the origin.

*Case A.* The generators $x, y$ have value 1, so $\mu = 1$. The group $\Gamma_v = \mathbb{Z}$ is archimedean, so $\Delta = \Gamma_v$, $\mathfrak{q} = 0$, and we are in Case A. Take $r = s = 1$, $x_1 = x$ with $\gamma_1 = 1$, and $u_1 = y/x$ with $f_1 = y$, $g = x$ and $\beta = 1$. Then $k_0 = 1$.

*The ideals $P_n$.* An element of $R$ has the form $f/g$ with polynomials $f, g$ and $g(0, 0) \ne 0$, and $v(f/g) = v(f)$. So $P_n = \mathfrak{m}^n$ and $P_n^+ = P_{n+1} = \mathfrak{m}^{n+1}$ for $n \ge 0$. The quotient $P_n/P_n^+ = \mathfrak{m}^n/\mathfrak{m}^{n+1}$ has the basis $x^n, x^{n-1}y, \dots, y^n$, so its dimension is $n + 1$.

*Step 2.* For $D = n$ the elements of Step 2 are $h_b = y^bx^{n-b}$ for $0 \le b \le n$. Their quotients by $x^n$ are $u^b$, with residues $t^b$, where $t = \bar{u}$. These residues are linearly independent over $k$, so Lemma 2.3.1 gives $n + 1$ independent classes in $P_n/P_n^+$. In this example they form a basis.

*Step 3.* The chain of Step 3 is $R \supseteq \mathfrak{m} \supseteq \mathfrak{m}^2 \supseteq \dots \supseteq \mathfrak{m}^N$, and it gives
$$\ell(R/\mathfrak{m}^N) = \sum_{n=0}^{N-1} (n + 1) = \frac{N(N + 1)}{2}$$
exactly. This grows like $N^2/2$, so $r + s = 2$ is the largest number the method allows, and Theorem 2.3.3 gives $1 + 1 \le 2$, an equality. Corollary 2.3.4 with $X = \mathbb{A}^2_k$ and the origin agrees: $\operatorname{trdeg}(K/k) - 1 - 1 = 0 = \dim R - 1 - 1$.

**Example 2.3.6 (a composite of two valuations).** Let $K = k(x, y)$, let $w = \operatorname{ord}_E$ be the valuation of Example 2.1.9, with ring $W = k[x, u]_{(x)}$, $u = y/x$, and residue field $Kw = k(t)$, $t = \bar{u}$. Let $\nu = \operatorname{ord}_t$ be the valuation of $k(t)$ at $t = 0$, with ring $k[t]_{(t)}$ (Example 1.1.10). Put
$$\mathcal{O} = \{h \in W : \bar{h} \in k[t]_{(t)}\},$$
where $\bar{h}$ is the residue of $h$ in $k(t)$.

*It is a valuation ring.* Let $h \in K^\times$. If $h \notin W$, then $h^{-1} \in \mathfrak{m}_W$, and $h^{-1} \in \mathcal{O}$ since its residue is 0. If $h \in \mathfrak{m}_W$, then $h \in \mathcal{O}$. If $h$ is a unit of $W$, then $\bar{h} \ne 0$, and $\bar{h}$ or $\bar{h}^{-1}$ lies in $k[t]_{(t)}$, so $h$ or $h^{-1}$ lies in $\mathcal{O}$.

*The valuation.* Each $h \in K^\times$ is $x^nh_0$ with $n = w(h)$ and $h_0$ a unit of $W$. Put
$$v(h) = (n, \nu(\bar{h}_0)) \in \mathbb{Z}^2,$$
with the lexicographic order. The map $v$ is a homomorphism $K^\times \to \mathbb{Z}^2$, since the residue map is multiplicative on the units of $W$. We have $v(h) \ge 0$ if and only if $n > 0$, or $n = 0$ and $\nu(\bar{h}) \ge 0$, that is, if and only if $h \in \mathcal{O}$. For the inequality for sums, let $v(h) \le v(h')$. Then $h'/h \in \mathcal{O}$, so $1 + h'/h \in \mathcal{O}$, and $v(h + h') = v(h) + v(1 + h'/h) \ge v(h)$. So $v$ is a valuation of $K/k$ with ring $\mathcal{O} = \mathcal{O}_v$.

*Numbers.* $v(x) = (1, 0)$, $v(u) = (0, 1)$ and $v(y) = v(xu) = (1, 1)$. For a nonzero polynomial $f$ with lowest homogeneous part $f_{d_0}$, Example 2.1.9 gives $f = x^{d_0}h_0$ with $\bar{h}_0 = f_{d_0}(1, t)$, so
$$v(f) = (d_0, \operatorname{ord}_t f_{d_0}(1, t)).$$
For example $v(y^2 - x^3) = (2, 2)$, $v(y - x^2) = (1, 1)$ and $v(x + y) = (1, 0)$. So $v$ separates $y$ from $x + y$, which $w$ does not: $w(y) = w(x + y) = 1$.

*The invariants.* $\Gamma_v = \mathbb{Z}^2$ with the lexicographic order, so $v$ has rank 2 and rational rank 2. The residue field is the residue field of $k[t]_{(t)}$, which is $k$. So $2 + 0 = 2$, and $v$ is an Abhyankar valuation that is not divisorial. In the coordinates $x, u$ it is the valuation $v'$ of Exercise 3 of Section 1.6.

*The data of Lemma 2.3.2.* The convex subgroups of $\mathbb{Z}^2$ are $0$, $\Delta = 0 \times \mathbb{Z}$ and $\mathbb{Z}^2$ (Example 1.2.7). For $\Delta$, the ring of Lemma 2.3.2 is the set of $h$ with $n \ge 0$, which is $W$. Its maximal ideal is $\mathfrak{p} = xW$, and $\Gamma_v/\Delta \cong \mathbb{Z}$ is the value group of $w$. The field $W/\mathfrak{p}$ is $k(t)$, the ring $\mathcal{O}_v/\mathfrak{p}$ is $k[t]_{(t)}$, and $\bar{v} = \nu$, with value group $\Delta \cong \mathbb{Z}$ and residue field $k = Kv$. The invariants add up:
$$\operatorname{rr} \Gamma_v = \operatorname{rr}(\Gamma_v/\Delta) + \operatorname{rr} \Delta = 1 + 1, \qquad \operatorname{trdeg}(Kv/k) = \operatorname{trdeg}(k(t)\nu/k) = 0.$$
The coarsening $w$ has $1 + 1 = 2$, and $\nu$ has $1 + 0 = 1$ for $k(t)/k$. The transcendental residue of $w$ became a value of $v$.

*The centers.* On $\mathbb{A}^2_k$ the center of $v$ is the origin. On the chart $\operatorname{Spec} k[x, u]$ both $x$ and $u$ have positive value, so the center of $v$ is the closed point $x = u = 0$ of $E$, and the center of $w$ is the generic point of $E$. The two centers form a flag, as in Example 1.6.8.

**Example 2.3.7 (a valuation in mixed characteristic).** Let $p$ be a prime, $R = \mathbb{Z}[x]_{(p, x)}$ and $K = \mathbb{Q}(x)$. The ideal $(p)$ is prime in $\mathbb{Z}[x]$, since $\mathbb{Z}[x]/(p) = \mathbb{F}_p[x]$ is a domain, and $\mathbb{Z}[x]/(p, x) = \mathbb{F}_p$. So $R$ is a local domain with residue field $\kappa = \mathbb{F}_p$, and the chain $0 \subsetneq pR \subsetneq \mathfrak{m}$ gives $\dim R \ge 2$. The maximal ideal $\mathfrak{m} = (p, x)$ has two generators, so $\dim R \le 2$ by [AM69, Theorem 11.14]. Thus $\dim R = 2$.

*The valuation.* For a nonzero $f = \sum_i a_ix^i \in \mathbb{Q}[x]$ put
$$v(f) = \min_i\big(v_p(a_i) + i\sqrt{2}\big) \in \mathbb{R},$$
and $v(f/g) = v(f) - v(g)$. The numbers $v_p(a_i) + i\sqrt{2}$ for distinct $i$ are distinct, since $\sqrt{2}$ is irrational. So the minimum is attained at one index $i_0$, the *leading index* of $f$. Let $g = \sum_j b_jx^j$ have the leading index $j_0$. A term $a_ib_jx^{i+j}$ of $fg$ has $v_p(a_ib_j) + (i + j)\sqrt{2} \ge v(f) + v(g)$, with equality only for $(i, j) = (i_0, j_0)$. So in the coefficient of $x^{i_0 + j_0}$ in $fg$ the term $a_{i_0}b_{j_0}$ has the strictly least $p$-adic value, and $v(fg) = v(f) + v(g)$. The inequality for sums is clear for polynomials, and it follows for fractions as in Lemma 1.6.1. So $v$ is a valuation of $K$. It extends $v_p$, and it is the Gauss extension of Exercise 4 of Section 1.1 with the weight $\sqrt{2}$ given to $x$.

*The invariants.* $v(p) = 1$ and $v(x) = \sqrt{2}$, so $\Gamma_v = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, and $\operatorname{rr} \Gamma_v = 2$. Let $f/g$ have value 0, with leading terms $a_{i_0}x^{i_0}$ and $b_{j_0}x^{j_0}$. Then $v_p(a_{i_0}) + i_0\sqrt{2} = v_p(b_{j_0}) + j_0\sqrt{2}$, so $i_0 = j_0$ and $v_p(a_{i_0}) = v_p(b_{j_0})$. As in the residue formula of Section 1.6, the residue of $f/g$ is the residue of $a_{i_0}/b_{j_0}$, which is in $\mathbb{F}_p$. So $Kv = \mathbb{F}_p$.

*The local inequality.* The elements of $\mathbb{Z}[x]$ have value $\ge 0$. A polynomial $f \in \mathbb{Z}[x] \setminus (p, x)$ has a constant term prime to $p$, so $v(f) = 0$. Thus $R \subseteq \mathcal{O}_v$, and since $v(p), v(x) > 0$, we get $\mathfrak{m}_v \cap R = \mathfrak{m}$. So $v$ dominates $R$, and Theorem 2.3.3 gives
$$\operatorname{rr} \Gamma_v + \operatorname{trdeg}(Kv/\kappa) = 2 + 0 \le 2 = \dim R,$$
an equality. Theorem 2.1.5 does not apply to $v$, because $v$ is not trivial on $\mathbb{Q}$, the prime field of $K$. The relative form for $(\mathbb{Q}(x)/\mathbb{Q}, v)$ gives $1 + 0 \le 1$, also an equality.

### Exercises

1. Let $v$ be a valuation of a function field $K/k$, let $\Delta$ be a convex subgroup of $\Gamma_v$, and let $W$, $\mathfrak{p}$ and $\bar{v}$ be as in Lemma 2.3.2, with $w = v_W$. Show that $v$ is an Abhyankar valuation of $K/k$ if and only if $w$ is an Abhyankar valuation of $K/k$ and $\bar{v}$ is an Abhyankar valuation of $(W/\mathfrak{p})/k$. Hint: $\operatorname{rr} \Gamma_v = \operatorname{rr}(\Gamma_v/\Delta) + \operatorname{rr} \Delta$ and $Kv$ is the residue field of $\bar{v}$. Apply Theorem 2.1.5 to $w$ and to $\bar{v}$, and add. If $v$ is an Abhyankar valuation, both inequalities are equalities. Corollary 2.2.4 for $w$ shows that $W/\mathfrak{p}$ is a function field over $k$.
2. In Example 2.3.6, replace $\nu$ by the valuation $\nu_\infty(g) = -\deg g$ of $k(t)$ at infinity. Show that the composite $v$ has $v(x) = (1, 0)$, $v(u) = (0, -1)$, $v(y) = (1, -1)$ and $v(s) = (0, 1)$ for $s = x/y$. Show that its center on $\mathbb{A}^2_k$ is the origin, that it has no center on the chart $\operatorname{Spec} k[x, u]$, and that its center on the other chart $\operatorname{Spec} k[s, y]$ of the blowup is the point $s = y = 0$. Hint: $v(f) = (d_0, -\deg f_{d_0}(1, t))$ for a polynomial $f$. Lemma 1.4.2 gives the criterion for a center on a chart.
3. Let $v = v_\varphi$ be the valuation of Example 2.1.10, and let $R = k[x, y]_{(x, y)}$. Show that $\dim_k P_n/P_n^+ = 1$ for each $n \ge 0$, so the chain of Step 3 gives only $\ell(R/\mathfrak{m}^N) \ge N$, while $\ell(R/\mathfrak{m}^N) = N(N + 1)/2$. Explain how this matches the strict inequality $1 + 0 < 2$. Hint: map $h \in P_n$ to the coefficient of $t^n$ in $h(t, \varphi(t))$. This is a $k$-linear map $P_n \to k$ with kernel $P_n^+$, and $x^n$ maps to 1.
4. Let $0 \to \Delta \to \Gamma \to \Gamma/\Delta \to 0$ be an exact sequence of abelian groups. Show that $\operatorname{rr} \Gamma = \operatorname{rr} \Delta + \operatorname{rr}(\Gamma/\Delta)$. Check the formula in Example 2.3.6 and in the second part of Example 2.4.5. Hint: $\mathbb{Q} \otimes_\mathbb{Z} -$ is the localization at $\mathbb{Z} \setminus \{0\}$, so it is exact [AM69, Propositions 3.3 and 3.5], and the dimension of $\mathbb{Q}$-vector spaces is additive in exact sequences.
