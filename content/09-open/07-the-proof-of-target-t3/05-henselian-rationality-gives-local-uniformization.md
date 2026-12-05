---
title: Henselian rationality gives local uniformization
nodes: []
sources: [Kuh10, Har, Kuh-book, Stacks, EGA4, Mat, Eis95, KK09, Ful93]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Henselian rationality gives local uniformization

This section proves part 3 of Theorem 7.1.3: if HR($F$) holds, then M($F$) holds, and $\nu$ has local uniformization on $F$. Section 7.1 took this part from Chapter 3 and did not write it again. Here we write it in full, for a student, and we check each step. When the value group $\Gamma_F$ is not finitely generated, all proofs are in this section, except for the results of the literature that we quote. Each field of Target T3 has this property (Corollary 7.5.23). So for the fields of Target T3 the proof of part 3 is complete here, up to the quoted results.

The statements restate Definitions 3.45.2, 3.45.3, 3.46.1, 3.46.7 and 3.50.1, Lemmas 3.45.6, 3.45.7, 3.45.8, 3.45.11, 3.46.2, 3.46.6, 3.46.8, 3.46.9, 3.46.10, 3.46.12, 3.46.13, 3.47.3, 3.47.4, 3.47.6, 3.50.2, 3.50.3, 3.50.6 and 5.5.7, Propositions 3.46.11, 3.46.14, 3.47.5, 3.47.7, 3.50.5 and 3.50.7, Theorem 3.47.2 in case (a), and a part of Theorem 3.46.15. Each statement names its source. Three results of the literature enter: the generalized stability theorem of Kuhlmann [Kuh10, Theorem 1.1], facts on MacLane-Vaquié chains in the form of Nart [Nar21], and a lemma of Nart and Novacoski [NN, Section 7]. We state each of them exactly, with its source, and we mark it as quoted. The proof of case (a) does not use them: Corollary 5.12.4, part 1, and the limit step in rank one (Lemma 7.5.45) replace them. The section also has new results: a criterion for $F \subseteq K^h$ (Lemma 7.5.7), the étale lift (Corollary 7.5.8), a short proof that a value group that is not finitely generated gives an infinite chain (Proposition 7.5.22), the property M of $k(x, t)$ when a field of the Setting is only finite over it (Proposition 7.5.44), the limit step in rank one with an elementary proof (Lemma 7.5.45, with the example of Remark 7.5.46), and a direct route from HR($F$) to local uniformization that does not pass through M (Proposition 7.5.38 and Corollary 7.5.39).

This section is item C7 of the checklist of tamnd/singularity-handbook#715: a full check of the proof of Theorem 3.47.2 in case (a). Remark 7.5.42 lists each step that we checked, each gap and each repair.

### Why HR gives M

Let $(F, \nu)$ be in the Setting, and assume HR($F$). So there are $x_1, \dots, x_m, t \in F$ with values $\nu(x_i)$ that are linearly independent over $\mathbb{Q}$, and $F$ lies in the henselization of $E' = k(x, t)$. The proof that M($F$) holds has two parts, and they are very different.

The first part is about the rational function field $E'$. Here $\nu$ is a valuation of $k(x)(t)$, and on $k(x)$ it is the monomial valuation with independent values. So $\nu$ is a valuation of the polynomial ring $k(x)[t]$, and key polynomials describe it. When $\Gamma_F$ is not finitely generated, the key polynomials form an infinite chain $Q_1, Q_2, \dots$ of an elementary kind: each $Q_{j+1}$ is a perturbation of $Q_j^{e_j}$ by a monomial. Each relation $Q_{j+1} \approx Q_j^{e_j} - c_jM_j$ is a binomial relation in the values. A toric chart that respects these relations is a regular local ring $R$ in which a given finite set of polynomials becomes a set of monomials times units, with the exponents ordered as the values. This gives M($E'$). The hard input is the claim that the chain has no limit step. It uses the defectless base (Corollary 5.12.4) and the limit step in rank one (Lemma 7.5.45).

The second part moves M from $E'$ to $F$. Since $F \subseteq E'^h$, the field $F$ is, locally, an étale extension of $E'$. A regular local ring $S$ of $E'$ gives the regular local ring $R'$ of $F$ that lies over $S$ inside the henselization $S^h$. The regular system of parameters of $S$ stays a regular system of parameters of $R'$, and units stay units. So monomials stay monomials. This part is pure commutative algebra.

M($F$) gives local uniformization with one more short step (Lemma 7.5.3). The last subsection shows that local uniformization alone needs less: it goes up from $E'$ to $F$ by the second part, and we do not need M for it. But Target T3 asks for M($F$), and the converse direction, from M to HR, needs M. So the main line keeps M.

### Setting and notation

We use the Setting of Definition 7.1.1, the invariants $s$ and $d$, and the notions HR and M of Section 7.1. In this section $k$ is an algebraically closed field of characteristic $p > 0$, and all valued fields are valued function fields over $k$ in the sense of Definition 3.45.1: a finitely generated field extension $F$ of $k$ with a valuation $\nu$ that is trivial on $k$. We write $\mathcal{O}_F$, $\mathfrak{m}_F$, $\kappa_F$ and $\Gamma_F$ for the valuation ring, its maximal ideal, the residue field and the value group. When the rank is one, the values are real numbers. For elements $x_1, \dots, x_r$ and $a \in \mathbb{Z}^r$ we write $x^a = x_1^{a_1} \cdots x_r^{a_r}$. For $b, b' \in \mathbb{Z}^r$ we write $b \ge b'$ if $b_j \ge b'_j$ for each $j$.

Local uniformization of $\nu$ is Volume 3, Definition 4.1.1. An *affine model* of $F/k$ is a finitely generated $k$-subalgebra $B \subseteq F$ with fraction field $F$. By Volume 3, Proposition 4.1.6, $\nu$ has local uniformization if and only if this holds: for each finite set $Z \subseteq \mathcal{O}_F$ there is an affine model $B'$ with $Z \subseteq B' \subseteq \mathcal{O}_F$ such that the local ring $B'_{\mathfrak{m}_F \cap B'}$ is regular. We call this the *affine form* of local uniformization, and we write LU($F$) for it.

A local ring $A$ is *essentially of finite type* over $k$ if $A = B_{\mathfrak{q}}$ for a finitely generated $k$-algebra $B$ and a prime $\mathfrak{q}$ of $B$. A local domain $A \subseteq F$ is *dominated* by $\nu$ if $A \subseteq \mathcal{O}_F$ and $\mathfrak{m}_F \cap A = \mathfrak{m}_A$.

### States and the property M

**Definition 7.5.1 (states, monomials, later states, M).** Let $(F, \nu)$ be a valued function field over $k$.

1. A *state* of $F$ is a pair $(A, D)$. Here $A \subseteq F$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$. The set $D = \{x_1, \dots, x_r\}$ is a part of a regular system of parameters of $A$. It can be empty.
2. A *monomial* of $(A, D)$ is an element $vx^a$ of $F^\times$ with $v \in A^\times$ and $a \in \mathbb{Z}^r$. Negative exponents are allowed.
3. For $a, b \in F^\times$, $a$ *divides* $b$ in $A$, written $a \mid b$, if $b/a \in A$. A set $\Sigma \subseteq F^\times$ is *totally ordered by divisibility* in $A$ if $a \mid b$ or $b \mid a$ for all $a, b \in \Sigma$.
4. A state $(A', D')$ is *later* than $(A, D)$ if $A \subseteq A'$ and each element of $D$ is a monomial of $(A', D')$. A passage to a later state is a *move*.
5. M($F$) is this statement: $F$ has a state, and for each state $(A_0, D_0)$ of $F$ and each finite set $\Sigma \subseteq F^\times$ there is a state $(A, D)$ later than $(A_0, D_0)$ such that each element of $\Sigma$ is a monomial of $(A, D)$ and $\Sigma$ is totally ordered by divisibility in $A$.

This is Definitions 3.45.2 and 3.45.3.

Lean: part 5 is `Singularity.HasPropertyM k V` (on `main`), with parts 1 to 4 as `Singularity.IsState`, `Singularity.IsMonomial`, `Singularity.DividesIn`, `Singularity.IsTotallyOrderedByDivisibility` and `Singularity.IsLaterState`.

Products and quotients of monomials of $(A, D)$ are monomials of $(A, D)$. Three rules are used again and again. Let $(A, D)$ be a state.

- (U) If $x \in A$ and $\nu(x) = 0$, then $x \in A^\times$. Proof: $x \notin \mathfrak{m}_F$, so $x \notin \mathfrak{m}_F \cap A = \mathfrak{m}_A$.
- (C) Let $a, b \in F^\times$ be comparable for divisibility in $A$, with $\nu(a) \le \nu(b)$. Then $a \mid b$. Proof: if $b \mid a$, then $a/b \in A \subseteq \mathcal{O}_F$ and $\nu(a/b) \le 0$, so $\nu(a/b) = 0$, and $a/b \in A^\times$ by (U). So $b/a \in A$. In particular, an element $x$ with $\nu(x) \ge 0$ that is comparable with $1$ lies in $A$.
- (D) If $A \subseteq A'$ and both rings are dominated by $\nu$, then $A^\times \subseteq A'^\times$, because a unit of $A$ has the value $0$. So if each element of $D$ is a monomial of $(A', D')$, then each monomial of $(A, D)$ is a monomial of $(A', D')$.

The divisibility order on a set of monomials is finer than the order of the values: if $a \mid b$, then $\nu(a) \le \nu(b)$. M asks that the two orders agree on $\Sigma$ in a good chart. This is the multiplicative form of the statement that a finite set of functions becomes a set of monomials with comparable exponents. A move is a change of chart, for instance a blowing up in a monomial center.

**Example 7.5.2 (one move).** Let $F = k(u, y)$, and let $\nu$ be the monomial valuation with $\nu(u) = 1$ and $\nu(y) = \sqrt 2$: the value of $\sum c_{ab}u^ay^b$ is the least $a + b\sqrt 2$ with $c_{ab} \ne 0$. Let $A_0 = k[u, y]_{(u, y)}$ and $D_0 = \{u, y\}$. Then $(A_0, D_0)$ is a state. The set $\Sigma = \{u, y\}$ is not totally ordered by divisibility in $A_0$, because $y/u \notin A_0$ and $u/y \notin A_0$. Put $y' = y/u$, so $\nu(y') = \sqrt 2 - 1 > 0$, and let $A = k[u, y']_{(u, y')}$ and $D = \{u, y'\}$. The valuation is the monomial valuation in $(u, y')$ with the independent values $1$ and $\sqrt 2 - 1$, so $\nu$ dominates $A$, and $(A, D)$ is a state. We have $u, y = uy' \in A$, and the elements of $k[u, y]$ outside $(u, y)$ have the value $0$, so they are units of $A$ by (U). So $A_0 \subseteq A$. The elements $u$ and $y = uy'$ are monomials of $(A, D)$, so $(A, D)$ is later than $(A_0, D_0)$, and $u \mid y$ in $A$. This move is the first step of the Euclidean algorithm for $(1, \sqrt 2)$. For a larger $\Sigma$ the algorithm goes on. Since $\sqrt 2$ is irrational, it never stops by itself, and M only asks for finitely many steps for a given finite set.

Status: elementary. New in this text, with no check by a second person.

This statement is not in Lean.

**Lemma 7.5.3 (M gives local uniformization).** Let $(F, \nu)$ be a valued function field over $k$ with M($F$). Then LU($F$) holds: for each finite set $Z \subseteq \mathcal{O}_F$ there is an affine model $B'$ of $F/k$ with $Z \subseteq B' \subseteq \mathcal{O}_F$ such that $B'_{\mathfrak{m}_F \cap B'}$ is regular. So $\nu$ has local uniformization.

Status: elementary. This is Lemma 3.45.6. The Lean proof is complete.

Lean: `Singularity.hasLocalUniformization_of_hasPropertyM` (tamnd/singularity-lean#683; the conclusion is `Singularity.HasLocalUniformization`, the affine form of Volume 3, Proposition 4.1.6)

The idea. Put $1$ into the set $\Sigma$ together with $Z$. Then rule (C) puts $Z$ into the regular ring $A$ of the later state. The ring $A$ is the local ring of an affine model at the center of $\nu$, and we may add $Z$ to the generators of the model.

*Proof.* Let $Z \subseteq \mathcal{O}_F$ be finite, and let $\Sigma = \{1\} \cup (Z \setminus \{0\})$. By M($F$) there is a state $(A_0, D_0)$, and there is a later state $(A, D)$ in which $\Sigma$ is totally ordered by divisibility. Each $z \in Z \setminus \{0\}$ has $\nu(z) \ge 0$ and is comparable with $1$, so $z \in A$ by (C). Thus $Z \subseteq A$.

Write $A = C_{\mathfrak{p}}$ with $C$ a finitely generated $k$-algebra and $\mathfrak{p}$ a prime of $C$. Let $B$ be the image of $C$ in $A$ and $\mathfrak{q} = \mathfrak{m}_A \cap B$. Then $B$ is a finitely generated $k$-algebra with $B \subseteq A$. The image of $C \setminus \mathfrak{p}$ consists of units of $A$, so it lies in $B \setminus \mathfrak{q}$, and $A = B_{\mathfrak{q}}$. Since $\nu$ dominates $A$, $\mathfrak{q} = \mathfrak{m}_F \cap B$.

Let $B' = B[Z]$. It is finitely generated over $k$, and $B \subseteq B' \subseteq A \subseteq \mathcal{O}_F$, so $B'$ is an affine model with $Z \subseteq B'$. Let $\mathfrak{q}' = \mathfrak{m}_F \cap B'$. The elements of $B \setminus \mathfrak{q}$ lie in $B' \setminus \mathfrak{q}'$, so $A = B_{\mathfrak{q}} \subseteq B'_{\mathfrak{q}'}$. An element of $B' \setminus \mathfrak{q}'$ lies in $A$ and has the value $0$, so it is a unit of $A$ by (U). So $B'_{\mathfrak{q}'} \subseteq A$. Thus $B'_{\mathfrak{q}'} = A$, and this ring is regular. $\square$

The same three paragraphs prove a statement that we use in the last subsection: *if $A \subseteq \mathcal{O}_F$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$, dominated by $\nu$ and with $Z \subseteq A$, then there is an affine model $B'$ with $Z \subseteq B' \subseteq \mathcal{O}_F$ and $B'_{\mathfrak{m}_F \cap B'} = A$.* We call it the *model step*.

### Henselizations

We use the following standard facts. We quote them and do not prove them. Here $(K, \nu)$ is a valued field and $S$ is a local ring. We label them (Hen1) to (Hen6). The labels are different from the hypotheses H1 to H6 of Section 7.12.

- (Hen1) The henselization $(K^h, \nu)$ of $(K, \nu)$ is a henselian valued field extension with a universal property: each henselian valued field extension of $(K, \nu)$ receives exactly one embedding of $K^h$ over $K$ that respects the valuations. The extension $K^h/K$ is separable algebraic and immediate [Kuh-book]. This is fact (a) of Section 3.45.
- (Hen2) A complete valued field of rank one is henselian. A valuation of a henselian field has exactly one extension to an algebraic closure [Kuh-book]. This is fact (b) of Section 3.45.
- (Hen3) Krasner's lemma. Let $H$ be henselian, inside an algebraically closed valued field $\Omega$. Let $\alpha \in \Omega$ be separable algebraic over $H$, and let $\beta \in \Omega$ be algebraic over $H$ with $\nu(\beta - \alpha) > \nu(\alpha - \alpha')$ for each conjugate $\alpha' \ne \alpha$ of $\alpha$ over $H$. Then $H(\alpha) \subseteq H(\beta)$. This is fact (c) of Section 3.45, with a proof in Volume 5, Lemma 4.10.1.
- (Hen4) The henselization $S \to S^h$ is a local homomorphism to a henselian local ring, and each local homomorphism from $S$ to a henselian local ring factors through it in exactly one way. The ring $S^h$ is a filtered colimit of local rings of étale $S$-algebras. If $S$ is Noetherian, then so is $S^h$, the map $S \to S^h$ is faithfully flat, $\mathfrak{m}_SS^h = \mathfrak{m}_{S^h}$, and the residue fields agree. If $S$ is a Noetherian normal local domain, then $S^h$ is a normal domain [Stacks, the section on henselization], [EGA4, Section 18.6]. This is fact (d) of Section 3.45.
- (Hen5) Henselization commutes with filtered colimits of local rings along local maps [Stacks]. The valuation ring of $K^h$ is the henselization of $\mathcal{O}_K$ [Kuh-book]. These are facts (e) and (f) of Section 3.45.
- (Hen6) Let $B \to A$ be a ring map of finite presentation with $B$ Noetherian, and let $\mathfrak{q}$ be a prime of $A$ at which the map is flat and unramified. Then there is $s \in A \setminus \mathfrak{q}$ such that $A_s$ is étale over $B$ [EGA4, Section 17.6], [Stacks, the section on étale ring maps]. If $A$ is étale over $B$, $H_0$ is a henselian local ring and $B \to H_0$ is a local map, then each map of $B$-algebras $A \to \kappa(H_0)$ lifts to exactly one map of $B$-algebras $A \to H_0$ [EGA4, Section 18.5], [Stacks, the section on henselian local rings].

Two consequences follow at once. Let $S$ be Noetherian. The map $S \to S^h$ is flat with the closed fiber $\kappa(S)$, so $\dim S^h = \dim S$ [Mat, Theorem 15.1]. By flatness, $\mathfrak{m}_{S^h}/\mathfrak{m}_{S^h}^2 = \mathfrak{m}_S/\mathfrak{m}_S^2$. So $S$ and $S^h$ have the same dimension and embedding dimension, and $S$ is regular exactly when $S^h$ is. Second, a regular local ring is factorial [Mat, Theorem 20.3], so it is a normal domain.

**Lemma 7.5.4 (the ring of $F$ inside $S^h$).** Let $(K, \nu)$ be a valued function field over $k$. Let $S \subseteq \mathcal{O}_K$ be a normal local domain, essentially of finite type over $k$, with fraction field $K$ and dominated by $\nu$. Let $\iota \colon S^h \to \mathcal{O}_{K^h}$ be the local map of (Hen4) for the local inclusion $S \subseteq \mathcal{O}_{K^h}$.

1. The map $\iota$ is injective. We identify $S^h$ with its image, and we let $L$ be its fraction field.

Let $F$ be a finite extension of $K$ with $F \subseteq L$, with the restriction of $\nu$. Let $S'$ be the integral closure of $S$ in $F$, let $\mathfrak{n} = \mathfrak{m}_F \cap S'$, and let $R' = S'_{\mathfrak{n}}$. Then:

2. $R'$ is a normal local domain, essentially of finite type over $k$, with fraction field $F$, dominated by $\nu$, and $R' \subseteq S^h$.
3. $S^h$ is also the henselization of $R'$.
4. $R' = S^h \cap F$, and $\mathfrak{m}_SR' = \mathfrak{m}_{R'}$.
5. If $S$ is regular, then $R'$ is regular, and each regular system of parameters of $S$ is a regular system of parameters of $R'$.

Status: a claim with a written proof. This is Lemma 3.45.7. Its proof in Section 3.45 had a line by line reading inside the project. This text checked it again for item C7 and had no check by a second person. No outside expert has read it.

This statement is not in Lean.

The idea. An element of $S^h$ comes from an étale algebra, so it is algebraic over $S$. This gives part 1. The ring $R'$ sits in $S^h$ because $S^h$ is normal. Both $S$ and $R'$ then have the same henselization, and faithful flatness transfers ideals from $S^h$ back to $R'$.

*Proof.* Step 1 (elements of $S^h$ are algebraic). Let $A$ be a Noetherian local domain with fraction field $Q$, and let $b \in A^h$. We show that $P(b) = 0$ for a nonzero $P \in A[X]$. By (Hen4), $b$ is the image of some $b'$ in a local ring $B_{\mathfrak{q}}$ of an étale $A$-algebra $B$. The $Q$-algebra $Q \otimes_A B$ is étale of finite type over a field, so it is a finite product of finite separable field extensions of $Q$. Its localization $Q \otimes_A B_{\mathfrak{q}}$ is a product of some factors, so it is finite over $Q$. So there are a nonzero $P \in A[X]$ and a nonzero $c \in A$ with $cP(b') = 0$. In $A^h$ we get $cP(b) = 0$. The map $A \to A^h$ is flat, so multiplication by $c \ne 0$ is injective on $A^h$, and $P(b) = 0$.

Step 2 (part 1). By (Hen4), $S^h$ is a domain. So the kernel $\mathfrak{p}$ of $\iota$ is prime, and $\mathfrak{p} \cap S = 0$, because $\iota$ is the identity on $S$. Assume $b \in \mathfrak{p}$ with $b \ne 0$. Take $P \ne 0$ with $P(b) = 0$ of least degree (Step 1). If $P(0) = 0$, then $P = XP_1$ and $bP_1(b) = 0$ gives $P_1(b) = 0$, against the choice of $P$. So $P(0) \ne 0$. But $P(0) = P(0) - P(b)$ is a multiple of $b$, so $P(0) \in \mathfrak{p} \cap S = 0$. This is a contradiction, and $\mathfrak{p} = 0$.

Step 3 (part 2). Write $S = C_{\mathfrak{q}}$ with $C$ a finitely generated $k$-domain. The integral closure $C'$ of $C$ in $F$ is a finite $C$-module [Eis95, Corollary 13.13], and $S'$ is its localization at $C \setminus \mathfrak{q}$. So $S'$ is finite over $S$, and $R'$ is essentially of finite type over $k$. Each element of $F$ has the form $a/c$ with $a \in S'$ and $c \in S \setminus \{0\}$, so $F$ is the fraction field of $S'$ and of $R'$. The ring $R'$ is normal, as a localization of a normal domain. The ring $S^h$ is normal with fraction field $L \supseteq F$, and the elements of $S'$ are integral over $S$. So $S' \subseteq S^h$. The map $\iota$ is local, so $\mathfrak{m}_{S^h} \cap S' = \mathfrak{m}_{K^h} \cap S' = \mathfrak{n}$. So the elements of $S' \setminus \mathfrak{n}$ are units of $S^h$, and $R' \subseteq S^h$ with $\mathfrak{m}_{R'} \subseteq \mathfrak{m}_{S^h}$. Also $R' \subseteq \mathcal{O}_{K^h} \cap F = \mathcal{O}_F$. For $a \in S'$ and $c \in S' \setminus \mathfrak{n}$ we have $\nu(c) = 0$, so $a/c \in \mathfrak{m}_F$ exactly when $a \in \mathfrak{n}$. So $\nu$ dominates $R'$.

Step 4 (part 3). The inclusion $S \subseteq R'$ is local, because $\mathfrak{m}_S \subseteq \mathfrak{m}_F \cap S' = \mathfrak{n}$. By (Hen4) there is a local map $i \colon S^h \to R'^h$ over $S$, and the local inclusion $R' \subseteq S^h$ gives a local map $j \colon R'^h \to S^h$ over $R'$. The composite $j \circ i$ is a local endomorphism of $S^h$ over $S$, so it is the identity by the uniqueness in (Hen4). So $j$ is surjective. Its kernel is a prime, because $S^h$ is a domain, and it meets $R'$ in $0$. The ring $R'$ is a Noetherian normal local domain, so $R'^h$ is a domain, and Steps 1 and 2 for $A = R'$ show that the kernel is $0$. So $j$ is an isomorphism over $R'$.

Step 5 (part 4). By part 3 and (Hen4), $S^h$ is faithfully flat over $R'$. So $IS^h \cap R' = I$ for each ideal $I$ of $R'$. Let $x \in S^h \cap F$, and write $x = a/c$ with $a, c \in R'$. Then $a = cx \in cS^h \cap R' = cR'$, so $x \in R'$. By (Hen4) for $S$ and for $R'$, $\mathfrak{m}_SS^h = \mathfrak{m}_{S^h} = \mathfrak{m}_{R'}S^h$. So $\mathfrak{m}_SR' = \mathfrak{m}_SS^h \cap R' = \mathfrak{m}_{R'}S^h \cap R' = \mathfrak{m}_{R'}$.

Step 6 (part 5). If $S$ is regular, then $S^h$ is regular by the first consequence. By part 3, $S^h$ is the henselization of $R'$, so $R'$ is regular and $\dim R' = \dim S^h = \dim S$. A regular system of parameters of $S$ has $\dim S$ elements, and by part 4 it generates $\mathfrak{m}_{R'}$. So it is a regular system of parameters of $R'$. $\square$

**Lemma 7.5.5 (M goes up inside the henselization).** Let $(K, \nu)$ be a valued function field over $k$, and let $F \subseteq K^h$ be a finite extension of $K$, with the restriction of the valuation of $K^h$. If M($K$) holds, then M($F$) holds.

Status: a claim with a written proof. This is Lemma 3.45.8. Its proof in Section 3.45 had a line by line reading inside the project. This text checked it again for item C7 and had no check by a second person. No outside expert has read it.

Lean: `Singularity.T2Transfer.hasPropertyM_of_denseSubfield` (on `main`; Theorem 5.10.3, for a finite separable extension in which the smaller field is dense) with `Singularity.T2Assembly.finite_separable_dense_of_le_henselization` (on `main`; a finite extension inside the henselization has these properties, with the density of Lemma 4.5.1 as a hypothesis). In the setting of Target T3 with the smaller field $k(x, t)$, the two steps are joined in `Singularity.T3Assembly.hasPropertyM_of_le_henselization` (on `main`, tamnd/singularity-lean#720).

The idea. Each $s \in F$ is a unit $v_s$ times an element $s_0$ of $K$, because $K^h/K$ is immediate. Use M($K$) on the elements $s_0$. The regular ring $S$ that M($K$) gives can be taken so large that the elements $v_s^{\pm 1}$ and the generators of $F$ lie in $S^h$. Then the ring $R'$ of Lemma 7.5.4 has the same parameters as $S$, and it contains the $v_s^{\pm 1}$. So the monomials of $S$ become monomials of $R'$.

*Proof.* Step 1 (a directed family). Let $\mathcal{S}$ be the set of the local domains $S \subseteq \mathcal{O}_K$, essentially of finite type over $k$, with fraction field $K$ and dominated by $\nu$. Fix generators $f_1, \dots, f_r$ of $K/k$ in $\mathcal{O}_K$ (replace $f$ by $1/f$ if $\nu(f) < 0$). For a finite $T \subseteq \mathcal{O}_K$ let $C_T = k[T, f_1, \dots, f_r]$ and $S_T = (C_T)_{\mathfrak{m}_K \cap C_T}$. The elements of $C_T \setminus \mathfrak{m}_K$ are units of $\mathcal{O}_K$, so $S_T \subseteq \mathcal{O}_K$, and $S_T \in \mathcal{S}$. Each $S \in \mathcal{S}$ has the form $C_{\mathfrak{q}}$ with $C = k[h_1, \dots, h_n] \subseteq S$ and $\mathfrak{q} = \mathfrak{m}_K \cap C$. Given $S_1$ and $S_2$ in $\mathcal{S}$, let $T$ be the union of their generators $h_i$. Elements of $C_i \setminus \mathfrak{q}_i$ have the value $0$, so they are units of $S_T$. So $S_1, S_2 \subseteq S_T$, and these inclusions are local. So $\mathcal{S}$ is directed, and its union is $\mathcal{O}_K$. By (Hen5), $\mathcal{O}_{K^h}$ is the filtered colimit of the rings $S^h$, $S \in \mathcal{S}$.

Step 2 (the elements $s_0$). Let $\Sigma \subseteq F^\times$ be finite. Since $K^h/K$ is immediate (Hen1), for each $s \in \Sigma$ there is $s_0 \in K^\times$ with $\nu(s - s_0) > \nu(s)$: take $s_1 \in K$ with $\nu(s_1) = \nu(s)$ and $a \in \mathcal{O}_K$ with the residue of $s/s_1$, and put $s_0 = as_1$. Let $v_s = s/s_0$. Then $\nu(v_s - 1) > 0$, so $v_s^{\pm 1} \in \mathcal{O}_{K^h}$. Fix generators $e_1, \dots, e_l$ of $F/K$ in $\mathcal{O}_F$.

Step 3 (one ring $S_1$). By Step 1, there is one $S_1 \in \mathcal{S}$ such that the finitely many elements $e_j$ and $v_s^{\pm 1}$ are images of elements of $S_1^h$. If $S_1 \subseteq S$ with $S \in \mathcal{S}$, then the map $S_1^h \to \mathcal{O}_{K^h}$ factors through $S^h$, by the uniqueness in (Hen4). So the same elements are images of elements of $S^h$.

Step 4 (one use of M($K$)). Write $S_1 = (C_1)_{\mathfrak{q}_1}$ with $C_1 = k[h_1, \dots, h_n]$. Let $\Sigma_K$ consist of $1$, the elements $s_0$ and the nonzero $h_i$. M($K$) gives a state of $K$ and a later state $(S, D)$ in which $\Sigma_K$ is a set of monomials, totally ordered by divisibility. By (C), each nonzero $h_i$ lies in $S$, and by (U) the elements of $C_1 \setminus \mathfrak{q}_1$ are units of $S$. So $S_1 \subseteq S$. The ring $S$ is regular, so normal, and $S \in \mathcal{S}$. By Step 3 and Lemma 7.5.4, part 1, the elements $e_j$ and $v_s^{\pm 1}$ lie in $S^h \subseteq \mathcal{O}_{K^h}$. So $F$ lies in the fraction field of $S^h$.

Step 5 (the state of $F$). Let $R'$ be the ring of Lemma 7.5.4 for $S$ and $F$. By parts 2 and 5, $R'$ is regular, essentially of finite type over $k$, with fraction field $F$, dominated by $\nu$, and a regular system of parameters of $S$ that contains $D$ is a regular system of parameters of $R'$. So $(R', D)$ is a state of $F$. By part 4, $v_s^{\pm 1} \in S^h \cap F = R'$, so $v_s \in R'^\times$. Write $s_0 = wx^a$ with $w \in S^\times$. Then $s = (wv_s)x^a$ is a monomial of $(R', D)$. If $s'_0/s_0 \in S$, then $s'/s = (s'_0/s_0)(v_{s'}/v_s) \in R'$. So $\Sigma$ is totally ordered by divisibility in $R'$.

Step 6 (M($F$)). The case $\Sigma = \{1\}$ gives a state of $F$. Let $(A_0, D_0)$ be a state of $F$ and $\Sigma \subseteq F^\times$ finite. Write $A_0 = B_{\mathfrak{q}}$ with $B = k[g_1, \dots, g_r] \subseteq A_0$ and $\mathfrak{q} = \mathfrak{m}_F \cap B$. Apply Steps 2 to 5 to $\Sigma' = \Sigma \cup \{1\} \cup \{g_i \ne 0\} \cup D_0$. In the state $(R', D)$ that we get, each nonzero $g_i$ lies in $R'$ by (C), and the elements of $B \setminus \mathfrak{q}$ are units by (U). So $A_0 \subseteq R'$. The elements of $D_0$ are monomials of $(R', D)$. So $(R', D)$ is later than $(A_0, D_0)$, and $\Sigma$ has the property that M asks. $\square$

**Lemma 7.5.6 (the Krasner step).** Let $(K, \nu)$ be a valued field of rank one, and let $F/K$ be a finite separable extension with an extension of $\nu$ such that $K$ is dense in $F$. Then there is an embedding of $F$ in $K^h$ over $K$ that respects the valuations.

Status: known. This is Lemma 3.45.11. For rank one it says that $K^h$ consists of the elements of $\hat K$ that are separable algebraic over $K$, the form that the proof of [KK09, Proposition 3.11] uses. We give the proof.

This statement is not in Lean.

The idea. In the completion, an element close to a separable element $a$ generates $a$ over a henselian field, by Krasner's lemma. Density gives such an element in $K$ itself.

*Proof.* Let $\hat F$ be the completion of $F$. By density, $\nu(F^\times) = \nu(K^\times)$ (Lemma 3.45.5, part 2), so $F$ has rank one, and $\hat F$ is henselian by (Hen2). By (Hen1) we may take $K \subseteq K^h \subseteq \hat F$, with the restricted valuations. Let $\Omega$ be an algebraic closure of $\hat F$ with the unique extension of $\nu$ (Hen2). Let $a$ be a primitive element of $F/K$, and let $a = a_1, a_2, \dots, a_d$ be its distinct conjugates over $K^h$ in $\Omega$. If $d = 1$, then $a \in K^h$. If $d \ge 2$, density and Lemma 3.45.5, part 4, give $b \in K$ with $\nu(a - b) > \nu(a - a_j)$ for each $j \ge 2$. By (Hen3) for $H = K^h$, $\alpha = a$ and $\beta = b$, we get $K^h(a) \subseteq K^h(b) = K^h$. So $F = K(a) \subseteq K^h$ inside $\hat F$, and both valuations are restrictions of the valuation of $\hat F$. $\square$

**Lemma 7.5.7 (when $F$ lies in $K^h$).** Let $(K, \nu)$ be a valued field of rank one, and let $F/K$ be a finite extension with an extension of $\nu$. Then $F$ embeds in $K^h$ over $K$, respecting the valuations, if and only if $F/K$ is separable and $K$ is dense in $F$.

Status: a claim with a written proof, no check by a second person. It puts together (Hen1), (Hen2) and Lemma 7.5.6, and it is surely known.

Lean: the direction from left to right only: `Singularity.T2Assembly.finite_separable_dense_of_le_henselization` (on `main`), with $F$ inside an algebraic closure and the density of $K$ in $K^h$ (Lemma 4.5.1) as a hypothesis. The converse is not in Lean in this form. For the use in Theorem 6.7.4, `Singularity.T3GoodRingStep.hasRationalHenselianSubfield_of_le` (tamnd/singularity-lean#981) proves a form of the converse by Krasner's lemma: it puts a field in the henselization of a subfield when its elements are separable over the subfield and limits of its elements. No named hypothesis.

*Proof.* If $F/K$ is separable and $K$ is dense in $F$, Lemma 7.5.6 gives the embedding. Conversely, let $F \subseteq K^h$, respecting the valuations. Then $F/K$ is separable by (Hen1). The completion $\hat K$ has rank one, so it is henselian (Hen2), and (Hen1) gives an embedding of $K^h$ in $\hat K$ over $K$ that respects the valuations. So $K \subseteq F \subseteq \hat K$ as valued fields. The field $K$ is dense in $\hat K$, so it is dense in $F$ by Lemma 3.45.5, part 3. $\square$

So HR($F$) says exactly this: there are $x_1, \dots, x_m, t$ with $\mathbb{Q}$-independent values $\nu(x_i)$ such that $F$ is a finite separable extension of $k(x, t)$ in which $k(x, t)$ is dense. Finiteness holds because $F$ is finitely generated and algebraic over $k(x, t)$.

**Corollary 7.5.8 (the étale lift).** In Lemma 7.5.4, let $S$ be regular. Then $R'$ is a local ring of an étale $S$-algebra: there are an étale $S$-algebra $A$ and a prime $\mathfrak{q}$ of $A$ with $R' = A_{\mathfrak{q}}$ and $\kappa(\mathfrak{q}) = \kappa(S)$.

Status: a claim with a written proof, no check by a second person. It is new in this text, and it is not used in the proofs below. It gives the geometric picture.

This statement is not in Lean.

*Proof.* The map $S \to R'$ is flat. Indeed, let $M' \to M$ be an injective map of $S$-modules. Since $S^h$ is flat over $S$, the map $M' \otimes_S S^h \to M \otimes_S S^h$ is injective. This map is $(M' \otimes_S R') \otimes_{R'} S^h \to (M \otimes_S R') \otimes_{R'} S^h$, and $S^h$ is faithfully flat over $R'$ (Lemma 7.5.4, part 3, and (Hen4)). So $M' \otimes_S R' \to M \otimes_S R'$ is injective. The map is unramified: $\mathfrak{m}_SR' = \mathfrak{m}_{R'}$ by Lemma 7.5.4, part 4, and $\kappa(S) \subseteq \kappa(R') \subseteq \kappa(S^h) = \kappa(S)$. The ring $R'$ is the localization of the finite $S$-algebra $S'$ at $\mathfrak{n}$, and $S'$ is of finite presentation because $S$ is Noetherian. So (Hen6) gives $s \in S' \setminus \mathfrak{n}$ with $A = S'_s$ étale over $S$, and $R' = A_{\mathfrak{n}A}$. $\square$

So in the chart $S$, the field $F$ is cut out by an étale neighborhood of the center, and the parameters of $S$ stay parameters. This is the reason why M and local uniformization go up along $F \subseteq K^h$.

### The rational base field and its key polynomials

From here to the end of the subsection "The chart in case (a)" we work with one rational function field in two groups of variables.

**Definition 7.5.9 (Setting RF).** Let $m \ge 1$, let $K_0 = k(u_1, \dots, u_m)$ be a rational function field, and let $E = K_0(y)$ with $y$ transcendental over $K_0$. Let $\nu$ be a valuation of $E$, trivial on $k$, of rank one, with residue field $k$, such that $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$. The values are real numbers. Put $\Gamma_0 = \sum_i \mathbb{Z}\nu(u_i)$, $\Gamma = \nu(E^\times)$, $L_0 = k[u_1^{\pm 1}, \dots, u_m^{\pm 1}]$, and $u^a = u_1^{a_1} \cdots u_m^{a_m}$ for $a \in \mathbb{Z}^m$. We write $v$ for the restriction of $\nu$ to $K_0$, and also $\nu$ for its restriction to the ring $K_0[y]$.

Status: a definition. This is Definition 3.46.1.

Lean: `Singularity.T3RFKeyChain.rfValuation` and `Singularity.T3RFKeyChain.isRF` (tamnd/singularity-lean#881).

Each $g \in E$ with $\nu(g) = 0$ has a *residue*: the unique $c \in k^\times$ with $\nu(g - c) > 0$. It exists because the residue field is $k$.

**Lemma 7.5.10 (the monomial base).** In Setting RF, let $b = \sum_a c_au^a \in L_0$ be nonzero, with $c_a \in k$. Then the terms $c_au^a$ with $c_a \ne 0$ have pairwise different values $\sum_i a_i\nu(u_i)$, and $\nu(b)$ is the least of them. Also $\nu(K_0^\times) = \Gamma_0$, and the residue field of $v$ is $k$.

Status: a claim with a written proof. This is Lemma 3.46.2.

Lean: `Singularity.T3RFKeyChain.constGroup_eq` and `constGroup_fg` (tamnd/singularity-lean#881), for the value group of $K_0 = k(u)$. No named hypothesis.

*Proof.* Two exponents $a \ne a'$ give different values, since the $\nu(u_i)$ are linearly independent over $\mathbb{Q}$. So the least value of a term occurs once, and the strict triangle inequality gives $\nu(b)$. An element of $K_0^\times$ is a quotient of two nonzero polynomials in $u$, so its value lies in $\Gamma_0$. Let $b = b_1/b_2$ with $\nu(b) = 0$ and $b_1, b_2 \in k[u]$. The terms of least value of $b_1$ and $b_2$ have the same value, so they have the same exponent $a$. Write $b_i = c_iu^a(1 + g_i)$ with $c_i \in k^\times$ and $g_i \in L_0$. Each term of $g_i$ has a positive value, so $\nu(g_i) > 0$, and $\nu(b - c_1/c_2) > 0$. $\square$

#### The quoted results

We quote three results of the literature. The first needs two words. A valued function field $(F/K, v)$ is *without transcendence defect* if $\operatorname{trdeg}(F/K)$ is the sum of the rational rank of $v(F^\times)/v(K^\times)$ and the transcendence degree of the residue field extension. A valued field is *defectless* if for each finite extension $L$ the sum $\sum_i e_if_i$ over all extensions of the valuation to $L$ is $[L : K]$ (Volume 3, Section 3.2).

**Theorem 7.5.11 (the generalized stability theorem; Theorem 3.46.3).** "Let $(F|K, v)$ be a valued function field without transcendence defect. If $(K, v)$ is a defectless field, then $(F, v)$ is a defectless field." [Kuh10, Theorem 1.1]

Status: quoted from [Kuh10, Theorem 1.1]. This is Theorem 3.46.3. Corollary 5.12.4, part 1, proves the only consequence that we use (Lemma 7.5.14, part 1) without this theorem.

This statement is not in Lean.

The second input is the theory of MacLane-Vaquié chains, in the form of Nart [Nar21]. The numbers refer to the arXiv version 1911.01714, version 4. Let $(K, v)$ be a valued field with real values, and let $\mu$ be a valuation of $K[y]$ that extends $v$, with values in $\mathbb{R} \cup \{\infty\}$. We need these words.

- $\mu \le \mu'$ if $\mu(f) \le \mu'(f)$ for each $f$, and $\mu < \mu'$ if also $\mu \ne \mu'$.
- $f \sim_\mu g$ if $\mu(f - g) > \mu(f)$. A monic $\varphi$ is a *key polynomial* of $\mu$ if it is $\mu$-minimal and $\mu$-irreducible in the sense of Volume 3, Definition 3.3.3. $\mathrm{KP}(\mu)$ is the set of the key polynomials, and $\deg\mu$ is the least degree of a key polynomial.
- $\Gamma_\mu$ is the group generated by the finite values of $\mu$.
- For $\mu < \nu$, $\Phi_{\mu, \nu}$ is the set of the monic polynomials of least degree with $\mu(\varphi) < \nu(\varphi)$.
- For $\varphi \in \mathrm{KP}(\mu)$ and $\gamma > \mu(\varphi)$, the *augmentation* $[\mu; \varphi, \gamma]$ sends $\sum_s a_s\varphi^s$, with $\deg a_s < \deg\varphi$, to $\min_s(\mu(a_s) + s\gamma)$ (Volume 3, Definition 3.3.4).
- A key polynomial $\chi$ of $\mu$, or its class, is *proper* if some key polynomial $\varphi$ of $\mu$ of least degree has $\chi \not\sim_\mu \varphi$ [Nar21, Definition 1.6].
- A *continuous family* of augmentations of $\mu$ is a family $\mathcal{A} = (\rho_i)_{i \in I}$, indexed by a totally ordered set without a largest element, with $\rho_i = [\mu; \chi_i, \beta_i]$ for key polynomials $\chi_i$ of $\mu$ of one degree and increasing $\beta_i$, such that for $i < j$ the polynomial $\chi_j$ is a key polynomial of $\rho_i$ with $\chi_j \not\sim_{\rho_i} \chi_i$ and $\rho_j = [\rho_i; \chi_j, \beta_j]$ [Nar21, Definition 3.2].
- A polynomial $f$ is *stable* for $\mathcal{A}$ if $\rho_i(f)$ is constant for large $i$. Then $\rho_{\mathcal{A}}(f)$ is this constant. If each polynomial is stable, $\rho_{\mathcal{A}}$ is the *stable limit*. A *limit key polynomial* is a monic polynomial that is not stable, of least degree among these. For such $\varphi$ and $\gamma > \rho_i(\varphi)$ for all $i$, the *limit augmentation* $[\mathcal{A}; \varphi, \gamma]$ sends $\sum_s a_s\varphi^s$ to $\min_s(\rho_{\mathcal{A}}(a_s) + s\gamma)$ (Volume 3, Definitions 3.3.22 and 3.3.28).

**Theorem 7.5.12 (facts on MacLane-Vaquié chains; Theorem 3.46.4).** In the notation above:

1. [Nar21, Lemma 1.2, Theorem 1.4] Key polynomials are irreducible in $K[y]$.
2. [Nar21, Proposition 2.1] If $\varphi \in \mathrm{KP}(\mu)$ and $\gamma > \mu(\varphi)$, then $\mu' = [\mu; \varphi, \gamma]$ is a valuation with $\mu < \mu'$. Its support is $\varphi K[y]$ if $\gamma = \infty$. If $\gamma < \infty$, then $\varphi$ is a key polynomial of $\mu'$ of least degree.
3. [Nar21, Proposition 2.2, Corollary 2.5] If $\mu < \nu$, then $\Phi_{\mu, \nu} \subseteq \mathrm{KP}(\mu)$, and $\Phi_{\mu, \nu}$ is one class of $\sim_\mu$. If $\mu < \mu' < \nu$, then $\Phi_{\mu, \mu'} = \Phi_{\mu, \nu}$.
4. [Nar21, Proposition 3.1, Lemma 3.4] For a continuous family $\mathcal{A}$ of augmentations of $\mu$, the group $\Gamma_{\mathcal{A}} = \Gamma_{\rho_i}$ and the class $\Phi_{\mu, \mathcal{A}} = \Phi_{\mu, \rho_i}$ do not depend on $i$. If $\rho_{\mathcal{A}}$ is a stable limit, then $\rho_i < \rho_{\mathcal{A}}$ for each $i$. If $\Phi_{\mu, \mathcal{A}}$ is proper, then $\Gamma_\mu = \Gamma_{\mathcal{A}}$.
5. [Nar21, Proposition 3.5] Let $\varphi$ be a limit key polynomial of $\mathcal{A}$, and let $\gamma \in \mathbb{R} \cup \{\infty\}$ with $\gamma > \rho_i(\varphi)$ for all $i$. Then $\mu' = [\mathcal{A}; \varphi, \gamma]$ is a valuation with $\rho_i < \mu'$ for each $i$. Its support is $\varphi K[y]$ if $\gamma = \infty$. If $\gamma < \infty$, then $\varphi$ is a key polynomial of $\mu'$ of least degree.
6. [Nar21, Section 4, Definition 4.1, Section 4.1, Theorem 4.3] Let $\nu$ be a valuation of $K[y]$ with support $0$ that extends $v$. Then $\nu$ has a complete MacLane-Vaquié chain $\mu_0 \to \mu_1 \to \cdots$ with $\mu_0 < \mu_1 < \cdots \le \nu$. Here $\mu_0$ has depth zero with $\varphi_0 = y - a_0$, $a_0 \in K$. Each step is *ordinary*, $\mu_{n+1} = [\mu_n; \varphi_{n+1}, \gamma^*_{n+1}]$, or *limit*, $\mu_{n+1} = [\mathcal{A}_n; \varphi_{n+1}, \gamma^*_{n+1}]$ for a continuous family $\mathcal{A}_n$ of augmentations of $\mu_n$ and a limit key polynomial $\varphi_{n+1}$. The polynomial $\varphi_n$ is a key polynomial of $\mu_n$ of least degree $m_n$, and $\gamma^*_n = \mu_n(\varphi_n)$. For an ordinary step, $\Phi_{\mu_n, \mu_{n+1}} = [\varphi_{n+1}]_{\mu_n}$ and $m_n < m_{n+1}$. For a limit step, $\deg\Phi_{\mu_n, \mu_{n+1}} = m_n < m_{n+1}$ and $\varphi_n \notin \Phi_{\mu_n, \mu_{n+1}}$. With $\Gamma_{\mu_{-1}} = v(K^\times)$, each class $\Phi_{\mu_n, \mu_{n+1}}$ is proper, and $\Gamma_{\mu_n} = \langle \Gamma_{\mu_{n-1}}, \gamma^*_n \rangle$. Exactly one of these holds. Finite depth: $\mu_r = \nu$ for some $r$. Quasi-finite depth $r$: the chain stops at $\mu_r \ne \nu$, and $\nu$ is the stable limit of a continuous family $\mathcal{A}$ of augmentations of $\mu_r$, with $\deg\Phi_{\mu_r, \nu} = m_r$ and $\varphi_r \notin \Phi_{\mu_r, \nu}$. Infinite depth: the chain is infinite, and $\nu$ is its stable limit.
7. [Nar21, Section 6.1, formula (19)] Let $e^*_n = (\Gamma_{\mu_n} : \Gamma_{\mu_{n-1}})$, let $f_n$ be the degree of the extension of the algebraic residue fields at the step $n$, and let $\delta_n = 1$ for an ordinary step and $\delta_n = m_{n+1}/m_n$ for a limit step. Then $m_{n+1} = e^*_nf_n\delta_nm_n$.

Status: quoted from [Nar21] at the places named in each item. This is Theorem 3.46.4, items 1 and 4 to 9, in the notation of Section 3.46. The items are restatements in this notation, not word for word quotations. Item 1 of Theorem 3.46.4 says more than item 1 here, and its items 2 and 3 are not needed in this section (Remark 7.5.42). The source [Nar21] is E. Nart, MacLane-Vaquié chains of valuations on a polynomial ring, Pacific J. Math. 311 (2021), 165-195.

This statement is not in Lean.

When the residue field of $v$ is algebraically closed, $f_n = 1$ in item 7. The third input concerns the henselization.

**Theorem 7.5.13 (Nart and Novacoski; Theorem 3.46.5).** "If $\mathrm{KP}(\mu) \ne \emptyset$, then $\mathrm{KP}(\mu^h) \cap K[x] = \mathrm{KP}(\mu)$. In particular, all key polynomials for $\mu$ are irreducible in $K^h[x]$." [NN, Section 7, Lemma "kp=kp"]

Status: quoted from [NN, Section 7], E. Nart and J. Novacoski, The defect formula, arXiv 2207.11119. This is Theorem 3.46.5. The letter $x$ is the variable of [NN], and it is our $y$. Here $v$ and $\mu$ have rank one, as in [NN]. We use the last sentence.

This statement is not in Lean.

We also use a standard fact [Kuh-book]: if $\varphi \in K[y]$ is irreducible, then the extensions of $v$ to $K[y]/(\varphi)$ correspond to the irreducible factors of $\varphi$ in $K^h[y]$. So a key polynomial $\varphi$ gives a field $K[y]/(\varphi)$ with exactly one extension of $v$.

In rank one we do not need Theorem 7.5.13 or this fact for limit key polynomials. Lemma 7.5.45, in the subsection "The limit step in rank one" at the end of this section, proves with an elementary approximation that a limit key polynomial is irreducible over the completion and over the henselization, and that the valuation of the field $K[y]/(\varphi)$ is unique. Lemma 7.5.21, part 1, and so the proof of Theorem 7.5.30, use Lemma 7.5.45 in place of Theorems 7.5.11, 7.5.12 and 7.5.13.

**Lemma 7.5.14 (the base field).** In Setting RF:

1. $(K_0, v)$ is defectless.
2. For each $b \in K_0^\times$ and each real $N$ there is $b' \in L_0$ with $\nu(b - b') > N$.

Status: a claim with a written proof. This is Lemma 3.46.6. Part 1 uses Theorem 7.5.11. Corollary 5.12.4, part 1, gives part 1 without it.

Lean: part 2, for a valuation of rank one, is `Singularity.T3RFKeyChain.exists_dominant_decomposition` and `exists_mem_laurentRing_valuation_sub_lt` (tamnd/singularity-lean#881). No named hypothesis. Part 1 is not in Lean.

*Proof.* (1) $K_0/k$ has transcendence degree $m$, the value group $\Gamma_0$ has rational rank $m$, and the residue field is $k$ (Lemma 7.5.10). So $(K_0/k, v)$ has no transcendence defect. The field $k$ with the trivial valuation is defectless, because it is algebraically closed. Theorem 7.5.11 gives (1).

(2) Write $b = b_1/b_2$ with $b_1, b_2 \in k[u]$. Let $cu^a$ be the term of $b_2$ of least value. Then $b_2 = cu^a(1 - g)$ with $g \in L_0$ and $\nu(g) > 0$, or $g = 0$. If $g = 0$, take $b' = b$. Otherwise put $b' = b_1c^{-1}u^{-a}(1 + g + \dots + g^{n-1}) \in L_0$. Then $b - b' = b_1c^{-1}u^{-a}g^n/(1 - g)$, with the value $\nu(b_1) - \nu(u^a) + n\nu(g)$. Since $\nu(g)$ is a positive real number, this is larger than $N$ for large $n$. $\square$

#### Admissible sequences

The idea is to build key polynomials by hand. For $d \ge 1$ let $S(d)$ be the set of the values $\nu(g)$ of the monic $g \in K_0[y]$ of degree $d$. If $S(d)$ has a largest element, a polynomial with this value is the next member of the chain.

**Definition 7.5.15 (admissible sequence, box monomial).** In Setting RF, a finite or infinite sequence $Q_1, Q_2, \dots$ of monic polynomials in $K_0[y]$ is *admissible* if it has these properties. Put $d_1 = 1$, $d_j = \deg Q_j$, $\gamma_j = \nu(Q_j)$, $\Gamma_j = \Gamma_{j-1} + \mathbb{Z}\gamma_j$, and $e_j = (\Gamma_j : \Gamma_{j-1})$. For each $j$ we ask $\gamma_j = \max S(d_j)$, $e_j < \infty$, and $d_{j+1} = e_jd_j$ when $Q_{j+1}$ exists. For a sequence of length $l$ put $d_{l+1} = e_ld_l$. Let $B_l = \prod_{j \le l}\{0, 1, \dots, e_j - 1\}$, and for $\alpha \in B_l$ let $Q^\alpha = \prod_j Q_j^{\alpha_j}$. A *box monomial* of level $l$ is $u^aQ^\alpha$ with $a \in \mathbb{Z}^m$ and $\alpha \in B_l$.

Status: a definition. This is Definition 3.46.7.

Lean: `Singularity.T3AdmissibleSequence.IsAdmissible`, with `grp`, `idx` and `deg` for $\Gamma_l$, $e_l$ and $d_l$ (tamnd/singularity-lean#841). Setting RF and the monomials of Lemma 7.5.10 enter as the structures `IsRF` and `IsMonomialBasis`.

**Lemma 7.5.16 (box expansion).** Let $Q_1, \dots, Q_l$ be admissible.

1. Each $g \in K_0[y]$ with $\deg g < d_{l+1}$ has exactly one expansion $g = \sum_{\alpha \in B_l} b_\alpha Q^\alpha$ with $b_\alpha \in K_0$. If $g$ and the $Q_j$ lie in $L_0[y]$, then all $b_\alpha$ lie in $L_0$.
2. The map $B_l \to \Gamma_l/\Gamma_0$, $\alpha \mapsto \sum_j\alpha_j\gamma_j + \Gamma_0$, is bijective. So each $\gamma \in \Gamma_l$ is the value of exactly one box monomial of level $l$.
3. For $g$ as in part 1, $\nu(g) = \min_\alpha(\nu(b_\alpha) + \sum_j\alpha_j\gamma_j)$, the minimum occurs for one $\alpha$ only, and $\nu(g) \in \Gamma_l$. If all $b_\alpha$ lie in $L_0$, then $g$ is a finite sum of terms $c\,u^aQ^\alpha$ with $c \in k^\times$, these terms have pairwise different values, and $\nu(g)$ is the least of them.

Status: a claim with a written proof. This is Lemma 3.46.8.

Lean: in the module `T3AdmissibleSequence` (tamnd/singularity-lean#841), for example `exists_monomial_expansion` and `existsUnique_boxMonomial`. No named hypothesis. `Singularity.T3AdaptedChart.exists_expansion_div` (tamnd/singularity-lean#970) applies the box expansion to a quotient $f/\rho$, where $f \in L_0[y]$ has a degree $< d_{n+2}$ and $\rho$ is one of the $u_j$ and $Q_j$. It writes $f/\rho$ as a finite $k$-linear combination of monomials $\operatorname{ev}(X^a)$ with distinct values. The chart adapted to a derivation (Definition 7.12.11) uses this form. The Lean text calls it Lemma 7.5.18 for these quotients.

*Proof.* (1) Write an integer $0 \le N < d_{l+1}$ in the mixed base $(e_1, \dots, e_l)$: $N = \sum_j\alpha_jd_j$ with $\alpha \in B_l$, in exactly one way, since $d_1 = 1$ and $d_{j+1} = e_jd_j$. The polynomial $Q^\alpha$ is monic of degree $\sum_j\alpha_jd_j$. So the $Q^\alpha$ have the degrees $0, 1, \dots, d_{l+1} - 1$, once each, and they form a basis of the polynomials of degree $< d_{l+1}$. The change of basis to $1, y, \dots$ is triangular with $1$ on the diagonal, so if its entries lie in $L_0$, so do the entries of its inverse.

(2) Both sets have $e_1 \cdots e_l$ elements. The map is onto, by induction on $l$: an element of $\Gamma_l$ is $\delta + \alpha_l\gamma_l$ with $0 \le \alpha_l < e_l$ and $\delta \in \Gamma_{l-1}$, since $\Gamma_l/\Gamma_{l-1}$ is cyclic of order $e_l$ with the generator $\gamma_l$. If two box monomials have the same value, they have the same $\alpha$, and then the same $u^a$ by Lemma 7.5.10.

(3) The value of $b_\alpha Q^\alpha$ is $\nu(b_\alpha) + \sum_j\alpha_j\gamma_j$, and it lies in the class of $\alpha$ modulo $\Gamma_0$, since $\nu(b_\alpha) \in \Gamma_0$. By part 2 the nonzero terms have values in different classes. So the values are pairwise different, and the strict triangle inequality gives the rest. If the $b_\alpha$ lie in $L_0$, expand each of them into terms $cu^a$. Two terms $cu^aQ^\alpha$ with the same value have the same $\alpha$ and then the same $a$. $\square$

**Lemma 7.5.17 (maximal values).** Let $Q_1, \dots, Q_l$ be admissible, and let $d = d_{l+1}$.

1. If $S(d)$ has a largest element $\gamma$, then $\gamma \notin \Gamma_l$.
2. If $\gamma \in S(d)$ and $\gamma \notin \Gamma_l$, then $\gamma = \max S(d)$.
3. If $l \ge 1$, then $e_l\gamma_l \in \Gamma_{l-1}$, and $e_l\gamma_l$ lies in $S(d)$ and is not its largest element.

Status: a claim with a written proof. This is Lemma 3.46.9, parts (iii), (iii') and (iv).

Lean: in the module `T3AdmissibleSequence` (tamnd/singularity-lean#841): `exists_lt_of_valUnit_mem`, `valUnit_not_mem_of_isLeast` and `isLeast_of_valUnit_not_mem`. No named hypothesis.

*Proof.* (1) Let $Q$ be monic of degree $d$ with $\nu(Q) = \gamma \in \Gamma_l$. Part 2 of Lemma 7.5.16 gives a box monomial $N$ of level $l$ with $\nu(N) = \gamma$, and $\deg N < d$. Let $c$ be the residue of $Q/N$. Then $Q - cN$ is monic of degree $d$ with a value $> \gamma$. (2) Let $Q$ be monic of degree $d$ with $\nu(Q) = \gamma$, and let $Q'$ be monic of degree $d$ with $\nu(Q') > \gamma$. Then $\deg(Q - Q') < d$, so $\nu(Q - Q') \in \Gamma_l$ by Lemma 7.5.16. But $\nu(Q - Q') = \gamma \notin \Gamma_l$. (3) The order of $\gamma_l$ modulo $\Gamma_{l-1}$ is $e_l$. The polynomial $Q_l^{e_l}$ is monic of degree $d$ with the value $e_l\gamma_l \in \Gamma_l$, and part 1 applies. $\square$

Part 1 for the sequence $Q_1, \dots, Q_{j-1}$ gives $\gamma_j \notin \Gamma_{j-1}$. So $e_j \ge 2$, and $d_{j+1} > d_j$.

**Lemma 7.5.18 (the relation).** Let $Q_1, \dots, Q_l$ be admissible with $l \ge 1$, and let $\psi$ be monic of degree $d_{l+1}$ with $\nu(\psi) > e_l\gamma_l$. Let $M_l$ be the box monomial of level $l$ with the value $e_l\gamma_l$. Then $M_l$ has no factor $Q_l$. Let $c_l \in k^\times$ be the residue of $Q_l^{e_l}/M_l$. Then $\psi = Q_l^{e_l} - c_lM_l + H_\psi$ with $\deg H_\psi < d_{l+1}$ and $\nu(H_\psi) > e_l\gamma_l$. The data $M_l$ and $c_l$ do not depend on $\psi$. If $\psi$ and the $Q_j$ lie in $L_0[y]$, then $H_\psi$ is a sum of box monomials of level $l$ with coefficients in $k^\times$, each with a value $> e_l\gamma_l$.

Status: a claim with a written proof. This is Lemma 3.46.10.

Lean: in the module `T3AdmissibleSequence` (tamnd/singularity-lean#841), with `exists_relation` and `not_fg_valueGroup`. No named hypothesis.

*Proof.* Since $e_l\gamma_l \in \Gamma_{l-1}$, the box monomial with this value has $\alpha_l = 0$ by part 2 of Lemma 7.5.16. Put $H_\psi = \psi - Q_l^{e_l} + c_lM_l$. The leading terms of $\psi$ and $Q_l^{e_l}$ cancel, so $\deg H_\psi < d_{l+1}$. Both $\psi$ and $Q_l^{e_l} - c_lM_l$ have values $> e_l\gamma_l$, so $H_\psi$ has too. The last claim is part 3 of Lemma 7.5.16. $\square$

When the sequence goes on, we write $H_l = H_{Q_{l+1}}$. Part 3 of Lemma 7.5.17 shows that $\psi = Q_{l+1}$ is allowed.

**Proposition 7.5.19 (the elementary chain).** In Setting RF exactly one of these holds. The outcome and the numbers $d_j, \gamma_j, e_j$ do not depend on the choice of the $Q_j$.

- (V) There are an admissible $Q_1, \dots, Q_l$, $l \ge 0$, and a monic $Q_{l+1}$ of degree $d_{l+1}$ with $\nu(Q_{l+1}) = \max S(d_{l+1})$ and $\nu(Q_{l+1}) \notin \mathbb{Q}\Gamma_0$. Then $\Gamma$ is free of rank $m + 1$.
- (A) There is an infinite admissible sequence. Then $d_l \to \infty$, $\Gamma = \bigcup_l\Gamma_l$, and $\Gamma$ is not finitely generated.
- (P) There is an admissible $Q_1, \dots, Q_l$, $l \ge 0$, such that $S(d_{l+1})$ has no largest element.

Status: a claim with a written proof. This is Proposition 3.46.11, in a shorter form.

Lean: in the module `T3KeyPolynomials` (tamnd/singularity-lean#878). The cases are the definitions `Singularity.T3KeyPolynomials.IsCaseV`, `IsCaseA` and `IsCaseP`. `exists_cases` says that one case holds, and `not_isCaseV_of_isCaseA`, `not_isCaseP_of_isCaseA` and `not_isCaseP_of_isCaseV` say that the cases exclude each other. `map_eq_of_isAdmissible`, `grp_eq_of_isAdmissible`, `idx_eq_of_isAdmissible` and `deg_eq_of_isAdmissible` say that the data do not depend on the choices. These results have no named hypothesis. The claim $\Gamma = \Gamma_l$ in case (P), `IsCaseP.valueGroup_eq`, uses the named hypothesis `Singularity.T3CaseAInfinite.LimitStepFacts`.

*Proof.* Start with the empty sequence. Let $Q_1, \dots, Q_l$ be admissible. If $S(d_{l+1})$ has no largest element, we are in (P). Otherwise let $Q_{l+1}$ be monic of degree $d_{l+1}$ with the largest value $\gamma$. Then $\gamma \notin \Gamma_l$ by Lemma 7.5.17. If $\gamma \notin \mathbb{Q}\Gamma_0$, we are in (V). Otherwise $\gamma \in \mathbb{Q}\Gamma_l$, so $e_{l+1} < \infty$ and $Q_1, \dots, Q_{l+1}$ is admissible. If the process never stops, we are in (A). Each datum is determined by the earlier data and $\nu$: $\gamma_{l+1} = \max S(d_{l+1})$, then $\Gamma_{l+1}$, $e_{l+1}$ and $d_{l+2}$. So the outcome does not depend on the choices, and the cases exclude each other.

In (V), write $g = \sum_jg_jQ_{l+1}^j$ with $\deg g_j < d_{l+1}$. Then $\nu(g_j) \in \Gamma_l \subseteq \mathbb{Q}\Gamma_0$, and $\gamma_{l+1} \notin \mathbb{Q}\Gamma_0$, so the terms have pairwise different values. So $\Gamma = \Gamma_l \oplus \mathbb{Z}\gamma_{l+1}$. A finitely generated subgroup of $\mathbb{R}$ is free, and the rank is $m + 1$.

In (A), $e_j \ge 2$ gives $d_l \to \infty$ and $\Gamma_{l-1} \ne \Gamma_l$. Each $g \in K_0[y]$ has degree $< d_{l+1}$ for some $l$, so $\nu(g) \in \Gamma_l$ by Lemma 7.5.16. So $\Gamma = \bigcup_l\Gamma_l$. Finitely many generators of $\Gamma$ lie in one $\Gamma_l$, and then $\Gamma_{l+1} \subseteq \Gamma = \Gamma_l$, which is false. $\square$

**Lemma 7.5.20 (coefficients in $L_0$).** In Proposition 7.5.19, the $Q_j$ can be chosen in $L_0[y]$.

Status: a claim with a written proof. This is Lemma 3.46.12, part 1.

Lean: for a valuation of rank one, `Singularity.T3RFKeyChain.exists_isCaseA_coeff_mem` (tamnd/singularity-lean#881), with `exists_monic_coeff_mem_laurentRing` and `isAdmissible_of_map_eq`. No named hypothesis. The lemma for a valuation of higher rank is not in Lean.

*Proof.* Let $Q = y^d + \sum_{s<d}q_sy^s$ be monic in $K_0[y]$. By Lemma 7.5.14, part 2, choose $q'_s \in L_0$ with $\nu(q_s - q'_s) > \nu(Q) - s\nu(y)$, and $q'_s = 0$ if $q_s = 0$. Then $Q' = y^d + \sum_sq'_sy^s$ has $\nu(Q - Q') > \nu(Q)$, so $\nu(Q') = \nu(Q)$. Definition 7.5.15 and the outcomes of Proposition 7.5.19 depend only on the degrees and the values of the $Q_j$. So we can replace each $Q_j$ by $Q'_j$. $\square$

The data $M_l$, $c_l$ and $H_l$ of Lemma 7.5.18 depend on the $Q_j$. After the replacement we compute them again for the new $Q_j$. Only the degrees, the values and Lemma 7.5.18 enter later, so this is harmless (Remark 7.5.42, gap 3). From now on all $Q_j$ lie in $L_0[y]$. Then all expansions have coefficients in $L_0$, and these coefficients are sums of monomials $cu^a$. This is what the charts need.

#### No limit step, and case (a)

**Lemma 7.5.21 (no limit step).** Let $(E, \nu)$ be in Setting RF.

1. Assume case (P) of Proposition 7.5.19, with the admissible $Q_1, \dots, Q_l$, and let $d = d_{l+1}$. Then there are a valuation $w_l$ of $K_0[y]$ that extends $v$ and a continuous family of augmentations of $w_l$ of degree $d$ below $\nu$, the complete family of Volume 3, Definition 3.3.41, such that each polynomial is stable for the family, with the limit $\nu$. Also $\Gamma = \Gamma_l$, so $\Gamma$ is finitely generated.
2. The MacLane-Vaquié chain of $\nu$ on $K_0[y]$ has no limit step.

Status: a claim with a written proof. Part 2 is Lemma 3.46.13. Part 1 is the form of it that Proposition 7.5.22 and the Lean proof use. It is new, with no check by a second person. Part 1 uses Lemma 7.5.45, Corollary 5.12.4, part 1, and Volume 3, Section 3.3, and no result of the literature. Part 2 uses items 2 to 7 of Theorem 7.5.12 for the chain, and Lemma 7.5.45 and Corollary 5.12.4, part 1, for the limit step. Neither part uses Theorems 7.5.11 and 7.5.13 or the fact of [Kuh-book] after Theorem 7.5.13.

Lean: part 1 is `Singularity.T3CaseAInfinite.completeFamily_forall_isStable` and `valueGroup_le_grp_of_not_exists` (tamnd/singularity-lean#850), with the levels `IsLevel`, `exists_isLevel_zero` and `isLevel_succ`. The limit step enters as the named hypothesis `Singularity.T3CaseAInfinite.LimitStepFacts`. It is part 4 of Lemma 7.5.45 with Corollary 5.12.4, part 1. Box L1 of tamnd/singularity-lean#673 proves it for the valuations of Setting RF from the named hypothesis `Singularity.T3QuotedInputs.AbhyankarDefectless`, the defectless henselization (`Singularity.T3LimitStepRF.limitStepFactsRF_of_defectless`, tamnd/singularity-lean#991). Box L2 proves `AbhyankarDefectless` in rank one (tamnd/singularity-lean#993). Part 2 is not in Lean.

The idea. Build the chain of Volume 3, Section 3.3 by hand along the admissible sequence. In case (P) the complete family in degree $d$ has all its values in $\Gamma_l$, a group of index $d$ over $\Gamma_0$. A limit key polynomial of degree $D > d$ would give a field $L$ of degree $D$ with one extension $w$ of $v$ and $e(w/v) \le d$. This is a defect, and the henselization of $K_0$ is defectless.

*Proof.* (1) (a) The levels. We build valuations $w_0, \dots, w_l$ of $K_0[y]$ that extend $v$, with $w_j \le \nu$, such that $w_j(g) = \nu(g)$ for each $g$ with $\deg g < d_{j+1}$, and some monic $g$ of degree $d_{j+1}$ has $w_j(g) < \nu(g)$. For $j = 0$ choose $\gamma \in \Gamma_0$ with $\gamma < \nu(y)$, and let $w_0 = [v; y, \gamma]$ (Volume 3, Lemma 3.3.2). For $f = \sum_ia_iy^i$ we get $\nu(f) \ge \min_i(v(a_i) + i\nu(y)) \ge w_0(f)$, so $w_0 \le \nu$. Also $w_0 = \nu$ on the constants, $w_0(y) < \nu(y)$, and $d_1 = 1$.

Let $1 \le j \le l$, and assume that $w_{j-1}$ is built. So $d_j$ is the least degree of a monic $g$ with $w_{j-1}(g) < \nu(g)$. The polynomial $Q_j$ is monic of degree $d_j$ with the largest value $\gamma_j = \max S(d_j)$. So Volume 3, Lemma 3.3.40, shows that $Q_j$ is a key polynomial for $w_{j-1}$ and that $w_j = [w_{j-1}; Q_j, \gamma_j] \le \nu$. By Volume 3, Theorem 3.3.5, $w_j$ extends $v$, $w_j(Q_j) = \gamma_j$, and $w_j = w_{j-1}$ in degree less than $d_j$. Let $g \ne 0$ with $\deg g < d_{j+1} = e_jd_j$, and let $g = \sum_{i < e_j}a_iQ_j^i$ be its $Q_j$-expansion, with $\deg a_i < d_j$. Then $w_j(g) = \min_i(\nu(a_i) + i\gamma_j)$. By Lemma 7.5.16, part 3, for $Q_1, \dots, Q_{j-1}$, each $\nu(a_i)$ with $a_i \ne 0$ lies in $\Gamma_{j-1}$. The class of $\gamma_j$ modulo $\Gamma_{j-1}$ has the order $e_j$, so the values $\nu(a_i) + i\gamma_j$ of the nonzero terms are pairwise different. So $\nu(g) = \min_i(\nu(a_i) + i\gamma_j) = w_j(g)$. By Lemma 7.5.17, part 3, for $Q_1, \dots, Q_j$, there is a monic $\psi$ of degree $d_{j+1}$ with $\nu(\psi) > e_j\gamma_j$. Its $Q_j$-expansion has the term $Q_j^{e_j}$, so $w_j(\psi) \le e_j\gamma_j < \nu(\psi)$.

(b) The complete family. Let $w = w_l$. By (a), $d = d_{l+1}$ is the least degree of a monic $g$ with $w(g) < \nu(g)$, and $w = \nu$ in degree less than $d$. In case (P), $S(d)$ has no largest element. So Volume 3, Definition 3.3.41, gives the complete family $(\psi_s, s)_{s \in S}$ of degree $d$, with $\mu_s = [w; \psi_s, s]$. By Volume 3, Proposition 3.3.42, it is a continuous family of augmentations of $w$, with $\mu_s \le \nu$ for each $s$ and $\nu = w$ in degree less than $d$, and each monic polynomial of degree $d$ is stable. Each $s \in S$ lies in $S(d)$, and $S(d)$ has no largest element, so $s \in \Gamma_l$ by Lemma 7.5.17, part 2. Let $g \ne 0$, and let $g = \sum_ia_i\psi_s^i$ be its $\psi_s$-expansion, with $\deg a_i < d$. Then $\mu_s(g) = \min_i(\nu(a_i) + is)$, and $\nu(a_i) \in \Gamma_l$ by Lemma 7.5.16, part 3. So $\mu_s(g) \in \Gamma_l$ for each $s \in S$.

(c) No limit key polynomial. Assume that some polynomial is not stable, and let $\varphi$ be a limit key polynomial, of degree $D$. The monic polynomials of degree $d$ are stable, so $D > d$ (Volume 3, Proposition 3.3.26, part 1). The valuation $v$ has rank one, $w$ has support $0$ (Volume 3, Lemma 3.3.2 and Theorem 3.3.5, part 1), and $\nu$ has support $0$, since it comes from the field $E$. So Lemma 7.5.45 applies with $K = K_0$ and $\mu = w$. Let $L$ be the field of its part 2, and call its valuation $w_L$. Each stable value is $\mu_s(g)$ for a large $s$, so it lies in $\Gamma_l$ by (b). So $w_L(L^\times) \subseteq \Gamma_l$. By Corollary 5.12.4, part 1, the henselization of $(K_0, v)$ is defectless, and the residue field $k$ of $v$ is algebraically closed (Lemma 7.5.10). So part 4 of Lemma 7.5.45 and part 2 of Lemma 7.5.16 give
$$D = (w_L(L^\times) : \Gamma_0) \le (\Gamma_l : \Gamma_0) = e_1 \cdots e_l = d < D.$$
This is false. So each polynomial is stable, and its limit is $\nu$ (Volume 3, Proposition 3.3.24, part 1).

(d) The value group. Let $g \in K_0[y]$ be nonzero. By (c), $\nu(g) = \mu_s(g)$ for a large $s$, so $\nu(g) \in \Gamma_l$ by (b). Each element of $E^\times$ is a quotient of two such polynomials, so $\Gamma \subseteq \Gamma_l$. Also $\Gamma_l \subseteq \Gamma$, since $\Gamma_l$ is generated by $\Gamma_0$ and the values $\gamma_j$. So $\Gamma = \Gamma_l = \Gamma_0 + \sum_{j \le l}\mathbb{Z}\gamma_j$, and this group is finitely generated.

(2) Assume that $\mu_n \to \mu_{n+1}$ is the first limit step, with the family $\mathcal{A} = (\rho_i)$ and the limit key polynomial $\varphi = \varphi_{n+1}$ of degree $D = m_{n+1} > m_n$ (Theorem 7.5.12, item 6).

Step 1 (the index). The residue field of $v$ is $k$, so $f_j = 1$ in item 7. For $j < n$ the step is ordinary, so $m_{j+1} = e^*_jm_j$. For the step $n$, $\delta_n = m_{n+1}/m_n$, so item 7 gives $e^*_n = 1$. With $m_0 = 1$ and $\Gamma_{\mu_{-1}} = \Gamma_0$ (Lemma 7.5.10) we get $(\Gamma_{\mu_n} : \Gamma_0) = e^*_0 \cdots e^*_n = m_n$.

Step 2 (the values of degree $< D$). By items 2 and 5, $\mu_n < \rho_i < \mu_{n+1}$. So item 3 gives $\Phi_{\mu_n, \mathcal{A}} = \Phi_{\mu_n, \rho_i} = \Phi_{\mu_n, \mu_{n+1}}$, and this class is proper by item 6. By item 4, $\Gamma_{\mathcal{A}} = \Gamma_{\mu_n}$. Let $g \ne 0$ with $\deg g < D$. Then $g$ is stable, because $\varphi$ is an unstable polynomial of least degree. Its $\varphi$-expansion is $g$, so $\mu_{n+1}(g) = \rho_{\mathcal{A}}(g) = \rho_i(g)$ for large $i$. Next, $\mu_{n+1}(g) = \nu(g)$. This is clear if $\mu_{n+1} = \nu$. Otherwise $\gamma^*_{n+1} \le \nu(\varphi) < \infty$, since $\nu$ has support $0$. So $\varphi$ is a key polynomial of $\mu_{n+1}$ of least degree (item 5), and $\Phi_{\mu_{n+1}, \nu} \subseteq \mathrm{KP}(\mu_{n+1})$ has degree $\ge D$ (item 3). So $\mu_{n+1}$ and $\nu$ agree on the monic polynomials of degree $< D$, and on their multiples by constants. In both cases $\nu(g) = \rho_i(g) \in \Gamma_{\rho_i} = \Gamma_{\mathcal{A}} = \Gamma_{\mu_n}$.

Step 3 (the field $L$). Write $\rho_i = [\mu_n; \chi_i, \beta_i]$. The family $\mathcal{A}$ is a continuous family of augmentations of $\mu_n$ of degree $m_n$ in the sense of Volume 3, Definition 3.3.20. Indeed, let $i < j$, and let $a = \chi_j - \chi_i$. Then $\deg a < m_n$, so $\rho_i(a) = \mu_n(a)$. If $\mu_n(a) < \beta_i = \rho_i(\chi_i)$, then $\chi_j \sim_{\rho_i} a$, so the key polynomial $\chi_j$ of $\rho_i$ $\rho_i$-divides the nonzero polynomial $a$ of smaller degree. This is false, so $\mu_n(\chi_j - \chi_i) \ge \beta_i$. By items 5 and 6, $\rho_i < \mu_{n+1} \le \nu$. By Step 2, $\nu(a) = \mu_n(a)$ for each $a$ with $\deg a < m_n$, since $\rho_i(a) = \mu_n(a)$ for each $i$. The polynomial $\varphi$ is a limit key polynomial of the family in the sense of Volume 3, Definition 3.3.25. The valuations $\nu$ and $\mu_n \le \nu$ have support $0$. So Lemma 7.5.45 applies with $K = K_0$ and $\mu = \mu_n$. Let $L = K_0[y]/(\varphi)$ and $w$ be as in its part 2. Then $w(L^\times)$ is the set of the values $\nu(g)$ of the nonzero $g$ with $\deg g < D$. These lie in $\Gamma_{\mu_n}$ by Step 2. So $(w(L^\times) : \Gamma_0) \le m_n$ by Step 1.

Step 4 (the contradiction). By Corollary 5.12.4, part 1, the henselization of $(K_0, v)$ is defectless, and the residue field $k$ of $v$ is algebraically closed. So part 4 of Lemma 7.5.45 gives $(w(L^\times) : \Gamma_0) = D$. But $(w(L^\times) : \Gamma_0) \le m_n < D$. $\square$

**Proposition 7.5.22 (a value group that is not finitely generated gives an infinite chain).** In Setting RF the following are equivalent.

1. $\Gamma$ is not finitely generated.
2. Case (A) of Proposition 7.5.19 holds: there is an infinite admissible sequence.
3. The MacLane-Vaquié chain of $\nu$ on $K_0[y]$ has infinite depth.

In this case there is an infinite admissible sequence in $L_0[y]$, and $d_l \to \infty$.

Status: a claim with a written proof, no check by a second person. The equivalence of parts 1 and 2 is Theorem 3.46.15, part 2. The proof here is new and shorter. It does not use items 2 and 3 of Theorem 3.46.4 or the plateau analysis of Proposition 3.46.14, part 2. The equivalence of parts 1 and 2 uses Lemma 7.5.21, part 1, and so Lemma 7.5.45 and Corollary 5.12.4, part 1, and no result of the literature. Part 3 uses Theorem 7.5.12 and Lemma 7.5.21, part 2.

Lean: the equivalence of parts 1 and 2 is `Singularity.T3CaseAInfinite.not_fg_valueGroup_iff` and `exists_isAdmissible_of_not_fg` (tamnd/singularity-lean#850). The three cases by the value group of Theorem 3.46.15 are `Singularity.T3KeyPolynomials.exists_isCaseA_iff_not_fg`, `exists_isCaseV_iff` and `exists_isCaseP_iff` (tamnd/singularity-lean#878). All use the named hypothesis `Singularity.T3CaseAInfinite.LimitStepFacts`, which is Lemma 7.5.45, part 4, for Setting RF. Box L1 of tamnd/singularity-lean#673 proves it from the named hypothesis `AbhyankarDefectless` (tamnd/singularity-lean#991). The ranks of Theorem 3.46.15 are not stated: the Lean cases use $\mathbb{Q}\Gamma_0$ in their place. Part 3 is not in Lean.

The idea. In case (P), Lemma 7.5.21 shows that the value group is $\Gamma_l$. If the MacLane-Vaquié chain stops, the value group is generated by $\Gamma_0$ and the finitely many values $\gamma^*_n$. If the chain goes on forever, then it has only ordinary steps, and each ordinary step is a step of an admissible sequence.

*Proof.* (2) gives (1) by Proposition 7.5.19.

(1) gives (2). By Proposition 7.5.19, one of the cases (V), (A) and (P) holds. In case (V), $\Gamma$ is free of rank $m + 1$. In case (P), $\Gamma = \Gamma_l$ is finitely generated by Lemma 7.5.21, part 1. So under (1), case (A) holds.

(1) gives (3). By item 6 of Theorem 7.5.12, $\Gamma_{\mu_n} = \langle\Gamma_{\mu_{n-1}}, \gamma^*_n\rangle$ and $\Gamma_{\mu_{-1}} = \Gamma_0$. So each $\Gamma_{\mu_n}$ is finitely generated. If the depth is finite, $\nu = \mu_r$, and $\Gamma = \Gamma_{\mu_r}$. If the depth is quasi-finite $r$, let $\mathcal{A} = (\rho_i)$ be the family with the stable limit $\nu$. By item 2, $\mu_r < \rho_i$, and by item 4, $\rho_i < \nu$. So item 3 gives $\Phi_{\mu_r, \mathcal{A}} = \Phi_{\mu_r, \rho_i} = \Phi_{\mu_r, \nu}$. This is one class of degree $m_r$, and it does not contain $\varphi_r$, a key polynomial of $\mu_r$ of least degree. So the class is proper [Nar21, Definition 1.6], and item 4 gives $\Gamma_{\mathcal{A}} = \Gamma_{\mu_r}$. Each $g \ne 0$ in $K_0[y]$ is stable, so $\nu(g) = \rho_i(g) \in \Gamma_{\rho_i} = \Gamma_{\mu_r}$ for large $i$. So $\Gamma \subseteq \Gamma_{\mu_r}$. In both cases $\Gamma$ is a subgroup of a finitely generated abelian group, so it is finitely generated. So under (1) the depth is infinite.

(3) gives (2). By Lemma 7.5.21, part 2, each step is ordinary. We show by induction on $n$: $Q_{j+1} = \varphi_j$ for $j \le n$ is admissible, with $d_{j+1} = m_j$, $\gamma_{j+1} = \gamma^*_j$ and $\Gamma_{j+1} = \Gamma_{\mu_j}$. Assume this for $j < n$; for $n = 0$ the earlier part is empty, $d_1 = 1 = m_0$ and $\Gamma_0 = \Gamma_{\mu_{-1}}$. So $d_{n+1} = m_n$ and $\Gamma_n = \Gamma_{\mu_{n-1}}$. The step $n$ is ordinary, so item 7 gives $m_{n+1} = e^*_nm_n$, and $m_{n+1} > m_n$ by item 6. So $e^*_n \ge 2$, and $\gamma^*_n \notin \Gamma_{\mu_{n-1}} = \Gamma_n$, since $\Gamma_{\mu_n} = \langle\Gamma_{\mu_{n-1}}, \gamma^*_n\rangle$. By items 3 and 6, $\Phi_{\mu_n, \nu} = \Phi_{\mu_n, \mu_{n+1}} = [\varphi_{n+1}]_{\mu_n}$ has degree $m_{n+1}$. So $\mu_n = \nu$ on the polynomials of degree $< m_{n+1}$, and $\nu(\varphi_n) = \gamma^*_n$. The polynomial $\varphi_n$ is monic of degree $d_{n+1}$ with a value outside $\Gamma_n$, so $\gamma^*_n = \max S(d_{n+1})$ by Lemma 7.5.17, part 2. Then $\Gamma_{n+1} = \Gamma_{\mu_n}$, $e_{n+1} = e^*_n < \infty$ and $d_{n+2} = e^*_nm_n = m_{n+1}$. This completes the induction. The chain is infinite, so the sequence $\varphi_0, \varphi_1, \dots$ is an infinite admissible sequence.

The last claim follows from Lemma 7.5.20 and Proposition 7.5.19. $\square$

**Corollary 7.5.23 (the base field of a wild field).** Let $(F, \nu)$ be in the Setting.

1. If $F$ is wild, then $\Gamma_F$ is not finitely generated.
2. Assume HR($F$) with $x_1, \dots, x_m, t$, and let $E' = k(x, t)$. Then $(E', \nu)$ is in Setting RF with $u_i = x_i$ and $y = t$, and $\nu(E'^\times) = \Gamma_F$. If $\Gamma_F$ is not finitely generated, for example if $F$ is wild, then $E'$ is in case (A).

Status: a claim with a written proof, no check by a second person. Part 2 makes explicit a step that the proof of Proposition 3.50.7 leaves implicit.

Lean: part 1 is `Singularity.T3Assembly.not_finite_of_wild` (on `main`, tamnd/singularity-lean#720). Part 2 is not in Lean.

*Proof.* (1) A finitely generated subgroup of $\mathbb{R}$ of rational rank $m$ is free of rank $m$, and then $\Gamma_F/p\Gamma_F$ has dimension $m$ over $\mathbb{F}_p$, so $s = m$. (2) Distinct monomials $x^a$ have distinct values, so a nonzero polynomial in $x$ has a finite value, and $x_1, \dots, x_m$ are algebraically independent. The field $E'^h$ is algebraic over $E'$ (Hen1), so $F$ is algebraic over $E'$, and $\operatorname{trdeg}_kE' = m + 1$. So $t$ is transcendental over $k(x)$. The valuation of $E'$ is trivial on $k$, of rank one, and its residue field lies between $k$ and $\kappa_F = k$. So $E'$ is in Setting RF. The henselization is immediate (Hen1), so $\nu(E'^\times) \subseteq \Gamma_F \subseteq \nu(E'^{h\times}) = \nu(E'^\times)$. The last claim is Proposition 7.5.22. $\square$

### The chart in case (a)

In this subsection $(E, \nu)$ is in Setting RF and in case (A), with an infinite admissible sequence $Q_1, Q_2, \dots$ in $L_0[y]$ (Proposition 7.5.22). We build regular local rings of $E$ in which a given finite set of polynomials becomes a set of monomials. The relations $Q_{l+1} = Q_l^{e_l} - c_lM_l + H_l$ say that the elements $Q_l^{e_l}/M_l$ have the value $0$ and the residue $c_l$. A toric chart makes these elements units, and it makes the relation terms multiples of the new parameters.

**The data.** Let $n \ge 1$. The data (D1) are the admissible sequence $Q_1, \dots, Q_n$ in $L_0[y]$ and a monic $\psi \in L_0[y]$ of degree $d_{n+1}$ with $\nu(\psi) > e_n\gamma_n$. Let $X = (u_1, \dots, u_m, T_1, \dots, T_n)$ be variables, and write $X^a$ for $a \in \mathbb{Z}^{m+n}$. Let $\operatorname{ev} \colon k[X^{\pm 1}] \to E$ be the map of $k$-algebras with $u_i \mapsto u_i$ and $T_j \mapsto Q_j$. Let $\varepsilon_1, \dots, \varepsilon_{m+n}$ be the unit vectors, and put
$$w(a) = \sum_{i=1}^m a_i\nu(u_i) + \sum_{j=1}^n a_{m+j}\gamma_j.$$
Then $\nu(\operatorname{ev}(X^a)) = w(a)$. A box monomial $N = u^aQ^\alpha$ of level at most $n$ has the *exponent* $\exp(N) = (a, \alpha, 0)$, so that $\operatorname{ev}(X^{\exp(N)}) = N$. For $1 \le l \le n$ put $r_l = e_l\varepsilon_{m+l} - \exp(M_l)$. Then $\operatorname{ev}(X^{r_l}) = Q_l^{e_l}/M_l$, and the coordinates $m + j$ of $\exp(M_l)$ with $j \ge l$ are $0$ (Lemma 7.5.18).

**Lemma 7.5.24 (the lattice).** In (D1), the kernel $\Lambda$ of $w$ on $\mathbb{Z}^{m+n}$ has the basis $r_1, \dots, r_n$. The map $w$ induces an isomorphism of $\mathbb{Z}^{m+n}/\Lambda$ onto $\Gamma_n$, a free group of rank $m$.

Status: a claim with a written proof. This is Lemma 3.47.3 for the data (D1).

Lean: `Singularity.T3ToricChart.exists_basis_ker_weight`, `range_weight` and `finrank_range_weight` (tamnd/singularity-lean#840). The facts of the data (D1) that the lemma needs are hypotheses: the values $\nu(u_i)$ are independent, $e_l$ divides as in (D1), and $w(\exp(M_l)) = e_l\gamma_l$. No named hypothesis.

*Proof.* We have $w(r_l) = e_l\gamma_l - \nu(M_l) = 0$. Let $a \in \Lambda$, and let $l$ be the largest index with $a_{m+l} \ne 0$. Then $a_{m+l}\gamma_l \in \Gamma_{l-1}$, so $e_l$ divides $a_{m+l}$, and $a - (a_{m+l}/e_l)r_l$ lies in $\Lambda$ and is $0$ in the coordinates $m + j$ with $j \ge l$. After at most $n$ such steps we reach $a'' \in \Lambda$ with $a''_{m+j} = 0$ for all $j$. Then $a'' = 0$, because the $\nu(u_i)$ are linearly independent over $\mathbb{Q}$. So the $r_l$ generate $\Lambda$. They are linearly independent, because the matrix of their coordinates $m + 1, \dots, m + n$ is triangular with the diagonal $e_1, \dots, e_n$. The image of $w$ is generated by $\Gamma_0$ and the $\gamma_j$, so it is $\Gamma_n$. It is a finitely generated subgroup of $\mathbb{R}$ inside $\mathbb{Q}\Gamma_0$, so it is free of rank $m$. $\square$

The next lemma replaces the subdivision of a cone [Ful93, Section 2.6] in Sections 3.47 and 3.50. Let $\mathcal{N}$ be a lattice of rank $q \ge 1$, let $\mathcal{M} = \operatorname{Hom}(\mathcal{N}, \mathbb{Z})$, and let $\mathcal{M}_{\mathbb{R}} = \operatorname{Hom}(\mathcal{N}, \mathbb{R})$. A *convex cone* is a subset closed under sums and under products with real numbers $\ge 0$. For $v_1, \dots, v_q$ we write $\operatorname{cone}(v_1, \dots, v_q)$ for the set of their combinations with coefficients $\ge 0$.

**Lemma 7.5.25 (a unimodular cone around a form).** Let $\sigma \subseteq \mathcal{M}_{\mathbb{R}}$ be a convex cone, and let $\bar w$ be an interior point of $\sigma$ that is injective on $\mathcal{N}$. Then there is a basis $g_1, \dots, g_q$ of $\mathcal{M}$ with $\bar w \in \operatorname{cone}(g_1, \dots, g_q) \subseteq \sigma$.

Status: elementary. This is Lemma 5.5.7. We give the proof again.

This statement is not in Lean.

The idea. First find a rational simplicial cone around $\bar w$ inside $\sigma$. Then cut it into smaller cones by a lattice point of the half open parallelotope. The index of the lattice of the cone that contains $\bar w$ goes down, so the process stops at index one.

*Proof.* Identify $\mathcal{M}$ with $\mathbb{Z}^q$ by a basis, and let $|v|$ be the largest absolute value of a coordinate. For linearly independent $v_1, \dots, v_q \in \mathcal{M}$, the number $D = |\det(v_1, \dots, v_q)|$ is the index of $\sum_i\mathbb{Z}v_i$ in $\mathcal{M}$.

Step 1. Choose $\varepsilon > 0$ such that $\sigma$ contains each $v$ with $|v - \bar w| < \varepsilon$. Choose $\omega_0 \in \mathbb{Q}^q$ and a rational $\delta$ with $0 < \delta \le \varepsilon/2$ and $|\omega_0 - \bar w| < \delta$. The cube $|v - \omega_0| \le \delta$ lies in $\sigma$ and contains $\bar w$. It is the convex hull of its rational vertices. So $\bar w$ is a combination of vertices with coefficients $\ge 0$. Take such a combination $\bar w = \sum_{i \in I}\lambda_iv_i$, all $\lambda_i > 0$, with $|I|$ as small as possible. If $\sum_{i \in I}\mu_iv_i = 0$ with some $\mu_i > 0$, put $c = \min\{\lambda_i/\mu_i : \mu_i > 0\}$. Then $\bar w = \sum_i(\lambda_i - c\mu_i)v_i$ has fewer nonzero coefficients, which is false. So the $v_i$, $i \in I$, are linearly independent. If $|I| < q$, the rational linear system $v_i(n) = 0$, $i \in I$, has a nonzero solution $n \in \mathcal{N}$, and then $\bar w(n) = 0$, against the injectivity. So $|I| = q$. Scale each $v_i$ by a positive integer to put it in $\mathcal{M}$. Then $\bar w \in \operatorname{cone}(v_1, \dots, v_q) \subseteq \sigma$.

Step 2. Let $C = \operatorname{cone}(v_1, \dots, v_q) \subseteq \sigma$ contain $\bar w$, with $v_i \in \mathcal{M}$ linearly independent and $D > 1$. Choose $v' \in \mathcal{M} \setminus \sum_i\mathbb{Z}v_i$, write $v' = \sum_ia'_iv_i$, and let $v = \sum_ia_iv_i$ with $a_i = a'_i - \lfloor a'_i\rfloor \in [0, 1)$. Then $v \in \mathcal{M} \cap C$, and some $a_i > 0$. For each $i$ with $a_i > 0$ let $C_i$ be the cone on $v$ and the $v_j$ with $j \ne i$. Its determinant is $a_iD$, an integer in $[1, D)$. The cones $C_i$ cover $C$: for $y = \sum_jx_jv_j$ with $x_j \ge 0$, let $c = \min\{x_i/a_i : a_i > 0\}$, attained at $i_0$. Then $y = cv + \sum_j(x_j - ca_j)v_j$ with coefficients $\ge 0$ and the coefficient $0$ at $i_0$, so $y \in C_{i_0}$. So $\bar w$ lies in a cone $C_i \subseteq C$ with a smaller determinant. Repeat. The determinant is a positive integer, so it reaches $1$, and then the generators form a basis of $\mathcal{M}$. $\square$

**Lemma 7.5.26 (the cone).** Let $N \ge 1$, let $w \colon \mathbb{Z}^N \to \mathbb{R}$ be a nonzero homomorphism, and let $r_1, \dots, r_s$ be a basis of $\Lambda = \ker w$. Put $q = N - s$. Let $W \subset \mathbb{Z}^N$ be finite with $w(a) \ge 0$ for each $a \in W$. Then there are $\beta_1, \dots, \beta_q \in \mathbb{Z}^N$ with these properties.

1. $(\beta_1, \dots, \beta_q, r_1, \dots, r_s)$ is a basis of $\mathbb{Z}^N$.
2. $w(\beta_j) > 0$ for each $j$, and $w(\beta_1), \dots, w(\beta_q)$ are linearly independent over $\mathbb{Q}$.
3. Write $a = \sum_jb_j(a)\beta_j + \sum_l\theta_l(a)r_l$ with integers $b_j(a)$ and $\theta_l(a)$, and put $b(a) = (b_1(a), \dots, b_q(a))$. Then $b(a) \ge 0$ for each $a \in W$, and $w(a) = \sum_jb_j(a)w(\beta_j)$ for each $a$. So $b(a) \ne 0$ if $w(a) > 0$.

Status: a claim with a written proof, no check by a second person. This is Lemma 3.47.4 and Lemma 3.50.2, with Lemma 7.5.25 in the place of [Ful93, Section 2.6], as Proposition 5.5.8 already notes. The interior point argument is shorter than the one in Lemma 3.47.4.

Lean: `Singularity.T3ToricChart.exists_isConeBasis`, `IsConeBasis.exists_pos` and `finrank_range_add_card` (tamnd/singularity-lean#840), for a homomorphism $w \colon M \to \mathbb{R}$ on a free group $M$ of finite rank. The proof uses the lattice lemma of Volume 5, `Singularity.latticeLemma`, for the image of $w$, in place of Lemma 7.5.25. No named hypothesis. `Singularity.T3AdaptedChart.exists_adapted_chart`, `exists_adapted_chart_of_lifts` and `exists_adapted_chart_principal` (tamnd/singularity-lean#970, tamnd/singularity-lean#989) also give the cone basis (`IsConeBasis`) of the chart that they build. `Singularity.T3ChartGoodRing.hasFreeValues_chartX` and `hasFreeValues_chartX_evOf` (tamnd/singularity-lean#986) use it to show that the values of the parameters $x_j$ are linearly independent.

*Proof.* Let $\mathcal{N} = \mathbb{Z}^N/\Lambda$ with the projection $\pi$, and let $\bar w \colon \mathcal{N} \to \mathbb{R}$ be the map that $w$ induces. It is injective. So $\mathcal{N}$ is finitely generated and torsion free, hence free, and its rank is $N - s = q \ge 1$, because $w \ne 0$. Extend $\bar w$ to $\mathcal{N}_{\mathbb{R}}$, so $\bar w \in \mathcal{M}_{\mathbb{R}}$.

Let $\tau \subseteq \mathcal{N}_{\mathbb{R}}$ be the convex cone generated by the nonzero elements $v_1, \dots, v_M$ of $\pi(W)$, and let $\sigma = \{g \in \mathcal{M}_{\mathbb{R}} : g \ge 0 \text{ on } \tau\}$, a convex cone. For each $i$, $\bar w(v_i) \ge 0$, and $\bar w(v_i) \ne 0$ by injectivity. Let $c = \min_i\bar w(v_i) > 0$ ($c = 1$ if $M = 0$). Each $g$ with $|g(v_i) - \bar w(v_i)| < c$ for all $i$ is positive on each $v_i$, so it lies in $\sigma$. These $g$ form an open set that contains $\bar w$. So $\bar w$ is an interior point of $\sigma$.

Lemma 7.5.25 gives a basis $g_1, \dots, g_q$ of $\mathcal{M}$ with $\bar w = \sum_j\lambda_jg_j$, all $\lambda_j \ge 0$, and $g_j \in \sigma$. Let $n_1, \dots, n_q$ be the dual basis of $\mathcal{N}$. Then $\lambda_j = \bar w(n_j)$, and $\lambda_j \ne 0$ by injectivity. Choose $\beta_j$ with $\pi(\beta_j) = n_j$. (1) The sequence $0 \to \Lambda \to \mathbb{Z}^N \to \mathcal{N} \to 0$ is exact, so $(\beta, r)$ is a basis. (3) $b_j(a) = g_j(\pi(a))$. For $a \in W$, $\pi(a) \in \tau$ and $g_j \in \sigma$, so $b_j(a) \ge 0$. Since $w(r_l) = 0$, $w(a) = \sum_jb_j(a)w(\beta_j)$. (2) $w(\beta_j) = \lambda_j > 0$. A rational relation $\sum_jq_j\lambda_j = 0$ becomes an integer relation after scaling, and it gives $\bar w(\sum_jq_jn_j) = 0$, so all $q_j = 0$. $\square$

**The relation set.** In (D1), $S_{\mathrm{rel}}$ is the set of these vectors: for $1 \le l \le n - 1$, the vector $\varepsilon_{m+l+1} - \exp(M_l)$ and the vectors $\exp(N) - \exp(M_l)$ for the box monomials $N$ of $H_l$; and the vectors $\exp(N) - \exp(M_n)$ for the box monomials $N$ of $H_\psi$. Each has $w > 0$: $w(\varepsilon_{m+l+1} - \exp(M_l)) = \gamma_{l+1} - e_l\gamma_l > 0$ by Lemma 7.5.17, part 3, and $w(\exp(N) - \exp(M_l)) = \nu(N) - e_l\gamma_l > 0$ by Lemma 7.5.18.

**Proposition 7.5.27 (the toric chart).** Take the data (D1) and a finite set $W \supseteq S_{\mathrm{rel}}$ with $w \ge 0$ on $W$. Let $\beta_1, \dots, \beta_m$ be given by Lemma 7.5.26 for $N = m + n$, the basis $r_1, \dots, r_n$ of Lemma 7.5.24, and $W$. Let $\xi_j = X^{\beta_j}$ and $\zeta_l = X^{r_l}$, let $A = k[\xi_1, \dots, \xi_m, \zeta_1^{\pm 1}, \dots, \zeta_n^{\pm 1}]$, and let $x_j = \operatorname{ev}(\xi_j)$ and $z_l = \operatorname{ev}(\zeta_l)$. Let $A' = \operatorname{ev}(A)$, $P' = \{g \in A' : \nu(g) > 0\}$ and $R = A'_{P'}$.

1. $A'$ has the fraction field $E$, and $\nu \ge 0$ on $A'$.
2. $R$ is a regular local ring of dimension $m + 1$, essentially of finite type over $k$, with fraction field $E$, dominated by $\nu$. It has the regular system of parameters $(x_1, \dots, x_m, t)$ with $t = \psi/M_n$ and $\nu(t) = \nu(\psi) - e_n\gamma_n > 0$. The values $\nu(x_j)$ are linearly independent over $\mathbb{Q}$.
3. For each $a$, $\operatorname{ev}(X^a) = x^{b(a)}z^{\theta(a)}$ with $z^{\theta(a)} \in R^\times$. For $a \in W$, $\operatorname{ev}(X^a) \in R$, and if also $w(a) > 0$, then $\operatorname{ev}(X^a) \in (x_1, \dots, x_m)R$.

Status: a claim with a written proof. This is Proposition 3.47.5, parts 1 to 3, for the data (D1). It uses [Har, Chapter I, Theorem 1.8A], and Lemma 7.5.26 in the place of [Ful93, Section 2.6].

Lean: part 3 is `Singularity.T3ToricChart.ev_eq_prod`, `ev_mem_of_nonneg` and `exists_ev_eq_mul_of_pos` (tamnd/singularity-lean#840), for each local subalgebra $R$ with the $x_j$ in its maximal ideal and the $z_l$ units. Parts 1 and 2 are in the module `T3ToricChartRegular` (tamnd/singularity-lean#860), in the same namespace: the ring $R$ is `chartRing`, and `isLocalRing_chartRing`, `essFiniteType_chartRing`, `isFractionRing_chartRing` and `IsToricChartData.isRegularLocalRing` give its properties. The proof counts dimensions with the formula of Lemma 3.43.2 in place of [Har, Chapter I, Theorem 1.8A]. `isToricChartData_of_isConeBasis` gives the chart from the basis of Lemma 7.5.26. The values of $x_j$, $z_l$ and $t$ and the relations $z_l - c_l \in (t, x)A'$ are hypotheses. No named hypothesis. `Singularity.T3ToricChartData.exists_isToricChartData` (tamnd/singularity-lean#937) gives these hypotheses from the data (D1), by Lemma 7.5.24, Lemma 7.5.26 and the proof of the proposition. From the admissible sequence, $\psi$ and a finite set $W_0$ with $w \ge 0$ on $W_0$, it gives the exponents $\exp(M_l)$, the constants $c_l$, a finite set $W \supseteq W_0$, the basis $(\beta, r)$ of Lemma 7.5.26 with $r_l = e_l\varepsilon_{m+l} - \exp(M_l)$, and the data `IsToricChartData` for $x_j = \operatorname{ev}(X^{\beta_j})$, $z_l = \operatorname{ev}(X^{r_l})$, the $c_l$ and $t = \psi/M_n$. It also writes $t + c_n$ as a $k$-linear combination of monomials $\operatorname{ev}(X^a)$ in $A'$, and it shows that the image of $w$ has the rank $m$. This result has no named hypothesis. Lemma 7.5.20 enters as a hypothesis: the coefficients of the $Q_j$ and of $\psi$ lie in a $k$-subalgebra of $K_0$ that lies in the $k$-span of the monomials $u^a$, that is, in $L_0$. `Singularity.T3ChartGoodRing.isGoodRing` (tamnd/singularity-lean#986) proves that $R$ is a good ring (Definition 7.5.32) with the parameters $x_1, \dots, x_m$ and $t$, for each valuation subring equivalent to $\nu$. Its hypotheses are that $A' = k[x, z^{\pm 1}]$ generates $E$, that $\operatorname{trdeg}_kE = m + 1$, and that the values of the $x_j$ are linearly independent. `hasFreeValues_chartX` and `hasFreeValues_chartX_evOf` give the last hypothesis from the cone basis of Lemma 7.5.26. `Singularity.T3ChartStepInput.stepInput` (tamnd/singularity-lean#992) turns the chart into the input of Theorem 6.7.4. No named hypothesis.

The idea. The torus $k[X^{\pm 1}]$ has new coordinates $\xi, \zeta$. The relations of the chain become equations $\zeta_l - c_l = G_l(\xi, \zeta)$ with $G_l$ in the ideal of $\xi$. At the point $\xi = 0$, $\zeta = c$ these equations are smooth, with independent linear parts $\zeta_l - c_l$. So their common zero set is regular there, and its dimension is $m + 1$, the dimension of $E$.

*Proof.* By Lemma 7.5.26, part 1, the monomials $\xi_1, \dots, \xi_m, \zeta_1, \dots, \zeta_n$ are a basis of the group of monomials of $k[X^{\pm 1}]$. So they are algebraically independent, and $X^a = \xi^{b(a)}\zeta^{\theta(a)}$. The ring $A$ is a polynomial ring in $\xi$ over the Laurent ring in $\zeta$.

(1) The fraction field of $A'$ contains $\operatorname{ev}(X^a)$ for all $a$, so it contains $u_1, \dots, u_m$ and $Q_1 = y - c$ with $c \in L_0$, and so it is $E$. We have $\nu(x_j) = w(\beta_j) > 0$ and $\nu(z_l) = w(r_l) = 0$, so $\nu \ge 0$ on $A'$.

(2) $P'$ is a prime of $A'$. Let $P = \operatorname{ev}^{-1}(P')$. It contains each $\xi_j$, and it contains each $\zeta_l - c_l$, because $c_l$ is the residue of $z_l = Q_l^{e_l}/M_l$. The ideal $P_0 = (\xi, \zeta_1 - c_1, \dots, \zeta_n - c_n)$ is maximal with $A/P_0 = k$, since all $c_l \ne 0$. So $P = P_0$, and $A_P$ is regular of dimension $m + n$ with these $m + n$ generators of its maximal ideal.

For $1 \le l \le n - 1$ let $G_l = X^{\varepsilon_{m+l+1} - \exp(M_l)} - \sum_Nc_NX^{\exp(N) - \exp(M_l)}$, with the sum over the terms $c_NN$ of $H_l$, and let $h_l = \zeta_l - c_l - G_l$. The exponents of $G_l$ lie in $S_{\mathrm{rel}}$ and have $w > 0$, so each monomial of $G_l$ is $\xi^b\zeta^\theta$ with $b \ge 0$, $b \ne 0$ (Lemma 7.5.26, part 3). So $G_l \in (\xi)A$. The relation $Q_{l+1} = Q_l^{e_l} - c_lM_l + H_l$, divided by $M_l$, says $\operatorname{ev}(h_l) = 0$. In $A_P$, $\zeta_l - c_l \in (h_l, \xi)$. So the $m + n$ elements $\xi_1, \dots, \xi_m, h_1, \dots, h_{n-1}, \zeta_n - c_n$ generate the maximal ideal of $A_P$, and they form a regular system of parameters. So $\bar A = A_P/(h_1, \dots, h_{n-1})$ is a regular local ring of dimension $m + 1$ with the regular system of parameters given by $\xi$ and $\zeta_n - c_n$. It is a domain [Mat, Theorem 14.3].

The map $\operatorname{ev}$ induces a surjection $A_P \to R$ that kills the $h_l$, so a surjection $\bar A \to R$. Since $A/P = k$ maps onto $A'/P'$, the ideal $P'$ is maximal. The ring $A'$ is a finitely generated $k$-domain with fraction field $E$ of transcendence degree $m + 1$. By [Har, Chapter I, Theorem 1.8A], $\dim R = \operatorname{ht}P' = (m + 1) - \dim A'/P' = m + 1$. The kernel of $\bar A \to R$ is a prime $\mathfrak{Q}$. If $\mathfrak{Q} \ne 0$, then $\dim R = \dim\bar A/\mathfrak{Q} < \dim\bar A = m + 1$, which is false. So $R \cong \bar A$, and $(x_1, \dots, x_m, z_n - c_n)$ is a regular system of parameters of $R$.

Let $G_\psi = \sum_Nc_NX^{\exp(N) - \exp(M_n)}$ over the terms of $H_\psi$. As above, $\operatorname{ev}(G_\psi) \in (x)R$. Lemma 7.5.18, divided by $M_n$, gives $t = \psi/M_n = z_n - c_n + \operatorname{ev}(G_\psi)$. So $(x, t)$ generates the maximal ideal, and it is a regular system of parameters, with $\nu(t) = \nu(\psi) - e_n\gamma_n > 0$.

$R$ is a localization of $A'$, so it is essentially of finite type over $k$ with fraction field $E$. Let $g \in A' \setminus P'$. Since $A'/P' = k$, there is $c \in k^\times$ with $\nu(g - c) > 0$, so $\nu(g) = 0$. So $\nu \ge 0$ on $R$ and $\nu > 0$ on $P'R$. So $\nu$ dominates $R$. The values $\nu(x_j) = w(\beta_j)$ are linearly independent by Lemma 7.5.26.

(3) $z_l$ is a unit of $A'$. For $a \in W$, $b(a) \ge 0$, and $b(a) \ne 0$ if $w(a) > 0$. $\square$

**Expansions.** Let $g \in L_0[y]$ be nonzero with $\deg g < d_{n+1}$. Lemma 7.5.16 writes $g$ as a finite sum of terms $c\,u^aQ^\alpha$ with $c \in k^\times$ and pairwise different values. So
$$g = \sum_{a \in \operatorname{Exp}(g)}c_a\operatorname{ev}(X^a), \qquad c_a \in k^\times,$$
with a finite set $\operatorname{Exp}(g) \subset \mathbb{Z}^{m+n}$ on which $w$ is injective. Let $a_0(g)$ be its element of least $w$. Then $\nu(g) = w(a_0(g))$. Let $\operatorname{Dif}(g) = \{a - a_0(g) : a \in \operatorname{Exp}(g)\}$. Its nonzero elements have $w > 0$. For $g = 1$, $\operatorname{Exp}(1) = \{0\}$.

**Lemma 7.5.28 (the monomial lemma).** In Proposition 7.5.27, let $g$ be as above with $\operatorname{Dif}(g) \subseteq W$, and let $a_0 = a_0(g)$. Then $g = c_{a_0}x^{b(a_0)}v$ with $v \in R^\times$.

Status: a claim with a written proof. This is Lemma 3.47.6.

Lean: `Singularity.T3ToricChart.exists_sum_eq_mul_unit` (tamnd/singularity-lean#840), for each local subalgebra $R$ as in part 3 of Proposition 7.5.27. No named hypothesis.

*Proof.* We have $g = c_{a_0}\operatorname{ev}(X^{a_0})\big(1 + \sum_{a \ne a_0}(c_a/c_{a_0})\operatorname{ev}(X^{a - a_0})\big)$. Each $a - a_0$ with $a \ne a_0$ lies in $W$ and has $w > 0$, so the sum lies in $(x)R$ by Proposition 7.5.27, part 3, and the bracket is a unit. Also $\operatorname{ev}(X^{a_0}) = x^{b(a_0)}z^{\theta(a_0)}$ with $z^{\theta(a_0)} \in R^\times$. $\square$

**Proposition 7.5.29 (the chart in case (a)).** Let $(E, \nu)$ be in Setting RF and in case (A), with the infinite admissible sequence $Q_1, Q_2, \dots$ in $L_0[y]$. Let $Z \subset L_0[y] \setminus \{0\}$ be finite. Choose $i \ge 1$ with $d_{i+1} > \deg f$ for each $f \in Z$. Take (D1) with $n = i$ and $\psi = Q_{i+1}$, and let
$$W = S_{\mathrm{rel}} \cup \bigcup_{f \in Z}\operatorname{Dif}(f) \cup \{a_0(f) - a_0(g) : f, g \in Z \cup \{1\},\ \nu(f) \ge \nu(g)\}.$$
Let $R$ be the ring of Proposition 7.5.27, and put $b(f) = b(a_0(f))$. Then:

- (R1) $R$ is regular, essentially of finite type over $k$, with fraction field $E$, and dominated by $\nu$.
- (R2) $R$ has a regular system of parameters $(x_1, \dots, x_m, t)$, with $t = Q_{i+1}/M_i$, and $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$.
- (R3) Each $f \in Z$ is $f = x^{b(f)}v_f$ with $b(f) \in \mathbb{Z}^m$ and $v_f \in R^\times$.
- (R4) If $f, g \in Z \cup \{1\}$ and $\nu(f) \ge \nu(g)$, then $b(f) \ge b(g)$. Here $b(1) = 0$.

The exponent $b(f)$ in (R3) is unique, and $\nu(f) = \sum_jb_j(f)\nu(x_j)$.

Status: a claim with a written proof. This is Proposition 3.47.7, with Theorem 3.47.2, part 2, in case (a).

This statement is not in Lean.

*Proof.* The index $i$ exists, since $d_l \to \infty$. The data are (D1), since $\nu(Q_{i+1}) > e_i\gamma_i$ by Lemma 7.5.17, part 3. Each $f \in Z$ has an expansion, since $\deg f < d_{i+1}$. The set $W$ is finite, and $w \ge 0$ on it, since $w(a_0(f) - a_0(g)) = \nu(f) - \nu(g)$. So Proposition 7.5.27 applies, and it gives (R1) and (R2). Lemma 7.5.28 gives (R3) with $v_f = c_{a_0}v$. For (R4), $b$ is linear, so $b(f) - b(g) = b(a_0(f) - a_0(g)) \ge 0$, by Lemma 7.5.26, part 3. If $x^bv = x^{b'}v'$ with units $v, v'$, then $\sum_j(b_j - b'_j)\nu(x_j) = 0$, so $b = b'$ by the linear independence. $\square$

The uniqueness argument by values replaces the argument by unique factorization in the proof of Theorem RF (Remark 7.5.42, gap 4).

**Theorem 7.5.30 (Theorem RF in case (a)).** Let $(E, \nu)$ be in Setting RF, and assume that $\Gamma = \nu(E^\times)$ is not finitely generated. Then the conclusion of Proposition 7.5.29 holds for each finite $Z \subset L_0[y] \setminus \{0\}$, M($E$) holds, and $\nu$ has local uniformization on $E$.

Status: a claim with a written proof. This is Theorem 3.47.2, parts 2 to 4, in case (a). It uses Proposition 7.5.22, (1) gives (2), and so Lemma 7.5.21, part 1, Lemma 7.5.45 and Corollary 5.12.4, part 1. It also uses [Har, Chapter I, Theorem 1.8A]. It does not use Theorems 7.5.11, 7.5.12 and 7.5.13, so it does not use [Kuh10], [Nar21] and [NN]. The project knows no literature source for these charts in case (a).

Lean: the claim M($E$) is the named hypothesis `Singularity.T3Assembly.RationalM p r` (on `main`, tamnd/singularity-lean#720), in this form: $F$ is in the Setting, $\Gamma_F$ is not finitely generated, $x_1, \dots, x_m, t \in F$, the values of the $x_i$ are linearly independent, and $F$ is finite over $E = k(x, t)$. At commit 363d9b0 this named hypothesis is not proved in Lean. Later Lean work proves the claim M($E$) of the theorem in rank one. `Singularity.T3RFKeyChain.hasPropertyM_of_not_fg` (tamnd/singularity-lean#881) proves that $k(x, t)$ has M and local uniformization when the valuation has rank one and the value group is not finitely generated. Its only named hypothesis is `Singularity.T3CaseAInfinite.LimitStepFacts`. This is part 4 of Lemma 7.5.45 for the valuations of Setting RF, with the defectless henselization of Corollary 5.12.4, part 1. The docstring of `LimitStepFacts` names [Kuh10], [Nar21] and [NN], but for a general valuation of rank one the statement is false (Remark 7.5.46). In case (A), `hasPropertyM_of_isCaseA` and `hasPropertyM_of_isCaseA_of_rankOne` give M with no named hypothesis. The last step is Theorem 5.13.11, part 3, for free values: `Singularity.T3RFChain.hasPropertyM_of_isKeyChain`, with `chartStep_holds`, `chainCharts_holds` and `chainStates_holds` (tamnd/singularity-lean#879), on the structures `ChainStates`, `ChainCharts` and `ChartStep` of Section 5.13 without monomial data modulo $p$ (tamnd/singularity-lean#868). This route goes through Section 5.13 in place of the charts of Proposition 7.5.29, which are not in Lean as stated. Box R1 of tamnd/singularity-lean#673 is done (tamnd/singularity-lean#950): `Singularity.T3RationalMProof.rationalM_of_limitStepFactsRF` proves `RationalM` from the named hypothesis `Singularity.T3RationalMProof.LimitStepFactsRF`, which is `LimitStepFacts` for the valuations of Setting RF. The structure `IsT2Data` of the Setting gives rank one and the residue field $k$. So Lemma 7.5.20 in higher rank and the ranks of Theorem 3.46.15 are not needed, and the step from M($E$) to the form of `RationalM`, where $F$ is finite over $E$, is Proposition 7.5.44, which R1 proves. Box L1 of tamnd/singularity-lean#673 proves `LimitStepFacts` for Setting RF by Lemma 7.5.45 from the named hypothesis `AbhyankarDefectless`, and `Singularity.T3LimitStepRF.rationalM_of_defectlessRF` gives `RationalM` (tamnd/singularity-lean#991). Box L2 proves `AbhyankarDefectless` in rank one (tamnd/singularity-lean#993), and the case of higher rank stays the named hypothesis `AbhyankarDefectlessHigherRank`, which `RationalM` does not need. `Singularity.T3RankOneDefectless.rationalM_holds` (tamnd/singularity-lean#1013) proves `RationalM p r` with no named hypothesis.

The idea. Write each element as a quotient of two polynomials. Put all numerators, denominators and cross products into one set $Z$. Then (R3) makes every element a monomial, and (R4) turns the order of the values into divisibility.

*Proof.* By Proposition 7.5.22, $E$ is in case (A) with an infinite admissible sequence in $L_0[y]$, and Proposition 7.5.29 applies.

M($E$). The ring $R$ for $Z = \{1\}$, with $D = \{x_1, \dots, x_m\}$, is a state. Let $(R_0, D_0)$ be a state and $\Sigma \subset E^\times$ finite. Write $R_0 = k[g_1, \dots, g_r]_{\mathfrak{q}}$ with nonzero $g_i \in R_0$. Write each element of $\{g_1, \dots, g_r\} \cup D_0 \cup \Sigma$ as $a/b$ with $a, b \in k[u][y] \setminus \{0\}$. Let $Z$ consist of all these $a$ and $b$, and of $ab'$ and $a'b$ for all pairs $a/b$, $a'/b'$ in $\Sigma$. Let $R$ be the ring of Proposition 7.5.29 for $Z$, and $D = \{x_1, \dots, x_m\}$. Then $(R, D)$ is a state, and each $a/b$ above is $x^{b(a) - b(b)}v_av_b^{-1}$.

1. $R_0 \subseteq R$: each $g_i = a/b$ has $\nu(a) \ge \nu(b)$, so $b(a) \ge b(b)$ by (R4), and $g_i \in R$. An element $s \in k[g] \setminus \mathfrak{q}$ is a unit of $R_0$, so $\nu(s) = 0$, and $s \in R^\times$ by (U).
2. Each element of $D_0$ is a monomial of $(R, D)$, so $(R, D)$ is later than $(R_0, D_0)$.
3. Each $s = a/b \in \Sigma$ is a monomial. If $s' = a'/b' \in \Sigma$ and $\nu(s) \ge \nu(s')$, then $\nu(ab') \ge \nu(a'b)$, so $b(ab') \ge b(a'b)$, and $s/s' = x^{b(ab') - b(a'b)}v_{ab'}v_{a'b}^{-1} \in R$. The values are totally ordered, so $\Sigma$ is totally ordered by divisibility.

Local uniformization. Lemma 7.5.3 gives LU($E$), and Volume 3, Proposition 4.1.6 gives local uniformization. $\square$

**Example 7.5.31 (the chart for $\Gamma = \mathbb{Z}[1/\ell]$).** Let $m = 1$, $u = u_1$, let $\ell \ne p$ be a prime, and let $E = k(u, y)$ with $y = \sum_{i \ge 1}u^{1 - \ell^{-i}}$ in the field of Hahn series $k((u^{\mathbb{Q}}))$, with $\nu(u) = 1$. Example 3.46.17 shows that $y$ is transcendental over $k(u)$ and $\Gamma = \mathbb{Z}[1/\ell]$. This group is not finitely generated, so $E$ is in case (A) (Proposition 7.5.22). The chain starts with $Q_1 = y$, $\gamma_1 = 1 - 1/\ell$, $e_1 = \ell$, $M_1 = u^{\ell-1}$, $c_1 = 1$ and $Q_2 = y^\ell - u^{\ell-1}$ with $\gamma_2 = \ell - 1 + (\ell - 1)/\ell^2$ and $H_1 = 0$ (Example 3.46.17).

Let $Z = \{y - u\}$. Then $\deg(y - u) < d_2 = \ell$, so $i = 1$, and we use (D1) with $n = 1$ and $\psi = Q_2$. Here $w(a) = a_1 + a_2(1 - 1/\ell)$ and $r_1 = (1 - \ell, \ell)$. The relation set is empty. The expansion of $y - u$ has the exponents $(0, 1)$ and $(1, 0)$ with values $1 - 1/\ell < 1$. So $a_0 = (0, 1)$, $\operatorname{Dif} = \{0, (1, -1)\}$, and $W = \{0, (1, -1), (0, 1)\}$. Take $\beta_1 = (1, -1)$. The matrix with the rows $\beta_1$, $r_1$ has determinant $1$, and $w(\beta_1) = 1/\ell$. Then $\theta(a) = a_1 + a_2$ and $b(a) = \ell a_1 + (\ell - 1)a_2 = \ell w(a)$, which is $\ge 0$ on $W$.

Put $x = u/y$ and $z = y^\ell/u^{\ell-1}$. Then $u = x^\ell z$ and $y = x^{\ell-1}z$. There is no relation, so $A' = k[x, z^{\pm 1}]$, and
$$R = k[x, z]_{(x, z - 1)}, \qquad t = z - 1, \qquad \nu(x) = \frac1\ell, \qquad \nu(t) = \frac{\ell - 1}{\ell^2}.$$
Also $y - u = x^{\ell-1}z(1 - x)$, with $b = \ell - 1$ and the unit $z(1 - x)$. The degree bound matters: $Q_2 = u^{\ell-1}t = x^{\ell(\ell-1)}z^{\ell-1}t$ is not $x^b$ times a unit, because $t$ is a parameter. For $Q_2$ we need $i = 2$.

Status: a worked example. This is Example 3.47.10. The computation was checked again for this text, with no check by a second person.

This statement is not in Lean.

### Good rings, and the equivalence of M and HR

Now $(F, \nu)$ is in the Setting of Definition 7.1.1. A finite extension of $F$ with an extension of $\nu$ is again in the Setting, because the value group grows by a torsion group and the residue field stays $k$ (Section 3.50). A local ring $A \subseteq F$ that contains $k$ and is dominated by $\nu$ has the residue field $k$. If it is a domain essentially of finite type over $k$ with fraction field $F$, then $\dim A = m + 1$. Here and below we use Lemma 3.43.2: for a local domain $A$ essentially of finite type over $k$ whose fraction field has transcendence degree $n$ over $k$, (DF1) $\dim A + \operatorname{trdeg}_k\kappa(A) = n$, and (DF2) $\operatorname{ht}\mathfrak{P} + \dim A/\mathfrak{P} = \dim A$ for each prime $\mathfrak{P}$.

**Definition 7.5.32 (good ring).** A *good ring* of $F$ is a regular local ring $S \subseteq F$, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$, with a regular system of parameters $(x_1, \dots, x_m, t)$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. We call $(x, t)$ its *parameters*.

Status: a definition. This is Definition 3.50.1.

This statement is not in Lean.

Then $(S, \{x_1, \dots, x_m\})$ is a state, and $\nu(x^av) = \sum_ia_i\nu(x_i)$ for $v \in S^\times$. The ring $R$ of Proposition 7.5.29 is a good ring of $E$.

**Lemma 7.5.33 (the chart lemma).** Let $(L, \nu)$ be a valued function field over $k$ with residue field $k$, and $n = \operatorname{trdeg}_kL$. Let $R \subseteq L$ be a regular local ring of dimension $d$, essentially of finite type over $k$, dominated by $\nu$. Let $\xi_1, \dots, \xi_e \in L$ with $\nu(\xi_i) \ge 0$ and residues $\lambda_i \in k$. Let $C = R[\xi_1, \dots, \xi_e]$, $\mathfrak{p} = \mathfrak{m}_L \cap C$ and $T = C_{\mathfrak{p}}$, and assume that $T$ has the fraction field $L$. Let $\mathfrak{n} = (\mathfrak{m}_R, X_1 - \lambda_1, \dots, X_e - \lambda_e) \subseteq R[X_1, \dots, X_e]$, $P = R[X]_{\mathfrak{n}}$, and $\pi \colon P \to L$ the map with $X_i \mapsto \xi_i$. Let $h_1, \dots, h_c \in P$ and $g_1, \dots, g_n \in \mathfrak{n}P$ with $c + n = d + e$, $\pi(h_j) = 0$, and such that $(h, g)$ generates $\mathfrak{n}P$. Then $\pi$ induces an isomorphism $P/(h) \to T$, and $T$ is a regular local ring of dimension $n$ with the regular system of parameters $(\pi(g_1), \dots, \pi(g_n))$. It is essentially of finite type over $k$, dominated by $\nu$, with fraction field $L$, and $R \subseteq T$.

Status: a claim with a written proof. This is Lemma 3.50.3.

This statement is not in Lean.

*Proof.* The residue field of $R$ is $k$, so $\mathfrak{n}$ is maximal with $R[X]/\mathfrak{n} = k$. By (DF1) for $R$ and for $P$, $\dim P = d + e$, and $\mathfrak{n}P$ is generated by $d + e$ elements. So $P$ is regular, and $(h, g)$ is a regular system of parameters. Let $\bar P = P/(h)$. Dividing a Noetherian local ring by one element lowers the dimension by at most one (Volume 1, Lemma 1.1.4). So $\dim\bar P \ge n$. Its maximal ideal is generated by the $n$ images of the $g_j$, so $\dim\bar P = n$, and $\bar P$ is regular, hence a domain [Mat, Theorem 14.3]. The preimage of $\mathfrak{p}$ in $R[X]$ contains $\mathfrak{m}_R$ and each $X_i - \lambda_i$, so it is $\mathfrak{n}$. So $\pi$ is defined on $P$ with values in $T$, and it is onto $T$. It kills the $h_j$. The ring $T$ is essentially of finite type, it lies in $\mathcal{O}_L$ with $\mathfrak{m}_T = \mathfrak{m}_L \cap T$, and its fraction field is $L$, so $\dim T = n$ by (DF1). The kernel of $\bar P \to T$ is a prime of height $\dim\bar P - \dim T = 0$ by (DF2), so it is $0$. $\square$

To check that $(h, g)$ generates $\mathfrak{n}P$, it is enough to check that the parameters of $R$ and the $X_i - \lambda_i$ lie in the ideal $(h, g)$.

**Proposition 7.5.34 (a good ring lies over a rational base).** Let $S$ be a good ring of $F$ with parameters $(x, t)$, and let $E' = k(x, t)$. Then $x_1, \dots, x_m, t$ are algebraically independent over $k$, $F$ is finite over $E'$, $(E', \nu)$ is in Setting RF with $u_i = x_i$ and $y = t$, and $E' \subseteq F \subseteq E'^h$. So HR($F$) holds.

Status: a claim with a written proof. This is Proposition 3.50.5, without its last sentence. It uses facts (Hen1), (Hen4) to (Hen6), and [Mat, Theorems 8.4 and 14.3].

Lean: in part. The embedding $E' \subseteq F \subseteq E'^h$ is in Lean with no named hypothesis. `Singularity.T7GoodRing.goodRingLeHenselization` (tamnd/singularity-lean#861) proves the statement `Singularity.GoodRingLeHenselization`, which is Proposition 3.50.5, with the henselization of $E'$ inside an algebraic closure of $F$. The density and the separability are `Singularity.T3GoodRingStep.denseSubfield_of_span_eq` and `isSeparable_and_limit_of_le` (tamnd/singularity-lean#981): the parameters of $S$ generate a dense subfield, and each element of $F$ is separable over it and a limit of its elements. With `hasRationalHenselianSubfield_of_le` (Krasner's lemma) they give HR in the form that Theorem 6.7.4 uses (`Singularity.T3GoodRingStep.hasRationalHenselianSubfield_of_isGoodRing`). No named hypothesis. The claim that $(E', \nu)$ is in Setting RF is not in Lean in this form.

The idea. The completion of $S$ is a power series ring in $x, t$. So $S$ is flat and unramified over $B = k[x, t]_{(x, t)}$, hence a local ring of an étale $B$-algebra. An étale algebra over $B$ with a rational point lifts into each henselian ring over $B$, in particular into the valuation ring of $E'^h$.

*Proof.* Step 1. The completion $\hat S$ is a complete regular local ring of dimension $m + 1$ with residue field $k$ and maximal ideal $(x, t)$. The map $k[[X, T]] \to \hat S$ with $X_i \mapsto x_i$, $T \mapsto t$ is onto [Mat, Theorem 8.4]. Its kernel is a prime, and it is $0$, because a nonzero prime of $k[[X, T]]$ would give $\dim\hat S < m + 1$. So $x, t$ are algebraically independent, and $F$ is finite over $E'$, because $\operatorname{trdeg}_kF = m + 1$.

Step 2. Let $B = k[x, t]_{(x, t)}$. Elements of $k[x, t]$ outside $(x, t)$ have the value $0$ and are units of $S$ by (U). So $B \subseteq S$, $\mathfrak{m}_BS = \mathfrak{m}_S$, both residue fields are $k$, and $\hat B = k[[X, T]] \to \hat S$ is an isomorphism.

Step 3. $S$ is flat over $B$. Let $M' \to M$ be injective. Then $M' \otimes_B\hat S \to M \otimes_B\hat S$ is injective, since $\hat S \cong \hat B$ is flat over $B$. This is the map $(M' \otimes_BS) \otimes_S\hat S \to (M \otimes_BS) \otimes_S\hat S$, and $\hat S$ is faithfully flat over $S$, so $M' \otimes_BS \to M \otimes_BS$ is injective.

Step 4. $S$ is a local ring of a finitely generated $B$-algebra $A'$ at a prime $\mathfrak{q}'$. At $\mathfrak{q}'$ the map is flat (Step 3) and unramified (Step 2). By (Hen6) there is $s \notin \mathfrak{q}'$ with $A = A'_s$ étale over $B$, and $S = A_{\mathfrak{q}}$ with $\kappa(\mathfrak{q}) = k$.

Step 5. By Step 1 and the argument of Corollary 7.5.23, part 2, $(E', \nu)$ is in Setting RF.

Step 6. Take $E'^h \subseteq F^h$ by (Hen1). Let $H = \mathcal{O}_{F^h}$ and $H' = \mathcal{O}_{E'^h}$. Since the valuation of $E'^h$ is the restriction of that of $F^h$, $H' = H \cap E'^h$. Both are henselian with residue field $k$ by (Hen1) and (Hen5). Let $\chi \colon A \to \kappa(\mathfrak{q}) = k$. By (Hen6), there is exactly one map of $B$-algebras $A \to H'$ that reduces to $\chi$, and exactly one map $A \to H$ that reduces to $\chi$. The map $\iota \colon A \to S \subseteq H$ reduces to $\chi$, because the residue map $k \to k$ is the identity on $k$. The map $A \to H' \subseteq H$ also reduces to $\chi$. So they agree, and $\iota(A) \subseteq H'$. Elements of $A \setminus \mathfrak{q}$ map to units of $S$, which have the value $0$ and so are units of $H'$. So $S \subseteq H'$, and $F = \operatorname{Frac}S \subseteq E'^h$, with the restricted valuation. $\square$

**Lemma 7.5.35 (good rings from M).** Assume M($F$). Let $A \subseteq F$ be a local ring, essentially of finite type over $k$ and dominated by $\nu$; $A = k$ is allowed. Let $Z \subset F^\times$ be finite. Then there is a good ring $R$ with parameters $(x, t)$ such that $A \subseteq R$ and each $z \in Z$ is $x^{a(z)}u_z$ with $a(z) \in \mathbb{Z}^m$ and $u_z \in R^\times$, and $a(z) \ge 0$ if $\nu(z) \ge 0$.

Status: a claim with a written proof. This is Lemma 3.50.6. It uses Lemma 7.5.26 in the place of [Ful93, Section 2.6].

This statement is not in Lean.

*Proof.* Step 1. Write $A = B_{\mathfrak{q}}$ with $B = k[b_1, \dots, b_s]$. Choose $z_1, \dots, z_m \in F^\times$ with $\mathbb{Q}$-independent values. Let $\Sigma$ consist of $1$, the $z_i$, the nonzero $b_j$ and $Z$. M($F$) gives a state $(A_1, D_1)$, $D_1 = \{y_1, \dots, y_r\}$, in which $\Sigma$ consists of monomials and is totally ordered by divisibility.

Step 2. By (C), each nonzero $b_j$ lies in $A_1$, and by (U) the elements of $B \setminus \mathfrak{q}$ are units. So $A \subseteq A_1$.

Step 3. The values $\nu(z_i)$ are integer combinations of the $\nu(y_j)$, so $r \ge m$. Also $r \le \dim A_1 = m + 1$.

Step 4. If $r = m$, the $\nu(y_j)$ are linearly independent. Complete $D_1$ to a regular system of parameters $(y, t)$. Then $A_1$ is a good ring.

Step 5. Let $r = m + 1$, and $w_1(c) = \sum_jc_j\nu(y_j)$ on $\mathbb{Z}^{m+1}$. Its image has rational rank $m$, so its kernel is $\mathbb{Z}r_0$. Let $\zeta = y^{r_0}$, with value $0$ and residue $c_\zeta$. Lemma 7.5.26 for $w_1$, $r_0$ and the unit vectors gives $\beta_1, \dots, \beta_m$ with $(\beta, r_0)$ a basis, $\mathbb{Q}$-independent positive values $w_1(\beta_i)$, and $\varepsilon_j = \sum_ib_i(j)\beta_i + c(j)r_0$ with $b(j) \ge 0$, $b(j) \ne 0$. Put $x'_i = y^{\beta_i}$. Then $y_j = x'^{b(j)}\zeta^{c(j)}$. Apply Lemma 7.5.33 to $A_1$, $d = m + 1$, $\xi = (x'_1, \dots, x'_m, \zeta)$ with residues $(0, \dots, 0, c_\zeta)$, $h_j = y_j - X'^{b(j)}Z^{c(j)}$ for $j \le m + 1$, and $g = (X'_1, \dots, X'_m, Z - c_\zeta)$. Here $Z$ is a unit of $P$, $c + n = 2m + 2 = d + e$, and $y_j \in (h_j, X')$. It gives a good ring $R'$ with parameters $(x', \zeta - c_\zeta)$ and $A_1 \subseteq R'$. Then $\zeta \in R'^\times$, each $y_j$ is a monomial in $x'$ times a unit, and so is each $z \in Z$, by rule (D).

Step 6. Now $R$ is a good ring with $A \subseteq R$ and $z = x^{a(z)}u_z$. Let $W_0$ consist of the unit vectors and the $a(z)$ with $\nu(z) \ge 0$. Lemma 7.5.26 for $w(a) = \sum_ia_i\nu(x_i)$ on $\mathbb{Z}^m$ (here $\Lambda = 0$) gives a basis $\beta$ with $b(a) \ge 0$ on $W_0$ and $b(\varepsilon_i) \ne 0$. Put $x''_i = x^{\beta_i}$, so $x_i = x''^{b(\varepsilon_i)}$. Lemma 7.5.33 with $\xi = x''$, residues $0$, $h_i = x_i - X''^{b(\varepsilon_i)}$ and $g = (X'', t)$ gives a good ring $R''$ with parameters $(x'', t)$ and $R \subseteq R''$, and $z = x''^{b(a(z))}u_z$. $\square$

**Theorem 7.5.36 (M, good rings and HR).** Let $(F, \nu)$ be in the Setting. These statements are equivalent.

1. M($F$).
2. $F$ has a good ring.
3. HR($F$).

Each of them gives local uniformization of $\nu$. In particular, part 3 of Theorem 7.1.3 holds.

Status: a claim with a written proof. This is Proposition 3.50.7 with Lemma 3.45.6. When $\Gamma_F$ is not finitely generated, all steps are written in this section, with Corollary 5.12.4, part 1, and the quoted inputs are the facts (Hen1) to (Hen6) and the cited results of [Har], [Mat] and [Eis95]. Theorems 7.5.11, 7.5.12 and 7.5.13 do not enter (Theorem 7.5.30). When $\Gamma_F$ is finitely generated, the step from 3 to 1 uses Theorem 3.47.2, part 3, in case (b), which this section does not write again.

Lean: the step from part 3 to part 1, when $\Gamma_F$ is not finitely generated, is `Singularity.T3Assembly.hasPropertyM_of_hasRationalHenselianSubfield`, proved from the named hypothesis `Singularity.T3Assembly.RationalM p r`, and the local uniformization is `Singularity.T3Assembly.hasLocalUniformization_of_hasRationalHenselianSubfield` (on `main`, tamnd/singularity-lean#720). The other steps are not in Lean.

*Proof.* 1 gives 2: Lemma 7.5.35 with $A = k$ and $Z = \emptyset$. 2 gives 3: Proposition 7.5.34. 3 gives 1: by Corollary 7.5.23, $E' = k(x, t)$ is in Setting RF with $\nu(E'^\times) = \Gamma_F$, of rational rank $m$. So case (V) of Proposition 7.5.19 does not occur. If $\Gamma_F$ is not finitely generated, Theorem 7.5.30 gives M($E'$). If $\Gamma_F$ is finitely generated, it is free of rank $m$, $E'$ is in case (b), and Theorem 3.47.2, part 3, gives M($E'$). Since $F$ is finite over $E'$ inside $E'^h$, Lemma 7.5.5 gives M($F$). Lemma 7.5.3 gives LU($F$), and Volume 3, Proposition 4.1.6, gives local uniformization. $\square$

For a wild field $F$, Corollary 7.5.23 puts us in the first case. So for Target T3 the proof of part 3 of Theorem 7.1.3 is complete in this section, up to the quoted results.

### A direct route to local uniformization

Target T3 asks for M($F$). For local uniformization alone there is a shorter route. By Lemma 7.5.7, HR($F$) says that $F$ is a finite separable extension of $E' = k(x, t)$ in which $E'$ is dense. Then $F$ lies in $E'^h$, and Corollary 7.5.8 shows that, near the center, $F$ is an étale neighborhood of a chart of $E'$. Regularity goes up along étale maps. So local uniformization goes up from $E'$ to $F$, and we do not need states, moves or products of monomials.

**Lemma 7.5.37 (local uniformization goes up inside the henselization).** Let $(K, \nu)$ be a valued function field over $k$ with LU($K$), and let $F \subseteq K^h$ be a finite extension of $K$, with the restriction of the valuation of $K^h$. Then LU($F$) holds.

Status: a claim with a written proof, no check by a second person. It uses Lemma 7.5.4, parts 1, 2, 4 and 5, and the facts (Hen1), (Hen4) and (Hen5).

Lean: `Singularity.T1EtaleLift.hasLocalUniformization_of_denseSubfield` (on `main`; for a finite separable extension in which the smaller field is dense) with `Singularity.T2Assembly.finite_separable_dense_of_le_henselization` (on `main`). The Lean proof uses an etale generator and not Lemma 7.5.4. In the setting of Target T3 with the smaller field $k(x, t)$, the two steps are joined in `Singularity.T3Assembly.hasLocalUniformization_of_le_henselization` (on `main`, tamnd/singularity-lean#720).

The idea. Choose a chart $S$ of $K$ so large that the given elements of $F$ come from $S^h$. Then the ring $R' = S^h \cap F$ of Lemma 7.5.4 is a regular chart of $F$ that contains them.

*Proof.* Let $Z \subseteq \mathcal{O}_F$ be finite. Let $\mathcal{S}$ be the directed family of Step 1 of the proof of Lemma 7.5.5, and fix generators $e_1, \dots, e_l$ of $F/K$ in $\mathcal{O}_F$. The elements of $Z$ and the $e_j$ lie in $\mathcal{O}_F \subseteq \mathcal{O}_{K^h}$. By (Hen5), there is $S_1 \in \mathcal{S}$ such that they are images of elements of $S_1^h$. Write $S_1 = (C_1)_{\mathfrak{q}_1}$ with $C_1 = k[h_1, \dots, h_n]$ and $h_i \in \mathcal{O}_K$.

LU($K$) for the set $\{h_1, \dots, h_n\}$ gives an affine model $B$ of $K/k$ with $h_i \in B \subseteq \mathcal{O}_K$ such that $S = B_{\mathfrak{m}_K \cap B}$ is regular. The elements of $C_1 \setminus \mathfrak{q}_1$ lie in $B$ and have the value $0$, so they are units of $S$. So $S_1 \subseteq S$, the inclusion is local, and $S \in \mathcal{S}$. As in Step 3 of the proof of Lemma 7.5.5, the elements of $Z$ and the $e_j$ are images of elements of $S^h$. The ring $S$ is regular, so it is normal, and Lemma 7.5.4, part 1, puts these elements in $S^h \subseteq \mathcal{O}_{K^h}$. So $F$ lies in the fraction field $L$ of $S^h$.

Let $R'$ be the ring of Lemma 7.5.4 for $S$ and $F$. By parts 2 and 5, $R'$ is regular, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$. By part 4, $Z \subseteq S^h \cap F = R'$. The model step gives an affine model $B'$ of $F/k$ with $Z \subseteq B' \subseteq \mathcal{O}_F$ and $B'_{\mathfrak{m}_F \cap B'} = R'$, which is regular. $\square$

**Proposition 7.5.38 (local uniformization of the rational base in case (a)).** Let $(E, \nu)$ be in Setting RF, and assume that $\Gamma$ is not finitely generated. Then LU($E$) holds.

Status: a claim with a written proof, no check by a second person. It is a part of Theorem 7.5.30 with a proof that does not pass through M.

This statement is not in Lean.

*Proof.* Let $Z \subseteq \mathcal{O}_E$ be finite, and drop $0$ from $Z$. Write each $z \in Z$ as $a_z/b_z$ with $a_z, b_z \in k[u][y] \setminus \{0\}$. Apply Proposition 7.5.29 (through Proposition 7.5.22) to the finite set $Z'$ of all $a_z$ and $b_z$. It gives a ring $R$ with (R1) to (R4). Since $\nu(z) \ge 0$, we have $\nu(a_z) \ge \nu(b_z)$, so $b(a_z) \ge b(b_z)$ by (R4), and $z = x^{b(a_z) - b(b_z)}v_{a_z}v_{b_z}^{-1} \in R$ by (R3). So $Z \subseteq R$. The model step gives an affine model $B'$ with $Z \subseteq B' \subseteq \mathcal{O}_E$ and $B'_{\mathfrak{m}_E \cap B'} = R$, which is regular by (R1). $\square$

**Corollary 7.5.39 (the direct route).** Let $(F, \nu)$ be in the Setting, assume HR($F$), and assume that $\Gamma_F$ is not finitely generated. For example, $F$ can be wild. Then $\nu$ has local uniformization on $F$.

Status: a claim with a written proof, no check by a second person. It gives the conclusion of Theorem 7.5.36 on local uniformization without M.

Lean: `Singularity.T3Assembly.hasLocalUniformization_of_hasRationalHenselianSubfield` (on `main`, tamnd/singularity-lean#720), by the route through M and the named hypothesis `Singularity.T3Assembly.RationalM p r`, and not by the direct route. Proposition 7.5.38 is not in Lean.

*Proof.* By Corollary 7.5.23, $E' = k(x, t)$ is in Setting RF, and its value group $\Gamma_F$ is not finitely generated. Proposition 7.5.38 gives LU($E'$). By HR($F$), $F$ is a finite extension of $E'$ inside $E'^h$. (Equivalently, by Lemma 7.5.7: $F/E'$ is finite separable and $E'$ is dense in $F$.) Lemma 7.5.37 gives LU($F$), and Volume 3, Proposition 4.1.6, gives local uniformization. $\square$

**Remark 7.5.40 (the routes and their inputs).** We compare the routes from HR($F$) to local uniformization, for $\Gamma_F$ not finitely generated.

- Route A, through M. HR($F$), then Corollary 7.5.23, then M($E'$) by Theorem 7.5.30, then M($F$) by Lemma 7.5.5, then LU($F$) by Lemma 7.5.3. Inputs: Corollary 5.12.4, part 1, and Lemma 7.5.45 (in place of Theorems 7.5.11 to 7.5.13); Volume 3, Section 3.3; the facts (Hen1) to (Hen5); Lemma 7.5.25 (that is, Lemma 5.5.7); [Har, Chapter I, Theorem 1.8A]; [Mat, Theorems 14.3, 15.1 and 20.3]; [Eis95, Corollary 13.13]; Volume 3, Proposition 4.1.6. The converse directions of Theorem 7.5.36 add (Hen6), [Mat, Theorem 8.4], Lemma 3.43.2 and Volume 1, Lemma 1.1.4.
- Route B, the direct route of Corollary 7.5.39. HR($F$), then Corollary 7.5.23, then LU($E'$) by Proposition 7.5.38, then LU($F$) by Lemma 7.5.37. Inputs: the same inputs for the chart of $E'$ (Corollary 5.12.4, part 1, Lemma 7.5.45, Volume 3, Section 3.3, Lemma 5.5.7, [Har]); the facts (Hen1), (Hen2), (Hen4) and (Hen5); Lemma 7.5.4; [Mat, Theorems 15.1 and 20.3]; [Eis95, Corollary 13.13]; Volume 3, Proposition 4.1.6. If one starts from the form of Lemma 7.5.7, add (Hen3) and Lemma 7.5.6. Route B does not use states, the products $ab'$ in the proof of Theorem 7.5.30, Lemma 7.5.5, the good rings of Lemmas 7.5.33 and 7.5.35, or (Hen6). It gives local uniformization, but not M($F$). Target T3 asks for M($F$), so the main line is route A.
- Route C. Theorem 5.13.11, part 3, through Lemma 5.13.8, part 2, gives local uniformization of $E'$ in the setting of Chapter 5 without the toric chart of this section. It still needs the infinite chain of Proposition 7.5.22.

Both routes A and B rest on the same hard input: the infinite elementary chain of key polynomials in case (A). The difference is only in the step from $E'$ to $F$.

### A worked example: going up

**Example 7.5.41 (a square root over the $\ell$-field).** Let $p \ne 2$, and let $E = k(u, y)$, $\nu$, $x$, $z$, $t$ and $R = k[x, z]_{(x, z - 1)}$ be as in Example 7.5.31. Let $F = E(w)$ with $w^2 = 1 + u$.

First, $w \notin E$. The field $k(u)$ is algebraically closed in $k(u, y)$, because $y$ is transcendental over $k(u)$. So $w \in E$ would give $w \in k(u)$, but $1 + u$ is not a square in $k(u)$. So $[F : E] = 2$.

Second, $F$ embeds in $E^h$. The polynomial $X^2 - (1 + u)$ has coefficients in $\mathcal{O}_E$, and its reduction $X^2 - 1$ has the simple root $1$, since $p \ne 2$. The valuation ring of $E^h$ is henselian (Hen5), so it has a root $w$ with residue $1$. We take this root, and $F$ gets the restricted valuation. So HR($F$) holds with $x$ and $t$, and $\Gamma_F = \mathbb{Z}[1/\ell]$ by (Hen1).

Third, the chart of $F$. In $R$ we have $u = x^\ell z$, so $w^2 = 1 + x^\ell z$. Let $R'' = R[w]_{(x, z - 1, w - 1)}$. The ring $R[w] = R[W]/(W^2 - 1 - x^\ell z)$ is free over $R$, and the derivative $2w$ is a unit at the point $w = 1$. So $R''$ is a local ring of an étale $R$-algebra, as Corollary 7.5.8 predicts. It is regular of dimension $2$. Since
$$w - 1 = \frac{x^\ell z}{w + 1},$$
and $w + 1$ is a unit of $R''$, the maximal ideal of $R''$ is $(x, t)$. So $(x, t)$ stays a regular system of parameters, as Lemma 7.5.4, part 5, says. The ideal $(x, z - 1, w - 1)$ of $R[w]$ is $\mathfrak{m}_F \cap R[w]$, because its generators have positive values and the quotient is $k$. The integral closure $S'$ of $R$ in $F$ is integral over $R \subseteq R''$, and $R''$ is normal with fraction field $F$, so $S' \subseteq R''$. Elements of $S'$ outside $\mathfrak{m}_F$ are units of $R''$ by (U). So $S'_{\mathfrak{n}} \subseteq R''$, and $R'' \subseteq S'_{\mathfrak{n}}$ since $R[w] \subseteq S'$. So $R''$ is the ring $R'$ of Lemma 7.5.4 for $S = R$.

Fourth, monomials. In $R''$, $w - 1 = x^\ell \cdot z(w + 1)^{-1}$ is a monomial with exponent $\ell$, and $y - u = x^{\ell - 1}\cdot z(1 - x)$ is a monomial with exponent $\ell - 1$. So $y - u$ divides $w - 1$ in $R''$, as the values $\nu(y - u) = 1 - 1/\ell < 1 = \nu(w - 1)$ ask.

Status: a worked example, no check by a second person.

This statement is not in Lean.

### The check of item C7

**Remark 7.5.42 (the check of Theorem 3.47.2 in case (a): steps, gaps and repairs).** Item C7 of tamnd/singularity-handbook#715 asks for a full check of the proof of Theorem 3.47.2 in case (a). We read each step of Sections 3.45, 3.46, 3.47 and 3.50 that this case uses, and we wrote each one again above. We found no false step. We list the steps, and then the gaps and the repairs.

The steps that we checked, with the place of the new proof:

1. Section 3.45: Lemma 3.45.6 (Lemma 7.5.3); Lemma 3.45.7, Steps 1 to 6 (Lemma 7.5.4); Lemma 3.45.8, Steps 1 to 6, with the directed family (Lemma 7.5.5); Lemma 3.45.11 (Lemma 7.5.6).
2. Section 3.46: Lemma 3.46.2 (Lemma 7.5.10); Lemma 3.46.6 (Lemma 7.5.14); Lemmas 3.46.8, 3.46.9 and 3.46.10 (Lemmas 7.5.16 to 7.5.18); Proposition 3.46.11 (Proposition 7.5.19); Lemma 3.46.12 (Lemma 7.5.20); Lemma 3.46.13, with the index, the values, the field $L$ and the contradiction (Lemma 7.5.21); Proposition 3.46.14, part 1, and Theorem 3.46.15 (Proposition 7.5.22).
3. Section 3.47: Lemmas 3.47.3 and 3.47.4 (Lemmas 7.5.24 to 7.5.26); Proposition 3.47.5, with $P = P_0$, the count of generators, regularity, the dimension formula, the kernel $0$, the parameter $t$ and domination (Proposition 7.5.27); Lemma 3.47.6 (Lemma 7.5.28); Proposition 3.47.7, with the index $i$, the data (D1), $w \ge 0$ on $W$ and (R4) by linearity (Proposition 7.5.29); Theorem 3.47.2, parts 2 to 4, in case (a) (Theorem 7.5.30).
4. Section 3.50: Lemma 3.50.3 (Lemma 7.5.33); Proposition 3.50.5, Steps 1 to 7 (Proposition 7.5.34 and Theorem 7.5.36); Lemma 3.50.6, Steps 1 to 6 (Lemma 7.5.35); Proposition 3.50.7 (Theorem 7.5.36).

The gaps and the repairs:

1. Lemmas 3.47.4 and 3.50.2 use a subdivision of a fan from [Ful93, Section 2.6] without a precise statement. We use Lemma 5.5.7 instead (Lemma 7.5.25), as Proposition 5.5.8 already notes. Our cone $\tau$ is generated only by $\pi(W)$, and the interior point argument takes a minimum over finitely many generators (Lemma 7.5.26). So [Ful93] is no longer needed.
2. Case (a) needs only one direction: a value group that is not finitely generated gives an infinite chain. Proposition 7.5.22 proves it without items 2 and 3 of Theorem 3.46.4 and without Proposition 3.46.14, part 2. Through Lemma 7.5.21, part 1, it does not use [Nar21] at all.
3. After the replacement of the $Q_j$ by polynomials in $L_0[y]$ (Lemma 3.46.12), the data $M_l$, $c_l$ and $H_l$ must be computed again. Section 3.46 does not say this. It is harmless (Lemma 7.5.20).
4. The proof of Theorem RF shows the uniqueness of the exponent $b(f)$ by unique factorization. The linear independence of the values $\nu(x_j)$ gives it at once (Proposition 7.5.29).
5. The proof of Proposition 3.50.7 does not say why the base field $E' = k(x, t)$ of a wild field is in case (a). Corollary 7.5.23 shows that $\nu(E'^\times) = \Gamma_F$, and that this group is not finitely generated when $F$ is wild.
6. The only use of [Kuh10] is Lemma 3.46.6, part 1. Corollary 5.12.4, part 1, gives it without [Kuh10] (Lemma 7.5.14).
7. Step 6 of the proof of Proposition 3.50.5 uses two henselian rings, $\mathcal{O}_{F^h}$ and $\mathcal{O}_{E'^h}$, and needs $\mathcal{O}_{E'^h} = \mathcal{O}_{F^h} \cap E'^h$ to compare the two lifts. We state it (Proposition 7.5.34, Step 6).
8. The limit step of Lemma 3.46.13 quotes [Nar21, Proposition 3.5] for the field $L$ and [NN] with a fact of [Kuh-book] for the unique extension of $v$ to $L$. In rank one Lemma 7.5.45 proves these facts, and its part 4 gives the index of $L$ over a defectless henselization. Remark 7.5.46 shows that part 4 needs this hypothesis. Lemma 7.5.21 uses Lemma 7.5.45 with Corollary 5.12.4, part 1.

The direct route of Corollary 7.5.39 is new. It is not a repair, because the route through M has no gap.

### The property M of $k(x, t)$ for a field of the Setting

The Lean assembly of Section 7.9 takes the step from HR($F$) to M($F$) from one named statement, `RationalM`. This subsection states it in plain mathematics and proves it from Theorem 7.5.30. The statement asks less than HR($F$): the field $F$ is finite over $E = k(x, t)$, but it need not lie in $E^h$. So the value group of $E$ can be smaller than $\Gamma_F$, and Corollary 7.5.23, part 2, does not apply. We need one more fact: the value group of $E$ has a finite index in $\Gamma_F$. It is a part of the fundamental inequality, and we prove it first.

**Lemma 7.5.43 (the index of the value group in a finite extension).** Let $(F, \nu)$ be a valued field, and let $E \subseteq F$ be a subfield with $[F : E] = n < \infty$. Put $\Gamma_F = \nu(F^\times)$ and $\Gamma_E = \nu(E^\times)$. Then $(\Gamma_F : \Gamma_E) \le n$.

Status: known. It is a part of the fundamental inequality $e f \le [F : E]$. We give the short proof.

This statement is not in Lean.

The idea. Elements whose values lie in different cosets of $\Gamma_E$ cannot cancel in a sum with coefficients in $E$.

*Proof.* We use the strict triangle inequality in this form: if $a_1, \dots, a_q \in F^\times$ have pairwise different values, then $\nu(a_1 + \dots + a_q) = \min_i \nu(a_i)$. To see it, let $a_1$ have the least value. Each $a_i$ with $i \ge 2$ has $\nu(a_i) > \nu(a_1)$, so $b = a_2 + \dots + a_q$ is $0$ or has $\nu(b) > \nu(a_1)$. In both cases $\nu(a_1 + b) = \nu(a_1)$.

Let $\gamma_1, \dots, \gamma_q \in \Gamma_F$ lie in pairwise different cosets of $\Gamma_E$. Choose $z_i \in F^\times$ with $\nu(z_i) = \gamma_i$. We show that $z_1, \dots, z_q$ are linearly independent over $E$. Let $c_1, \dots, c_q \in E$, not all $0$, and let $I$ be the set of the $i$ with $c_i \ne 0$. For $i \in I$, the value $\nu(c_iz_i) = \nu(c_i) + \gamma_i$ lies in the coset $\gamma_i + \Gamma_E$, because $\nu(c_i) \in \Gamma_E$. These cosets are pairwise different, so the values $\nu(c_iz_i)$ for $i \in I$ are pairwise different. By the strict triangle inequality, $\nu(\sum_{i \in I}c_iz_i)$ is the least of these values. This is an element of $\Gamma_F$, not $\infty$. So $\sum_i c_iz_i \ne 0$. Thus $z_1, \dots, z_q$ are linearly independent over $E$, and $q \le n$. So $\Gamma_F/\Gamma_E$ has at most $n$ elements. $\square$

**Proposition 7.5.44 (the property M of $k(x, t)$ for a field of the Setting).** Let $(F, \nu)$ be in the Setting, and assume that $\Gamma_F$ is not finitely generated. Let $x_1, \dots, x_m, t \in F$ with $x_i \ne 0$ for each $i$, such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. Let $E = k(x, t)$ with the restriction of $\nu$, and assume that $F$ is finite over $E$. Then these statements hold.

1. The elements $x_1, \dots, x_m, t$ are algebraically independent over $k$.
2. $(E, \nu)$ is in Setting RF with $u_i = x_i$ and $y = t$.
3. The value group $\Gamma_E = \nu(E^\times)$ has a finite index in $\Gamma_F$, at most $[F : E]$. It is not finitely generated.
4. M($E$) holds, and $\nu$ has local uniformization on $E$.

Status: a claim with a written proof, no check by a second person. Parts 1 to 3 are elementary. Part 4 is Theorem 7.5.30, which is Theorem 3.47.2, case (a). Through Proposition 7.5.22 and Lemma 7.5.21, part 1, it uses Lemma 7.5.45 and Corollary 5.12.4, part 1. It does not quote [Kuh10], [Nar21] or [NN]. For a wild field $F$, the hypothesis on $\Gamma_F$ holds by Corollary 7.5.23, part 1.

Lean: box R1 of tamnd/singularity-lean#673, done in tamnd/singularity-lean#950. The proposition is the named statement `Singularity.T3Assembly.RationalM p r` (on `main`, tamnd/singularity-lean#720), with $r = m$ and the letter $K$ for $F$. There the values of the $x_i$ are linearly independent over $\mathbb{Z}$ (`Singularity.HasFreeValues`), which is the same as over $\mathbb{Q}$, since one can clear denominators. For a wild field, the hypothesis on $\Gamma_F$ is `Singularity.T3Assembly.not_finite_of_wild` (Corollary 7.5.23, part 1). Part 4 is `Singularity.T3RFKeyChain.hasPropertyM_of_not_fg` (tamnd/singularity-lean#881), with the named hypothesis `Singularity.T3CaseAInfinite.LimitStepFacts`, which is part 4 of Lemma 7.5.45 for Setting RF. The proof of `RationalM` from these parts is `Singularity.T3RationalMProof.rationalM_of_limitStepFactsRF`, with the one named hypothesis `Singularity.T3RationalMProof.LimitStepFactsRF`. The structure `IsT2Data` gives rank one and the residue field $k$. The remaining input is box L1 of tamnd/singularity-lean#673 (open), the proof of `LimitStepFacts` for Setting RF, with box L2.

The idea. The elements $x_1, \dots, x_m$ have independent values, so they are independent. The transcendence degree then forces $t$ to be transcendental over $k(x)$. Lemma 7.5.43 shows that $E$ keeps almost all of $\Gamma_F$, so its value group is not finitely generated, and Theorem 7.5.30 applies.

*Proof.* Step 1 ($x_1, \dots, x_m$ are algebraically independent). For $a \in \mathbb{Z}_{\ge 0}^m$ put $x^a = x_1^{a_1} \cdots x_m^{a_m}$. Then $\nu(x^a) = \sum_i a_i\nu(x_i)$. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, so different $a$ give different values. Let $f = \sum_a c_aX^a \in k[X_1, \dots, X_m]$ be a nonzero polynomial. The valuation is trivial on $k$, so each term $c_ax^a$ with $c_a \ne 0$ has the value $\nu(x^a)$. These values are pairwise different. By the strict triangle inequality (proof of Lemma 7.5.43), $\nu(f(x))$ is the least of them, so it is not $\infty$, and $f(x) \ne 0$. So $x_1, \dots, x_m$ are algebraically independent over $k$, and $\operatorname{trdeg}_kk(x) = m$.

Step 2 ($t$ is transcendental over $k(x)$). The field $F$ is finite over $E$, so it is algebraic over $E$. So $\operatorname{trdeg}_kE = \operatorname{trdeg}_kF = m + 1$. Assume that $t$ is algebraic over $k(x)$. Then $E = k(x)(t)$ is algebraic over $k(x)$, and $\operatorname{trdeg}_kE = m$ by Step 1. This is false. So $t$ is transcendental over $k(x)$. With Step 1, this shows that $x_1, \dots, x_m, t$ are algebraically independent over $k$. This is part 1.

Step 3 (Setting RF). We check Definition 7.5.9 with $u_i = x_i$ and $y = t$. We have $m \ge 1$ by Definition 7.1.1. By Step 1, $K_0 = k(x)$ is a rational function field in $x_1, \dots, x_m$. By Step 2, $E = K_0(t)$ with $t$ transcendental over $K_0$. The restriction of $\nu$ to $E$ is trivial on $k$, because $\nu$ is. Its value group $\Gamma_E$ is a subgroup of $\Gamma_F \subseteq \mathbb{R}$. It contains $\nu(x_1)$, and $\nu(x_1) \ne 0$, because $\nu(x_1)$ alone is linearly independent over $\mathbb{Q}$. So $\Gamma_E$ is a nonzero subgroup of $\mathbb{R}$, and the restriction has rank one. Its valuation ring is $\mathcal{O}_F \cap E$, and its maximal ideal is $\mathfrak{m}_F \cap E$. So its residue field embeds in the residue field $k$ of $F$, and it contains the image of $k$. So the residue field of $E$ is $k$. The values $\nu(u_i) = \nu(x_i)$ are linearly independent over $\mathbb{Q}$ by hypothesis. So $(E, \nu)$ is in Setting RF. This is part 2.

Step 4 (the value group of $E$). By Lemma 7.5.43, $(\Gamma_F : \Gamma_E) \le [F : E]$. Assume that $\Gamma_E$ is generated by $g_1, \dots, g_a$. Let $\delta_1, \dots, \delta_b \in \Gamma_F$ be one element of each coset of $\Gamma_E$; there are finitely many cosets. Let $\gamma \in \Gamma_F$, and let $\delta_j$ be in the coset of $\gamma$. Then $\gamma = \delta_j + (\gamma - \delta_j)$ with $\gamma - \delta_j \in \Gamma_E$. So $g_1, \dots, g_a, \delta_1, \dots, \delta_b$ generate $\Gamma_F$. This is false, because $\Gamma_F$ is not finitely generated. So $\Gamma_E$ is not finitely generated. This is part 3.

Step 5 (M). By Steps 3 and 4, $(E, \nu)$ is in Setting RF, and $\nu(E^\times)$ is not finitely generated. These are the hypotheses of Theorem 7.5.30. It gives M($E$) and local uniformization of $\nu$ on $E$. This is part 4. $\square$

The proposition gives M($E$), not M($F$). To pass from $E$ to $F$, Theorem 7.5.36 uses HR($F$), that is, $F \subseteq E^h$, and Lemma 7.5.5. Under HR($F$), Corollary 7.5.23 gives the stronger fact $\Gamma_E = \Gamma_F$. Proposition 7.5.44 does not need it. This is the form that the Lean assembly uses: `Singularity.T3Assembly.hasPropertyM_of_hasRationalHenselianSubfield` applies `RationalM` to the base field $k(x, t)$ of HR($F$), and then goes up to $F$.

### The limit step in rank one

Lemma 7.5.21 needs one fact on a limit step: a limit key polynomial gives a field with one extension of the valuation, and over a defectless base the values must grow by the degree. Nart [Nar21] and Nart and Novacoski [NN] prove more general results. In rank one an elementary proof is short, and we give it here. It uses only Volume 3, Section 3.3, and the facts (Hen1) and (Hen2).

**Lemma 7.5.45 (the limit step in rank one).** Let $(K, v)$ be a valued field of rank one, with real values, and use the group $\mathbb{R}$ for the values of the valuations of $K[y]$ in Volume 3, Section 3.3. Let $\mu$ be a valuation of $K[y]$ that extends $v$, with support $0$. Let $(\varphi_i, \gamma_i)_{i \in I}$ be a continuous family of augmentations of $\mu$ of degree $d$, with $\mu_i = [\mu; \varphi_i, \gamma_i]$ (Volume 3, Definition 3.3.20). Let $\nu$ be a valuation of $K[y]$ that extends $v$, with support $0$, such that $\mu_i \le \nu$ for each $i \in I$ and $\nu(a) = \mu(a)$ for each $a$ with $\deg a < d$. Assume that some polynomial is not stable for the family, and let $\varphi$ be a limit key polynomial of degree $D$ (Volume 3, Definitions 3.3.22 and 3.3.25).

1. The polynomial $\varphi$ is irreducible over the completion $(\hat K, \hat v)$ of $(K, v)$, and over each henselization of $(K, v)$.
2. The limit augmentation $\mu' = [\mu_\infty; \varphi, \infty]$ (Volume 3, Definition 3.3.28) has the support $\varphi K[y]$. So $L = K[y]/(\varphi)$ is a field of degree $D$ over $K$. Let $\theta$ be the class of $y$. Then $w(g(\theta)) = \nu(g)$ for $\deg g < D$ defines a valuation $w$ of $L$ that extends $v$, and $w(L^\times)$ is the set of the values $\nu(g)$ of the nonzero $g \in K[y]$ with $\deg g < D$.
3. The valuation $w$ is the only extension of $v$ to $L$.
4. If the henselization of $(K, v)$ is defectless, then $e(w/v)f(w/v) = D$. If also the residue field of $w$ is the residue field of $v$, for example if the residue field of $v$ is algebraically closed, then $(w(L^\times) : v(K^\times)) = D$.

Status: a claim with a written proof, no check by a second person. It is new in this form. Part 1 replaces Theorem 7.5.13 ([NN, Section 7]) for the limit key polynomials. Part 2 replaces item 5 of Theorem 7.5.12 ([Nar21, Proposition 3.5]) with $\gamma = \infty$. Part 3 replaces the fact of [Kuh-book] after Theorem 7.5.13. The approximation in part 1 uses only that $K$ is dense in $\hat K$, so it holds in each rank. The step from $\hat K$ to the henselization uses that $\hat K$ is henselian, and (Hen2) gives this only in rank one. Part 4 needs the defectless henselization (Remark 7.5.46).

Lean: box L1 of tamnd/singularity-lean#673, in the module `T3LimitStepRF` (tamnd/singularity-lean#991). The structure `Singularity.T3LimitStepRF.LimitData` holds the setting of the lemma. Part 2 is `LimitData.supp_val0` and `LimitData.irreducible`. Part 1 is `LimitData.false_of_map_eq_mul`: $\varphi$ has no factorization into factors of smaller degree with coefficients that are limits of elements of $K$. Parts 3 and 4 are `relIndex_eq_of_defectless` and `limitStepFacts_of_defectless`, for an archimedean value group, with the defectless henselization as a hypothesis. They give the named hypothesis `Singularity.T3CaseAInfinite.LimitStepFacts`: part 4 is its conclusion `relIndex_eq`, and its condition on the residues says that the residue field of $w$ is the residue field of $v$. For the valuations of Setting RF, `limitStepFactsRF_of_defectless` and `rationalM_of_defectlessRF` give `LimitStepFactsRF r` and `RationalM p r` from the named hypothesis `Singularity.T3QuotedInputs.AbhyankarDefectless` (Corollary 5.12.4, part 1), through `henselizationDefect_eq_one_of_abhyankarDefectless`. Box L2 proves `AbhyankarDefectless` for a valuation of rank one (`Singularity.T3MonomialBaseDefectless.abhyankarDefectless_of_mulArchimedean`, tamnd/singularity-lean#993). The Lean statement has no condition on the rank, so the case of higher rank stays the named hypothesis `AbhyankarDefectlessHigherRank` (`abhyankarDefectless_of_higherRank`). Remark 7.5.46 shows that `LimitStepFacts` can fail for a valuation of rank one without a defectless henselization.

The idea. If $\varphi$ factors over $\hat K$, approximate the two factors by polynomials over $K$. Their product is stable, and it is so close to $\varphi$ that $\varphi$ is stable too. Over the henselization, the extension of $v$ to $L$ is unique, so the defectless henselization controls $e$ and $f$.

*Proof.* By Volume 3, Proposition 3.3.26, part 1, each polynomial of degree less than $D$ is stable. By Volume 3, Proposition 3.3.24, part 1, its limit $\mu_\infty(g)$ is $\nu(g)$.

(1) Fix $i_0 \in I$, and let $\lambda = \mu_{i_0}(y)$. It is a real number, since $\mu_{i_0}$ has support $0$ (Volume 3, Theorem 3.3.5, part 1). For $h = \sum_jh_jy^j$ in $\hat K[y]$ let $G(h) = \min_j(\hat v(h_j) + j\lambda)$. Term by term, $G(h + h') \ge \min(G(h), G(h'))$ and $G(hh') \ge G(h) + G(h')$. Let $i \ge i_0$. Then $\mu_i(y) \ge \mu_{i_0}(y) = \lambda$ (Volume 3, Lemma 3.3.21, part 2). So for $h \in K[y]$ we get $\mu_i(h) \ge \min_j(v(h_j) + j\mu_i(y)) \ge G(h)$.

Assume that $\varphi = AB$ with monic $A, B \in \hat K[y]$ of degrees $a \ge 1$ and $b \ge 1$. Let $U = \nu(\varphi)$. It is a real number, since $\nu$ has support $0$. The numbers $G(A)$ and $G(B)$ are real, since $A$ and $B$ are monic. The field $K$ is dense in $\hat K$. So for each $j < a$ there is $a'_j \in K$ with $\hat v(A_j - a'_j) > U - G(B) - j\lambda$, where $A_j$ is the coefficient of $y^j$ in $A$. Then $A' = y^a + \sum_{j<a}a'_jy^j$ is monic in $K[y]$ with $G(A - A') > U - G(B)$. In the same way there is a monic $B' \in K[y]$ of degree $b$ with $G(B - B') > U - G(A')$. Now $\varphi - A'B' = (A - A')B + A'(B - B')$, so $G(\varphi - A'B') > U$. The polynomial $\varphi - A'B'$ lies in $K[y]$. So for each $i \ge i_0$,
$$\mu_i(\varphi - A'B') \ge G(\varphi - A'B') > U = \nu(\varphi) \ge \mu_i(\varphi),$$
and $\mu_i(\varphi) = \mu_i(A'B')$. The polynomials $A'$ and $B'$ have degrees less than $D$, so they are stable, and their product $A'B'$ is stable (Volume 3, the remark after Definition 3.3.22). So $\mu_i(\varphi)$ is constant for large $i$, and $\varphi$ is stable. This is false. So $\varphi$ is irreducible over $\hat K$.

Let $H$ be a henselization of $(K, v)$. The field $\hat K$ is complete of rank one, so it is henselian (Hen2). By (Hen1) there is an embedding $\iota \colon H \to \hat K$ over $K$ that respects the valuations. A factorization of $\varphi$ over $H$ into two monic factors of degrees at least $1$ gives such a factorization over $\hat K$ by $\iota$. So $\varphi$ is irreducible over $H$.

(2) Let $f \in K[y]$, and let $r$ be the remainder of $f$ modulo $\varphi$. In the $\varphi$-expansion of $f$, the coefficient of $\varphi^0$ is $r$, and each other term has the value $\infty$ under $\mu'$. So $\mu'(f) = \mu_\infty(r) = \nu(r)$, by Volume 3, Definition 3.3.28, and the first paragraph. Since $\nu$ has support $0$, $\mu'(f) = \infty$ exactly when $r = 0$, that is, when $\varphi$ divides $f$. By Volume 3, Theorem 3.3.29, part 1, $\mu'$ is a valuation of $K[y]$ that extends $v$. Its support $\varphi K[y]$ is a prime ideal, so $\varphi$ is irreducible over $K$, and $L$ is a field of degree $D$. The valuation $\mu'$ induces a valuation $w$ of $L$, with $w(g(\theta)) = \mu'(g) = \nu(g)$ for $\deg g < D$, and $w$ extends $v$. Each element of $L$ is $g(\theta)$ for exactly one $g$ with $\deg g < D$. This gives the claim on $w(L^\times)$.

(3) Let $u$ be a valuation of $L$ that extends $v$, and let $(L^h, u^h)$ be a henselization of $(L, u)$. Let $H$ be a henselization of $(K, v)$, with the valuation $v_H$. The field $L^h$ is a henselian valued field extension of $(K, v)$, so (Hen1) gives an embedding $\iota \colon H \to L^h$ over $K$ that respects the valuations. By part 1, $M = H[y]/(\varphi)$ is a field of degree $D$ over $H$. Let $\iota' \colon M \to L^h$ send the class of $\sum_jc_jy^j$ to $\sum_j\iota(c_j)\theta^j$. This map is well defined, since $\iota$ fixes the coefficients of $\varphi$ and $\varphi(\theta) = 0$. It is a ring homomorphism from a field, so it is injective. Its image $\iota(H)(\theta)$ contains $L$. The map $c \mapsto u^h(\iota'(c))$ is a valuation of $M$ that extends $v_H$. The field $H$ is henselian, and each valuation of $M$ extends to an algebraic closure of $M$. So (Hen2) shows that $v_H$ has exactly one extension $w_M$ to $M$, and $u^h \circ \iota' = w_M$. For $g \in K[y]$ with the class $\bar g$ in $M$, we get $u(g(\theta)) = u^h(\iota'(\bar g)) = w_M(\bar g)$. The right side does not depend on $u$. So $v$ has only one extension to $L$, and this extension is $w$.

(4) Take $u = w$ in part 3. The field $\iota'(M)$ lies between $L$ and $L^h$, and $L^h/L$ is immediate (Hen1). So $(M, w_M)$ has the value group $w(L^\times)$ and the residue field of $w$. The extension $H/K$ is immediate too (Hen1). So $e(w_M/v_H) = e(w/v)$ and $f(w_M/v_H) = f(w/v)$. The field $H$ is defectless, and $w_M$ is the only extension of $v_H$ to $M$, so $e(w_M/v_H)f(w_M/v_H) = [M : H] = D$. This gives $e(w/v)f(w/v) = D$. If the residue fields of $w$ and $v$ agree, then $f(w/v) = 1$, and $(w(L^\times) : v(K^\times)) = e(w/v) = D$. If the residue field of $v$ is algebraically closed, then they agree, because the residue field of $w$ is algebraic over it, as $L/K$ is finite. $\square$

**Remark 7.5.46 (an Artin-Schreier defect: part 4 of Lemma 7.5.45 needs the defectless henselization).** Let $k$ be an algebraically closed field of characteristic $p$. For $m \ge 0$ let $K_m = k((t^{1/p^m}))$ with the $t$-adic valuation $v$, $v(t) = 1$, and let $K = \bigcup_mK_m$. Each $K_m$ is complete of rank one. A polynomial over $K$ has its coefficients in one $K_m$, so $K$ is henselian. Let $H$ be the henselization of $k(t^{1/p^\infty}) = \bigcup_mk(t^{1/p^m})$ inside $K$ (Hen1). It is henselian of rank one, with the value group $\mathbb{Z}[1/p]$ and the residue field $k$, since $H/k(t^{1/p^\infty})$ is immediate (Hen1).

The polynomial. Let $P = X^p - X - t^{-1}$, let $\vartheta$ be a root of $P$ in an algebraic closure of $K$, and let $w$ be the extension of $v$ to $K(\vartheta)$ (Hen2). For $m \ge 0$ put $s_m = \sum_{i=1}^mt^{-1/p^i}$, an element of $k(t^{1/p^\infty}) \subseteq H$, and $\eta_m = \vartheta - s_m$. Then $\eta_m^p - \eta_m = t^{-1/p^m}$. This value is negative, so $w(\eta_m) < 0$, and $pw(\eta_m) = -1/p^m$, that is, $w(\eta_m) = -1/p^{m+1}$. This is the computation of Volume 3, Lemma 3.2.4, with $k$ in place of $\mathbb{F}_p$. Let $a \in K_m$. Then $v(s_m - a) \in p^{-m}\mathbb{Z} \cup \{\infty\}$, and $-1/p^{m+1} \notin p^{-m}\mathbb{Z}$. So
$$w(\vartheta - a) = \min\big(-1/p^{m+1}, v(s_m - a)\big) \le -1/p^{m+1}.$$
So $\vartheta \notin K$, and the same holds for the other roots $\vartheta + c$, $c \in \mathbb{F}_p$. So $P$ is irreducible over $K$ and over $H$ (Volume 3, Example 3.2.6). Each $a \in H$ lies in some $K_m$. So the values $w(\vartheta - a)$ for $a \in H$ are negative, they lie in $\mathbb{Z}[1/p]$, and they have no largest element, since $w(\vartheta - s_{m+1}) = -1/p^{m+2}$.

The valuation $\nu$. For $f \in H[X]$ write $f = \sum_jb_j(X - \vartheta)^j$ with $b_j \in H(\vartheta)$, and let $\nu(f) = \min_jw(b_j)$. By Volume 3, Lemma 3.3.2, over $(H(\vartheta), w)$ with the variable $X - \vartheta$ and $\gamma = 0$, this is a valuation of $H[X]$ with support $0$ that extends $v$. For $a \in H$ we get $\nu(X - a) = \min(w(\vartheta - a), 0) = w(\vartheta - a)$.

The family. Let $w_0 = [v; X, -1]$ (Volume 3, Lemma 3.3.2). Then $w_0 \le \nu$, since $\nu(X) = w(\vartheta) = -1/p \ge -1$. Also $w_0(X) < \nu(X)$, and $w_0 = \nu$ on the constants. So $d = 1$ is the least degree of a monic polynomial $g$ with $w_0(g) < \nu(g)$. No monic polynomial of degree $1$ has the largest value. Volume 3, Definition 3.3.41, gives the complete family $(X - a_s, s)_{s \in S}$ of degree $1$, with $w(\vartheta - a_s) = s$. By Volume 3, Proposition 3.3.42, it satisfies the hypotheses of Lemma 7.5.45 with $H$ in place of $K$ and $\mu = w_0$. Let $s \in S$ and $Y = X - a_s$. Then $P = Y^p - Y + P(a_s)$, and $v(P(a_s)) = \sum_{c \in \mathbb{F}_p}w(a_s - \vartheta - c) = ps$, since $s < 0$. So $\mu_s(P) = \min(ps, s, ps) = ps$. These values increase strictly with $s$, so $P$ is not stable. Let $\varphi$ be a limit key polynomial, of degree $D$. The monic polynomials of degree $1$ are stable (Volume 3, Proposition 3.3.42, part 3), so $2 \le D \le p$.

The failure. Let $g \ne 0$ with $\deg g < D$, and let $s \in S$. Write $g = \sum_jc_jY^j$ with $Y = X - a_s$ and $c_j \in H$. Then $\mu_s(g) = \min_j(v(c_j) + js) \in \mathbb{Z}[1/p]$. So all stable values lie in $\mathbb{Z}[1/p] = v(H^\times)$, and $(w'(L^\times) : v(H^\times)) = 1$ for the field $L = H[X]/(\varphi)$ and its valuation $w'$ of Lemma 7.5.45, part 2. The residue field of $w'$ is $k$. So $e(w'/v)f(w'/v) = 1 < D$, and the conclusion of part 4 fails. Parts 1 to 3 hold, since $H$ has rank one. In fact $D = p$: by part 1, $L$ is a field of degree $D \ge 2$ over $H$ with $e = f = 1$, so Volume 3, Proposition 3.1.6, shows that $D$ is not prime to $p$. So $P$ is itself a limit key polynomial, and $H(\vartheta)/H$ is immediate of degree $p$. The field $H$ is henselian of rank one with an algebraically closed residue field, but it is not defectless. With $\mathbb{F}_p$ in place of $k$, the field $H$ is the henselization of $\mathbb{F}_p(t)^{1/p^\infty}$, and the same computation gives a family of degree $1$ with all stable values in $\mathbb{Z}[1/p]$ and a limit key polynomial of degree at least $2$.

The example also shows the role of the rank in Lemma 7.5.45. The approximation in part 1 works over $\hat K$ in each rank, but a complete field of higher rank need not be henselian. Then the proof of part 1 does not reach the henselization, and the proof of part 3 does not apply. The named hypothesis `Singularity.T3CaseAInfinite.LimitStepFacts` asks for the conclusion of part 4 for each family below $\nu$. The valuation $\nu$ of this remark does not satisfy it. So `LimitStepFacts` is false as a statement on all valuations of rank one. Lean uses it only for the valuations of Setting RF, where Corollary 5.12.4, part 1, gives the defectless henselization.

### Exercises

1. In Example 7.5.2, let $\Sigma = \{u^2, y\}$. Show that $\Sigma$ is not totally ordered by divisibility in the state $(A, D)$ of the example, and find a later state in which it is. Hint: $y = uy'$ and $u^2$ are not comparable in $A$, since $\nu(u) > \nu(y')$. Make one more move $u'' = u/y'$, with $\nu(u'') = 2 - \sqrt 2$.
2. Show that rule (C) fails without the hypothesis that $a$ and $b$ are comparable. Hint: in $k[u, y]_{(u, y)}$ with the valuation of Example 7.5.2, take $a = u$ and $b = y$.
3. Let $K = k(u)$ with $\nu(u) = 1$, and let $F = K(w)$ with $w^2 = 1 + u$ and $p \ne 2$. Show that $F \subseteq K^h$, and find the ring $R'$ of Lemma 7.5.4 for $S = k[u]_{(u)}$. Hint: $R' = k[u, w]_{(u, w - 1)}$, and $u$ is still a parameter.
4. Let $K = k(u)$ with $\nu(u) = 1$, and let $F = K(w)$ with $w^2 = u$ and $p \ne 2$. Show that $F$ does not embed in $K^h$. Hint: $K^h/K$ is immediate (Hen1), and $\nu(w) = 1/2$.
5. In Lemma 7.5.26, let $N = 2$, $w(a) = a_1 + a_2\sqrt 2$, and $W = \{(1, 0), (0, 1), (-1, 2)\}$. Find $\beta_1, \beta_2$. Hint: here $\Lambda = 0$, and $(1, 0)$, $(-1, 2)$ do not span $\mathbb{Z}^2$. Try $\beta_1 = (1, 0)$ and $\beta_2 = (-1, 1)$, and check $w(\beta_2) > 0$.
6. Let $E = k(u, y)$ inside the Hahn field $k((s^{\mathbb{R}}))$ with $u = s$ and $y = s^{\sqrt 2}$, with the $s$-adic valuation. Show that $E$ is in Setting RF with $m = 1$, that it is in case (V) of Proposition 7.5.19 with $l = 0$ and $Q_1 = y$, and that $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$. Hint: for $c \in k(u)$, $\nu(c) \in \mathbb{Z}$, so $\nu(y - c) = \min(\sqrt 2, \nu(c))$.
7. In Example 7.5.31, show that $y^2/u \in R$ and find its exponent. Hint: $y^2/u = x^{\ell - 2}z$, and $\nu(y^2/u) = 1 - 2/\ell$.
8. In Exercise 4, let $S = k[u]_{(u)}$, and let $R'$ be the localization of the integral closure of $S$ in $F$ at the center of $\nu$. Show that $R' = k[w]_{(w)}$ is regular, but $u$ is not a regular parameter of $R'$. Say which part of Lemma 7.5.4 fails, and why. Hint: $\mathfrak{m}_SR' = (w^2)$. Part 4 needs $F \subseteq L$.

### What this section does not prove

- It does not prove M($E'$) when $\Gamma_F$ is finitely generated. Theorem 7.5.36 quotes Theorem 3.47.2, part 3, in case (b) for this. Case (V) of Proposition 7.5.19 does not occur for the fields of the Setting.
- It does not prove HR($F$) for any field. HR is the hypothesis of part 3 of Theorem 7.1.3.
- It does not prove (UP) or (UP$_m$). For $m \ge 3$, Target T3 and (UP$_m$) have a written proof in Theorem 7.14.1, a claim of this project that no outside expert has read. Its Step 4 is Theorem 7.5.36.
- It does not prove the quoted results: Theorems 7.5.11, 7.5.12 and 7.5.13, the facts (Hen1) to (Hen6), and the cited results of [Har], [Mat] and [Eis95]. The proof of Theorem 7.5.30, and so of `RationalM`, does not use Theorems 7.5.11 to 7.5.13.
- It does not give a new proof of Lemma 5.5.7 or of Corollary 5.12.4.
- It does not show that M($F$) and local uniformization of $\nu$ on $F$ are equivalent in general. Route B gives local uniformization without M, but not M.

### Status

- Definitions 7.5.1, 7.5.9, 7.5.15 and 7.5.32 are definitions. Lemma 7.5.3 is elementary, and its Lean proof is complete. Lemma 7.5.6 is known. Theorems 7.5.11, 7.5.12 and 7.5.13 are quoted. Only Lemma 7.5.21, part 2, and Proposition 7.5.22, part 3, use them, and Theorem 7.5.30 does not use these parts.
- The restated statements are claims of this project with written proofs, from Sections 3.45, 3.46, 3.47, 3.50 and 5.5. In their form in Chapter 3, Lemmas 3.45.7 and 3.45.8 had a line by line reading inside the project. This text checked all of them again for item C7, with no check by a second person.
- Corollaries 7.5.8, 7.5.23 and 7.5.39, Proposition 7.5.22 in this form, Lemma 7.5.37, Propositions 7.5.38 and 7.5.44, Example 7.5.41, Lemma 7.5.45 and Remark 7.5.46 are new. Lemma 7.5.43 is known. They are claims with a written proof, with no check by a second person.
- Theorem 7.5.36 rests on Theorem 3.47.2 in case (b) when $\Gamma_F$ is finitely generated. For a wild field it rests only on this section, Corollary 5.12.4, part 1, and the quoted facts (Hen1) to (Hen6) and results of [Har], [Mat] and [Eis95].
- No outside expert has read this section. Lemma 7.5.3 is in Lean. Lean proves parts of Lemmas 7.5.5, 7.5.7 and 7.5.37 on `main`. The Lean assembly on `main` (tamnd/singularity-lean#720) proves the step from HR to M and local uniformization (Theorem 7.5.36 and Corollary 7.5.39) from the named hypothesis `RationalM`, which is Theorem 7.5.30. Section 7.9 describes it. Later Lean work proves Definition 7.5.9, Lemma 7.5.10, Lemma 7.5.14, part 2, and Lemma 7.5.20 in rank one (tamnd/singularity-lean#881), Proposition 7.5.19 (tamnd/singularity-lean#878), and the claim M($E$) of Theorem 7.5.30 in rank one under the named hypothesis `LimitStepFacts` (tamnd/singularity-lean#881, with tamnd/singularity-lean#868 and tamnd/singularity-lean#879). Definition 7.5.15 and Lemmas 7.5.16 to 7.5.18 are tamnd/singularity-lean#841, and Lemma 7.5.21 and Proposition 7.5.22, parts 1 and 2, are tamnd/singularity-lean#850. Lemmas 7.5.24, 7.5.26 and 7.5.28 and Proposition 7.5.27 are in Lean with no named hypothesis (tamnd/singularity-lean#840, tamnd/singularity-lean#860), with the facts of the data (D1) as hypotheses. tamnd/singularity-lean#937 gets these facts from an admissible sequence with coefficients in $L_0$, by Lemmas 7.5.24 and 7.5.26 and the proof of Proposition 7.5.27, with no named hypothesis. Lemma 7.5.20 enters there as the hypothesis on the coefficients. The embedding of Proposition 7.5.34 is in Lean with no named hypothesis (`Singularity.T7GoodRing.goodRingLeHenselization`, tamnd/singularity-lean#861). `Singularity.T3RankOneDefectless.rationalM_holds` (tamnd/singularity-lean#1013) proves the named hypothesis `RationalM` with no named hypothesis. Proposition 7.5.44 is `RationalM` in plain mathematics, with a full proof from Theorem 7.5.30. Its Lean proof is box R1 of tamnd/singularity-lean#673, done in tamnd/singularity-lean#950, from the named hypothesis `LimitStepFacts` for Setting RF. Box L1 of tamnd/singularity-lean#673 proves `LimitStepFacts` for Setting RF by Lemma 7.5.45 (tamnd/singularity-lean#991), and `rationalM_of_defectlessRF` gives `RationalM` from the named hypothesis `AbhyankarDefectless` (Corollary 5.12.4, part 1). Box L2 proves `AbhyankarDefectless` for a valuation of rank one (tamnd/singularity-lean#977, tamnd/singularity-lean#987, tamnd/singularity-lean#993), and the case of higher rank stays the named hypothesis `AbhyankarDefectlessHigherRank`. Lean proves that the ring $R$ of Proposition 7.5.27 is a good ring (tamnd/singularity-lean#986), and the density and separability claims of Proposition 7.5.34 (tamnd/singularity-lean#981), with no named hypothesis.

### Notes and references

The property M and the proof that HR gives M are from Section 3.45 and Section 3.50 of this book. The key polynomials of Section 3.46 follow MacLane and Vaquié, in the form of Nart [Nar21]. Here case (a) uses only the continuous families of Volume 3, Section 3.3, with Lemma 7.5.45. The use of the henselization follows Knaf and Kuhlmann [KK09, Proposition 3.11]. The cone lemma replaces the toric subdivision of [Ful93] by Lemma 5.5.7.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, quoted in Theorem 7.5.11, for Lemma 7.5.14, part 1. Corollary 5.12.4, part 1, replaces it, and the proof of Theorem 7.5.30 does not use it.
- [Nar21] E. Nart, MacLane-Vaquié chains of valuations on a polynomial ring, Pacific J. Math. 311 (2021), 165-195, arXiv 1911.01714. Used: the definitions and facts quoted in Theorem 7.5.12, at the places named there, for Lemma 7.5.21, part 2, and Proposition 7.5.22, part 3. The proof of Theorem 7.5.30 does not use it.
- [NN] E. Nart and J. Novacoski, The defect formula, arXiv 2207.11119. Used: the lemma quoted in Theorem 7.5.13. Lemma 7.5.45 replaces it for limit key polynomials in rank one, and no proof here depends on it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, completions and extensions of valuations, through (Hen1), (Hen2) and (Hen5), and the fact after Theorem 7.5.13, which Lemma 7.5.45, part 3, replaces in rank one.
- [Stacks] The Stacks project, the chapter on commutative algebra, the sections on henselization, étale ring maps and henselian local rings. Used: (Hen4), (Hen5) and (Hen6).
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Sections 17.6, 18.5 and 18.6. Used: (Hen4) and (Hen6).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Theorem 8.4, in Proposition 7.5.34; Theorem 14.3, in Proposition 7.5.27 and Lemma 7.5.33; Theorems 15.1 and 20.3, in the consequences of (Hen1) to (Hen6).
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Corollary 13.13, in Lemma 7.5.4.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter I, Theorem 1.8A, in Proposition 7.5.27.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Proposition 3.11, for the form of Lemma 7.5.6. No proof here depends on it.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press, 1993. Section 2.6 is used in Sections 3.47 and 3.50. This section replaces it by Lemma 5.5.7.
