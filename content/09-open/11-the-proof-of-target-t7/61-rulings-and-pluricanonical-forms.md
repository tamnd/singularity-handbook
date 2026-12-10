---
title: Rulings and pluricanonical forms
nodes: []
sources: [Har, Stacks, Mat, Abh56, Ful93, Tem13, KK05, Kuh10, Kuh10c]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Rulings and pluricanonical forms

Problem 11.60.8 asks three questions about the steps over the field $E' = F'_1(x_2, x_3)$ of Problem 11.51.13. Its center is the ruling question of part 2: for a generator $b \in E' \setminus E'^p$, is there a ruling $E' = K(y)$ with $\nu(y) \ne 0$ such that $E'^p(b)$ contains an element $gy^j \notin E'^p$ with $g \in K$? A positive answer for each $b$ would give each step over $E'$ by Corollary 11.60.2, with no claim. Part 1 asks about the element $b_5 = U + \Phi_2^pV$, with $\Phi_2 = x_3(x_2^{p-1} + x_3^{p-1})$ and $\gamma_2 > \gamma_3$, on the three lines where the lattice condition of Proposition 11.60.7 can fail. Part 3 asks about the Laurent polynomials that fail condition (D) of Theorem 11.59.9 and are not of width one.

This section answers part 2 in the negative, and it answers part 1 in the positive except in one case that we describe exactly. The idea for part 2 is geometric. A one-term element over a ruling of $E'$ makes the extension $E'(b^{1/p})$ itself a ruled field, that is, a field of the form $K''(y'')$ with $y''$ transcendental over $K''$. A ruled field has no nonzero regular canonical form on any smooth proper model. So it suffices to find a generator $b$ for which $E'(b^{1/p})$ has a smooth projective model with a nonzero regular $4$-form. The surface field $F'_1$ is the function field of the Hermitian surface $S$ of degree $p + 1$ in $\mathbb{P}^3$, and the inseparable equation that defines $F'_1$ over a rational subfield can be copied in the variables $x_2, x_3$. This gives the generator
$$b_* = \frac{x_3^p + x_3}{x_2^{p^2} - x_2},$$
with $E'(b_*^{1/p}) \cong k(S \times S)$. The surface $S$ is smooth with the geometric genus $\binom{p}{3} \ge 1$, so $S \times S$ carries a nonzero regular $4$-form. Hence no ruling of $E'$ over any subfield carries a one-term element of $E'^p(b_*)$, whatever the value of $y$. The step for $b_*$ is still unobstructed: the leading vector criterion of Theorem 11.53.5 applies to it directly. So a missing ruling is not an obstruction, as Section 11.60 expected, and the one-term route does not reach all the steps that the leading vector route reaches.

For part 1 we look again at Theorem 11.53.5. Corollary 11.53.6 asks that no two points of the whole support of the generator differ by a vector of the tie line $\ell$. Theorem 11.53.5, part 3, asks less: only the terms of least value must not tie. For the generators $U + \Phi^pV$ with a Laurent polynomial $\Phi$ this gives a simple rule in terms of the dominant term of $\Phi$. For $b_5$ it gives the step on the lines $\mathbb{Q}(p - 1, 1)$ and $\mathbb{Q}(1, -1)$ for all values, with no lattice condition, and on $\mathbb{Q}(0, 1)$ unless one equality of values and one relation of residues hold.

The results are these.

1. One-term elements and ruled extensions. If a ruling $E = K(y)$ carries a one-term element of $E^p(b)$, then $E(b^{1/p})$ is a ruled field. The ruling question is equivalent to a question on two kinds of elements, and the condition $\nu(y) \ne 0$ costs nothing (Lemma 11.61.1 and Proposition 11.61.2).
2. Ruled fields have no regular pluricanonical forms (Lemma 11.61.3).
3. A negative answer to the ruling question. For $b_*$ no subfield $K \subseteq E'$ and no ruling $E' = K(y)$ carry a one-term element of $E'^p(b_*)$. The step for $b_*$ is unobstructed for all values and all positions of $\ell$, with no claim (Theorem 11.61.4). The same holds for each generator $b$ such that $E'(b^{1/p})$ has a smooth proper model with a nonzero regular pluricanonical form (Corollary 11.61.5).
4. The least terms of $U + \Phi^pV$. For a Laurent polynomial $\Phi$ with coefficients in $F'_1$, let $s^*$ be the exponent of the term of least value among the terms of $\Phi$ with a nonzero exponent. If $s^*$ is unique and not on $\ell$, the step for $U + \Phi^pV$ is unobstructed, also when condition (D) fails. If $s^*$ is unique and on $\ell$, the step is unobstructed unless one equality of values holds. In that case Theorem 11.61.6 reduces the step to one relation of residues.
5. The element $b_5$. Let $\gamma_2 > \gamma_3$. The step for $b_5$ is unobstructed on $\mathbb{Q}(p - 1, 1)$ and $\mathbb{Q}(1, -1)$ for all values. On $\mathbb{Q}(0, 1)$ it is unobstructed unless, for each standard preparation, $p^2\gamma_3$ is equal to a value $\delta \in \Gamma_{F'_1}$ that the preparation defines and a relation of residues holds (Corollary 11.61.7). We do not compute $\delta$.

Problem 11.61.9 states what stays open. Its first part, the exceptional case of $b_5$ on $\mathbb{Q}(0, 1)$, is the smallest open case that this section leaves.

Local uniformization is known for the fields of this section: Theorem 7.14.1, part 1, gives it for the wild fields of the Setting, as a result of this project that no outside expert has read. The results of this section are about the method of this chapter, that is, about unobstructed steps and principal log Jacobian ideals. They give no new case of local uniformization.

### The setting

We keep the Setting of the chapter and the notation of Sections 11.53, 11.54 and 11.60. So $k$ is an algebraically closed field of characteristic $p \ge 3$, $E' = F'_1(x_2, x_3)$ with $F'_1 = k(U, V, W)$ and $W^p + W = U^pV + UV^p$, the values are $\gamma_i = \nu(x_i) > 0$, $Q_1 = \mathbb{Q}\Gamma_{F'_1}$ has the dimension $2$, and $\ell = \{n \in \mathbb{Q}^2 : n_2\gamma_2 + n_3\gamma_3 \in Q_1\}$ is the tie line of Lemma 11.53.1. We write $z = (x_2, x_3)$ and $z^n = x_2^{n_1}x_3^{n_2}$. A *ruling* of a field $L \supseteq k$ over a subfield $K \supseteq k$ is an element $y \in L$, transcendental over $K$, with $L = K(y)$. A field $L$ is *ruled* if it has a ruling over some subfield. For $b \in L \setminus L^p$ an element $gy^j$ with $g \in K^\times$ and $j \in \mathbb{Z}$ is a *one-term element* of $L^p(b)$ over the ruling if $gy^j \in L^p(b)$ and $gy^j \notin L^p$.

We use two facts on differentials ([Mat, Section 26]). Let $L$ be finitely generated over $k$. An element $g \in L$ lies in $L^p$ if and only if $dg = 0$ in $\Omega_L$. If $g \in L^p(b)$ and $g \notin L^p$, then $L^p(g) = L^p(b)$, because $[L^p(b) : L^p] = p$. If $L = K(y)$ is a ruling, then $K$ is finitely generated over $k$, $K/k$ is separable because $k$ is perfect, and $\Omega_L = (L \otimes_K\Omega_K) \oplus L\,dy$.

### One-term elements and ruled extensions

**Lemma 11.61.1 (one-term elements give ruled extensions).** Let $L$ be a field finitely generated over $k$, let $y$ be a ruling of $L$ over $K$, and let $b \in L \setminus L^p$. Assume that $L^p(b)$ contains a one-term element $gy^j$ over this ruling.

1. If $p \mid j$, then $g \in L^p(b)$, $g \notin L^p$, and $L(b^{1/p}) = K(g^{1/p})(y)$. So $y$ is a ruling of $L(b^{1/p})$ over $K(g^{1/p})$.
2. If $p \nmid j$, choose $s \in \{1, \dots, p - 1\}$ with $sj \equiv 1$ modulo $p$, and write $sj = 1 + pn$. Then $h = g^sy$ lies in $L^p(b)$, $h \notin L^p$, $h$ is a ruling of $L$ over $K$, and $L(b^{1/p}) = K(h^{1/p})$. So $h^{1/p}$ is a ruling of $L(b^{1/p})$ over $K$.
3. In both cases $L(b^{1/p})$ is a ruled field.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses only the facts on differentials of the setting. It uses no claim.

*Proof.* Part 1. We have $y^j \in L^p$, so $g = (gy^j)y^{-j} \in L^p(b)$, and $g \notin L^p$, because otherwise $gy^j \in L^p$. So $L^p(g) = L^p(b)$, and $L(b^{1/p}) = L(g^{1/p}) = K(y)(g^{1/p}) = K(g^{1/p})(y)$. The field $K(g^{1/p})$ is algebraic over $K$, so $y$ is transcendental over it.

Part 2. We have $h = (gy^j)^s\,(y^{-n})^p$, a product of an element of $L^p(b)$ and an element of $L^p$, so $h \in L^p(b)$. In $\Omega_L = (L \otimes_K\Omega_K) \oplus L\,dy$ the form $dh = y\,d(g^s) + g^s\,dy$ has the component $g^s \ne 0$ on $dy$, so $dh \ne 0$ and $h \notin L^p$. Since $g \in K^\times$, $K(h) = K(y) = L$, and $h$ is transcendental over $K$. So $L^p(h) = L^p(b)$ and $L(b^{1/p}) = L(h^{1/p}) = K(h)(h^{1/p}) = K(h^{1/p})$. The element $h^{1/p}$ is transcendental over $K$, because $h$ is.

Part 3 follows from parts 1 and 2. $\square$

**Proposition 11.61.2 (forms of the ruling question).** Let $(E, \nu)$ be in the Setting and let $b \in E \setminus E^p$. The following are equivalent.

1. There is a ruling $E = K(y)$ with $\nu(y) \ne 0$ and a one-term element of $E^p(b)$ over it.
2. There is a ruling $E = K(y)$ and a one-term element of $E^p(b)$ over it.
3. There is a ruling $E = K(y)$ with $(E^p(b) \cap K) \not\subseteq E^p$, or there is an element $h \in E^p(b)$ with $h \notin E^p$ that is a ruling of $E$ over some subfield.

If they hold, then $E(b^{1/p})$ is ruled.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.61.1. It uses no claim.

*Proof.* Clearly 1 implies 2. By Lemma 11.61.1, parts 1 and 2, statement 2 implies statement 3: in the case $p \mid j$ the element $g$ lies in $(E^p(b) \cap K) \setminus E^p$, and in the case $p \nmid j$ the element $h$ is a ruling in $E^p(b) \setminus E^p$. Assume statement 3. Let $y$ be a ruling of $E$ over $K$. If $\nu(y) = 0$, let $c \in k^\times$ be its residue. Then $\nu(y - c) > 0$, $y - c$ is a ruling of $E$ over $K$, and $y - c \in E^p(b)$ if $y \in E^p(b)$, because $k \subseteq E^p$. So we may assume $\nu(y) \ne 0$. In the first case of statement 3 an element $g \in (E^p(b) \cap K) \setminus E^p$ is the one-term element $gy^0$. In the second case $h$, or $h - c$, is the one-term element $1 \cdot y^1$ for the ruling $y = h$ or $y = h - c$. So statement 1 holds. The last claim is Lemma 11.61.1, part 3. $\square$

So the ruling question for $b$ asks whether $E'^p(b) \setminus E'^p$ meets the set of the rulings of $E'$ or the union of the subfields $K$ over which $E'$ has a ruling. Proposition 11.61.2 also gives a necessary condition that does not mention $E'$ at all: the field $E'(b^{1/p})$ must be ruled. The next lemma gives a way to show that a field is not ruled.

### Ruled fields have no regular pluricanonical forms

For a smooth proper variety $X$ of dimension $n$ over $k$ we write $\omega_X = \Omega^n_X$ for its canonical sheaf. A *regular pluricanonical form* is a section of $\omega_X^{\otimes r}$ over $X$ for some $r \ge 1$.

**Lemma 11.61.3 (ruled fields have no regular pluricanonical forms).** Let $L$ be a field finitely generated over $k$ of transcendence degree $n \ge 1$, and let $X$ be a smooth proper variety over $k$ with the function field $L$. If $L$ is ruled, then $H^0(X, \omega_X^{\otimes r}) = 0$ for each $r \ge 1$.

This statement is not in Lean.

Status: the statement is classical, a case of the birational invariance of plurigenera. The proof here works over each algebraically closed field and is written for this section. Result of this project, not in a journal. No outside referee has read this proof. It uses the valuative criterion of properness [Har, Chapter II, Theorem 4.7] and the differentials of a polynomial ring [Mat, Section 26]. It uses no claim.

*Proof.* Let $y$ be a ruling of $L$ over $K$. The field $K$ is finitely generated and separable over $k$, of transcendence degree $n - 1$, so it has elements $k_1, \dots, k_{n-1}$ such that $dk_1, \dots, dk_{n-1}$ is a basis of $\Omega_K$. Put $\eta = dk_1 \wedge \dots \wedge dk_{n-1} \wedge dy$, a basis of the line $\Omega^n_L$. For a monic irreducible polynomial $P \in K[y]$ let $\mathcal{O}_P = K[y]_{(P)}$, and let $\mathcal{O}_\infty = K[y^{-1}]_{(y^{-1})}$. These are discrete valuation rings of $L$ that contain $k$. Since $\Omega_{K[y]} = (K[y] \otimes_K\Omega_K) \oplus K[y]\,dy$ and differentials commute with localization, $\Omega^n_{\mathcal{O}_P}$ is free of rank $1$ with the basis $\eta$. In the same way $\Omega^n_{\mathcal{O}_\infty}$ is free with the basis $\eta' = dk_1 \wedge \dots \wedge dk_{n-1} \wedge d(y^{-1}) = -y^{-2}\eta$.

Let $\omega \in H^0(X, \omega_X^{\otimes r})$, and write $\omega = g\,\eta^{\otimes r}$ in $(\Omega^n_L)^{\otimes r}$ with $g \in L$. Let $\mathcal{O}$ be one of the rings $\mathcal{O}_P$ or $\mathcal{O}_\infty$. By the valuative criterion of properness the valuation of $\mathcal{O}$ has a center $x \in X$, so $\mathcal{O}_{X, x} \subseteq \mathcal{O}$. The module $\Omega^n_{X, x}$ is free of rank $1$, because $X$ is smooth, and its basis maps to an element of $\Omega^n_{\mathcal{O}}$ under the map induced by $\mathcal{O}_{X, x} \to \mathcal{O}$. So $\omega \in (\Omega^n_{\mathcal{O}})^{\otimes r}$, and the maps $(\Omega^n_{\mathcal{O}})^{\otimes r} \to (\Omega^n_L)^{\otimes r}$ are injective, because the modules are free. For $\mathcal{O} = \mathcal{O}_P$ this gives $g \in \mathcal{O}_P$ for each $P$, so $g \in K[y]$, because $K[y]$ is a unique factorization domain. For $\mathcal{O} = \mathcal{O}_\infty$ we have $\omega = g(-y^2)^r\eta'^{\otimes r}$, so $gy^{2r} \in \mathcal{O}_\infty$, that is, $\deg_yg + 2r \le 0$. A nonzero polynomial has a degree $\ge 0$, so $g = 0$. $\square$

### A generator with no ruling

We first record a model of the surface field. Put $X_1 = UV^p - W \in F'_1$. In $E'$ the element $X_1$ is the variable $x_1$ of the field $E$ of Problem 11.51.13, but we only need the identity
$$X_1^p + X_1 = U^pV^{p^2} + UV^p - (W^p + W) = U^p(V^{p^2} - V). \tag{11.61.1}$$
So $F'_1 = k(V, X_1, U)$ with $U^p = (X_1^p + X_1)/(V^{p^2} - V)$. The *Hermitian surface* is
$$S = V_+\big(X_0W^p + X_0^pW - U^pV - UV^p\big) \subseteq \mathbb{P}^3_k,$$
with the homogeneous coordinates $X_0, W, U, V$. Its affine chart $X_0 = 1$ is the surface $W^p + W = U^pV + UV^p$, so its function field is $F'_1$.

**Theorem 11.61.4 (a generator with no ruling).** Let $b_* = (x_3^p + x_3)/(x_2^{p^2} - x_2) \in k(x_2, x_3) \subseteq E'$, and let $\theta = b_*^{1/p}$ in an algebraic closure of $E'$.

1. $b_* \notin E'^p$. The element $f_* = (x_3^p + x_3)(x_2^{p^2} - x_2)^{p-1} = b_*(x_2^{p^2} - x_2)^p$ has $E'^p(f_*) = E'^p(b_*)$.
2. The field $M = k(x_2, x_3, \theta)$ is isomorphic to $F'_1$ by $V \mapsto x_2$, $X_1 \mapsto x_3$, $U \mapsto \theta$, $W \mapsto \theta x_2^p - x_3$.
3. The surface $S$ is smooth and integral, $\omega_S = \mathcal{O}_S(p - 3)$, and $\dim_kH^0(S, \omega_S) = \binom{p}{3} \ge 1$.
4. $E'(\theta) = E'(b_*^{1/p})$ is isomorphic to the function field $k(S \times S)$, and $S \times S$ is a smooth projective variety of dimension $4$ with $H^0(S \times S, \omega_{S \times S}) \ne 0$. So $E'(b_*^{1/p})$ is not ruled.
5. There is no subfield $K \subseteq E'$ with a ruling $E' = K(y)$ such that $E'^p(b_*) \cap y^{\mathbb{Z}}K^\times \not\subseteq E'^p$, whatever $\nu(y)$ is. So the ruling question of Problem 11.60.8, part 2, has a negative answer for $b_*$, and Corollaries 11.54.4, 11.54.5, part 1, and 11.60.2 do not apply to $b_*$ over any ruling.
6. The step $E'(b_*^{1/p})/E'$ is unobstructed for all values $\gamma_1, \gamma_2, \gamma_3, \tau$ and each position of $\ell$, and $E'(b_*^{1/p})$ has a good ring.

This statement is not in Lean. Unobstructed steps are `Singularity.T7UnobstructedStep.IsUnobstructedStep`, good rings are `Singularity.IsGoodRing`, and the obstructed step is the Prop `Singularity.PropertyMObstructedStep`, which Lean proves (`Singularity.T7OpenProblems.propertyMObstructedStep_holds`).

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 1 to 5 use the Jacobian criterion, the canonical sheaf of a hypersurface [Har, Chapter II, Example 8.20.3], the cohomology of projective space [Har, Chapter III, Theorem 5.1], the differentials of a product [Har, Chapter II, Exercise 8.3], Lemma 11.61.1 and Lemma 11.61.3. Part 6 uses Theorem 11.53.5, so Lemma 11.53.4, Lemma 11.49.1 and Theorem 11.35.3, which uses Theorem 4.4.16 from [Tem13], and Lemma 11.53.1, which uses Theorem 11.51.5 with the cited input [Kuh10c, Theorem 1.6, Part A]. It uses no claim.

*Proof.* Part 1. The forms $dU, dV, dx_2, dx_3$ are a basis of $\Omega_{E'}$, and $df_* = (x_2^{p^2} - x_2)^{p-1}\,dx_3 + (x_3^p + x_3)(x_2^{p^2} - x_2)^{p-2}\,dx_2$, because $d(x_2^{p^2} - x_2) = -dx_2$ and $(p - 1)(-1) = 1$ in $k$. Its coefficient at $dx_3$ is not $0$, so $f_* \notin E'^p$. Since $f_* = b_*\cdot((x_2^{p^2} - x_2)^p)$, we get $E'^p(f_*) = E'^p(b_*)$ and $b_* \notin E'^p$.

Part 2. The elements $x_2, x_3$ are algebraically independent, and $b_* \notin k(x_2, x_3)^p$ by part 1, so $T^p - b_*$ is irreducible over $k(x_2, x_3)$, and $M = k(x_2, x_3)[T]/(T^p - b_*)$. In $F'_1 = k(V, X_1, U)$ the element $U$ is algebraic over $k(V, X_1)$ by (11.61.1), so $V, X_1$ are algebraically independent, because $F'_1$ has the transcendence degree $2$. The element $(X_1^p + X_1)/(V^{p^2} - V)$ has a nonzero derivative in $X_1$, so it is not a $p$-th power in $k(V, X_1)$, and $F'_1 = k(V, X_1)[T]/(T^p - (X_1^p + X_1)/(V^{p^2} - V))$. The two presentations agree under $V \mapsto x_2$, $X_1 \mapsto x_3$, $T \mapsto T$. The image of $W = UV^p - X_1$ is $\theta x_2^p - x_3$.

Part 3. The partial derivatives of $G = X_0W^p + X_0^pW - U^pV - UV^p$ in $X_0, W, U, V$ are $W^p$, $X_0^p$, $-V^p$ and $-U^p$, because $p = 0$ in $k$. They have no common zero in $\mathbb{P}^3$, so $S$ is smooth by the Jacobian criterion. If $G$ were a product of two forms of positive degree, their zero sets would meet in $\mathbb{P}^3$, and $S$ would be singular at a common point. So $G$ is irreducible and $S$ is integral. For a smooth hypersurface of degree $d$ in $\mathbb{P}^3$ we have $\omega_S = \mathcal{O}_S(d - 4)$ [Har, Chapter II, Example 8.20.3], here $\mathcal{O}_S(p - 3)$. The sequence $0 \to \mathcal{O}_{\mathbb{P}^3}(-4) \to \mathcal{O}_{\mathbb{P}^3}(p - 3) \to \mathcal{O}_S(p - 3) \to 0$ and $H^0(\mathcal{O}(-4)) = H^1(\mathcal{O}(-4)) = 0$ [Har, Chapter III, Theorem 5.1] give $H^0(S, \omega_S) \cong H^0(\mathbb{P}^3, \mathcal{O}(p - 3))$, the space of forms of degree $p - 3$ in $4$ variables. Its dimension is $\binom{p - 3 + 3}{3} = \binom{p}{3}$, which is at least $1$ for $p \ge 3$.

Part 4. The field $E'(\theta)$ is generated by its subfields $F'_1$ and $M$, because $E'(\theta) = F'_1(x_2, x_3, \theta)$. Consider the map $\phi \colon F'_1 \otimes_kM \to E'(\theta)$. Put $R_0 = k(U, V) \otimes_kk(x_2, x_3)$. It is a localization of the polynomial ring $k[U, V, x_2, x_3]$, and $\phi$ is injective on it, because $U, V, x_2, x_3$ are algebraically independent in $E'$. The ring $F'_1 \otimes_kM$ is a free module of finite rank over $R_0$, so it is integral over $R_0$. It is a domain, because $k$ is algebraically closed and $F'_1$ and $M$ are finitely generated field extensions of $k$ [Stacks, Chapter Varieties: over an algebraically closed field the product of two varieties is a variety]. Let $\xi \ne 0$ lie in the kernel of $\phi$, and take an equation $\xi^d + c_1\xi^{d-1} + \dots + c_d = 0$ with $c_i \in R_0$ and $d$ least. Then $c_d \ne 0$, because the ring is a domain and $d$ is least, and $c_d = -\xi(\xi^{d-1} + \dots + c_{d-1})$ lies in the kernel. This is false, since $\phi$ is injective on $R_0$. So $\phi$ is injective, and $E'(\theta)$ is the fraction field of $F'_1 \otimes_kM \cong F'_1 \otimes_kF'_1$ by part 2. The product $S \times S$ is integral, its affine open $S_0 \times S_0$ with $S_0 = S \cap \{X_0 \ne 0\}$ has the coordinate ring $A_0 \otimes_kA_0$ with the fraction field $F'_1$ of $A_0$, so $k(S \times S)$ is the fraction field of $F'_1 \otimes_kF'_1$. The variety $S \times S$ is smooth and projective of dimension $4$, and $\Omega_{S \times S} = \mathrm{pr}_1^*\Omega_S \oplus \mathrm{pr}_2^*\Omega_S$ [Har, Chapter II, Exercise 8.3], so $\omega_{S \times S} = \mathrm{pr}_1^*\omega_S \otimes \mathrm{pr}_2^*\omega_S$. For a nonzero $\omega_1 \in H^0(S, \omega_S)$ the form $\mathrm{pr}_1^*\omega_1 \wedge \mathrm{pr}_2^*\omega_1$ is a nonzero section of $\omega_{S \times S}$: at the generic point it is $a(s_1, s_2)\,a(s'_1, s'_2)\,ds_1 \wedge ds_2 \wedge ds'_1 \wedge ds'_2$ for local coordinates $s, s'$ on the two factors and a nonzero function $a$. Lemma 11.61.3 with $r = 1$ shows that $E'(b_*^{1/p})$ is not ruled.

Part 5. If such a ruling existed, Lemma 11.61.1, part 3, would make $E'(b_*^{1/p})$ ruled, against part 4. The cited corollaries need a one-term element over a ruling of $E'$.

Part 6. We apply Theorem 11.53.5 with $F = F'_1$, $z = (x_2, x_3)$, $m = 3$, and the preparation $f_*$. It lies in $k[x_2, x_3] \subseteq A[z]$, and its coefficients $f_e$ lie in $k^\times$, so any index $i \ge i_0$ of Lemma 11.53.4 works. Since $f_e \in k \subseteq F^p$, the set $N^+$ is the set of the exponents $e$ of $f_*$ with $e \notin p\mathbb{N}^2$. For such $e$ the coefficient ideal is $I_e(f_e) = J_{D_F}(f_e) + f_eR_F = R_F$, so $\kappa_e = 0$ and $V(e) = e_1\gamma_2 + e_2\gamma_3$. Now $(x_2^{p^2} - x_2)^{p-1} = \sum_{r=0}^{p-1}\binom{p-1}{r}(-1)^{p-1-r}x_2^{(p^2-1)r + p - 1}$, so each exponent of $f_*$ has the form $((p^2 - 1)r + p - 1, j)$ with $0 \le r \le p - 1$ and $j \in \{1, p\}$. The exponent $(p - 1, 1)$ lies in $N^+$, and each other element of $N^+$ is at least $(p - 1, 1)$ in each coordinate. Since $\gamma_2, \gamma_3 > 0$, each other element has a larger value. So $T = \{(p - 1, 1)\}$, and Theorem 11.53.5, parts 3 and 2, give $\Lambda(f_*) \ne 0$, the step, and a good ring of $E'(f_*^{1/p}) = E'(b_*^{1/p})$. $\square$

The proof of part 6 does not see the tie line at all: $f_* = x_2^{p-1}x_3\,\varepsilon$ with $\varepsilon = (1 + x_3^{p-1})(1 - x_2^{p^2-1})^{p-1}$, a unit with the residue $1$, and the monomial $x_2^{p-1}x_3$ is not a $p$-th power. Part 5 shows that this unit cannot be moved into the base field of a ruling: no element of $E'^p(b_*) \setminus E'^p$ has the form $gy^j$ with $g \in K^\times$ for a ruling $E' = K(y)$.

**Corollary 11.61.5 (generators with a non-ruled extension).** Let $b \in E' \setminus E'^p$.

1. If $E'(b^{1/p})$ has a smooth proper model $X$ over $k$ with $H^0(X, \omega_X^{\otimes r}) \ne 0$ for some $r \ge 1$, then no ruling $E' = K(y)$ carries a one-term element of $E'^p(b)$.
2. Let $b \in k(x_2, x_3)$ with $b \notin k(x_2, x_3)^p$, and assume that the surface field $M_b = k(x_2, x_3, b^{1/p})$ has a smooth projective model $Y$ with $H^0(Y, \omega_Y^{\otimes r}) \ne 0$ for some $r \ge 1$. Then $b \notin E'^p$, $E'(b^{1/p}) \cong k(S \times Y)$, and part 1 applies with $X = S \times Y$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemmas 11.61.1 and 11.61.3 and the proof of Theorem 11.61.4, parts 3 and 4. It uses no claim.

*Proof.* Part 1 is Lemma 11.61.1, part 3, and Lemma 11.61.3. Part 2. The forms $dx_2, dx_3$ are part of a basis of $\Omega_{E'}$, and $db$ is a nonzero combination of them, so $b \notin E'^p$. The proof of Theorem 11.61.4, part 4, with $M_b$ in place of $M$, shows that $E'(b^{1/p})$ is the fraction field of $F'_1 \otimes_kM_b$, which is $k(S \times Y)$. If $\omega_1 \in H^0(S, \omega_S)$ and $\eta \in H^0(Y, \omega_Y^{\otimes r})$ are not $0$, then $\mathrm{pr}_1^*\omega_1^{\otimes r} \otimes \mathrm{pr}_2^*\eta$ is a nonzero section of $\omega_{S \times Y}^{\otimes r}$. $\square$

Corollary 11.61.5 does not exclude towers. Let $E_1 = K(y) \subseteq E'$ with $[E' : E_1]$ finite and separable, and let $f_0 = gy^j$ with $g \in K^\times$, $f_0 \in E'^p(b)$ and $f_0 \notin E'^p$. Then $f_0 \notin E_1^p$, the field $E_1(f_0^{1/p})$ is ruled by Lemma 11.61.1, part 3, and $E'(b^{1/p}) = E'(f_0^{1/p})$ is a finite separable extension of it, and such an extension of a ruled field can carry regular pluricanonical forms. So the routes of Theorems 11.56.3, 11.58.4 and 11.59.8 stay open for these generators. Corollary 11.61.5 also does not give an obstructed step: Theorem 11.61.4, part 6, shows that a generator with no ruling can still give an unobstructed step.

The surface $S$ is not rational, since $p_g(S) \ge 1$, but it is unirational: Exercise 3 shows that $F'_1(V^{1/p})$ is purely transcendental over $k$. So $E'(b_*^{1/p}) \cong k(S \times S)$ is unirational, and an argument that a field is not unirational cannot replace Lemma 11.61.3 here.

### The least terms of the generators $U + \Phi^pV$

Corollary 11.53.6 asks that no two points of the whole support of a generator differ by a vector of $\ell$. Theorem 11.53.5, part 3, only asks that the set $T$ of the terms of least value has one element. For the generators $U + \Phi^pV$ this weaker condition is easy to control.

In this subsection the letter $S$ denotes a finite set $S \subseteq \mathbb{Z}^2$ of exponents, not the Hermitian surface. Let $a_s \in F_1'^\times$ for $s \in S$, and put $\Phi = \sum_{s \in S}a_sz^s$ and $b_\Phi = U + \Phi^pV$. Put $S' = S \setminus \{0\}$ and assume $S' \ne \emptyset$. Let $a_0 = 0$ if $0 \notin S$. Put
$$\mu = \min_{s \in S'}\nu(a_sz^s), \qquad S_{\min} = \{s \in S' : \nu(a_sz^s) = \mu\}.$$
Since $\Phi^p = \sum_sa_s^pz^{ps}$ in characteristic $p$, we have $b_\Phi = (U + a_0^pV) + \sum_{s \in S'}a_s^pV\,z^{ps}$. A *standard preparation* of $b_\Phi$ is $f = h^pz^{pM}b_\Phi$ with $h \in A \setminus \{0\}$ and $M \in \mathbb{N}^2$ such that $M + s \in \mathbb{N}^2$ for each $s \in S$ and the coefficients $h^p(U + a_0^pV)$ and $h^pa_s^pV$ lie in $A$, together with the following data. Put $G = U + a_0^pV$. For each $g \in \{h, G, V\} \cup \{a_s : s \in S\}$ choose $n_g, d_g \in A \setminus \{0\}$ with $g = n_g/d_g$, and choose an index $i \ge i_0$ of Lemma 11.53.4 for the coefficients of $f$ and the elements $n_g$, $d_g$ and $n_gd_g^{p-1}$. Here $A$ is the affine model of Section 11.53, and $R_F = R_i$ has the parameters $u = (u_1, u_2)$ and $D_F = \{u_1, u_2\}$. Standard preparations exist, since $F'_1$ is the fraction field of $A$. On $R_F$, Lemma 11.53.4, part 2, gives $h = \varepsilon_hu^{\alpha_h}$ and $a_s = \varepsilon_su^{\alpha_s}$ with units $\varepsilon_h, \varepsilon_s$ of $R_F$ and $\alpha_h, \alpha_s \in \mathbb{Z}^2$. For $g \in \{G, V\}$ let $J_{D_F}(g)$ be the $R_F$-submodule of $F'_1$ generated by $\delta_1g$ and $\delta_2g$, where $\delta_j = u_j\partial_{u_j}$. Since $g = d_g^{-p}(n_gd_g^{p-1})$, $\delta_j(d_g^{-p}x) = d_g^{-p}\delta_jx$, and $n_gd_g^{p-1} \notin F'^p_1$ (because $dG \ne 0$ and $dV \ne 0$), Lemma 11.53.4, parts 2 and 3, give $J_{D_F}(g) = u^{\kappa_g}R_F$ for some $\kappa_g \in \mathbb{Z}^2$. Put
$$\delta = \nu(u^{\kappa_G}) - \nu(u^{\kappa_V}) \in \Gamma_{F'_1}, \qquad \omega_G = \overline{(\delta_1G, \delta_2G)/u^{\kappa_G}}, \qquad \omega_V = \overline{(\delta_1V, \delta_2V)/u^{\kappa_V}},$$
where the bar is the residue in $k^2$. The vectors $\omega_G$ and $\omega_V$ are not $0$, because the components of $(\delta_1G, \delta_2G)$ generate $u^{\kappa_G}R_F$, and in the same way for $V$.

**Theorem 11.61.6 (the least terms of $U + \Phi^pV$).** In this notation let $f$ be a standard preparation of $b_\Phi$.

1. $b_\Phi \notin E'^p$. Two distinct elements of $S_{\min}$ differ by a vector of $\ell$.
2. The set $T$ of Theorem 11.53.5 lies in $\{pM\} \cup (pM + pS_{\min})$. The value of $pM$ is $V(pM) = V(pM + ps) + \delta - p\mu$ for each $s \in S_{\min}$.
3. Let $S_{\min} = \{s^*\}$. If $s^* \notin \ell$, or if $p\mu \ne \delta$, then $T$ has one element, $\Lambda(f) \ne 0$, the step $E'(b_\Phi^{1/p})/E'$ is unobstructed, and $E'(b_\Phi^{1/p})$ has a good ring. This holds for all values $\gamma_1, \gamma_2, \gamma_3, \tau$ with these properties, whether condition (D) of Theorem 11.59.9 holds or not.
4. In general, take $e^* \in T$ and write $c_e - c_{e^*} = n_er_0$ for $e \in T$ as in Theorem 11.53.5. Then
$$\Lambda(f) = \bar\varepsilon_h^p\Big(\chi\,c_\zeta^{n_{pM}}\,\omega_G + \sum_{s \in S_{\min},\ pM + ps \in T}\bar\varepsilon_s^p\,c_\zeta^{n_{pM + ps}}\,\omega_V\Big),$$
read in the first two coordinates of $k^{m+1}$, with the last two coordinates $0$, where $\chi = 1$ if $pM \in T$ and $\chi = 0$ otherwise. So if $\Lambda(f) = 0$ and $pM \in T$, then $\omega_G$ and $\omega_V$ are proportional, and the ratio is fixed by $c_\zeta$. If $pM \notin T$, then $\Lambda(f) = \bar\varepsilon_h^pP(c_\zeta)\,\omega_V$ with $P(X) = \sum\bar\varepsilon_s^pX^{n_{pM + ps}}$, and each exponent $n_{pM + ps}$ is divisible by $p$, so $P = Q^p$ for a Laurent polynomial $Q$.

This statement is not in Lean. Unobstructed steps are `Singularity.T7UnobstructedStep.IsUnobstructedStep`, good rings are `Singularity.IsGoodRing`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.53.5, parts 1 to 3, and so Lemma 11.53.4, Lemma 11.49.1 and Theorem 11.35.3, which uses Theorem 4.4.16 from [Tem13], and Lemma 11.53.1, which uses Theorem 11.51.5 with the cited input [Kuh10c, Theorem 1.6, Part A]. It uses no claim.

*Proof.* Part 1. Since $d(\Phi^p) = 0$, $db_\Phi = dU + \Phi^p\,dV \ne 0$. If $s, s' \in S_{\min}$, then $(s - s') \cdot (\gamma_2, \gamma_3) = \nu(a_{s'}) - \nu(a_s) \in \Gamma_{F'_1} \subseteq Q_1$, so $s - s' \in \ell$.

Part 2. The exponents of $f$ are $pM$, with the coefficient $f_{pM} = h^pG$, and $pM + ps$ for $s \in S'$, with the coefficient $h^pa_s^pV$. They are pairwise distinct and lie in $p\mathbb{N}^2$. The coefficients are not in $F^p$, because $dG = dU + a_0^p\,dV \ne 0$ and $dV \ne 0$ in $\Omega_{F'_1}$. So $N^+$ is the set of all exponents of $f$. For $e \in p\mathbb{N}^2$ the coefficient ideal is $I_e(f_e) = J_{D_F}(f_e)$, and $J_{D_F}(c^pg) = c^pJ_{D_F}(g)$ for $c, g \in F_1'^\times$, because $\delta_j(c^pg) = c^p\delta_jg$. So $I_{pM} = u^{p\alpha_h + \kappa_G}R_F$ and $I_{pM + ps} = u^{p\alpha_h + p\alpha_s + \kappa_V}R_F$, and
$$V(pM) = p\nu(h) + \nu(u^{\kappa_G}) + w(pM), \qquad V(pM + ps) = p\nu(h) + \nu(u^{\kappa_V}) + w(pM) + p\,\nu(a_sz^s),$$
where $w(e) = e_1\gamma_2 + e_2\gamma_3$. For $s \in S' \setminus S_{\min}$ and $s^* \in S_{\min}$ we get $V(pM + ps) - V(pM + ps^*) = p(\nu(a_sz^s) - \mu) > 0$, so $pM + ps \notin T$. The formula for $V(pM)$ follows.

Part 3. By part 2, $T \subseteq \{pM, pM + ps^*\}$. If $T$ had two elements, then by Theorem 11.53.5, part 1, their difference $ps^*$ would lie in $\mathbb{Z}r_z \subseteq \ell$, so $s^* \in \ell$, and by part 2 their values would agree, so $\delta = p\mu$. Under the hypothesis this does not happen, so $T$ has one element. Theorem 11.53.5, parts 3 and 2, give the rest. Condition (D) is not used.

Part 4. For $e \in p\mathbb{N}^2$ the vector $v_e$ of the proof of Proposition 11.49.3 is $(\delta_1f_e, \delta_2f_e, 0, 0)$, because $e_jf_e = 0$ in characteristic $p$. For $e = pM$ it is $\varepsilon_h^pu^{p\alpha_h}(\delta_1G, \delta_2G, 0, 0)$, and $u^{\kappa_{pM}} = u^{p\alpha_h + \kappa_G}$, so $\bar w_{pM} = \bar\varepsilon_h^p(\omega_G, 0, 0)$. For $e = pM + ps$ in the same way $u^{\kappa_e} = u^{p\alpha_h + p\alpha_s + \kappa_V}$ and $\bar w_e = \bar\varepsilon_h^p\bar\varepsilon_s^p(\omega_V, 0, 0)$. The definition of $\Lambda(f)$ gives the formula. If $pM \notin T$, the elements of $T$ are of the form $pM + ps$, and for two of them $c_e - c_{e'} = (p(\alpha_s - \alpha_{s'}), p(s - s')) \in p\mathbb{Z}^4$. Since $c_e - c_{e'} = (n_e - n_{e'})r_0$ and $r_0$ is primitive, $p$ divides $n_e - n_{e'}$. With $n_{e^*} = 0$ this gives $p \mid n_e$ for each $e \in T$, and $P = Q^p$ with $Q = \sum\bar\varepsilon_sX^{n_e/p}$. $\square$

We use part 4 only to describe the exceptional cases.

**Corollary 11.61.7 (the element $b_5$).** Let $\gamma_2 > \gamma_3$, $\Phi_2 = x_3(x_2^{p-1} + x_3^{p-1})$ and $b_5 = U + \Phi_2^pV$. Let $f$ be a standard preparation of $b_5$, and let $\delta$, $\omega_U$, $\omega_V$ be as above, with $G = U$.

1. $S_{\min} = \{(0, p)\}$ and $\mu = p\gamma_3$.
2. If $\ell \ne \mathbb{Q}(0, 1)$, the step $E'(b_5^{1/p})/E'$ is unobstructed, and $E'(b_5^{1/p})$ has a good ring. This holds on the lines $\mathbb{Q}(p - 1, 1)$ and $\mathbb{Q}(1, -1)$ for all values, with no lattice condition.
3. Let $\ell = \mathbb{Q}(0, 1)$. If $p^2\gamma_3 \ne \delta$, the step is unobstructed. If $p^2\gamma_3 = \delta$, then $T = \{pM, pM + (0, p^2)\}$, and the step is unobstructed unless $\omega_U + c_\zeta^n\omega_V = 0$, where $n = n_{pM + (0, p^2)} - n_{pM}$.
4. So Problem 11.60.8, part 1, has a positive answer on $\mathbb{Q}(p - 1, 1)$ and $\mathbb{Q}(1, -1)$, and on $\mathbb{Q}(0, 1)$ except when $p^2\gamma_3 = \delta$ and $\omega_U + c_\zeta^n\omega_V = 0$ for each standard preparation.

This statement is not in Lean. Unobstructed steps are `Singularity.T7UnobstructedStep.IsUnobstructedStep`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.61.6 and its inputs. It uses no claim.

*Proof.* Part 1. Here $S = S' = \{(0, p), (p - 1, 1)\}$ with $a_s = 1$, and $\nu(z^{(p-1, 1)}) - \nu(z^{(0, p)}) = (p - 1)(\gamma_2 - \gamma_3) > 0$. Part 2. The vector $(0, p)$ lies on $\ell$ only if $\ell = \mathbb{Q}(0, 1)$. So Theorem 11.61.6, part 3, applies. Part 3. If $p^2\gamma_3 = p\mu \ne \delta$, Theorem 11.61.6, part 3, applies. Otherwise both elements are in $T$ by part 2 of that theorem, and part 4 with $a_s = 1$, so $\varepsilon_s = 1$ and $\alpha_s = 0$, gives $\Lambda(f) = \bar\varepsilon_h^pc_\zeta^{n_{pM}}(\omega_U + c_\zeta^n\omega_V)$ in the first two coordinates. Part 4 sums up parts 2 and 3. $\square$

Compare Proposition 11.60.7, part 2. On $\mathbb{Q}(0, 1)$ it needs $p^2\gamma_3 \notin \Gamma_{F'_1}$, and on $\mathbb{Q}(p - 1, 1)$ it needs $p((p - 1)\gamma_2 + \gamma_3) \notin \Gamma_{F'_1}$. Corollary 11.61.7 needs nothing on $\mathbb{Q}(p - 1, 1)$ and $\mathbb{Q}(1, -1)$, and on $\mathbb{Q}(0, 1)$ it needs only $p^2\gamma_3 \ne \delta$ for the value $\delta \in \Gamma_{F'_1}$ of one standard preparation, or, if they are equal, the failure of one relation of residues. The reason is the choice of the chart. Over $K = F'_1(x_2/x_3)$ the two monomials $x_3^{p^2}$ and $x_2^{p(p-1)}x_3^p$ of $\Phi_2^p$ lie in one coefficient, and the terms $U$ and $\eta_0^pVy^{p^2}$ can tie whenever $p^2\gamma_3 \in \Gamma_K$. Over $F'_1$ with the variables $x_2, x_3$ the third term $Vx_2^{p(p-1)}x_3^p$ never has the least value, and the term $U$ ties with $Vx_3^{p^2}$ only on $\mathbb{Q}(0, 1)$ and only at one value.

**Example 11.61.8 (Problem 11.60.8, part 3, and the element $b_3$).** 

1. The polynomial $\Phi_2$ fails condition (D) when $\gamma_2 > \gamma_3$ (Example 11.59.11, part 2), and it is not of width one, because $E'$ is not rational over $F'_1(\Phi_2)$ (Proposition 11.60.6, part 1). So Corollary 11.61.7 answers the second question of Problem 11.60.8, part 3, for the generator $b_5$, except in the case of part 3 of that corollary. For each Laurent polynomial $\Phi$ with a unique least term outside $\ell$, Theorem 11.61.6 gives the step for the generator $U + \Phi^pV$, also when $\Phi$ fails condition (D) and is not of width one. It does not treat the other generators in $F'_1(\Phi)$.
2. Let $p \ge 5$ and $b_3 = U + (x_2^3 + x_3^3)^pV$. Then $S' = \{(3, 0), (0, 3)\}$. If $\gamma_2 < \gamma_3$, then $S_{\min} = \{(3, 0)\}$, and Theorem 11.61.6, part 3, gives the step unless $\ell = \mathbb{Q}(1, 0)$, for example on $\mathbb{Q}(0, 1)$ and $\mathbb{Q}(1, -1)$. This recovers part of Theorem 11.56.4, part 3, without a Kummer subfield. If $\gamma_2 > \gamma_3$, then $S_{\min} = \{(0, 3)\}$, and the step is unobstructed unless $\ell = \mathbb{Q}(0, 1)$. The case $\gamma_2 = \gamma_3$ does not occur, because $\gamma_1, \gamma_2, \gamma_3$ are linearly independent over $\mathbb{Q}$. So $S_{\min}$ always has one element here.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.61.6, Corollary 11.61.7, Example 11.59.11 and Proposition 11.60.6. It uses no claim.

*Verification.* Part 1 is a summary of the cited statements. Part 2. We have $\nu(x_2^3) - \nu(x_3^3) = 3(\gamma_2 - \gamma_3)$. If $\gamma_2 < \gamma_3$, the least term is $x_2^3$, and $(3, 0) \in \ell$ if and only if $\ell = \mathbb{Q}(1, 0)$. If $\gamma_2 > \gamma_3$, the least term is $x_3^3$, and $(0, 3) \in \ell$ if and only if $\ell = \mathbb{Q}(0, 1)$. In both cases Theorem 11.61.6, part 3, applies. The values $\gamma_2$ and $\gamma_3$ are not equal, because they are linearly independent over $\mathbb{Q}$ by the Setting of Section 11.53. $\square$

### The open problem

**Problem 11.61.9 (the exceptional tie of $b_5$, and rulings of the extension).** Let $E'$, $F'_1$ and $\ell$ be as in Lemma 11.53.1.

1. Let $\gamma_2 > \gamma_3$, let $\ell = \mathbb{Q}(0, 1)$, and let $b_5 = U + \Phi_2^pV$. Assume that for each standard preparation $f$ of $b_5$ we have $p^2\gamma_3 = \delta$ and $\omega_U + c_\zeta^n\omega_V = 0$ in the notation of Corollary 11.61.7. Is the step $E'(b_5^{1/p})/E'$ unobstructed? Does this case occur for the valuations that Theorem 11.51.5 builds from [Kuh10c]?
2. Let $b \in E' \setminus E'^p$, and assume that $E'(b^{1/p})$ is ruled. Is there a ruling of $E'$ that carries a one-term element of $E'^p(b)$? That is, is the necessary condition of Proposition 11.61.2 also sufficient?
3. Let $b \in E' \setminus E'^p$ be such that $E'(b^{1/p})$ has a smooth proper model with a nonzero regular pluricanonical form. Is the step $E'(b^{1/p})/E'$ unobstructed? Is there such a $b$ for which each preparation over $F'_1$ in the sense of Theorem 11.53.5 and each preparation over an Abhyankar subfield in the sense of Theorem 11.54.3 has the leading vector $0$?

Status: open. This statement is not in Lean. The obstructed step is the Prop `Singularity.PropertyMObstructedStep`, which Lean proves (`Singularity.T7OpenProblems.propertyMObstructedStep_holds`). Part 1 is the smallest open case that this section leaves: it is one explicit generator, on one line, at one value, with one relation of residues. A negative answer to any part does not give an obstructed step, because a vanishing leading vector, or a missing ruling, is not an obstruction (Example 11.53.8 and Theorem 11.61.4, part 6). Problem 11.51.13, part 1, stays open.

### Exercises

1. Prove the identity (11.61.1) from $W^p + W = U^pV + UV^p$. Check that $W = \theta x_2^p - x_3$ satisfies $W^p + W = \theta^px_2 + \theta x_2^p$ when $\theta^p = b_*$.
2. Show that $S$ is smooth, and compute $\dim_kH^0(S, \omega_S)$ for $p = 3, 5, 7$. For $p = 3$, show that $\omega_S \cong \mathcal{O}_S$.
3. Let $v = V^{1/p}$ and $Z = W - Uv$. Show that $U(v^{p^2} - v) = Z^p + Z$, and conclude that $F'_1(v) = k(v, Z)$ is purely transcendental over $k$. Explain why this does not contradict Theorem 11.61.4, part 3.
4. In Lemma 11.61.1, part 2, let $p = 3$ and $j = 2$. Find $s$, $n$ and $h$, and show directly that $K(h) = K(y)$.
5. Let $\gamma_2 < \gamma_3$, $p \ge 5$ and $\ell = \mathbb{Q}(1, -1)$. Use Theorem 11.61.6 to show that the step for $b_3 = U + (x_2^3 + x_3^3)^pV$ is unobstructed. Which pairs of points of the support of $b_3$ differ by a vector of $\ell$, and why does this not matter?

### What this section does not prove

- It does not answer Problem 11.51.13, part 1, or Problem 11.53.10, part 1. It shows that the ruling route of Corollaries 11.54.4 and 11.60.2 cannot answer them alone (Theorem 11.61.4, part 5).
- It answers the ruling question of Problem 11.60.8, part 2, in the negative for $b_*$ and for the generators of Corollary 11.61.5. It does not decide the question for the generators whose extension $E'(b^{1/p})$ is ruled (Problem 11.61.9, part 2).
- It does not exclude towers over a subfield $K(y)$ of finite index for the generators of Corollary 11.61.5.
- It answers Problem 11.60.8, part 1, except in the exceptional case of Corollary 11.61.7, part 3, which is Problem 11.61.9, part 1. It does not compute the value $\delta$ or the residues $\omega_U$, $\omega_V$, because the valuation comes from [Kuh10c] and is not explicit.
- For Problem 11.60.8, part 3, it treats only the generators $U + \Phi^pV$ for which Theorem 11.61.6, part 3, applies, and it does not decide whether $E'$ is rational over $F'_1(\Phi)$. It does not answer the questions (a) to (c) of Problem 11.60.8, part 1.
- It does not find an obstructed step, and it does not solve Problem 11.29.17 or Problem 11.44.10, part 1.
- It gives no new case of local uniformization, of the property M or of Target T7. Theorem 7.14.1, part 1, gives them for the wild fields of the Setting, as a result of this project that no outside expert has read.
- It does not prove Lemma 11.53.1, Lemma 11.53.4, Theorem 11.53.5, Theorem 11.51.5 or Theorem 11.35.3, which it uses, or the cited results [Har, Chapter II, Theorem 4.7, Example 8.20.3 and Exercise 8.3, Chapter III, Theorem 5.1], [Kuh10c, Theorem 1.6] and Theorem 4.4.16 from [Tem13].

### Status

- Lemma 11.61.1, Proposition 11.61.2, Lemma 11.61.3, Theorem 11.61.4, Corollary 11.61.5, Theorem 11.61.6, Corollary 11.61.7 and Example 11.61.8 are results of this project and use no claim. Lemmas 11.61.1 and 11.61.3, Proposition 11.61.2, Corollary 11.61.5 and parts 1 to 5 of Theorem 11.61.4 rest only on [Mat, Section 26], [Har] and [Stacks]. Theorem 11.61.4, part 6, Theorem 11.61.6, Corollary 11.61.7 and Example 11.61.8 rest on Theorem 11.53.5, so on Lemma 11.53.4 with input from [Abh56], on Lemma 11.49.1 with [Ful93, Section 2.6], on Theorem 11.35.3, which uses Theorem 4.4.16 from [Tem13], and on Lemma 11.53.1, which uses Theorem 11.51.5 with the cited input [Kuh10c, Theorem 1.6, Part A]. Result of this project, not in a journal. No outside referee has read this proof.
- Problem 11.60.8, part 2, is answered in the negative. The main question of part 1 is answered in the positive except in one case, and its questions (a) to (c) are not answered. The second question of part 3 is answered in part: for the generators $U + \Phi^pV$ with a unique least term $s^*$ outside $\ell$, or on $\ell$ with $p\mu \ne \delta$. The first question of part 3 and the other generators in $F'_1(\Phi)$ stay open. Problem 11.61.9 states what stays open. Problems 11.51.13, part 1, 11.53.10, part 1, 11.54.9, part 2, and 11.59.12, part 4, stay open. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17).
- Novelty. The link between one-term elements and ruled extensions, the use of pluricanonical forms against rulings, the generator $b_*$ with $E'(b_*^{1/p}) \cong k(S \times S)$, and the rule of the least terms for $U + \Phi^pV$ are new in this handbook. They are about the method.
- For $p = 3, 5, 7$: the identity (11.61.1) modulo the relation of $F'_1$, the identity for $W = \theta x_2^p - x_3$, the partial derivatives of the Hermitian form, its degree and its affine chart, the dimension $\binom{p}{3}$ of the forms of degree $p - 3$, the form $df_*$, the support of $f_*$ and its least element $(p - 1, 1)$, the unit $\varepsilon$ with the residue $1$, the parametrization of Exercise 3, the support of $\Phi_2^p$, the Frobenius identity for random Laurent polynomials, and the identities of Lemma 11.61.1, part 2, for $|j| \le 2p$; the order at infinity in the proof of Lemma 11.61.3; for $p = 3, 5, 7, 11$ the values of the three terms of $b_5$ and the three lines of the differences of its support; and, on 300 random data with weights in $\mathbb{Q} + \mathbb{Q}\sqrt2 + \mathbb{Q}\sqrt3$, the bookkeeping of Theorem 11.61.6, parts 1 to 3 (ties only along $\ell$, $T \subseteq \{pM\} \cup (pM + pS_{\min})$, and $|T| = 1$ under the hypotheses of part 3), were checked by a computer with sympy. A second set of checks is independent of the first: for $p = 3, 5, 7$ the resultant in $W$ of the Hermitian relation and $X_1 - (UV^p - W)$, which gives the equation of $F'_1$ over $k(V, X_1)$ and its image under the map of Theorem 11.61.4, part 2; the Euler relation of the Hermitian form; the $2p$ exponents of $f_*$, of which only $((p - 1)p^2, p)$ lies in $p\mathbb{N}^2$, with coefficients that are not $0$ modulo $p$; the dimensions $h^0(S, \omega_S^{\otimes r})$ for $r \le 3$ by a count of standard monomials; and Noether's formula $12\chi(\mathcal{O}_S) = K_S^2 + c_2(S)$ with $\chi(\mathcal{O}_S) = 1 + \binom{p}{3}$. For $p = 3, 5$ a Gröbner basis shows on each affine chart that $G$ and its partial derivatives have no common zero. On $400$ random data, the divisibility $p \mid n_e$ of Theorem 11.61.6, part 4, was checked, and the numbers of Exercises 2, 4 and 5 and of Example 11.61.8 were checked. In all 1658 assertions, with no failure. The script is `rulings_check.py`. These checks are part of this project. They are not an outside referee.
- Nothing in this section is in Lean. Good rings are `Singularity.IsGoodRing`, unobstructed steps are `Singularity.T7UnobstructedStep.IsUnobstructedStep`, the log Jacobian ideal is `Singularity.derivationIdeal`, and the obstructed step is the Prop `Singularity.PropertyMObstructedStep`, which Lean proves (`Singularity.T7OpenProblems.propertyMObstructedStep_holds`).

### Notes and references

- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter II, Theorem 4.7 (valuative criterion of properness), Example 8.20.3 (the canonical sheaf of a hypersurface) and Exercise 8.3 (differentials of a product), and Chapter III, Theorem 5.1 (cohomology of projective space), in Lemma 11.61.3 and Theorem 11.61.4.
- [Stacks] The Stacks project authors, The Stacks project. Used: the chapter on varieties, for the product of two varieties over an algebraically closed field, in Theorem 11.61.4, part 4.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26, differentials in characteristic $p$, throughout.
- [Abh56] S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through Lemma 11.53.4, in Theorem 11.53.5.
- [Ful93] W. Fulton, Introduction to Toric Varieties, Princeton University Press, 1993. Used: Section 2.6, through Lemma 11.49.1.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 4.4.16, through Theorem 11.35.3.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846, arXiv math/0304159. Mentioned: the Abhyankar charts of Section 11.54, which Corollary 11.61.5 excludes for one-term elements.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Mentioned: through Lemma 11.54.1, in the routes of Section 11.54 that Corollary 11.61.5 excludes.
- [Kuh10c] F.-V. Kuhlmann, Value groups, residue fields and bad places of rational function fields, Trans. Amer. Math. Soc. 356 (2004), arXiv 1003.5685. Used: Theorem 1.6, Part A, through Theorem 11.51.5, for the field $E'$.
- The generator $b_*$ copies the purely inseparable presentation of the Hermitian surface field over the rational field $k(V, x_1)$ into the variables $x_2, x_3$. The device is classical for Zariski surfaces, that is, surfaces whose function field becomes rational after a purely inseparable extension of degree $p$. The Hermitian surface is unirational and has a positive geometric genus for $p \ge 3$, and these two facts together make it a test case for the difference between ruled and unirational fields.
