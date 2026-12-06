---
title: "Dimension three and dimension four"
nodes: [SG000000C3, SG000000C5, SG000000C7]
sources: [CLS, CP08, CP15, CP19, Cut09, Ful93, Liu, Mat, Stacks, Zar44]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension three and dimension four

This section applies Sections 8.2 and 8.3 in the two dimensions where we can say the most. In dimension 3 the open range $3 \le c \le n - 1$ of Corollary 8.3.5 is empty, so every run of Construction 8.2.3 with a strong Step 3 satisfies the closure condition. With the strong principalization of Cossart and Piltant this gives $\mathrm{Fund}_3$ over every field, and a written proof of the patching step over excellent bases of dimension 3 (Corollary 8.4.2). In dimension 4 the open range is $c = 3$: bad chains can start only at components of the fundamental locus that map onto curves of $V_1$ through singular points (Corollary 8.4.4). Volume 9 shows that this case occurs. A regular local ring $S_0$ of dimension 3, which is not an iterated monoidal transform of the regular local ring below it (Theorem 8.4.5), sits at the generic point of a curve in a toric pair of 4-folds, and for this pair the closure condition fails for one choice in Step 2 (Theorem 8.4.7). We did not run Lean for this section.

### Dimension three

**Theorem 8.4.1 (strong principalization in dimension 3, cited).** Let $S$ be a regular excellent irreducible Noetherian scheme of dimension at most 3, and let $\mathcal{I} \subseteq \mathcal{O}_S$ be a nonzero coherent ideal. Then there is a composite $S_r \to \dots \to S_0 = S$ of blowups along regular closed centers $Y_j \subseteq S_j$, each contained in the locus where $\mathcal{I} \mathcal{O}_{S_j}$ is not invertible, such that $\mathcal{I} \mathcal{O}_{S_r}$ is invertible.

Lean: not in Lean.

Status: cited, [CP19, Proposition 4.4]. Its proof is [CP08, Proposition 4.2], whose hypothesis on the characteristic is removed by [CP15, Theorem II.3], as [CP19] states in the proof. So $\mathrm{Princ}^{\mathrm{st}}(p, 3)$ holds over every field, because a variety is excellent.

**Corollary 8.4.2 ($\mathrm{Fund}_3$ over every field).**

1. For every field $k$ of any characteristic, $\mathrm{Fund}_3(k)$ holds.
2. Let $A_0$ be an excellent Noetherian domain of dimension 3, and let $V_0$, $V_1$ be normal integral schemes, projective and birational over $\operatorname{Spec} A_0$. Then there is a normal integral scheme $W$, projective and birational over $\operatorname{Spec} A_0$, with morphisms to $V_0$ and $V_1$ over $A_0$, such that each valuation of $\operatorname{Frac}(A_0)$ with a center on $\operatorname{Spec} A_0$ and a regular center on $V_0$ or on $V_1$ has a regular center on $W$.

Lean: not in Lean.

Status: part 1 is proved here, given Theorem 8.4.1. Part 2 is proved here, given Theorem 8.4.1 and the transfer of the lemmas of Volume 9 that Construction 8.2.3 uses to schemes over $A_0$, which is not written out [U].

*Proof.* (1) By Theorem 8.4.1, $\mathrm{Princ}^{\mathrm{st}}(p, 3)$ holds over $k$, and by Lemma 8.2.2 so does $\mathrm{Princ}^{\mathrm{w}}(p, 3)$. Let $(V_0, V_1, N)$ be a triple as in $\mathrm{Fund}_3(k)$, and run Construction 8.2.3 with a strong principalization in Step 3. By Corollary 8.3.5, a bad chain starts at a component of $\Phi$ whose image in $V_1$ has codimension $c$ with $3 \le c \le 2$. There is no such $c$, so there is no bad chain, and the run satisfies $(\mathrm{A}^{\mathrm{w}})$ by Theorem 8.2.5. Theorem 8.2.6 gives the conclusion of $\mathrm{Fund}_3$ for the triple.

(2) Run the same proof over $\operatorname{Spec} A_0$. Schemes of finite type over $A_0$ are excellent, so their regular loci are open and their normalizations are finite [Mat, Section 32] [U for the exact statement numbers]. A projective birational morphism of integral schemes that are projective over a Noetherian affine base is a blowup [Liu, Theorem 8.1.24]. Valuations with a center on $\operatorname{Spec} A_0$ have centers on the projective models by the valuative criterion. Theorem 8.4.1 and Lemma 8.3.2 are stated in this generality. The statements of Volume 9, Lemmas 12.7.6 to 12.7.9 and Theorem 12.2.24, transfer to schemes quasi-projective over $A_0$ with the same proofs, whose inputs are [Liu, Theorem 8.1.24], the factoriality of regular local rings and the valuative criterion. We did not write out this transfer [U]. $\square$

**Remark 8.4.3 (comparison with the known proofs).** Over algebraically closed fields, part 1 is Volume 9, Corollary 12.6.7. That proof uses Volume 9, Lemma 12.6.5, which uses the shape of the centers in dimension 3 (points and curves). Lemma 8.3.2 replaces it by a base change argument that does not depend on the dimension. Part 2 is the patching problem of [CP19, Proposition 4.6, Step 3]. Cossart and Piltant prove the same statement by another route: their Lemma 4.5 removes the fundamental locus over the regular locus with regular centers, using their Proposition 4.2 (the theorem of Abhyankar) at the generic points of curves, and the last step is cited from [Zar44, p. 539] [CP19, text before Lemma 4.5, and Proposition 4.6, Step 3]. Part 2 gives a written proof along the route of Cutkosky [Cut09, Sections 15 to 17], with Theorems 8.3.1 and 8.4.1 as the only inputs beyond standard results. We have not checked [Zar44, p. 539] against the statement used [U].

### Dimension four: where a bad chain can start

**Corollary 8.4.4 (bad chains in dimension 4).** Let $n = 4$, assume $\mathrm{Princ}^{\mathrm{st}}(p, 4)$ over $k$, and run Construction 8.2.3 with a strong principalization in Step 3. If $\Gamma_{i_0}, \dots, \Gamma_{i_s}$ is a bad chain, then the image in $V_1$ of the generic point $\eta_0$ of $\Gamma_{i_0}$ is the generic point of a curve $Y_0 \subseteq V_1$ that meets $U_1$ and meets $\alpha(L) \subseteq \mathrm{Sing}\, V_1$.

Lean: not in Lean.

Status: proved here, as the case $n = 4$ of Corollary 8.3.5, where $3 \le c \le 3$.

This is the case $d = 1$ of Claim A in the proof of Volume 9, Theorem 3.24.13. The input $\mathrm{Princ}^{\mathrm{st}}(p, 4)$ is open (Section 8.5, gap (G-b)).

### A regular local ring with no first center

Let $F$ be a field and $R = F[x, y, z]_{(x, y, z)}$. Let $\sigma_0 \subseteq \mathbb{R}^3_{\ge 0}$ be the cone spanned by $g_1 = (0, 1, 3)$, $g_2 = (1, 1, 1)$ and $g_3 = (2, 1, 0)$. It has determinant $-1$, so it is regular. Its dual basis gives $S_0 = F[a, b, c]_{(a, b, c)}$ with
$$x = b c^2, \qquad y = a b c, \qquad z = a^3 b.$$
So $S_0$ is a regular local ring of dimension 3 that birationally dominates $R$ (Volume 9, Proposition 3.24.16).

**Theorem 8.4.5 ($S_0$ has no first center).** There is no prime $P \subseteq \mathfrak{m}_R$ of height at least 2 with $R/P$ regular such that $P S_0$ is principal. Hence $\mathfrak{m}_R S_0$ is not principal, and $S_0$ is not an iterated monoidal transform of $R$ for any choice of regular centers.

Node: SG000000C3 · Lean: not in Lean.

Status: proved in Volume 9, Theorem 3.24.17 (also Theorem 12.8.12). We repeat the proof. It holds over every field.

*Proof.* Step 1. The monomial $x^i y^j z^l$ maps to $a^{j + 3l} b^{i + j + l} c^{2i + j}$. The matrix of this map is invertible, so distinct monomials go to distinct monomials, and no cancellation occurs. The exponent of $b$ is the degree $i + j + l$. So the order of $f \in R$ along $b = 0$ is $\mathrm{ord}_{\mathfrak{m}_R}(f)$, and each $f \in \mathfrak{m}_R$ is divisible by $b$ in $S_0$.

Step 2 (height 3). If $\mathfrak{m}_R S_0$ is principal, then one of $x$, $y$, $z$ generates it, by Nakayama's lemma. A monomial divides another monomial in $S_0$ if and only if the difference of their exponents is nonnegative on $g_1$, $g_2$, $g_3$, by the same argument with no cancellation. Now $x$ does not divide $y$, because $\langle g_3, (1, 0, 0) \rangle = 2 > 1 = \langle g_3, (0, 1, 0) \rangle$. Similarly $y$ does not divide $x$ (compare at $g_1$: $1 > 0$), and $z$ does not divide $x$ (at $g_1$: $3 > 0$). So none of them generates $\mathfrak{m}_R S_0$.

Step 3 (height 2). Let $P$ be a prime of height 2 with $R/P$ regular. Then $P = (u, v)$, where $u$, $v$ are part of a regular system of parameters, with linearly independent linear initial forms $l_1$, $l_2$. By Step 1, $u = b u'$ and $v = b v'$, and $P S_0$ is principal if and only if $(u', v') S_0$ is principal. Modulo $b$, with $T = S_0 / b S_0 = F[a, c]_{(a, c)}$, a term of order at least 2 keeps a factor $b$ after division by $b$, so $u' \equiv l_1(c^2, ac, a^3)$ and $v' \equiv l_2(c^2, ac, a^3)$ up to nonzero constants. So it is sufficient to show that two linearly independent elements $f_1$, $f_2$ of $W = \mathrm{span}_F \{c^2, ac, a^3\}$ never generate a principal ideal of $T$. If they do, one of them, $f$, generates, and the other is $g = q f$. The elements of $W$ have order 2, except the multiples of $a^3$, which have order 3. If $f = \lambda a^3$, then $a^3$ divides $g = \alpha c^2 + \beta a c + \gamma a^3$, which forces $\alpha = \beta = 0$, against independence. If $f$ has order 2 and $g = \gamma a^3$, then $f$ divides $a^3$ in the factorial ring $T$, so $f$ is a unit times $a^2$, and its coefficients on $c^2$ and $ac$ vanish, so $f$ has order 3, a contradiction. If both have order 2, then $q$ is a unit, and $g - q(0) f = (q - q(0)) f$ lies in $W$ and has order at least 3, so it is $\gamma a^3$. If $\gamma \ne 0$, then $f$ divides $a^3$, a contradiction as before. If $\gamma = 0$, then $g = q(0) f$, against independence.

Step 4. Take a chain $R = T_0 \subset T_1 \subset \dots \subset T_r = S_0$ of monoidal transforms. A step whose center has height 1 is the identity, because primes of height 1 of a regular local ring are principal. So we may assume that the first center $P$ has height at least 2. It lies in $\mathfrak{m}_R$, because $S_0$ dominates $R$, and $P T_1$ is principal, so $P S_0$ is principal. This contradicts Steps 2 and 3. $\square$

**Remark 8.4.6 (why the step of dimension 3 breaks).** At the generic point $\xi$ of a curve in the fundamental locus that maps onto a curve, the proofs in dimension 3 need one of two statements about regular local rings $R \subseteq S$ of the same dimension, with $S$ birationally dominating $R$: that $S$ is an iterated monoidal transform of $R$ (Cutkosky), or that $\mathfrak{m}_R S$ is principal if $S \ne R$ (Cossart and Piltant). In dimension 3 these rings have dimension 2, and both statements hold by Theorem 8.3.1. In dimension 4 they have dimension 3 over a field such as $k(t)$, and both fail. Theorem 8.4.5 refutes the first for $S_0$. The second fails already for one monoidal transform along a curve: for $S = R[y/x]_{(x, y/x, z)}$, $\mathfrak{m}_R S = (x, z) S$ has height 2. This is Volume 9, Proposition 3.24.22 (proved there). In characteristic 0, local strong factorization holds for such pairs, by a theorem of Karu (Volume 9, Theorem 3.24.23, cited); in characteristic $p$ it is open in general.

Node: SG000000C7 · Lean: not in Lean.

Status: proved in Volume 9; the reading of the proof of Cossart and Piltant is from Volume 9 and is a reading of a proof, not a theorem.

### Dimension four: the toric pair

Volume 9, Construction 3.24.19, places $S_0$ over a singular point. We recall the data and refer to Volume 9 for the toric computations. Let $N = \mathbb{Z}^4$ with coordinates $(t, x, y, z)$, and use the toric geometry of [Ful93] and [CLS].

- $V_1 = \mathbb{P}(1, 1, 1, 1, 2)$, the toric variety of the fan with rays $f = (2, 1, 1, 1)$, $e_x$, $e_y$, $e_z$, $v_5 = (-1, -1, -1, -1)$. It has one singular point $p_1$, of type $\frac12(1, 1, 1, 1)$, the fixed point of the cone $C = \langle f, e_x, e_y, e_z \rangle$. The curve $C_1 = V(\langle e_x, e_y, e_z \rangle)$ joins $p_1$ to a regular fixed point $p_1'$, and its generic point $\eta_1$ has local ring $R$ over $F = k(t)$.
- $V_0$ is a normal projective toric variety with a toric birational morphism $V_0 \to V_1$. In its fan the cone $\{0\} \times \sigma_0$ is a face of exactly two maximal cones, $D = \langle \sigma_0, (1, 1, 1, 1) \rangle$ with determinant 1 and $D' = \langle \sigma_0, (-2, 1, 1, 1) \rangle$ with determinant $-2$.
- The curve $\Gamma = V(\sigma_0) \subseteq V_0$ has generic point $\eta_2$ with $\mathcal{O}_{V_0, \eta_2} = S_0$ over $F = k(t)$, and $\eta_2$ maps to $\eta_1$. Its ends are the regular point $p_2$ (fixed point of $D$), which maps to $p_1$, and the singular point $z$ (fixed point of $D'$), which maps to $p_1'$.
- The valuation $v$ of weight $(1, 4, 4, 5)$ has center $p_2$ on $V_0$ and $p_1$ on $V_1$. So, for the triple $(V_0, V_1, N)$ with $N$ as in $\mathrm{Fund}_4$, $p_2 \in L$.

**Theorem 8.4.7 (the closure condition fails in dimension 4).** Run Construction 8.2.3 on this triple, with $n = 4$, over any field $k$.

1. For every choice in Step 2 and every Step 3 that is a composite of blowups along regular centers, $\eta_2 \in \Phi$, a component of $\Phi$ through $\eta_2$ meets $L$ at $p_2$, and it is not contained in $\alpha^{-1}(\mathrm{Sing}\, V_1)$. So $(\mathrm{C}_4)$, that is Claim A, fails, with $c = 3$.
2. With the choice $J = \mathcal{O}$ in Step 2, so that $V_2 = V_0$, and a Step 3 as in part 1, $(\mathrm{A}^{\mathrm{w}})$ fails: for each open $\tilde U_2$ with $L \subseteq \tilde U_2 \subseteq U_2$, the closure of $\Phi \cap \tilde U_2$ contains $z \in A \setminus U_2$.
3. The conclusion of $\mathrm{Fund}_4$ holds for $(V_0, V_1, N)$.

Node: SG000000C5 · Lean: not in Lean.

Status: proved in Volume 9, Theorem 3.24.20 (also Theorem 12.8.15), with the toric data checked by exact arithmetic in the research notes. We repeat the proof in the language of this chapter.

*Proof.* Here $V_0$ dominates $V_1$, so the join is $V_0$ and $I = \mathcal{O}$. A choice in Step 2 changes $V_2$ only over $\mathrm{Sing}\, V_0$, so $V_2 = V_0$ near the regular points $\eta_2$ and $p_2$. The point $p_2$ is the center of $v$, so $p_2 \in L$, and $p_2 \in \overline{\{\eta_2\}}$ because $\sigma_0 \subseteq D$.

(1) Suppose that $\gamma^{-1}$ is a morphism near $\eta_2$, and put $q = \gamma^{-1}(\eta_2)$. Then $\beta(q) = \alpha(\eta_2) = \eta_1 \in U_1$, so $q \in \beta^{-1}(U_1) \cong W_1$, and $\tau(q) = \eta_2$ because $V_2$ is separated. The inclusions $\mathcal{O}_{V_2, \eta_2} \subseteq \mathcal{O}_{W_1, q} \subseteq \mathcal{O}_{V_2, \eta_2}$ give $\mathcal{O}_{W_1, q} = S_0$. The base change of $W_1 \to U_1$ to $\operatorname{Spec} R$ is flat and keeps the centers regular [Stacks, Tag 0805] (as in Step 3 of the proof of Lemma 8.3.2), so $S_0$ is an iterated monoidal transform of $R$. This contradicts Theorem 8.4.5 with $F = k(t)$. So $\eta_2 \in \Phi$. A component $\Gamma_2$ of $\Phi$ through $\eta_2$ contains $p_2 \in L$, and its generic point maps into $U_1$, so it is not contained in $\alpha^{-1}(\mathrm{Sing}\, V_1)$. The argument uses only the local ring of $V_2$ at $\eta_2$, so it holds for every choice in Step 2.

(2) The open set $\tilde U_2$ contains $p_2$, so it contains its generization $\eta_2$. So $\eta_2 \in \Phi \cap \tilde U_2$, and $z \in \overline{\{\eta_2\}}$. The point $z$ is singular on $V_2 = V_0$, so $z \notin U_2$, and $\alpha(z) = p_1'$ is regular, so $z \in A$.

(3) A toric resolution by star subdivisions [CLS, Theorem 11.1.9] gives a regular projective $W \to V_0 \to V_1$. $\square$

So the construction does not refute $\mathrm{Fund}_4$. It refutes the method with this choice: the closure condition is not automatic in dimension 4, and a proof of $(\mathrm{A}^{\mathrm{w}})_4$ must use the freedom in Steps 2 and 3.

**Remark 8.4.8 (what the example leaves open).** The following facts are recorded in Volume 9 and in the research notes.

- With another choice in Step 2, $V_2$ can change over $z$, and part 2 does not apply. Volume 9, Proposition 3.25.11, modifies $V_2$ along $\Gamma$ and removes the failure of $(\mathrm{A}^{\mathrm{w}})$ near $\Gamma$ (proved there).
- With a weak Step 3 given by a toric resolution that keeps the regular cones over $U_1$, $(\mathrm{A}^{\mathrm{w}})$ holds with $J = \mathcal{O}$ (Volume 9, Theorem 12.8.22, part 1, cited there). Such a $W_1$ is not a composite of blowups along regular centers inside the non-invertible locus, so Lemma 8.3.2 does not apply to it. There is a tension: a strong Step 3 controls codimension 2, and a Step 3 that keeps the regular locus controls the closure.
- If a proper birational $V_2' \to V_2$ is an isomorphism over a neighborhood of $z$, then $(\mathrm{A}^{\mathrm{w}})$ fails for every strong pair over $V_2'$ (Volume 9, Theorem 12.8.23, part 4, cited there). So a repair through Step 2 must change $V_2$ at the closed point $z$.
- Each of the other 143 regular cones with entries at most 3 that toric star subdivisions do not reach gives the same construction (Volume 9, after Theorem 3.24.20).
- For $n \ge 5$, the product of the triple with $\mathbb{P}^{n - 4}_k$ has the rings $R$ and $S_0$ over $F = k(t, s_1, \dots, s_{n - 4})$ at the generic points, and Theorem 8.4.5 holds over every field. So the argument of part 1 gives a component of $\Phi$ that meets $L$ with $c = 3$, and the argument of part 2 gives a failure of $(\mathrm{A}^{\mathrm{w}})$ for $J = \mathcal{O}$. The check that the choices in Steps 2 and 3 can be taken as products is not written out [U].

### Exercises

1. Check that $\det(g_1, g_2, g_3) = -1$ and that the dual basis is $(1, -2, 1)$, $(-3, 6, -2)$, $(2, -3, 1)$. Derive the formulas for $x$, $y$, $z$ in terms of $a$, $b$, $c$.
2. Show that the centers $(x + \lambda y, z + \mu x)$ with $\lambda, \mu \in F$, $(x - y^2, z)$ and $(y - x^2, z - x^3)$ do not become principal in $S_0$, using only Step 3 of the proof of Theorem 8.4.5.
3. Let $S = R[y/x]_{(x, y/x, z)}$. Show that $\mathfrak{m}_R S = (x, z) S$ and that it is not principal. Why does this not contradict Theorem 8.3.1?
4. In Corollary 8.4.2(1), where exactly is the strong form of Theorem 8.4.1 used? Which statement fails if Step 3 uses only $\mathrm{Princ}^{\mathrm{bl}}$?
5. In Theorem 8.4.7(2), show that the bad chain has length $s = 0$: the one component through $\eta_2$ meets $L$ and $A \setminus U_2$.
6. Let $n = 4$ and suppose that $V_1$ has only isolated singularities. Show that the curve $Y_0$ of Corollary 8.4.4 passes through one of finitely many points, and explain why this does not make $(\mathrm{A}^{\mathrm{w}})$ automatic.

### What this section does not prove

- It does not prove $\mathrm{Fund}_4$, and it does not prove that some run of Construction 8.2.3 satisfies $(\mathrm{A}^{\mathrm{w}})$ for the toric triple with a strong Step 3 and $J \ne \mathcal{O}$.
- It does not write out the transfer to excellent bases in Corollary 8.4.2(2).
- It does not prove the product claim for $n \ge 5$ in Remark 8.4.8.

### Status

- Theorem 8.4.1 is cited, [CP19, Proposition 4.4], with [CP08, Proposition 4.2] and [CP15, Theorem II.3].
- Corollary 8.4.2 part 1 is proved here, given Theorem 8.4.1. Part 2 is proved here except for the transfer of the lemmas of Volume 9, which is [U].
- Corollary 8.4.4 is proved here.
- Theorems 8.4.5 and 8.4.7 are proved in Volume 9 (Theorems 3.24.17 and 3.24.20) and repeated here.
- Remark 8.4.6 is proved in Volume 9, Proposition 3.24.22. Remark 8.4.8 collects cited results and one claim marked [U].
- None of these results is in Lean. Issue tamnd/singularity-handbook#1273 tracks Corollary 8.4.2.

### Notes and references

- [CLS] D. Cox, J. Little, H. Schenck, Toric Varieties, AMS (2011). Used: Theorem 11.1.9, toric resolution.
- [CP08] V. Cossart, O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Used: Proposition 4.2, through [CP19].
- [CP15] V. Cossart, O. Piltant, Characteristic polyhedra of singularities without completion, Math. Ann. 361 (2015), 157-167. Used: Theorem II.3, through [CP19].
- [CP19] V. Cossart, O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Proposition 4.4, Lemma 4.5, Proposition 4.6, Steps 3 and 4.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127. Used: Sections 15 to 17, for the route.
- [Ful93] W. Fulton, Introduction to Toric Varieties, Princeton University Press (1993). Used: the conventions for fans.
- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves, Oxford University Press (2002). Used: Theorem 8.1.24.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Section 32, excellent rings.
- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944), 472-542. Used: p. 539, as cited by [CP19].
- [Stacks] The Stacks project. Used: Tag 0805, blowing up commutes with flat base change.
- The page numbers of [CP08] were not checked against the paper for this edition [U].
