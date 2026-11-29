---
title: Monomialization in transcendence degree at most three
nodes: []
sources: [CP19, CJS20, Ful93, KKMS, Mat, Har, EGA4, ZS2, Abh66]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Monomialization in transcendence degree at most three

This section reports the forty-eighth research result. It proves the property M of Definition 3.45.3 for each valued function field of transcendence degree at most 3, over each field $k$ and for a valuation of each rank (Theorem 3.48.7). The proof has three steps. The resolution theorem of Cossart and Piltant [CP19] gives a state (Lemma 3.48.3). The embedded resolution of surfaces of Cossart, Jannsen and Saito [CJS20] makes each element of a finite set a monomial in a later state (Lemma 3.48.4). A toric chart then orders the monomials by divisibility (Lemma 3.48.6). The chart comes from a positive basis of the value group, which the lattice lemma gives (Lemma 3.48.5). We also show that in each transcendence degree, M follows from the monomial form of one element at a time (Proposition 3.48.8). The theorem depends on the two cited theorems. Its consequence for local uniformization is the theorem of Cossart and Piltant, so the section gives no new case of local uniformization. The section does not prove M or local uniformization in characteristic $p$ and transcendence degree 4 or more. That problem stays open.

### The idea

The property M asks for two things. Each element of a finite set $\Sigma$ must be a unit times a monomial in a later state, and $\Sigma$ must be totally ordered by divisibility. The first part is a form of embedded resolution. Write each element of $\Sigma$ as a quotient of two elements of a model, and let $g$ be the product of all these numerators and denominators. If the hypersurface $g = 0$ becomes a divisor with simple normal crossings on a regular model, then at the center of $\nu$ the function $g$ is a unit times a monomial in the local equations of the components. A regular local ring is factorial, so each divisor of $g$ is also a unit times a monomial. In transcendence degree 3 the hypersurface is a surface in a regular threefold, and [CJS20] gives its embedded resolution over each field.

The second part is a question about the values. Let $y_1, \dots, y_s$ be the parameters of the state, and let $\sigma = u y^c$ with a unit $u$. Then $\nu(\sigma)$ depends only on the exponent vector $c$. Two monomials need not divide each other: in $k[y_1, y_2]_{(y_1, y_2)}$ the elements $y_1$ and $y_2$ do not. So we change the parameters. We put $z_q = y^{m_q}$ for a basis $m_1, \dots, m_s$ of $\mathbb{Z}^s$, chosen so that each difference $c_\sigma - c_\tau$ of positive value has coordinates in $\mathbb{N}$ in this basis. Then $\sigma/\tau$ is a unit times a monomial in the $z_q$ with exponents in $\mathbb{N}$, so $\tau$ divides $\sigma$. The basis comes from a basis of the value group in which a finite set of positive elements has coordinates in $\mathbb{N}$. In rank one such a basis comes from a unimodular subdivision of a cone. In higher rank an induction on the convex subgroups gives it.

Neither part uses the characteristic of $k$, or that $k$ is perfect. The rank and the rational rank of $\nu$ enter only through the lattice lemma.

### Setting

In this section $k$ is a field. We do not fix its characteristic, and we do not assume that $k$ is perfect. We use the notions of Section 3.45: a valued function field $(E, \nu)$ over $k$ (Definition 3.45.1), states, monomials, divisibility and later states (Definition 3.45.2), the rules (U), (C) and (D), and the property M($E$) (Definition 3.45.3). So $E$ is a finitely generated field extension of $k$, and $\nu$ is a valuation of $E$ with $\nu(c) = 0$ for each $c \in k^\times$. The valuation can have each rank, and it can be trivial. We write $\mathcal{O}_\nu$ for its valuation ring and $\mathfrak{m}_\nu$ for the maximal ideal.

For a state $(A, D)$ with $D = \{y_1, \dots, y_s\}$ and for $c \in \mathbb{Z}^s$ we write $y^c = y_1^{c_1} \cdots y_s^{c_s}$. So the monomials of $(A, D)$ are the elements $u y^c$ with $u \in A^\times$ and $c \in \mathbb{Z}^s$. For a domain $R$ and $a, b \in R$ we say that $a$ and $b$ are *associates* if $a = vb$ with $v \in R^\times$.

**Lemma 3.48.1 (later is transitive).** Let $(A_0, D_0)$, $(A_1, D_1)$ and $(A_2, D_2)$ be states of $E$. If $(A_1, D_1)$ is later than $(A_0, D_0)$ and $(A_2, D_2)$ is later than $(A_1, D_1)$, then $(A_2, D_2)$ is later than $(A_0, D_0)$.

This lemma is elementary.

This statement is not in Lean.

*Proof.* We have $A_0 \subseteq A_1 \subseteq A_2$. Each element of $D_0$ is a monomial of $(A_1, D_1)$. Each element of $D_1$ is a monomial of $(A_2, D_2)$, and $A_1 \subseteq A_2$ are both dominated by $\nu$. So by rule (D), each monomial of $(A_1, D_1)$ is a monomial of $(A_2, D_2)$. In particular each element of $D_0$ is a monomial of $(A_2, D_2)$. $\square$

**Lemma 3.48.2 (divisors of a monomial).** Let $R$ be a regular local ring with fraction field $K$, and let $y_1, \dots, y_t \in R$ be part of a regular system of parameters of $R$.

1. Each $y_j$ is a prime element of $R$, and $y_i$ and $y_j$ are not associates for $i \ne j$.
2. Let $u \in R^\times$ and $e \in \mathbb{Z}^t$. If $u y^e \in R$, then $e \in \mathbb{N}^t$.
3. Let $f \in R \setminus \{0\}$, and assume that each prime factor of $f$ is an associate of some $y_j$. Then $f = u y^e$ with $u \in R^\times$ and $e \in \mathbb{N}^t$.
4. Let $f = u y^e$ with $u \in R^\times$ and $e \in \mathbb{N}^t$, and let $h \in R$ divide $f$ in $R$. Then $h = u' y^{e'}$ with $u' \in R^\times$ and $e' \in \mathbb{N}^t$, $e' \le e$.

This lemma is elementary.

This statement is not in Lean.

*Proof.* Let $d = \dim R$, and let $y_1, \dots, y_t, w_{t+1}, \dots, w_d$ be a regular system of parameters of $R$. The ring $R$ is factorial [Mat, Theorem 20.3].

1. Fix $j$. The maximal ideal of $R/(y_j)$ is generated by the $d - 1$ images of the other parameters. So $\dim R/(y_j) \le d - 1$. By Volume 1, Lemma 1.1.4, $\dim R/(y_j) \ge d - 1$. So $R/(y_j)$ is a regular local ring of dimension $d - 1$, and it is a domain [Mat, Theorem 14.3]. So $(y_j)$ is a prime ideal. It is not $0$ and not $R$, because $\dim R/(y_j) = d - 1$ and $y_j$ lies in the maximal ideal $\mathfrak{m}$. So $y_j$ is a prime element. The images of a regular system of parameters in $\mathfrak{m}/\mathfrak{m}^2$ are a basis over $R/\mathfrak{m}$, because they generate and their number is $d = \dim_{R/\mathfrak{m}} \mathfrak{m}/\mathfrak{m}^2$. If $y_i = v y_j$ with $v \in R^\times$ and $i \ne j$, then the images satisfy $\bar y_i = \bar v \bar y_j$, which is a linear relation. So $y_i$ and $y_j$ are not associates.

For a prime element $\pi$ of $R$ let $\operatorname{ord}_\pi \colon K^\times \to \mathbb{Z}$ be the exponent of $\pi$: for $a \in R \setminus \{0\}$, $\operatorname{ord}_\pi(a)$ is the number of factors associate to $\pi$ in a factorization of $a$, and $\operatorname{ord}_\pi(a/b) = \operatorname{ord}_\pi(a) - \operatorname{ord}_\pi(b)$. By unique factorization this is a well defined homomorphism. It is $\ge 0$ on $R \setminus \{0\}$, it is $0$ on $R^\times$, and $\operatorname{ord}_\pi(\pi') = 0$ for a prime element $\pi'$ that is not an associate of $\pi$.

2. By part 1, $\operatorname{ord}_{y_j}(u y^e) = e_j$. If $u y^e \in R$, then this number is $\ge 0$.

3. Write $f = v \pi_1 \cdots \pi_l$ with $v \in R^\times$ and prime elements $\pi_i$. Each $\pi_i$ is $v_i y_{j(i)}$ with $v_i \in R^\times$. Collect the factors: $f = u y^e$ with $u = v \prod_i v_i$ and $e_j$ the number of $i$ with $j(i) = j$.

4. We have $f \ne 0$, so $h \ne 0$, and $f = h h'$ with $h' \in R$. Each prime factor of $h$ is a prime factor of $f$. By unique factorization it is an associate of a prime factor $y_j$ of the factorization $u y^e$. Part 3 gives $h = u' y^{e'}$ with $e' \in \mathbb{N}^t$. Also $e_j = \operatorname{ord}_{y_j}(f) = e'_j + \operatorname{ord}_{y_j}(h') \ge e'_j$. $\square$

### The cited theorems

We use two theorems from the literature. We quote them word for word from the arXiv versions, whose numbering we use.

(CP) [CP19, Theorem 1.1], in arXiv 1412.0868v2. In the book it is Volume 6, Theorem 1.1.3, and Volume 9, Theorem 2.1.4.

> "Let $\mathcal{X}$ be a reduced and separated Noetherian scheme which is quasi-excellent and of dimension at most three. There exists a proper birational morphism $\pi : \mathcal{X}' \rightarrow \mathcal{X}$ with the following properties: (i) $\mathcal{X}'$ is everywhere regular; (ii) $\pi$ induces an isomorphism $\pi^{-1}(\mathrm{Reg}\,\mathcal{X}) \simeq \mathrm{Reg}\,\mathcal{X}$; (iii) $\pi^{-1}(\mathrm{Sing}\,\mathcal{X})$ is a strict normal crossings divisor on $\mathcal{X}'$."

The theorem then adds a statement on projectivity over a finite affine covering, which we do not use. The paper says after the theorem: "We emphasize that no assumption is made on the characteristic of $\mathcal{X}$ in this theorem." We use only (i) and (ii).

(CJS) [CJS20, Corollary 0.4], in arXiv 0905.2191v2. The book states the main theorem of this work as Volume 9, Theorem 2.1.3.

> "Let $Z$ be a regular excellent scheme (of any dimension), and let $X \subset Z$ be a reduced closed subscheme of dimension at most two. Then there exists a projective surjective morphism $\pi: Z' \longrightarrow Z$ which is an isomorphism over $Z - X$, such that $\pi^{-1}(X)$, with the reduced subscheme structure, is a simple normal crossings divisor on $Z'$."

The introduction of [CJS20] says: "In the following, all schemes will be assumed to be noetherian". The conventions of the paper say: "All schemes are assumed to be finite dimensional. Regular schemes are always assumed to be locally noetherian." We use two more facts from the same paper.

- (S1) The scheme $Z'$ is regular. The statement does not say this in words. The paper defines a simple normal crossings divisor only on a regular scheme: Section 3 starts with "Let $Z$ be a regular scheme and let $B \subset Z$ be a simple normal crossing divisor on $Z$." Also, the paper derives the corollary right after its statement: Theorem 0.3 with $B = \emptyset$ gives a projective surjective morphism $\pi_1 \colon Z_1 \to Z$ with $Z_1$ regular and a regular closed subscheme $X_1 \subset Z_1$, and $Z'$ is the blowup of $Z_1$ in $X_1$, with Lemma 3.2 of the paper for the divisor. The blowup of a regular scheme in a regular closed subscheme is regular. So $Z'$ is regular.
- (S2) The components of a simple normal crossings divisor intersect transversally. The paper considers the set of the irreducible components $B_1, \dots, B_n$ of a simple normal crossings divisor. They are regular divisors (Definition 3.3 of the paper), and after Definition 3.3 the paper says: "An equivalent condition is that the $B_i$ intersect transversally, i.e., that for each subset $\{i_1,\ldots,i_r\}\subset \{1,\ldots,n\}$ the intersection $B_{i_1}\times_Z\ldots \times_Z B_{i_r}$ is regular of pure codimension $r$ in $Z$."

Both theorems need excellence. A finitely generated algebra over a field is excellent [EGA4, Scholie 7.8.3]. So its spectrum is quasi-excellent, and its regular locus is open. This holds for each field $k$.

### A state, and the monomial form

**Lemma 3.48.3 (a state exists).** Let $(E, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_k E \le 3$. Then $E$ has a state $(A, \emptyset)$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It is the proof of Lemma 3.43.3 with an empty finite set, over a field of any characteristic. It depends on [CP19, Theorem 1.1].

This statement is not in Lean.

*Proof.* The field $E$ is finitely generated over $k$. Choose generators $f_1, \dots, f_m$ of $E$ over $k$ in $\mathcal{O}_\nu$; if $f \notin \mathcal{O}_\nu$, replace $f$ by $1/f$. Let $C = k[f_1, \dots, f_m]$. Then $C$ is a finitely generated $k$-domain with $C \subseteq \mathcal{O}_\nu$ and $\operatorname{Frac} C = E$. The scheme $X = \operatorname{Spec} C$ is integral, affine and so separated, Noetherian, and quasi-excellent. Its dimension is $\operatorname{trdeg}_k E \le 3$ [Har, Chapter I, Theorem 1.8A]. Let $\pi \colon X' \to X$ be the morphism of (CP).

Steps 1 to 3 of the proof of Lemma 3.43.3, with $Z = \emptyset$, now apply word for word. They use only (CP)(i) and (ii), the openness of the regular locus of $X$, and the valuative criterion of properness [Har, Chapter II, Theorem 4.7]. They do not use the characteristic of $k$. We recall the result. The connected component $X'_0$ of $X'$ that contains $\pi^{-1}(\operatorname{Reg} X)$ is a regular integral scheme with function field $E$, and $X'_0 \to X$ is proper. The morphism $\operatorname{Spec} \mathcal{O}_\nu \to X$ lifts to $X'_0$. Let $\xi$ be the image of the closed point. Then there is an affine open set $\operatorname{Spec} B$ of $X'_0$ that contains $\xi$, where $B$ is a finitely generated $k$-algebra with $C \subseteq B \subseteq \mathcal{O}_\nu$ and $\operatorname{Frac} B = E$, and $A = B_{\mathfrak{m}_\nu \cap B} = \mathcal{O}_{X'_0, \xi}$ is a regular local ring.

The ring $A$ is essentially of finite type over $k$, and its fraction field is $E$. The elements of $B \setminus \mathfrak{m}_\nu$ are units of $\mathcal{O}_\nu$, so $A \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap A = (\mathfrak{m}_\nu \cap B) A = \mathfrak{m}_A$. So $\nu$ dominates $A$. The empty set is a subset of a regular system of parameters. So $(A, \emptyset)$ is a state. $\square$

If $\nu$ is trivial, then $\mathcal{O}_\nu = E$, the point $\xi$ is the generic point, and $A = E$. If $\operatorname{trdeg}_k E = 0$, then $E$ is finite over $k$, each element of $E$ is integral over $k \subseteq \mathcal{O}_\nu$, so $\nu$ is trivial, and $(E, \emptyset)$ is a state without any citation.

**Lemma 3.48.4 (the monomial form).** Let $(E, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_k E \le 3$. Let $(A, D)$ be a state of $E$ and let $\Sigma \subseteq E^\times$ be finite. Then there is a state $(A', D')$ later than $(A, D)$ such that each element of $\Sigma$ is a monomial of $(A', D')$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It depends on [CJS20, Corollary 0.4].

This statement is not in Lean.

*Proof.* Let $D = \{x_1, \dots, x_r\}$ and $n = \operatorname{trdeg}_k E$.

Step 1: a regular affine model. The ring $A$ is essentially of finite type over $k$. So $A = (C_0)_{\mathfrak{q}}$, where $C_0 \subseteq A$ is a finitely generated $k$-domain and $\mathfrak{q} = \mathfrak{m}_A \cap C_0$. Then $\operatorname{Frac} C_0 = E$. Write each $\sigma \in \Sigma$ as $a_\sigma/b_\sigma$ with $a_\sigma, b_\sigma \in C_0 \setminus \{0\}$. Let $C_1 = C_0[x_1, \dots, x_r] \subseteq A$ and $\mathfrak{q}_1 = \mathfrak{m}_A \cap C_1$. Then $(C_0)_{\mathfrak{q}} \subseteq (C_1)_{\mathfrak{q}_1} \subseteq A$, so $(C_1)_{\mathfrak{q}_1} = A$. The regular locus of $\operatorname{Spec} C_1$ is open, and it contains $\mathfrak{q}_1$, because $A$ is regular. So there is $h \in C_1 \setminus \mathfrak{q}_1$ such that $C = C_1[1/h]$ is regular. Let $Z = \operatorname{Spec} C$ and $Q = \mathfrak{q}_1 C$. Then $Z$ is a regular integral affine scheme of finite type over $k$, of dimension $n \le 3$, it is excellent, and $\mathcal{O}_{Z, Q} = A$. Let
$$g = \prod_{i=1}^{r} x_i \prod_{\sigma \in \Sigma} a_\sigma b_\sigma \in C \setminus \{0\},$$
and let $W = V(g) \subseteq Z$ with the reduced structure. Each chain of irreducible closed subsets of $W$ extends by $Z$, because $W \ne Z$. So $\dim W \le n - 1 \le 2$.

Step 2: the resolution. If $W = \emptyset$, let $Z' = Z$ and $\pi$ the identity. Otherwise (CJS) gives a projective surjective morphism $\pi \colon Z' \to Z$ that is an isomorphism over $Z \setminus W$, such that $\pi^{-1}(W)_{\rm red}$ is a simple normal crossings divisor on $Z'$. By (S1), $Z'$ is regular. The scheme $Z'$ is Noetherian. The open set $Z \setminus W$ is not empty, so it is irreducible, and $\pi^{-1}(Z \setminus W) \cong Z \setminus W$ is irreducible. Let $Z'_0$ be the connected component of $Z'$ that contains it. As in Step 1 of the proof of Lemma 3.43.3, $Z'_0$ is open and closed in $Z'$, it is integral because its local rings are domains, its function field is $E$ compatibly with $C \subseteq E$, and the restriction $\pi_0 \colon Z'_0 \to Z$ is proper.

Step 3: the center. The point $Q$ is the center of $\nu$ on $Z$: $C \subseteq A \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap C = \mathfrak{m}_A \cap C = Q$. So we have a morphism $\operatorname{Spec} \mathcal{O}_\nu \to Z$ that maps the closed point to $Q$. As in Step 2 of the proof of Lemma 3.43.3, the valuative criterion of properness [Har, Chapter II, Theorem 4.7] gives a lift $\operatorname{Spec} \mathcal{O}_\nu \to Z'_0$. Let $\xi$ be the image of the closed point, and let $A' = \mathcal{O}_{Z', \xi} = \mathcal{O}_{Z'_0, \xi}$. Then $A' \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_\nu \cap A' = \mathfrak{m}_{A'}$. The composite $\operatorname{Spec} \mathcal{O}_\nu \to Z'_0 \to Z$ is the given morphism, so $\pi(\xi) = Q$. So $\pi_0$ gives a local homomorphism $A = \mathcal{O}_{Z, Q} \to A'$, and it is the inclusion inside $E$, because $\pi_0$ induces the identity of $E$. So $A \subseteq A'$. The ring $A'$ is a regular local ring, because $Z'$ is regular. It is essentially of finite type over $k$, because $Z'$ is of finite type over $Z$, and its fraction field is $E$. Let $d = \dim A'$.

Step 4: the parameters. Let $B_1, \dots, B_\ell$ be the irreducible components of the divisor $\pi^{-1}(W)_{\rm red}$, and number them so that $\xi \in B_j$ exactly for $j \le t$. For $j \le t$ let $I_j \subseteq A'$ be the ideal of $B_j$ at $\xi$, so that $A'/I_j = \mathcal{O}_{B_j, \xi}$. By (S2) for the subset $\{j\}$, $B_j$ is regular of pure codimension 1. So $A'/I_j$ is a regular local ring, hence a domain, and $I_j$ is a prime ideal. The generic point of $B_j$ is a generization of $\xi$, and its local ring is $A'_{I_j}$. So $\operatorname{ht} I_j$ is the codimension of $B_j$ in $Z'$, which is 1. The ring $A'$ is factorial [Mat, Theorem 20.3], and in a factorial Noetherian domain each prime ideal of height 1 is principal [Mat, Theorem 20.1]. So $I_j = (y_j)$ with $y_j \in A'$. By (S2) for the subset $\{1, \dots, t\}$, the local ring $A'/(y_1, \dots, y_t)$ of $B_1 \times_{Z'} \cdots \times_{Z'} B_t$ at $\xi$ is regular, and the intersection has pure codimension $t$. So $P = (y_1, \dots, y_t)$ is a prime ideal, and as above $\operatorname{ht} P = t$. By Lemma 3.43.2 (D2), $\dim A'/P = d - t$. So the maximal ideal of the regular local ring $A'/P$ is generated by the images of some $w_1, \dots, w_{d-t} \in \mathfrak{m}_{A'}$. Then $\mathfrak{m}_{A'} = (y_1, \dots, y_t, w_1, \dots, w_{d-t})$ is generated by $d$ elements, so $y_1, \dots, y_t$ is part of a regular system of parameters of $A'$. Let $D' = \{y_1, \dots, y_t\}$. Then $(A', D')$ is a state of $E$.

Step 5: the monomial form. Let $P'$ be a prime ideal of $A'$, and let $\eta \in Z'$ be the corresponding point, a generization of $\xi$. Then $g \in P'$ if and only if $\pi(\eta) \in W$, that is, $\eta \in B_j$ for some $j$. If $\eta \in B_j$, then $\xi \in B_j$, because $B_j$ is closed, so $j \le t$. For $j \le t$, $\eta \in B_j$ if and only if $y_j \in P'$. So $g \in P'$ if and only if $y_1 \cdots y_t \in P'$. Let $f$ be a prime factor of $g$ in $A'$. The prime ideal $(f)$ contains $g$, so it contains $y_1 \cdots y_t$, and $f$ divides some $y_j$. By Lemma 3.48.2, part 1, $y_j$ is a prime element, so $y_j = f c$ with $c \in A'^\times$, and $f$ is an associate of $y_j$. By Lemma 3.48.2, part 3, $g = u y^e$ with $u \in A'^\times$ and $e \in \mathbb{N}^t$. If $t = 0$, this says that $g$ is a unit. Each $x_i$, $a_\sigma$ and $b_\sigma$ lies in $C \subseteq A \subseteq A'$ and divides $g$ in $A'$. By Lemma 3.48.2, part 4, each of them is a monomial of $(A', D')$ with exponents in $\mathbb{N}$. So each $\sigma = a_\sigma/b_\sigma$ is a monomial of $(A', D')$.

Step 6: later. We have $A \subseteq A'$, and each element $x_i$ of $D$ is a monomial of $(A', D')$. So $(A', D')$ is later than $(A, D)$. $\square$

The proof uses (S1) and (S2) and not only the words of (CJS). Step 4 needs that $Z'$ is regular at $\xi$, and that the components through $\xi$ meet transversally. The factor $\prod_i x_i$ in $g$ is there only to make $(A', D')$ later than $(A, D)$.

### The lattice lemma

The next lemma is known. It is Volume 5, Lemma 2.1.4. We give another proof, because the rank one step shows the toric geometry behind the chart of Lemma 3.48.6, and because one point of this step needs care.

**Lemma 3.48.5 (lattice lemma).** Let $\Gamma_0$ be an ordered abelian group that is free of finite rank $\rho$, and let $S \subseteq \Gamma_0$ be a finite set of elements $\ge 0$. Then there is a basis $g_1, \dots, g_\rho$ of $\Gamma_0$ over $\mathbb{Z}$ with each $g_q > 0$ and $S \subseteq \mathbb{N} g_1 + \cdots + \mathbb{N} g_\rho$.

This lemma is known: it is Volume 5, Lemma 2.1.4.

Lean: `Singularity.latticeLemma` (the statement of Volume 5, Lemma 2.1.4, with the proof of Volume 5; the proof below is not in Lean)

*Proof.* The element $0$ lies in each $\mathbb{N}$-span, so we can assume that each element of $S$ is $> 0$. A finitely generated subgroup of an ordered abelian group is torsion free, so it is free. So the lemma applies to each such subgroup.

Step 1: convex subgroups. The convex subgroups of $\Gamma_0$ form a chain. Indeed, if $\Delta_1$ and $\Delta_2$ are convex and $a \in \Delta_1 \setminus \Delta_2$ and $b \in \Delta_2 \setminus \Delta_1$, we can take $a, b > 0$, and then $a < b$ gives $a \in \Delta_2$ and $b < a$ gives $b \in \Delta_1$. Let $\Delta \subsetneq \Delta'$ be convex subgroups. Then $\Delta'/\Delta$ is torsion free: if $m\gamma \in \Delta$ with $m \ge 1$ and $\gamma \in \Delta'$, then $0 \le |\gamma| \le |m\gamma|$, so $\gamma \in \Delta$ by convexity. So $\Delta'/\Delta$ is free and not zero, and $\operatorname{rank} \Delta' > \operatorname{rank} \Delta$. So $\Gamma_0$ has at most $\rho + 1$ convex subgroups. We use induction on the number $N$ of nonzero convex subgroups of $\Gamma_0$. If $N = 0$, then $\Gamma_0 = 0$, $\rho = 0$, and $S$ is empty.

Step 2: rank one, $N = 1$. Then $\Gamma_0 \ne 0$ and its only convex subgroups are $0$ and $\Gamma_0$. So $\Gamma_0$ is archimedean (Volume 3, Lemma 1.2.6), and by Hölder's theorem there is an injective homomorphism $\iota \colon \Gamma_0 \to \mathbb{R}$ that respects the order [ZS2, Chapter VI]. Fix a basis $f_1, \dots, f_\rho$ of $\Gamma_0$, and identify $\Gamma_0$ with $\mathbb{Z}^\rho$ by it. Let $w = (\iota(f_1), \dots, \iota(f_\rho)) \in \mathbb{R}^\rho$, and write $\langle a, v \rangle = \sum_q a_q v_q$. Then $\iota(a) = \langle a, w \rangle$, and $a > 0$ if and only if $\langle a, w \rangle > 0$. For $a \in \mathbb{Z}^\rho \setminus \{0\}$ we have $\langle a, w \rangle = \iota(a) \ne 0$. So $w$ lies in no hyperplane $\{v : \langle a, v \rangle = 0\}$ with $a \in \mathbb{Z}^\rho \setminus \{0\}$.

Each $\iota(f_q)$ is not $0$. Let $\epsilon_q f_q$ be the one of $f_q$ and $-f_q$ that is positive. Let $S' = S \cup \{\epsilon_1 f_1, \dots, \epsilon_\rho f_\rho\}$. A basis that works for $S'$ also works for $S$. Let
$$\tau^\vee = \{ v \in \mathbb{R}^\rho : \langle s, v \rangle \ge 0 \text{ for each } s \in S' \}.$$
This is a rational polyhedral cone, because it is a finite intersection of rational half-spaces [Ful93, Section 1.2]. It is strongly convex: if $v$ and $-v$ lie in $\tau^\vee$, then $\langle \epsilon_q f_q, v \rangle = 0$ for each $q$, so $v = 0$. This is the reason for the elements $\epsilon_q f_q$: without them $\tau^\vee$ can contain a line (Exercise 1). The point $w$ satisfies $\langle s, w \rangle > 0$ for each $s \in S'$, a finite set of strict inequalities, so $w$ lies in the interior of $\tau^\vee$, and $\tau^\vee$ has dimension $\rho$.

A strongly convex rational polyhedral cone is the union of finitely many cones of a fan in which each cone is generated by part of a basis of $\mathbb{Z}^\rho$ [Ful93, Section 2.6], [KKMS, Chapter I]. The point $w$ lies in one of these cones, $\sigma$. A cone of dimension less than $\rho$ lies in a hyperplane $\langle a, \cdot \rangle = 0$ with $a \in \mathbb{Z}^\rho \setminus \{0\}$, and $w$ lies in no such hyperplane. So $\sigma = \operatorname{cone}(\beta_1, \dots, \beta_\rho)$ for a basis $\beta_1, \dots, \beta_\rho$ of $\mathbb{Z}^\rho$, and $\sigma \subseteq \tau^\vee$. Let $g_1, \dots, g_\rho$ be the dual basis of $\mathbb{Z}^\rho$, with $\langle g_q, \beta_p \rangle = 1$ for $q = p$ and $0$ otherwise. Write $w = \sum_p \lambda_p \beta_p$ with $\lambda_p \ge 0$. If $\lambda_q = 0$, then $\langle g_q, w \rangle = 0$, which is false. So $\langle g_q, w \rangle = \lambda_q > 0$, and $g_q > 0$. For $s \in S'$ we have $s = \sum_q \langle s, \beta_q \rangle g_q$, and $\langle s, \beta_q \rangle$ is an integer $\ge 0$, because $\beta_q \in \tau^\vee \cap \mathbb{Z}^\rho$. So $S' \subseteq \sum_q \mathbb{N} g_q$.

Step 3: $N \ge 2$. The convex subgroups form a finite chain, so there is a largest proper convex subgroup $\Delta$, and $\Delta \ne 0$. The quotient $\Gamma_0/\Delta$ is ordered: a class is positive if it is the class of a positive element that is not in $\Delta$. This is well defined because $\Delta$ is convex. The convex subgroups of $\Gamma_0/\Delta$ are the images of the convex subgroups of $\Gamma_0$ that contain $\Delta$, so they are $0$ and $\Gamma_0/\Delta$. By Step 1, $\Gamma_0/\Delta$ is free of rank $a \ge 1$, so $\Delta$ is a direct summand of $\Gamma_0$, free of rank $b = \rho - a$. A convex subgroup of $\Delta$ is convex in $\Gamma_0$, because $\Delta$ is convex. So $\Delta$ has $N - 1$ nonzero convex subgroups.

Let $S_\Delta = S \cap \Delta$, and let $\bar S$ be the image of $S \setminus S_\Delta$ in $\Gamma_0/\Delta$. Its elements are positive. Step 2 gives a basis $\bar g_1, \dots, \bar g_a$ of $\Gamma_0/\Delta$ of positive elements with $\bar S \subseteq \sum_j \mathbb{N} \bar g_j$. The induction hypothesis gives a basis $h_1, \dots, h_b$ of $\Delta$ of positive elements with $S_\Delta \subseteq \sum_i \mathbb{N} h_i$. Choose $g'_j \in \Gamma_0$ with class $\bar g_j$. Then $g'_1, \dots, g'_a, h_1, \dots, h_b$ is a basis of $\Gamma_0$. For $s \in S \setminus S_\Delta$ write
$$s = \sum_j n_{s,j} g'_j + \sum_i d_{s,i} h_i.$$
Here the $n_{s,j}$ are the coordinates of $\bar s$, so $n_{s,j} \ge 0$, and $N_s = \sum_j n_{s,j} \ge 1$ because $\bar s \ne 0$. Let $M \ge 0$ be an integer with $M \ge -d_{s,i}$ for all $s$ and $i$, let $H = h_1 + \cdots + h_b$, and let $g_j = g'_j - M H$. The change from $g', h$ to $g, h$ is given by a unimodular matrix, so $g_1, \dots, g_a, h_1, \dots, h_b$ is a basis of $\Gamma_0$. Each $g_j$ is not in $\Delta$, and its class $\bar g_j$ is positive. So $g_j > 0$: otherwise $-g_j$ is a positive element outside $\Delta$, and its class $-\bar g_j$ is positive. In the new basis
$$s = \sum_j n_{s,j} g_j + \sum_i (d_{s,i} + M N_s) h_i, \qquad d_{s,i} + M N_s \ge d_{s,i} + M \ge 0.$$
The elements of $S_\Delta$ keep their coordinates in the $h_i$. So the basis $g_1, \dots, g_a, h_1, \dots, h_b$ has the two properties. $\square$

Volume 5 proves the lemma in another way: it first finds a positive basis of $\Gamma_0 \otimes \mathbb{Q}$, and then it lowers the index of a lattice step by step. Its second proof, the proof in Lean, uses the same induction on the convex subgroups as Step 3. Lemma 3.33.2 is a form with matrices of Step 2, for the case where $\iota$ maps a basis of $\Gamma_0$ to $\mathbb{Q}$-independent real numbers.

### The toric chart

**Lemma 3.48.6 (the toric chart).** Let $(A', D')$ be a state of $E$ with $D' = \{y_1, \dots, y_s\}$, and let $\Sigma \subseteq E^\times$ be a finite set of monomials of $(A', D')$. Then there is a state $(A'', D'')$ later than $(A', D')$ with these properties:

1. each element of $\Sigma$ is a monomial of $(A'', D'')$;
2. $\Sigma$ is totally ordered by divisibility in $A''$;
3. if $\sigma, \tau \in \Sigma$ have $\nu(\sigma) = \nu(\tau)$, then $\sigma/\tau \in A''^\times$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* If $s = 0$, the elements of $\Sigma$ are units of $A'$, and $(A'', D'') = (A', D')$ has the properties. Let $s \ge 1$. Write each $\sigma \in \Sigma$ as $\sigma = u_\sigma y^{c_\sigma}$ with $u_\sigma \in A'^\times$ and $c_\sigma \in \mathbb{Z}^s$. Let $e_1, \dots, e_s$ be the standard basis of $\mathbb{Z}^s$. Let $d = \dim A'$, let $\kappa = A'/\mathfrak{m}_{A'}$, and let $y_1, \dots, y_s, w_1, \dots, w_{e}$ be a regular system of parameters of $A'$, so $d = s + e$.

Step 1: the basis. Let $\varphi \colon \mathbb{Z}^s \to \nu(E^\times)$ be the homomorphism $\varphi(c) = \nu(y^c)$. Its image $\Gamma_0$ is a finitely generated subgroup of an ordered group, so it is free, of a rank $\rho$, with the induced order. The kernel $U$ of $\varphi$ is a direct summand of $\mathbb{Z}^s$ of rank $s - \rho$, because $\mathbb{Z}^s/U \cong \Gamma_0$ is free. Each $\varphi(e_l) = \nu(y_l)$ is $> 0$, because $y_l \in \mathfrak{m}_{A'} \subseteq \mathfrak{m}_\nu$. Units of $A'$ have the value $0$, so $\nu(\sigma) = \varphi(c_\sigma)$. Let
$$S = \{\varphi(e_l) : 1 \le l \le s\} \cup \{\varphi(c_\sigma - c_\tau) : \sigma, \tau \in \Sigma,\ \varphi(c_\sigma - c_\tau) > 0\}.$$
Lemma 3.48.5 gives a basis $g_1, \dots, g_\rho$ of $\Gamma_0$ with each $g_q > 0$ and $S \subseteq \sum_q \mathbb{N} g_q$. Choose $m_q \in \mathbb{Z}^s$ with $\varphi(m_q) = g_q$ for $q \le \rho$, and a basis $m_{\rho+1}, \dots, m_s$ of $U$. Then $m_1, \dots, m_s$ is a basis of $\mathbb{Z}^s$. Write $e_l = \sum_q \beta_{lq} m_q$ with $\beta_{lq} \in \mathbb{Z}$. Then $\varphi(e_l) = \sum_{q \le \rho} \beta_{lq} g_q$. This element lies in $S$, and the coordinates in a basis are unique, so $\beta_{lq} \ge 0$ for $q \le \rho$, and $\beta_{lq} > 0$ for at least one $q \le \rho$, because $\varphi(e_l) \ne 0$.

Step 2: the ring. Let $z_q = y^{m_q} \in E^\times$. Then
$$y_l = \prod_{q=1}^{s} z_q^{\beta_{lq}}, \qquad \nu(z_q) = g_q > 0 \text{ for } q \le \rho, \qquad \nu(z_q) = 0 \text{ for } q > \rho.$$
Let $A_1 = A'[z_1, \dots, z_\rho, z_{\rho+1}^{\pm 1}, \dots, z_s^{\pm 1}] \subseteq E$. All these generators lie in $\mathcal{O}_\nu$, so $A_1 \subseteq \mathcal{O}_\nu$. Let $\mathfrak{p} = \mathfrak{m}_\nu \cap A_1$, a prime ideal, let $A'' = (A_1)_{\mathfrak{p}}$, and let $D'' = \{z_1, \dots, z_\rho\}$. The elements of $A_1 \setminus \mathfrak{p}$ have the value $0$, so they are units of $\mathcal{O}_\nu$. So $A'' \subseteq \mathcal{O}_\nu$, and $\mathfrak{m}_\nu \cap A'' = \mathfrak{p} A''$. So $\nu$ dominates $A''$. We have $A' \subseteq A_1 \subseteq A'' \subseteq E$, so $\operatorname{Frac} A'' = E$. Write $A' = T^{-1} C$ with $C$ a finitely generated $k$-algebra and $T \subseteq C$ multiplicative. Then $A_1 = T^{-1} C_1$, where $C_1 \subseteq E$ is the $k$-algebra generated by $C$, the $z_q$ for $q \le \rho$ and the $z_q^{\pm 1}$ for $q > \rho$. So $A''$ is a localization of the finitely generated $k$-algebra $C_1$ at a prime ideal, and $A''$ is essentially of finite type over $k$.

Step 3: the fiber. The prime $\mathfrak{p}$ contains $\mathfrak{m}_{A'}$, because $\mathfrak{p} \cap A' = \mathfrak{m}_\nu \cap A' = \mathfrak{m}_{A'}$, and it contains $z_1, \dots, z_\rho$, because their values are positive. Let $J = (z_1, \dots, z_\rho, w_1, \dots, w_e) A_1$. Each $y_l$ lies in $J$, because $\beta_{lq} > 0$ for some $q \le \rho$, and the factors with $q > \rho$ are units of $A_1$. So $J = (z_1, \dots, z_\rho) A_1 + \mathfrak{m}_{A'} A_1 \subseteq \mathfrak{p}$. The ring $A_1/J$ is generated as a $\kappa$-algebra by the images of $z_{\rho+1}^{\pm 1}, \dots, z_s^{\pm 1}$. So there is a surjection
$$L = \kappa[Z_{\rho+1}^{\pm 1}, \dots, Z_s^{\pm 1}] \to A_1/J, \qquad Z_q \mapsto z_q,$$
from the Laurent polynomial ring $L$ in $s - \rho$ variables. Let $\bar{\mathfrak{p}} \subseteq L$ be the preimage of $\mathfrak{p}/J$, a prime ideal, and let $\delta = \operatorname{ht} \bar{\mathfrak{p}}$. Then $A_1/\mathfrak{p} \cong L/\bar{\mathfrak{p}}$. So the residue field $\kappa(\mathfrak{p})$ of $A''$ is the fraction field of $L/\bar{\mathfrak{p}}$. The ring $L$ is a finitely generated $\kappa$-domain of dimension $s - \rho$, so $\operatorname{trdeg}_\kappa \kappa(\mathfrak{p}) = \dim L/\bar{\mathfrak{p}} = s - \rho - \delta$ [Har, Chapter I, Theorem 1.8A].

Step 4: regularity. The rings $A'$ and $A''$ are local domains essentially of finite type over $k$ with fraction field $E$. The local homomorphism $A' \to A''$ gives $\kappa \subseteq \kappa(\mathfrak{p})$, so $\operatorname{trdeg}_k \kappa(\mathfrak{p}) = \operatorname{trdeg}_k \kappa + \operatorname{trdeg}_\kappa \kappa(\mathfrak{p})$. Lemma 3.43.2 (D1) for both rings gives
$$\dim A'' = \dim A' - \operatorname{trdeg}_\kappa \kappa(\mathfrak{p}) = (s + e) - (s - \rho - \delta) = \rho + e + \delta.$$
The ring $A''/J A'' = (A_1/J)_{\mathfrak{p}}$ is a quotient of the local ring $L_{\bar{\mathfrak{p}}}$. The ring $L_{\bar{\mathfrak{p}}}$ is a localization of a polynomial ring over $\kappa$ at a prime ideal, so it is regular [Mat, Section 19], and its dimension is $\operatorname{ht} \bar{\mathfrak{p}} = \delta$. So the maximal ideal of $A''/JA''$ is generated by $\delta$ elements. Lift them to $v_1, \dots, v_\delta \in \mathfrak{m}_{A''}$. Then
$$\mathfrak{m}_{A''} = (z_1, \dots, z_\rho, w_1, \dots, w_e, v_1, \dots, v_\delta)$$
is generated by $\rho + e + \delta = \dim A''$ elements. So $A''$ is a regular local ring, and these elements are a regular system of parameters. In particular $D''$ is a subset of a regular system of parameters, and $(A'', D'')$ is a state of $E$.

Step 5: later, and part 1. We have $A' \subseteq A''$. In $y_l = \prod_{q \le \rho} z_q^{\beta_{lq}} \cdot \prod_{q > \rho} z_q^{\beta_{lq}}$ the second product is a unit of $A''$. So each element of $D'$ is a monomial of $(A'', D'')$, and $(A'', D'')$ is later than $(A', D')$. By rule (D), each monomial of $(A', D')$ is a monomial of $(A'', D'')$. This gives part 1.

Step 6: parts 2 and 3. Let $\sigma, \tau \in \Sigma$, and write $c_\sigma - c_\tau = \sum_q \gamma_q m_q$ with $\gamma_q \in \mathbb{Z}$. Then
$$\frac{\sigma}{\tau} = \frac{u_\sigma}{u_\tau} \prod_{q=1}^{s} z_q^{\gamma_q}, \qquad \nu(\sigma) - \nu(\tau) = \varphi(c_\sigma - c_\tau) = \sum_{q \le \rho} \gamma_q g_q.$$
The factor $u_\sigma/u_\tau$ and the factors $z_q^{\gamma_q}$ with $q > \rho$ are units of $A''$. If $\nu(\sigma) > \nu(\tau)$, then $\varphi(c_\sigma - c_\tau) \in S$, so $\gamma_q \ge 0$ for $q \le \rho$, and $\sigma/\tau \in A''$. If $\nu(\sigma) < \nu(\tau)$, the same argument gives $\tau/\sigma \in A''$. If $\nu(\sigma) = \nu(\tau)$, then $\gamma_q = 0$ for $q \le \rho$, because the $g_q$ are a basis, and $\sigma/\tau \in A''^\times$. $\square$

The chart can lower the dimension: $\dim A'' = \rho + e + \delta$ can be less than $\dim A' = s + e$, when $\nu(y_1), \dots, \nu(y_s)$ are dependent and the residues of the units $z_q$ with $q > \rho$ are transcendental (Example 3.48.11). A later state may have a smaller dimension, so this does no harm. The set $S$ contains only the positive differences and not the $\varphi(c_\sigma)$ themselves. If one wants the elements of $\Sigma$ of value $\ge 0$ to lie in $A''$, one adds $1$ to $\Sigma$, and then rule (C) gives it.

### The theorem

**Theorem 3.48.7 (monomialization in transcendence degree at most three).** Let $k$ be a field, and let $(E, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_k E \le 3$. The valuation $\nu$ can have each rank. Then M($E$) holds. In addition, for each state $(A_0, D_0)$ of $E$ and each finite set $\Sigma \subseteq E^\times$, the later state $(A, D)$ of M can be chosen such that $\sigma/\tau \in A^\times$ for all $\sigma, \tau \in \Sigma$ with $\nu(\sigma) = \nu(\tau)$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It depends on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4]. It is new only in the sense that we do not know a published statement of it; see the part "Relation to the literature" below.

This statement is not in Lean.

*Proof.* Lemma 3.48.3 gives a state of $E$. Let $(A_0, D_0)$ be a state of $E$, and let $\Sigma \subseteq E^\times$ be finite. Lemma 3.48.4 gives a state $(A', D')$ later than $(A_0, D_0)$ in which each element of $\Sigma$ is a monomial. Lemma 3.48.6 for $(A', D')$ and $\Sigma$ gives a state $(A, D)$ later than $(A', D')$ in which each element of $\Sigma$ is a monomial, $\Sigma$ is totally ordered by divisibility, and elements of $\Sigma$ of the same value differ by a unit. By Lemma 3.48.1, $(A, D)$ is later than $(A_0, D_0)$. $\square$

Where the hypotheses are used. The bound $\operatorname{trdeg}_k E \le 3$ is used twice: in Lemma 3.48.3, for the dimension bound of (CP), and in Lemma 3.48.4, where $W$ has dimension at most 2 as (CJS) needs. The field $k$ is arbitrary, because finitely generated $k$-algebras are excellent over each field, and (CP) and (CJS) have no hypothesis on the characteristic. The rank, the rational rank and the residue field of $\nu$ enter only in Lemma 3.48.5.

By Lemma 3.45.6, Theorem 3.48.7 gives local uniformization of $\nu$. This is known. In characteristic $p > 0$ it is the theorem of Cossart and Piltant (Volume 3, Theorem 4.1.5, and its affine form, Lemma 3.43.3), and the proof here uses [CP19]. In characteristic 0 it is the theorem of Zariski (Volume 5, Corollary 1.4.6). In transcendence degree at most 2 it is also Volume 5, Proposition 3.1.2. So the theorem gives no new case of local uniformization. What it adds is the stronger property M, with the total order by divisibility, over each field.

### One element at a time

The proof of Theorem 3.48.7 uses the dimension bound only to make one element $g$ a monomial. The next proposition makes this precise in each transcendence degree.

**Proposition 3.48.8 (M from one element at a time).** Let $(E, \nu)$ be a valued function field over $k$, of any transcendence degree. Then M($E$) holds if and only if these two conditions hold:

1. $E$ has a state;
2. for each state $(A, D)$ of $E$ and each $g \in A \setminus \{0\}$ there is a state $(A', D')$ later than $(A, D)$ such that $g$ is a monomial of $(A', D')$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* If M($E$) holds, then $E$ has a state, and condition 2 is M for the set $\Sigma = \{g\}$.

Assume conditions 1 and 2. Condition 1 gives a state. Let $(A_0, D_0)$ be a state of $E$, and let $\Sigma \subseteq E^\times$ be finite. As in Step 1 of the proof of Lemma 3.48.4, write $A_0 = (C_0)_{\mathfrak{q}}$ with $C_0 \subseteq A_0$ a finitely generated $k$-domain with fraction field $E$, and write each $\sigma \in \Sigma$ as $a_\sigma/b_\sigma$ with $a_\sigma, b_\sigma \in C_0 \setminus \{0\}$. Let $g = \prod_{\sigma \in \Sigma} a_\sigma b_\sigma$, an element of $A_0 \setminus \{0\}$; if $\Sigma$ is empty, $g = 1$. Condition 2 gives a state $(A', D')$ later than $(A_0, D_0)$, with $D' = \{y_1, \dots, y_t\}$, such that $g = u y^e$ with $u \in A'^\times$ and $e \in \mathbb{Z}^t$. We have $g \in A_0 \subseteq A'$, so $e \in \mathbb{N}^t$ by Lemma 3.48.2, part 2. Each $a_\sigma$ and $b_\sigma$ lies in $A'$ and divides $g$ in $A'$. By Lemma 3.48.2, part 4, each of them is a monomial of $(A', D')$, so each $\sigma$ is a monomial of $(A', D')$. Lemma 3.48.6 gives a state $(A, D)$ later than $(A', D')$ in which the elements of $\Sigma$ are monomials and $\Sigma$ is totally ordered by divisibility. By Lemma 3.48.1, $(A, D)$ is later than $(A_0, D_0)$. So M($E$) holds. $\square$

The exponent $e$ in condition 2 can a priori have negative entries, because a monomial is allowed negative exponents. Lemma 3.48.2, part 2, shows that this does not happen for $g \in A'$. For $\operatorname{trdeg}_k E \le 3$, condition 1 is Lemma 3.48.3, and condition 2 is Lemma 3.48.4 for $\Sigma = \{g\}$. So Proposition 3.48.8 gives a second form of the proof of Theorem 3.48.7.

In characteristic 0 the two conditions hold in each transcendence degree. For condition 1 one uses resolution (Volume 2, Theorem 1.1.1) in place of (CP) in the proof of Lemma 3.48.3. For condition 2 one uses principalization (Volume 2, Theorem 1.1.7) for the ideal $(g)$ on the regular variety $Z$ of the proof of Lemma 3.48.4 in place of (CJS): the pullback of $(g)$ is the ideal of a divisor with simple normal crossings, and the argument of Steps 3 to 5 applies. We do not write out the details, and no proof of this section uses this remark. In characteristic $p$ and transcendence degree 4 both conditions are open.

### Examples

**Example 3.48.9 (rank one and rational rank 2).** Let $E = k(y_1, y_2)$, and let $\nu$ be the monomial valuation with $\nu(y_1) = 1$ and $\nu(y_2) = \sqrt{2}$: for a nonzero polynomial $f = \sum a_{ij} y_1^i y_2^j$ we put $\nu(f) = \min\{ i + j\sqrt{2} : a_{ij} \ne 0 \}$ (Volume 5, Section 2.1). The value group is $\mathbb{Z} + \mathbb{Z}\sqrt{2} \subseteq \mathbb{R}$, so $\nu$ has rank one and rational rank 2. Let $A' = k[y_1, y_2]_{(y_1, y_2)}$ and $D' = \{y_1, y_2\}$. A polynomial with a nonzero constant term has the value $0$, and a nonzero polynomial in $(y_1, y_2)$ has a positive value. So $(A', D')$ is a state of $E$. Let $\Sigma = \{1, \sigma_1, \sigma_2, \sigma_3\}$ with
$$\sigma_1 = \frac{y_2}{y_1}, \qquad \sigma_2 = \frac{y_1^3}{y_2^2}, \qquad \sigma_3 = \frac{y_1^{10}}{y_2^7}.$$
The values are $\nu(\sigma_1) = \sqrt{2} - 1 \approx 0.4142$, $\nu(\sigma_2) = 3 - 2\sqrt{2} \approx 0.1716$ and $\nu(\sigma_3) = 10 - 7\sqrt{2} \approx 0.1005$. They are positive, but no $\sigma_i$ and no $\sigma_i^{-1}$ lies in $A'$. So $1$ and $\sigma_i$ are not comparable for divisibility in $A'$.

1. Lemma 3.48.5, Step 2. Identify $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt{2}$ with $\mathbb{Z}^2$ by the basis $f_1 = 1$, $f_2 = \sqrt{2}$. Then $w = (1, \sqrt{2})$, and $a \in \mathbb{Z}^2$ has the value $a_1 + a_2\sqrt{2}$. Take for $S$ the three exponent vectors $(-1, 1)$, $(3, -2)$ and $(10, -7)$ of the $\sigma_i$. None of them lies in $\mathbb{N}^2$. Both $f_1$ and $f_2$ are positive, so $S' = S \cup \{(1,0), (0,1)\}$. The cone $\tau^\vee$ is given by $v_1 \ge 0$, $v_2 \ge 0$, $v_2 \ge v_1$, $2 v_2 \le 3 v_1$ and $7 v_2 \le 10 v_1$, so
$$\tau^\vee = \{ v : v_1 \le v_2 \le \tfrac{10}{7} v_1 \} = \operatorname{cone}((1,1), (7,10)).$$
Its two generators have the determinant $1 \cdot 10 - 1 \cdot 7 = 3$, so the cone is not unimodular. The vectors $(3,4)$ and $(5,7)$ subdivide it into $\operatorname{cone}((1,1),(3,4))$, $\operatorname{cone}((3,4),(5,7))$ and $\operatorname{cone}((5,7),(7,10))$, with the determinants $4 - 3 = 1$, $21 - 20 = 1$ and $50 - 49 = 1$. The slopes of the rays are $1$, $4/3$, $7/5 = 1.4$ and $10/7 \approx 1.4286$, and $w$ has the slope $\sqrt{2} \approx 1.4142$. So $w$ lies in the interior of the last cone, and $\beta_1 = (5,7)$, $\beta_2 = (7,10)$. The dual basis is the inverse of the matrix with the rows $\beta_1, \beta_2$:
$$\begin{pmatrix} 5 & 7 \\ 7 & 10 \end{pmatrix}^{-1} = \begin{pmatrix} 10 & -7 \\ -7 & 5 \end{pmatrix}, \qquad g_1 = (10, -7), \qquad g_2 = (-7, 5),$$
because the matrix is symmetric. The values are $\nu(g_1) = 10 - 7\sqrt{2} \approx 0.1005$ and $\nu(g_2) = 5\sqrt{2} - 7 \approx 0.0711$, both positive. The coordinates of $s$ in the basis $g$ are $(\langle s, \beta_1 \rangle, \langle s, \beta_2 \rangle)$:
$$(1,0) = 5g_1 + 7g_2, \quad (0,1) = 7g_1 + 10g_2, \quad (-1,1) = 2g_1 + 3g_2, \quad (3,-2) = g_1 + g_2, \quad (10,-7) = g_1.$$
2. Lemma 3.48.6. The exponent vectors are $c_1 = 0$, $c_{\sigma_1} = (-1,1)$, $c_{\sigma_2} = (3,-2)$ and $c_{\sigma_3} = (10,-7)$. The differences with positive value are these three vectors and $c_{\sigma_1} - c_{\sigma_2} = (-4,3)$, $c_{\sigma_1} - c_{\sigma_3} = (-11,8)$ and $c_{\sigma_2} - c_{\sigma_3} = (-7,5)$, of the values $\approx 0.2426$, $0.3137$ and $0.0711$. So $S$ has eight elements. The new vectors add the conditions $3v_2 \ge 4v_1$, $8v_2 \ge 11v_1$ and $5v_2 \ge 7v_1$, so now $\tau^\vee = \operatorname{cone}((5,7),(7,10))$. This cone is already unimodular, and Lemma 3.48.5 gives the same basis $g_1, g_2$. The new elements have the coordinates $(-4,3) = g_1 + 2g_2$, $(-11,8) = g_1 + 3g_2$ and $(-7,5) = g_2$. Here $\varphi$ is injective, so $U = 0$ and $\rho = s = 2$. We take $m_1 = (10,-7)$ and $m_2 = (-7,5)$, so
$$z_1 = \frac{y_1^{10}}{y_2^{7}}, \qquad z_2 = \frac{y_2^{5}}{y_1^{7}}, \qquad y_1 = z_1^5 z_2^7, \qquad y_2 = z_1^7 z_2^{10},$$
and the matrix $\beta$ is the matrix above with the rows $(5,7)$ and $(7,10)$. Check: $z_1^5 z_2^7 = y_1^{50 - 49} y_2^{-35 + 35} = y_1$ and $z_1^7 z_2^{10} = y_1^{70 - 70} y_2^{-49 + 50} = y_2$.
3. The ring. Let $R = k[z_1, z_2]_{(z_1, z_2)}$. The monomials $z^a$ have the values $a_1 \nu(g_1) + a_2 \nu(g_2)$, and these are distinct for distinct $a$, because $\nu(g_1)$ and $\nu(g_2)$ are linearly independent over $\mathbb{Q}$. So $\nu$ of a polynomial in $z$ is the least value of its monomials, and $R$ is dominated by $\nu$. We have $k[y_1, y_2] \subseteq k[z_1, z_2]$, and a polynomial in $y$ with a nonzero constant term is a polynomial in $z$ with the same constant term. So $A' \subseteq R$ and $A_1 = A'[z_1, z_2] \subseteq R$. An element of $A_1 \setminus \mathfrak{p}$ lies in $R$ and has the value $0$. It is not in the maximal ideal of $R$, because $\nu$ dominates $R$, so it is a unit of $R$. So $A'' \subseteq R$. The elements of $k[z] \setminus (z)$ have the value $0$, so they lie in $A_1 \setminus \mathfrak{p}$, and $R \subseteq A''$. So $A'' = k[z_1, z_2]_{(z_1, z_2)}$ and $D'' = \{z_1, z_2\}$. Here $e = 0$ and $\delta = 0$, and $\dim A'' = 2 = \rho + e + \delta$.
4. The order. In $A''$
$$\sigma_3 = z_1, \qquad \sigma_2 = z_1 z_2, \qquad \sigma_1 = z_1^2 z_2^3,$$
by the coordinates of part 1. So $1 \mid \sigma_3 \mid \sigma_2 \mid \sigma_1$ in $A''$, with $\sigma_2/\sigma_3 = z_2$ and $\sigma_1/\sigma_2 = z_1 z_2^2$. The values $0 < 0.1005 < 0.1716 < 0.4142$ are in the same order. The parameters $y_1 = z_1^5 z_2^7$ and $y_2 = z_1^7 z_2^{10}$ are monomials of $(A'', D'')$, so $(A'', D'')$ is later than $(A', D')$.

**Example 3.48.10 (rank two: the shift in Step 3 of Lemma 3.48.5).** Let $E = k(y_1, y_2)$, and let $\nu$ be the monomial valuation with values in $\mathbb{Z}^2$ with the lexicographic order, with $\nu(y_1) = (1,0)$ and $\nu(y_2) = (0,1)$: $\nu(f)$ is the lexicographic minimum of the exponents $(i, j)$ of the monomials of $f$ (Volume 5, Section 2.1). It has rank 2. Let $A' = k[y_1, y_2]_{(y_1, y_2)}$, $D' = \{y_1, y_2\}$, and $\Sigma = \{1, y_1/y_2^3\}$. The value $(1, -3)$ of $y_1/y_2^3$ is positive, but $y_1/y_2^3$ and its inverse are not in $A'$.

1. Lemma 3.48.6 gives $S = \{(1,0), (0,1), (1,-3)\}$. The convex subgroups of $\Gamma_0 = \mathbb{Z}^2$ are $0$, $\Delta = 0 \times \mathbb{Z}$ and $\mathbb{Z}^2$. Step 3 of Lemma 3.48.5: $S_\Delta = \{(0,1)\}$ and $h_1 = (0,1)$. The quotient $\Gamma_0/\Delta \cong \mathbb{Z}$ is given by the first coordinate, $\bar S = \{1\}$, and $\bar g_1 = 1$ with the lift $g'_1 = (1,0)$. Then $(1,0) = g'_1 + 0 \cdot h_1$ and $(1,-3) = g'_1 - 3 h_1$. So $d = 0$ and $d = -3$, $M = 3$, and $g_1 = g'_1 - 3h_1 = (1,-3)$. In the basis $g_1, h_1$:
$$(1,0) = g_1 + 3h_1, \qquad (0,1) = h_1, \qquad (1,-3) = g_1.$$
With the lift $g'_1$ alone, $(1,-3)$ has the negative coordinate $-3$. The shift by $M = 3$ repairs this.
2. The chart: $m_1 = (1,-3)$, $m_2 = (0,1)$, so $z_1 = y_1/y_2^3$, $z_2 = y_2$, and $y_1 = z_1 z_2^3$, $y_2 = z_2$. As in Example 3.48.9, part 3, $A'' = k[z_1, z_2]_{(z_1, z_2)}$: the values $\nu(z^a) = (a_1, a_2 - 3a_1)$ are distinct for distinct $a$, and they are $> 0$ for $a \ne 0$ in $\mathbb{N}^2$. In $A''$ the element $y_1/y_2^3 = z_1$ is a parameter, and $1 \mid z_1$.

**Example 3.48.11 (the kernel of $\varphi$, and a drop of dimension).** Let $E = k(y_1, y_2)$, let $t = y_2/y_1$, and let $\nu$ be the $y_1$-adic valuation of the discrete valuation ring $\mathcal{O}_\nu = k[y_1, t]_{(y_1)}$. A polynomial $f \in k[y_1, y_2]$ of order $n$ at the origin is $y_1^n \tilde f(y_1, t)$, where $\tilde f(0, t)$ is the initial form of $f$ at $(1, t)$, which is not $0$. So $\nu(f) = n$: $\nu$ is the order valuation. Its residue field is $k(t)$, and the residue of $t$ is transcendental over $k$. Let $A' = k[y_1, y_2]_{(y_1, y_2)}$, $D' = \{y_1, y_2\}$ and $\Sigma = \{1, y_1, y_2\}$.

1. Here $\varphi(c) = c_1 + c_2$, $\Gamma_0 = \mathbb{Z}$, $\rho = 1$, and $U = \mathbb{Z}(-1, 1)$. The difference $(1, -1)$ of $y_1$ and $y_2$ has the value $0$, so it is not in $S$, and $S = \{1\}$. Lemma 3.48.5 gives $g_1 = 1$. We take $m_1 = (1,0)$ and $m_2 = (-1,1)$. So $z_1 = y_1$, $z_2 = t$, $y_1 = z_1$ and $y_2 = z_1 z_2$.
2. The ring $A_1 = A'[t, t^{-1}]$. Here $e = 0$ and $\kappa = k$. The ring $A_1/(z_1)A_1$ is a quotient of $k[Z_2^{\pm 1}]$. A nonzero Laurent polynomial $P$ over $k$ has $\nu(P(t)) = 0$, because the residue of $t$ is transcendental. So $\bar{\mathfrak{p}} = 0$ and $\delta = 0$, and $\dim A'' = \rho + e + \delta = 1$, while $\dim A' = 2$. The ring $A''$ is a regular local ring of dimension 1 dominated by $\nu$, so it is a discrete valuation ring. A valuation ring is maximal for domination, so $A'' = \mathcal{O}_\nu$, and $D'' = \{y_1\}$.
3. In $A''$ the element $y_2/y_1 = t$ is a unit. So $1 \mid y_1$, and $y_1$ and $y_2$ divide each other, as part 3 of Lemma 3.48.6 says for elements of the same value. The state $(A'', \{y_1\})$ is later than $(A', \{y_1, y_2\})$, because $y_2 = y_1 t$ is a monomial.

### Relation to the literature

The two inputs are [CP19, Theorem 1.1] and [CJS20, Corollary 0.4]. The paper [CJS20] recalls that Abhyankar proved the statement of Corollary 0.4 for surfaces in a regular threefold over an algebraically closed field in his book [Abh66]. We did not read [Abh66] for this section.

Section 3.33 uses [CJS20, Corollary 0.4] in the same way for one element: Proposition 3.33.9, part 1, makes one function a unit times a monomial on a model of a function field of transcendence degree 3. Lemma 3.48.4 is this step for a finite set and for a later state, with a proof of the monomial form from the transversality of the components.

Lemma 3.48.5 is Volume 5, Lemma 2.1.4, and it is in Lean. Volume 5, Theorem 2.1.5, uses it for a monomial valuation of a field of rational functions, with an affine toric chart. Lemma 3.48.6 uses it over a regular local ring, for parameters whose values can be dependent: the kernel $U$ of $\varphi$ goes to units. The unimodular subdivision of a cone is the standard tool of toric geometry [Ful93, Section 2.6], [KKMS, Chapter I].

We do not know a published statement of Theorem 3.48.7 in this form: the property M, over each field, for each valuation of a function field of transcendence degree at most 3. It is a direct combination of the two cited theorems with toric charts, and experts may know it. Its consequence for local uniformization is not new (Volume 3, Theorem 4.1.5).

### What this section does not prove

- It does not prove M($E$) or local uniformization in characteristic $p$ and transcendence degree 4 or more. Conjecture 2.3.1 is open.
- In characteristic $p$ and transcendence degree 4, both conditions of Proposition 3.48.8 are open. In particular the monomial form of one element along $\nu$ (condition 2), a local form of principalization in dimension 4, is open.
- It gives no new case of local uniformization, and no new proof of the theorems of Cossart and Piltant or of Cossart, Jannsen and Saito. Theorem 3.48.7 depends on them, and we did not check their proofs.
- It does not describe the later states as local rings of a sequence of blowups in regular centers. The toric chart of Lemma 3.48.6 is a local ring of an affine toric chart over $A'$.
- No statement of this section is in Lean, except the statement of the lattice lemma (Lemma 3.48.5), which is Volume 5, Lemma 2.1.4.

### Exercises

1. Let $\rho = 2$, $w = (1, \sqrt{2})$ and $S = \{(-1, 1)\}$. Show that the cone $\{ v : \langle s, v \rangle \ge 0, s \in S \}$ is the half-plane $v_2 \ge v_1$, which contains a line, so the result of [Ful93, Section 2.6] for strongly convex cones does not apply to it directly. Show that it is the union of $\operatorname{cone}((1,1),(0,1))$ and $\operatorname{cone}((0,1),(-1,-1))$, both unimodular. Find the cone that contains $w$, and show that its dual basis is $(1,0), (-1,1)$. Compare with the result of Step 2 of the proof of Lemma 3.48.5 for $S' = S \cup \{(1,0), (0,1)\}$.
2. Let $\nu$ be as in Example 3.48.9, and let $\Sigma = \{y_1, y_2\}$. Show that $y_1$ and $y_2$ are not comparable for divisibility in $k[y_1, y_2]_{(y_1, y_2)}$. Show that Lemma 3.48.6 gives $S = \{(1,0), (0,1), (-1,1)\}$, $z_1 = y_1$ and $z_2 = y_2/y_1$, and that $y_1 \mid y_2$ in the new ring. Which element of $S$ comes from a difference?
3. In Example 3.48.10 replace $\Sigma$ by $\{1, y_1/y_2^5, y_2^2/y_1\}$. Compute the set $S$ of Lemma 3.48.6 and the number $M$ of Step 3 of the proof of Lemma 3.48.5, and write each element of $\Sigma$ as a monomial in the new parameters.
4. Show that in Proposition 3.48.8 one can replace condition 2 by the same condition for the elements $g \in A$ that are products of elements of a finitely generated $k$-algebra $C_0$ with $(C_0)_{\mathfrak{q}} = A$.

### Status

- Lemmas 3.48.1 and 3.48.2 are elementary. We prove them here in full.
- Lemma 3.48.5 is known: it is Volume 5, Lemma 2.1.4, with the Lean statement `Singularity.latticeLemma`. The proof here is another proof, with a unimodular subdivision [Ful93, Section 2.6], [KKMS, Chapter I] and Hölder's theorem.
- Lemmas 3.48.3, 3.48.4 and 3.48.6, Theorem 3.48.7 and Proposition 3.48.8 are a result of this project. The proofs are new, and they are not yet in a journal. Lemma 3.48.3 depends on [CP19, Theorem 1.1], Lemma 3.48.4 depends on [CJS20, Corollary 0.4], and Theorem 3.48.7 depends on both. The proofs were read inside the project only. An outside expert has not yet read them.
- Examples 3.48.9 to 3.48.11 are computed by hand.
- The statements of this section are not in Lean, except the statement of Lemma 3.48.5. The map has no nodes for the new statements yet.

### Notes and references

The method is the method of the toric charts of toric geometry, combined with embedded resolution of surfaces. The quotations of [CP19] and [CJS20] come from the LaTeX sources of the arXiv versions named below.

- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv 1412.0868 (we used version 2, whose listing has the title "Resolution of Singularities of Arithmetical Threefolds II"). Used: Theorem 1.1, parts (i) and (ii), in Lemma 3.48.3.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv 0905.2191 (we used version 2), and Lecture Notes in Math. 2270. Used: Corollary 0.4 and its derivation from Theorem 0.3 and Lemma 3.2, the start of Section 3, and the text after Definition 3.3, in the numbering of the arXiv version, in Lemma 3.48.4. We did not check the numbering of the book version.
- [Ful93] W. Fulton, Introduction to Toric Varieties. Used: Section 1.2 (rational polyhedral cones) and Section 2.6 (unimodular subdivisions), in Lemma 3.48.5.
- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal embeddings I, Lecture Notes in Math. 339. Used: Chapter I, unimodular subdivisions, as a second reference for Lemma 3.48.5.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra II, Chapter VI. Used: Hölder's theorem, in Lemma 3.48.5.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Theorem 14.3 (a regular local ring is a domain), Theorem 20.1 (in a factorial Noetherian domain the primes of height 1 are principal) and Theorem 20.3 (a regular local ring is factorial), in Lemmas 3.48.2 and 3.48.4.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 1.8A, and Chapter II, Theorem 4.7, the valuative criterion of properness, in Lemmas 3.48.3, 3.48.4 and 3.48.6.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Scholie 7.8.3. Used: finitely generated algebras over a field are excellent, and the regular locus of an excellent scheme is open.
- [Abh66] S. S. Abhyankar, Resolution of Singularities of Embedded Algebraic Surfaces, 1966. Named in the comparison only.

