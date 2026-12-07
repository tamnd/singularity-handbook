---
title: "The descent along the move of a dependent step"
nodes: [SG0000001E]
sources: [Kuh10b, KR23, Tem13, Mat, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The descent along the move of a dependent step

Part 1 of Question 14.26.18 asks about a dependent step of the degree $p$. Section 14.29 moves such a step to the field $F^\natural = F(\eta)$, where $\eta^p = c$ for an element $c$ of the base $E$, and $\eta$ is a limit of each pseudo Cauchy sequence of the step (Proposition 14.29.6). If $\eta \in F$, the move stays inside $F$. Otherwise $F^\natural/F$ is purely inseparable of degree $p$, and $F^\natural \cap h(F) = F$. Then local uniformization on $F^\natural$ gives local uniformization on $F$ only through a descent along $F^\natural/F$. This section studies this descent. We compare it with the inseparable descent $\mathrm{D}^{\mathrm{ins}}$ of Sections 14.10 and 14.12, we find the right models, and we place it among the targets of Chapter 11. We find the following.

1. The descent is no instance of $\mathrm{D}^{\mathrm{ins}}_4$, $\mathrm{D}^{\mathrm{Gal}}_4$ or $\mathrm{D}^{\mathrm{c}}_4$. The element $c$ is transcendental over $k$, and $k$ is the only field between $k$ and $F$ on which $\nu$ is trivial (Lemma 14.30.2). So no ground field over which $\nu$ is a valuation can absorb the move. Over the ground field $k(c)$ the move is a constant field extension, but $\nu$ is not trivial on $k(c)$.
2. The algebra of Sections 14.10 and 14.12 transfers. We have $F^{\natural p} = F^p(c) \subseteq F$, and the $F$-derivations of $F^\natural$ form a line spanned by the derivation $\partial$ with $\partial(\eta) = 1$. So the ring of constants of a model and the descent at one model work as before (Lemma 14.30.3).
3. The right models are the models $A[\eta]$. Let $A'$ be a model of $F^\natural/k$ that contains $\eta$, with the local rings $R_0 \subseteq R'$ at the center. Then $R' = R_0[\eta]$ if and only if $\partial(R') \subseteq R'$. If $R'$ is regular, this holds if and only if $R_0$ is regular and $c - a^p$ is a regular parameter of $R_0$, where $a \in k$ is the residue of $\eta$ (Theorem 14.30.4). The proof is the $p$-th root test, Lemma 14.20.12.
4. At a fixed finite set $Z$ the descent holds in a strong form exactly when a stable model exists. There is a uniformizing model of $\nu$ for $Z$ with a regular parameter in $F^p(c) \setminus F^p$ if and only if there is a uniformizing model of the extension of $\nu$ to $F^\natural$ for $Z$ on which some $F$-derivation is defined and takes the value $1$ (Theorem 14.30.5). Equivalently, $F^\natural = F(x^{1/p})$ for a regular parameter $x$ of a uniformizing model for $Z$.
5. The step $F^\natural/F$ is immediate, or ramified with a dense value group. So it is of the singular type of Theorem 14.12.13: no vector field of the step is defined and nonsingular on the whole valuation ring (Proposition 14.30.6).
6. The Frobenius map identifies $F^\natural$ with the field $F^p(c)$, and $F^p \subsetneq F^p(c) \subsetneq F \subsetneq F^\natural \subsetneq F^{1/p}$ with the degrees $p$, $p^3$, $p$ and $p^3$ (Proposition 14.30.7). So the descent along $F^\natural/F$ follows from three instances of Target T7$^{\mathrm{rc}}$ in the cell 5 (Theorem 14.30.8).
7. The descent along an arbitrary purely inseparable extension of degree $p$, for all pairs of the cell 5 of $\mathcal{C}(4, k)$, is equivalent to local uniformization for all these pairs (Theorem 14.30.9). So a proof of the dependent descent must use the special data of the move.
8. An example in transcendence degree 2 shows that a stable model can exist when the step is of singular type, and that a uniformizing model that contains $\eta$ need not be stable (Example 14.30.10).

So the answer is the following. The descent along $F^\natural/F$ is a new descent. It lies outside $\mathrm{D}^{\mathrm{ins}}$, $\mathrm{D}^{\mathrm{c}}$ and HD, it is of singular type, and at a fixed finite set it reduces to the existence of a stable model, or of a regular parameter in $F^p(c) \setminus F^p$. We cannot decide whether such a parameter exists, and part 1 of Question 14.26.18 stays open. No case of kernel K3 is proved.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$. We keep the setting of Section 14.29. Let $(F, \nu) \in \mathcal{K}_3(k)$ with the value group $\Gamma$, the valuation ring $\mathcal{O} = \mathcal{O}_\nu$ and the maximal ideal $\mathfrak{m} = \mathfrak{m}_\nu$. Let $(E, t)$ be a dependent step of the degree $p$, let $\lambda = \sup\nu(t - E)$, let $c \in E$ with $\nu(t^p - c) \ge p\lambda$, let $\eta^p = c$, and put $F^\natural = F(\eta)$, as in Proposition 14.29.6. We assume $\eta \notin F$ throughout. Then $[F^\natural : F] = p$, and $1, \eta, \dots, \eta^{p-1}$ is a basis of $F^\natural$ over $F$ (Proposition 14.29.6, part 3).

The valuation $\nu$ has exactly one extension $\nu^\natural$ to $F^\natural$, namely $\nu^\natural(z) = \nu(z^p)/p$, because $z^p \in F$ for each $z \in F^\natural$. We write $\mathcal{O}^\natural$ and $\mathfrak{m}^\natural$ for its valuation ring and its maximal ideal, and $\Gamma^\natural$ for its value group. Its residue field is $k$ (Proposition 14.29.6, part 3). A *model of $F^\natural/k$* is a finitely generated $k$-algebra $A'$ with $\operatorname{Frac} A' = F^\natural$ and $A' \subseteq \mathcal{O}^\natural$. For such a model we put $\mathfrak{q}' = \mathfrak{m}^\natural \cap A'$, $A = A' \cap F$, $\mathfrak{q} = \mathfrak{q}' \cap A$, $R' = A'_{\mathfrak{q}'}$ and $R_0 = A_{\mathfrak{q}}$, as in Lemma 14.10.9, and we write $\mathfrak{m}_0$ for the maximal ideal of $R_0$. Uniformizing models are taken over $k$, as in Section 14.5.

We use four properties of the extension.

- (P1) $F^{\natural p} = F^p(c) \subseteq F$. Indeed $F^\natural = F[\eta]$, so $F^{\natural p} = F^p[c]$, and this ring is a field because $c$ is algebraic over $F^p$.
- (P2) $c \notin F^p$. If $c = f^p$ with $f \in F$, then $(\eta - f)^p = 0$, and $\eta = f \in F$.
- (P3) There is exactly one derivation $\partial$ of $F^\natural$ with $\partial(F) = 0$ and $\partial(\eta) = 1$. Each derivation $G$ of $F^\natural$ with $G(F) = 0$ is $G = G(\eta)\partial$. Indeed $F^\natural = F[X]/(X^p - c)$, and the derivative of $X^p - c$ is $0$, so the map $\sum_i f_iX^i \mapsto \sum_i if_iX^{i-1}$ on $F[X]$ preserves the ideal $(X^p - c)$ and gives $\partial$. A derivation that kills $F$ is fixed by its value at $\eta$.
- (P4) The kernel of $\partial$ is $F$. The kernel is a subfield of $F^\natural$ that contains $F$ and not $\eta$, and $[F^\natural : F] = p$ is prime.

With $F^\natural$, $\partial$, (P3) and (P4) in place of $F'$, $D'$ and the properties 2 and 4 of the setting of Section 14.10, the facts (F1) and (F2) of Section 14.12 hold with the same proofs. (F1): if $G$ is a derivation of $F^\natural$ with $G(F) = 0$ and $G(x) = 1$ for some $x$, then $G^p = 0$. (F2): if $G$ is as in (F1), $B \subseteq F^\natural$ is a subring with $G(B) \subseteq B$, and $x \in B$, then $B$ is a free module over $B \cap F$ with the basis $1, x, \dots, x^{p-1}$.

**Definition 14.30.1 (the dependent descent).** Let $Z \subseteq \mathcal{O}$ be finite. $\mathrm{D}^\natural(Z)$ is the statement: if $\nu^\natural$ has a uniformizing model for $Z$, then $\nu$ has a uniformizing model for $Z$. $\mathrm{D}^\natural(F, \nu)$ is the statement that $\mathrm{D}^\natural(Z)$ holds for each finite $Z \subseteq \mathcal{O}$, for each dependent step and each choice of $c$ with $\eta \notin F$.

Status: a definition. If $\mathrm{D}^\natural(F, \nu)$ holds and $\nu^\natural$ has local uniformization on $F^\natural$, then $\nu$ has local uniformization on $F$. For a pair $(F, \nu) \in \mathcal{K}_3(k)$ on which $\nu$ has local uniformization, $\mathrm{D}^\natural(F, \nu)$ holds for a trivial reason. We know no other case. For the pair of Theorem 14.27.4 the strong form (Par) of Theorem 14.30.5 holds for each finite set (Theorem 14.31.6).

Lean: not in Lean.

### The comparison with the inseparable descent

**Lemma 14.30.2 (the move has no field of constants).**

1. Let $K$ be a field with $k \subseteq K \subseteq F$ on which $\nu$ is trivial. Then $K = k$.
2. The element $c$ is transcendental over $k$. For each algebraic extension $k_1$ of $k$ we have $F[k_1] = F \ne F^\natural$.
3. So the extension $F^\natural/F$ is no instance of $\mathrm{D}^{\mathrm{ins}}_4(p)$, $\mathrm{D}^{\mathrm{Gal}}_4(p)$ or $\mathrm{D}^{\mathrm{c}}_4(p)$ over a ground field $K$ with $k \subseteq K \subseteq F$ such that $\nu$ is a valuation of $F/K$.
4. Over the ground field $k(c)$, the field $F$ is a function field of transcendence degree 3, and $F^\natural = F[k(\eta)]$ with $[k(\eta) : k(c)] = p$. The valuation $\nu$ is not trivial on $k(c)$.

Status: elementary.

Lean: not in Lean.

*Proof.* (1) Let $z \in K$ with $z \ne 0$. Then $\nu(z) = 0$, and the residue of $z$ is an element $\bar z \in k$, because $\kappa_\nu = k$. The element $z - \bar z$ lies in $K$, and it is $0$ or it has a positive value. Since $\nu$ is trivial on $K$, it is $0$. So $z = \bar z \in k$.

(2) The field $k$ is perfect, so $k = k^p \subseteq F^p$. By (P2), $c \notin F^p$, so $c \notin k$. An element of $F$ that is algebraic over $k$ lies in $k$, because $k$ is algebraically closed. So $c$ is transcendental over $k$. For the same reason $k_1 = k$, and $F[k_1] = F$.

(3) In each of the three statements the valuation is trivial on the ground field, and the extension is $F[k_1]/F$ for a finite extension $k_1$ of the ground field. By part 1 the ground field is $k$, and by part 2 the extension is trivial. For $\mathrm{D}^{\mathrm{ins}}_4(p)$ there is not even an element $a \in k \setminus k^p$.

(4) By part 2, $\operatorname{trdeg}_{k(c)}F = 3$, and $F$ is finitely generated over $k(c)$. The polynomial $X^p - c$ is irreducible over $F$ (proof of Proposition 14.29.6, part 3), so it is irreducible over $k(c)$, and $F^\natural = F(\eta) = F[k(\eta)]$. If $\nu$ were trivial on $k(c)$, then part 1 would give $k(c) = k$. $\square$

So the move of a dependent step is the case $d = 0$ of Remark 14.10.18, part 2: no element of $\mathcal{O}_\nu$ can enter the ground field. The element $c$ would make the move a constant field extension, but $\nu$ is not trivial on $k(c)$.

**Lemma 14.30.3 (the transfer).** Lemma 14.10.9 and Proposition 14.10.10 hold for the extension $F^\natural/F$, with these changes: models over $k'$ become models of $F^\natural/k$, uniformizing models over $k'$ for $Z$ of $\nu'$ become uniformizing models for $Z$ of $\nu^\natural$, and $F'$, $\nu'$ and $D'$ become $F^\natural$, $\nu^\natural$ and $\partial$.

Status: elementary, given [Mat, Theorem 23.7 (i)] and [Mat, Theorem 23.1], as in Section 14.10.

Lean: not in Lean.

*Proof.* We go through the proofs of Section 14.10. Lemma 14.10.9, part 1, uses only $F'^p \subseteq F$, which is (P1). In part 2 let $A' = k[g_1, \dots, g_t]$ and $C = k[g_1^p, \dots, g_t^p] \subseteq A$. Each $g_i$ is a root of the monic polynomial $X^p - g_i^p$ over $C$, so $A'$ is a finite $C$-module, and the rest of the proof is unchanged. The element $\alpha$ is not needed here, because $A'$ is generated over $k$ itself. Parts 3, 4 and 5 use only part 1, part 2 and [Mat, Section 9]. Proposition 14.10.10, part 1, uses Lemma 14.10.9 and Lemma 14.10.7. Part 2 uses property 4 of the setting of Section 14.10 and the fact that the kernel of $D'$ is $F$, and these are (P3) and (P4). $\square$

### The models that contain $\eta$

The element $\eta$ plays the role of the element $\beta$ of Theorem 14.12.8. The difference is the residue of $\eta$: it lies in $k$, so the fibre of $R_0[\eta]$ over $\mathfrak{m}_0$ is never a field, and the regularity of $R_0[\eta]$ depends on the order of $c - a^p$.

**Theorem 14.30.4 (the models that contain $\eta$).** Let $A'$ be a model of $F^\natural/k$ with $\eta \in A'$, and let $A$, $R_0$, $\mathfrak{m}_0$ and $R'$ be as in the setting.

1. We have $c \in A$. The residue field of $R_0$ is $k$, and there is exactly one $a \in k$ with $c - a^p \in \mathfrak{m}_0$. The residue of $\eta$ is $a$.
2. $R' = R_0[\eta]$ if and only if $\partial(R') \subseteq R'$.
3. If $R_0$ is regular and $c - a^p \notin \mathfrak{m}_0^2$, then $R' = R_0[\eta]$, $R'$ is a free $R_0$-module with the basis $1, \eta, \dots, \eta^{p-1}$, and $R'$ is regular, with the maximal ideal $(\mathfrak{m}_0, \eta - a)R'$.
4. Assume that $R'$ is regular. Then $R' = R_0[\eta]$ if and only if $R_0$ is regular and $c - a^p \notin \mathfrak{m}_0^2$.

Status: proved here, given Lemma 14.20.12, Lemma 14.30.3 and [Mat, Theorem 23.7 (i)].

Lean: not in Lean. The $p$-th root test that the proof uses is `Singularity.T0ExceptionalPrimes.isRegularLocalRing_adjoinRoot_iff` (tamnd/singularity-lean#702).

*Proof.* (1) We have $c = \eta^p \in A' \cap F = A$. The residue field of $R_0$ lies between $k$ and the residue field $k$ of $\nu$, so it is $k$. Since $k$ is perfect, the residue of $c$ is $a^p$ for exactly one $a \in k$. If $a, a' \in k$ both work, then $a^p - a'^p \in k \cap \mathfrak{m}_0 = 0$, so $a = a'$. Then $(\eta - a)^p = c - a^p \in \mathfrak{m}^\natural$, so $\eta - a \in \mathfrak{m}^\natural$.

(2) If $R' = R_0[\eta]$, then $\partial$ kills $R_0 \subseteq F$ and maps $\eta$ to $1$, so $\partial(R') \subseteq R'$ by the Leibniz rule. Conversely, if $\partial(R') \subseteq R'$, then (F2) with $B = R'$, $G = \partial$ and $x = \eta$ shows that $R'$ is free over $R' \cap F$ with the basis $1, \eta, \dots, \eta^{p-1}$. By Lemma 14.10.9, part 5 (Lemma 14.30.3), $R' \cap F = R_0$. So $R' = R_0[\eta]$.

(3) The elements $1, \eta, \dots, \eta^{p-1}$ are linearly independent over $F$, so the map $R_0[T]/(T^p - c) \to R_0[\eta]$ is an isomorphism, and $R_0[\eta]$ is free over $R_0$ with this basis. The residue of $c$ in $k$ is $a^p$ with $a \in k \subseteq R_0$. By Lemma 14.20.12, part 2, $R_0[\eta]$ is a local ring with the maximal ideal $(\mathfrak{m}_0, \eta - a)$, and it is regular because $c - a^p \notin \mathfrak{m}_0^2$. A regular local ring is a normal domain, and the fraction field of $R_0[\eta]$ is $F(\eta) = F^\natural$. The ring $R'$ is integral over $R_0$ (Lemma 14.10.9, part 4), so it is integral over $R_0[\eta]$, and it lies in $F^\natural$. So $R' \subseteq R_0[\eta]$. Conversely $R_0 \subseteq R'$ and $\eta \in R'$. So $R' = R_0[\eta]$.

(4) Assume $R' = R_0[\eta]$. As in part 3, $R'$ is free over $R_0$, so it is flat over $R_0$, and $R_0 \to R'$ is a local homomorphism. Since $R'$ is regular, $R_0$ is regular [Mat, Theorem 23.7 (i)]. Now $R' \cong R_0[T]/(T^p - c)$ is regular, so Lemma 14.20.12, part 2, gives $c - a^p \notin \mathfrak{m}_0^2$. The converse is part 3. $\square$

The condition $c - a^p \notin \mathfrak{m}_0^2$ is the condition $c' \notin \mathfrak{m}_0^2$ in the discussion after Volume 5, Example 3.2.3, and part 3 is case 2 of Volume 5, Proposition 4.3.11, in the direction of a descent. Part 4 needs the condition on $c - a^p$, because a regular $R_0$ and a regular $R'$ alone do not give $R' = R_0[\eta]$. For instance, outside the setting but with the same algebra, let $F^\natural = k(x, y)$, $F = k(x, y^p)$ and $\eta = xy$, with any valuation centered at the origin of $k[x, y]$. Then $A' = k[x, y]$ contains $\eta$, $A = k[x, y^p]$ is regular, $c = x^py^p \in \mathfrak{m}_0^2$, and $y \notin R_0[\eta]$.

### The criterion at a fixed finite set

The next theorem removes the choice of the generator. Each $x \in F^p(c) \setminus F^p$ has a $p$-th root in $F^\natural \setminus F$, and so $F(x^{1/p}) = F^\natural$.

**Theorem 14.30.5 (the criterion at a fixed finite set).** Let $Z \subseteq \mathcal{O}$ be finite. The following are equivalent.

- (Par) There are a uniformizing model $A$ of $\nu$ for $Z$ and an element $x \in A$ with $x \in F^p(c) \setminus F^p$ and $x \in \mathfrak{m}_0 \setminus \mathfrak{m}_0^2$, where $\mathfrak{m}_0$ is the maximal ideal of the local ring $R_0$ of $A$ at the center of $\nu$.
- (Stab) There are a uniformizing model $A'$ of $\nu^\natural$ for $Z$, a derivation $G$ of $F^\natural$ with $G(F) = 0$ and $G(A') \subseteq A'$, and an element $y \in A'$ with $G(y) = 1$.

If (Stab) holds, then $A' \cap F$ is a uniformizing model of $\nu$ for $Z$, and $A' = (A' \cap F)[y]$. If (Par) holds, then $A[x^{1/p}]$ is a model as in (Stab). In both cases $\mathrm{D}^\natural(Z)$ holds, and its conclusion holds.

Status: proved here, given Lemma 14.20.12, Lemma 14.30.3 and (F1) and (F2).

Lean: not in Lean.

*Proof.* (Stab) implies (Par). By (F1), $G^p = 0$. By (F2) with $B = A'$, the ring $A'$ is a free module over $A = A' \cap F$ with the basis $1, y, \dots, y^{p-1}$, so $A' = A[y]$. Since $G(F) = 0$ and $G(y) = 1$, we have $y \notin F$. Proposition 14.10.10, part 2 (Lemma 14.30.3), with $g = G(\eta)$, so that $g\partial = G$ by (P3), and with $x = y$, shows that $A$ is a uniformizing model of $\nu$ for $Z$, and that $R'$ is free over $R_0$ with the basis $1, y, \dots, y^{p-1}$. So $R' = R_0[y]$. Put $b = y^p$. By (P1), $b \in A' \cap F = A$. Let $a \in k$ with $b - a^p \in \mathfrak{m}_0$, as in Theorem 14.30.4, part 1. The ring $R' = R_0[y] \cong R_0[T]/(T^p - b)$ is regular, so Lemma 14.20.12, part 2, gives $b - a^p \notin \mathfrak{m}_0^2$. Put $x = b - a^p = (y - a)^p$. Then $x \in A$, and $x \in F^{\natural p} = F^p(c)$ by (P1). If $x = f^p$ with $f \in F$, then $(y - a - f)^p = 0$ and $y = a + f \in F$, which is false. So $x \in F^p(c) \setminus F^p$, and $x \in \mathfrak{m}_0 \setminus \mathfrak{m}_0^2$.

(Par) implies (Stab). By (P1), $x = y^p$ for some $y \in F^\natural$. If $y \in F$, then $x \in F^p$, which is false. So $y \notin F$, and $F(y) = F^\natural$ because $[F^\natural : F] = p$ is prime. The elements $1, y, \dots, y^{p-1}$ are linearly independent over $F$. We have $\nu^\natural(y) = \nu(x)/p > 0$, so $y \in \mathcal{O}^\natural$. Put $A' = A[y]$. It is a finitely generated $k$-algebra with $Z \subseteq A \subseteq A' \subseteq \mathcal{O}^\natural$ and $\operatorname{Frac} A' = F(y) = F^\natural$. So $A'$ is a model of $F^\natural/k$. It is free over $A$ with the basis $1, y, \dots, y^{p-1}$, and so $A' \cap F = A$. By Lemma 14.10.9, part 4 (Lemma 14.30.3), the local ring of $A'$ at its center is $A' \otimes_A R_0 = R_0[y] \cong R_0[T]/(T^p - x)$. The residue of $x$ is $0 = 0^p$. By Lemma 14.20.12, part 2, with $0$ in place of $c$, this ring is local with the maximal ideal $(\mathfrak{m}_0, y)$, and it is regular because $x \notin \mathfrak{m}_0^2$. So $A'$ is a uniformizing model of $\nu^\natural$ for $Z$. By (P4), $\partial(y) \ne 0$. Put $G = \partial(y)^{-1}\partial$. Then $G(F) = 0$, $G(y) = 1$, and $G(A') \subseteq A'$ by the Leibniz rule, because $A' = A[y]$ and $G(A) = 0$.

The last claims are contained in the two proofs. $\square$

So, at a fixed finite set, the conclusion of $\mathrm{D}^\natural(Z)$ holds in the strong form (Par) if and only if a stable model exists upstairs. The case $y = \eta - a$ is Theorem 14.30.4: if $A$ is a uniformizing model for $Z \cup \{c\}$ with $c - a^p \in \mathfrak{m}_0 \setminus \mathfrak{m}_0^2$, then $A[\eta]$ is a uniformizing model of $\nu^\natural$ for $Z$ that is stable under $\partial$. Theorem 14.30.5 is the analogue of Theorem 14.12.8, part 3, without a fixed generator, and it is close to Corollary 7.10.32, part 2, where a descent of index $p$ of complete fields is the extraction of a $p$-th root.

### The type of the step

**Proposition 14.30.6 (the singular type).**

1. Either $\Gamma^\natural = \Gamma$, or $(\Gamma^\natural : \Gamma) = p$. The group $\Gamma$ is dense in $\mathbb{R}$.
2. $\mathfrak{m}\mathcal{O}^\natural = \mathfrak{m}^\natural$, so $\mathcal{O}^\natural/\mathfrak{m}\mathcal{O}^\natural = k$.
3. There is no $\beta \in \mathcal{O}^\natural$ with $\mathcal{O}^\natural = \mathcal{O}[\beta]$.
4. There are no $g \in F^{\natural\times}$ and $y \in \mathcal{O}^\natural$ with $g\partial(\mathcal{O}^\natural) \subseteq \mathcal{O}^\natural$ and $g\partial(y) \in \mathcal{O}^{\natural\times}$.

So $F^\natural/F$ is immediate, or it is ramified with a dense value group. These are the steps of $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$ in Theorem 14.12.13, and the route of Theorem 14.12.8, part 2, which needs one vector field that is defined and nonsingular on all of $\mathcal{O}^\natural$, is closed.

Status: elementary, given the fundamental inequality (Volume 3, Theorem 3.1.2) and Proposition 14.29.6.

Lean: not in Lean.

*Proof.* (1) By Proposition 14.29.6, part 3, $p\Gamma^\natural \subseteq \Gamma$, and both residue fields are $k$. By the fundamental inequality, $(\Gamma^\natural : \Gamma) \le [F^\natural : F] = p$. The quotient $\Gamma^\natural/\Gamma$ is killed by $p$, so its order is $1$ or $p$. The group $\Gamma$ is not cyclic: in part 1 of $\mathcal{K}_3(k)$ it is not finitely generated (Lemma 14.9.2), and in parts 2 and 3 its rational rank is $2$. A subgroup of $\mathbb{R}$ that is not cyclic is dense. Indeed, let $\varepsilon$ be the infimum of its positive elements. If $\varepsilon > 0$ and $\varepsilon$ is not attained, there are two elements $g < h$ in $(\varepsilon, 2\varepsilon)$, and $0 < h - g < \varepsilon$ is a contradiction. If $\varepsilon > 0$ is attained, the group is $\mathbb{Z}\varepsilon$. So $\varepsilon = 0$, and the group is dense.

(2) Let $z \in \mathfrak{m}^\natural$, with $z \ne 0$. By part 1 there is $f \in F$ with $0 < \nu(f) \le \nu^\natural(z)$. Then $z = f \cdot (z/f)$ with $f \in \mathfrak{m}$ and $z/f \in \mathcal{O}^\natural$. So $\mathfrak{m}^\natural \subseteq \mathfrak{m}\mathcal{O}^\natural \subseteq \mathfrak{m}^\natural$, and $\mathcal{O}^\natural/\mathfrak{m}\mathcal{O}^\natural$ is the residue field $k$.

(3) The ring $\mathcal{O}^\natural$ is not contained in $F$: there is $f \in F^\times$ with $\nu(f) \ge -\nu^\natural(\eta)$, and then $f\eta \in \mathcal{O}^\natural \setminus F$. Assume $\mathcal{O}^\natural = \mathcal{O}[\beta]$. Then $\beta \notin F$, and $\beta^p \in \mathcal{O}^\natural \cap F = \mathcal{O}$. The elements $1, \beta, \dots, \beta^{p-1}$ are linearly independent over $F$, so they form a basis of $\mathcal{O}[\beta]$ over $\mathcal{O}$. Then $\mathcal{O}^\natural/\mathfrak{m}\mathcal{O}^\natural$ has dimension $p$ over $k$, against part 2.

(4) Assume that $g$ and $y$ exist. Put $G = g\partial(y)^{-1} \cdot g\partial$. Then $G(F) = 0$, $G(\mathcal{O}^\natural) \subseteq \mathcal{O}^\natural$ and $G(y) = 1$. By (F2), $\mathcal{O}^\natural$ is free over $\mathcal{O}^\natural \cap F = \mathcal{O}$ with the basis $1, y, \dots, y^{p-1}$, so $\mathcal{O}^\natural = \mathcal{O}[y]$, against part 3. $\square$

The proof is the proof of Proposition 14.12.6 for the extension $F^\natural/F$. Theorem 14.30.5 can still apply at one model, because the derivation $G$ there needs to be defined only on $A'$. Example 14.30.10 shows that this happens.

### The Frobenius sandwich and the targets of Chapter 11

**Proposition 14.30.7 (the Frobenius sandwich).** Inside an algebraic closure of $F$ we have
$$F^p \subsetneq F^p(c) \subsetneq F \subsetneq F^\natural \subsetneq F^{1/p},$$
with the degrees $[F^p(c) : F^p] = p$, $[F : F^p(c)] = p^3$, $[F^\natural : F] = p$ and $[F^{1/p} : F^\natural] = p^3$. The map $\varphi(z) = z^p$ is a ring isomorphism from $F^{1/p}$ onto $F$ and from $F^\natural$ onto $F^p(c)$. It maps $k$ onto $k$, it maps $\mathcal{O}^\natural$ onto $\mathcal{O} \cap F^p(c)$, and $\nu(\varphi(z)) = p\,\nu^\natural(z)$. So $\nu^\natural$ has local uniformization on $F^\natural$ if and only if $\nu$ has local uniformization on $F^p(c)$.

Status: elementary, given Volume 1, Proposition 6.2.5, and the proofs of Proposition 11.1.6, parts 1 and 2, and Lemma 11.1.7.

Lean: not in Lean.

*Proof.* By Volume 1, Proposition 6.2.5, $[F : F^p] = p^4$. The element $c^p$ lies in $F^p$, and $c \notin F^p$ by (P2). As in the proof of Proposition 14.29.6, part 3, the polynomial $X^p - c^p$ is irreducible over $F^p$, so $[F^p(c) : F^p] = p$ and $[F : F^p(c)] = p^3$. We have $\eta^p = c \in F$, so $F^\natural \subseteq F^{1/p}$. The map $\varphi$ is an injective ring homomorphism in characteristic $p$. Its image on $F^{1/p}$ is $F$, and its image on $F^\natural$ is $F^{\natural p} = F^p(c)$ by (P1). So $[F^{1/p} : F^\natural] = [F : F^p(c)] = p^3$. The claims on $k$, on $\mathcal{O}^\natural$ and on the values are the proof of Proposition 11.1.6, part 1, with $L = F^\natural$, $w = \nu^\natural$ and $q = p$.

Assume that $\nu^\natural$ has local uniformization on $F^\natural$, and let $S \subseteq \mathcal{O} \cap F^p(c)$ be finite. Then $\varphi^{-1}(S) \subseteq \mathcal{O}^\natural$ is finite. Let $B$ be a uniformizing model of $\nu^\natural$ for $\varphi^{-1}(S)$. By the proof of Proposition 11.1.6, part 2, $\varphi(B)$ is an affine model of $F^p(c)/k$ with $S \subseteq \varphi(B) \subseteq \mathcal{O}$, and its local ring at the center of $\nu$ is regular. The converse is the same argument with $\varphi^{-1}$, which is a ring isomorphism from $F^p(c)$ onto $F^\natural$ that maps $k$ onto $k$. $\square$

**Theorem 14.30.8 (the descent from three ascents).** Put $M_0 = F^p(c)$. There are fields $M_0 \subsetneq M_1 \subsetneq M_2 \subsetneq M_3 = F$ and elements $a_i \in M_{i-1} \setminus M_{i-1}^p$ with $M_i = M_{i-1}(a_i^{1/p})$ for $i = 1, 2, 3$. Each pair $(M_i, \nu)$ lies in the cell 5 of $\mathcal{C}(4, k)$.

1. Let $Z \subseteq \mathcal{O}$ be finite, and assume that $\nu^\natural$ has a uniformizing model for $Z$. Put $S = \{z^p : z \in Z\} \subseteq M_0$. Assume that the three instances of T7$^{\mathrm{rc}}$($4, k$) for $(M_{i-1}, \nu)$, the element $a_i$ and the set $S$ hold, for $i = 1, 2, 3$. Then $\nu$ has a uniformizing model for $Z$.
2. If $\nu^\natural$ has local uniformization on $F^\natural$ and the three instances of T7($4, k$) for $(M_{i-1}, \nu)$ and $a_i$ hold, then $\nu$ has local uniformization on $F$.

Status: proved here, given Proposition 14.30.7, Proposition 11.1.6, part 3, Lemma 11.1.7 and Corollary 11.2.7. The instances of T7 and T7$^{\mathrm{rc}}$ are open: T7 is open in the cell 5 (Theorem 11.1.8).

Lean: not in Lean.

*Proof.* We have $F^p \subseteq M_0$, so each element of $F$ has its $p$-th power in $M_0$. The construction of the proof of Proposition 11.1.6, part 3, with $K_0 = M_0$, gives a tower of fields $M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_m = F$ and elements $b_i \in M_i$ with $M_i = M_{i-1}(b_i)$ and $a_i = b_i^p \in M_{i-1} \setminus M_{i-1}^p$, each step of degree $p$. The degrees multiply, and $[F : M_0] = p^3$ by Proposition 14.30.7, so $m = 3$. The pair $(F, \nu)$ lies in $\mathcal{C}(4, k)$, and its transcendence defect is $4 - r \ge 2$, so it lies in the cell 5. Each $M_i$ contains $k$, and $[F : M_i]$ is finite, so $(M_i, \nu)$ lies in the cell 5 by Corollary 11.2.7, part 2.

(1) Let $B$ be a uniformizing model of $\nu^\natural$ for $Z$. By the proof of Proposition 14.30.7, $\varphi(B)$ is an affine model of $M_0/k$ inside $\mathcal{O}$ with a regular local ring at the center, and it contains $\varphi(Z) = S$. The three instances of T7$^{\mathrm{rc}}$ give in turn an affine model of $M_1/k$, of $M_2/k$ and of $F/k$ that contains $S$, with a regular local ring at the center. Let $A$ be the last one. Each $z \in Z$ has $z^p \in S \subseteq A$. By Lemma 11.1.7, $A[Z]$ is an affine model of $F/k$ with $Z \subseteq A[Z] \subseteq \mathcal{O}$, and its local ring at the center is regular. So $A[Z]$ is a uniformizing model of $\nu$ for $Z$.

(2) By Proposition 14.30.7, $\nu$ has local uniformization on $M_0$. The three instances of T7 give local uniformization on $M_1$, $M_2$ and $M_3 = F$ in turn. $\square$

Theorem 14.30.8 needs three ascents, because the Frobenius map sends $F^\natural$ to $F^p(c)$, and $[F : F^p(c)] = p^3$. Local uniformization on $F$ would also give local uniformization on $F^\natural$ through one more instance of T7, for the step $F \subset F^\natural$.

**Theorem 14.30.9 (the descent along an arbitrary step is all of the cell 5).** Let $\mathrm{D}^{\pi}_4$ be the statement: for each pair $(K, \nu)$ in the cell 5 of $\mathcal{C}(4, k)$, each purely inseparable extension $K'/K$ of degree $p$ with the extension $\nu'$ of $\nu$, and each finite set $Z \subseteq \mathcal{O}_\nu$, if $\nu'$ has a uniformizing model for $Z$, then $\nu$ has a uniformizing model for $Z$. Then $\mathrm{D}^{\pi}_4$ holds if and only if each pair in the cell 5 of $\mathcal{C}(4, k)$ has local uniformization.

Status: proved here, given Theorem 11.1.5, the theorem of Temkin [Tem13, Theorem 1.3.2], and Corollary 11.2.7. Both sides are open.

Lean: not in Lean.

*Proof.* If each pair in the cell 5 has local uniformization, then the conclusion of each instance of $\mathrm{D}^{\pi}_4$ holds. Conversely, assume $\mathrm{D}^{\pi}_4$. Let $(K, \nu)$ be a pair in the cell 5, and let $Z \subseteq \mathcal{O}_\nu$ be finite. Theorem 11.1.5 gives a finite purely inseparable extension $L/K$, the extension $w$ of $\nu$ to $L$, and an affine model $B$ of $L/k$ with $Z \subseteq B \subseteq \mathcal{O}_w$ and a regular local ring at the center of $w$. So $B$ is a uniformizing model of $w$ for $Z$. The construction of the proof of Proposition 11.1.6, part 3, with $L$ in place of $F$ and $K$ in place of $K_0$, gives a tower $K = L_0 \subsetneq L_1 \subsetneq \dots \subsetneq L_m = L$ in which each step is purely inseparable of degree $p$. Each pair $(L_i, w|_{L_i})$ lies in the cell 5 by Corollary 11.2.7, part 1, and $Z \subseteq \mathcal{O}_\nu \subseteq \mathcal{O}_{w|_{L_i}}$. The instance of $\mathrm{D}^{\pi}_4$ for $L_{m-1} \subset L_m$ and $Z$ gives a uniformizing model of $w|_{L_{m-1}}$ for $Z$. After $m$ such descents we get a uniformizing model of $\nu$ for $Z$. So $(K, \nu)$ has local uniformization. $\square$

The class $\mathcal{K}_3(k)$ lies in the cell 5. So a proof of $\mathrm{D}^\natural(F, \nu)$ that uses only the fact that $F^\natural/F$ is purely inseparable of degree $p$ would prove local uniformization in the whole cell 5, and so kernel K3 and Target T7 in the cell 5. A proof of $\mathrm{D}^\natural$ must use the special data of the move: $c \in E$, $\eta$ a limit of the pseudo Cauchy sequences of the step, and the singular type of Proposition 14.30.6. Theorem 14.30.9 is the descent form of Volume 5, Theorem 4.3.2, restricted to the cell 5.

### An example

**Example 14.30.10 (a stable model for a ramified step with a dense group).** This example has transcendence degree 2, so it lies outside $\mathcal{K}_3(k)$. It illustrates Theorems 14.30.4 and 14.30.5 and Proposition 14.30.6. Let $F^\natural = k(x, y)$ with the monomial valuation $\nu^\natural(x) = 1$ and $\nu^\natural(y) = \sqrt{2}$, let $F = k(x^p, xy)$ with the restriction $\nu$, let $\eta = x$ and $c = x^p$.

1. $[F^\natural : F] = p$ and $\eta \notin F$. The derivation $\partial$ is $\partial_x - \frac{y}{x}\partial_y$, and $\partial(x^iy^j) = (i - j)x^{i-1}y^j$.
2. $\Gamma^\natural = \mathbb{Z} + \mathbb{Z}\sqrt{2}$ and $\Gamma = p\mathbb{Z} + (1 + \sqrt{2})\mathbb{Z}$, with $(\Gamma^\natural : \Gamma) = p$. So the step is ramified, $\Gamma$ is dense, and Proposition 14.30.6 applies.
3. The model $B = k[x, y]$ is regular at the center and contains $\eta$, but $B \cap F = k[x^p, y^p, xy] \cong k[U, V, W]/(W^p - UV)$ is singular at the center, and $\partial(B) \not\subseteq B$.
4. The model $A = k[x^p, xy]$ of $F/k$ is a polynomial ring, $c = x^p$ is a regular parameter at the center, and $c \in F^p(c) \setminus F^p$. So (Par) holds for each finite $Z \subseteq A$. The model $A[\eta] = k[x, xy]$ is a polynomial ring, and it is stable under $\partial$.

Status: elementary.

Lean: not in Lean.

*Proof.* (1) Put $u = x^p$ and $v = xy$. Then $x$ and $v$ are algebraically independent, $k(x, y) = k(x, v)$, and $F = k(u, v) \subseteq k(x, v)$ has degree $p$ below it, with $x \notin F$. The derivation $\partial$ kills $u$ and $v$ and maps $x$ to $1$. From $v = xy$ we get $0 = \partial(v) = y + x\partial(y)$, so $\partial(y) = -y/x$. The formula for $\partial(x^iy^j)$ follows by the Leibniz rule.

(2) The monomials $u^av^b = x^{pa + b}y^b$ are distinct monomials in $x$ and $y$ for distinct $(a, b)$. So the value of a polynomial in $u$ and $v$ is the least value of its monomials, and $\Gamma$ is generated by $\nu(u) = p$ and $\nu(v) = 1 + \sqrt{2}$. In the basis $1, \sqrt{2}$ of $\Gamma^\natural$ these generators are $(p, 0)$ and $(1, 1)$, with determinant $p$. So $(\Gamma^\natural : \Gamma) = p$. A subgroup of $\mathbb{R}$ of rational rank 2 is dense, by the proof of Proposition 14.30.6, part 1.

(3) By (P4), $B \cap F$ is the kernel of $\partial$ on $B$. By part 1 it is spanned by the monomials $x^iy^j$ with $i \equiv j \pmod p$. Such a monomial is $(xy)^jx^{i-j}$ with $p \mid i - j$ if $i \ge j$, and $(xy)^iy^{j-i}$ with $p \mid j - i$ if $j > i$. So $B \cap F = k[x^p, y^p, xy]$. The map $k[U, V, W] \to k[x^p, y^p, xy]$ with $U, V, W \mapsto x^p, y^p, xy$ is onto, its kernel contains $W^p - UV$, and both rings have dimension 2. The ring $k[U, V, W]/(W^p - UV)$ is a domain, because $W^p - UV$ is irreducible (it has degree 1 in $U$ and no factor in $k[V, W]$). So the kernel is $(W^p - UV)$. The center of $\nu$ is the origin, because $x^p$, $y^p$ and $xy$ have positive values. At the origin, $W^p - UV \in (U, V, W)^2$, so the local ring has dimension 2 and embedding dimension 3, and it is singular. Finally $\partial(y) = -y/x \notin B$.

(4) The ring $A = k[u, v]$ is a polynomial ring, because $u$ and $v$ are algebraically independent, and $A \subseteq \mathcal{O}$. Its center is the origin, and $u$ is a member of the regular system of parameters $u, v$. By (P2), $c = u \notin F^p$. The ring $A[x] = k[u, v, x] = k[x, v]$ is a polynomial ring in $x$ and $v$, regular at its center, and $\partial(x) = 1$, $\partial(v) = 0$. $\square$

So in this example $B$ and $A[\eta]$ are both regular models of $F^\natural$ that contain $\eta$, only $A[\eta]$ is stable, and the singular type does not prevent (Stab) at a finite model. By Theorem 14.30.4, part 4, $B$ fails because its ring $R_0$ is singular.

### Remarks

**Remark 14.30.11 (the candidates from the step).** For $c' \in E$ put $x' = c - c'^p = (\eta - c')^p$. Then $x' \in E$, and $x' \in F^p(c) \setminus F^p$, because $\eta - c' \notin F$. By Proposition 14.29.6, part 1, $\nu(t - c') < \lambda \le \nu(t - \eta)$, so $\nu(\eta - c') = \nu(t - c')$, and $\nu(x') = p\,\nu(t - c')$. These values are less than $p\lambda$, and their supremum is $p\lambda$ by the definition of $\lambda$. By Theorem 14.30.5, if some $x'$ is a regular parameter of a uniformizing model of $\nu$ for $Z$, then (Par) and (Stab) hold for $Z$. Theorem 14.30.4 is the case where $c'$ is a constant. We cannot decide whether such an $x'$, or any element of $F^p(c) \setminus F^p$, is a regular parameter of a uniformizing model for a given $Z$. Local uniformization of $\nu$ on $F$, if it were known, would give finer and finer regular models, but it would give no control of the order of $x'$ at their centers. This is the obstruction in the discussion after Volume 5, Example 3.2.3.

**Remark 14.30.12 (the relation with Section 14.24 and with the literature).** Over $F^\natural$ the polynomial $X^p - c$ is $(X - \eta)^p$. This is the degeneration of Remark 14.24.2: for $\ell = p$ the substitution turns $X^p - u^{p-1}$ into a $p$-th power, and the factor $E_1$ vanishes at the origin. The method of Section 14.24 needs degrees prime to $p$ (Remark 14.24.15, item 2), and the step here has the degree $p$, so it does not apply.

Kuhlmann calls an Artin-Schreier defect extension $K(\vartheta)/K$ dependent if there is an immediate purely inseparable extension $K(\eta)/K$ of degree $p$ with $\eta \sim_K \vartheta$ in the sense of his relation (4.2) [Kuh10b, Section 4]. He shows that the extension is independent if and only if its distance is idempotent [Kuh10b, Proposition 4.2], that a field with no proper immediate purely inseparable extension has no dependent Artin-Schreier defect extension [Kuh10b, Section 4.1, after Proposition 4.2], and that an immediate purely inseparable extension of degree $p$ whose generator does not lie in the completion gives dependent Artin-Schreier defect extensions [Kuh10b, Proposition 4.3]. His Theorem 1.2 says that a valued field is henselian and defectless if and only if it is separable-algebraically maximal and inseparably defectless. The move of Section 14.29 is the construction in the proof of [KR23, Proposition 3.9] (Remark 14.29.9). These results concern valued fields and their extensions of degree $p$. They give no statement on local uniformization, so they do not decide $\mathrm{D}^\natural$.

Cossart and Piltant prove resolution of singularities for threefolds in characteristic $p$ over a field that is differentially finite over a perfect subfield [CP08]. In the second paper they solve the local uniformization problem for a hypersurface singularity of dimension 3 with the equation $X^p - Xg^{p-1} + f$, where $f$ and $g$ lie in the maximal ideal of a regular local ring of dimension 3 essentially of finite type over $k$ [CP09]. For $g = 0$ this is the equation $X^p - f$ of the models $A[\eta] = A[X]/(X^p - c)$ of Theorem 14.30.4, one dimension lower. We read only the abstracts of these two papers. Temkin reduces local uniformization to purely inseparable extensions [Tem13, Theorem 1.3.2], which we use through Theorem 11.1.5, and to hypersurfaces $t^p = f$ [Tem13, Remark 1.3.5], as quoted in the discussion after Volume 5, Example 3.2.3. We did not read [Tem13] again for this section. Theorem 14.30.9 shows that the general purely inseparable step in the cell 5 is as hard as the cell 5. The complete analogue of the descent is Proposition 7.10.33, where the descent goes by steps of index $p$.

**Remark 14.30.13 (where part 1 of Question 14.26.18 stands).** Let $(F, \nu)$ have a dependent step of the degree $p$, and let $\eta \notin F$. Local uniformization on $F$ follows from local uniformization on $F^\natural$ and $\mathrm{D}^\natural(F, \nu)$. The descent $\mathrm{D}^\natural(F, \nu)$ follows from three instances of T7 in the cell 5 (Theorem 14.30.8), and for each finite set $Z$ its conclusion holds in the strong form (Par) exactly when a stable model exists (Theorem 14.30.5). Three questions remain. (a) Does local uniformization on $F$, for each $Z$, give (Par) for each $Z$? (b) Is some element $c - c'^p$ of Remark 14.30.11 a regular parameter of a uniformizing model for $Z$? (c) Does $\nu^\natural$ have local uniformization on $F^\natural$? For (c), Proposition 14.29.6, part 4, shows that $(E^\natural, t)$ is again a step with the full group when $\Gamma$ is $p$-divisible, closer to $t$, and the same question returns on $F^\natural$. Section 14.31 answers (a), (b) and (c) for the pair of Theorem 14.27.4, with yes, no and yes (Theorem 14.31.6).

### Exercises

1. Show that $F^\natural/F$ has no primitive element $y$ with $y^p \in k$.
2. In Theorem 14.30.4, let $f \in R_0$. Show that the condition $c - a^p \notin \mathfrak{m}_0^2$ does not change if $\eta$ is replaced by $\eta + f$, $c$ by $c + f^p$ and $a$ by $a + \bar f$.
3. In Example 14.30.10, let $p = 2$. Show that the blow-up of $\operatorname{Spec}(B \cap F)$ at the origin has the chart $k[x^2, y/x]$, and that this chart is regular at the center of $\nu$.
4. Show that $F^\natural = F(x^{1/p})$ for each $x \in F^p(c) \setminus F^p$, and that each $y \in F^\natural \setminus F$ has $y^p \in F^p(c) \setminus F^p$.
5. In Example 14.30.10, show directly from the values that there is no $\beta$ with $\mathcal{O}^\natural = \mathcal{O}[\beta]$.

### What this section does not prove

- It does not prove $\mathrm{D}^\natural(Z)$ for any finite set $Z$ or $\mathrm{D}^\natural(F, \nu)$ for any pair $(F, \nu) \in \mathcal{K}_3(k)$.
- It does not prove local uniformization on $F^\natural$ or on $F$ for a pair with a dependent step.
- It does not decide whether local uniformization on $F$ gives (Par), and it does not decide whether an element of $F^p(c) \setminus F^p$ is a regular parameter of a uniformizing model for a given $Z$.
- It does not prove the instances of T7 or T7$^{\mathrm{rc}}$ of Theorem 14.30.8.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six statements of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Definition 14.30.1: a definition. It holds trivially for a pair of $\mathcal{K}_3(k)$ with local uniformization on $F$, and no other case is known. Section 14.31 proves the strong form (Par) for the pair of Theorem 14.27.4.
- Lemma 14.30.2: proved here, elementary.
- Lemma 14.30.3: proved here, given the results of Section 14.10 and [Mat, Theorems 23.1 and 23.7 (i)].
- Theorem 14.30.4: proved here, given Lemma 14.20.12, Lemma 14.30.3 and [Mat, Theorem 23.7 (i)].
- Theorem 14.30.5: proved here, given Lemma 14.20.12, Lemma 14.30.3 and the facts (F1) and (F2).
- Proposition 14.30.6: proved here, given the fundamental inequality and Proposition 14.29.6.
- Proposition 14.30.7: proved here, given Volume 1, Proposition 6.2.5, and the proof of Proposition 11.1.6.
- Theorem 14.30.8: proved here, given Proposition 14.30.7, Proposition 11.1.6, Lemma 11.1.7 and Corollary 11.2.7. Its hypotheses are open instances of T7 and T7$^{\mathrm{rc}}$.
- Theorem 14.30.9: proved here, given Theorem 11.1.5 [Tem13, Theorem 1.3.2] and Corollary 11.2.7. Both sides of the equivalence are open.
- Example 14.30.10: elementary.
- Remarks 14.30.11 to 14.30.13: remarks. Question 14.26.18 stays open for each prime $p$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The descent along a derivation follows Sections 14.10 and 14.12, and the regularity of the models $A[\eta]$ is the $p$-th root test of Lemma 14.20.12. The Frobenius descent and the tower follow the proof of Volume 5, Theorem 4.3.2, as written in Proposition 11.1.6. We know no source that treats the descent along the move of a dependent step.

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: the definition of a dependent Artin-Schreier defect extension in Section 4, Proposition 4.2 and the statement after it, Proposition 4.3 and Theorem 1.2, for comparison, in Remark 14.30.12.
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: Proposition 3.9 with its proof, through Section 14.29, in Remark 14.30.12.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Theorem 1.3.2, through Theorem 11.1.5, in Theorem 14.30.9; Remark 1.3.5, through the discussion after Volume 5, Example 3.2.3, for comparison, in Remark 14.30.12.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorems 23.1 and 23.7 (i) and Section 9, in Lemma 14.30.3 and Theorems 14.30.4 and 14.30.5.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Used: the abstract (HAL hal-00139124), for comparison, in Remark 14.30.12.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Used: the abstract (HAL hal-00139445), for comparison, in Remark 14.30.12.
