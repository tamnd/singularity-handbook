---
title: States and the property M
nodes: []
sources: [KK09, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## States and the property M

This section defines the property M of a valued function field and proves that M gives local uniformization (Lemma 8.3.6). The definitions are Definitions 3.45.1 to 3.45.3, and Lemma 8.3.6 is Lemma 3.45.6. The property M is the form of monomialization that the completion principle of Section 8.4 carries from a dense subfield to the whole field.

The section uses Volume 3, Definition 4.1.1 (local uniformization) and Proposition 4.1.6 (its affine form). The examples use Lemma 3.43.2 (the dimension formula (D1)). No other section of this chapter is used.

### Setting

In this section $k$ is a field. We do not fix its characteristic, and we do not ask that $k$ be perfect. A *local ring* is a commutative Noetherian ring with exactly one maximal ideal. For a local ring $A$ we write $\mathfrak{m}_A$ for its maximal ideal and $A^\times$ for its units.

**Definition 8.3.1 (valued function field).**

1. A *valued function field* over $k$ is a pair $(F, \nu)$. Here $F$ is a finitely generated field extension of $k$, and $\nu$ is a valuation of $F$ with $\nu(c) = 0$ for each $c \in k^\times$. We write $\mathcal{O}_F$, $\mathfrak{m}_F$, $\kappa_F$ and $\Gamma_F$ for the valuation ring, its maximal ideal, the residue field and the value group.
2. It has *rank one* if $\Gamma_F$ is a nonzero subgroup of $(\mathbb{R}, +)$.
3. Let $E$ be a subfield of $F$ with $k \subseteq E$. Then $(E, \nu)$, with the restriction of $\nu$, is a valued function field over $k$ (Lemma 8.3.2).
4. $F$ is *separably generated* over a subfield $E \supseteq k$ if there are $y_1, \dots, y_s \in F$, algebraically independent over $E$, such that $F$ is a finite separable extension of $E(y_1, \dots, y_s)$. The case $s = 0$ is allowed.

This statement is not in Lean.

In part 2 we take the values in $\mathbb{R}$. A valuation whose value group is archimedean and not zero has an embedding of the value group in $\mathbb{R}$, by the theorem of Hölder, and we fix one.

**Lemma 8.3.2 (intermediate fields).** Let $F$ be a finitely generated field extension of $k$, and let $E$ be a field with $k \subseteq E \subseteq F$. Then $E$ is finitely generated over $k$.

Status: known. We give the proof.

This statement is not in Lean.

*Proof.* Let $x = (x_1, \dots, x_r)$ be a transcendence basis of $E/k$, and let $z = (z_1, \dots, z_q)$ be a transcendence basis of $F/E$. Then $(x, z)$ is a transcendence basis of $F/k$, and $F$ is finite over $k(x, z)$, because $F$ is finitely generated and algebraic over $k(x, z)$. Let $e_1, \dots, e_l \in E$ be linearly independent over $k(x)$. We show that they are linearly independent over $k(x, z)$. Let $\sum_i\varphi_ie_i = 0$ with $\varphi_i \in k(x, z)$. After we multiply by a common denominator, we may take $\varphi_i \in k(x)[z]$. Write $\varphi_i = \sum_\mu\varphi_{i,\mu}z^\mu$ with $\varphi_{i,\mu} \in k(x)$, a finite sum over the monomials $z^\mu$. Then $\sum_\mu\bigl(\sum_i\varphi_{i,\mu}e_i\bigr)z^\mu = 0$. The coefficients $\sum_i\varphi_{i,\mu}e_i$ lie in $E$, and $z$ is algebraically independent over $E$. So each coefficient is $0$, and then each $\varphi_{i,\mu}$ is $0$. So $\varphi_i = 0$ for each $i$. The elements $e_i$ lie in $F$, so $l \le [F : k(x, z)]$. Thus $[E : k(x)] \le [F : k(x, z)]$ is finite, and $E$ is finitely generated over $k$. $\square$

### States and later states

**Definition 8.3.3 (states, monomials, later states).** Let $(F, \nu)$ be a valued function field over $k$.

1. A local ring $A$ is *essentially of finite type* over $k$ if $A = B_{\mathfrak{q}}$ for a finitely generated $k$-algebra $B$ and a prime ideal $\mathfrak{q}$ of $B$. A local domain $A \subseteq F$ is *dominated* by $\nu$ if $A \subseteq \mathcal{O}_F$ and $\mathfrak{m}_F \cap A = \mathfrak{m}_A$.
2. A *state* of $F$ is a pair $(A, D)$. Here $A \subseteq F$ is a regular local ring, essentially of finite type over $k$, with the fraction field $F$ and dominated by $\nu$. The set $D = \{u_1, \dots, u_r\}$ is a part of a regular system of parameters of $A$. The set $D$ can be empty.
3. A *monomial* of $(A, D)$ is an element $v\,u_1^{a_1} \cdots u_r^{a_r}$ of $F^\times$ with $v \in A^\times$ and $(a_1, \dots, a_r) \in \mathbb{Z}^r$. The exponents can be negative, so a monomial need not lie in $A$.
4. Let $a, b \in F^\times$. Then $a$ *divides* $b$ in $A$, written $a \mid b$, if $b/a \in A$. A set $\Sigma \subseteq F^\times$ is *totally ordered by divisibility* in $A$ if $a \mid b$ or $b \mid a$ in $A$ for all $a, b \in \Sigma$.
5. A state $(A', D')$ is *later* than a state $(A, D)$ if $A \subseteq A'$ and each element of $D$ is a monomial of $(A', D')$.

Lean: `Singularity.IsState`, `Singularity.IsMonomial`, `Singularity.IsLaterState`, `Singularity.DividesIn` and `Singularity.IsTotallyOrderedByDivisibility` (with a valuation subring $V$ of $F$ in place of $\nu$; domination means $A \subseteq V$ and each element of $A$ that is not a unit of $A$ has a value less than $1$ in the multiplicative notation)

A product and a quotient of two monomials of $(A, D)$ are monomials of $(A, D)$, because $A^\times$ is a group. The elements of a regular system of parameters of a regular local ring are pairwise distinct and are not units, and a regular local ring is a domain. So a monomial is not $0$.

**Lemma 8.3.4 (three rules).** Let $(A, D)$ be a state of $F$.

1. (U) If $a \in A$ and $\nu(a) = 0$, then $a \in A^\times$.
2. (C) Let $a, b \in F^\times$ with $a \mid b$ or $b \mid a$ in $A$, and with $\nu(a) \le \nu(b)$. Then $a \mid b$ in $A$. In particular, if $a \in F^\times$ has $\nu(a) \ge 0$, and $a$ and $1$ are comparable for divisibility in $A$, then $a \in A$.
3. (D) Let $(A', D')$ be a state with $A \subseteq A'$. Then $A^\times \subseteq A'^\times$. If each element of $D$ is a monomial of $(A', D')$, then each monomial of $(A, D)$ is a monomial of $(A', D')$.

Status: elementary. We give the proof.

Lean: `Singularity.IsState.isUnit_of_valuation_eq_one` (rule (U)) and `Singularity.IsState.mem_of_dividesIn` (rule (C) in the special case $b = 1$), in `Singularity/Valuation/PropertyMLocalUniformization.lean` (tamnd/singularity-lean#683). The general rule (C) and rule (D) are not in Lean.

*Proof.* (U) We have $a \notin \mathfrak{m}_F$, because $\nu(a) = 0$. So $a \notin \mathfrak{m}_F \cap A = \mathfrak{m}_A$, and $a$ is a unit of the local ring $A$.

(C) If $a \mid b$, there is nothing to prove. Let $b \mid a$. Then $a/b \in A \subseteq \mathcal{O}_F$, so $\nu(a/b) \ge 0$. Also $\nu(a/b) = \nu(a) - \nu(b) \le 0$. So $\nu(a/b) = 0$, and $a/b$ is a unit of $A$ by (U). So $b/a \in A$, and $a \mid b$. For the second claim take $1$ and $a$ in place of $a$ and $b$: $\nu(1) = 0 \le \nu(a)$, so $1 \mid a$, that is, $a \in A$.

(D) A unit $v$ of $A$ has $\nu(v) = 0$, because $v$ and $v^{-1}$ lie in $A \subseteq \mathcal{O}_F$. So $v$ is a unit of $A'$ by (U) for $A'$. A monomial of $(A, D)$ is a unit of $A$ times a product of powers of the elements of $D$. Each factor is a monomial of $(A', D')$, so the product is one. $\square$

### The property M

**Definition 8.3.5 (the property M).** Let $(F, \nu)$ be a valued function field over $k$. The statement M($F$) is this: $F$ has a state, and for each state $(A_0, D_0)$ of $F$ and each finite set $\Sigma \subseteq F^\times$ there is a state $(A, D)$ later than $(A_0, D_0)$ such that each element of $\Sigma$ is a monomial of $(A, D)$ and $\Sigma$ is totally ordered by divisibility in $A$.

Lean: `Singularity.HasPropertyM`

Let $\varphi \colon F \to F'$ be an isomorphism over $k$ of valued function fields, with $\nu' \circ \varphi = \nu$. Then $\varphi$ maps states to states, monomials to monomials and later states to later states. So M($F$) holds if and only if M($F'$) holds.

The next lemma is the last step of the proof of Theorem 8.1.2. An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $B \subseteq F$ with the fraction field $F$. Local uniformization of $\nu$ is Volume 3, Definition 4.1.1. By Volume 3, Proposition 4.1.6, it holds if and only if for each finite set $Z \subseteq \mathcal{O}_F$ there is an affine model $B'$ with $Z \subseteq B' \subseteq \mathcal{O}_F$ such that the local ring $B'_{\mathfrak{m}_F \cap B'}$ is regular.

**Lemma 8.3.6 (M gives local uniformization).** Let $(F, \nu)$ be a valued function field over $k$, and assume that M($F$) holds. Then for each finite set $Z \subseteq \mathcal{O}_F$ there is an affine model $B'$ of $F/k$ with $Z \subseteq B' \subseteq \mathcal{O}_F$ such that $B'_{\mathfrak{m}_F \cap B'}$ is regular. So $\nu$ has local uniformization.

Status: elementary. It is Lemma 3.45.6. We give the proof. The Lean proof is complete.

Lean: `Singularity.hasLocalUniformization_of_hasPropertyM` (the conclusion is `Singularity.HasLocalUniformization`, the affine form of Volume 3, Proposition 4.1.6)

*Proof.* Let $Z \subseteq \mathcal{O}_F$ be finite, and let $\Sigma = \{1\} \cup \{z \in Z : z \ne 0\}$. This is a finite subset of $F^\times$. By M($F$) the field $F$ has a state $(A_0, D_0)$, and there is a later state $(A, D)$ such that $\Sigma$ is totally ordered by divisibility in $A$.

Step 1: $Z \subseteq A$. The element $0$ lies in $A$. Let $z \in Z$ with $z \ne 0$. Then $z$ and $1$ lie in $\Sigma$, so $1 \mid z$ or $z \mid 1$ in $A$. In the first case $z = z/1 \in A$. In the second case $1/z \in A$. We have $\nu(z) \ge 0$, because $z \in \mathcal{O}_F$, and $\nu(1/z) \ge 0$, because $1/z \in A \subseteq \mathcal{O}_F$. So $\nu(1/z) = 0$. By rule (U), $1/z$ is a unit of $A$, so $z \in A$. This is rule (C) for $a = 1$ and $b = z$.

Step 2: a finitely generated algebra $B$ with $A = B_{\mathfrak{q}}$ and $B \subseteq A$. The ring $A$ is essentially of finite type, so $A = C_{\mathfrak{p}}$ for a finitely generated $k$-algebra $C$ and a prime ideal $\mathfrak{p}$ of $C$. Let $B$ be the image of $C$ in $A$, and let $\mathfrak{q} = \mathfrak{m}_A \cap B$. Then $B$ is a finitely generated $k$-algebra, and $B \subseteq A$. The image of $C \setminus \mathfrak{p}$ in $A$ consists of units, so it lies in $B \setminus \mathfrak{q}$. Each element of $A$ is the image of $c/s$ with $c \in C$ and $s \in C \setminus \mathfrak{p}$, so it lies in $B_{\mathfrak{q}}$. Each element of $B \setminus \mathfrak{q}$ is a unit of $A$. So $A = B_{\mathfrak{q}}$. The fraction field of $B$ is the fraction field $F$ of $A$. Since $\nu$ dominates $A$, we have $\mathfrak{q} = \mathfrak{m}_A \cap B = \mathfrak{m}_F \cap B$.

Step 3: the model. Let $B' = B[Z]$, the $k$-algebra generated by $B$ and $Z$. It is finitely generated over $k$. By Step 1, $B \subseteq B' \subseteq A \subseteq \mathcal{O}_F$, so the fraction field of $B'$ is $F$, and $B'$ is an affine model with $Z \subseteq B' \subseteq \mathcal{O}_F$. Let $\mathfrak{q}' = \mathfrak{m}_F \cap B'$. Then $\mathfrak{q}' \cap B = \mathfrak{q}$, so each element of $B \setminus \mathfrak{q}$ lies in $B' \setminus \mathfrak{q}'$, and $A = B_{\mathfrak{q}} \subseteq B'_{\mathfrak{q}'}$. Conversely, let $b \in B' \setminus \mathfrak{q}'$. Then $b \in A$, and $\nu(b) = 0$, because $b \in \mathcal{O}_F$ and $b \notin \mathfrak{m}_F$. By rule (U), $b$ is a unit of $A$. So $B'_{\mathfrak{q}'} \subseteq A$. Thus $B'_{\mathfrak{q}'} = A$, and this ring is regular.

The last claim is Volume 3, Proposition 4.1.6. $\square$

The proof uses only one state $(A, D)$, and it does not use the set $D$. It uses the order by divisibility only for the pairs $(1, z)$. So it needs much less than M($F$). The full property M is needed for the induction in the completion principle of Section 8.4.

### Examples

**Example 8.3.7 (the rational function field in one variable).** Let $F = k(u)$ with $\nu = \operatorname{ord}_u$. We show M($F$).

Let $(A, D)$ be a state of $F$. By Lemma 3.43.2 (D1), $\dim A \le \operatorname{trdeg}_kF = 1$. If $\dim A = 0$, then $A$ is a field with the fraction field $F$, so $A = F$, and $u^{-1} \in A \subseteq \mathcal{O}_F$. This is false. So $\dim A = 1$, and $A$ is a regular local ring of dimension $1$, that is, a discrete valuation ring. Let $a \in \mathcal{O}_F$ with $a \notin A$. Then $a^{-1} \in \mathfrak{m}_A$, because $A$ is a valuation ring of $F$. So $a^{-1} \in \mathfrak{m}_F$, and $\nu(a) < 0$. This is false. So $A = \mathcal{O}_F = k[u]_{(u)}$. The set $D$ is empty or $D = \{\pi\}$ for a generator $\pi$ of $\mathfrak{m}_A$. Then $\pi/u$ is a unit of $A$.

The state $(\mathcal{O}_F, \{u\})$ is later than each state $(A_0, D_0)$: we have $A_0 = \mathcal{O}_F$, and an element $\pi$ of $D_0$ is $(\pi/u)\,u$, a monomial. Each $a \in F^\times$ is $(a/u^{\nu(a)})\,u^{\nu(a)}$, and $a/u^{\nu(a)}$ has the value $0$, so it is a unit of $\mathcal{O}_F$. So each element of $F^\times$ is a monomial of $(\mathcal{O}_F, \{u\})$. For $a, b \in F^\times$ with $\nu(a) \le \nu(b)$ we have $b/a \in \mathcal{O}_F$, so $a \mid b$. Thus each finite set is totally ordered by divisibility, and M($F$) holds.

This statement is not in Lean.

**Example 8.3.8 (a chart of a blowing up).** Let $F = k(u_1, u_2)$, and let $\nu$ be the monomial valuation with $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt2$: the value of a nonzero polynomial $\sum c_{ij}u_1^iu_2^j$ is the least $i + j\sqrt2$ with $c_{ij} \ne 0$. Let $A_0 = k[u_1, u_2]_{(u_1, u_2)}$ and $D_0 = \{u_1, u_2\}$. Each polynomial with a nonzero constant term has the value $0$, and each polynomial in $(u_1, u_2)$ has a positive value. So $\nu$ dominates $A_0$, and $(A_0, D_0)$ is a state.

Let $\Sigma = \{u_1, u_2\}$. In $A_0$ neither $u_2/u_1$ nor $u_1/u_2$ lies in $A_0$. So $\Sigma$ is not totally ordered by divisibility in $A_0$. Let $w = u_2/u_1$. Then $\nu(w) = \sqrt2 - 1 > 0$. The elements $u_1$ and $w$ are algebraically independent over $k$, and $F = k(u_1, w)$. Let $A = k[u_1, w]_{(u_1, w)}$ and $D = \{u_1, w\}$. The valuation $\nu$ is the monomial valuation in $u_1, w$ with the values $1$ and $\sqrt2 - 1$, so $\nu$ dominates $A$ as before, and $(A, D)$ is a state. We have $A_0 \subseteq A$, because $u_2 = u_1w \in A$. The element $u_1$ is in $D$, and $u_2 = u_1w$ is a monomial of $(A, D)$. So $(A, D)$ is later than $(A_0, D_0)$. Both elements of $\Sigma$ are monomials of $(A, D)$, and $u_2/u_1 = w \in A$. So $u_1 \mid u_2$ in $A$, and $(A, D)$ is a state of M for $\Sigma$.

In $A$ the elements $u_1$ and $w$ are again not comparable. A new chart with $u_1 = w\,w_1$ treats them, because $\nu(w) < \nu(u_1)$. Repeated charts follow the Euclidean algorithm for the values $1$ and $\sqrt2$, and this algorithm does not stop, because $\sqrt2$ is irrational. The property M asks only for a finite set at a time. For this field M($F$) holds by Theorem 3.48.7.

This statement is not in Lean.

### Exercises

1. Show that "later than" is transitive: if $(A_2, D_2)$ is later than $(A_1, D_1)$, and $(A_1, D_1)$ is later than $(A_0, D_0)$, then $(A_2, D_2)$ is later than $(A_0, D_0)$. Hint: rule (D).
2. Let $(A, D)$ be a state and let $\Sigma \subseteq F^\times$ be totally ordered by divisibility in $A$. Show that for $a, b \in \Sigma$ we have $a \mid b$ in $A$ if and only if $\nu(a) \le \nu(b)$. Hint: rule (C) in one direction, and $A \subseteq \mathcal{O}_F$ in the other.
3. In Example 8.3.8, write down the state of the chart $u_1 = w\,w_1$, and show that it is later than $(A, D)$ and that $w \mid u_1$ in it. Hint: $\nu(w_1) = 1 - (\sqrt2 - 1) = 2 - \sqrt2 > 0$.
4. Let $(A, D)$ be a state of $F$. Show that $\dim A + \operatorname{trdeg}_k\kappa_A = \operatorname{trdeg}_kF$, and that $\kappa_A$ is a subfield of $\kappa_F$. Hint: Lemma 3.43.2 (D1), and domination.
5. Let $\nu$ be the trivial valuation of $F$. Show that $(F, \varnothing)$ is a state and that M($F$) holds. Hint: $F = B_{(0)}$ for an affine model $B$, and each nonzero element of $F$ is a unit of $F$.
6. Show that Lemma 8.3.6 gives Volume 3, Definition 4.1.1, for each model on which $\nu$ has a center. Hint: read the proof of Volume 3, Proposition 4.1.6.

### What this section does not prove

- It does not prove M for any field of positive dimension except the two small examples. M for the rational field $k(x, z)$ is Section 8.8, and M for $F$ is the completion principle of Section 8.4.
- It does not prove the converse of Lemma 8.3.6. We do not know if local uniformization gives M in general.

### Status

- Definitions 8.3.1, 8.3.3 and 8.3.5 are the definitions of Section 3.45. Definitions 8.3.3 and 8.3.5 are in Lean.
- Lemma 8.3.6 is Lemma 3.45.6. It is proved in Lean as `Singularity.hasLocalUniformization_of_hasPropertyM` in `Singularity/Valuation/PropertyMLocalUniformization.lean` (tamnd/singularity-lean#683), with only the standard axioms `propext`, `Classical.choice` and `Quot.sound`. This is Level 1 of the Lean milestone for Target T4 (tamnd/singularity-lean#676). Section 8.10 gives the state of the other levels. On main before tamnd/singularity-lean#PRNUM, the docstring of `Singularity.LocalUniformizationCompleteFirstLevel` still says that the statement is not in Lean. That docstring is older than #683. Pull request #PRNUM rewrites it, and it proves the statement (Theorem 8.10.4).
- Lemmas 8.3.2 and 8.3.4 and the examples are elementary. Part 1 of Lemma 8.3.4 and part 2 in the special case $b = 1$ are in Lean (tamnd/singularity-lean#683).
- A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) checked each proof of this section and found no false step. It replaced an old Lean name of Lemma 8.3.6 by the name of tamnd/singularity-lean#683. No outside expert has read this section.

### Notes and references

The property M is a form of the monomialization of Knaf and Kuhlmann [KK09]. Section 3.45 says that each step of the completion principle of Section 8.4 is in [KK09], where the base field carries an Abhyankar valuation.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: the notion of monomialization, as background.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter I, Theorem 1.8A, through Lemma 3.43.2 in Example 8.3.7.
