---
title: The completion principle
nodes: []
sources: [KK09, Kuh-book, Stacks, EGA4, Mat, Eis95]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The completion principle

This section reports the forty-fifth research result. It shows that a property of monomialization, the property M of Definition 3.45.3, goes up from a subfield $E$ of a valued function field $F$ of rank one to $F$ itself, if $E$ is dense in $F$ and $F$ is separably generated over $E$ (Theorem 3.45.12). The proof has two steps. A dense purely transcendental extension keeps M (Proposition 3.45.10). A dense finite separable extension lies in the henselization (Lemma 3.45.11), and M goes up to a finite extension inside the henselization (Lemma 3.45.8). Each step of the proof is in the paper [KK09] of Knaf and Kuhlmann, and we did not find there the statement with M($E$) for a general base $E$. The section does not prove local uniformization in characteristic $p$ and transcendence degree 4 or more. That problem stays open.

### The idea

Local uniformization asks for a regular local ring that contains a given finite set of functions. Monomialization asks for more. In a suitable regular local ring, each function of the finite set must be a unit times a monomial in some regular parameters, and the functions must be totally ordered by divisibility. We call this property M. The question of this section is when M goes up from a subfield $E$ to a larger field $F$.

The answer uses density. The subfield $E$ is dense in $F$ if each element of $F$ is a limit of elements of $E$ for the valuation. Then $E$ and $F$ have the same values and the same residues, so a function of $F$ is near a function of $E$. Take first $F = E(y)$ with one transcendental element $y$. Choose $c \in E$ very near $y$, and an element $\mu \in E$ of positive value, and write $y = c + \mu t$. For a polynomial $g$ over $E$, the Taylor formula gives $g(y) = g(c) + (\text{terms with the factor } t)$, and all the coefficients are in $E$. If $c$ is near enough to $y$, then $g(c)$ has the smallest value among the coefficients. If the coefficients are monomials in a regular local ring $R_E$ of $E$ and are totally ordered, then $g(y)$ is $g(c)$ times a unit in the ring $R_E[t]$, localized. So M goes up from $E$ to $E(y)$.

Next take a finite separable extension $F$ of $E$ in which $E$ is dense. By Krasner's lemma, each element of $F$ is in the henselization $E^h$, because it is nearer to an element of $E$ than to its conjugates. The henselization does not change a regular local ring: the integral closure of a regular local ring $S$ of $E$ in a finite extension inside $E^h$, localized at the center, is again regular with the same regular parameters. So the monomials of $S$ stay monomials, and M goes up.

Separability enters only through Krasner's lemma. The example of F. K. Schmidt (Example 3.45.14) shows that a dense purely inseparable extension is never inside the henselization, so this proof does not apply to it.

### Setting and definitions

In this section $k$ is a field. We do not fix its characteristic, and we do not assume that $k$ is perfect. The handbook has no definition of the notions below yet, so we give them in full.

**Definition 3.45.1 (valued function field, rank one, separably generated).**

1. A *valued function field* over $k$ is a pair $(F, \nu)$, where $F$ is a finitely generated field extension of $k$ and $\nu$ is a valuation of $F$ (Volume 3, Definition 1.1.2) with $\nu(c) = 0$ for each $c \in k^\times$. We write $\mathcal{O}_F$ for the valuation ring, $\mathfrak{m}_F$ for its maximal ideal, $\kappa_F$ for the residue field, and $\Gamma_F = \nu(F^\times)$ for the value group. We put $\nu(0) = \infty$.
2. The valued function field has *rank one* if $\Gamma_F \ne 0$ and $\Gamma_F$ is archimedean (Volume 3, Lemma 1.2.6). By Hölder's theorem an archimedean ordered group is isomorphic to a subgroup of $(\mathbb{R}, +)$ [Kuh-book]. We fix such an isomorphism, so the values are real numbers.
3. Let $E$ be a field with $k \subseteq E \subseteq F$. Then $(E, \nu|_E)$ is a valued function field over $k$. We write $\nu$ for $\nu|_E$.
4. $F$ is *separably generated* over $E$ if there are $y_1, \dots, y_s \in F$, algebraically independent over $E$, such that $F$ is a finite separable extension of $E(y_1, \dots, y_s)$. The case $s = 0$ is allowed.

This statement is not in Lean.

In item 3 we must show that $E$ is finitely generated over $k$. Let $x = (x_1, \dots, x_r)$ be a transcendence basis of $E/k$ and $z = (z_1, \dots, z_m)$ a transcendence basis of $F/E$. Then $(x, z)$ is a transcendence basis of $F/k$, and $F$ is finite over $k(x, z)$, because $F$ is finitely generated over $k$. Let $e_1, \dots, e_l \in E$ be linearly independent over $k(x)$. A relation $\sum_i \varphi_i e_i = 0$ with $\varphi_i \in k(x)[z]$ gives, for each monomial in $z$, a relation over $k(x)$ among the $e_i$, because the monomials in $z$ are linearly independent over $E$. So the $e_i$ are linearly independent over $k(x, z)$, and $l \le [E(z) : k(x, z)] \le [F : k(x, z)]$. Thus $E$ is finite over $k(x)$, and $E$ is finitely generated over $k$. The restriction of $\nu$ is trivial on $k$, so $(E, \nu)$ is a valued function field.

**Definition 3.45.2 (states, monomials, later states).** Let $(F, \nu)$ be a valued function field over $k$.

1. A local ring $A$ is *essentially of finite type* over $k$ if $A = B_{\mathfrak{q}}$ for a finitely generated $k$-algebra $B$ and a prime ideal $\mathfrak{q}$ of $B$. A local domain $A \subseteq F$ is *dominated* by $\nu$ if $A \subseteq \mathcal{O}_F$ and $\mathfrak{m}_F \cap A = \mathfrak{m}_A$.
2. A *state* of $F$ is a pair $(A, D)$. Here $A \subseteq F$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$, and $D = \{x_1, \dots, x_r\}$ is a subset of a regular system of parameters of $A$. The set $D$ can be empty.
3. A *monomial* of $(A, D)$ is an element $v x_1^{a_1} \cdots x_r^{a_r}$ of $F^\times$ with $v \in A^\times$ and $a = (a_1, \dots, a_r) \in \mathbb{Z}^r$. The exponents can be negative, so a monomial need not lie in $A$.
4. For $a, b \in F^\times$ we say that $a$ *divides* $b$ in $A$, and we write $a \mid b$, if $b/a \in A$. A set $\Sigma \subseteq F^\times$ is *totally ordered by divisibility* in $A$ if $a \mid b$ or $b \mid a$ in $A$ for all $a, b \in \Sigma$.
5. A state $(A', D')$ is *later* than a state $(A, D)$ if $A \subseteq A'$ and each element of $D$ is a monomial of $(A', D')$.

Lean: `Singularity.IsState`, `Singularity.IsMonomial`, `Singularity.DividesIn`, `Singularity.IsTotallyOrderedByDivisibility` and `Singularity.IsLaterState` (on `main`, tamnd/singularity-lean#433). A state is a $k$-subalgebra $A$ of $F$ with a finite set $D$, and domination is the condition that $A \subseteq \mathcal{O}_F$ and that each element of $A$ that is not a unit of $A$ has a positive value.

Products and quotients of monomials of $(A, D)$ are monomials of $(A, D)$. We use three rules many times. Let $(A, D)$ be a state of $F$.

- (U) If $x \in A$ and $\nu(x) = 0$, then $x \in A^\times$. Indeed $x \notin \mathfrak{m}_F$, so $x \notin \mathfrak{m}_F \cap A = \mathfrak{m}_A$.
- (C) Let $a, b \in F^\times$ with $a \mid b$ or $b \mid a$ in $A$, and with $\nu(a) \le \nu(b)$. Then $a \mid b$ in $A$. Indeed, if $b \mid a$, then $a/b \in A \subseteq \mathcal{O}_F$ and $\nu(a/b) \le 0$, so $\nu(a/b) = 0$, and $a/b$ is a unit of $A$ by (U). So $b/a \in A$. In particular, if $x \in F^\times$ has $\nu(x) \ge 0$ and $x$ and $1$ are comparable for divisibility in $A$, then $x \in A$.
- (D) If $A \subseteq A'$ and both rings are dominated by $\nu$, then $A^\times \subseteq A'^\times$, because a unit of $A$ has the value $0$. So a monomial of $(A, D)$ is a monomial of $(A', D')$ if each element of $D$ is a monomial of $(A', D')$.

**Definition 3.45.3 (the property M).** Let $(F, \nu)$ be a valued function field over $k$. The statement M($F$) is: $F$ has a state, and for each state $(A_0, D_0)$ of $F$ and each finite set $\Sigma \subseteq F^\times$ there is a state $(A, D)$ later than $(A_0, D_0)$ such that each element of $\Sigma$ is a monomial of $(A, D)$ and $\Sigma$ is totally ordered by divisibility in $A$.

Lean: `Singularity.HasPropertyM k V` (on `main`, tamnd/singularity-lean#433), for the valuation ring $V$ of $\nu$.

An isomorphism of valued fields over $k$ maps states to states, monomials to monomials and later states to later states. So M is invariant under such an isomorphism.

**Definition 3.45.4 (dense subfield).** Let $(L, \nu)$ be a valued field and $E \subseteq L$ a subfield. Then $E$ is *dense* in $L$ if for each $z \in L$ and each $\gamma \in \nu(L^\times)$ there is $c \in E$ with $\nu(z - c) > \gamma$.

Lean: `Singularity.DenseSubfield` (with a multiplicative valuation: for each $z \in L$ and each $y \in L^\times$ there is $c \in E$ with $v(z - c) < v(y)$)

If $L$ has rank one, then $E$ is dense in $L$ if and only if $L$ lies in the completion $\hat E$ of $(E, \nu)$, inside the completion of $L$. This is the condition "$(L, \nu)$ lies in the completion of $(E, \nu)$" of [KK09]. If $\nu$ is not trivial on $L$, then the definition with $\ge$ in place of $>$ gives the same notion, because then $\nu(L^\times)$ is a nonzero group and has no largest element. If $\nu$ is trivial on $L$, the two notions differ: with $\ge$ each subfield of $L$ is dense, and with $>$ only $L$ is dense (Lemma 3.45.5, part 1).

**Lemma 3.45.5 (dense subfields).** Let $(L, \nu)$ be a valued field and let $E \subseteq L$ be a dense subfield.

1. If $\nu$ is trivial on $E$, then $L = E$.
2. The extension $L/E$ is immediate: $\nu(E^\times) = \nu(L^\times)$, and the residue field of $E$ is the residue field of $L$.
3. If $E \subseteq E' \subseteq L$ is a field, then $E$ is dense in $E'$, and $E'$ is dense in $L$.
4. If $(L, \nu)$ has rank one, then for each $z \in L$ and each real number $\Lambda$ there is $c \in E$ with $\nu(z - c) > \Lambda$.

Lean: `Singularity.DenseSubfield.eq_top_of_valuation_eq_one` (part 1), `Singularity.DenseSubfield.exists_valuation_sub_lt` and `Singularity.DenseSubfield.image_eq_range` (the value group in part 2), `Singularity.DenseSubfield.exists_valuation_sub_lt_one` (the residue field in part 2, in this form: each $z \in L$ of value 0 has an element $c \in E$ with $\nu(z - c) > 0$), `Singularity.DenseSubfield.comap_subtype` and `Singularity.DenseSubfield.of_le` (part 3). Part 4 is not in Lean.

*Proof.* 1. Let $\nu$ be trivial on $E$, and assume that there is $z \in L \setminus E$. For $c \ne c'$ in $E$ we have $\nu(c - c') = 0$. So at most one $c_0 \in E$ has $\nu(z - c_0) > 0$, because two such elements would give $\nu(c - c') > 0$. Density with $\gamma = 0 \in \nu(L^\times)$ gives an element $c_0 \in E$ with $\nu(z - c_0) > 0$. Now $z \ne c_0$, so $\gamma' = \nu(z - c_0)$ is in $\nu(L^\times)$. Density with $\gamma'$ gives $c \in E$ with $\nu(z - c) > \gamma' > 0$. So $c = c_0$ by the uniqueness, and $\nu(z - c_0) > \nu(z - c_0)$. This is a contradiction. So $L = E$.

2. Let $z \in L^\times$. Density with $\gamma = \nu(z)$ gives $c \in E$ with $\nu(z - c) > \nu(z)$. Then $\nu(c) = \nu(z)$. If $\nu(z) = 0$, then $\nu(z - c) > 0$, so $z$ and $c$ have the same residue.

3. Let $z \in E'$ and $\gamma \in \nu(E'^\times) \subseteq \nu(L^\times)$. Density of $E$ in $L$ gives $c \in E$ with $\nu(z - c) > \gamma$. So $E$ is dense in $E'$. For $z \in L$ and $\gamma \in \nu(L^\times)$ density gives $c \in E \subseteq E'$. So $E'$ is dense in $L$.

4. The group $\nu(L^\times)$ is a nonzero subgroup of $\mathbb{R}$. So it has an element $\gamma_0 > 0$, and $n\gamma_0 > \Lambda$ for some integer $n$. Apply the definition with $\gamma = n\gamma_0$. $\square$

The next lemma connects M with local uniformization in the affine form of Volume 3, Proposition 4.1.6: an *affine model* of $F/k$ is a finitely generated $k$-subalgebra $B \subseteq F$ with fraction field $F$.

**Lemma 3.45.6 (M gives local uniformization).** Let $(F, \nu)$ be a valued function field over $k$ with M($F$). Then $\nu$ has local uniformization: for each finite set $Z \subseteq \mathcal{O}_F$ there is an affine model $B'$ of $F/k$ with $Z \subseteq B' \subseteq \mathcal{O}_F$ such that the local ring $B'_{\mathfrak{m}_F \cap B'}$ is regular.

Lean: `Singularity.hasLocalUniformization_of_hasPropertyM` in `Singularity/Valuation/PropertyMLocalUniformization.lean` (tamnd/singularity-lean#683), with a valuation subring $V$ of $F$ in place of $\nu$. The conclusion is `Singularity.HasLocalUniformization`, the affine form of Volume 3, Proposition 4.1.6. The proof uses only the standard axioms. It is Level 1 of the Lean milestone for Target T4 (tamnd/singularity-lean#676).

*Proof.* Let $Z \subseteq \mathcal{O}_F$ be finite, and let $\Sigma = \{1\} \cup (Z \setminus \{0\})$. By M($F$) there is a state $(A_0, D_0)$ of $F$, and there is a later state $(A, D)$ in which $\Sigma$ is totally ordered by divisibility. Each $z \in Z \setminus \{0\}$ has $\nu(z) \ge 0$ and is comparable with $1$, so $z \in A$ by rule (C). Write $A = B_{\mathfrak{q}}$ with $B$ a finitely generated $k$-algebra. The kernel $I$ of the map $B \to B_{\mathfrak{q}} = A$ lies in $\mathfrak{q}$, and $A = (B/I)_{\mathfrak{q}/I}$. So we can replace $B$ by its image $B/I$ in $A$, and we take $B \subseteq A$. Then $\mathfrak{q} = \mathfrak{m}_A \cap B = \mathfrak{m}_F \cap B$. Let $B' = B[Z]$. Then $B'$ is a finitely generated $k$-algebra, $B \subseteq B' \subseteq A \subseteq \mathcal{O}_F$, and the fraction field of $B'$ is $F$. Let $\mathfrak{q}' = \mathfrak{m}_F \cap B'$. The elements of $B \setminus \mathfrak{q}$ lie in $B' \setminus \mathfrak{q}'$, so $A = B_{\mathfrak{q}} \subseteq B'_{\mathfrak{q}'}$. An element of $B' \setminus \mathfrak{q}'$ lies in $A$ and has the value $0$, so it is a unit of $A$ by rule (U), and $B'_{\mathfrak{q}'} \subseteq A$. So $B'_{\mathfrak{q}'} = A$, and this ring is regular. $\square$

### Henselizations

We recall the facts on henselizations that the proofs use.

- (a) Let $(K, \nu)$ be a valued field. A *henselization* $(K^h, \nu^h)$ is a henselian valued field extension of $(K, \nu)$ with this property: for each henselian valued field extension $(H, w)$ of $(K, \nu)$ there is exactly one embedding $K^h \to H$ over $K$ that respects the valuations. It exists, and $K^h/K$ is separable algebraic and immediate [Kuh-book]. We write $\nu$ for $\nu^h$.
- (b) A complete valued field of rank one is henselian (Hensel's lemma; [Kuh-book], and Engler and Prestel [EP05, Section 1.3]). A finite extension of a henselian field is henselian, and the valuation of a henselian field has exactly one extension to an algebraic closure [Kuh-book].
- (c) Krasner's lemma: let $H$ be a henselian field inside an algebraically closed valued field $\Omega$, let $\alpha \in \Omega$ be separable algebraic over $H$, and let $\beta \in \Omega$ be algebraic over $H$ with $\nu(\beta - \alpha) > \nu(\alpha - \alpha')$ for each conjugate $\alpha' \ne \alpha$ of $\alpha$ over $H$. Then $H(\alpha) \subseteq H(\beta)$. This is Volume 5, Lemma 4.10.1, with a complete proof there, and it is in [EP05, Chapter 4].
- (d) Let $S$ be a local ring. Its henselization $S^h$ is a henselian local ring with a local homomorphism $S \to S^h$ with this property: for each local homomorphism $S \to B$ to a henselian local ring $B$ there is exactly one local homomorphism $S^h \to B$ over $S$. The ring $S^h$ is a filtered colimit of local rings $B_{\mathfrak{q}}$ of étale $S$-algebras $B$. If $S$ is Noetherian, then $S^h$ is Noetherian, $S \to S^h$ is faithfully flat, $\mathfrak{m}_S S^h = \mathfrak{m}_{S^h}$, and the residue fields are equal. If $S$ is a Noetherian normal local domain, then $S^h$ is a normal domain. See [Stacks], the chapter on commutative algebra, the section on henselization, and [EGA4, Section 18.6].
- (e) Henselization commutes with filtered colimits of local rings along local homomorphisms [Stacks].
- (f) The valuation ring of $K^h$ is the henselization of the local ring $\mathcal{O}_K$ [Kuh-book].

Two consequences. First, let $S$ be a Noetherian local ring. Then $\dim S^h = \dim S$, by [Mat, Theorem 15.1] for the flat local homomorphism $S \to S^h$ with fiber $S^h/\mathfrak{m}_S S^h = \kappa(S)$ of dimension $0$. Also $\mathfrak{m}_{S^h}/\mathfrak{m}_{S^h}^2 = (\mathfrak{m}_S/\mathfrak{m}_S^2) \otimes_S S^h = \mathfrak{m}_S/\mathfrak{m}_S^2$, by flatness and because $S^h/\mathfrak{m}_S S^h = \kappa(S)$. So $S$ and $S^h$ have the same dimension and the same embedding dimension, and $S$ is regular if and only if $S^h$ is regular. Second, a regular local ring is a unique factorization domain [Mat, Theorem 20.3], so it is a normal domain.

### M goes up inside the henselization

**Lemma 3.45.7 (the integral closure in the henselization).** Let $(K, \nu)$ be a valued function field over $k$, and let $S \subseteq \mathcal{O}_K$ be a normal local domain, essentially of finite type over $k$, with fraction field $K$ and dominated by $\nu$. Let $\iota \colon S^h \to \mathcal{O}_{K^h}$ be the local homomorphism of fact (d) for $S \subseteq \mathcal{O}_K \subseteq \mathcal{O}_{K^h}$.

1. The map $\iota$ is injective. We view $S^h$ as a subring of $\mathcal{O}_{K^h}$, and we write $L$ for its fraction field.

Let $F$ be a finite extension of $K$ with $F \subseteq L$, with the restriction of the valuation of $K^h$. Let $S'$ be the integral closure of $S$ in $F$, let $\mathfrak{n} = \mathfrak{m}_F \cap S'$, and let $R' = S'_{\mathfrak{n}}$. Then:

2. $R'$ is a normal local domain, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$, and $R' \subseteq S^h$;
3. the inclusion $R' \subseteq S^h$ makes $S^h$ the henselization of $R'$;
4. $R' = S^h \cap F$, and $\mathfrak{m}_S R' = \mathfrak{m}_{R'}$;
5. if $S$ is regular, then $R'$ is regular, and each regular system of parameters of $S$ is a regular system of parameters of $R'$.

Status: a result of this project. The proof is new, and it is not yet in a journal. The facts on henselizations that it uses are known. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line, Steps 1 to 6, and found no false step. An outside expert has not read it.

This statement is not in Lean.

*Proof.* Step 1: an algebraic property of the henselization. Let $A$ be a Noetherian local domain with fraction field $Q$. We show: the map $A \to A^h$ is injective, and each $b \in A^h$ is a root of a nonzero polynomial $P \in A[X]$. The map $A \to A^h$ is faithfully flat, so it is injective. The $A$-module $A^h$ is flat, so multiplication by a nonzero $s \in A$ is injective on $A^h$. By fact (d), $b$ is the image of an element $b'$ of a local ring $B_{\mathfrak{q}}$ of an étale $A$-algebra $B$. The $Q$-algebra $Q \otimes_A B$ is étale and of finite type over the field $Q$, so it is a finite product of finite separable field extensions of $Q$. Its localization $Q \otimes_A B_{\mathfrak{q}}$ is a product of some of these factors, so it is finite over $Q$. So the image of $b'$ in $Q \otimes_A B_{\mathfrak{q}}$ is a root of a nonzero polynomial over $Q$. After we clear the denominators, there are a nonzero $P \in A[X]$ and a nonzero $s \in A$ with $s P(b') = 0$ in $B_{\mathfrak{q}}$. The image in $A^h$ gives $s P(b) = 0$, so $P(b) = 0$.

Step 2: part 1. The ring $S$ is Noetherian and normal, so $S^h$ is a domain by fact (d). The ring $\mathcal{O}_{K^h}$ is a domain, so the kernel $\mathfrak{p}$ of $\iota$ is a prime ideal. The composite $S \to S^h \to \mathcal{O}_{K^h}$ is the inclusion, so $\mathfrak{p} \cap S = 0$. Let $b \in \mathfrak{p}$ with $b \ne 0$. By Step 1 there is a nonzero $P \in S[X]$ with $P(b) = 0$. Take $P$ of the least degree. If $P(0) = 0$, then $P = XQ$ with $Q \ne 0$, and $b Q(b) = 0$ gives $Q(b) = 0$, because $S^h$ is a domain and $b \ne 0$. This contradicts the choice of $P$. So $P(0) \ne 0$. But $P(0) = P(0) - P(b) \in b S^h \subseteq \mathfrak{p}$, so $P(0) \in \mathfrak{p} \cap S = 0$. This is a contradiction. So $\mathfrak{p} = 0$.

Step 3: part 2. The ring $S$ is $C_{\mathfrak{q}}$ for a finitely generated $k$-domain $C$ with fraction field $K$. The integral closure $C'$ of $C$ in the finite extension $F$ is a finite $C$-module [Eis95, Corollary 13.13]. The integral closure of $S$ in $F$ is the localization of $C'$ at $C \setminus \mathfrak{q}$, so $S'$ is a finite $S$-module and a localization of a finitely generated $k$-algebra. So $R'$ is essentially of finite type over $k$. Each element of $F$ is algebraic over $K$, so it is $a/s$ with $a \in S'$ and $s \in S \setminus \{0\}$. So $F$ is the fraction field of $S'$ and of $R'$. The ring $S'$ is integrally closed in $F$, so its localization $R'$ is normal. The ring $S^h$ is normal, so it is integrally closed in $L$. Each element of $S'$ lies in $F \subseteq L$ and is integral over $S \subseteq S^h$. So $S' \subseteq S^h$. The map $\iota$ is local, so $\mathfrak{m}_{S^h} = \mathfrak{m}_{K^h} \cap S^h$, and $\mathfrak{m}_{S^h} \cap S' = \mathfrak{m}_{K^h} \cap S' = \mathfrak{m}_F \cap S' = \mathfrak{n}$. So the elements of $S' \setminus \mathfrak{n}$ are units of $S^h$. This gives $R' \subseteq S^h$, and the maximal ideal $\mathfrak{n} R'$ of $R'$ lies in $\mathfrak{m}_{S^h}$. So the inclusion $R' \subseteq S^h$ is a local homomorphism. Also $R' \subseteq S^h \cap F \subseteq \mathcal{O}_{K^h} \cap F = \mathcal{O}_F$. Let $x = a/u \in R'$ with $a \in S'$ and $u \in S' \setminus \mathfrak{n}$. Then $\nu(u) = 0$, and $x \in \mathfrak{m}_F$ if and only if $a \in \mathfrak{n}$, that is, if and only if $x \in \mathfrak{m}_{R'}$. So $\nu$ dominates $R'$.

Step 4: part 3. The ring $R'$ is a Noetherian normal local domain, so $(R')^h$ is a normal domain. The inclusion $S \subseteq R'$ is local, because $\mathfrak{m}_S = \mathfrak{m}_K \cap S \subseteq \mathfrak{m}_F \cap S' = \mathfrak{n}$. Fact (d) gives a local homomorphism $i \colon S^h \to (R')^h$ over $S$, and, for the local inclusion $R' \subseteq S^h$ into the henselian ring $S^h$, a local homomorphism $j \colon (R')^h \to S^h$ over $R'$. The composite $j \circ i \colon S^h \to S^h$ is a local homomorphism over $S$. By the uniqueness in fact (d), $j \circ i$ is the identity. So $j$ is surjective. The kernel of $j$ is a prime ideal, because $S^h$ is a domain. It meets $R'$ in $0$, because $j$ restricts to the inclusion $R' \subseteq S^h$. By Step 1 for $A = R'$ and the argument of Step 2, the kernel is $0$. So $j$ is an isomorphism over $R'$.

Step 5: part 4. By part 3, $R' \to S^h$ is faithfully flat. So $I S^h \cap R' = I$ for each ideal $I$ of $R'$. Let $x \in S^h \cap F$, and write $x = a/b$ with $a, b \in R'$ and $b \ne 0$. Then $a = bx \in b S^h \cap R' = bR'$, so $x \in R'$. Thus $S^h \cap F = R'$. Next, $\mathfrak{m}_S S^h = \mathfrak{m}_{S^h}$ and $\mathfrak{m}_{R'} S^h = \mathfrak{m}_{S^h}$, by fact (d) for $S$ and for $R'$. So $\mathfrak{m}_S R' = \mathfrak{m}_S S^h \cap R' = \mathfrak{m}_{S^h} \cap R' = \mathfrak{m}_{R'} S^h \cap R' = \mathfrak{m}_{R'}$.

Step 6: part 5. If $S$ is regular, then $S^h$ is regular by the first consequence after the facts. By part 3, $S^h$ is also the henselization of $R'$, so $R'$ is regular, and $\dim R' = \dim S^h = \dim S$. Let $x_1, \dots, x_d$ be a regular system of parameters of $S$, with $d = \dim S$. By part 4 they generate $\mathfrak{m}_{R'}$, and $d = \dim R'$. So they are a regular system of parameters of $R'$. $\square$

**Lemma 3.45.8 (M goes up inside the henselization).** Let $(K, \nu)$ be a valued function field over $k$, and let $F \subseteq K^h$ be a finite extension of $K$, with the restriction of the valuation of $K^h$. If M($K$) holds, then M($F$) holds.

Status: a result of this project. The proof is new, and it is not yet in a journal. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line, Steps 1 to 6, and found no false step. An outside expert has not read it.

This statement is not in Lean.

*Proof.* The field $F$ is finite over $K$, so $(F, \nu)$ is a valued function field over $k$. The lemma has no hypothesis on the rank.

Step 1: the rings $S$. Let $\mathcal{S}$ be the set of the local domains $S \subseteq \mathcal{O}_K$, essentially of finite type over $k$, with fraction field $K$ and dominated by $\nu$. Choose generators $f_1, \dots, f_r$ of $K$ over $k$ in $\mathcal{O}_K$; if $\nu(f) < 0$, replace $f$ by $1/f$. For a finite set $T \subseteq \mathcal{O}_K$ let $C = k[T, f_1, \dots, f_r]$ and $S_T = C_{\mathfrak{m}_K \cap C}$. Then $S_T \subseteq \mathcal{O}_K$, because the elements of $C \setminus \mathfrak{m}_K$ are units of $\mathcal{O}_K$, and $S_T \in \mathcal{S}$. Each $S \in \mathcal{S}$ is $C_{\mathfrak{q}}$ with $C = k[h_1, \dots, h_m] \subseteq S$ and $\mathfrak{q} = \mathfrak{m}_K \cap C$. If $S_1 = (C_1)_{\mathfrak{q}_1}$ and $S_2 = (C_2)_{\mathfrak{q}_2}$ are in $\mathcal{S}$, let $T$ be the union of the generators of $C_1$ and $C_2$. The elements of $C_i \setminus \mathfrak{q}_i$ have the value $0$, so they are units of $S_T$. So $S_1, S_2 \subseteq S_T$, and the inclusions are local, because all three rings are dominated by $\nu$. Thus $\mathcal{S}$ is directed by inclusion, and its union is $\mathcal{O}_K$, because $x \in S_{\{x\}}$ for each $x \in \mathcal{O}_K$. By facts (e) and (f), $\mathcal{O}_{K^h}$ is the filtered colimit of the rings $S^h$ with $S \in \mathcal{S}$. So each element of $\mathcal{O}_{K^h}$ is the image of an element of some $S^h$.

Step 2: the elements $s_0$. Let $\Sigma \subseteq F^\times$ be finite. By fact (a), $K^h/K$ is immediate. So for each $s \in \Sigma$ there is $s_0 \in K^\times$ with $\nu(s - s_0) > \nu(s)$: take $s_1 \in K$ with $\nu(s_1) = \nu(s)$, take $a \in \mathcal{O}_K$ with the residue of $s/s_1$, and put $s_0 = a s_1$. Let $v_s = s/s_0$. Then $\nu(v_s - 1) > 0$, so $v_s$ and $v_s^{-1}$ are in $\mathcal{O}_F \subseteq \mathcal{O}_{K^h}$. Choose generators $e_1, \dots, e_l$ of $F$ over $K$ in $\mathcal{O}_F$.

Step 3: one ring $S_1$. The finite set of the elements $e_j$, $v_s$ and $v_s^{-1}$ lies in $\mathcal{O}_{K^h}$. By Step 1 and because $\mathcal{S}$ is directed, there is one $S_1 \in \mathcal{S}$ such that all these elements are images of elements of $S_1^h$. If $S_1 \subseteq S$ with $S \in \mathcal{S}$, then the map $S_1^h \to \mathcal{O}_{K^h}$ is the composite $S_1^h \to S^h \to \mathcal{O}_{K^h}$, by the uniqueness in fact (d). So the elements are also images of elements of $S^h$.

Step 4: one use of M($K$). Write $S_1 = (C_1)_{\mathfrak{q}_1}$ with $C_1 = k[h_1, \dots, h_m]$. Let $\Sigma_K$ be the set of the elements $s_0$ for $s \in \Sigma$, the element $1$, and the nonzero $h_i$. By M($K$) there is a state of $K$, and there is a later state $(S, D)$ in which the elements of $\Sigma_K$ are monomials and $\Sigma_K$ is totally ordered by divisibility. Each nonzero $h_i$ has $\nu(h_i) \ge 0$ and is comparable with $1$, so $h_i \in S$ by rule (C). The elements of $C_1 \setminus \mathfrak{q}_1$ have the value $0$, so they are units of $S$ by rule (U). So $S_1 \subseteq S$. The ring $S$ is regular, so it is a normal domain, and $S \in \mathcal{S}$. By Step 3 the elements $e_j$, $v_s$ and $v_s^{-1}$ lie in $S^h$, viewed in $\mathcal{O}_{K^h}$ by Lemma 3.45.7, part 1. In particular $F = K(e_1, \dots, e_l)$ lies in the fraction field of $S^h$.

Step 5: the state of $F$. Let $R'$ be the ring of Lemma 3.45.7 for $S$ and $F$. By parts 2 and 5 of that lemma, $R'$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$, and the regular system of parameters of $S$ that contains $D$ is a regular system of parameters of $R'$. So $(R', D)$ is a state of $F$. By part 4, $v_s \in S^h \cap F = R'$ and $v_s^{-1} \in R'$, so $v_s \in R'^\times$. Write $s_0 = w x^a$ with $w \in S^\times$ and $x$ the elements of $D$. Then $s = s_0 v_s = (w v_s) x^a$ is a monomial of $(R', D)$. For $s, s' \in \Sigma$ we have $s_0 \mid s'_0$ or $s'_0 \mid s_0$ in $S$. If $s'_0/s_0 \in S$, then $s'/s = (s'_0/s_0)(v_{s'}/v_s) \in R'$. So $\Sigma$ is totally ordered by divisibility in $R'$. The same holds for each finite set in place of $\Sigma$.

Step 6: M($F$). The case $\Sigma = \{1\}$ of Steps 2 to 5 gives a state of $F$. Let $(A_0, D_0)$ be a state of $F$ and $\Sigma \subseteq F^\times$ finite. Write $A_0 = B_{\mathfrak{q}}$ with $B = k[g_1, \dots, g_r] \subseteq A_0$, so that $\nu(g_i) \ge 0$ and $\mathfrak{q} = \mathfrak{m}_F \cap B$. Apply Steps 2 to 5 to the finite set $\Sigma' = \Sigma \cup \{1\} \cup \{g_i : g_i \ne 0\} \cup D_0$. This gives a state $(R', D)$ in which the elements of $\Sigma'$ are monomials and $\Sigma'$ is totally ordered by divisibility. Each nonzero $g_i$ is comparable with $1$ and has $\nu(g_i) \ge 0$, so $g_i \in R'$ by rule (C). So $B \subseteq R'$. The elements of $B \setminus \mathfrak{q}$ have the value $0$, so they are units of $R'$ by rule (U), and $A_0 \subseteq R'$. The elements of $D_0$ are monomials of $(R', D)$. So $(R', D)$ is later than $(A_0, D_0)$, and $\Sigma \subseteq \Sigma'$ has the property of M. $\square$

The proof uses M($K$) once, in Step 4. Step 6 is needed: Step 5 alone does not give a state that is later than a given state of $F$. The proof does not use that $k$ is perfect, and it has no hypothesis on the rank or on separability beyond $F \subseteq K^h$.

### A dense purely transcendental extension

In this part $E$ is a field with $k \subseteq E$, and $y = (y_1, \dots, y_s)$ are elements of a valued field extension, algebraically independent over $E$. For $g \in E[Y_1, \dots, Y_s]$ and $\alpha \in \mathbb{N}^s$ the *Hasse derivative* $g^{[\alpha]} \in E[Y]$ is defined by the identity
$$g(Y + W) = \sum_\alpha g^{[\alpha]}(Y)\, W^\alpha$$
in $E[Y, W]$, with $W = (W_1, \dots, W_s)$ and $W^\alpha = W_1^{\alpha_1} \cdots W_s^{\alpha_s}$. So $g^{[0]} = g$, and $g^{[\alpha]} = 0$ if $|\alpha| = \alpha_1 + \dots + \alpha_s > \deg g$. For the coefficients we use another notation: $h = \sum_\beta h^{(\beta)} Y^\beta$ with $h^{(\beta)} \in E$.

**Lemma 3.45.9 (the Taylor bound).** Let $s \ge 1$, and let $(E(y), \nu)$ be a valued field of rank one, with $y$ algebraically independent over $E$ and $E$ dense in $E(y)$. Let $Z \subseteq E[Y_1, \dots, Y_s] \setminus \{0\}$ be finite. Then there are $\mu \in E^\times$ with $\nu(\mu) > 0$ and $c \in E^s$ with these properties, where $t_i = (y_i - c_i)/\mu$:

1. $\nu(t_i) > 0$ for each $i$;
2. $g(y) = \sum_\alpha g^{[\alpha]}(c)\, \mu^{|\alpha|}\, t^\alpha$ for each $g \in Z$;
3. for each $g \in Z$: $g(c) \ne 0$, $\nu(g(c)) = \nu(g(y))$, and $\nu(g^{[\alpha]}(c)\mu^{|\alpha|}) \ge \nu(g(c))$ for each $\alpha$.

The elements $t_1, \dots, t_s$ are algebraically independent over $E$, and $E(t) = E(y)$.

Status: a result of this project. The proof is new, and it is not yet in a journal. For $s = 1$ a lemma of this kind is [KK09, Lemma 2.18]. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line and found no false step. An outside expert has not read it.

Lean: `Singularity.CompletionPrinciple.exists_taylor_center` (tamnd/singularity-lean#700), in the case $s = 1$. The case $s \ge 2$ is not in Lean, because the Lean proof of Proposition 3.45.10 adds one variable at a time.

*Proof.* The valuation is not trivial on $E(y)$, so by Lemma 3.45.5, part 1, it is not trivial on $E$. So $\nu(E^\times)$ is a nonzero subgroup of $\mathbb{R}$, and it has elements of arbitrarily large value. The elements $y_i$ are algebraically independent over $E$, so $h(y) \ne 0$ for each nonzero $h \in E[Y]$, and $\nu(h(y))$ is a real number. Let $P$ be the finite set of the nonzero Hasse derivatives $g^{[\alpha]}$ with $g \in Z$. Choose $\mu \in E^\times$ with $\nu(\mu) > 0$ and
$$|\alpha|\,\nu(\mu) \ge \nu(g(y)) - \nu(g^{[\alpha]}(y))$$
for each $g \in Z$ and each $\alpha \ne 0$ with $g^{[\alpha]} \ne 0$. This is a finite number of conditions.

For a nonzero $h \in E[Y]$ let $B_h = \min_\beta \big(\nu(h^{(\beta)}) + \sum_i \beta_i\nu(y_i)\big)$, the minimum over the $\beta$ with $h^{(\beta)} \ne 0$. Each $y_i$ is not $0$, so $B_h$ is a real number, and it depends on $y$ and not on $c$. If $c \in E^s$ satisfies $\nu(y_i - c_i) > \nu(y_i)$ for each $i$, then $\nu(c_i) = \nu(y_i)$, and so $\nu(h(c)) \ge B_h$. For such $c$ and for $h \in P$ the Taylor identity at $c$ gives
$$h(y) - h(c) = \sum_{\beta \ne 0} h^{[\beta]}(c)\,(y - c)^\beta, \qquad \nu(h(y) - h(c)) \ge \min_{\beta \ne 0,\ h^{[\beta]} \ne 0} \big(B_{h^{[\beta]}} + |\beta|\,\delta\big),$$
where $\delta = \min_i \nu(y_i - c_i)$. Only a finite number of pairs $(h, \beta)$ occur. Let $\Lambda$ be a real number that is larger than $\nu(\mu)$, than each $\nu(y_i)$, and than each number $(\nu(h(y)) - B_{h^{[\beta]}})/|\beta|$ for $h \in P$ and $\beta \ne 0$ with $h^{[\beta]} \ne 0$. By density and Lemma 3.45.5, part 4, there is $c \in E^s$ with $\nu(y_i - c_i) > \Lambda$ for each $i$. Then $\delta > \Lambda$, and $B_{h^{[\beta]}} + |\beta|\delta > \nu(h(y))$ for each of the pairs. So $\nu(h(y) - h(c)) > \nu(h(y))$, and $\nu(h(c)) = \nu(h(y))$ for each $h \in P$. In particular $h(c) \ne 0$.

Now part 1 holds, because $\nu(t_i) = \nu(y_i - c_i) - \nu(\mu) \ge \delta - \nu(\mu) > 0$. Part 2 is the Taylor identity at $c$ with $y - c = \mu t$. For part 3, $g = g^{[0]} \in P$, so $g(c) \ne 0$ and $\nu(g(c)) = \nu(g(y))$. For $\alpha \ne 0$ with $g^{[\alpha]} \ne 0$ we have $g^{[\alpha]} \in P$, so $\nu(g^{[\alpha]}(c)\mu^{|\alpha|}) = \nu(g^{[\alpha]}(y)) + |\alpha|\nu(\mu) \ge \nu(g(y))$ by the choice of $\mu$. For $g^{[\alpha]} = 0$ the inequality is trivial. The map $y_i \mapsto t_i$ is an affine change of the variables over $E$, so the $t_i$ are algebraically independent over $E$, and $E(t) = E(y)$. $\square$

**Proposition 3.45.10 (M goes up along a dense purely transcendental extension).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, let $E$ be a field with $k \subseteq E \subseteq F$, and let $y = (y_1, \dots, y_s) \in F^s$ be algebraically independent over $E$, with $E$ dense in $E(y)$. If M($E$) holds, then M($E(y)$) holds.

Status: a result of this project. The proof is new, and it is not yet in a journal. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line, Steps 1 to 5, and found no false step. An outside expert has not read it.

Lean: `Singularity.CompletionPrinciple.hasPropertyM_of_transcendental` (one variable), `Singularity.hasPropertyM_adjoin_of_algebraicIndependent` (a finite family) and `Singularity.T4CompletionPrinciple.purelyTranscendentalStep_holds` (tamnd/singularity-lean#700). The last theorem proves the named statement `Singularity.T4Assembly.PurelyTranscendentalStep`. That statement asks also that $k$ is algebraically closed and that the residue field is $k$, but the Lean proof does not use these hypotheses (Theorem 8.10.3).

*Proof.* By Definition 3.45.1, part 3, $E$ and $E(y)$ are valued function fields over $k$. If $s = 0$, then $E(y) = E$, and there is nothing to prove. Let $s \ge 1$. Then $E(y) \ne E$, so by Lemma 3.45.5, part 1, the valuation is not trivial on $E$. So the value group of $E(y)$ is a nonzero subgroup of $\Gamma_F \subseteq \mathbb{R}$, and $(E(y), \nu)$ has rank one.

Step 1: the ring $R'$. Let $Z \subseteq E[Y] \setminus \{0\}$ be finite, and take $\mu$, $c$ and $t$ as in Lemma 3.45.9. Let $\Sigma_E$ be the set of $\mu$ and of the nonzero elements $g^{[\alpha]}(c)\mu^{|\alpha|}$ for $g \in Z$ and $\alpha \in \mathbb{N}^s$. By M($E$) there is a state of $E$, and there is a later state $(R_E, D_E)$ in which the elements of $\Sigma_E$ are monomials and $\Sigma_E$ is totally ordered by divisibility. Let $\mathfrak{m}$ be the maximal ideal of $R_E$, let
$$R' = R_E[t_1, \dots, t_s]_{(\mathfrak{m}, t_1, \dots, t_s)}, \qquad D' = D_E.$$

Step 2: $(R', D')$ is a state of $E(y)$. The $t_i$ are algebraically independent over $E$, so $R_E[t]$ is a polynomial ring in $s$ variables over $R_E$. The ideal $(\mathfrak{m}, t)$ is maximal, with quotient the residue field of $R_E$. Let $d = \dim R_E$ and let $x_1, \dots, x_d$ be a regular system of parameters of $R_E$ that contains $D_E$. The maximal ideal of $R'$ is generated by the $d + s$ elements $x_1, \dots, x_d, t_1, \dots, t_s$. A chain of primes $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_d$ of $R_E$ gives the chain
$$\mathfrak{p}_0 R_E[t] \subsetneq \dots \subsetneq \mathfrak{p}_d R_E[t] = \mathfrak{m} R_E[t] \subsetneq (\mathfrak{m}, t_1) \subsetneq \dots \subsetneq (\mathfrak{m}, t_1, \dots, t_s)$$
of primes of $R_E[t]$: the quotients are the domains $(R_E/\mathfrak{p}_i)[t]$ and $\kappa[t_{j+1}, \dots, t_s]$, with $\kappa$ the residue field of $R_E$. So $\dim R' \ge d + s$, and $R'$ is a regular local ring of dimension $d + s$ with the regular system of parameters $x_1, \dots, x_d, t_1, \dots, t_s$. So $D'$ is a subset of a regular system of parameters. Write $R_E = C_{\mathfrak{q}}$ with $C$ a finitely generated $k$-algebra. Then $R'$ is a localization of $C[t]$ at a prime ideal, so it is essentially of finite type over $k$. Its fraction field is $E(t) = E(y)$. On $R_E[t]$ we have $\nu \ge 0$, because $R_E \subseteq \mathcal{O}_E$ and $\nu(t_i) > 0$. And $\nu > 0$ on $(\mathfrak{m}, t)$, because $\mathfrak{m} \subseteq \mathfrak{m}_E$. So $(\mathfrak{m}, t) \subseteq \mathfrak{m}_F \cap R_E[t]$, and the two ideals are equal, because $(\mathfrak{m}, t)$ is maximal and $1 \notin \mathfrak{m}_F$. The elements of $R_E[t] \setminus (\mathfrak{m}, t)$ have the value $0$, so $R' \subseteq \mathcal{O}_F$, and as in Step 3 of the proof of Lemma 3.45.7, $\nu$ dominates $R'$.

Step 3: each $g(y)$ is a monomial. Let $g \in Z$, and let $a = g(c)$. By Lemma 3.45.9, part 3, $a \ne 0$, and for each $\alpha \ne 0$ with $b_\alpha = g^{[\alpha]}(c)\mu^{|\alpha|} \ne 0$ we have $\nu(b_\alpha) \ge \nu(a)$. The elements $a$ and $b_\alpha$ lie in $\Sigma_E$, so they are comparable for divisibility in $R_E$, and rule (C) gives $b_\alpha/a \in R_E$. By Lemma 3.45.9, part 2,
$$g(y) = a\Big(1 + \sum_{\alpha \ne 0} \frac{b_\alpha}{a}\, t^\alpha\Big),$$
and the factor in the brackets lies in $1 + (t)R' \subseteq R'^\times$. The element $a$ is a monomial of $(R_E, D_E)$, and $R_E^\times \subseteq R'^\times$. So $g(y)$ is a monomial of $(R', D')$, and $g(y)/g(c) \in R'^\times$.

Step 4: comparison. For $g, g' \in Z$ the elements $g(c)$ and $g'(c)$ lie in $\Sigma_E$, so one divides the other in $R_E \subseteq R'$. By Step 3, $g(y)$ and $g'(y)$ are comparable for divisibility in $R'$.

Step 5: M($E(y)$). Let $(A_0, D_0)$ be a state of $E(y)$ and $\Sigma \subseteq E(y)^\times$ finite. Write $A_0 = B_{\mathfrak{q}}$ with $B = k[g_1, \dots, g_r] \subseteq A_0$, and omit the $g_i$ that are $0$. Write each element of the set $\{g_i\} \cup D_0 \cup \Sigma$ as $a(y)/b(y)$ with $a, b \in E[Y] \setminus \{0\}$. Let $Z$ be the set of these polynomials $a$ and $b$ and of the products $ab'$ and $a'b$ for each two elements $a/b$ and $a'/b'$ of $\Sigma$. Take the state $(R', D')$ of Steps 1 and 2 for this $Z$. Let $a(y)/b(y)$ be one of the elements. By Step 3 it is $(a(c)/b(c))$ times a unit of $R'$, and $a(c)/b(c)$ is a quotient of two monomials of $(R_E, D_E)$. So each element of $D_0$ and of $\Sigma$ is a monomial of $(R', D')$. The elements $a(c)$ and $b(c)$ lie in $\Sigma_E$, so they are comparable in $R_E$. For $g_i = a(y)/b(y)$ we have $\nu(g_i) \ge 0$, so $\nu(a(c)) \ge \nu(b(c))$, and rule (C) gives $a(c)/b(c) \in R_E$. So $g_i \in R'$, and $B \subseteq R'$. The elements of $B \setminus \mathfrak{q}$ have the value $0$, so they are units of $R'$ by rule (U), and $A_0 \subseteq R'$. So $(R', D')$ is later than $(A_0, D_0)$. Let $\sigma = a(y)/b(y)$ and $\sigma' = a'(y)/b'(y)$ be in $\Sigma$ with $\nu(\sigma) \ge \nu(\sigma')$. The polynomials $ab'$ and $a'b$ are in $Z$, and $(ab')(c) = a(c)b'(c)$ and $(a'b)(c)$ lie in $\Sigma_E$. By Lemma 3.45.9, part 3, $\nu(a(c)b'(c)) = \nu(a(y)b'(y)) \ge \nu(a'(y)b(y)) = \nu(a'(c)b(c))$. Rule (C) gives $a(c)b'(c)/(a'(c)b(c)) \in R_E$. By Step 3, $\sigma/\sigma'$ is this element times a unit of $R'$, so $\sigma' \mid \sigma$ in $R'$. Thus $\Sigma$ is totally ordered by divisibility in $R'$. The existence of a state of $E(y)$ is the case $Z = \{1\}$ of Steps 1 and 2. $\square$

The products $ab'$ and $a'b$ in $Z$ are needed. Without them, two monomials of the same value need not divide each other in $R'$. The proof uses M($E$) once, in Step 1.

### A dense finite separable extension

**Lemma 3.45.11 (the Krasner step).** Let $(K, \nu)$ be a valued field of rank one, and let $F$ be a finite separable extension of $K$ with an extension of $\nu$ such that $K$ is dense in $F$. Then there is an embedding of $F$ in $K^h$ over $K$ that respects the valuations.

This lemma is known: it is the statement that for rank one, $K^h$ is the set of the elements of $\hat K$ that are separable algebraic over $K$. The proof of [KK09, Proposition 3.11] uses it in this form. We give the proof. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line and found no false step. An outside expert has not read it.

This statement is not in Lean.

*Proof.* Let $\hat F$ be the completion of $(F, \nu)$. The field $K$ is dense in $F$, so $\nu(F^\times) = \nu(K^\times)$ by Lemma 3.45.5, part 2. So $(F, \nu)$ has rank one. The field $\hat F$ is a complete valued field of rank one, so it is henselian by fact (b). By fact (a) there is an embedding of $K^h$ in $\hat F$ over $K$ that respects the valuations. We identify $K^h$ with its image. So $K$, $F$ and $K^h$ are subfields of $\hat F$, with the restrictions of the valuation of $\hat F$. Let $\Omega$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$ (fact (b)). Its restriction to the algebraic closure of $K^h$ in $\Omega$ is the unique extension of the valuation of $K^h$. Let $a$ be a primitive element of the separable extension $F/K$. It is separable over $K^h$. Let $a = a_1, a_2, \dots, a_d$ be its conjugates over $K^h$ in $\Omega$. They are distinct, because $a$ is separable. If $d = 1$, then $a \in K^h$. Let $d \ge 2$. The values $\nu(a - a_j)$ for $j \ge 2$ are real numbers. By density and Lemma 3.45.5, part 4, there is $b \in K$ with $\nu(a - b) > \nu(a - a_j)$ for each $j \ge 2$. Krasner's lemma (fact (c)) for $H = K^h$, $\alpha = a$ and $\beta = b$ gives $K^h(a) \subseteq K^h(b) = K^h$. So $a \in K^h$, and $F = K(a) \subseteq K^h$ inside $\hat F$. The valuation of $F$ and the valuation of $K^h$ are both restrictions of the valuation of $\hat F$, so the inclusion $F \subseteq K^h$ respects the valuations. $\square$

### The theorem

**Theorem 3.45.12 (the completion principle).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, and let $E$ be a field with $k \subseteq E \subseteq F$. Assume:

1. $E$ is dense in $F$;
2. $F$ is separably generated over $E$: there are $y_1, \dots, y_s \in F$, algebraically independent over $E$, such that $F$ is a finite separable extension of $E(y) = E(y_1, \dots, y_s)$;
3. M($E$) holds.

Then M($E(y)$) holds, there is an embedding of $F$ in $E(y)^h$ over $E(y)$ that respects the valuations, M($F$) holds, and $\nu$ has local uniformization.

Status: a result of this project. The proof is new, and it is not yet in a journal. It is new only in this sense: each step of the proof is in [KK09], and we did not find there the statement with M($E$) for a general base $E$. See the part "Relation to the literature" below.

Lean: `Singularity.T4CompletionPrinciple.completionPrinciple_holds` (tamnd/singularity-lean#700), through `Singularity.T4Assembly.completionPrinciple_of_purelyTranscendentalStep` and `Singularity.T2Transfer.transfer_holds`. The Lean statement `Singularity.T4Assembly.CompletionPrinciple` asks also that $k$ is algebraically closed and that the residue field is $k$, and it gives M($F$) but not the embedding of $F$ in $E(y)^h$. Local uniformization then comes from `Singularity.hasLocalUniformization_of_hasPropertyM` (Lemma 3.45.6). The Lean proof of Target T4 uses this theorem, and it is complete in the form with $t_1 \in F$ (Theorem 8.10.4, tamnd/singularity-lean#777).

*Proof.* By Definition 3.45.1, part 3, $E$ and $E(y)$ are valued function fields over $k$. By Lemma 3.45.5, part 3, $E$ is dense in $E(y)$, and $E(y)$ is dense in $F$. The valuation is not trivial on $F$, so it is not trivial on $E$ (Lemma 3.45.5, part 1), and $E(y)$ has rank one, because its value group is a nonzero subgroup of $\Gamma_F$.

Step 1. Proposition 3.45.10 gives M($E(y)$).

Step 2. The field $F$ is a finite separable extension of $K = E(y)$, and $K$ is dense in $F$. Lemma 3.45.11 gives an embedding $\sigma \colon F \to K^h$ over $K$ that respects the valuations.

Step 3. The field $\sigma(F)$ is a finite extension of $K$ inside $K^h$, with the restriction of the valuation of $K^h$. Lemma 3.45.8 for $K$ and $\sigma(F)$ gives M($\sigma(F)$). The map $\sigma \colon F \to \sigma(F)$ is an isomorphism of valued fields over $k$, so M($F$) holds.

Step 4. Lemma 3.45.6 gives local uniformization of $\nu$. $\square$

Where the hypotheses are used. Rank one is used in Lemma 3.45.9 for the choice of $\mu$ and $c$ with real bounds, and in Lemma 3.45.11, where the completion of $F$ is henselian. Density is used for $c$ in Lemma 3.45.9 and for $b$ in Lemma 3.45.11. Separability is used only in Lemma 3.45.11, for Krasner's lemma. M($E$) is used only in Proposition 3.45.10. There is no hypothesis on the characteristic of $k$, and $k$ need not be perfect: the proofs of Lemmas 3.45.7 and 3.45.8 do not use it. There is no hypothesis on the residue field or on the value group. The case $s = 0$ is allowed: then $F$ is a finite separable extension of $E$, and $F$ lies in $E^h$.

### Examples

**Example 3.45.13 (one polynomial in explicit numbers).** Let $k$ be a field, and let $\nu$ be the $u$-adic valuation of the field $k((u))$ of formal Laurent series, with $\nu(u) = 1$. Let
$$w = \sum_{n \ge 1} u^{n!} = u + u^2 + u^6 + u^{24} + \cdots \in k[[u]],$$
let $E = k(u)$ and $F = k(u, w) \subseteq k((u))$, with the restriction of $\nu$. The value group is $\mathbb{Z}$, so $F$ has rank one.

1. $w$ is transcendental over $k(u)$. Assume the contrary. Let $P \in k[u][X]$ be nonzero of the least degree $d \ge 1$ with $P(w) = 0$, and let $D$ be the largest degree in $u$ of its coefficients. Let $c_N = \sum_{n \le N} u^{n!} \in k[u]$, a polynomial of degree $N!$. Then $P(c_N) \ne 0$: otherwise $c_N \in k(u)$ is a root of the minimal polynomial of $w$, which is irreducible over $k(u)$, so this polynomial has degree 1 and its only root is $w$, but $w - c_N = \sum_{n > N} u^{n!} \ne 0$. The polynomial $P(c_N) \in k[u]$ has degree at most $D + dN!$, so $\nu(P(c_N)) \le D + dN!$. On the other hand $P(c_N) = P(c_N) - P(w)$ is divisible by $c_N - w$ in $k[[u]]$, so $\nu(P(c_N)) \ge \nu(c_N - w) = (N + 1)!$. So $(N + 1 - d)\,N! \le D$ for each $N$, which is false for large $N$.
2. $E$ is dense in $F$: for $z \in k((u))$ and an integer $\gamma$, the truncation $c \in k[u, u^{-1}] \subseteq E$ of $z$ at the degree $\gamma$ has $\nu(z - c) > \gamma$. By part 1, $F = E(w)$ is purely transcendental over $E$, with $s = 1$.
3. M($E$) holds. Let $(A, D)$ be a state of $E$. The ring $A$ is not a field, because the field $E$ is not contained in $\mathcal{O}_E$. By Lemma 3.43.2 (D1), $\dim A \le \operatorname{trdeg}_k E = 1$. So $A$ is a regular local ring of dimension $1$, that is, a discrete valuation ring with fraction field $E$, and $\mathcal{O}_E = k[u]_{(u)}$ dominates it. A valuation ring is maximal for domination, so $A = k[u]_{(u)}$. The set $D$ is empty or $\{x\}$ with $x$ a unit times $u$. So $(k[u]_{(u)}, \{u\})$ is later than each state of $E$. Each $s \in E^\times$ is a unit times $u^{\nu(s)}$, and $s \mid s'$ if and only if $\nu(s) \le \nu(s')$. This gives M($E$).
4. Theorem 3.45.12 gives M($F$). We follow the proof for $g(Y) = Y^2 - uY$. The Hasse derivatives are $g^{[1]} = 2Y - u$ and $g^{[2]} = 1$. We have $g(w) = w(w - u)$ with $w - u = u^2 + u^6 + \cdots$, so $\nu(g(w)) = 1 + 2 = 3$. Also $g^{[1]}(w) = u + 2u^2 + 2u^6 + \cdots$, so $\nu(g^{[1]}(w)) = 1$ in each characteristic. The conditions on $\mu$ in the proof of Lemma 3.45.9 are $\nu(\mu) \ge 3 - 1 = 2$ and $2\nu(\mu) \ge 3 - 0$, so we take $\mu = u^2$. We take $c = u + u^2$. Then $\nu(w - c) = 6$, which is larger than $\nu(\mu) = 2$ and $\nu(w) = 1$, and
$$g(c) = u^3(1 + u), \qquad g^{[1]}(c)\,\mu = u^3(1 + 2u), \qquad \mu^2 = u^4, \qquad t = \frac{w - c}{u^2} = u^4 + u^{22} + \cdots.$$
So $\nu(g(c)) = 3 = \nu(g(w))$, $\nu(t) = 4 > 0$, and the Taylor identity is
$$g(w) = u^3(1 + u) + u^3(1 + 2u)\,t + u^4\,t^2.$$
The set $\Sigma_E = \{u^2, u^3(1 + u), u^3(1 + 2u), u^4\}$ consists of monomials of $(k[u]_{(u)}, \{u\})$, because $1 + u$ and $1 + 2u$ are units, and it is totally ordered. The ring of Proposition 3.45.10 is
$$R' = k[u, t]_{(u, t)}, \qquad D' = \{u\},$$
a regular local ring of dimension 2 with fraction field $k(u, t) = F$. In it
$$g(w) = u^3(1 + u)\Big(1 + \frac{1 + 2u}{1 + u}\,t + \frac{u}{1 + u}\,t^2\Big),$$
and the factor in the brackets is a unit. So $g(w)$ is $u^3$ times a unit, in agreement with $\nu(g(w)) = 3$. The two factors are also monomials: $w = c + u^2 t = u(1 + u + ut)$ and $w - u = u^2(1 + t)$, and $w$ divides $w - u$ in $R'$. The product $u(1 + u + ut) \cdot u^2(1 + t)$ is the expression above.

The field $F$ has transcendence degree 2, rational rank 1 and residue field $k$, so $\nu$ is not an Abhyankar valuation. Local uniformization of this $\nu$ is known: for $k$ algebraically closed by Volume 3, Theorem 4.1.4, and for $k$ perfect by [KK09, Theorem 1.5] (Theorem 3.23.2), because $F$ lies in the completion of $k(u)$ and the valuation of $k(u)$ is an Abhyankar valuation. The example only shows the steps of the proof.

**Example 3.45.14 (the example of F. K. Schmidt: why the proof needs separability).** Let $k$ be a field of characteristic $p > 0$, and let $w$, $\nu$ and $F = k(u, w)$ be as in Example 3.45.13. Let $E = k(u, w^p)$.

1. $E$ contains $k(u)$, so $E$ is dense in $F$ by Example 3.45.13, part 2, and Lemma 3.45.5, part 3.
2. $[F : E] = p$, and $F/E$ is purely inseparable. Indeed $w^p$ is transcendental over $k(u)$, so $E = k(u)(w^p)$ is a rational function field in $w^p$, and $X^p - w^p$ is irreducible over $E$ by Eisenstein's criterion for the prime $w^p$ of $k(u)[w^p]$. Its only root is $w$.
3. So $F/E$ is not separably generated: $\operatorname{trdeg} F/E = 0$ forces $s = 0$, and $F/E$ is not separable. Theorem 3.45.12 does not apply to the pair $E \subseteq F$.
4. The step that fails is Lemma 3.45.11. The extension $E^h/E$ is separable algebraic (fact (a)). The element $w$ is purely inseparable over $E$ and $w \notin E$. An element that is separable and purely inseparable over $E$ lies in $E$. So no embedding of $F$ in $E^h$ over $E$ exists, and Lemma 3.45.8 cannot be applied. Lemma 3.45.9 and Proposition 3.45.10 are not involved.
5. M($E$) holds, and M($F$) holds. Both follow from Theorem 3.45.12 with the smaller base $k(u)$, which has M by Example 3.45.13, part 3: $F = k(u)(w)$ and $E = k(u)(w^p)$ are dense and purely transcendental over $k(u)$, with $s = 1$. So the example does not show that M fails. It shows that the proof cannot go from M($E$) to M($F$) along a dense purely inseparable extension, and that another base can help.
6. The field $E$ is not defectless. The extension $F/E$ is purely inseparable, so the valuation of $E$ has only one extension to $F$. The extension is immediate by Lemma 3.45.5, part 2, and it has degree $p$, so it has defect $p$. This agrees with Remark 3.45.15 below.

### Relation to the literature

We compared the proof with the paper [KK09] of Knaf and Kuhlmann, "Every place admits local uniformization in a finite extension of the function field", Advances in Mathematics 221 (2009), in the arXiv version math/0702856v1, whose numbering we use.

Theorem 1.5 of [KK09] says, in its first part: let $(F|K, P)$ be a valued function field such that $(F, P)$ lies in the completion of a subfunction field $(F_0, P|_{F_0})$, where $P|_{F_0}$ is an Abhyankar place of $F_0|K$, $vF_0/vK$ is torsion free and $F_0P|KP$ is separable; if $P|_K$ is the identity of $K$, then $P$ is strongly smoothly $K$-uniformizable. Here "strongly smoothly $R$-uniformizable" means: for each finite set $Z \subseteq \mathcal{O}_P$ there is an $R$-model $X$ of $F|K$ that is smooth over $\operatorname{Spec} R$ at the center $x$ of $P$, with $Z \subseteq \mathcal{O}_{X, x}$. Proposition 3.11 of [KK09] says: let $(L|K, P)$ be a finitely generated, separable extension within the completion of $(K, P)$; then $P$ is strongly smoothly $\mathcal{O}_K$-uniformizable.

Each step of the proof of Theorem 3.45.12 is in [KK09].

1. The proof of [KK09, Proposition 3.11] treats the transcendental part by induction on the transcendence degree, with [KK09, Lemmas 2.17 and 3.9 and Corollary 3.6]. Lemma 2.18 of [KK09] is the case of one variable of Lemma 3.45.9, for finitely many polynomials at once. It uses another normalization: the values of the nonzero terms are distinct and the new variable has the value $0$. Lemma 3.45.9 asks for $\nu(t) > 0$ and an inequality, because a state needs $t$ in the maximal ideal.
2. The proof of [KK09, Proposition 3.11] then says that $L$ lies in the henselization of $K(T)$, because $L|K(T)$ is separable algebraic and $L$ lies in the completion of $K(T)$. This is Lemma 3.45.11.
3. Lemma 3.7 of [KK09] (a place is strongly smoothly $\mathcal{O}_L$-uniformizable if and only if $(F, P)$ lies in the absolute inertia field of $(L, P)$) has the role of Lemma 3.45.8.
4. The proof of [KK09, Theorem 1.5] applies Proposition 3.11 to $F|F_0$, and then makes the elements of a finite set monomials over $F_0$, with the local uniformization of Abhyankar places of Knaf and Kuhlmann [KK05] and [KK09, Proposition 3.5]. This is the monomial argument of Proposition 3.45.10 and Lemma 3.45.8.

The statement with M($E$) for a general base $E$ was not found in [KK09]. Theorem 1.5 states the combination only for an Abhyankar base $F_0$, and Proposition 3.11 gives smooth models over $\mathcal{O}_K$ and not monomials over a base. So Theorem 3.45.12 is new only in this sense: its conclusion M($F$) from M($E$) for a general base $E$. Its conclusion on local uniformization is not new: Lemma 3.45.6 gives local uniformization of $E$ from M($E$), and then [KK09, Proposition 3.11] for $F/E$ and [KK09, Proposition 3.5, case 2, with $R = k$] give local uniformization of $F$.

There is one more difference. Theorem 1.5 of [KK09] has no hypothesis that $F/F_0$ is separable. Its proof gets separability from the Abhyankar property: the base $F_0$ is defectless by the generalized stability theorem of Kuhlmann, and $F/F_0$ is immediate, hence separable by [KK09, Lemma 3.12]: "Every immediate extension of a defectless field is separable." This third property of the base is the reason for the separability hypothesis of Theorem 3.45.12. A general base $E$ with M($E$) need not be defectless (Example 3.45.14, part 6).

**Remark 3.45.15 (a defectless base).** Let $E$ be dense in $F$, and let $(E, \nu)$ be a defectless field. Then hypothesis 2 of Theorem 3.45.12 holds automatically. Indeed $F/E$ is immediate by Lemma 3.45.5, part 2, so it is separable by [KK09, Lemma 3.12]. A finitely generated separable field extension is separably generated (the criterion of MacLane; see [Mat, Section 26]). So the separability hypothesis matters only for bases that are not defectless.

This statement is not in Lean.

**Question 3.45.16 (the dense purely inseparable case).** Let $(F, \nu)$ be a valued function field of rank one over a field $k$ of characteristic $p$, let $E \subseteq F$ be dense with M($E$), and let $F = E(z)$ with $z^p \in E$ and $z \notin E$. Does M($F$) hold?

Status: open.

In Example 3.45.14 the answer is yes, because another base exists. We do not know an argument that works from $E$ alone.

Section 9.72 studies the question, and it stays open. Each dense step lies in the completion of its base and is given by an element of $(E \cap \hat E^p) \setminus E^p$ (Lemma 9.72.1). For $k$ perfect, $F$ is the top of such a step if and only if $[\hat F : \hat F^p] < [F : F^p]$ (Proposition 9.72.2). The answer is yes when the value group is $\mathbb{Z}$ and the residue field is $k$, with $k$ perfect (Proposition 9.72.8). A condition on one state of $E$ gives M($F$) (Theorem 9.72.10). In Target T5 the question gives nothing at full $p$-degree (Corollary 9.72.4), and on the deficient fields of the class (O) that are not bi-closed it has a test for a negative answer (Corollary 9.72.14). The condition (T) of Theorem 9.72.10 holds in Example 3.45.14 (Corollary 9.78.10), and Section 9.78 follows the question down the Frobenius ladder of (O1-bi, disc) (Theorem 9.78.6).

### The polynomial extension of a state

Steps 2 and 4 of the proof of Proposition 3.45.10 use neither density nor the choice of $\mu$ and $c$. The next lemma states them for a general state, so that other proofs can cite them (Theorem 3.58.7).

**Lemma 3.45.17 (the polynomial extension of a state).** Let $(F, \nu)$ be a valued function field over $k$, and let $E$ be a field with $k \subseteq E \subseteq F$. Let $(R_E, D_E)$ be a state of $E$, let $\mathfrak{m}$ be the maximal ideal of $R_E$, and let $t_1, \dots, t_s \in F$ be algebraically independent over $E$ with $\nu(t_i) > 0$. Then $R' = R_E[t]_{(\mathfrak{m}, t)}$ is a regular local ring of dimension $\dim R_E + s$, essentially of finite type over $k$, with fraction field $E(t)$, dominated by $\nu$, and $(R', D_E)$ is a state of $E(t)$. Each regular system of parameters of $R_E$, together with $t_1, \dots, t_s$, is a regular system of parameters of $R'$. Elements comparable for divisibility in $R_E$ stay comparable in $R'$, and $R_E^\times \subseteq R'^\times$.

Status: elementary. It is Steps 2 and 4 of the proof of Proposition 3.45.10, written as a lemma. Reading status: this lemma was added after the reading inside the project (research notes, full-reading-2-chapter3), at the request of that reading. The reading checked Steps 2 and 4 of the proof of Proposition 3.45.10 line by line and found no false step. The proof below is the proof of Step 2 there, for elements $t_i$ of positive value in place of the elements of Lemma 3.45.9. An outside expert has not read it. Chapter 10 proves the case $s = 1$ again in full (Theorem 10.5.2 and Lemma 10.5.4), and Remark 10.5.5 lists the points that the short proof below leaves out.

Lean: the case $s = 1$ without the dimension formula is `Singularity.PolynomialState.exists_isState_polynomial` (tamnd/singularity-lean#700). It gives the state $(R', D_E \cup \{t_1\})$ of $E(t_1)$, with $R_E \subseteq R'$, and `Singularity.IsState.mono` gives the state $(R', D_E)$. The Lean proof of Theorem 3.58.7 uses it (tamnd/singularity-lean#717). The case $s = 1$ with the dimension formula and the full regular system of parameters is `Singularity.T9PolynomialState.exists_isState_polynomial_regular` with `Singularity.T9PolynomialState.isRegularSystemOfParameters_union_var` (tamnd/singularity-lean#729). The case $s \ge 2$ is not in Lean.

*Proof.* By Definition 3.45.1, part 3, $(E(t), \nu)$ is a valued function field over $k$. The $t_i$ are algebraically independent over $E$, so $R_E[t]$ is a polynomial ring in $s$ variables over $R_E$. The ideal $(\mathfrak{m}, t)$ is maximal, with quotient the residue field $\kappa$ of $R_E$. Let $d = \dim R_E$ and let $x_1, \dots, x_d$ be a regular system of parameters of $R_E$. The maximal ideal of $R'$ is generated by the $d + s$ elements $x_1, \dots, x_d, t_1, \dots, t_s$. A chain of primes $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_d$ of $R_E$ gives the chain
$$\mathfrak{p}_0 R_E[t] \subsetneq \dots \subsetneq \mathfrak{p}_d R_E[t] = \mathfrak{m} R_E[t] \subsetneq (\mathfrak{m}, t_1) \subsetneq \dots \subsetneq (\mathfrak{m}, t_1, \dots, t_s)$$
of primes of $R_E[t]$: the quotients are the domains $(R_E/\mathfrak{p}_i)[t]$ and $\kappa[t_{j+1}, \dots, t_s]$. So $\dim R' \ge d + s$, and $R'$ is a regular local ring of dimension $d + s$ with the regular system of parameters $x_1, \dots, x_d, t_1, \dots, t_s$. If the $x_j$ are chosen to contain $D_E$, then $D_E$ is a subset of a regular system of parameters of $R'$. Write $R_E = C_{\mathfrak{q}}$ with $C$ a finitely generated $k$-algebra. Then $R'$ is a localization of $C[t]$ at a prime ideal, so it is essentially of finite type over $k$. Its fraction field is $E(t)$. On $R_E[t]$ we have $\nu \ge 0$, because $R_E \subseteq \mathcal{O}_E$ and $\nu(t_i) > 0$. And $\nu > 0$ on $(\mathfrak{m}, t)$, because $\mathfrak{m} \subseteq \mathfrak{m}_E$. So $(\mathfrak{m}, t) \subseteq \mathfrak{m}_F \cap R_E[t]$, and the two ideals are equal, because $(\mathfrak{m}, t)$ is maximal and $1 \notin \mathfrak{m}_F$. The elements of $R_E[t] \setminus (\mathfrak{m}, t)$ have the value $0$, so $R' \subseteq \mathcal{O}_F$, and as in Step 3 of the proof of Lemma 3.45.7, $\nu$ dominates $R'$. So $(R', D_E)$ is a state of $E(t)$. Finally $R_E \subseteq R'$. If $a \mid b$ in $R_E$, then $b/a \in R_E \subseteq R'$, so $a \mid b$ in $R'$. A unit of $R_E$ is a unit of $R'$ by rule (D). $\square$

### What this section does not prove

- It does not prove M($F$) for a field $F$ where no dense subfield $E$ with M($E$) and with $F/E$ separably generated is known. The theorem moves M from $E$ to $F$; it does not make M. In this section M is proved only for $k(u)$ with the $u$-adic valuation and for the fields that Theorem 3.45.12 gives from it, as in Examples 3.45.13 and 3.45.14.
- It does not treat the dense purely inseparable case. Question 3.45.16 is open.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ and transcendence degree 4 or more. Conjecture 2.3.1 is open.
- It gives no new case of local uniformization. When M($E$) holds, local uniformization of $F$ also follows from [KK09, Propositions 3.11 and 3.5].
- Only Definition 3.45.4, parts 1 to 3 of Lemma 3.45.5, Lemma 3.45.6, the case $s = 1$ of Lemma 3.45.9, Proposition 3.45.10, Theorem 3.45.12 for the conclusion M($F$), and the case $s = 1$ of Lemma 3.45.17 without the dimension formula are in Lean. No other statement of this section is in Lean.

### Exercises

1. In Example 3.45.13 take $g = Y^3 - u^3$. Find $\mu$ and $c$ as in the proof of Lemma 3.45.9, and write $g(w)$ as a monomial of $(k[u, t]_{(u, t)}, \{u\})$. Treat the case $p = 3$ and the case $p \ne 3$, and explain why the values of $g(w)$ differ.
2. Let $p \ne 2$, let $K = k(u)$ with the $u$-adic valuation, and let $F = K(a)$ with $a^2 = u$ and $\nu(a) = 1/2$. Show that $K$ is not dense in $F$, and that $F$ does not embed in $K^h$ over $K$ with the valuations. Which hypothesis of Lemma 3.45.11 fails?
3. Show that the products $ab'$ and $a'b$ in Step 5 of the proof of Proposition 3.45.10 are needed: find a state $(A, D)$ and two monomials of $(A, D)$ with the same value that do not divide each other in $A$.

### Status

- Definitions 3.45.1 to 3.45.4 and Lemmas 3.45.5 and 3.45.6 are elementary. We prove them here in full.
- Lemma 3.45.11 is known. We give the proof, with Krasner's lemma (Volume 5, Lemma 4.10.1) as input.
- Lemmas 3.45.7, 3.45.8 and 3.45.9, Proposition 3.45.10 and Theorem 3.45.12 are a result of this project. The proofs are new, and they are not yet in a journal. They are new only in the sense of the part "Relation to the literature": each step of the proof of Theorem 3.45.12 is in [KK09], and the statement with M($E$) for a general base was not found there. The proofs use the cited facts on henselizations. The proofs were read inside the project only. An outside expert has not yet read them.
- Examples 3.45.13 and 3.45.14 are computed by hand. Remark 3.45.15 follows from [KK09, Lemma 3.12]. Question 3.45.16 is open.
- Lemma 3.45.17 is elementary. It states Steps 2 and 4 of the proof of Proposition 3.45.10 as a lemma.
- A reading inside the project (research notes, full-reading-2-chapter3) checked the facts (a) to (f) and their two consequences, Lemmas 3.45.5 to 3.45.9, Proposition 3.45.10 and Lemma 3.45.11 line by line. It found no false step. It did not compare the quoted facts with the sources. Lemma 3.45.17 was added after this reading, at its request. An outside expert has not read these proofs.
- Definition 3.45.4, parts 1 to 3 of Lemma 3.45.5, and Lemma 3.45.6 (tamnd/singularity-lean#683) are in Lean. The case $s = 1$ of Lemma 3.45.17, without the dimension formula, is in Lean (tamnd/singularity-lean#700), and the Lean proof of Theorem 3.58.7 uses it (tamnd/singularity-lean#717). Lemma 3.45.9 for $s = 1$, Proposition 3.45.10 and Theorem 3.45.12 for the conclusion M($F$) are in Lean (tamnd/singularity-lean#700). The Lean proof of Theorem 3.45.12 is a part of the Lean milestone for Target T4 (tamnd/singularity-lean#676), and the Lean proof of Target T4 in the form with $t_1 \in F$ is complete (Theorem 8.10.4, tamnd/singularity-lean#777). The other statements are not in Lean, and the map has no nodes for the new statements yet.

### Notes and references

The method is the method of Knaf and Kuhlmann [KK09]. The example of Example 3.45.14 goes back to F. K. Schmidt, Mehrfach perfekte Körper, Math. Ann. 108 (1933); it is the standard example of a discrete valuation ring whose completion is not separable over it.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5, Proposition 3.11, Lemmas 2.17, 2.18, 3.7 and 3.12, Proposition 3.5 and Corollary 3.6, in the numbering of the arXiv version, for the comparison and for Remark 3.45.15. No proof of Lemmas 3.45.7 to 3.45.11 uses them.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Named in the comparison only.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hölder's theorem, the henselization of a valued field and its properties, Hensel's lemma for complete fields of rank one, and the valuation ring of the henselization (facts (a), (b) and (f)).
- [EP05] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma for complete fields of rank one (Section 1.3), and Krasner's lemma (Chapter 4), as a second reference for facts (b) and (c).
- [Stacks] The Stacks project, the chapter on commutative algebra, the section on henselization. Used: facts (d) and (e).
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Section 18.6. Used: fact (d).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Theorem 15.1 (the dimension of a flat local extension), Theorem 20.3 (a regular local ring is factorial), and Section 26 (separably generated extensions).
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry. Used: Corollary 13.13, the finiteness of the integral closure, in Lemma 3.45.7.
