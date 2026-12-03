---
title: p-bases and the value group
nodes: []
sources: [Mat, Har, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## p-bases and the value group

This section proves part 1 of Theorem 8.1.2 (Theorem 8.5.3). Let $(F, x, t_1)$ be in the setting of Target T4. Then the value group of $F$ is the group $\Gamma$ that the values of $x_1, \dots, x_m$ generate, the residue field of $F$ is $k$, and $x$ is a part of a $p$-basis of $F$ with $m + s$ elements. The section also gives the element $z$ of step 2 of the plan (Proposition 8.5.4). It is an element of $F$ near $t_1$ such that $(x, z)$ is a part of a $p$-basis. A $p$-basis is a separating transcendence basis, so $F$ is then a finite separable extension of $k(x, z, s_2, \dots, s_s)$. Step 5 of the plan needs this form for the completion principle (Theorem 8.4.9).

The statements are those of Section 3.55 (Lemma 3.55.4) and of Section 3.57 (Lemma 3.57.2, part 1 of Theorem 3.57.5, and the choice of $z$ in Step 5 of its proof). Section 7.2 already proves the general facts on $p$-th powers that we need (Lemma 7.2.2), and it quotes the facts on $p$-bases of function fields as (F3). We cite these facts, and we do not prove them again. We prove in full the statements that Section 7.2 does not have.

### What this section uses

From this chapter: Definition 8.1.1 (the setting of Target T4), Definition 8.2.1 and Lemma 8.2.2, parts 2 and 4 (dense subfields), Lemma 8.2.5, parts 1, 2 and 5 (closures), and Example 8.2.8 (Laurent series). From Section 7.2: the definitions of the $p$-degree, of a $p$-independent family and of a $p$-basis in its Setting and notation, Lemma 7.2.2, part 3 (complete fields and $p$-th powers), and the fact (F3), which is Lemma 3.55.5. From Volume 1: Definition 6.2.1 and Proposition 6.2.5 ($p$-bases). The examples use Examples 3.57.12, 3.57.13 and 3.57.14, through Example 8.1.7, and the transcendence argument of Example 6.6.10.

### Setting

Let $L$ be a field of characteristic $p > 0$. We use the notation of Section 7.2. The set $L^p = \{a^p : a \in L\}$ is a subfield of $L$. For a finite family $c = (c_1, \dots, c_e)$ in $L$ we write $L^p(c) = L^p(c_1, \dots, c_e)$, and for $\alpha \in \{0, \dots, p - 1\}^e$ we write $c^\alpha = c_1^{\alpha_1} \cdots c_e^{\alpha_e}$. The family $c$ is *$p$-independent* in $L$ if the $p^e$ monomials $c^\alpha$ are linearly independent over $L^p$. It is a *$p$-basis* of $L$ if these monomials are a basis of $L$ over $L^p$, that is, if $c$ is $p$-independent and $L^p(c) = L$. For a perfect subfield $k \subseteq L$ we have $kL^p = L^p$, because $k = k^p \subseteq L^p$. So these notions are the notions "over $k$" of Volume 1, Definition 6.2.1.

Two simple consequences of the definitions are used many times. A subfamily of a $p$-independent family is $p$-independent, because its monomials are among the monomials of the family. If $(c, y)$ is $p$-independent, then $y \notin L^p(c)$. Indeed, otherwise $L^p(c, y) = L^p(c)$, and Lemma 7.2.2, part 3, gives $[L^p(c, y) : L^p] \le p^{|c|} < p^{|c|+1}$.

For a valued field $(L, \nu)$ we write $\Gamma_L$ for its value group. The group $\Gamma_L/p\Gamma_L$ is a vector space over $\mathbb{F}_p$, and $[\gamma]$ denotes the class of $\gamma \in \Gamma_L$ in it.

We use the ultrametric rule in this form. Let $a_1, \dots, a_r$ be elements of a valued field, not all $0$, such that the nonzero $a_i$ have pairwise distinct values. Then $\nu(a_1 + \dots + a_r)$ is the least of these values, and in particular $a_1 + \dots + a_r \ne 0$.

### The facts that we cite from Section 7.2

We cite these facts in the form of Section 7.2. We do not prove them again.

- Lemma 7.2.2, part 3. Let $L$ be a field of characteristic $p$, and let $c$ be a finite family in $L$. Then $[L^p(c) : L^p] \le p^{|c|}$, with equality if and only if $c$ is $p$-independent. If $c$ is $p$-independent and $y \in L \setminus L^p(c)$, then the family $(c, y)$ is $p$-independent. If $L = L^p(b)$ for a finite family $b$, then each maximal $p$-independent subfamily of $b$ is a $p$-basis of $L$.
- Fact (F3) of Section 7.2, that is, Lemma 3.55.5. Let $F$ be a finitely generated field extension of a perfect field $k$ of characteristic $p$, and let $n = \operatorname{trdeg}_kF$. (1) $[F : F^p] = p^n$, and each $p$-basis of $F$ has $n$ elements. (2) If $F = F^p(z_1, \dots, z_n)$, then $z$ is a $p$-basis and a separating transcendence basis of $F/k$, that is, $z$ is algebraically independent over $k$ and $F/k(z)$ is finite and separable. (3) Each $p$-independent family of $F$ is a part of a $p$-basis.

Section 3.55 proves (F3) with [Mat, Section 26] and [Har, Chapter II, Theorem 8.6A]. Volume 1, Proposition 6.2.5, proves the converse of (2): a separating transcendence basis is a $p$-basis.

Lean: `Singularity.T1PBasisExists.exists_isPBasis_superset_of_perfectField` (parts 1 and 3 of (F3): a finite $p$-independent set is in a $p$-basis with $n$ elements), `Singularity.T1PBasisExists.isSeparable_adjoin_of_isPBasis` (the separability in part 2), and from Volume 1, Section 6.2, `Singularity.Algebra.finrank_frobenius_range_of_perfectField` and `Singularity.Algebra.IsPBasis.card_eq`. Lemma 7.2.2 is not in Lean.

### p-independence from the values

The first lemma gets $p$-independence from the value group. It is the only place where the valuation enters the algebra of $p$-bases.

**Lemma 8.5.1 ($p$-independence from the values; Lemma 3.55.4).** Let $(F, \nu)$ be a valued field of characteristic $p$, and let $x_1, \dots, x_r \in F^\times$. Assume that the classes $[\nu(x_1)], \dots, [\nu(x_r)]$ in $\Gamma_F/p\Gamma_F$ are linearly independent over $\mathbb{F}_p$. Then the $p^r$ monomials $x^e$ with $e \in \{0, \dots, p - 1\}^r$ are linearly independent over $F^p$. So the family $x$ is $p$-independent in $F$, and $[F^p(x) : F^p] = p^r$.

Status: elementary. We give the proof, and we do not claim that it is new.

Lean: `Singularity.linearIndependent_prod_pow_frobenius_of_valuation`, with the hypothesis on the values from `Singularity.prod_pow_ne_pow_mul_prod_pow`. Over a perfect field $k$ the $p$-independence over $k$ is `Singularity.T1PBasisExists.isPIndependent_image_of_valuation`, and the case of a basis of the values is `Singularity.T1PBasisExists.isPIndependent_image`. The Lean statements write the valuation multiplicatively.

*Proof.* Let $b_e \in F^p$ for $e \in \{0, \dots, p - 1\}^r$, not all $0$. We show that $S = \sum_eb_ex^e \ne 0$. Write $b_e = a_e^p$ with $a_e \in F$. A nonzero term has the value $\nu(a_e^px^e) = p\nu(a_e) + \sum_ie_i\nu(x_i)$. Its class in $\Gamma_F/p\Gamma_F$ is $\sum_ie_i[\nu(x_i)]$, where we read $e_i$ as an element of $\mathbb{F}_p$.

Let $e \ne e'$ index two nonzero terms with the same value. Then $\sum_i(e_i - e'_i)[\nu(x_i)] = 0$ in $\Gamma_F/p\Gamma_F$. Each $e_i - e'_i$ is an integer with $|e_i - e'_i| < p$, and some $e_i - e'_i$ is not $0$. So some coefficient is not $0$ in $\mathbb{F}_p$, and this is a nontrivial linear relation between the classes $[\nu(x_i)]$. This is false. So the nonzero terms of $S$ have pairwise distinct values. By the ultrametric rule, $\nu(S)$ is the least of them, and $S \ne 0$.

So the monomials $x^e$ are linearly independent over $F^p$, and $x$ is $p$-independent. Lemma 7.2.2, part 3, gives $[F^p(x) : F^p] = p^r$. $\square$

The converse of Lemma 8.5.1 is false (Example 8.5.6). An element can be $p$-independent although its value lies in $p\Gamma_F$. Lemma 8.5.1 gives at most $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$ elements of a $p$-basis. In the setting of Target T4 this is $m$ elements of the $m + s$ elements of a $p$-basis.

### Three facts on p-bases

The choice of $z$ needs three more facts. The second claim of part 1 is a part of Lemma 7.2.2, part 3. Parts 2 and 3 are not in Section 7.2.

**Lemma 8.5.2 ($p$-bases; Lemma 3.57.2).** Let $k$ be a perfect field of characteristic $p$, let $F$ be a finitely generated field extension of $k$, and let $n = \operatorname{trdeg}_kF$.

1. Let $y = (y_1, \dots, y_j)$ be a $p$-independent family in $F$ with $j < n$. Then there is $b \in F$ with $b \notin F^p(y)$. For each such $b$ the family $(y, b)$ is $p$-independent.
2. Let $y$ be a finite family in $F$, let $z, c \in F^p(y)$ with $c \ne 0$, and let $b \in F$ with $b \notin F^p(y)$. Then $z + cb \notin F^p(y)$.
3. Let $E \subseteq F$ be a subfield such that $F/E$ is finite and separable. Let $y = (y_1, \dots, y_n)$ be a family in $E$ with $E = E^p(y)$. Then $F = F^p(y)$. So $y$ is a $p$-basis of $F$ and a separating transcendence basis of $F/k$.

Status: elementary. We give the proof, and we do not claim that it is new.

Lean: `Singularity.T4PBasis.exists_not_mem_adjoin`, `Singularity.T4PBasis.algebraicIndependent_of_isPBasis` and `Singularity.T4PBasis.exists_completion_data` (tamnd/singularity-lean#689), and `Singularity.T4HenselianRational.exists_isPBasis_insert` (tamnd/singularity-lean#714), in the cases that the Lean proof of Target T4 (Theorems 8.10.2 and 8.10.4) uses. The full statement is not in Lean.

*Proof.* (1) By (F3), part 1, $[F : F^p] = p^n$. By Lemma 7.2.2, part 3, $[F^p(y) : F^p] = p^j$, and $p^j < p^n$. So $F^p(y) \ne F$, and there is $b \in F$ with $b \notin F^p(y)$. For each such $b$, Lemma 7.2.2, part 3, shows that $(y, b)$ is $p$-independent.

(2) Assume that $z + cb \in F^p(y)$. The field $F^p(y)$ contains $z$ and $c \ne 0$, so it contains $b = ((z + cb) - z)/c$. This is false.

(3) Each $y_i$ lies in $E \subseteq F$, so $E^p \subseteq F^p$, and $E = E^p(y) \subseteq F^p(y)$. Let $\alpha \in F$. Let $g$ be the minimal polynomial of $\alpha$ over $F^p(y)$. The element $\alpha$ is separable over $E$, and $E \subseteq F^p(y)$, so $g$ divides the minimal polynomial of $\alpha$ over $E$, and $g$ is separable. Also $\alpha^p \in F^p \subseteq F^p(y)$, so $\alpha$ is a root of $X^p - \alpha^p = (X - \alpha)^p \in F^p(y)[X]$. So $g$ divides $(X - \alpha)^p$, and $g = (X - \alpha)^d$ with $d \ge 1$. A separable polynomial has no multiple root, so $d = 1$, and $\alpha \in F^p(y)$. So $F = F^p(y)$. The family $y$ has $n$ elements, and (F3), part 2, gives the last claim. $\square$

Part 3 says that a $p$-basis goes up in a finite separable extension. It does not go up in an inseparable extension (Exercise 2).

### The value group and the residue field

**Theorem 8.5.3 (the value group and a $p$-basis; Theorem 3.57.5, part 1).** Let $(F, x, t_1)$ be in the setting of Target T4 (Definition 8.1.1), with $\operatorname{trdeg}_kF = m + s$.

1. $\hat F = \bar E_1$, and $E_1$ is dense in $\hat F$.
2. $\Gamma_F = \Gamma$, and the residue field of $F$ is $k$. So $F/K_0$ and $\hat F/K_0$ are immediate.
3. The classes $[\nu(x_1)], \dots, [\nu(x_m)]$ are a basis of $\Gamma_F/p\Gamma_F$, and $\Gamma_F/p\Gamma_F \cong (\mathbb{Z}/p\mathbb{Z})^m$.
4. The family $x$ is $p$-independent in $F$, and it is a part of a $p$-basis $(x, b_1, \dots, b_s)$ of $F$. Each $p$-basis of $F$ has $m + s$ elements, and each $p$-basis of $F$ is a separating transcendence basis of $F/k$.

Part 1 of Theorem 8.1.2 is parts 1 and 2 and the first sentence of part 4.

Status: a result of this project. It is part 1 of Theorem 3.57.5. The proof of this part is elementary, and we do not claim that it is new. It is not in a journal.

Lean: parts 2 and 3 are `Singularity.T4PBasis.exists_value_eq`, `Singularity.T4PBasis.exists_sub_algebraMap_lt_one`, `Singularity.T4PBasis.isImmediateOver` and `Singularity.T4PBasis.algebraMap_residueField_surjective` (tamnd/singularity-lean#689), with `Singularity.T1PBasisExists.isPIndependent_image`, in the form with $t_1 \in F$ of Corollary 8.1.3. Part 1 is not in Lean.

*Proof.* (1) The field $\hat F$ is the completion of $F$, so $F$ is dense in $\hat F$, and the closure of $F$ in $\hat F$ is $\hat F$. The set $\bar E_1$ is closed, and it contains $F$ by the hypothesis. So $\hat F \subseteq \bar E_1$, and $\hat F = \bar E_1$. Now apply Lemma 8.2.5, part 5, with $\Omega = \hat F$ and with $\hat F$ in place of $F$. The field $\hat F$ has rank one, and its closure is $\hat F$. The subfield $E_1$ has $\hat F \subseteq \bar E_1$. So $E_1$ is dense in $\hat F$.

(2) By part 1 and Lemma 8.2.2, part 2, $\Gamma_{\hat F} = \Gamma_{E_1}$, and $\hat F$ and $E_1$ have the same residue field. The element $t_1$ is immediate over $K_0$, so $\Gamma_{E_1} = \Gamma_{K_0} = \Gamma$, and the residue field of $E_1$ is the residue field $k$ of $K_0$ (Definition 8.1.1 and the remark after it). We have $K_0 \subseteq F \subseteq \hat F$. So $\Gamma \subseteq \Gamma_F \subseteq \Gamma_{\hat F} = \Gamma$, and $\Gamma_F = \Gamma$. In the same way $k \subseteq \kappa_F \subseteq \kappa_{\hat F} = k$, where $\kappa$ denotes the residue field. So $F/K_0$ and $\hat F/K_0$ are immediate.

(3) The map $w \colon \mathbb{Z}^m \to \Gamma$, $w(n) = \sum_in_i\nu(x_i)$, is onto by the definition of $\Gamma$. It is injective, because the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, so also over $\mathbb{Z}$. So $\Gamma$ is a free abelian group with the basis $\nu(x_1), \dots, \nu(x_m)$. Then $p\Gamma = w(p\mathbb{Z}^m)$, and $w$ gives an isomorphism $(\mathbb{Z}/p\mathbb{Z})^m \to \Gamma/p\Gamma$ that maps the $i$-th unit vector to $[\nu(x_i)]$. By part 2, $\Gamma_F/p\Gamma_F = \Gamma/p\Gamma$.

(4) By part 3, the classes $[\nu(x_i)]$ are linearly independent over $\mathbb{F}_p$. Lemma 8.5.1 shows that $x$ is $p$-independent in $F$. The field $F$ is a valued function field over $k$, so it is finitely generated over $k$, and $k$ is algebraically closed, so it is perfect. By (F3), part 3, the family $x$ is a part of a $p$-basis of $F$. By (F3), part 1, each $p$-basis of $F$ has $\operatorname{trdeg}_kF = m + s$ elements, so the $p$-basis is $(x, b_1, \dots, b_s)$ for some $b_1, \dots, b_s \in F$. By (F3), part 2, each $p$-basis is a separating transcendence basis of $F/k$. $\square$

*Remark (the points that Section 3.57 leaves implicit).* Step 2 of the proof of Theorem 3.57.5 says that the values $\nu(x_i)$ are a basis of $\Gamma$. This uses the injectivity of $w$, which part 3 above writes out. Part 1 of Theorem 3.57.5 does not say that the $p$-basis has $m + s$ elements. Part 4 above adds it from (F3), part 1. There is no false step.

### The choice of z

Step 2 of the plan of Section 8.1 needs an element $z \in F$ near $t_1$ such that $(x, z)$ is a part of a $p$-basis. An element of $F$ near $t_1$ exists, because $F$ is dense in $\hat F$. It can lie in $F^p(x)$. Then $(x, z)$ is not $p$-independent (Remark 8.5.5), and we must move $z$. The next proposition moves $z$ out of $F^p(x)$ by a term of large value.

**Proposition 8.5.4 (the choice of $z$; Theorem 3.57.5, Step 5 of the proof, and Lemma 3.57.2).** Let $(F, x, t_1)$ be in the setting of Target T4, with $\operatorname{trdeg}_kF = m + s$, and let $B$ be a real number.

1. There is $z \in F$ with $\nu(z - t_1) > B$ and $z \notin F^p(x)$.
2. Let $z \in F$ with $z \notin F^p(x)$. Then $(x, z)$ is $p$-independent, and it is a part of a $p$-basis $y = (x, z, s_2, \dots, s_s)$ of $F$. Each such $p$-basis $y$ is a separating transcendence basis of $F/k$, so $F/k(y)$ is finite and separable.
3. If $t_1 \in F$ and $t_1 \notin F^p(x)$, then $z = t_1$ satisfies part 1 for each $B$.

In the proof of Theorem 8.1.2 we take $B = \lambda$ when $\lambda < \infty$.

Status: elementary. It is the first part of Step 5 of the proof of Theorem 3.57.5, for a real bound $B$ in place of $\lambda$. We give the proof, and we do not claim that it is new.

Lean: `Singularity.T4PBasis.exists_small_not_mem_adjoin` gives the element $z = z_0 + x^nb$ of the proof of part 1, and `Singularity.T4PBasis.exists_dense_not_mem_adjoin` gives part 1 together with the density of Corollary 8.7.5, from the named statement `Singularity.T4Assembly.PerturbationInClosure` (tamnd/singularity-lean#689). That named statement is proved by `Singularity.T4Perturbation.perturbationInClosure_holds` (tamnd/singularity-lean#724), so part 1 with the density is proved in Lean. Parts 2 and 3 are not in Lean in this form.

*Proof.* (1) The field $F$ is dense in $\hat F$, and $\hat F$ has rank one. Lemma 8.2.2, part 4, with $L = \hat F$ and $E = F$ gives $z_0 \in F$ with $\nu(z_0 - t_1) > B$. If $z_0 \notin F^p(x)$, let $z = z_0$.

Let $z_0 \in F^p(x)$. By Theorem 8.5.3, part 4, $x$ is $p$-independent in $F$. It has $m$ elements, and $m < m + s = \operatorname{trdeg}_kF$, because $s \ge 1$. Lemma 8.5.2, part 1, gives $b \in F$ with $b \notin F^p(x)$. Then $b \ne 0$, because $0 \in F^p(x)$. The group $\Gamma = w(\mathbb{Z}^m)$ is a nonzero subgroup of $\mathbb{R}$, so it has elements larger than each real number. Choose $n \in \mathbb{Z}^m$ with $w(n) > B - \nu(b)$, and let $z = z_0 + x^nb$. Then
$$\nu(z - t_1) = \nu((z_0 - t_1) + x^nb) \ge \min(\nu(z_0 - t_1), w(n) + \nu(b)) > B.$$
The element $c = x^n$ is a product of integer powers of the $x_i$, so $c \in F^p(x)$, and $c \ne 0$. Lemma 8.5.2, part 2, with $y = x$ shows that $z = z_0 + cb \notin F^p(x)$.

(2) The family $x$ is $p$-independent (Theorem 8.5.3, part 4), and $z \notin F^p(x)$. Lemma 7.2.2, part 3, shows that $(x, z)$ is $p$-independent. By (F3), part 3, it is a part of a $p$-basis of $F$, and by (F3), part 1, this $p$-basis has $m + s$ elements. So it has the form $(x, z, s_2, \dots, s_s)$. By (F3), part 2, each such $p$-basis is a separating transcendence basis.

(3) We have $\nu(t_1 - t_1) = \infty > B$. $\square$

**Remark 8.5.5 (why $z \notin F^p(x)$, and the choice of the completion).** Let $z \in F^p(x)$. Then $F^p(x, z) = F^p(x)$, so $[F^p(x, z) : F^p] = p^m < p^{m+1}$, and by Lemma 7.2.2, part 3, the family $(x, z)$ is not $p$-independent (Setting). So it is not a part of a $p$-basis. The condition $z \notin F^p(x)$ is thus necessary and sufficient for part 2 of Proposition 8.5.4. The condition does not tell which completion $(x, z, s_2, \dots, s_s)$ to take. If $z \in F^p(x, b)$ for an element $b$ of a given $p$-basis $(x, b_1, \dots, b_s)$, then a completion that contains this $b$ is not a $p$-basis. Example 8.5.9 shows such an element $z$. Proposition 3.57.10 and Example 3.57.14 show that the naive choice $z = t_1^p + a$, with $a$ near $t_1 - t_1^p$ and $a \in k(x, t_2)$, can give such elements. Proposition 8.5.4 allows each completion of $(x, z)$ to a $p$-basis, so a bad completion does no harm: we only need one completion. The density of $k(x, z)$ in $F$ is a different question. Theorem 8.7.3 and Corollary 8.7.5 answer it for $B = \lambda$.

### Examples

In the examples $k$ is an algebraically closed field of characteristic $p > 0$.

**Example 8.5.6 (the converse of Lemma 8.5.1 is false).** Let $F = k(u)$ with $\nu = \operatorname{ord}_u$. Then $\Gamma_F = \mathbb{Z}$, $\Gamma_F/p\Gamma_F \cong \mathbb{Z}/p\mathbb{Z}$, and $F^p = k(u^p)$, because $k$ is perfect. The elements $1, u, \dots, u^{p-1}$ are a basis of $F$ over $F^p$, so $[F : F^p] = p$, in agreement with (F3), part 1, for $n = 1$.

1. The element $u$ has $[\nu(u)] = [1] \ne 0$, so $u$ is $p$-independent by Lemma 8.5.1, and $u$ is a $p$-basis.
2. The element $u^p$ has $\nu(u^p) = p$, and $u^p \in F^p$. It is not $p$-independent.
3. The element $y = u^p + u^{p+1} = u^p \cdot 1 + u^p \cdot u$ also has $\nu(y) = p \in p\Gamma_F$, so Lemma 8.5.1 does not apply to it. Its coordinate at the basis element $u$ is $u^p \ne 0$, so $y \notin F^p$, and $y$ is $p$-independent by Lemma 7.2.2, part 3. So $y$ is a $p$-basis of $F$, although its value lies in $p\Gamma_F$.

This statement is not in Lean.

**Example 8.5.7 (a field with $\lambda = \infty$, and the correction of $z_0$).** Let $w = \sum_{j \ge 1}u^{j!} \in k[[u]]$, and let $F = k(u, w) \subseteq k((u))$, with the restriction $\nu$ of $\operatorname{ord}_u$. The argument of Example 6.6.10 shows that $w$ is transcendental over $k(u)$. That argument does not use the condition there that $p$ is odd. So $\operatorname{trdeg}_kF = 2$.

1. The setting. Let $m = 1$, $x_1 = u$, $K_0 = k(u)$ and $t_1 = w$. By Example 8.2.8 the closure of $k(u)$ in $k((u))$ is $k((u))$, so the closure of $F$ is $k((u))$, and $\hat F = k((u))$ by Lemma 8.2.5, part 5. The field $E_1 = K_0(w) = F$ lies between $K_0$ and $k((u))$, and both have the value group $\mathbb{Z}$ and the residue field $k$. So $w$ is immediate over $K_0$. Also $F \subseteq \bar E_1$. So $(F, u, w)$ is in the setting of Target T4 with $s = 1$. Let $w_N = \sum_{j \le N}u^{j!} \in k[u]$. Then $\nu(w - w_N) = (N + 1)!$, so $\lambda = \Lambda(w) = \infty$.
2. Theorem 8.5.3. It gives $\Gamma_F = \mathbb{Z}$, the residue field $k$, and $[F : F^p] = p^2$. The family $(u, w)$ is a transcendence basis of the rational function field $F = k(u, w)$, so $F = F^p(u, w)$ with $F^p = k(u^p, w^p)$, and $(u, w)$ is a $p$-basis by (F3), part 2.
3. The correction. We have $F^p(u) = k(u, w^p)$. Let $B$ be a real number, and choose $N$ with $(N + 1)! > B$. The element $z_0 = w_N$ has $\nu(z_0 - w) > B$, but $z_0 \in k[u] \subseteq F^p(u)$. So the first choice of the proof of Proposition 8.5.4 fails. The element $b = w$ is not in $F^p(u)$, because $(u, w)$ is $p$-independent (Setting). Choose $n \ge B$. Then $z = w_N + u^nw$ has $\nu(z - w) \ge \min((N + 1)!, n + 1) > B$, and $z \notin F^p(u)$ by Lemma 8.5.2, part 2. Here $F^p(u, z) = F^p(u, w) = F$, so $(u, z)$ is a $p$-basis.
4. Part 3 of Proposition 8.5.4 also applies, because $t_1 = w \in F$ and $w \notin F^p(u)$. So $z = w$ is a simpler choice.

This field has $s = 1$. Theorem 4.1.3 and [KK09, Theorem 1.5] already cover it (Remark 8.1.5). It shows only the steps of this section.

This statement is not in Lean.

**Example 8.5.8 (a field of degree $p$ over the field of Example 8.1.7).** Let $p$, $k = \bar{\mathbb{F}}_p$, $H$, $x_1$, $x_2$, $t_1$, $t_2$ and $E_2 = k(x_1, x_2, t_1, t_2)$ be as in Example 8.1.7, so $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$ and $\lambda = 1$. Let $F = E_2(w)$ be the field of Example 3.57.13, with $w^p - w = g$ for an element $g \in E_2$ of positive value. Example 3.57.13 shows that $[F : E_2] = p$, that $F/E_2$ is separable, and that $F \subseteq \bar E_1$ in $H$. So $(F, x, t_1)$ is in the setting of Target T4 with $s = 2$.

1. Theorem 8.5.3 gives $\Gamma_F = \Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, the residue field $k$, and $\Gamma_F/p\Gamma_F \cong (\mathbb{Z}/p\mathbb{Z})^2$ with the basis $[1], [\sqrt2]$. By (F3), part 1, $[F : F^p] = p^4$.
2. The $p$-basis. The field $E_2$ is a rational function field in $y = (x_1, x_2, t_1, t_2)$, and $k$ is perfect. So $E_2^p = k(y_1^p, \dots, y_4^p)$, and $E_2 = E_2^p(y)$. Lemma 8.5.2, part 3, with $E = E_2$ and $n = 4$ shows that $y$ is a $p$-basis of $F$ and a separating transcendence basis of $F/k$.
3. The values do not see $t_1$. We have $\nu(t_1) = 2 - \sqrt2$, and $[\nu(t_1)] = 2[1] - [\sqrt2]$ in $\Gamma_F/p\Gamma_F$. The three classes $[\nu(x_1)], [\nu(x_2)], [\nu(t_1)]$ are linearly dependent, so Lemma 8.5.1 does not give the $p$-independence of $(x, t_1)$. Part 2 gives it. In the same way, Lemma 8.5.1 never gives more than $2$ elements of a $p$-basis of $F$, because $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 2$.
4. Proposition 8.5.4, part 3, applies: $t_1 \in F$, and $t_1 \notin F^p(x)$, because $(x, t_1)$ is a subfamily of the $p$-basis $y$ (Setting). So $z = t_1$ is allowed, with the completion $(x, t_1, t_2)$.

This statement is not in Lean.

**Example 8.5.9 (an allowed $z$ with a bad completion).** Let $F$, $x$, $t_1$ and $t_2$ be as in Example 8.5.8, and let
$$q_0 = \frac{t_2}{x_1}, \qquad z = t_1^p + q_0 - q_0^p \in F.$$
This is the element $V'$ of Example 3.57.14. We check the claims of Remark 8.5.5 for it.

1. $z$ is near $t_1$. By Example 3.57.12, $t_2 = \sum_{j \ge 1}c_ju^j$ with $u = x_1t_1$, $\nu(u) = 3 - \sqrt2$, $c_1 = 1$ and $c_j \in \{0, 1\}$. So $q_0 = t_2/x_1 = t_1 + \sum_{j \ge 2}c_ju^j/x_1$. Let $q = t_1 - q_0 = -\sum_{j \ge 2}c_ju^j/x_1$. Each term has a value at least $2\nu(u) - \nu(x_1) = 2(3 - \sqrt2) - 1 = 5 - 2\sqrt2 \approx 2.1716$, so $\nu(q) \ge 5 - 2\sqrt2 > 2$. We have $t_1 - z = (t_1 - q_0) - (t_1^p - q_0^p) = q - q^p$. Since $\nu(q) > 0$, $\nu(q^p) = p\nu(q) \ge \nu(q)$, so $\nu(t_1 - z) \ge \nu(q) > 2 > \lambda = 1$.
2. $z \notin F^p(x)$. We have $z - q_0 = t_1^p - q_0^p \in F^p$. If $z \in F^p(x)$, then $q_0 \in F^p(x)$, and $t_2 = x_1q_0 \in F^p(x)$. This is false. Indeed, $(x, t_2)$ is a subfamily of the $p$-basis $y$ of Example 8.5.8, so it is $p$-independent, and $t_2 \notin F^p(x)$ by the consequences of the definitions in the Setting. So $z$ satisfies part 1 of Proposition 8.5.4 for $B = 2$, and in particular for $B = \lambda = 1$. Corollary 8.7.5 then shows that $k(x, z)$ is dense in $F$.
3. A bad completion. We have $q_0 = t_2x_1^{-1} \in F^p(x, t_2)$, so $z \in F^p(x, t_2)$. So $F^p(x, z, t_2) = F^p(x, t_2)$ has the degree $p^3$ over $F^p$ by Lemma 7.2.2, part 3, and $(x, z, t_2)$ is not a $p$-basis of $F$.
4. A good completion. The field $F^p(x, z, t_1)$ contains $q_0 = z - t_1^p + q_0^p$, so it contains $t_2 = x_1q_0$. So it contains $F^p(y) = F$, and $(x, z, t_1)$ is a $p$-basis of $F$.

This statement is not in Lean.

### Exercises

1. Let $F$ be a finitely generated field extension of a perfect field $k$ of characteristic $p$ with $\operatorname{trdeg}_kF = n$, and let $\nu$ be a valuation of $F$. Show that $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F \le n$. Hint: choose $x_1, \dots, x_r \in F^\times$ whose values have independent classes, and compare Lemma 8.5.1 with (F3), part 1.
2. Let $E = k(u^p) \subseteq F = k(u)$, with $k$ perfect. Show that $E = E^p(u^p)$, but $F \ne F^p(u^p)$. So part 3 of Lemma 8.5.2 needs the separability of $F/E$. Hint: $F^p = E$.
3. In Example 8.5.7, let $x_1 = u^p$ in place of $u$. Show that there is no $t_1$ such that $(F, u^p, t_1)$ is in the setting of Target T4. Hint: Theorem 8.5.3, part 2, would give $\Gamma_F = p\mathbb{Z}$.
4. In Example 8.5.7, show that $F^p(u) = k(u, w^p)$, and show directly that $w \notin k(u, w^p)$. Hint: $w$ is transcendental over $k(u)$, so $k(u, w)$ has the degree $p$ over $k(u, w^p)$.
5. Let $(F, x, t_1)$ be in the setting of Target T4, let $(x, b_1, \dots, b_s)$ be a $p$-basis of $F$, and let $z \in F$ with $z \notin F^p(x)$. Show that there is an index $i$ such that $(x, z, b_j : j \ne i)$ is a $p$-basis of $F$. Hint: the family $(x, z, b_1, \dots, b_s)$ generates $F$ over $F^p$. Extend $(x, z)$ to a maximal $p$-independent subfamily, and use Lemma 7.2.2, part 3, and the number $m + s$ of (F3), part 1.
6. In Example 8.5.9, find the index $i$ of Exercise 5 for the $p$-basis $(x, t_1, t_2)$. Hint: parts 3 and 4 of Example 8.5.9.

### What this section does not prove

- It does not prove the density of $k(x, z)$ in $F$. Theorem 8.7.3 and Corollary 8.7.5 prove it for $\nu(z - t_1) > \lambda$ when $\lambda < \infty$, and Proposition 8.7.6 proves it when $\lambda = \infty$.
- It does not prove that $F^h = h(k(y))$ for the $p$-basis $y$ of Proposition 8.5.4. Lemma 8.9.1 proves it with Lemma 8.4.8.
- It does not prove the facts (F3) and Lemma 7.2.2. It cites them from Sections 3.55 and 7.2.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ and dimension $4$ or more. $\mathrm{Res}(p, 4)$ stays open.

### Status

- Lemmas 8.5.1 and 8.5.2 and Proposition 8.5.4 are elementary, and we do not claim that they are new. Lemma 8.5.1 and parts 2 and 3 of Theorem 8.5.3 are in Lean. Lemma 8.5.2 is in Lean in the cases that the Lean assembly uses. Proposition 8.5.4, part 1, is in Lean with the density of Corollary 8.7.5, from the named statement `Singularity.T4Assembly.PerturbationInClosure` (tamnd/singularity-lean#689). That named statement is proved in Lean (tamnd/singularity-lean#724, Section 8.10).
- Theorem 8.5.3 is part 1 of Theorem 3.57.5, a result of this project. The proof of this part is elementary. Parts 3 and 4 write out two points that Section 3.57 leaves implicit (the remark after the proof). A reading inside the project checked the proof of Section 3.57. This text had no check by a second person, and an outside expert has not read it.
- Examples 8.5.6 to 8.5.9 are computed by hand in this project.
- A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) checked each proof of this section. It replaced the estimate through the inverse series $\psi_c$ in Example 8.5.9, part 1, by a direct estimate from the series of $t_2$.

### Notes and references

The criterion that a $p$-basis of a function field over a perfect field is a separating transcendence basis is a form of the criterion of MacLane for separability [Mat, Section 26]. The link between the value group and $p$-independence in Lemma 8.5.1 is the usual argument with distinct values.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26, through fact (F3).
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, in Example 8.5.7.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A, through fact (F3).
