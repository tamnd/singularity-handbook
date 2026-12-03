---
title: States, monomials and the property M
nodes: []
sources: [KK09, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## States, monomials and the property M

This section recalls the notions of Section 3.45 that Theorem 10.1.1 uses: valued function fields, states, monomials, later states and the property M. It proves the three rules (U), (C) and (D), which the proof of Theorem 10.1.1 uses many times. Each proof is elementary. The reader who knows Section 3.45 can go to Section 10.3.

### Valued function fields

**Definition 10.2.1 (valued function field, rank one).** Let $k$ be a field.

1. A *valued function field* over $k$ is a pair $(F, \nu)$, where $F$ is a finitely generated field extension of $k$ and $\nu$ is a valuation of $F$ with $\nu(c) = 0$ for each $c \in k^\times$. We write $\mathcal{O}_F$ for the valuation ring, $\mathfrak{m}_F$ for its maximal ideal, $\kappa_F$ for the residue field and $\Gamma_F = \nu(F^\times)$ for the value group. We put $\nu(0) = \infty$.
2. The valued function field has *rank one* if $\Gamma_F \ne 0$ and $\Gamma_F$ is archimedean.
3. For a field $E$ with $k \subseteq E \subseteq F$ we write $\nu$ also for the restriction of $\nu$ to $E$.

This is Definition 3.45.1, parts 1 to 3.

Status: standard definitions.

This statement is not yet in Lean.

By Hölder's theorem an archimedean ordered abelian group is isomorphic, as an ordered group, to a subgroup of $(\mathbb{R}, +)$ [Kuh-book]. For a field of rank one we fix such an isomorphism, so the values are real numbers. A nonzero subgroup of an archimedean group is archimedean. So if $(F, \nu)$ has rank one and $E \subseteq F$ is a subfield on which $\nu$ is not trivial, then $(E, \nu)$ has rank one too.

Part 3 of the definition calls $(E, \nu)$ a valued function field. For this we must show that $E$ is finitely generated over $k$. This is the next lemma. The point is that a subfield of a finitely generated field extension is again finitely generated. This is true, but it is not obvious, because a subring of a finitely generated algebra need not be finitely generated.

**Lemma 10.2.2 (intermediate fields are finitely generated).** Let $F$ be a finitely generated field extension of $k$, and let $E$ be a field with $k \subseteq E \subseteq F$. Then $E$ is finitely generated over $k$. So if $(F, \nu)$ is a valued function field over $k$, then $(E, \nu)$ is a valued function field over $k$.

This is the claim after Definition 3.45.1.

Status: standard. We give the proof of Section 3.45 with all details.

This statement is not yet in Lean.

*Proof.* The transcendence degree of $F$ over $k$ is finite, so the transcendence degree of $E$ over $k$ is finite. Let $x = (x_1, \dots, x_r)$ be a transcendence basis of $E$ over $k$, and let $z = (z_1, \dots, z_m)$ be a transcendence basis of $F$ over $E$. Then $(x, z)$ is a transcendence basis of $F$ over $k$. The field $F$ is finitely generated and algebraic over $k(x, z)$, so $n = [F : k(x, z)]$ is finite.

Let $e_1, \dots, e_l \in E$ be linearly independent over $k(x)$. We show that they are linearly independent over $k(x, z)$. Let $\sum_i\varphi_ie_i = 0$ with $\varphi_i \in k(x, z)$. We multiply by a common denominator and assume that $\varphi_i \in k(x)[z]$. Write $\varphi_i = \sum_\alpha\varphi_{i,\alpha}z^\alpha$, where $\alpha$ runs over a finite set of exponents in $\mathbb{N}^m$ and $\varphi_{i,\alpha} \in k(x)$. Then
$$0 = \sum_\alpha\Big(\sum_i\varphi_{i,\alpha}e_i\Big)z^\alpha.$$
The inner sums lie in $E$, and the monomials $z^\alpha$ are linearly independent over $E$, because $z$ is algebraically independent over $E$. So $\sum_i\varphi_{i,\alpha}e_i = 0$ for each $\alpha$, and then $\varphi_{i,\alpha} = 0$ for all $i$ and $\alpha$, because the $e_i$ are linearly independent over $k(x)$. So each $\varphi_i$ is $0$.

So $e_1, \dots, e_l$ are $l$ elements of $F$ that are linearly independent over $k(x, z)$, and $l \le n$. Hence $[E : k(x)] \le n$. So $E$ is a finite extension of $k(x)$, and $E$ is generated over $k$ by $x_1, \dots, x_r$ and a basis of $E$ over $k(x)$. The restriction of $\nu$ to $E$ is trivial on $k$. $\square$

### States and monomials

**Definition 10.2.3 (states, monomials, later states).** Let $(F, \nu)$ be a valued function field over $k$.

1. A local ring $A$ is *essentially of finite type* over $k$ if $A = B_{\mathfrak{q}}$ for a finitely generated $k$-algebra $B$ and a prime ideal $\mathfrak{q}$ of $B$. A local domain $A \subseteq F$ with maximal ideal $\mathfrak{m}_A$ is *dominated* by $\nu$ if $A \subseteq \mathcal{O}_F$ and $\mathfrak{m}_F \cap A = \mathfrak{m}_A$.
2. A *state* of $F$ is a pair $(A, D)$. Here $A \subseteq F$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$, and $D = \{x_1, \dots, x_r\}$ is a subset of a regular system of parameters of $A$. The set $D$ can be empty.
3. A *monomial* of $(A, D)$ is an element $vx_1^{a_1}\cdots x_r^{a_r}$ of $F^\times$ with $v \in A^\times$ and $(a_1, \dots, a_r) \in \mathbb{Z}^r$.
4. For $a, b \in F^\times$, $a$ *divides* $b$ in $A$, written $a \mid b$, if $b/a \in A$. A set $\Sigma \subseteq F^\times$ is *totally ordered by divisibility* in $A$ if $a \mid b$ or $b \mid a$ in $A$ for all $a, b \in \Sigma$. Two elements $a, b$ are *comparable* in $A$ if $a \mid b$ or $b \mid a$.
5. A state $(A', D')$ is *later* than a state $(A, D)$ if $A \subseteq A'$ and each element of $D$ is a monomial of $(A', D')$.

This is Definition 3.45.2.

Status: definitions of this project, in the form of Section 3.45.

This statement is not yet in Lean.

Three remarks on the definition. First, the exponents of a monomial can be negative, so a monomial need not lie in $A$. Second, the elements of a regular system of parameters are not $0$, because they generate the maximal ideal of a ring of dimension equal to their number (Section 10.5). So the elements of $D$ are nonzero, and the monomials are well defined elements of $F^\times$. Third, "dominated" asks two things. The ring lies in the valuation ring, and an element of $A$ has a positive value exactly when it lies in the maximal ideal of $A$.

### The rules (U), (C) and (D)

**Lemma 10.2.4 (the rules (U), (C) and (D)).** Let $(F, \nu)$ be a valued function field over $k$, and let $(A, D)$ be a state of $F$.

1. (U) If $x \in A$ and $\nu(x) = 0$, then $x \in A^\times$.
2. (C) Let $a, b \in F^\times$ be comparable in $A$, with $\nu(a) \le \nu(b)$. Then $a \mid b$ in $A$. In particular, if $x \in F^\times$ has $\nu(x) \ge 0$ and $x$ and $1$ are comparable in $A$, then $x \in A$.
3. (D) Let $A'$ be a local domain with $A \subseteq A' \subseteq F$, dominated by $\nu$. Then $A^\times \subseteq A'^\times$. If $(A', D')$ is a state and each element of $D$ is a monomial of $(A', D')$, then each monomial of $(A, D)$ is a monomial of $(A', D')$.
4. Products and quotients of monomials of $(A, D)$ are monomials of $(A, D)$.
5. If $(A', D')$ is later than $(A, D)$ and $(A'', D'')$ is later than $(A', D')$, then $(A'', D'')$ is later than $(A, D)$.
6. Each unit of $A$ has the value $0$, and each element of $A$ has a value at least $0$.

This is the list of rules after Definition 3.45.2.

Status: elementary.

Lean: parts of Lemma 10.2.4 are in Lean. Part 1 is `Singularity.IsState.isUnit_of_valuation_eq_one` (PR #683). Part 2 is `Singularity.T9Rules.isState_dividesIn_of_valuation_le`, and its second claim is `Singularity.IsState.mem_of_dividesIn` (PRs #683 and #717). Part 3 is in Lean for a ring map $E \to F$: `Singularity.T9Rules.inv_mem_map` and `Singularity.IsMonomial.map` (PR #717). Part 4 is `Singularity.IsMonomial.mul` and `Singularity.IsMonomial.div`, when the elements of $D$ are nonzero (PR #717). The second claim of part 6 is `Singularity.IsState.mem` (PR #683). Part 5 and the first claim of part 6 are not in Lean as separate statements.

*Proof.* (6) An element $x \in A$ lies in $\mathcal{O}_F$, so $\nu(x) \ge 0$. If $x \in A^\times$, then also $x^{-1} \in A \subseteq \mathcal{O}_F$, so $\nu(x^{-1}) = -\nu(x) \ge 0$, and $\nu(x) = 0$.

(1) Let $x \in A$ with $\nu(x) = 0$. Then $x \notin \mathfrak{m}_F$, so $x \notin \mathfrak{m}_F \cap A = \mathfrak{m}_A$. In a local ring each element outside the maximal ideal is a unit. So $x \in A^\times$.

(2) If $a \mid b$, there is nothing to prove. Let $b \mid a$, that is, $a/b \in A$. By part 6, $\nu(a/b) \ge 0$. By hypothesis $\nu(a/b) = \nu(a) - \nu(b) \le 0$. So $\nu(a/b) = 0$, and $a/b$ is a unit of $A$ by part 1. Then $b/a = (a/b)^{-1} \in A$, and $a \mid b$. For the last claim apply this to $a = 1$ and $b = x$.

(3) Let $v \in A^\times$. Then $\nu(v) = 0$ by part 6. Also $v \in A'$, and $A'$ is dominated by $\nu$. So $v \notin \mathfrak{m}_F \cap A' = \mathfrak{m}_{A'}$, and $v$ is a unit of $A'$. Now let $vx_1^{a_1}\cdots x_r^{a_r}$ be a monomial of $(A, D)$, and let each $x_j$ be a monomial $v_jy^{b_j}$ of $(A', D')$, where $y$ is the list of the elements of $D'$ and $b_j$ is a vector of integers. Then
$$vx_1^{a_1}\cdots x_r^{a_r} = \Big(v\prod_jv_j^{a_j}\Big)\,y^{\sum_ja_jb_j},$$
and the first factor is a unit of $A'$. So it is a monomial of $(A', D')$.

(4) If $vx^a$ and $wx^b$ are monomials, then $(vx^a)(wx^b) = (vw)x^{a + b}$ and $(vx^a)/(wx^b) = (vw^{-1})x^{a - b}$, and $vw$ and $vw^{-1}$ are units of $A$.

(5) We have $A \subseteq A' \subseteq A''$. Each element of $D$ is a monomial of $(A', D')$. The ring $A''$ is dominated by $\nu$, and each element of $D'$ is a monomial of $(A'', D'')$. By part 3, applied to the state $(A', D')$ and the ring $A''$, each monomial of $(A', D')$ is a monomial of $(A'', D'')$. So each element of $D$ is a monomial of $(A'', D'')$. $\square$

Rule (C) is the form in which the values control divisibility. Values alone never give divisibility: two monomials with the same value need not divide each other (Exercise 3). But if two elements are already known to be comparable, then the values say which one divides the other. The proof of Theorem 10.1.1 always first makes the elements comparable, by M($E$), and then reads the direction of the divisibility from the values.

### The property M

**Definition 10.2.5 (the property M).** Let $(F, \nu)$ be a valued function field over $k$. The statement M($F$) is: $F$ has a state, and for each state $(A_0, D_0)$ of $F$ and each finite set $\Sigma \subseteq F^\times$ there is a state $(A, D)$ later than $(A_0, D_0)$ such that each element of $\Sigma$ is a monomial of $(A, D)$ and $\Sigma$ is totally ordered by divisibility in $A$.

This is Definition 3.45.3.

Status: a definition of this project, in the form of Section 3.45.

Lean: the property is `Singularity.HasPropertyM` in the module `Singularity.Valuation.PropertyM`, and a state is `Singularity.IsState`.

An isomorphism of valued fields over $k$ maps states to states, monomials to monomials and later states to later states. So M is invariant under such isomorphisms.

M is stronger than local uniformization. If M($F$) holds, then for each finite set $Z \subseteq \mathcal{O}_F$ there is a state $(A, D)$ with $Z \subseteq A$ (Lemma 3.45.6). Indeed, apply M to a state $(A_0, D_0)$ and to the set $\Sigma = (Z \setminus \{0\}) \cup \{1\}$. In the new state $(A, D)$ each element $z \in \Sigma$ is comparable with $1$, and $\nu(z) \ge 0$, so $z \in A$ by rule (C). Lemma 3.45.6 then passes from the local ring $A$ to an affine model.

**Example 10.2.6 (the field of rational functions in one variable).** Let $K = k(u)$ with the $u$-adic valuation, so $\nu(u) = 1$ and $\nu$ is trivial on $k$. Then M($K$) holds.

Compare Example 3.45.13 and Remark 3.58.10.

Status: elementary.

This statement is not yet in Lean.

*Proof.* The valuation ring of $\nu$ is $\mathcal{O} = k[u]_{(u)}$. It is a discrete valuation ring, so it is a regular local ring of dimension one with the regular system of parameters $\{u\}$. It is essentially of finite type over $k$, its fraction field is $K$, and it is dominated by $\nu$, because it is the valuation ring. So $(\mathcal{O}, \{u\})$ is a state of $K$. Let $(A_0, D_0)$ be any state of $K$, and let $\Sigma \subseteq K^\times$ be finite. Then $A_0 \subseteq \mathcal{O}$, because $\nu$ dominates $A_0$. Each nonzero element $f$ of $K$ is $f = vu^{\nu(f)}$ with $v \in \mathcal{O}^\times$. So each element of $D_0$ and of $\Sigma$ is a monomial of $(\mathcal{O}, \{u\})$, and $(\mathcal{O}, \{u\})$ is later than $(A_0, D_0)$. For $vu^a$ and $wu^b$ with $a \le b$, the quotient $wu^b/(vu^a) = wv^{-1}u^{b - a}$ lies in $\mathcal{O}$. So $\Sigma$ is totally ordered by divisibility. $\square$

The example uses one special feature: the valuation ring itself is a state. For a valuation of rank one with a value group that is not discrete, the valuation ring is not Noetherian, and no state is the valuation ring. Then M is a real condition. Volume 5, Section 4.5 and Theorem 3.47.2 give M for the monomial fields $k(u_1, \dots, u_m)$ with values that are linearly independent over $\mathbb{Q}$. Section 10.7 uses this case.

### Exercises

1. Let $K = k(u)$ with the $u$-adic valuation, and let $A = k[u]_{(u - 1)}$. Show that $A$ is a regular local ring, essentially of finite type over $k$, with fraction field $K$, and that $\nu(u - 1) = 0$ while $u - 1$ is not a unit of $A$. Which condition of a state fails, and which rule fails with it? Hint: $1/u \in A$.
2. Let $(A, D)$ be a state with $D = \{x_1, \dots, x_r\}$. Show that a monomial $vx^a$ lies in $A$ if and only if $a_i \ge 0$ for each $i$. Hint: a regular local ring is a unique factorization domain [Mat, Section 20], each $x_i$ is a prime element, because $A/(x_i)$ is regular, and $x_i$ and $x_j$ are not associates for $i \ne j$.
3. Let $A = k[x_1, x_2]_{(x_1, x_2)}$, and let $\nu$ be the monomial valuation of $k(x_1, x_2)$ with $\nu(x_1) = \nu(x_2) = 1$. Show that $(A, \{x_1, x_2\})$ is a state, that $x_1$ and $x_2$ are monomials with the same value, and that neither divides the other in $A$. Explain why Step 5 of the proof of Theorem 10.1.1 puts the products $ab'$ and $a'b$ into the set $Z$.
4. Show that the relation "later than" is reflexive. Is it antisymmetric? Hint: compare $(A, \{x_1, x_2\})$ and $(A, \{(1 + x_1)x_1, x_2\})$ in Exercise 3.

### What this section does not prove

- It does not prove Lemma 3.45.6 (M gives local uniformization). We quote it.
- It proves M only for $k(u)$ with the $u$-adic valuation. For other fields M is an input from other sections.

### Status

- Definitions 10.2.1, 10.2.3 and 10.2.5 are the definitions of Section 3.45. Lemmas 10.2.2 and 10.2.4 and Example 10.2.6 are elementary, and we prove them in full.
- The property M and the states are in Lean as definitions (`Singularity.HasPropertyM`, `Singularity.IsState`). Most parts of Lemma 10.2.4 are in Lean (PRs #683 and #717), as the Lean line after it says. Lemma 10.2.2 and Example 10.2.6 are not in Lean.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. The property M is modelled on their notion of monomialization.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hölder's theorem.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: in Exercise 2, a regular local ring is a unique factorization domain.
