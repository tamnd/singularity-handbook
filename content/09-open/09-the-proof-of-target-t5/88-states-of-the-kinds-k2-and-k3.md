---
title: "States of the kinds (K2) and (K3)"
nodes: []
sources: [Mat, EGA4, Stacks, Nag62, Ful93, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## States of the kinds (K2) and (K3)

Section 9.86 left a question open, in item 5 of its list of what stays open and in the paragraph after Corollary 9.86.19. Do the fields of kind (K2) or (K3) have a state? If such a field has a state, it is a counterexample of Type I to Question 9.85.25 (Corollary 9.86.19). If it has no state, then M and M$^h$ both fail on it, and it tells us nothing about Question 9.85.25. This section studies the question. It does not answer it.

We give six partial answers. They make the question precise, and they show where a field of kind (K2) or (K3) with a state must live.

1. Part A gives an exact criterion for a state. A valued function field $F$ with residue field $k$ has a state if and only if $F$ lies in the fraction field of the henselization of $k[y]_{(y)}$ for a transcendence basis $y$ of $F$ made of elements of positive value (Theorem 9.88.2). So a state is an étale coordinate system.
2. Part B shows that a state in which the elements of a value basis $x$ are monomials gives kind (K1) (Theorem 9.88.6). So no state of a field of kind (K2), (K3) or (K4) makes $x$ monomial (Corollary 9.88.8).
3. Part C moves the question to purely transcendental fields. A counterexample to Question 9.85.25 with a state gives a counterexample of the same type on the rational field of the parameters of the state (Theorem 9.88.10). M on the fields of $\mathcal{P}_m$ with a state is the same as M on the purely transcendental fields of $\mathcal{P}_m$ (Theorem 9.88.13).
4. Part D says where such fields must come from. They are dense subfields of the henselization of a field with M of the type of T5-R (Proposition 9.88.18).
5. Part E compares the question with Question 9.77.12. If kind (K2) is empty, kind (K3) is still not known to be empty (Proposition 9.88.22).
6. Part F shows that the outcome of M on such a field is forced: M$^h$ holds and M fails (Proposition 9.88.26).

We state the value of these results plainly. No field of kind (K2) or (K3) is known, and no candidate is known. Nothing in this section is a new case of M or of local uniformization. The reduction to purely transcendental fields is a reformulation. It does not make the question easier, but it shows where a counterexample must live.

### Setting

The field $k$ is algebraically closed of characteristic $p > 0$, as in the whole chapter. We use the valued function fields over $k$ of Definition 3.45.1 and the property M of Definition 3.45.3. For a valued field $(F, \nu)$ we write $\mathcal{O}_F$ for its valuation ring and $\mathfrak{m}_F$ for the maximal ideal of $\mathcal{O}_F$.

States. A state of a valued function field $(F, \nu)$ over $k$ is a pair $(A, D)$ as in Definition 3.45.2. The ring $A \subseteq F$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$, and dominated by $\nu$: $A \subseteq \mathcal{O}_F$ and $\mathfrak{m}_F \cap A = \mathfrak{m}_A$. We call $A$ a state ring. The set $D$, possibly empty, is a part of a regular system of parameters of $A$. A monomial of $(A, D)$ is an element $v\,y^a$ with $v \in A^\times$, $y$ the family of the elements of $D$, and $a$ an integer vector. For $a, b \in F^\times$ we say that $a$ divides $b$ in $A$ if $b/a \in A$. A state $(A', D')$ is later than $(A, D)$ if $A \subseteq A'$ and each element of $D$ is a monomial of $(A', D')$. We use the three rules of Definition 3.45.2.

- (U) An element $z \in A$ with $\nu(z) = 0$ is a unit of $A$.
- (C) If $a, b \in F^\times$ are comparable for divisibility in $A$ and $\nu(a) \le \nu(b)$, then $a$ divides $b$. In particular an element $z$ with $\nu(z) \ge 0$ that is comparable with $1$ lies in $A$.
- (D) If $A \subseteq A'$ are local rings dominated by $\nu$, then $A^\times \subseteq A'^\times$.

Henselizations. For a valued field $(F, \nu)$ we write $F^h$ for its henselization (fact (a) of Section 3.45). It is separable algebraic and immediate over $F$. For a subfield $B$ of $F^h$ we write $h(B)$ for the henselization of $B$ inside $F^h$. It lies in each henselian subfield of $F^h$ that contains $B$ ((R6) of Section 9.60, that is Lemma 3.52.1, parts 1 and 3). In particular $h(F) = F^h$. If $F$ has rank one, then each subfield $L$ of $F^h$ is dense in $h(L)$ ((R2) of Section 9.60). For a local ring $S$ we write $S^h$ for its henselization (fact (d) of Section 3.45). We use it in this form.

- (H) Let $K \subseteq F^h$ be a subfield that is a valued function field over $k$, and let $S \subseteq \mathcal{O}_K$ be a normal local domain, essentially of finite type over $k$, with fraction field $K$ and dominated by $\nu$. The valuation ring $\mathcal{O}_{F^h}$ is a henselian local ring (fact (f)), and $S \to \mathcal{O}_{F^h}$ is local. So fact (d) gives exactly one local homomorphism $S^h \to \mathcal{O}_{F^h}$ over $S$. The ring $\mathcal{O}_{h(K)}$ is henselian too, so fact (d) also gives a local homomorphism $S^h \to \mathcal{O}_{h(K)}$ over $S$. Its composite with the inclusion $\mathcal{O}_{h(K)} \subseteq \mathcal{O}_{F^h}$ is local and over $S$, so it is the first map. The field $h(K)$ is a henselization of $K$, so Lemma 3.45.7, part 1, shows that the map is injective. We view $S^h$ as a subring of $\mathcal{O}_{h(K)} \subseteq \mathcal{O}_{F^h}$. So $\operatorname{Frac}(S^h) \subseteq h(K)$.
- (H') Let $S \subseteq S'$ be two rings as in (H), with fraction fields $K \subseteq K'$, and let the inclusion be local. Then $S^h \subseteq S'^h$ inside $\mathcal{O}_{F^h}$. Indeed, the composite $S \to S' \to S'^h \subseteq \mathcal{O}_{F^h}$ is local, so fact (d) gives a local map $S^h \to S'^h$ over $S$. Its composite with $S'^h \subseteq \mathcal{O}_{F^h}$ is the map of (H) for $S$, by the uniqueness in fact (d).

Coordinates. For a family $y = (y_1, \dots, y_n)$ of elements of $\mathfrak{m}_F$ we put
$$S_y = k[y]_{(y)},$$
the localization of the ring $k[y] \subseteq F$ at the ideal generated by $y$.

Setting G. From Part B on we use Setting G of Section 9.60. So $(F, \nu)$ is a valued function field over $k$ of rank one with residue field $k$, $\operatorname{trdeg}_kF = m + 2$ with $m \ge 1$, and $x = (x_1, \dots, x_m) \in F^m$ has values that form a basis of $\Gamma_F \cong \mathbb{Z}^m$. We call such an $x$ a value basis, and we put $K_0 = k(x)$. A big field $\mathbb{M}$, the closures $\operatorname{cl}(S)$, the fields $L_V$ and the invariant $\tau_x(F)$ are as in Section 9.60. The field $F$ is immediate over $K_0$. The class $\mathcal{P}_m$ and the statements T5-M($m$), IGU($m$) and GR($m$) are those of Definition 11.31.9. Each pair of $\mathcal{P}_m$ with a value basis is in Setting G.

The kinds. We use the class $(\mathrm O)_G$, condition (C), henselian presentations, presentations with M, and bi-closed presentations as in the Setting of Section 9.66 and of Section 9.74. The four kinds of a pair $(F, x) \in (\mathrm O)_G$ are these.

- (K1) There are $a, b \in F$ with $F \subseteq h(K_0(a, b))$.
- (K2) The pair is not of kind (K1), and $F^h$ has a henselian presentation with M that is not bi-closed.
- (K3) The pair is not of kind (K1) or (K2), and $F^h$ has a bi-closed henselian presentation with M.
- (K4) The pair is not of kind (K1), and $F^h$ has no henselian presentation with M.

A pair of kind (K2) has a normal form $(s, \eta)$ (Proposition 9.74.5). M-gap fields are as in Definition 9.77.1, part 2. Question 9.77.12 asks whether there is a pair of kind (K2). We say that it has the answer no if kind (K2) is empty, that is, if (K2-EMPTY) holds.

Descent. We put
$$\operatorname{Ext}(F) = \{G : F \subseteq G \subseteq F^h,\ G/F \text{ finite}\},$$
as in Section 9.86. A problem of $F$ is a triple $(A_0, D_0, \Sigma)$ with $(A_0, D_0)$ a state of $F$ and $\Sigma \subseteq F^\times$ finite. A state $(R, D)$ of a field $G \in \operatorname{Ext}(F)$ solves it if $A_0 \subseteq R$, each element of $D_0$ and of $\Sigma$ is a monomial of $(R, D)$, and $\Sigma$ is totally ordered by divisibility in $R$. M$^h$($F$) is Definition 9.85.13. A counterexample to Question 9.85.25, of Type I or of Type II, is as in Definition 9.86.17.

The sets of this section. We write H3-K2 for the set of the pairs of kind (K2) whose field has a state, H3-K3 for the set of the pairs of kind (K3) whose field has a state, and H3 for their union. A member of H3 is a pair in H3. The question of this section is whether H3 is empty.

Scope. Part A holds for each valued function field over $k$ with residue field $k$, of any rank. Parts B to F use Setting G.

### Part A. States as étale coordinates

A state is defined through a regular local ring, and it is not clear from the definition which fields have one. Part A answers this. A regular system of parameters $y$ of a state ring is a transcendence basis, the state ring is essentially étale over $k[y]_{(y)}$, and the two rings have the same henselization. So a state is a choice of coordinates $y$ such that $F$ lies in the field of algebraic power series in $y$, in a precise sense.

**Lemma 9.88.1 (the shape of a state ring).** Let $(F, \nu)$ be a valued function field over $k$ with residue field $k$, and let $\operatorname{trdeg}_kF = n$. Let $(A, D)$ be a state of $F$. Then the residue field of $A$ is $k$, and $\dim A = n$. A regular system of parameters of $A$ has $n$ elements, and they lie in $\mathfrak{m}_F$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* The ring $A$ is dominated by $\nu$, so $A/\mathfrak{m}_A$ embeds into the residue field $k$ of $\nu$. It contains the image of $k$, so it is $k$. By Lemma 3.43.2 (D1), as quoted after Definition 11.31.1, a local domain essentially of finite type over $k$ with fraction field $F$ and residue field $k$ has dimension $n$. So a regular system of parameters has $n$ elements. It generates $\mathfrak{m}_A = \mathfrak{m}_F \cap A$, so its elements lie in $\mathfrak{m}_F$. $\square$

So the set $D$ plays no role in the existence of a state. If $(A, D)$ is a state, then so are $(A, \emptyset)$ and $(A, y)$ for each regular system of parameters $y$ of $A$, because Definition 3.45.2 asks only that $D$ be a part of a regular system of parameters. "$F$ has a state" says that $\nu$ has a regular center on some affine model of $F$. This is local uniformization for the empty set of elements.

**Theorem 9.88.2 (states are étale coordinate systems).** Let $(F, \nu)$ be a valued function field over $k$ with residue field $k$, and let $\operatorname{trdeg}_kF = n$.

1. Let $(A, D)$ be a state of $F$, and let $y = (y_1, \dots, y_n)$ be a regular system of parameters of $A$. Put $E = k(y)$. Then $y$ is a transcendence basis of $F$ over $k$, contained in $\mathfrak{m}_F$, and $F/E$ is finite. The ring $S_y$ is dominated by $\nu$, $S_y \subseteq A$, and $A^h = S_y^h$ inside $\mathcal{O}_{F^h}$. So
$$F \subseteq \operatorname{Frac}(S_y^h) \subseteq h(E) = F^h.$$
Also $A = S_y^h \cap F$, and this is the localization of the integral closure of $S_y$ in $F$ at the prime $\mathfrak{m}_F \cap S'$, where $S'$ is that integral closure.
2. Conversely, let $y = (y_1, \dots, y_n)$ be a transcendence basis of $F$ over $k$ with $\nu(y_j) > 0$ for each $j$, and assume $F \subseteq \operatorname{Frac}(S_y^h)$, with $S_y^h \subseteq \mathcal{O}_{F^h}$ as in (H). Then $R = S_y^h \cap F$ is a regular local ring with the regular system of parameters $y$, and $(R, D)$ is a state of $F$ for each $D \subseteq \{y_1, \dots, y_n\}$.
3. So $F$ has a state if and only if there is a transcendence basis $y \subset \mathfrak{m}_F$ of $F$ over $k$ with $F \subseteq \operatorname{Frac}(S_y^h)$. The state rings of $F$ are exactly the rings $S_y^h \cap F$ for such $y$. A state ring is determined by any one of its regular systems of parameters.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Lemma 3.45.7, and it has the cited input [Mat, Section 29 and Theorem 23.1], [EGA4, Sections 17.6, 18.5 and 18.6] and [Stacks]. Steps 1 to 3 of the proof follow Steps 1 to 4 of the proof of Proposition 3.50.5, in the form used in the proof of Proposition 11.31.5. We give them in full.

This statement is not in Lean.

*Proof.* (1) Step 1 (the field $E$). By Lemma 9.88.1, $y$ has $n$ elements, all in $\mathfrak{m}_F$, and the residue field of $A$ is $k$. The completion $\hat A$ is a complete regular local ring of dimension $n$. The field $k \subseteq A$ maps isomorphically onto the residue field, so it is a coefficient field of $\hat A$. By the Cohen structure theorem [Mat, Section 29], the map $k[[Y_1, \dots, Y_n]] \to \hat A$ with $Y_j \mapsto y_j$ is an isomorphism. The composite $k[Y] \to k[y] \subseteq A \subseteq \hat A$ is the inclusion of the polynomials into the power series, so it is injective. So $y$ is algebraically independent over $k$. The field $F$ is finitely generated over $k$ of transcendence degree $n$, so $F$ is finite over $E$.

Step 2 ($S_y$ is dominated by $\nu$). Let $f \in k[y]$. If its constant term $c$ is not $0$, then $\nu(f) = 0$, because $\nu(c) = 0$ and each other term has a positive value. If $c = 0$, then $f \in (y)$ and $\nu(f) > 0$. So $\mathfrak{m}_F \cap k[y] = (y)$. Each $f \in k[y] \setminus (y)$ lies in $A$ and has the value $0$, so it is a unit of $A$ by rule (U), and a unit of $\mathcal{O}_F$. So $S_y \subseteq A \subseteq \mathcal{O}_F$, and $\mathfrak{m}_F \cap S_y = (y)S_y$. The inclusion $S_y \subseteq A$ is a local homomorphism of local rings, and both rings are dominated by $\nu$.

Step 3 ($A$ is essentially étale over $S_y$). Both rings are regular of dimension $n$, and $\mathfrak{m}_{S_y}A = (y)A = \mathfrak{m}_A$. So the closed fiber $A/\mathfrak{m}_{S_y}A = k$ has dimension $0$, and $\dim A = \dim S_y + \dim A/\mathfrak{m}_{S_y}A$. The ring $S_y$ is regular and $A$ is Cohen-Macaulay, so the map $S_y \to A$ is flat [Mat, Theorem 23.1]. It is unramified, because $\mathfrak{m}_{S_y}A = \mathfrak{m}_A$ and the residue fields are both $k$. The ring $A$ is essentially of finite type over $k$, so it is essentially of finite type over $S_y$. So $A = C_{\mathfrak{q}}$ for an étale $S_y$-algebra $C$ and a prime $\mathfrak{q}$ of $C$ over $\mathfrak{m}_{S_y}$ with residue field $k$ [EGA4, Section 17.6].

Step 4 ($A^h = S_y^h$). We use this fact on étale algebras over a henselian local ring [EGA4, Section 18.5], [Stacks, the section on henselization]: let $B$ be a henselian local ring with residue field $k$, let $S_y \to B$ be local, and let $C$, $\mathfrak{q}$ be as in Step 3. Then there is exactly one local homomorphism $C_{\mathfrak{q}} \to B$ of $S_y$-algebras. The ring $A^h$ is henselian, and $S_y \to A \to A^h$ is local, so fact (d) for $S_y$ gives a local map $\alpha \colon S_y^h \to A^h$ over $S_y$. The ring $S_y^h$ is henselian with residue field $k$, so the fact gives a local map $A = C_{\mathfrak{q}} \to S_y^h$ of $S_y$-algebras, and fact (d) for $A$ extends it to a local map $\beta \colon A^h \to S_y^h$. The composite $\beta \circ \alpha$ is a local map $S_y^h \to S_y^h$ over $S_y$, so it is the identity by the uniqueness in fact (d). The composite $\alpha \circ \beta$ restricted to $A$ and the map $A \to A^h$ are two local maps $C_{\mathfrak{q}} \to A^h$ of $S_y$-algebras, so they are equal by the uniqueness in the fact. So $\alpha \circ \beta$ is a local map $A^h \to A^h$ over $A$, and it is the identity by the uniqueness in fact (d). So $\alpha$ is an isomorphism over $S_y$ [EGA4, Section 18.6].

Step 5 (inside $F^h$). By (H) for $K = F$ and the normal ring $A$, the map $A^h \to \mathcal{O}_{F^h}$ is injective. The composite $S_y^h \to A^h \to \mathcal{O}_{F^h}$ is local and over $S_y$, so it is the map of (H) for $S_y$ and $K = E$, by the uniqueness in fact (d). So $A^h = S_y^h$ as subrings of $\mathcal{O}_{F^h}$, and $F = \operatorname{Frac}(A) \subseteq \operatorname{Frac}(S_y^h)$. By (H), $\operatorname{Frac}(S_y^h) \subseteq h(E)$. So $h(E)$ is a henselian subfield of $F^h$ that contains $F$. It contains $h(F) = F^h$ by (R6). So $h(E) = F^h$.

Step 6 ($A = S_y^h \cap F$). The field $F$ is a finite extension of $E$ inside $\operatorname{Frac}(S_y^h)$, and $S_y$ is regular, hence normal. Lemma 3.45.7, part 4, for $S = S_y$ and $K = E$, says that $S_y^h \cap F$ is the ring $R'$ of that lemma, the localization of the integral closure of $S_y$ in $F$ at the prime under $\mathfrak{m}_F$. Lemma 3.45.7, part 4, for $S = A$ and the trivial extension $F$ of $F$ gives $A = A^h \cap F$. With Step 5, $A = S_y^h \cap F$.

(2) The ring $S_y$ is regular, hence normal. It is essentially of finite type over $k$, with fraction field $E = k(y)$, and it is dominated by $\nu$ by Step 2 of part 1, which uses only $\nu(y_j) > 0$. The field $F$ is a finite extension of $E$ inside $\operatorname{Frac}(S_y^h)$. Lemma 3.45.7, parts 2, 4 and 5, says that $R = S_y^h \cap F$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$, dominated by $\nu$, and with the regular system of parameters $y$. So $(R, D)$ is a state for each $D \subseteq \{y_1, \dots, y_n\}$.

(3) Part 1 gives the transcendence basis from a state, and part 2 gives the state from the transcendence basis. By part 1, a state ring with a regular system of parameters $y$ is $S_y^h \cap F$. The right side depends only on $y$. $\square$

The field $k(y)$ depends on the choice of the regular system of parameters, and $F$ need not be equal to it. Here is a small example. Let $p \ne 2$, let $E = k(y_1, y_2)$ with a valuation $\nu$ of residue field $k$ with $\nu(y_1) > 0$ and $\nu(y_2) > 0$, and let $u \in S_y^h$ be the element with $u^2 = 1 + y_1$ and residue $1$. It exists by Hensel's lemma, because $X^2 - 1 - y_1$ has the simple root $1$ modulo $\mathfrak{m}$. Put $F = E(u)$. Then $[F : E] = 2$, because $1 + y_1$ is not a square in $k(y_1)(y_2)$. The ring $A = S_y[u]_{(y_1, y_2, u - 1)}$ is a localization of the étale $S_y$-algebra $S_y[U]/(U^2 - 1 - y_1)$, because $2u$ is a unit. So $A$ is a state ring of $F$ with the parameters $(y_1, y_2)$, and $F \subseteq \operatorname{Frac}(S_y^h)$ with $[F : k(y_1, y_2)] = 2$. Also $y_1 = (u - 1)(u + 1)$ with $u + 1$ a unit of $A$, so $(u - 1, y_2)$ is another regular system of parameters of $A$. For it, $k(u - 1, y_2) = k(u, y_2) = F$. In fact $A = k[u, y_2]_{(u - 1, y_2)}$.

**Corollary 9.88.3 (states of $k(y)$ lift).** Let $(F, \nu)$ be as in Theorem 9.88.2, let $(A, D)$ be a state of $F$ with a regular system of parameters $y$, and put $E = k(y)$.

1. $E \subseteq F \subseteq h(E)$, $F/E$ is finite and immediate, and $h(E) = F^h$.
2. Let $B$ be a regular local ring with fraction field $E$, essentially of finite type over $k$, dominated by $\nu$, with $S_y \subseteq B$, and let $z$ be a regular system of parameters of $B$. Then $B' = B^h \cap F$ is a state ring of $F$ with the regular system of parameters $z$, $B \subseteq B'$, and $B^\times \subseteq B'^\times$. So each monomial of $(B, z)$ is a monomial of $(B', z)$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. We use its repair R1: the units of $B$ are units of $B'$ because $B \subseteq B'$, with no rule needed. It is relative to Lemma 3.45.7.

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.88.2, part 1. The extension $h(E)/E$ is immediate, and $E \subseteq F \subseteq h(E)$, so $F/E$ is immediate.

(2) The inclusion $S_y \subseteq B$ is local, because both rings are dominated by $\nu$. By (H'), $S_y^h \subseteq B^h$ inside $\mathcal{O}_{F^h}$. So $F \subseteq \operatorname{Frac}(S_y^h) \subseteq \operatorname{Frac}(B^h)$. The ring $B$ is regular, hence normal, and $F$ is a finite extension of $E$. Lemma 3.45.7, parts 2, 4 and 5, for $S = B$ and $K = E$, gives the regular local ring $B' = B^h \cap F$ with the regular system of parameters $z$, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$. Also $B \subseteq E \subseteq F$ and $B \subseteq B^h$, so $B \subseteq B'$. If $v \in B^\times$, then $v$ and $v^{-1}$ lie in $B \subseteq B'$, so $v \in B'^\times$. $\square$

**Remark 9.88.4 (what a state is, and what it is not).**

1. The henselization of $k[y]_{(y)}$ is the ring of the algebraic power series in $y$, that is, of the power series in $k[[y]]$ that are algebraic over $k(y)$ [Nag62]. So Theorem 9.88.2 says that $F$ has a state if and only if, for some transcendence basis $y \subset \mathfrak{m}_F$, each element of $F$ is a quotient of two algebraic power series in $y$. We use this only as a guide. No proof below uses it.
2. A state gives the henselian rationality $F \subseteq h(k(y))$ with $y \subset F$. The converse is not known. The field $h(k(y))$ is the union of the fields $\operatorname{Frac}(S^h)$ over the local rings $S$ of $k(y)$ that are essentially of finite type and dominated by $\nu$ (facts (e) and (f) of Section 3.45, as in Steps 1 to 3 of the proof of Lemma 3.45.8). An inclusion $F \subseteq \operatorname{Frac}(S^h)$ gives a state of $F$ when $S$ can be taken regular (Lemma 3.45.7, part 5). Under M($k(y)$) it can, by Steps 1 to 4 of the proof of Lemma 3.45.8. Step 4 is the use of M($k(y)$) that makes $S$ regular. So "$F$ has a state" is an étale form of henselian rationality inside $F$. Kind (K1) is a henselian form of it, with the extra condition that the basis contain $x$. Theorem 9.88.6 makes the link precise.
3. Kind (K1) is not known to give a state of $F$. It gives $F \subseteq h(K)$ with $K = K_0(a, b) \subseteq F$ and $F/K$ finite. Steps 1 to 3 of the proof of Lemma 3.45.8 give a local ring $S_1$ of $K$ with $F \subseteq \operatorname{Frac}(S_1^h)$, and a regular ring $S \supseteq S_1$ of $K$, essentially of finite type and dominated by $\nu$, gives a state of $F$ (Lemma 3.45.7, part 5). Such a ring $S$ exists under M($K$) (Lemma 3.45.6), that is, under T5-M($m$) at $K$, since $(x, a, b)$ are data of Target T5 for $K$ in Setting G. Without M($K$) it is local uniformization on $K$, which is open for $m \ge 2$.

Status: a remark of this project from the h3 research notes, checked by the referee report on them. We use its repairs R2 (Steps 1 to 4, not 1 to 3, in item 2) and R3 (item 3: kind (K1) is not known to give a state, and the earlier claim that it gives none is not used). Item 1 is a known fact, used as a guide only.

This statement is not in Lean.

In item 3, $(x, a, b)$ are data of Target T5 for $K = K_0(a, b)$ because $F$ is immediate over $K_0$ in Setting G. So $K$ is immediate over $K_0$, and $K_0(a)$ is too. The fields $K_0(a, b)$ have transcendence degree $m + 2$, because $F/K$ is algebraic.

Some fields always have a state. We collect the sufficient conditions that we use.

- (S1) M($F$). Definition 3.45.3 contains the clause "$F$ has a state".
- (S2) A good ring of any corank is a state ring (the remark after Definition 11.31.1).
- (S3) Let $F = k(z_1, \dots, z_n)$ be purely transcendental of transcendence degree $n$, with residue field $k$. Put $y_j = z_j$ if $\nu(z_j) > 0$, $y_j = z_j^{-1}$ if $\nu(z_j) < 0$, and $y_j = z_j - c_j$ if $\nu(z_j) = 0$, where $c_j \in k$ is the residue of $z_j$. Then $k(y) = F$ and $\nu(y_j) > 0$, and $S_y$ is a state ring of $F$ with the regular system of parameters $y$. Indeed, $S_y$ is a regular local ring of dimension $n$, essentially of finite type over $k$, with fraction field $F$, and it is dominated by $\nu$ by Step 2 of the proof of Theorem 9.88.2. More generally, a field purely transcendental over a subfield with a state has a state (Lemma 3.45.17).
- (S4) $F$ is a finite extension of the fraction field $K$ of a regular local ring $S$, essentially of finite type over $k$ and dominated by $\nu$, with $F \subseteq \operatorname{Frac}(S^h)$ (Lemma 3.45.7, part 5). For example, $F \subseteq h(K)$ is finite over a subfield $K$ with M($K$) (Steps 1 to 4 of the proof of Lemma 3.45.8).
- (S5) $\operatorname{trdeg}_kF \le 3$. Theorem 3.48.7 gives M($F$).

A henselian presentation $t'$ of $F^h$ with M, as in the kinds (K2) and (K3), gives a state of the field $F(t'_1, t'_2)$ by (S4), not of $F$. The regular ring of (S4) lies in $K_0(t'_1, t'_2)$, and $F$ does not contain this field. Kind (K1) alone is not known to give a state (Remark 9.88.4, item 3). For a pair of kind (K2) or (K3), (S1) fails by Corollary 9.77.3. (S5) fails, because these kinds need $m \ge 2$ (Remark 9.88.14). (S4) with M($K$) for a subfield $K \subseteq F$ with $F \subseteq h(K)$ would give M($F$) by Lemma 3.45.8, so it fails as well. A full good ring in which $x$ is monomial would give kind (K1) (Theorem 9.88.6). What remains is (S3), in the form of Corollary 9.88.11 and Proposition 9.88.12, and (S4) over a subfield without M.

**Proposition 9.88.5 (at the kinds (K2) and (K3), SD holds only for want of a state).** Let $(F, x)$ be a pair of kind (K2) with a normal form $(s, \eta)$, and put $G = F(\eta)$. Then SD($G/F$) of Definition 14.17.13 holds if and only if $F$ has no state. The same holds for a pair of kind (K3), with a henselian presentation $t'$ of $F^h$ with M and $G = F(t'_1, t'_2)$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Corollary 9.77.3, parts 1 and 2.

This statement is not in Lean.

*Proof.* The field $G$ lies in $F^h = h(F)$, and $G/F$ is finite (Corollary 9.77.3, parts 1 and 2). So SD($G/F$) is defined. Definition 14.17.13 quantifies over the states of $F$. If $F$ has no state, SD($G/F$) holds trivially.

Let $F$ have a state. M($G$) holds by Corollary 9.77.3, part 1 for kind (K2), and part 2 for kind (K3). Let $(A_0, D_0)$ be a state of $F$, and let $\Sigma \subseteq F^\times$ be finite. As in Remark 9.85.26, item 1, write $A_0 = C_{\mathfrak{q}}$ with $C = k[g_1, \dots, g_l]$ and $\mathfrak{q} = \mathfrak{m}_F \cap C$. Take a state of $G$, and apply M($G$) to it and to the finite set $\Sigma'$ made of $\Sigma$, $D_0$, the nonzero $g_i$ and $1$. This gives a state $(R, D_R)$ of $G$ in which the elements of $\Sigma'$ are monomials and $\Sigma'$ is totally ordered by divisibility. Each nonzero $g_i$ has $\nu(g_i) \ge 0$ and is comparable with $1$, so $g_i \in R$ by rule (C). The elements of $C \setminus \mathfrak{q}$ have the value $0$, so they are units of $R$ by rule (U). So $A_0 \subseteq R$. So the hypothesis of SD($G/F$) holds for $(A_0, D_0)$ and $\Sigma$. If SD($G/F$) held, it would give a state of $F$ later than $(A_0, D_0)$ in which $\Sigma$ consists of monomials and is totally ordered by divisibility. This for each $(A_0, D_0)$ and $\Sigma$ is M($F$). But M($F$) fails by Corollary 9.77.3. So SD($G/F$) fails. $\square$

So, at a pair of kind (K2) or (K3), the question of this section asks why the descent SD fails along the extension $G/F$ that has M. It fails either for the trivial reason, that $F$ has no state, or for a real reason.

### Part B. The value basis

Theorem 9.77.2 shows that M($F$) gives kind (K1). Its proof takes from M only one thing: a state in which the elements of the value basis $x$ are monomials. Part B shows this. Such a state gives kind (K1) without M. So a state of a field of kind (K2), (K3) or (K4) never makes $x$ monomial. This is the main obstruction to a state at these kinds.

**Theorem 9.88.6 (a state with monomial value basis gives kind (K1)).** Let $(F, x)$ be in Setting G. The following are equivalent.

1. $F$ has a state $(A, D)$ in which $x_1, \dots, x_m$ are monomials.
2. $F$ has a full good ring $R$ of corank 2 (Definition 11.31.1) with parameters $(x'', t_1, t_2)$, where $x''_j = x^{\beta_j}$ for a basis $\beta_1, \dots, \beta_m$ of $\mathbb{Z}^m$.
3. There are a basis $\beta_1, \dots, \beta_m$ of $\mathbb{Z}^m$ with $\nu(x^{\beta_j}) > 0$ for each $j$, and elements $t_1, t_2 \in \mathfrak{m}_F$, such that the family $y = (x^{\beta_1}, \dots, x^{\beta_m}, t_1, t_2)$ is algebraically independent over $k$ and $F \subseteq \operatorname{Frac}(S_y^h)$.

If they hold, then $(x, t_1, t_2)$ are data of Target T5 for $E' = K_0(t_1, t_2)$, $E'$ is a T5 field of $F$ (Definition 11.31.9, part 2), $h(E') = F^h$, and $(F, x)$ has kind (K1) with $a = t_1$ and $b = t_2$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Lemma 3.50.2, Lemma 3.50.3 and Theorem 9.88.2, and it has the cited input [Ful93, Section 2.6] through Lemma 3.50.2. In words: Theorem 9.77.2, part 1, holds with the hypothesis M($F$) replaced by statement 1, and statement 1 is what its proof takes from M.

This statement is not in Lean.

*Proof.* (1) gives (2). We follow the proof of Lemma 11.31.3 from its second sentence on. That proof uses M($F$) only in its first sentence, through Steps 1 and 2 of the proof of Lemma 3.50.6. They give a state $(A_1, D_1)$ in which the elements of $Z$, and $m$ elements with linearly independent values, are monomials. We take $(A_1, D_1) = (A, D)$ and $Z = \{x_1, \dots, x_m\}$. The $x_i$ themselves have linearly independent values. Write $D = \{y_1, \dots, y_r\}$ and $x_i = v_iy^{c_i}$ with $v_i \in A^\times$ and $c_i \in \mathbb{Z}^r$. The values $\nu(y_j)$ lie in $\Gamma_F \cong \mathbb{Z}^m$, and they span a group that contains the independent values $\nu(x_i)$. So this group has rational rank $m$, and $r \ge m$. The rest of the proof of Lemma 11.31.3 applies word for word. Lemma 3.50.2 and Lemma 3.50.3 give a good ring $R'$ with $A \subseteq R'$ and the parameters $(x', \zeta - c, u)$. Its corank is $(r - m) + (n - r) = n - m = 2$, with $n = m + 2$. Each $y_j$ is a monomial in $x'$ times a unit of $R'$, and the units of $A$ are units of $R'$ because $A \subseteq R'$. So $x_i = x'^{a_i}u_i$ with $a_i \in \mathbb{Z}^m$ and $u_i \in R'^\times$. A unit of $R'$ has the value $0$, so $\nu(x_i) = w(a_i) \in \Lambda_{R'} \subseteq \Gamma_F$. The values $\nu(x_i)$ form a basis of $\Gamma_F$, so $\Lambda_{R'} = \Gamma_F$, and $R'$ is full. We are now at the end of Step 1 of the proof of Theorem 9.77.2, with $R = R'$. Steps 2 to 4 of that proof use only this situation. The exponent matrix $(a_{ij})$ is unimodular, with inverse $(b_{ji})$. The elements $x''_j = x'_jw_j$, with the units $w_j = \prod_iu_i^{b_{ji}}$, satisfy $x''_j = \prod_ix_i^{b_{ji}}$, and $(x'', t_1, t_2)$, where $t_1, t_2$ are the two elements of the family $(\zeta - c, u)$, is a regular system of parameters of $R'$ whose first $m$ values form a basis of $\Gamma_F$. The rows $\beta_j = (b_{j1}, \dots, b_{jm})$ form a basis of $\mathbb{Z}^m$. This is (2).

(2) gives (1). Let $(a_{ij})$ be the inverse of the matrix with the rows $\beta_j$. Then $x_i = \prod_jx''^{\,a_{ij}}_j$, with integers $a_{ij}$ that can be negative. So each $x_i$ is a monomial of $(R, \{x''_1, \dots, x''_m\})$, which is a state by (S2). Definition 3.45.2 allows Laurent monomials, so the negative exponents are allowed.

(2) gives (3). The parameters of $R$ lie in $\mathfrak{m}_F$, so $\nu(x^{\beta_j}) > 0$ and $t_1, t_2 \in \mathfrak{m}_F$. Theorem 9.88.2, part 1, for the state $(R, \emptyset)$ and its regular system of parameters $y = (x'', t_1, t_2)$ shows that $y$ is algebraically independent and that $F \subseteq \operatorname{Frac}(S_y^h)$.

(3) gives (2). By Theorem 9.88.2, part 2, $R = S_y^h \cap F$ is a state ring with the regular system of parameters $y$. The values $\nu(x^{\beta_j})$ form a basis of $\Gamma_F$, because $\beta$ is a basis of $\mathbb{Z}^m$ and the $\nu(x_i)$ form a basis of $\Gamma_F$. In particular they are linearly independent. So $R$ is a full good ring of corank 2 with the parameters $(x^\beta, t_1, t_2)$.

The last claims. Assume (3). The matrix with the rows $\beta_j$ is unimodular, so $x$ and $x^\beta$ are Laurent monomials in each other, and $k(x^\beta) = k(x) = K_0$. So $k(y) = K_0(t_1, t_2) = E'$. By Theorem 9.88.2, part 1, $F/E'$ is finite and $F \subseteq h(E') = F^h$. The field $E'$ lies in $F$, and $F$ is immediate over $K_0$, so $K_0 \subseteq K_0(t_1) \subseteq E'$ are immediate extensions with value group $\Gamma_F$. The family $y$ is algebraically independent, so $t_1$ is transcendental over $K_0$ and $t_2$ is transcendental over $K_0(t_1)$. The valuation has rank one, and the values $\nu(x_i)$ are linearly independent. So $(x, t_1, t_2)$ are data of Target T5 for $E'$ (Definition 9.1.1), $\Gamma_{E'} = \Gamma_F$, and $E'$ is a T5 field of $F$. With $a = t_1$ and $b = t_2$ we get $F \subseteq h(K_0(a, b))$, which is kind (K1). $\square$

The proof of the last claims uses Theorem 9.88.2 in the place of Proposition 11.31.5 and of the embedding in Step 5 of the proof of Theorem 9.77.2. Both routes give the same result.

**Remark 9.88.7 (a second route to Theorem 9.77.2).** Theorem 9.88.6 gives a second proof of Theorem 9.77.2, part 1. Let $(F, \nu) \in \mathcal{P}_m$ with M($F$), and let $x$ be a value basis. Then $(F, x)$ is in Setting G. M($F$) contains the clause that $F$ has a state. We apply M($F$) to a state and to $\Sigma = \{x_1, \dots, x_m\}$. This gives a state in which the $x_i$ are monomials, directly by Definition 3.45.3, with no lemma. Statement 1 of Theorem 9.88.6 holds, and the last claims of that theorem give kind (K1). This route does not use Steps 1 and 2 of the proof of Lemma 3.50.6, and it does not use Proposition 11.31.5. Its inputs are Lemma 3.50.2, Lemma 3.50.3 and Theorem 9.88.2, so the cited input is [Ful93, Section 2.6], [Mat], [EGA4] and [Stacks]. So the claim that M fails at the kinds (K2) to (K4) (Corollary 9.77.3) rests on these lemmas and on the facts on henselizations.

Status: a remark of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Theorem 9.88.6.

This statement is not in Lean.

**Corollary 9.88.8 (states of the kinds (K2) to (K4) never see $x$).** Let $(F, x)$ be in Setting G and not of kind (K1). For example, let it be of kind (K2), (K3) or (K4). Let $(A, D)$ be a state of $F$, let $y = (y_1, \dots, y_n)$ be a regular system of parameters of $A$, with $n = m + 2$, and let $\Lambda \subseteq \Gamma_F$ be the group generated by $\nu(y_1), \dots, \nu(y_n)$.

1. The elements $x_1, \dots, x_m$ are not all monomials of $(A, y)$. More generally, they are not all monomials of any state of $F$.
2. If $\Lambda = \Gamma_F$, then there is a value basis $z$ of $F$, made of Laurent monomials in $y$, such that $(F, z)$ has kind (K1), and $F$ has a full good ring of corank 2. So then the kind of the pair depends on the value basis.
3. Assume T5-M($m$) (Definition 11.31.9, part 3). Then $\Lambda \ne \Gamma_F$ for each state of $F$ and each regular system of parameters of it.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. Parts 1 and 2 are relative to Theorem 9.88.6. Part 3 is also relative to Theorem 9.77.2 and Theorem 11.31.12, part 2.

This statement is not in Lean.

*Proof.* (1) Otherwise Theorem 9.88.6, statement 1, holds, and the theorem gives kind (K1).

(2) Put $w(c) = \sum_jc_j\nu(y_j)$ for $c \in \mathbb{Z}^n$. The group $\Gamma_F = \Lambda = w(\mathbb{Z}^n)$ is free of rank $m$, so it has a basis $w(c_1), \dots, w(c_m)$ with $c_i \in \mathbb{Z}^n$. Put $z_i = y^{c_i}$. The values of $z$ form a basis of $\Gamma_F$, so $(F, z)$ is in Setting G, because Setting G asks only this of the value basis. The $z_i$ are monomials of the state $(A, y)$. Theorem 9.88.6 for $(F, z)$ gives kind (K1) for $(F, z)$ and a full good ring of corank 2.

(3) If $\Lambda = \Gamma_F$, then part 2 gives a full good ring of corank 2. The pair is in $\mathcal{P}_m$, so Theorem 11.31.12, part 2, from (b) to (a), gives M($F$). Then Theorem 9.77.2 gives kind (K1) for each value basis, in particular for $x$. This is against the hypothesis. $\square$

Part 2 asks whether the kind depends on the value basis. Theorem 9.77.2 is stated for each value basis, but only under M($F$). We know no statement that kind (K1) does not depend on the value basis without M. The status of Theorem 11.31.12 says that the T5 field can be taken to contain any given value basis, but this also uses M.

**Question 9.88.9 (IND: the kind (K1) and the value basis).** Let $(F, \nu) \in \mathcal{P}_m$, and let $x$ and $z$ be two value bases of $F$. If $(F, z)$ has kind (K1), does $(F, x)$ have kind (K1)?

Status: open. A question of this project from the h3 research notes, checked by the referee report on them.

This statement is not in Lean.

The answer is yes when M($F$) holds, by Theorem 9.77.2. So the question has content only on the fields without M. A positive answer would give Corollary 9.88.8, part 3, without T5-M($m$): if $\Lambda = \Gamma_F$, part 2 gives kind (K1) for $(F, z)$, and a positive answer gives kind (K1) for $(F, x)$. The obstacle is this. The two bases differ by units, $x_i = z^{a_i}e_i$ with $\nu(e_i) = 0$. In general $k(x) \ne k(z)$, and kind (K1) asks for the field $K_0 = k(x)$ itself inside $h(K_0(a, b))$.

### Part C. Rational descent

A state with the parameters $y$ puts $F$ between $k(y)$ and its henselization. Part C uses this to move the question from $F$ to the purely transcendental field $k(y)$. A counterexample to Question 9.85.25 with a state gives a counterexample on $k(y)$. So the fields of kind (K2) or (K3) with a state exist only if M fails on some purely transcendental field of $\mathcal{P}_m$.

**Theorem 9.88.10 (rational descent of counterexamples).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with residue field $k$. Let $(A, D)$ be a state of $F$ with a regular system of parameters $y$, and put $E = k(y)$. So $E$ is purely transcendental with the state $(S_y, \emptyset)$, and $E \subseteq F \subseteq h(E) = F^h$ (Corollary 9.88.3, part 1).

1. M($E$) implies M($F$).
2. Let $F \subseteq F' \subseteq F^h$ with $F'/F$ finite, and assume that M($F'$) holds and M($F$) fails. Then Question 3.59.15 has the answer no for $E \subseteq F'$, with a purely transcendental base field $E$.
3. If $F$ is a counterexample of Type I to Question 9.85.25, then so is $E$. If $F$ is a counterexample of Type II, then so is $E$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Lemma 3.45.8, Proposition 9.86.18 and Theorem 9.88.2.

This statement is not in Lean.

*Proof.* First, $\operatorname{Ext}(F) \subseteq \operatorname{Ext}(E)$. Indeed, let $G \in \operatorname{Ext}(F)$. Then $E \subseteq F \subseteq G \subseteq F^h = h(E)$, and $G$ is finite over $F$, which is finite over $E$. So $G \in \operatorname{Ext}(E)$.

(1) The field $F$ is a finite extension of $E$ inside $h(E)$. Lemma 3.45.8 gives M($F$) from M($E$).

(2) The field $F'$ lies in $\operatorname{Ext}(E)$, and M($F'$) holds. If M($E$) held, part 1 would give M($F$). So M($E$) fails.

(3) Let $F$ be a counterexample, of Type I or of Type II. Then M($F$) fails, so M($E$) fails by part 1. The field $E$ has the state $(S_y, \emptyset)$ by (S3). We show M$^h$($E$). Let $(A_0, D_0)$ be a state of $E$, and let $\Sigma \subseteq E^\times$ be finite. Write $A_0 = C_{\mathfrak{q}}$ with $C = k[g_1, \dots, g_l] \subseteq A_0$ and $\mathfrak{q} = \mathfrak{m}_E \cap C$. Put $\Sigma' = \Sigma \cup D_0 \cup \{g_i : g_i \ne 0\} \cup \{1\} \subseteq F^\times$. We apply M$^h$($F$) to the state $(A, D)$ of $F$ and to $\Sigma'$. It gives $G \in \operatorname{Ext}(F)$ and a state $(R, D_R)$ of $G$ in which the elements of $\Sigma'$ are monomials and $\Sigma'$ is totally ordered by divisibility. Each nonzero $g_i$ has $\nu(g_i) \ge 0$ and is comparable with $1$, so $g_i \in R$ by rule (C). The elements of $C \setminus \mathfrak{q}$ have the value $0$, so they are units of $R$ by rule (U). So $A_0 \subseteq R$. The elements of $D_0$ are monomials of $(R, D_R)$. So $(R, D_R)$ is later than $(A_0, D_0)$, and it solves the problem $(A_0, D_0, \Sigma)$. The field $G$ lies in $\operatorname{Ext}(E)$. This is M$^h$($E$) (Definition 9.85.13). So $E$ is a counterexample.

Type I. Some $G \in \operatorname{Ext}(F)$ has M($G$), and $G \in \operatorname{Ext}(E)$. So $E$ is of Type I.

Type II. Assume that some $G' \in \operatorname{Ext}(E)$ has M($G'$). The compositum $G'F$ is finite over $F$ and lies in $F^h$, so $G'F \in \operatorname{Ext}(F) \subseteq \operatorname{Ext}(E)$. Also $G' \subseteq G'F$. Proposition 9.86.18, part 2, for the field $E$ gives M($G'F$). So $F$ would be of Type I. So no $G' \in \operatorname{Ext}(E)$ has M, and $E$ is of Type II. $\square$

**Corollary 9.88.11 (a member gives a rational counterexample).** Let $(F, x)$ be a pair of kind (K2) or (K3). Let $F$ have a state with a regular system of parameters $y$, and put $E = k(y)$.

1. $E$ is a purely transcendental field in $\mathcal{P}_m$, with $\nu(y_j) > 0$ for each $j$ and with the state $(S_y, \emptyset)$, and M($E$) fails.
2. $E$ is a counterexample of Type I to Question 9.85.25. A field of $\operatorname{Ext}(E)$ with M is $G = F(\eta)$ for kind (K2), with a normal form $(s, \eta)$, and $G = F(t'_1, t'_2)$ for kind (K3), with a henselian presentation $t'$ of $F^h$ with M. Question 3.59.15 has the answer no for $E \subseteq G$.
3. Assume T5-M($m$). Then $E$ has no full good ring of corank 2.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Corollary 9.86.19, Theorem 9.88.10 and Theorem 11.31.12, part 2.

This statement is not in Lean.

*Proof.* (1) The extension $F/E$ is immediate (Corollary 9.88.3, part 1). So $E$ has rank one, residue field $k$ and $\Gamma_E = \Gamma_F \cong \mathbb{Z}^m$. Also $\operatorname{trdeg}_kE = m + 2$. So $E \in \mathcal{P}_m$ (Definition 11.31.9, part 1). The parameters lie in $\mathfrak{m}_F$ by Lemma 9.88.1.

(2) Corollary 9.86.19, parts 1 and 2, says that $F$ is a counterexample of Type I with the field $G$, and $G \in \operatorname{Ext}(F) \subseteq \operatorname{Ext}(E)$. Theorem 9.88.10, parts 2 and 3, moves this to $E$. In particular M($E$) fails, which completes part 1.

(3) If $E$ had a full good ring of corank 2, then Theorem 11.31.12, part 2, from (b) to (a), would give M($E$). $\square$

**Proposition 9.88.12 (a member shrinks to $k(y, x)$).** Let $(F, x) \in (\mathrm O)_G$ be of kind $\kappa$, one of (K2), (K3) and (K4), with the big field $\mathbb{M}$. Let $F_1$ be a subfield of $F$, finitely generated over $k$, with $K_0 \subseteq F_1 \subseteq F \subseteq h(F_1)$.

1. $(F_1, x) \in (\mathrm O)_G$ with the same big field $\mathbb{M}$, and it has the same kind $\kappa$. If $\kappa$ is (K4), then the pairs $(F, x)$ and $(F_1, x)$ are both of kind (K4a) or both of kind (K4b).
2. Let $F$ have a state with a regular system of parameters $y$. Then $F_1 = k(y, x)$ satisfies the hypotheses, and $F_1$ has a state with the same regular system of parameters $y$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Proposition 9.77.5, part 1, Lemma 9.60.1 and Theorem 9.88.2.

This statement is not in Lean.

*Proof.* (1) Setting G. The field $F$ is algebraic over $F_1$, so $\operatorname{trdeg}_kF_1 = m + 2$. Also $K_0 \subseteq F_1 \subseteq F$, and $F$ is immediate over $K_0$. So $F_1$ has rank one, residue field $k$ and $\Gamma_{F_1} = \Gamma_F$ with the basis $\nu(x)$. This is the argument of the proof of Corollary 9.77.6, part 2. By (R6), $h(F_1)$ is a henselian field that contains $F$, so it contains $h(F) = F^h$. So $h(F_1) = F^h$. By (R2), $F_1$ is dense in $h(F_1) = F^h$, and $F^h$ is dense in $\hat F$. So $\hat F_1 = \hat F$, and $\mathbb{M}$ is a big field for $F_1$. Lemma 9.60.1 gives $\tau_x(F_1) = \tau_x(F) = 1$.

Condition (C). Let $V \in \hat F$ with $F_1 \subseteq L_V$. The field $L_V$ is closed in $\hat F$, and $F_1$ is dense in $F^h$. So $F \subseteq F^h \subseteq L_V$, which is (C) for $F$ at $V$. This is false. So (C) fails for $F_1$ at each $V$.

Kind (K1). Let $a, b \in F_1$ with $F_1 \subseteq h(K_0(a, b))$. By (R6), the henselian field $h(K_0(a, b))$ contains $h(F_1) = F^h \supseteq F$, and $a, b \in F$. So $(F, x)$ would be of kind (K1). So $(F_1, x)$ is not of kind (K1).

Proposition 9.77.5, part 1, now gives $(F_1, x) \in (\mathrm O)_G$, and it gives that $(F_1, x)$ has kind (K2), (K3) or (K4). Beyond the condition "not (K1)", the kinds and the subkinds (K4a) and (K4b) (Definition 9.74.1, part 5) depend only on the henselian presentations of $F_1^h = F^h$, on whether they have M, and on the closures $\operatorname{cl}$, which are taken in $\hat F_1 = \hat F$ with the same $x$. These are the same for $F_1$ and for $F$. So the kind is $\kappa$, and the subkind is the same.

(2) By Theorem 9.88.2, part 1, $F_1 = k(y, x) \subseteq F \subseteq \operatorname{Frac}(S_y^h) \subseteq h(k(y)) \subseteq h(F_1)$. The field $F_1$ is finitely generated over $k$, and it contains $K_0$. The field $F_1$ is a finite extension of $k(y)$ inside $\operatorname{Frac}(S_y^h)$, and $y$ is a transcendence basis of $F_1$ in $\mathfrak{m}_{F_1}$. So Theorem 9.88.2, part 2, gives the state ring $S_y^h \cap F_1$ of $F_1$ with the regular system of parameters $y$. $\square$

So a member of H3, if there is one, can be taken of the form $k(y, x)$. This is a purely transcendental field $k(y)$ with its state $S_y$, together with $m$ elements $x_i \in \operatorname{Frac}(S_y^h)$ whose values form a basis of $\Gamma$. In the language of Remark 9.88.4, item 1, the $x_i$ are quotients of algebraic power series in $y$. By Corollary 9.88.8, the $x_i$ are then never all monomials of a state.

**Theorem 9.88.13 (M on the fields with a state is M on the rational fields).** Let $m \ge 1$. Consider these statements.

- (i) M($F$) holds for each $(F, \nu) \in \mathcal{P}_m$ that has a state.
- (ii) M($E$) holds for each purely transcendental $(E, \nu) \in \mathcal{P}_m$.
- (iii) Each purely transcendental $(E, \nu) \in \mathcal{P}_m$ has a full good ring of corank 2.

Then:

1. (i) and (ii) are equivalent.
2. Each field of data of Target T5 with this $m$ is a purely transcendental field of $\mathcal{P}_m$. So (ii) implies T5-M($m$), and (ii) is equivalent to T5-M($m$) together with (iii).
3. T5-M($m$) and IGU($m$) together imply (ii). We do not know whether (ii) is strictly weaker than them.
4. If (i) holds, then each pair of Setting G with this $m$ whose field has a state has kind (K1). In particular no pair of kind (K2), (K3) or (K4) with this $m$ has a state, H3 is empty for this $m$, and no field of $\mathcal{P}_m$ is a counterexample to Question 9.85.25.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. We use its repair R4 in parts 2 and 3. It is relative to Lemma 3.45.8, Theorem 9.77.2, Theorem 9.88.10 and Theorem 11.31.12, parts 2 and 3.

This statement is not in Lean.

*Proof.* (1) A purely transcendental field with residue field $k$ has a state by (S3). So (i) gives (ii). Conversely, let $F \in \mathcal{P}_m$ have a state with the parameters $y$. The field $E = k(y)$ is purely transcendental, and it lies in $\mathcal{P}_m$ by the proof of Corollary 9.88.11, part 1, which uses only that $F \in \mathcal{P}_m$ has a state. M($E$) holds by (ii), and Theorem 9.88.10, part 1, gives M($F$).

(2) Let $(x, t_1, t_2)$ be data of Target T5 for a field $K = k(x, t_1, t_2)$, with this $m$ (Definition 9.1.1). The values of $x$ are linearly independent, so $x$ is algebraically independent over $k$. The element $t_1$ is transcendental over $K_0$, and $t_2$ is transcendental over $K_0(t_1)$. So $K$ is purely transcendental of transcendence degree $m + 2$. It has rank one. It is immediate over $K_0$, so its residue field is that of $K_0$. This is $k$, because distinct monomials in $x$ have distinct values. Also $\Gamma_K = \Gamma_{K_0} = \bigoplus_i\mathbb{Z}\nu(x_i) \cong \mathbb{Z}^m$. So $K \in \mathcal{P}_m$, and (ii) gives M($K$). This is T5-M($m$). Under T5-M($m$), Theorem 11.31.12, part 2, for each purely transcendental $E \in \mathcal{P}_m$, says that M($E$) holds if and only if $E$ has a full good ring of corank 2. So under T5-M($m$), (ii) is equivalent to (iii).

(3) By Theorem 11.31.12, part 3, T5-M($m$) and IGU($m$) give M($F$) for each $F \in \mathcal{P}_m$, so in particular (ii).

(4) A pair of Setting G lies in $\mathcal{P}_m$. If its field has a state, then (i) gives M($F$), and Theorem 9.77.2 gives kind (K1) for each value basis. A counterexample to Question 9.85.25 has a state, because M$^h$ contains this (Definition 9.85.13), and M fails on it. So (i) excludes counterexamples in $\mathcal{P}_m$. $\square$

Statement (ii) is open for $m \ge 2$. It is not literally T5-M($m$). A purely transcendental field $E = k(y)$ of $\mathcal{P}_m$ is a field of data of Target T5 only if $E = k(x, t_1, t_2)$ for a value basis $x$, and the values of a transcendence basis need not generate $\Gamma_E$. For example, if $m = 2$ and $\nu(y_1) = \dots = \nu(y_4) = 1$, then the values of $y$ generate $\mathbb{Z} \ne \Gamma_E$. By Theorem 11.31.12, part 1, the field $E$ has a T5 field $K \subseteq E$ with $E/K$ finite and separable, but $K$ need not be equal to $E$. The example does not give a purely transcendental field that is not a field of data of Target T5. In the instance of Example 9.91.15, one chart gives $E = k(x, t_1, t_2)$ for data $(x, t_1, t_2)$ of Target T5. We know no purely transcendental field of $\mathcal{P}_m$ that is not a field of data of Target T5 (Question 9.91.3).

**Remark 9.88.14 (the case $m = 1$).** For $m = 1$ the kinds (K2), (K3) and (K4) are empty. Indeed, Proposition 9.60.3, parts 1 and 3, gives $\tau_x(F) = 0$ for each pair of Setting G with $m = 1$, so $(\mathrm O)_G$ is empty for $m = 1$ (Exercise 5 of Section 9.66). The kinds are defined on $(\mathrm O)_G$. Also, M holds for each pair of $\mathcal{P}_1$ (Proposition 9.60.3, part 3), so the statements (i) and (ii) of Theorem 9.88.13 hold for $m = 1$. So the question of this section is about $m \ge 2$. A second route is Theorem 3.48.7, which gives M($F$) for $\operatorname{trdeg}_kF = 3$, with Theorem 9.77.2.

Status: a remark of this project from the h3 research notes, checked by the referee report on them. We use its repair R5: the result is in substance Proposition 9.60.3, part 3, and Exercise 5 of Section 9.66, and it is not a new corollary.

This statement is not in Lean.

**Question 9.88.15 (RAT($m$): M on the rational fields).** Let $m \ge 2$. Does M($E$) hold for each purely transcendental field $(E, \nu) \in \mathcal{P}_m$? That is, does statement (ii) of Theorem 9.88.13 hold?

Status: open. A question of this project from the h3 research notes, checked by the referee report on them.

This statement is not in Lean.

For $m = 1$ the answer is yes (Remark 9.88.14). By Theorem 9.88.13, a positive answer is the same as M on all fields of $\mathcal{P}_m$ with a state. It gives T5-M($m$) (Theorem 9.88.13, part 2), and it empties H3 for this $m$ (Theorem 9.88.13, part 4). Under T5-M($m$), it is the statement GR($m$) restricted to the purely transcendental fields of $\mathcal{P}_m$.

**Question 9.88.16 (UPG: upgrading a state).** Let $(F, \nu) \in \mathcal{P}_m$, and let $A$ be a state ring of $F$. Is there a state ring $A' \supseteq A$ of $F$ with a regular system of parameters whose values generate $\Gamma_F$?

Status: open. A question of this project from the h3 research notes, checked by the referee report on them.

This statement is not in Lean.

Let $A'$ have such a regular system of parameters $y'$. The proof of Corollary 9.88.8, part 2, does not use the kind. It gives a value basis $z$ made of Laurent monomials in $y'$, and Theorem 9.88.6 for $(F, z)$ gives a full good ring of corank 2. Under T5-M($m$), Theorem 11.31.12, part 2, then gives M($F$). So under T5-M($m$) the answer is no at each field of $\mathcal{P}_m$ with a state and without M. A positive answer for all fields of $\mathcal{P}_m$, together with T5-M($m$), is equivalent to statement (i) of Theorem 9.88.13 (Proposition 9.91.10, part 4). For the converse, statement (i) gives T5-M($m$) by Theorem 9.88.13, parts 1 and 2. Let $F \in \mathcal{P}_m$ have a state ring $A$. Statement (i) gives M($F$). Apply M($F$) to the state $(A, \emptyset)$ and to a value basis. This gives a later state $(A', D')$ in which the elements of the value basis are monomials. So the values of a regular system of parameters of $A'$ that contains $D'$ generate $\Gamma_F$. A field without a state has no state ring, so the question asks nothing for it. The question for $F$ follows from the question for the rational field $E = k(y)$ at its state ring $S_y$, where $y$ is a regular system of parameters of $A$. Indeed, let $B \supseteq S_y$ be a state ring of $E$ with a regular system of parameters $z$ whose values generate $\Gamma_E = \Gamma_F$. By Corollary 9.88.3, part 2, $B' = B^h \cap F$ is a state ring of $F$ with the regular system of parameters $z$. By (H'), $S_y^h \subseteq B^h$, so $A = S_y^h \cap F \subseteq B'$ by Theorem 9.88.2, part 1. So statement (i) of Theorem 9.88.13 is also equivalent to T5-M($m$) together with a positive answer at the rings $S_y$ of the purely transcendental fields of $\mathcal{P}_m$ only.

Why the question is hard (heuristic). In Lemma 11.31.3 the upgrade is made by M: Steps 1 and 2 of the proof of Lemma 3.50.6 make an element of any given value a monomial of a later state. Without M, the moves available on a state are of two sorts. The monomial moves of Lemma 3.50.2 and Lemma 11.31.2 are unimodular in the exponents, and they keep the group generated by the values of the monomial parameters. The charts of Lemma 3.50.3 have new parameters, such as $\zeta - c$ in the proof of Lemma 11.31.3, and their values can lie outside $\Lambda$. So the charts can enlarge $\Lambda$, but only by the values of specific elements. We know no way to steer them until $\Lambda = \Gamma_F$ without making a chosen element a monomial. That is local monomialization of one element in dimension $m + 2 \ge 4$, which is open in characteristic $p$. A sibling statement in the setting of Section 11.8 is Problem 11.44.10, part 2, in the form of Lemma 11.46.1, with transcendence degree $m + 1$ and good rings whose parameters generate the field. Corollary 11.46.2 proves it for $m = 1$. It is not the same statement as Question 9.88.16, and the paragraph after Lemma 11.46.1 names the same difficulty.

### Part D. Where members come from

No pair of kind (K2), (K3) or (K4) is known. So no member of H3 is known, and there is no example on which to test the question. Part D first checks the known fields. Then it shows where members must come from: they are dense subfields, finitely generated and with a state, of the henselization of a field with M of the type of T5-R. The state rings of such a field give a supply of candidates.

**Proposition 9.88.17 (the known fields).**

1. No known field gives a pair of kind (K2), (K3) or (K4) (Proposition 9.74.12 and the sentence after it, and Corollary 9.77.6, part 4). So there is no known pair of kind (K2) or (K3) whose state or M$^h$ could be decided.
2. Let $K = K_0(t_1, t_2)$ be a field of data $(x, t_1, t_2)$ of Target T5. Then $K$ is purely transcendental over $k$ of transcendence degree $m + 2$, so it has a state by (S3), and $(K, x)$ has kind (K1) with $a = t_1$ and $b = t_2$ (Corollary 9.77.6, part 4). M$^h$($K$) holds if M($K$) holds (the remark after Definition 9.85.13), and M($K$) is the instance of T5-M($m$) at $K$. At $F_{ex}$, M$^h$ holds (Corollary 9.85.15).
3. Let $F$ be a field of data $(x, t_1, t_2)$ of Target T5, for example one of the fields of unknown status of Proposition 9.74.12, part 4. Then for each $F' \in \operatorname{Ext}(F)$ the pair $(F', x)$ has kind (K1), with $a = t_1$ and $b = t_2$. So no member of H3 lies in $\operatorname{Ext}(F)$.
4. Let $F$ be as in part 3, and let $F'$ be a finite extension of $F$ with $F' \not\subseteq F^h$. Then the henselization of $F'$ is not $F^h$, and neither the kind of $(F', x)$ nor whether $F'$ has a state is known.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. We use its repair R7 in part 3: the statement is unconditional. Part 4 is a statement of what is not known.

This statement is not in Lean.

*Proof.* (1) This is quoted.

(2) The data are $m + 2$ elements, algebraically independent over $k$, and $K = k(x, t_1, t_2)$. So (S3) applies. The rest is quoted.

(3) We have $F = K_0(t_1, t_2)$, so $F^h = h(K_0(t_1, t_2))$. Let $F' \in \operatorname{Ext}(F)$. Then $t_1, t_2 \in F \subseteq F'$ and $F' \subseteq F^h = h(K_0(t_1, t_2))$. The field $F'$ lies in $F^h$, which is immediate over $K_0$, and $F'/F$ is finite. So $(F', x)$ is in Setting G. With $a = t_1$ and $b = t_2$ this is kind (K1).

(4) If the henselization of $F'$ were $F^h$, then $F' \subseteq F^h$. The rest is a statement of what is not known. $\square$

So the last sentence of Proposition 9.74.12, part 4, is about the extensions $F' \not\subseteq F^h$ only.

**Proposition 9.88.18 (members are subfields of henselizations of fields with M).** Let $\kappa$ be (K2) or (K3).

1. Let $(F, x)$ have kind $\kappa$, and let $F$ have a state with a regular system of parameters $y$. Then there is a field $K$ with data $(x, t'_1, t'_2)$ of T5-R, with $\tau(K) = 1$, with (C) failing for $K$ at each $V \in \hat K$, and with M($K$), such that $h(K) = F^h$. The field $F_1 = k(y, x)$ satisfies $K_0 \subseteq F_1 \subseteq F \subseteq K^h$ and $h(F_1) = K^h$, and $(F_1, x)$ has kind $\kappa$ and a state with the regular system of parameters $y$. For $\kappa = $ (K2) the field $K$ is an M-gap field, so its data are not bi-closed. For $\kappa = $ (K3) the data of $K$ are bi-closed.
2. Conversely, let $K$ be a field of data $(x, t_1, t_2)$ of T5-R with $\tau(K) = 1$, with (C) failing for $K$ at each $V \in \hat K$, and with M($K$). Let $F$ be finitely generated over $k$ with $K_0 \subseteq F \subseteq K^h$ and $h(F) = K^h$, let $F$ have a state, and let $(F, x)$ not be of kind (K1). Then $(F, x) \in (\mathrm O)_G$, it has kind (K2) or (K3), and it is a member of H3. It has kind (K2) if the data of $K$ are not bi-closed. The field $F$ is a counterexample of Type I to Question 9.85.25, with the field $FK \in \operatorname{Ext}(F)$, which has M.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Lemma 9.74.3, Proposition 9.77.5, Corollary 9.77.6, Proposition 9.86.18, Lemma 3.45.8 and Proposition 9.88.12.

This statement is not in Lean.

*Proof.* (1) Kind (K2). Take a normal form $(s, \eta)$ and $K = K'' = K_0(s, \eta)$. Corollary 9.77.6, part 1, says that $K''$ is an M-gap field with $h(K'') = F^h$. An M-gap field has the listed properties by Definition 9.77.1, part 2. Kind (K3). Take a bi-closed henselian presentation $t'$ of $F^h$ with M, which exists by the definition of kind (K3), and put $K = K_0(t'_1, t'_2)$. Then $h(K) = F^h$, and M($K$) holds, by the definition of a henselian presentation with M. Lemma 9.74.3, parts 1 and 2, says that $(x, t')$ are data of T5-R for $K$ with $\tau = 1$, and that (C) fails for $K$. In both cases, the statements on $F_1$ are Proposition 9.88.12, because $F \subseteq F^h = h(F_1)$.

(2) The proof of Corollary 9.77.6, part 2, uses about $K$ only that $(x, t_1, t_2)$ are data of T5-R with $\tau(K) = 1$ and with (C) failing for $K$, and that $K_0 \subseteq F \subseteq K^h$ with $h(F) = K^h$. It gives Setting G for $(F, x)$, $\tau_x(F) = 1$, and the failure of (C) for $F$. Proposition 9.77.5, part 1, gives $(F, x) \in (\mathrm O)_G$ of kind (K2), (K3) or (K4), and the failure of M($F$). The pair $(t_1, t_2)$ is a henselian presentation of $F^h = K^h$ with M. So the kind is not (K4). It is (K2) if this presentation is not bi-closed. If it is bi-closed, the kind is (K2) or (K3). The field $F$ has a state, so the pair is a member of H3. The compositum $FK$ lies in $K^h = F^h$. Both $F$ and $K$ are finitely generated over $k$ of transcendence degree $m + 2$, so $FK$ is finite over $K$ and over $F$. So $FK \in \operatorname{Ext}(F)$, and Lemma 3.45.8 gives M($FK$) from M($K$). Then Question 3.59.15 has the answer no for $F \subseteq FK$, and Proposition 9.86.18, part 1, makes $F$ a counterexample of Type I. $\square$

**Proposition 9.88.19 (the state rings of a field with M give candidates).** Let $K$ be a field as in Proposition 9.88.18, part 2. Let $(A, D)$ be a state of $K$ with a regular system of parameters $y$, and put $F_y = k(y, x) \subseteq K$.

1. $F_y$ has a state with the regular system of parameters $y$, $K \in \operatorname{Ext}(F_y)$, and $h(F_y) = K^h$.
2. If $x_1, \dots, x_m$ are monomials of $(A, y)$, that is, $x_i = u_iy^{c_i}$ with $u_i \in A^\times$, then $(F_y, x)$ has kind (K1).
3. If $k(y) = K$, then $F_y = K$, and $(F_y, x)$ has kind (K1).
4. In each case the pair $(F_y, x)$ either has kind (K1) or is a member of H3. In the second case $F_y$ is a counterexample of Type I to Question 9.85.25.
5. In each case the field $E = k(y)$ has a state and $K \in \operatorname{Ext}(E)$. So either M($E$) holds or $E$ is a counterexample of Type I to Question 9.85.25.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Theorem 9.88.2, Theorem 9.88.6, Corollary 9.77.6, part 4, Proposition 9.88.18 and Proposition 9.86.18.

This statement is not in Lean.

*Proof.* (1) Theorem 9.88.2, part 1, for $K$ gives $K \subseteq \operatorname{Frac}(S_y^h) \subseteq h(k(y)) = K^h$, and $K$ is finite over $k(y)$. So $F_y$ lies between $k(y)$ and $K$, and $F_y \subseteq \operatorname{Frac}(S_y^h)$. Theorem 9.88.2, part 2, gives the state ring $B = S_y^h \cap F_y$ with the regular system of parameters $y$. The field $K$ is finite over $F_y$, and by (R6) it lies in $K^h = h(k(y)) \subseteq h(F_y) \subseteq K^h$.

(2) Theorem 9.88.2, part 1, gives $A^h = S_y^h$ inside $\mathcal{O}_{K^h}$. So $u_i \in A^\times \subseteq (S_y^h)^\times$. Also $u_i = x_iy^{-c_i} \in F_y$. So $u_i$ and $u_i^{-1}$ lie in $S_y^h \cap F_y = B$, and $x_i = u_iy^{c_i}$ is a monomial of the state $(B, \{y_1, \dots, y_n\})$ of $F_y$. The pair $(F_y, x)$ is in Setting G, because $K_0 \subseteq F_y \subseteq K$ and $K$ is immediate over $K_0$. Theorem 9.88.6, from statement 1, gives kind (K1).

(3) $K_0 \subseteq K = k(y)$, so $F_y = k(y, x) = K$. The pair $(K, x)$ has kind (K1) by Corollary 9.77.6, part 4.

(4) The field $F_y$ is finitely generated over $k$, $K_0 \subseteq F_y \subseteq K^h$, $h(F_y) = K^h$, and $F_y$ has a state. If $(F_y, x)$ is not of kind (K1), Proposition 9.88.18, part 2, applies to $F = F_y$.

(5) $E \subseteq K \subseteq \operatorname{Frac}(S_y^h) \subseteq h(E) = K^h$, and $K$ is finite over $E$. So $K \in \operatorname{Ext}(E)$, M($K$) holds, and $E$ has the state $S_y$ by (S3). If M($E$) fails, then Question 3.59.15 has the answer no for $E \subseteq K$, and Proposition 9.86.18, part 1, makes $E$ a counterexample of Type I. $\square$

**Remark 9.88.20 (the candidates in practice).**

1. The states of $K$ that the handbook constructs are made by monomial blowups and by Lemma 3.50.3 from the ring $k[x, t]_{(x, t)}$. For them $k(y) = K$, so part 3 of Proposition 9.88.19 covers them, and they give nothing. For example, in the chart of the proof of Lemma 11.31.3 the parameters $(x', \zeta - c, u)$ generate the field $k(x', \zeta, u) = k(y)$, because the exponent vectors $(\beta, r)$ form a basis. This item is a heuristic description of the constructions of the handbook. Part 3 itself is proved.
2. Each state ring has regular systems of parameters $y$ with $k(y) \ne K$. Replace $y_n$ by $y_n + y_n^2$, which is again a regular parameter, because $1 + y_n$ is a unit. The new field has index 2 in the old one (Exercise 3). But then $x$ usually stays a monomial, and part 2 applies, or $k(y, x) = K$ again. A candidate needs a state of $K$ in which the $x_i$ are not all monomials, with $k(y, x) \ne K$, and such that no field $K_0(a, b)$ with $a, b \in k(y, x)$ has $h(K_0(a, b)) = K^h$. We do not know how to produce one, or how to show that none exists.
3. Part 5 of Proposition 9.88.19 gives a conditional statement in the other direction. A positive answer to Question 3.59.15 for the purely transcendental fields gives M($k(y)$) for each state of each field $K$ of this type. This is a strong descent statement. It is what Theorem 9.88.13 asks for, and it is not known even for $K = F_{ex}$ under M($F_{ex}$).
4. A test at $F_{ex}$. Assume M($F_{ex}$). Then $F_{ex}$ is an M-gap field (Corollary 9.77.6, part 5), and Proposition 9.88.19 applies with $K = F_{ex}$. A state of $F_{ex}$ in which the $x_i$ are not all monomials and with $k(y, x) \ne F_{ex}$ gives a pair $(F_y, x)$ that has kind (K1) or kind (K2) with a state. Theorem 9.88.6 shows that the state of $F_y$ from Proposition 9.88.19, part 1, cannot decide this in favor of kind (K1) through $x$. If M($F_{ex}$) fails, then $F_{ex}$ is itself a counterexample (Proposition 9.86.20, part 1). It has kind (K1) and a state, so it is not a member of H3. So in neither case does $F_{ex}$ by itself settle the question. For $m = 2$ the hypothesis holds: M($F_{ex}$) is true (Theorem 9.92.5), so $F_{ex}$ is an M-gap field (Corollary 9.92.7, part 3). Whether a state as above exists is open.

Status: a remark of this project from the h3 research notes, checked by the referee report on them. Item 1 is a heuristic. Items 2 and 4 end with open questions.

This statement is not in Lean.

**Proposition 9.88.21 (four forms of "H3 is not empty").** The following are equivalent.

1. H3 is not empty: some pair of kind (K2) or (K3) has a field with a state.
2. There are a pair $(F, x)$ of kind (K2) or (K3) and a transcendence basis $y \subset \mathfrak{m}_F$ of $F$ with $F \subseteq \operatorname{Frac}(S_y^h)$.
3. There are $m \ge 2$, a field $K$ of data $(x, t_1, t_2)$ of T5-R with $\tau(K) = 1$, with (C) failing for $K$ at each $V \in \hat K$ and with M($K$), and a transcendence basis $y$ of $K$ with $\nu(y_j) > 0$ for each $j$, such that $F = k(y, x)$ satisfies $F \subseteq \operatorname{Frac}(S_y^h) \cap K^h$ and $h(F) = K^h$, and $(F, x)$ is not of kind (K1).
4. Some pair of Setting G of kind (K2) or (K3) is a counterexample of Type I to Question 9.85.25.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Theorem 9.88.2, Proposition 9.88.18, Remark 9.88.14 and Corollary 9.86.19.

This statement is not in Lean.

*Proof.* Statements 1 and 2 are equivalent by Theorem 9.88.2, part 3.

1 gives 3. Proposition 9.88.18, part 1, gives $K$ and the field $F_1 = k(y, x)$ of kind (K2) or (K3), with a state with the parameters $y$. Theorem 9.88.2, part 1, gives $F_1 \subseteq \operatorname{Frac}(S_y^h)$. Also $F_1 \subseteq K^h$, $h(F_1) = K^h$, and $y$ is a transcendence basis of $K$, because $K$ is algebraic over $F_1$. The kinds are empty for $m = 1$ (Remark 9.88.14), so $m \ge 2$.

3 gives 1. The field $F$ is generated over $k(y)$ by $x$, and it has transcendence degree $m + 2$ over $k$, so it is finite over $k(y)$. It lies in $\operatorname{Frac}(S_y^h)$, so it has a state by Theorem 9.88.2, part 2. It is finitely generated over $k$, and $K_0 \subseteq F \subseteq K^h$. Proposition 9.88.18, part 2, makes $(F, x)$ a pair of kind (K2) or (K3) with a state.

1 gives 4 by Corollary 9.86.19, parts 1 and 2. 4 gives 1, because a counterexample has M$^h$, and M$^h$ contains the clause that the field has a state. $\square$

So the question asks for $m$ elements $x_1, \dots, x_m$ of the fraction field of the henselization of $k[y]_{(y)}$, in $m + 2$ variables $y$, with $\mathbb{Z}$-independent values that span the value group, such that $k(y, x)$ lies in the henselization of a field with M of the type above, and such that $k(y, x)$ is not henselian rational over $k(x)$ through two of its own elements. This is a concrete search problem. Nobody has explored it.

### Part E. The question against Question 9.77.12

Question 9.77.12 asks whether there is a pair of kind (K2). The answer no means that kind (K2) is empty. Part E shows that this answer would not settle the question of this section, because kind (K3) remains. It lists the known conditions that empty H3. It also explains why the invariants of $F^h$ alone cannot separate kind (K1) from kinds (K2) and (K3).

**Proposition 9.88.22 (the emptiness of kind (K2) leaves kind (K3)).** We have H3 $=$ H3-K2 $\cup$ H3-K3.

1. If kind (K2) is empty, then H3-K2 is empty, and H3 $=$ H3-K3.
2. No result of the handbook derives (K3) $= \emptyset$ from (K2) $= \emptyset$. The routes of the handbook to (K3) $= \emptyset$ are these:
   - Theorem 9.74.8, part 4, first item. Its hypothesis (TERM)$_{\tau=1}$ is false by Corollary 9.79.5.
   - Its pointwise form, Theorem 9.74.8, part 1, as recorded after Corollary 9.77.4: (TERM) at the field $K_0(t'_1, t'_2)$ of each henselian presentation $t'$ with M of each pair of kind (K3).
   - Corollary 9.77.3, parts 4 and 5.
   - Corollary 9.77.4, parts 2 and 5.

   Corollary 9.86.19, part 3, empties H3, but not kind (K3). Each route above also empties kind (K2), or says nothing on it.
3. So H3 is empty if (K2) $=$ (K3) $= \emptyset$. This holds for example under Q3.59.15$_{\tau=1}$ (Corollary 9.77.3, part 4), and for $m = 1$ (Remark 9.88.14). H3 is also empty under a positive answer to Question 9.85.25 for the pairs of Setting G (Corollary 9.86.19, part 3). Whether (K2) $= \emptyset$ implies (K3) $= \emptyset$ is open.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. We use its repair R8 in part 2. Part 1 is immediate. Part 2 is a statement about the text of the handbook when this section was written, checked by reading Sections 9.74, 9.77, 9.79 and 9.86 for each implication whose conclusion is that kind (K3) is empty.

This statement is not in Lean.

*Proof.* (1) H3-K2 is a subset of kind (K2). (2) This is a check of the text. In the first two routes the hypothesis is about the pairs of kind (K3) only, and it says nothing on kind (K2). The other routes have the conclusion (K2) $=$ (K3) $= \emptyset$ or a stronger one. (3) This follows from parts 1 and 2 and from the cited results. $\square$

Why (K2) $= \emptyset$ does not obviously give (K3) $= \emptyset$ (heuristic). A pair of kind (K3) has only bi-closed presentations with M, and $F^h$ has no henselian good pair (Theorem 9.74.8, parts 1 and 2). A pair of kind (K2) would need a presentation with M of the same $F^h$ that is not bi-closed. Nothing in Sections 9.74 or 9.77 produces a second presentation from a bi-closed one. The moves of Proposition 9.60.13, part 2, need $t'_i \notin \operatorname{cl}(t'_{3-i})$, and this fails for bi-closed data. Nor does a pair of kind (K3) give a pair of kind (K2) over another henselian field. We know no operation on the pairs of $(\mathrm O)_G$ that changes the henselian field and keeps the condition "not (K1)".

**Remark 9.88.23 (conditions that empty H3).** Each row gives a hypothesis that implies H3 $= \emptyset$, for the stated $m$ or for all $m$, with the result that gives the implication and the status of the hypothesis.

| | Hypothesis | Implication | Status of the hypothesis |
|---|---|---|---|
| E1 | Q3.59.15$_{\tau=1}$, or its more general form in Corollary 9.77.3, part 4 | Corollary 9.77.3, part 4, gives (K2) $=$ (K3) $= \emptyset$ | open |
| E2 | a positive answer to Question 9.85.25 on Setting G | Corollary 9.86.19, part 3 | open |
| E3 | a positive answer to Question 3.59.15 for each instance $E \subseteq G$ with $E = k(y) \in \mathcal{P}_m$ purely transcendental, $y \subset \mathfrak{m}_E$, and $G \in \operatorname{Ext}(E)$ | Corollary 9.88.11, part 2 | open; a special case of Question 3.59.15 |
| E4 | RAT($m$), equivalently T5-M($m$) and each purely transcendental field of $\mathcal{P}_m$ has a full good ring of corank 2 | Theorem 9.88.13 | open for $m \ge 2$ |
| E5 | $m = 1$ | Proposition 9.60.3, part 3, and Exercise 5 of Section 9.66 (Remark 9.88.14) | proved |
| E6 | T5-M($m$) and a positive answer to Question 9.88.16 for each field of $\mathcal{P}_m$ | Question 9.88.16 and Theorem 9.88.13, part 4 | open; equivalent to E4 (Proposition 9.91.10, part 4) |
| E7 | M on all of $\mathcal{P}_m$ | Corollary 9.77.3, part 5 | open for $m \ge 2$ |

E7 implies E4, because E4 asks for M on fewer fields. E6 is equivalent to E4 (Proposition 9.91.10, part 4), so it is not a separate condition. E4 implies E3, because M($E$) makes each instance over $E$ positive. So E3 is the weakest of these three. It asks for the descent of M only to the fields $k(y)$ with their trivial state $S_y$, from the finite extensions inside the henselization. E5 is the only unconditional row. It says that the question is about $m \ge 2$, that is, about transcendence degree at least 4.

Status: a remark of this project from the h3 research notes, checked by the referee report on them. We use its repairs R4 (the rows E4 and E5 of the referee's numbering are merged into E4) and R5 (row E5 here cites Proposition 9.60.3, part 3). The status of row E6 is from the ratm research notes, checked by the referee report on them.

This statement is not in Lean.

**Proposition 9.88.24 (henselization blindness).** Let $(F, x)$ be of kind (K2) or (K3), and let $K = K_0(t'_1, t'_2)$ be the field of a henselian presentation of $F^h$ with M. For kind (K2) this can be $K = K'' = K_0(s, \eta)$ for a normal form $(s, \eta)$. Then $(K, x)$ is in Setting G with the same value basis $x$, the same big field $\mathbb{M}$, the same completion $\hat K = \hat F$ and the same henselization $h(K) = F^h$, and $(K, x)$ has kind (K1). So no property of the triple $(F^h, x, \mathbb{M})$, and no property of $\hat F$ or of the closures $\operatorname{cl}(\cdot)$ taken in $\mathbb{M}$, separates kind (K1) from the kinds (K2) and (K3). Once it is known that a pair is not of kind (K1), the choice between the kinds (K2), (K3) and (K4) depends only on $(F^h, x, \mathbb{M})$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Lemma 9.74.3 and Corollary 9.77.6, parts 1 and 4.

This statement is not in Lean.

*Proof.* $h(K) = F^h$ by the definition of a henselian presentation. By (R2), $K$ and $F$ are both dense in $F^h$, so they have the same completion in $\mathbb{M}$. The elements $(x, t')$ are data of T5-R for $K$ by Lemma 9.74.3, or by Corollary 9.77.6, part 1, for $K''$. So $(K, x)$ is in Setting G, and it has kind (K1) by Corollary 9.77.6, part 4, with $a = t'_1$ and $b = t'_2$. After the condition "not (K1)", the kinds (K2), (K3) and (K4) are defined by the existence and the bi-closedness of the henselian presentations of $F^h$ with M. The closures are computed in $\mathbb{M}$ with the given $x$. All of this is a function of $(F^h, x, \mathbb{M})$. $\square$

**Remark 9.88.25 (what a proof of (K2-EMPTY) must use).** The invariants that the handbook uses on (O) live on $F^h$, on $\hat F$ or on the presentation field $K''$. By Proposition 9.88.24, they cannot by themselves separate a pair of kind (K2) from its partner $(K'', x)$ of kind (K1). The conditional proofs of (K2-EMPTY) in the handbook (Theorem 9.77.7, part 4, and Proposition 9.77.9, part 1) combine them with membership in $(\mathrm O)_G$, which separates $F$ from $K''$. Indeed, $K''$ has M, and it does not lie in (O) (Proposition 9.74.5, part 4). A statement that there is no M-gap field at all would also empty kind (K2) (Corollary 9.77.6, part 1), and it is a statement about the fields $K''$, not about $F$. So a proof of (K2-EMPTY) needs a property of this kind: membership in $(\mathrm O)_G$, the states of $F$ (Theorem 9.88.6), or descent (Question 3.59.15, and the rows E1 and E3 of Remark 9.88.23). This remark is a heuristic guide, not a theorem.

Status: a remark of this project from the h3 research notes, checked by the referee report on them. We use its repair R9. The paragraph of the research notes after their version of Proposition 9.88.24 is wrong, and we do not use it.

This statement is not in Lean.

No present tool decides Question 9.77.12. It is marked open, and each sufficient condition listed after it is open. The rows of Remark 9.88.23 are open as well, except E5. Question 9.77.12 is a single statement of the same nature as local uniformization, and we see no reason to expect it to be independent of the usual axioms. But the kinds quantify over all elements of $F^h$, and M quantifies over all states. No algorithm is known that decides kind (K1) for a given finitely generated field $F$. Even M($F$) for a single explicit $F$ of transcendence degree 4 is not known to be decidable, since it contains local uniformization in dimension 4 in characteristic $p$. This paragraph is a heuristic.

### Part F. On a member

Suppose that a member of H3 exists. Part F shows that the outcome of M on it is forced: M$^h$ holds, and M fails. So a test of M on a member has a decided answer. Part F then says what the failure of M looks like on a member, in terms of the parameters of the states that solve its problems.

**Proposition 9.88.26 (the outcome on a member is forced).** Let $(F, x)$ be a member of H3. Then M$^h$($F$) holds and M($F$) fails. So $F$ is a counterexample of Type I to Question 9.85.25. For each regular system of parameters $y$ of each state of $F$, the field $E = k(y)$ is a counterexample of Type I as well, and M($E$) fails.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Corollary 9.77.3, Corollary 9.86.19 and Corollary 9.88.11.

This statement is not in Lean.

*Proof.* M($F$) fails by Corollary 9.77.3. The field $G = F(\eta)$ for kind (K2), or $G = F(t'_1, t'_2)$ for kind (K3), lies in $\operatorname{Ext}(F)$ and has M (Corollary 9.77.3, parts 1 and 2). The field $F$ has a state. So M$^h$($F$) holds by the argument of Remark 9.85.26, item 1, as in the second paragraph of the proof of Proposition 9.88.5. The rest is Corollary 9.86.19 and Corollary 9.88.11. $\square$

So, on a member, M is decided: it fails. The only inputs are Corollary 9.77.3, through Theorem 9.77.2 or Remark 9.88.7, and Remark 9.85.26.

**Proposition 9.88.27 (parameters in $F$ give descent).** Let $(F, \nu)$ be a valued function field over $k$ with residue field $k$, let $G \in \operatorname{Ext}(F)$, and let $(R, D)$ be a state of $G$. Let $R$ have a regular system of parameters $y$ with $D \subseteq y$ and $y \subset F$. Then $S = S_y^h \cap F$ is a state ring of $F$ with the regular system of parameters $y$, and $(R, D)$ is $F$-descendable by $(S, D)$ in the sense of Definition 9.86.1.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Theorem 9.88.2.

This statement is not in Lean.

*Proof.* Theorem 9.88.2, part 1, for $G$ shows that $y$ is a transcendence basis of $G$ in $\mathfrak{m}_G$, that $G \subseteq \operatorname{Frac}(S_y^h)$, and that $R^h = S_y^h$. The elements of $y$ lie in $F$, and $G/F$ is algebraic, so $y$ is a transcendence basis of $F$ with $\nu(y_j) > 0$. Also $F \subseteq G \subseteq \operatorname{Frac}(S_y^h)$. Theorem 9.88.2, part 2, for $F$ shows that $S$ is a state ring of $F$ with the regular system of parameters $y$, and part 1 for $F$ and $S$ gives $S^h = S_y^h$. So $R \subseteq R^h = S^h$ inside $\mathcal{O}_{F^h}$. Since $D \subseteq y$, the pair $(S, D)$ is a state of $F$. Each $d \in D$ is $d = 1 \cdot d$, with $1 \in (S^h)^\times$ and $d$ a monomial of $(S, D)$. $\square$

**Corollary 9.88.28 (the solving states of a member leave $F$).** Let $(F, x)$ be a member of H3. Then there is a problem $(A_0, D_0, \Sigma)$ of $F$ with this property: no state $(R, D)$ of any $G \in \operatorname{Ext}(F)$ that solves it has a regular system of parameters that contains $D$ and lies in $F$. In particular, for the field $G = F(\eta)$ of kind (K2), or $G = F(t'_1, t'_2)$ of kind (K3), the states of $G$ that M($G$) gives cannot all be chosen with parameters in $F$.

Status: a result of this project from the h3 research notes, checked by the referee report on them, which found it correct. It is relative to Proposition 9.88.26, Proposition 9.88.27 and Corollary 9.86.4.

This statement is not in Lean.

*Proof.* Assume the contrary. Then each problem of $F$ is solved by a state of some $G \in \operatorname{Ext}(F)$ with a regular system of parameters in $F$ that contains its set $D$. By Proposition 9.88.27, this state is $F$-descendable. M$^h$($F$) holds by Proposition 9.88.26. So Corollary 9.86.4, from statement 3 to statement 1, gives M($F$). But M($F$) fails by Proposition 9.88.26. $\square$

The parameters of the states that M($G$) gives are elements of $G$. Corollary 9.88.28 says that some of them must involve $\eta$, or $t'_1$ and $t'_2$, in an essential way. This is the concrete form, on a member, of the failure of SD($G/F$) (Proposition 9.88.5).

What is not decided on a member is local uniformization of $\nu$ on $F$, in the sense of Lemma 3.45.6: a regular local ring of $F$, essentially of finite type over $k$ and dominated by $\nu$, that contains a given finite subset of $\mathcal{O}_F$. M($F$) fails, so Lemma 3.45.6 does not apply to $F$. But it applies to $G$, because M($G$) holds. Let $Z \subset \mathcal{O}_F$ be finite, and let $R$ be a regular local ring of $G$, essentially of finite type over $k$ and dominated by $\nu$, with $Z \subseteq R$. If $R$ has a regular system of parameters $y \subset F$, then $Z \subseteq R \cap F \subseteq S_y^h \cap F$, and $S_y^h \cap F$ is a state ring of $F$ (Proposition 9.88.27 with $D = \emptyset$). So the following question would give local uniformization on $F$.

**Question 9.88.29 (WLU-D: local uniformization descends along $\operatorname{Ext}(F)$).** Let $(F, x)$ be a member of H3, and let $G$ be the field $F(\eta)$ of kind (K2) or $F(t'_1, t'_2)$ of kind (K3). For each finite set $Z \subset \mathcal{O}_F$, is there a regular local ring $R$ of $G$, essentially of finite type over $k$ and dominated by $\nu$, with $Z \subseteq R$ and with a regular system of parameters in $F$?

Status: open. A question of this project from the h3 research notes, checked by the referee report on them.

This statement is not in Lean.

A positive answer gives local uniformization of $\nu$ on $F$, by the paragraph before the question. WLU-D is weaker than SD($G/F$), because it ignores monomials and divisibility. It is stronger than the existence of a state, which a member has by definition.

### Exercises

1. Let $(A, D)$ be a state of $F$, and let $y$ be a regular system of parameters of $A$. Show that $(A, \emptyset)$ and $(A, y)$ are states of $F$. *Hint:* Definition 3.45.2 asks only that $D$ be a part of a regular system of parameters.
2. Let $F = k(z_1, \dots, z_n)$ be purely transcendental, with a valuation of residue field $k$. Show that $F$ has a state ring $S_y$ with $k(y) = F$. *Hint:* (S3), and Step 2 of the proof of Theorem 9.88.2.
3. Let $A$ be a state ring of $F$ with a regular system of parameters $y = (y_1, \dots, y_n)$, and put $y' = (y_1, \dots, y_{n-1}, y_n + y_n^2)$. Show that $y'$ is a regular system of parameters of the same ring $A$, and that $[k(y) : k(y')] = 2$. *Hint:* $1 + y_n$ is a unit of $A$. For the degree, $y_n$ is a root of $T^2 + T - (y_n + y_n^2)$ over $k(y')$, and $y'$ is algebraically independent. Theorem 9.88.2, part 3, gives $A = S_y^h \cap F = S_{y'}^h \cap F$.
4. Let $F$ be a field of data $(x, t_1, t_2)$ of Target T5, and let $F' \in \operatorname{Ext}(F)$. Show from the definition of kind (K1) that $(F', x)$ has kind (K1). Explain why this says nothing about the finite extensions $F'$ of $F$ with $F' \not\subseteq F^h$. *Hint:* Proposition 9.88.17, parts 3 and 4.
5. Show that each field of data of Target T5 with this $m$ is a purely transcendental field of $\mathcal{P}_m$. Deduce that a positive answer to Question 9.88.15 for $m$ gives T5-M($m$). *Hint:* the proof of Theorem 9.88.13, part 2. The residue field of $K_0$ is $k$, because the monomials in $x$ have distinct values.

### What stays open

1. Is H3-K2 empty? Is H3-K3 empty? That is, do the fields of kind (K2) or (K3) have a state? Both sets are empty for $m = 1$ (Remark 9.88.14). By Proposition 9.88.21, the question is a concrete search problem for $m \ge 2$.
2. Question 9.77.12, the emptiness of kind (K2). If kind (K2) is empty, it is open whether kind (K3) is empty (Proposition 9.88.22).
3. The sufficient conditions of Remark 9.88.23: RAT($m$) (Question 9.88.15), the descent E3 to the purely transcendental fields, UPG (Question 9.88.16), and also IND (Question 9.88.9) and WLU-D (Question 9.88.29). Section 9.91 shows that IND holds under T5-M($m$) (Proposition 9.91.11), that a positive answer to UPG at one state ring of $F$ is the same as a full good ring of corank 2 of $F$ (Proposition 9.91.10), and that T5-M($m$) together with the question COORD($m$) of Question 9.91.3 gives RAT($m$) (Corollary 9.91.4).
4. A candidate of Proposition 9.88.19: a state of an M-gap field $K$ in which the $x_i$ are not all monomials, with $k(y, x) \ne K$, such that $k(y, x)$ contains no field $K_0(a, b)$ with $h(K_0(a, b)) = K^h$ (Remark 9.88.20, item 2).
5. Whether the obstruction of Corollary 9.88.28 has bounded degree. Remark 9.86.21 discusses the same question at $F_{ex}$. Nothing in this section bounds it. Also, by [KK09] each place admits local uniformization in a finite extension of the function field. That extension is not inside $F^h$ in general, and the descent from it is what is missing. This is a heuristic reading of [KK09], and it is not used in any proof.

### What this section does not prove

1. It does not decide whether H3, H3-K2 or H3-K3 is empty for any $m \ge 2$.
2. It does not prove a new case of M or of local uniformization. Theorem 9.88.13 is a reformulation, not a reduction to a known case.
3. It does not answer Question 9.88.9, Question 9.88.15, Question 9.88.16 or Question 9.88.29.
4. It does not show that kind (K1) gives a state. It shows only that a state with monomial value basis gives kind (K1) (Theorem 9.88.6).
5. It uses no result of Section 9.87.
6. It does not formalize any of its statements in Lean.

### The next step

The smallest test is a candidate as in Proposition 9.88.19 at an M-gap field. Under M($F_{ex}$), the field $F_{ex}$ is one (Corollary 9.77.6, part 5). For $m = 2$ this holds with no hypothesis (Corollary 9.92.7, part 3). The task is to find a state of $F_{ex}$ whose parameters $y$ do not make the $x_i$ monomials, with $k(y, x) \ne F_{ex}$, and to decide the kind of $(k(y, x), x)$. A different line is to prove RAT(2) (Question 9.88.15), or the descent E3 for $m = 2$. Either would empty H3 for $m = 2$, that is, for transcendence degree 4.

### Status

- Lemma 9.88.1, Theorems 9.88.2, 9.88.6, 9.88.10 and 9.88.13, Corollaries 9.88.3, 9.88.8, 9.88.11 and 9.88.28, Propositions 9.88.5, 9.88.12, 9.88.17, 9.88.18, 9.88.19, 9.88.21, 9.88.22, 9.88.24, 9.88.26 and 9.88.27, and Remarks 9.88.4, 9.88.7, 9.88.14, 9.88.20, 9.88.23 and 9.88.25 are results and remarks of this project from the h3 research notes, checked by the referee report on them, which found them correct after its repairs. Questions 9.88.9, 9.88.15, 9.88.16 and 9.88.29 are open questions from the same notes. Remark 9.88.25, item 1 of Remark 9.88.20, the paragraph after Question 9.88.16 on why it is hard, the paragraph after Proposition 9.88.22, and the paragraph after Remark 9.88.25 are heuristics. We apply the repairs R1 (Corollary 9.88.3 and the list of sufficient conditions after Remark 9.88.4), R2 and R3 (Remark 9.88.4), R4 (Theorem 9.88.13, parts 2 and 3, and Remark 9.88.23), R5 (Remark 9.88.14 and Remark 9.88.23), R6 (the heuristic after Question 9.88.16), R7 (Proposition 9.88.17, part 3), R8 (Proposition 9.88.22, part 2), R9 (Remark 9.88.25), R10 (the statuses of the statements above) and R11 (Proposition 9.88.22 and What stays open: kind (K3) is not known to be empty when kind (K2) is empty).
- Left out: the paragraph of the research notes after their version of Proposition 9.88.24, which is wrong, and the parts of their summary that rest on it (repair R9). The claim that kind (K1) gives no state, which is not proved (repair R3). The claim that the moves on a state keep $\Lambda$ fixed, which is false for the charts of Lemma 3.50.3 (repair R6). The claim that statement (ii) of Theorem 9.88.13 is weaker than T5-M($m$) and IGU($m$), which is not known (repair R4). The claim that the only routes to (K3) $= \emptyset$ are two, which misses five (repair R8). The conditional form of Proposition 9.88.17, part 3, and its last sentence, which are not justified (repair R7). The case $m = 1$ as a new corollary, which is in substance Proposition 9.60.3, part 3 (repair R5). A separate row for the condition that is the same as E4 (repair R4). The claim that H3 is empty if Question 9.77.12 has the answer no, which is not proved (repair R11). The use of rule (D) in Corollary 9.88.3, which is not needed (repair R1). The summary, the open tree and the plan of the research notes, which the referee report replaces. A long heuristic on whether Question 9.77.12 is decidable, which is shortened to the paragraph after Remark 9.88.25.
- Relativity: Part A is relative to Lemma 3.45.7 and to the cited input [Mat], [EGA4] and [Stacks]. Theorem 9.88.6 and Remark 9.88.7 are also relative to Lemmas 3.50.2 and 3.50.3, with the cited input [Ful93, Section 2.6]. The results on the kinds are relative to Corollary 9.77.3 (through Theorem 9.77.2 or Remark 9.88.7), Corollary 9.77.6, Proposition 9.77.5, Lemma 9.74.3 and Lemma 9.60.1. Part C and Proposition 9.88.18 use Lemma 3.45.8, which an outside expert has not read. Corollary 9.88.8, part 3, Corollary 9.88.11, part 3, and Theorem 9.88.13 use Theorem 11.31.12. The section uses no result of Section 9.87.
- The status of row E6 of Remark 9.88.23, the equivalence in the paragraph after Question 9.88.16, the last three sentences of the paragraph after the proof of Theorem 9.88.13, and the last sentence of What stays open, item 3, are from the ratm research notes, checked by the referee report on them, which found them correct.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. A regular local ring essentially of finite type over $k$ with residue field $k$ is essentially étale over the localized polynomial ring in a regular system of parameters, so the two rings have the same henselization. So a state is a choice of étale coordinates, and the field lies in the fraction field of the ring of algebraic power series in them. With this, the proof of Theorem 9.77.2 splits into a part that needs M, the existence of a state in which the value basis is monomial, and a part that needs no M. And the question whether a field has a state moves to the purely transcendental field of the coordinates.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 29 (the Cohen structure theorem) and Theorem 23.1 (flatness over a regular base with a Cohen-Macaulay target and the dimension formula), in Theorem 9.88.2.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV. Used: Section 17.6 (the local structure of étale maps), and Sections 18.5 and 18.6 (the lifting of sections of étale algebras over henselian local rings, and the henselization), in Theorem 9.88.2.
- [Stacks] The Stacks project, the chapter on commutative algebra, the section on henselization. Used: the same facts as [EGA4, Sections 18.5 and 18.6], in Theorem 9.88.2.
- [Nag62] M. Nagata, Local Rings, Interscience, 1962. Used: the henselization of a localized polynomial ring as the ring of algebraic power series, as a guide in Remark 9.88.4, item 1. No proof of this section uses it.
- [Ful93] W. Fulton, Introduction to Toric Varieties, Princeton University Press, 1993. Used: Section 2.6, through Lemma 3.50.2, in Theorem 9.88.6.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: the main theorem, as a heuristic reading in What stays open, item 5. No proof of this section uses it.
