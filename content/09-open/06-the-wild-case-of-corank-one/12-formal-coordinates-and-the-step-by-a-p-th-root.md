---
title: Formal coordinates of a rational complete field, and elements that give a rational step
nodes: []
sources: [Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Formal coordinates of a rational complete field, and elements that give a rational step

Section 6.11 reduced HR($F$) for the fields of the Setting to the step by a $p$-th root (UP), and it stated (UP) as the open Problem 6.11.13. This section continues the study of the set $\mathcal{S}$ of the elements that give a rational step. It shows that the open case is a class of complete fields with a value group that is not finitely generated (Proposition 6.12.1 and Corollary 6.12.2). It embeds a power series ring in each rational complete field of the analytic regime (Lemma 6.12.3), and it uses the coordinate systems of this ring to find new elements of $\mathcal{S}$: monomials times units (Proposition 6.12.7), elements of order one (Proposition 6.12.9), and the elements of the closure of $k(X)$ (Proposition 6.12.10). It reduces the problem to polynomials (Proposition 6.12.11), and it gives one step through a good ring (Proposition 6.12.13). Then it gives three other forms of the problem: by differentials (Lemma 6.12.15), by density, and by intermediate fields (Proposition 6.12.16). It states the problem in the reduced form as Problem 6.12.17.

This section does not solve Problem 6.11.13. It does not prove HR($F$) for a field with $d = m + 1$ for which HR($F$) was open. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The setting of this section

We use the notation of Section 6.11: the facts (F1) to (F5) of Section 6.1, the facts (P1) to (P3), rational complete fields and rational coordinate systems (Definition 6.11.7), the set $\mathcal{S}$, the constant $C_s$ and the distance $\operatorname{dist}$. Unless we say otherwise, $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, $\nu$ is its valuation, and $\Gamma = \Gamma_{\mathbb{F}}$ is its value group. The field $k$ is algebraically closed of characteristic $p$, so $k = k^p$.

We add one fact on $p$-th powers.

- (P4) Let $L$ be a field of characteristic $p$, let $y \in L^\times$, and let $a$ be an integer prime to $p$. Then $L^p(y^a) = L^p(y)$. Indeed, $y^a \in L^p(y)$. Choose integers $a'$ and $b'$ with $aa' + pb' = 1$. Then $y = (y^a)^{a'}(y^{b'})^p \in L^p(y^a)$.

### The open class

**Proposition 6.12.1 (the index after a step, and the known class).** Let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$, and let $\Gamma'$ be the value group of $\mathbb{F}(s^{1/p})$.

1. $[\Gamma' : p\Gamma'] = [\Gamma : p\Gamma]$. So $\dim_{\mathbb{F}_p}\Gamma'/p\Gamma' = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$.
2. If $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$, then $s \in \mathcal{S}$. So in this case $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$.

Status: a claim with a written proof. Part 2 depends on Theorem 5.1.1. When $\Gamma$ is not finitely generated, Theorem 5.1.1 uses Theorem 3.47.2 in case (a), through Proposition 3.50.7 (Section 5.1, the quoted input, item 7), and the project knows no literature support for this case. Part 2 uses Proposition 3.50.7 only in the direction from statement 1 to statement 3, through Lemma 3.50.6 and Proposition 3.50.5. Part 2 is the content of Remark 6.11.14, parts 1 and 3, in the language of complete fields. The proposition had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: part 1 is proved in Lean as `Singularity.T3StepCriterion.relIndex_valueGroup_eq` (tamnd/singularity-lean#690, Section 7.9). Part 2 is proved in Lean when $\Gamma$ is finitely generated, by the theorem `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834, release 0.8.7 of the Lean package). This theorem has no named hypothesis, and it depends only on the axioms `propext`, `Classical.choice` and `Quot.sound`. Its proof is the proof of part 2 below, with Target T1 in the place of Theorem 5.1.1 and Proposition 3.50.7. Target T1 is Theorem 4.1.1, and in Lean it is `T1PropertyM.exists_support_of_isValueBasis`. The Lean proof applies it to the function field $K = k(T^p, X^p, g_0) = R^p(g_0)$, which is the image of $R'$ under the Frobenius map and is dense in $\mathbb{F}^p(g_0)$. So, when $\Gamma$ is finitely generated, part 2 does not depend on Theorem 5.1.1. When $\Gamma$ is not finitely generated, the conclusion $s \in \mathcal{S}$ follows in Lean from (UP$_m$), which Lean proves by another route with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035, Section 7.12). This Lean proof does not use Theorem 5.1.1 or the condition $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$. The proof below is not in Lean for such $\Gamma$, and it depends on Theorem 5.1.1 as the status says. Section 7.12 gives the Lean proof in more detail (Proposition 7.12.27).

*Proof.* (1) By (P2), $\Gamma \subseteq \Gamma'$, and $p\Gamma' \subseteq \Gamma$, because the $p$-th power of each element of $\mathbb{F}(s^{1/p})$ lies in $\mathbb{F}$. By (F4), $[\Gamma' : \Gamma] \le p$. The groups $\Gamma$ and $\Gamma'$ are torsion free of rational rank $m$, so $\Gamma/p\Gamma$ and $\Gamma'/p\Gamma'$ are finite by Lemma 3.55.6, part 1. We have $p\Gamma \subseteq p\Gamma' \subseteq \Gamma \subseteq \Gamma'$. So $[\Gamma' : p\Gamma] = [\Gamma' : \Gamma][\Gamma : p\Gamma] = [\Gamma' : p\Gamma'][p\Gamma' : p\Gamma]$. Multiplication by $p$ is an isomorphism $\Gamma' \to p\Gamma'$ that maps $\Gamma$ onto $p\Gamma$, so $[p\Gamma' : p\Gamma] = [\Gamma' : \Gamma]$. This index is finite and not $0$, so we can cancel it, and $[\Gamma : p\Gamma] = [\Gamma' : p\Gamma']$.

(2) Let $(T, X)$ be a rational coordinate system, and put $R = k(T, X)$. By Lemma 6.11.9, part 4, there is $g_0 \in R$ with $g_0 \notin R^p$ such that $R' = R(g_0^{1/p})$ is in the Setting with $d(R') = m + 1$, its completion is $\mathbb{F}(g_0^{1/p})$, and $\mathbb{F}(s^{1/p})$ is isomorphic to $\mathbb{F}(g_0^{1/p})$ as a valued field over $k$. Such an isomorphism keeps the values, so $\mathbb{F}(g_0^{1/p})$ has the value group $\Gamma'$. By Lemma 3.45.5, part 2, $\Gamma_{R'} = \Gamma'$. By part 1, $\dim_{\mathbb{F}_p}\Gamma_{R'}/p\Gamma_{R'} = m$. The field $R'$ is in the Setting, so Theorem 5.1.1 gives M($R'$). Proposition 3.50.7, from statement 1 to statement 3, gives HR($R'$). By Theorem 6.11.8, part 1, $\mathbb{F}(g_0^{1/p})$ is a rational complete field of rational rank $m$. The isomorphism maps a rational coordinate system to a rational coordinate system, as in the proof of Theorem 7.4.9, part 2. So $s \in \mathcal{S}$. $\square$

We say that $\mathbb{F}$ is in the *open class* if $\dim_{\mathbb{F}_p}\Gamma/p\Gamma < m$.

**Corollary 6.12.2 (the open class).** Let $m \ge 1$.

1. (UP) holds for this $m$ if and only if $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ for each field $\mathbb{F}$ of the open class with this $m$.
2. If $\mathbb{F}$ is in the open class, then $\Gamma$ is not finitely generated.
3. Let $\mathbb{F}$ be in the open class, let $(T, X)$ be a rational coordinate system, and put $\Gamma_0 = \bigoplus_i\mathbb{Z}\nu(X_i)$. Then $\Gamma/\Gamma_0$ is a torsion group, and its $p$-primary part is infinite.

Status: a claim with a written proof. Part 1 depends on Proposition 6.12.1, part 2, with its status. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) By Lemma 3.55.6, part 1, $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \le m$ for each $\mathbb{F}$. If the dimension is $m$, then $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ by Proposition 6.12.1, part 2. In the notation of Section 6.11, (UP) says that $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ for each $\mathbb{F}$.

(2) If $\Gamma$ is finitely generated, then $\Gamma \cong \mathbb{Z}^m$ by Lemma 3.55.6, part 4, and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$.

(3) The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$, and $\Gamma$ has the rational rank $m$, so $\Gamma/\Gamma_0$ is a torsion group. Let $P$ be its $p$-primary part, and let $\Gamma_1 \subseteq \Gamma$ be the preimage of $P$. Assume that $P$ is finite. Then $\Gamma_1$ is finitely generated, and it has the rational rank $m$, because $\Gamma_0 \subseteq \Gamma_1$. By Lemma 3.55.6, part 4, $\Gamma_1$ is free of rank $m$. Let $\gamma_1, \dots, \gamma_m$ be a basis. They are linearly independent over $\mathbb{Q}$. The group $\Gamma/\Gamma_1$ is isomorphic to $(\Gamma/\Gamma_0)/P$. A torsion abelian group is the direct sum of its primary parts, so each element of $(\Gamma/\Gamma_0)/P$ has a finite order prime to $p$. Lemma 5.1.2 with these $\gamma_i$ gives $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$, which is false. So $P$ is infinite. $\square$

Example. Let $m = 3$, and let $F = k(x_1, x_2, x_3, t)$ be the field of Corollary 6.10.17. That corollary gives that $F$ is in the Setting, $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$, $s = 2$ and $d = 4$. The field $F$ has the transcendence degree 4 and four generators, so $x_1, x_2, x_3, t$ are algebraically independent over $k$. The values $\nu(x_i) = \gamma_i$, with $\gamma_1 = 1$, are linearly independent over $\mathbb{Q}$, and $F$ is dense in $\hat F$. By Lemma 3.45.5, part 2, $\hat F$ has the value group $\Gamma_F$ and the residue field $k$. So $\hat F$ is a rational complete field of rational rank 3 with the rational coordinate system $(t, x)$. It is of the analytic regime because $d = 4$, and it is in the open class because $s = 2 < 3$.

### Positive coordinate systems and the power series ring

A rational coordinate system $\zeta = (\zeta_0, \dots, \zeta_m) = (T, X_1, \dots, X_m)$ is *positive* if $\nu(\zeta_i) > 0$ for each $i$. Each rational coordinate system gives a positive one that generates the same field over $k$. The values $\nu(X_i)$ are not $0$, because they are linearly independent over $\mathbb{Q}$. If $\nu(X_i) < 0$, replace $X_i$ by $X_i^{-1}$. If $\nu(T) < 0$, replace $T$ by $T^{-1}$. If $\nu(T) = 0$, let $\lambda \in k$ be the residue of $T$, and replace $T$ by $T - \lambda$. This element is not $0$, because $T$ is transcendental over $k$, and its value is positive. The new family generates the field $k(T, X)$, so its $m + 1$ elements are algebraically independent over $k$, and the new values of the $X_i$ are linearly independent over $\mathbb{Q}$. For a positive system we put $\mu = \min_i\nu(\zeta_i) > 0$.

Let $A = k[[Y_0, \dots, Y_m]]$ be the ring of formal power series, and let $\mathfrak{m}$ be its maximal ideal. For $f = \sum_\alpha a_\alpha Y^\alpha \in A$ and $n \ge 0$ let $f_{\le n} = \sum_{|\alpha| \le n}a_\alpha Y^\alpha$.

**Lemma 6.12.3 (the embedding of the power series ring).** Let $\zeta$ be a positive rational coordinate system of $\mathbb{F}$.

1. There is exactly one homomorphism of $k$-algebras $\varepsilon \colon A \to \mathbb{F}$ with $\varepsilon(Y_i) = \zeta_i$ for each $i$ and $\nu(\varepsilon(f)) \ge n\mu$ for each $n$ and each $f \in \mathfrak{m}^n$. It is $\varepsilon(f) = \lim_n f_{\le n}(\zeta)$.
2. The map $\varepsilon$ is injective.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

Lean: part 1 is `Singularity.T3PowerSeriesEmbedding.embedding`, with `existsUnique_embedding` and `valuation_embedding_le` (tamnd/singularity-lean#894). The same module proves `map_powerSeriesRing`: an automorphism $\psi$ of the valued field over $k$ maps $k[[\zeta]]$ onto $k[[\psi \circ \zeta]]$. No named hypothesis. Part 2 is not in Lean. It needs the structure theorem of Cohen and the dimension of $k[[Y]]$, which are not in Mathlib.

*Proof.* (1) A polynomial $h \in k[Y]$ in $\mathfrak{m}^n$ is a sum of terms $cY^\alpha$ with $|\alpha| \ge n$, so $\nu(h(\zeta)) \ge n\mu$. For $f \in A$ the difference $f_{\le n+1}(\zeta) - f_{\le n}(\zeta)$ has the value at least $(n + 1)\mu$. So the sequence $(f_{\le n}(\zeta))$ is a Cauchy sequence, and it has a limit $\varepsilon(f)$ in the complete field $\mathbb{F}$. The map $\varepsilon$ is $k$-linear. For $f, g \in A$ the polynomial $(fg)_{\le n} - f_{\le n}g_{\le n}$ lies in $\mathfrak{m}^{n+1}$, so $\nu((fg)_{\le n}(\zeta) - f_{\le n}(\zeta)g_{\le n}(\zeta)) \ge (n + 1)\mu$, and in the limit $\varepsilon(fg) = \varepsilon(f)\varepsilon(g)$. If $f \in \mathfrak{m}^n$, then each $f_{\le l}$ lies in $\mathfrak{m}^n$, so $\nu(f_{\le l}(\zeta)) \ge n\mu$ for each $l$, and so $\nu(\varepsilon(f)) \ge n\mu$. Let $\varepsilon'$ be a second map with these properties. It agrees with $\varepsilon$ on $k[Y]$. For $f \in A$ we have $f - f_{\le n} \in \mathfrak{m}^{n+1}$, so $\nu(\varepsilon'(f) - f_{\le n}(\zeta)) \ge (n + 1)\mu$. So $\varepsilon'(f) = \lim_n f_{\le n}(\zeta) = \varepsilon(f)$.

(2) The image of $\varepsilon$ is a subring of a field, so the kernel $H$ of $\varepsilon$ is a prime ideal. Assume that $H \ne 0$. Then $B = A/H$ is a complete local domain with the residue field $k$, and its dimension $e$ is at most $m$, because $\operatorname{ht}H \ge 1$ and $\dim A = m + 1$. By the structure theorem of Cohen [Mat, Theorem 29.4], $B$ is a finite module over a subring $B_0 \cong k[[z_1, \dots, z_e]]$. If $e = 0$, then $B$ is a domain of finite dimension over $k$, so $B = k$. Let $L_0$ and $L$ be the fraction fields of $B_0$ and $B$. Then $L$ is finite over $L_0$. The ring $k[[z]]$ is a free module over $k[[z]]^p = k[[z_1^p, \dots, z_e^p]]$ with the basis $z^\beta$, $\beta \in \{0, \dots, p - 1\}^e$, because $k$ is perfect. So $[L_0 : L_0^p] = p^e$, and $[L : L^p] = p^e$ by Lemma 6.2.1. Let $\ell$ be a $p$-basis of $L$. It has $e$ elements. The map $\varepsilon$ gives an embedding of $L$ in $\mathbb{F}$, and we identify $L$ with its image. Put $E = \mathbb{F}^p(\ell)$. Then $[E : \mathbb{F}^p] \le p^e$. The field $\mathbb{F}^p$ is complete by (P1), so $E$ is complete by (F1), and so it is closed in $\mathbb{F}$. It contains $L^p(\ell) = L$, so it contains $k$ and $\zeta$, and so it contains the dense subfield $k(\zeta)$. So $E = \mathbb{F}$, and $[\mathbb{F} : \mathbb{F}^p] \le p^e \le p^m$. This is false, because $\mathbb{F}$ is of the analytic regime. So $H = 0$. $\square$

We write $k[[\zeta]] = k[[T, X]]$ for the image $\varepsilon(A)$. It is a local ring isomorphic to $A$, its elements have values at least $0$, and the elements of its maximal ideal $\varepsilon(\mathfrak{m})$ have values at least $\mu$. A *regular system of parameters* of $k[[T, X]]$ is a family of $m + 1$ elements that generates $\varepsilon(\mathfrak{m})$.

**Proposition 6.12.4 (formal coordinates).** Let $\zeta = (T, X)$ be a positive rational coordinate system of $\mathbb{F}$, and let $\zeta' = (T', X'_1, \dots, X'_m)$ be a regular system of parameters of $k[[T, X]]$ such that $\nu(X'_1), \dots, \nu(X'_m)$ are linearly independent over $\mathbb{Q}$. Then $\zeta'$ is a positive rational coordinate system of $\mathbb{F}$, and $k[[T', X']] = k[[T, X]]$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $\varepsilon$ be the map of Lemma 6.12.3 for $\zeta$, and let $\eta_i = \varepsilon^{-1}(\zeta'_i) \in \mathfrak{m}$. The family $\eta$ generates $\mathfrak{m}$. Let $\varphi \colon A \to A$ be the map of $k$-algebras with $Y_i \mapsto \eta_i$. As in Step 1 of the proof of Proposition 3.50.5, $\varphi$ is surjective [Mat, Theorem 8.4], and its kernel is a prime ideal; if the kernel were not $0$, the dimension of $A$ would be smaller than $m + 1$. So $\varphi$ is an isomorphism. Put $\varepsilon' = \varepsilon \circ \varphi$. It is an injective homomorphism of $k$-algebras with $\varepsilon'(Y_i) = \zeta'_i$, and its image is $\varepsilon(A) = k[[T, X]]$.

The elements $\zeta'_i$ lie in $\varepsilon(\mathfrak{m})$, so their values are positive. Put $\mu' = \min_i\nu(\zeta'_i)$. Each $f \in \mathfrak{m}^n$ is a finite sum $\sum_{|\alpha| = n}Y^\alpha g_\alpha$ with $g_\alpha \in A$. So $\varepsilon'(f) = \sum_\alpha\zeta'^\alpha\varepsilon'(g_\alpha)$, and $\nu(\varepsilon'(f)) \ge n\mu'$, because $\nu(\varepsilon'(g_\alpha)) \ge 0$. So $\varepsilon'(f) = \lim_n f_{\le n}(\zeta')$ for each $f \in A$, by the uniqueness proof of Lemma 6.12.3, part 1, which uses only these properties.

A polynomial relation among the $\zeta'_i$ over $k$ would be a nonzero element of the kernel of $\varepsilon'$. So the $\zeta'_i$ are algebraically independent over $k$. Each $\zeta_i$ is $\varepsilon'(\varphi^{-1}(Y_i))$, so it is a limit of polynomials in $\zeta'$. The closure of $k(\zeta')$ in $\mathbb{F}$ is a subfield, so it contains $k(\zeta)$, which is dense. So $k(\zeta')$ is dense in $\mathbb{F}$. With the hypothesis on the values, $\zeta'$ is a positive rational coordinate system. The map $\varepsilon'$ has the properties of Lemma 6.12.3, part 1, for $\zeta'$, so it is the embedding for $\zeta'$, and $k[[T', X']] = \varepsilon'(A) = k[[T, X]]$. $\square$

**Remark 6.12.5 (three sources of coordinate systems).** Let $\zeta = (T, X)$ be a rational coordinate system of $\mathbb{F}$.

1. If $\zeta$ is positive, Proposition 6.12.4 gives a positive rational coordinate system from each regular system of parameters $(T', X')$ of $k[[T, X]]$ with $\nu(X')$ linearly independent over $\mathbb{Q}$.
2. Let $(T', X')$ be a family of $m + 1$ elements with $k(T', X') = k(T, X)$ and with $\nu(X')$ linearly independent over $\mathbb{Q}$. Then $(T', X')$ is a rational coordinate system, because its elements generate a field of transcendence degree $m + 1$ that is dense in $\mathbb{F}$. For example, let $B$ be a basis of $\mathbb{Z}^{m+1}$, and let $\zeta'_j = \zeta^{B_j}$. Then $k(\zeta') = k(\zeta)$, and we can choose the index $j_0$ of $T'$ such that the other $m$ values are linearly independent over $\mathbb{Q}$, as in the proof of Lemma 6.12.6.
3. The parameters of a good ring of a dense subfield of $\mathbb{F}$ that is in the Setting give positive rational coordinate systems (Lemma 6.12.12).

Status: a remark. Parts 1 and 3 restate Proposition 6.12.4 and Lemma 6.12.12. Part 2 is elementary. The remark had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

### Monomials

**Lemma 6.12.6 (monomials).** Let $\zeta$ be a rational coordinate system of $\mathbb{F}$, and let $v \in \mathbb{Z}^{m+1}$ with $v \notin p\mathbb{Z}^{m+1}$. Then $\zeta^v \in \mathcal{S}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $n > 0$ be the greatest common divisor of the entries of $v$, and write $v = nv_0$. Some entry of $v$ is not divisible by $p$, so $p \nmid n$. The vector $v_0$ is primitive, so it is the first vector of a basis $v_0, v_1, \dots, v_m$ of $\mathbb{Z}^{m+1}$. Put $Y_j = \zeta^{v_j}$. Then $k(Y) = k(\zeta)$, because the basis is invertible over $\mathbb{Z}$. The values $\nu(\zeta_0), \dots, \nu(\zeta_m)$ span a $\mathbb{Q}$-vector space $V$ of dimension $m$, and the values $\nu(Y_0), \dots, \nu(Y_m)$ span the same space $V$. So there is an index $j_0$ such that the $m$ values $\nu(Y_j)$ with $j \ne j_0$ are linearly independent over $\mathbb{Q}$. Put $T' = Y_{j_0}$, and let $X'$ be the other $Y_j$. By Remark 6.12.5, part 2, $(T', X')$ is a rational coordinate system. By Proposition 6.11.11, part 4, for this system, $Y_0 \in \mathcal{S}$. Now $\zeta^v = Y_0^n$, and $\mathbb{F}^p(\zeta^v) = \mathbb{F}^p(Y_0)$ by (P4). So $\zeta^v \notin \mathbb{F}^p$, and $\zeta^v \in \mathcal{S}$ by Proposition 6.11.11, part 3. $\square$

**Proposition 6.12.7 (a monomial times a unit).** Let $\zeta$ be a positive rational coordinate system of $\mathbb{F}$, let $v \in \mathbb{Z}^{m+1}$ with $v \notin p\mathbb{Z}^{m+1}$, let $u$ be a unit of $k[[\zeta]]$, and let $b, c \in \mathbb{F}$ with $c \ne 0$. Then $s = b^p + c^p\zeta^vu \in \mathcal{S}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* By Proposition 6.11.11, part 3, it is enough to show that $g = \zeta^vu \in \mathcal{S}$. Choose $i$ with $p \nmid v_i$, and choose $a \in \{1, \dots, p - 1\}$ with $av_i \equiv 1$ modulo $p$. Write $av_i = 1 + pq$ with $q \in \mathbb{Z}$. Put $\zeta'_i = \zeta_iu^a$ and $\zeta'_j = \zeta_j$ for $j \ne i$. The element $u^a$ is a unit of $k[[\zeta]]$, so $\zeta'$ generates the maximal ideal, and it is a regular system of parameters. The elements $u$ and $u^{-1}$ lie in $k[[\zeta]]$, so $\nu(u) = 0$, and $\nu(\zeta'_j) = \nu(\zeta_j)$ for each $j$. By Proposition 6.12.4, $\zeta'$ is a positive rational coordinate system. Now $\zeta'^{av} = \zeta^{av}u^{a \cdot av_i} = \zeta^{av}u^au^{apq}$, so $g^a = \zeta^{av}u^a = \zeta'^{av}(u^{-aq})^p$. The vector $av$ is not in $p\mathbb{Z}^{m+1}$, because its entry $av_i$ is $1 + pq$. By Lemma 6.12.6 for $\zeta'$, $\zeta'^{av} \in \mathcal{S}$. By Proposition 6.11.11, part 3, $g^a \in \mathcal{S}$. By (P4), $\mathbb{F}^p(g^a) = \mathbb{F}^p(g)$, so $g \in \mathcal{S}$ by part 3 again. $\square$

**Remark 6.12.8 (values in $p\Gamma$).** Proposition 6.12.7 does not ask that $\nu(\zeta^v) \notin p\Gamma$. If $\nu(\zeta^v) \in p\Gamma$, Proposition 6.11.11, part 5, with $b = 0$ does not apply to $\zeta^vu$. For example, let $\hat F$ be the field of the example after Corollary 6.12.2. Then $\nu(x_1) = 1 = p \cdot (1/p)$ with $1/p \in \Gamma_F$, so $\nu(x_1) \in p\Gamma_F$, and $x_1 \in \mathcal{S}$ by Lemma 6.12.6 or by Proposition 6.11.11, part 4. We do not know whether Proposition 6.12.7 gives an element $s \in \mathcal{S}$ with $\nu(s - b^p) \in p\Gamma$ for each $b \in \mathbb{F}$, that is, by Lemma 6.11.12, an element whose distance to $\mathbb{F}^p$ is not attained.

Status: a remark. The example is new in this text and had no check by a second person.

This statement is not in Lean.

### Order one, and the closure of k(X)

Let $\zeta = (T, X)$ be a positive rational coordinate system, and let $\varepsilon$ be its embedding. The group $\Gamma$ has the rational rank $m$, and the values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$, so $\nu(T) = \sum_iq_i\nu(X_i)$ with unique $q_i \in \mathbb{Q}$. For $s \in k[[T, X]]$ we write $s = \varepsilon(f)$ with $f \in A$, and we speak of the coefficients of $f$ as the coefficients of $s$.

**Proposition 6.12.9 (order one).** Let $\zeta = (T, X)$ and $q_i$ be as above, let $s \in k[[T, X]]$, and let $\lambda \in k$ be the constant coefficient of $s$.

1. If the coefficient of $T$ in $s$ is not $0$, then $s \in \mathcal{S}$.
2. If the coefficient of $X_i$ in $s$ is not $0$ for an $i$ with $q_i \ne 0$, then $s \in \mathcal{S}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* A family of $m + 1$ elements of $\mathfrak{m}$ whose linear parts are linearly independent over $k$ has classes that form a basis of $\mathfrak{m}/\mathfrak{m}^2$, so it generates $\mathfrak{m}$ by the lemma of Nakayama. The same holds in $k[[T, X]]$ through $\varepsilon$.

(1) The linear part of $s - \lambda$ has a nonzero coefficient of $T$. So $(s - \lambda, X_1, \dots, X_m)$ is a regular system of parameters of $k[[T, X]]$, and the values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. By Proposition 6.12.4 it is a rational coordinate system. By Proposition 6.11.11, part 4, $s - \lambda \in \mathcal{S}$. Now $\lambda = (\lambda^{1/p})^p$ with $\lambda^{1/p} \in k$, so $s \in \mathcal{S}$ by Proposition 6.11.11, part 3.

(2) Let $\zeta'$ be the family with $T' = s - \lambda$, $X'_i = T$ and $X'_j = X_j$ for $j \ne i$. Its linear parts are linearly independent, so it is a regular system of parameters. The value $\nu(T) = \sum_jq_j\nu(X_j)$ with $q_i \ne 0$ is not in the $\mathbb{Q}$-span of the values $\nu(X_j)$ with $j \ne i$. So the values $\nu(X'_1), \dots, \nu(X'_m)$ are linearly independent over $\mathbb{Q}$. As in part 1, Proposition 6.12.4 and Proposition 6.11.11, parts 4 and 3, give $s \in \mathcal{S}$. $\square$

Proposition 6.12.9 does not cover an element $s$ whose linear part $s - \lambda$ has nonzero coefficients only at the $X_i$ with $q_i = 0$, and it does not cover an element with no linear part. We know no general choice of coordinates that reaches the hypothesis of the proposition.

**Proposition 6.12.10 (the closure of $k(X)$).** Let $\zeta = (T, X)$ be a positive rational coordinate system, let $K = k(X_1, \dots, X_m) \subseteq \mathbb{F}$, and let $\hat K$ be the closure of $K$ in $\mathbb{F}$. Then $\hat K \setminus \mathbb{F}^p \subseteq \mathcal{S}$.

Status: a claim with a written proof. The statement had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof here first moves $s$ into $k[X]$, and this shorter form of the proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $s \in \hat K$ with $s \notin \mathbb{F}^p$. The field $K$ is dense in $\hat K$, so by Lemma 3.45.5, part 4, there is $s' \in K$ with $\nu(s' - s) > C_s$. By Proposition 6.11.11, part 2, $s' = \varphi(s)$ for an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$. So $s' \notin \mathbb{F}^p$, and $s \in \mathcal{S}$ if and only if $s' \in \mathcal{S}$, by Proposition 6.11.11, part 1. Write $s' = P/Q$ with $P, Q \in k[X]$ and $Q \ne 0$. Then $s' = Q^{-p}PQ^{p-1}$, and $PQ^{p-1} \notin \mathbb{F}^p$. By Proposition 6.11.11, part 3, it is enough to show that each $s \in k[X]$ with $s \notin \mathbb{F}^p$ lies in $\mathcal{S}$.

Let $s = \sum_\gamma c_\gamma X^\gamma$ be such a polynomial, with $\gamma \in \mathbb{N}^m$. The map $\gamma \mapsto \nu(X^\gamma) = \sum_i\gamma_i\nu(X_i)$ is injective on $\mathbb{Z}^m$, so distinct monomials have distinct values. Put $b_0 = \sum_{\gamma \in p\mathbb{Z}^m}c_\gamma^{1/p}X^{\gamma/p}$ and $s_1 = s - b_0^p = \sum_{\gamma \notin p\mathbb{Z}^m}c_\gamma X^\gamma$. Then $s_1 \ne 0$, because $s \notin \mathbb{F}^p$. Let $\gamma_0$ be the exponent of the term of $s_1$ with the least value, and put $c = c_{\gamma_0}$. Then $s_1 = cX^{\gamma_0}(1 + w)$ with $w = \sum_jd_jX^{\delta_j}$, a finite sum with $d_j \in k^\times$, $\delta_j \in \mathbb{Z}^m$, $\delta_j \ne 0$ and $\nu(X^{\delta_j}) > 0$.

Order the group $\mathbb{Z}^m$ by the injective map $\gamma \mapsto \nu(X^\gamma)$ to $\mathbb{R}$. With this order it is an ordered group isomorphic to $\mathbb{Z}^m$, and each $\delta_j$ is positive. Volume 5, Lemma 2.1.4, the lattice lemma, with the finite set $D = \{\delta_j\}$ gives a basis $e_1, \dots, e_m$ of $\mathbb{Z}^m$ with $\nu(X^{e_i}) > 0$ and $\delta_j = \sum_in_{ji}e_i$ with $n_{ji} \in \mathbb{N}$. Put $X'_i = X^{e_i}$. Then $k(T, X') = k(T, X)$, and the values $\nu(X'_i)$ are linearly independent over $\mathbb{Q}$, because the linear map $\gamma \mapsto \sum_i\gamma_i\nu(X_i)$ is injective on $\mathbb{Q}^m$. By Remark 6.12.5, part 2, $(T, X')$ is a positive rational coordinate system. Write $\gamma_0 = \sum_i\gamma'_ie_i$. The change of basis is invertible modulo $p$, so $\gamma' \notin p\mathbb{Z}^m$. Each $X^{\delta_j} = X'^{n_j}$ is a monomial in $X'$ with $n_j \in \mathbb{N}^m \setminus \{0\}$. So $1 + w$ is a polynomial in $X'$ with the constant term $1$, and it is a unit of $k[[T, X']]$. Now $s = b_0^p + (c^{1/p})^pX'^{\gamma'}(1 + w)$, and Proposition 6.12.7 for $(T, X')$ with $v = (0, \gamma')$ gives $s \in \mathcal{S}$. $\square$

The same holds for each rational coordinate system $(T', X')$ of $\mathbb{F}$, after it is made positive: the closure of $k(X')$ minus $\mathbb{F}^p$ lies in $\mathcal{S}$, and $T' \in \mathcal{S}$. We do not know whether the union of these closures and these elements $T'$, over all rational coordinate systems, is all of $\mathbb{F} \setminus \mathbb{F}^p$.

### Polynomials are enough, and a step through a good ring

**Proposition 6.12.11 (polynomials are enough).** Let $\zeta$ be a rational coordinate system of $\mathbb{F}$.

1. $k[\zeta] \cap \mathbb{F}^p = k[\zeta^p]$, where $\zeta^p = (\zeta_0^p, \dots, \zeta_m^p)$.
2. $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ if and only if each $s \in k[\zeta]$ with $s \notin k[\zeta^p]$ lies in $\mathcal{S}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) We have $k[\zeta^p] \subseteq \mathbb{F}^p$, because $k = k^p$. Let $P = \sum_\alpha c_\alpha\zeta^\alpha \in k[\zeta]$. Group the terms by the class $\beta \in \{0, \dots, p - 1\}^{m+1}$ of $\alpha$ modulo $p$. This gives $P = \sum_\beta a_\beta^p\zeta^\beta$ with $a_\beta = \sum_{\alpha \equiv \beta}c_\alpha^{1/p}\zeta^{(\alpha - \beta)/p}$. By Lemma 6.11.9, part 1, $\zeta$ is a $p$-basis of $\mathbb{F}$, so this is the expansion of (P3). If $P \in \mathbb{F}^p$, then $a_\beta = 0$ for each $\beta \ne 0$ by the uniqueness of the expansion. The $\zeta_i$ are algebraically independent over $k$, so $c_\alpha = 0$ for each $\alpha \notin p\mathbb{N}^{m+1}$. So $P \in k[\zeta^p]$.

(2) One direction is clear. Assume the condition, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. The field $k(\zeta)$ is dense, so there is $s' \in k(\zeta)$ with $\nu(s' - s) > C_s$. By Proposition 6.11.11, parts 2 and 1, $s' \notin \mathbb{F}^p$, and $s \in \mathcal{S}$ if and only if $s' \in \mathcal{S}$. Write $s' = P/Q$ with $P, Q \in k[\zeta]$ and $Q \ne 0$. Then $s' = Q^{-p}PQ^{p-1}$, and $PQ^{p-1} \in k[\zeta]$ is not in $\mathbb{F}^p$, so it is not in $k[\zeta^p]$. By the condition it lies in $\mathcal{S}$, and by Proposition 6.11.11, part 3, $s' \in \mathcal{S}$. $\square$

Let $\zeta = (T, X)$ be a rational coordinate system, and put $R = k(T, X)$. By Lemma 6.11.9, part 1, $R$ is in the Setting, $\hat R = \mathbb{F}$, and $d(R) = m + 1$. Statement 3 of Proposition 3.50.7 holds for $R$ with $x = X$ and $t = T$, because $R = k(X, T)$. So M($R$) holds by Proposition 3.50.7, from statement 3 to statement 1, and $R$ has good rings. This step uses Theorem 3.47.2, part 3, and when $\Gamma$ is not finitely generated it uses Theorem 3.47.2 in case (a). By Corollary 6.12.2, part 2, this is the case for each field of the open class.

**Lemma 6.12.12 (a good ring lies in the power series ring).** Let $F \subseteq \mathbb{F}$ be a dense subfield that is in the Setting, and let $S$ be a good ring of $F$ with the parameters $(x, t)$. Then $(t, x)$ is a positive rational coordinate system of $\mathbb{F}$, $S \subseteq k[[t, x]]$, and each unit of $S$ is a unit of $k[[t, x]]$.

Status: a claim with a written proof. The statement had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof here uses the completion of $S$; this form of the proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* By Proposition 3.50.5, the elements $x, t$ are algebraically independent over $k$, and $k(x, t) \subseteq F \subseteq k(x, t)^h$. The part of the proof of Proposition 3.50.5 that gives these facts (Steps 1 to 6) does not use Theorem 3.47.2. By Theorem 6.11.2, part 1, $k(x, t)$ is dense in $\hat F$. Here $\hat F = \mathbb{F}$, because $F$ is dense in the complete field $\mathbb{F}$. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. The ring $S$ is dominated by $\nu$, so the parameters have positive values. So $(t, x)$ is a positive rational coordinate system. Let $\mu'$ be the least value of the parameters, and let $\varepsilon'$ be the embedding of Lemma 6.12.3 for $(t, x)$, with $Y_0 \mapsto t$ and $Y_i \mapsto x_i$.

Let $\varphi \colon A \to \hat S$ be the isomorphism of Step 1 of the proof of Proposition 3.50.5, with $Y_0 \mapsto t$ and $Y_i \mapsto x_i$. Here $\hat S$ is the completion of $S$, the inverse limit of the rings $S/\mathfrak{m}_S^n$. Let $f \in S$, and let $G = \varphi^{-1}(f) \in A$. Then $G - G_{\le n-1} \in \mathfrak{m}^n$, so $f - G_{\le n-1}(t, x) = \varphi(G - G_{\le n-1})$ lies in $(t, x)^n\hat S$. This ideal maps to $0$ in $S/\mathfrak{m}_S^n$. The element $f - G_{\le n-1}(t, x)$ lies in $S$, and its image in $S/\mathfrak{m}_S^n$ is $0$, so it lies in $\mathfrak{m}_S^n$. This ideal is generated by the monomials of degree $n$ in $(t, x)$, and the elements of $S$ have values at least $0$. So $\nu(f - G_{\le n-1}(t, x)) \ge n\mu'$, and $f = \lim_nG_{\le n}(t, x) = \varepsilon'(G)$. So $S \subseteq k[[t, x]]$. The constant coefficient $G(0)$ is the residue of $f$ in $S/\mathfrak{m}_S = k$. If $f$ is a unit of $S$, then $G(0) \ne 0$, so $G$ is a unit of $A$, and $f$ is a unit of $k[[t, x]]$. $\square$

**Proposition 6.12.13 (one step through a good ring).** Let $\zeta = (T, X)$ and $R = k(T, X)$ be as above, and let $s \in R$ with $s \notin \mathbb{F}^p$. Lemma 3.50.6 with $A = k$ and $Z = \{s\}$ gives a good ring $S$ of $R$ with parameters $(x, t)$, and $s = x^au$ with $a \in \mathbb{Z}^m$ and $u \in S^\times$.

1. If $a \notin p\mathbb{Z}^m$, then $s \in \mathcal{S}$.
2. Let $a = pa'$ with $a' \in \mathbb{Z}^m$, let $\lambda \in k^\times$ be the residue of $u$, and put $s_1 = u - \lambda \in \mathfrak{m}_S$. Then $s_1 \in R$, $s_1 \notin \mathbb{F}^p$, and $s = (\lambda^{1/p}x^{a'})^p + (x^{a'})^ps_1$. So $s \in \mathcal{S}$ if and only if $s_1 \in \mathcal{S}$, and $\nu(s - (\lambda^{1/p}x^{a'})^p) = \nu(s) + \nu(s_1) > \nu(s)$.
3. In the case of part 2, if $s_1$, as an element of $k[[t, x]]$, satisfies the hypothesis of Proposition 6.12.9, part 1 or part 2, for the system $(t, x)$, then $s \in \mathcal{S}$.

Status: a claim with a written proof. It depends on Proposition 3.50.7 and Lemma 3.50.6, and through them on Theorem 3.47.2, in case (a) when $\Gamma$ is not finitely generated. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $R$ is in the Setting and dense in $\mathbb{F}$, and it has M($R$). By Lemma 6.12.12, $(t, x)$ is a positive rational coordinate system, and $u$ is a unit of $k[[t, x]]$.

(1) Apply Proposition 6.12.7 to the system $(t, x)$, with $v = (0, a) \notin p\mathbb{Z}^{m+1}$, $b = 0$ and $c = 1$.

(2) The residue field of $S$ is $k$, and $u$ is a unit, so its residue $\lambda$ is not $0$, and $s_1 \in \mathfrak{m}_S \subseteq R$. The identity $s = x^{pa'}(\lambda + s_1) = (\lambda^{1/p}x^{a'})^p + (x^{a'})^ps_1$ is clear. If $s_1 \in \mathbb{F}^p$, then $s \in \mathbb{F}^p$, which is false. Proposition 6.11.11, part 3, gives the equivalence. We have $\nu(u) = 0$, so $\nu(s) = p\nu(x^{a'})$, and $\nu(s - (\lambda^{1/p}x^{a'})^p) = p\nu(x^{a'}) + \nu(s_1) = \nu(s) + \nu(s_1)$. Here $\nu(s_1) > 0$, because $S$ is dominated by $\nu$.

(3) By Lemma 6.12.12, $s_1 \in k[[t, x]]$. Proposition 6.12.9 gives $s_1 \in \mathcal{S}$, and part 2 gives $s \in \mathcal{S}$. $\square$

**Remark 6.12.14 (the iteration).** Let $s \in R$ with $s \notin \mathbb{F}^p$. Put $s_0 = s$, $b_0 = 0$ and $c_0 = 1$. Assume that $s = b_n^p + c_n^ps_n$ with $s_n \in R \setminus \mathbb{F}^p$, $b_n \in R$ and $c_n \in R^\times$. Apply Proposition 6.12.13 to $s_n$, with a good ring $S_n$, parameters $(x_n, t_n)$ and $s_n = x_n^{a_n}u_n$. If $a_n \notin p\mathbb{Z}^m$, or if part 3 applies, then $s_n \in \mathcal{S}$, so $s \in \mathcal{S}$, and we stop. Otherwise $a_n = pa'_n$, and part 2 gives $\lambda_n$ and $s_{n+1}$. Put $b_{n+1} = b_n + c_n\lambda_n^{1/p}x_n^{a'_n}$ and $c_{n+1} = c_nx_n^{a'_n}$. Both lie in $R$, and $s = b_{n+1}^p + c_{n+1}^ps_{n+1}$. Put $\sigma_n = \nu(s - b_n^p) = p\nu(c_n) + \nu(s_n)$. Then $\sigma_{n+1} = \sigma_n + \nu(s_{n+1}) > \sigma_n$, and $\sigma_n \le C_s$ by Proposition 6.11.11, part 6. If the step $n$ does not stop, then $\nu(s_n) = p\nu(x_n^{a'_n}) \in p\Gamma$, so $\sigma_n \in p\Gamma$. If the process stops, then $s \in \mathcal{S}$. So if $s \notin \mathcal{S}$, the process never stops, and the values $\sigma_n$ increase and stay below $C_s$. This agrees with Lemma 6.11.12, part 4. We know no invariant that becomes smaller at each step, and we do not know whether $\sup_n\sigma_n = \operatorname{dist}(s, \mathbb{F}^p)$.

Status: a remark with a written proof of each claim. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the dependence of Proposition 6.12.13.

This statement is not in Lean.

A sufficient condition. Assume that for each $s \in R$ with $s \notin \mathbb{F}^p$ there are a good ring $S$ of $R$ with parameters $(x, t)$, an element $b \in \mathbb{F}$ and an element $c \in \mathbb{F}^\times$ such that $c^{-p}(s - b^p)$ lies in $k[[t, x]]$ and has one of two forms: a monomial $t^{v_0}x^{v'}$ with $(v_0, v') \notin p\mathbb{Z}^{m+1}$ times a unit of $k[[t, x]]$, or an element that satisfies the hypothesis of Proposition 6.12.9 for the system $(t, x)$. Then $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. Indeed, by Lemma 6.12.12 the system $(t, x)$ is positive, Proposition 6.12.7 or Proposition 6.12.9 gives $c^{-p}(s - b^p) \in \mathcal{S}$, and Proposition 6.11.11, part 3, gives $s \in \mathcal{S}$. So $k[\zeta] \setminus k[\zeta^p] \subseteq \mathcal{S}$, and Proposition 6.12.11 gives the claim. We do not know whether this condition is also necessary.

### Other forms of the problem

Let $\zeta$ be a rational coordinate system. By Lemma 6.11.9, part 1, it is a $p$-basis of $\mathbb{F}$, so $\mathbb{F} \cong \mathbb{F}^p[Y]/(Y_0^p - \zeta_0^p, \dots, Y_m^p - \zeta_m^p)$. The derivation $\partial/\partial Y_i$ of $\mathbb{F}^p[Y]$ over $\mathbb{F}^p$ maps this ideal into itself, so it gives a derivation $\partial_i$ of $\mathbb{F}$ with $\partial_i(\zeta_j) = 1$ if $j = i$ and $0$ else. Each derivation $D$ of $\mathbb{F}$ is $0$ on $\mathbb{F}^p$, so $D = \sum_iD(\zeta_i)\partial_i$, and each family $(c_i)$ in $\mathbb{F}$ is $(D(\zeta_i))$ for the derivation $D = \sum_ic_i\partial_i$. For $g \in \mathbb{F}$ put $dg = \sum_i\partial_i(g)\,d\zeta_i$, a vector in the $\mathbb{F}$-vector space with the basis $d\zeta_0, \dots, d\zeta_m$. This space is the module of differentials $\Omega_{\mathbb{F}/\mathbb{F}^p} = \Omega_{\mathbb{F}/k}$ [Mat, Theorem 26.5], but we use only the definition above. For a derivation $D$ we have $D(g) = \sum_iD(\zeta_i)\partial_i(g)$. So $dg$ lies in the line $\mathbb{F}\,ds$ if and only if $D(g) = 0$ for each derivation $D$ with $D(s) = 0$, by linear algebra. This condition does not depend on $\zeta$.

**Lemma 6.12.15 (the line of $ds$).** Let $\zeta$ be a rational coordinate system of $\mathbb{F}$.

1. Let $s \in \mathbb{F}$ with $s \notin \mathbb{F}^p$. Then $ds \ne 0$, and $\mathbb{F}^p(s) = \{g \in \mathbb{F} : dg \in \mathbb{F}\,ds\}$. So whether $s \in \mathcal{S}$ depends only on the line $\mathbb{F}\,ds$.
2. Let $v \in \mathbb{Z}^{m+1}$ with $v \notin p\mathbb{Z}^{m+1}$, and put $\omega = \sum_iv_i\zeta_i^{-1}d\zeta_i$. If $s \in \mathbb{F} \setminus \mathbb{F}^p$ and $ds \in \mathbb{F}\omega$, then $s \in \mathcal{S}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.11.9, part 2, there is $j$ such that the family $\zeta'$ that we get from $\zeta$ when we replace $\zeta_j$ by $s$ is a $p$-basis. Let $\partial'_i$ be its derivations, as above. Then $\partial'_j(s) = 1$. The formula $D(g) = \sum_iD(\zeta_i)\partial_i(g)$ with $D = \partial'_j$ and $g = s$ shows that $ds \ne 0$. A derivation that is $0$ on $\mathbb{F}^p$ and on $s$ is $0$ on $\mathbb{F}^p(s)$, so $dg \in \mathbb{F}\,ds$ for each $g \in \mathbb{F}^p(s)$. Conversely, let $dg \in \mathbb{F}\,ds$. For $i \ne j$ we have $\partial'_i(s) = 0$, so $\partial'_i(g) = 0$. Expand $g = \sum_\beta a_\beta^p\zeta'^\beta$ as in (P3). Then $\partial'_i(g) = \sum_\beta\beta_ia_\beta^p\zeta'^{\beta - e_i}$, and this is again an expansion of the form (P3). By its uniqueness, $\beta_ia_\beta^p = 0$ for each $\beta$ with $\beta_i \ge 1$. Here $1 \le \beta_i \le p - 1$, so $a_\beta = 0$. This holds for each $i \ne j$. So $g = \sum_{l < p}a_{le_j}^ps^l \in \mathbb{F}^p(s)$. The last claim follows from Proposition 6.11.11, part 3.

(2) We have $\partial_i(\zeta^v) = v_i\zeta^v\zeta_i^{-1}$, so $d(\zeta^v) = \zeta^v\omega$. Some $v_i$ is not divisible by $p$, so $\omega \ne 0$, and $\zeta^v \notin \mathbb{F}^p$, because $dy = 0$ for $y \in \mathbb{F}^p$. Now $ds \ne 0$ lies in $\mathbb{F}\omega$, so $\mathbb{F}\,ds = \mathbb{F}\omega = \mathbb{F}\,d(\zeta^v)$. By part 1, $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta^v)$. Lemma 6.12.6 and Proposition 6.11.11, part 3, give $s \in \mathcal{S}$. $\square$

The case $v = e_0$ of part 2 is the condition $ds \in \mathbb{F}\,dT$, that is, $\mathbb{F}^p(s) = \mathbb{F}^p(T)$. This is the sufficient condition after Problem 6.11.13. Indeed, let $\varphi$ and $(T', X')$ be as there, with $\mathbb{F}^p(\varphi(s)) = \mathbb{F}^p(T')$. The automorphism $\varphi^{-1}$ maps $\mathbb{F}^p$ onto $\mathbb{F}^p$, and it maps $(T', X')$ to a rational coordinate system $(T'', X'')$, as in the proof of Proposition 7.4.28, part 1. So $\mathbb{F}^p(s) = \mathbb{F}^p(T'')$, and $ds \in \mathbb{F}\,dT''$. So that condition says: for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there is a rational coordinate system $(T'', X'')$ with $ds \in \mathbb{F}\,dT''$. The converse question is open: if $s \in \mathcal{S}$, is there a rational coordinate system $(T'', X'')$ of $\mathbb{F}$ with $ds \in \mathbb{F}\,dT''$?

The problem as a question on hypersurfaces. Let $R = k(T, X)$, and let $s \in k[T, X]$ with $s \notin k[T^p, X^p]$. By Proposition 6.12.11, part 1, $s \notin \mathbb{F}^p$, so $s \notin R^p$, and by (P2) the field $L = R(s^{1/p})$ is the function field of the hypersurface $W^p = s(T, X)$ in the affine space of dimension $m + 2$ over $k$. This hypersurface has the dimension $m + 1$. By Lemma 6.11.1, part 1, with $M = \mathbb{F}(s^{1/p})$, the field $L$ is in the Setting with $d(L) = m + 1$, and its completion is $\mathbb{F}(s^{1/p})$. By Theorem 6.11.8, part 1, HR($L$) holds if and only if $s \in \mathcal{S}$. By Proposition 3.50.7, HR($L$) holds if and only if $L$ has a good ring, with the dependence on Theorem 3.47.2 in case (a) that Section 6.11 names. By Lemma 3.45.5, part 2, and Proposition 6.12.1, part 1, $\dim_{\mathbb{F}_p}\Gamma_L/p\Gamma_L = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$. So for $m = 3$ and $\mathbb{F}$ in the open class, the problem asks for a good ring on hypersurfaces $W^p = s(T, X_1, X_2, X_3)$ of dimension 4, with the valuation that $\mathbb{F}$ gives.

The problem as a question on density. The set $\mathcal{S}$ is open and closed in $\mathbb{F} \setminus \mathbb{F}^p$ (Proposition 6.11.11, part 2). So $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ if and only if $\mathcal{S}$ is dense in $\mathbb{F} \setminus \mathbb{F}^p$. For one $s$ it is enough to find $s' \in \mathcal{S}$ with $\nu(s' - s) > C_s$. We do not know whether the elements of $\mathcal{S}$ that this section and Section 6.11 give are dense in $\mathbb{F} \setminus \mathbb{F}^p$.

### The intermediate field form and the problem

**Proposition 6.12.16 (the intermediate field form).** Let $m \ge 1$. Then (UP) holds for this $m$ if and only if the following holds: for each rational complete field $\mathbb{F}$ of rational rank $m$ of the analytic regime, each field $E$ with $\mathbb{F}^p \subseteq E \subseteq \mathbb{F}$, with the restriction of $\nu$, is a rational complete field of rational rank $m$.

Status: a claim with a written proof. It is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Assume (UP), and let $\mathbb{F}$ and $E$ be as above. First, $\mathbb{F}^p$ is a rational complete field of rational rank $m$ of the analytic regime. The Frobenius map $\operatorname{Fr} \colon \mathbb{F} \to \mathbb{F}^p$ is an isomorphism of fields with $\nu(\operatorname{Fr}(z)) = p\nu(z)$. It is not $k$-linear, so we check the conditions directly. The field $\mathbb{F}^p$ is complete by (P1), and it contains $k = k^p$. Its value group is $p\Gamma$, which has the rational rank $m$. Its residue field lies between $k$ and the residue field $k$ of $\mathbb{F}$. Let $(T, X)$ be a rational coordinate system of $\mathbb{F}$. The map $\operatorname{Fr}$ maps $k(T, X)$ onto $k(T^p, X^p)$, because $k$ is perfect. A polynomial relation among $T^p, X^p$ over $k$ is the $p$-th power of a polynomial relation among $T, X$ over $k$, so $T^p, X^p$ are algebraically independent over $k$. For $z \in \mathbb{F}$ and $e \in k(T, X)$ we have $\nu(z^p - e^p) = p\nu(z - e)$, so $k(T^p, X^p)$ is dense in $\mathbb{F}^p$. The values $p\nu(X_i)$ are linearly independent over $\mathbb{Q}$. The map $\operatorname{Fr}$ maps $\mathbb{F}^p$ onto $\mathbb{F}^{p^2}$, so $[\mathbb{F}^p : \mathbb{F}^{p^2}] = [\mathbb{F} : \mathbb{F}^p] = p^{m+1}$.

The field $E$ is finite over $\mathbb{F}^p$. Put $E_0 = \mathbb{F}^p$. If $E_j \ne E$, choose $e_{j+1} \in E$ with $e_{j+1} \notin E_j$, and put $E_{j+1} = E_j(e_{j+1})$. This stops with $E_n = E$. We show by induction that each $E_j$ is a rational complete field of rational rank $m$ of the analytic regime. This holds for $j = 0$. Let it hold for $E_j$. Put $s = e_{j+1}^p$. Then $s \in \mathbb{F}^p \subseteq E_j$. If $s = c^p$ with $c \in E_j$, then $e_{j+1} = c$, because the Frobenius map of $\mathbb{F}$ is injective, and this is false. So $s \notin E_j^p$. By (P2), $E_{j+1} = E_j(e_{j+1})$ is isomorphic to $E_j(s^{1/p})$ as a valued field over $E_j$. By (UP) for $E_j$, the field $E_{j+1}$ is a rational complete field of rational rank $m$. It is finite over $\mathbb{F}^p$, so $[E_{j+1} : E_{j+1}^p] = [\mathbb{F}^p : \mathbb{F}^{p^2}] = p^{m+1}$ by Lemma 6.2.1. So $E_{j+1}$ is of the analytic regime.

Conversely, assume the condition, and let $\mathbb{F}$ and $s \in \mathbb{F} \setminus \mathbb{F}^p$ be as in (UP). In an algebraic closure of $\mathbb{F}$ let $\mathbb{G} = \mathbb{F}^{1/p}$ be the field of the elements $a$ with $a^p \in \mathbb{F}$, and put $\nu'(a) = \nu(a^p)/p$. This is a valuation of $\mathbb{G}$ that extends $\nu$. The map $a \mapsto a^{1/p}$ is an isomorphism of fields $\mathbb{F} \to \mathbb{G}$ with $\nu'(a^{1/p}) = \nu(a)/p$, and it maps $k$ onto $k$. As in the first part, $\mathbb{G}$ is a rational complete field of rational rank $m$ of the analytic regime, with the rational coordinate system $(T^{1/p}, X^{1/p})$, and $\mathbb{G}^p = \mathbb{F}$. The field $E = \mathbb{F}(s^{1/p})$ lies in $\mathbb{G}$, and $\mathbb{G}^p \subseteq E \subseteq \mathbb{G}$. By the condition for $\mathbb{G}$, $E$ with the restriction of $\nu'$ is a rational complete field of rational rank $m$. By (P2) this restriction is the valuation of $\mathbb{F}(s^{1/p})$ in (UP). So $s \in \mathcal{S}$. $\square$

**Problem 6.12.17 (polynomials in the open class).** Let $m \ge 3$, let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime with $\dim_{\mathbb{F}_p}\Gamma/p\Gamma < m$, and let $(T, X)$ be a rational coordinate system of $\mathbb{F}$. Show that each $s \in k[T, X]$ with $s \notin k[T^p, X^p]$ lies in $\mathcal{S}$.

Status: solved by Theorem 7.14.1, part 2, which proves (UP$_m$) for each $m \ge 1$, so $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. An element $s \in k[T, X]$ with $s \notin k[T^p, X^p]$ is not in $\mathbb{F}^p$ by Proposition 6.12.11, part 1, so it lies in $\mathcal{S}$. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The problem was open when this section was written, and we keep its statement and the text after it as they were. Lean proves (UP$_m$) for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035).

This statement is not in Lean.

By Corollary 6.12.2, part 1, and Proposition 6.12.11, part 2, a solution of Problem 6.12.17 for all such $\mathbb{F}$ with a given $m$ is the same as a solution of Problem 6.11.13 for this $m$. This uses Proposition 6.12.1, part 2, with the status of Theorem 5.1.1. By this section and Section 6.11 an element $s \in \mathbb{F} \setminus \mathbb{F}^p$ lies in $\mathcal{S}$ in each of these cases: $\nu(s - b^p) \notin p\Gamma$ for some $b$ (Proposition 6.11.11, part 5); $s = b^p + c^p\zeta^vu$ for a positive rational coordinate system $\zeta$, a unit $u$ of $k[[\zeta]]$ and $v \notin p\mathbb{Z}^{m+1}$ (Proposition 6.12.7); $s$ has order one in the sense of Proposition 6.12.9 for a positive system; $s$ lies in the closure of $k(X')$ for a rational coordinate system $(T', X')$ (Proposition 6.12.10); one step through a good ring reaches one of these cases (Proposition 6.12.13); $ds \in \mathbb{F}\omega$ as in Lemma 6.12.15, part 2; and $s$ is the image of such an element under an automorphism of the valued field $\mathbb{F}$ over $k$ (Proposition 6.11.11, part 1).

### What this section does not prove

- It does not solve Problem 6.11.13 or Problem 6.12.17. It does not prove (UP) for any $m \ge 3$.
- It does not decide the elements of order one whose linear part has nonzero coefficients only at the $X_i$ with $q_i = 0$, or the elements with no linear part.
- It gives no invariant that becomes smaller along the iteration of Remark 6.12.14, and it does not show that the iteration reaches the distance to $\mathbb{F}^p$.
- It does not decide the converse question after Lemma 6.12.15, and it does not show that the sufficient conditions after Problem 6.11.13 and after Remark 6.12.14 are necessary.
- It does not show that the elements of $\mathcal{S}$ that it gives are dense in $\mathbb{F} \setminus \mathbb{F}^p$.
- It does not prove HR($F$) for any field of the Setting with $d = m + 1$ for which HR($F$) was open. It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.
- The theorem numbers of [Mat] that this section quotes were not compared with the book.

### Status

- Propositions 6.12.1, 6.12.4, 6.12.7, 6.12.9, 6.12.10, 6.12.11 and 6.12.13, Corollary 6.12.2 and Lemmas 6.12.3, 6.12.6, 6.12.12 and 6.12.15 are claims with a written proof. They had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. No outside expert has read them, and they are not in a journal.
- These parts are new in this text and had no check by a second person: the example after Corollary 6.12.2, the example in Remark 6.12.8, Proposition 6.12.16, the proof of Lemma 6.12.12 through the completion of $S$, and the shorter proof of Proposition 6.12.10.
- Proposition 6.12.1, part 2, and so Corollary 6.12.2, part 1, and the link between Problem 6.12.17 and Problem 6.11.13, depend on Theorem 5.1.1. When $\Gamma$ is finitely generated, Proposition 6.12.1, part 2, is proved in Lean by a route that does not use Theorem 5.1.1 (tamnd/singularity-lean#834). The open class has a value group that is not finitely generated (Corollary 6.12.2, part 2), so this Lean proof does not touch the open class. The open class is treated in Lean by the route of Section 7.12, which proves (UP$_m$) with no named hypothesis (tamnd/singularity-lean#1025, tamnd/singularity-lean#1035). Proposition 6.12.13 and Remark 6.12.14 depend on Proposition 3.50.7 and Lemma 3.50.6. Through these, the results depend on Theorem 3.47.2, in case (a) when $\Gamma$ is not finitely generated, and by Corollary 6.12.2 this is the case for each field of the open class. The project knows no literature support for this case.
- The quoted facts are the facts (F1) to (F5), the structure theorem of Cohen [Mat, Theorem 29.4], and the lattice lemma (Volume 5, Lemma 2.1.4).
- Problem 6.12.17 is open, and so is Problem 6.11.13.
- In Lean, Proposition 6.12.1, part 1, is proved (tamnd/singularity-lean#690), and so is part 2 when $\Gamma$ is finitely generated (tamnd/singularity-lean#834). Lemma 6.12.3, part 1, is proved too (tamnd/singularity-lean#894). Nothing else in this section is in Lean. In particular, Lemma 6.12.3, part 2, and Proposition 6.12.4 are not in Lean. The map has no nodes for these statements yet.

### Notes and references

The ring $k[[T, X]]$ of Lemma 6.12.3 lies in the rational complete field $\mathbb{F}$, and its fraction field contains the dense subfield $k(T, X)$. Lemma 6.12.12 shows that the good rings of Section 3.50 live in such power series rings. We know no source for the statements of this section in this form. This was not checked against the literature in full, and it does not show that they are new.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and the fundamental inequality, through (F1) and (F4).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 29.4 (the structure theorem of Cohen) in Lemma 6.12.3, Theorem 8.4 through Step 1 of the proof of Proposition 3.50.5, and Theorem 26.5 (the module of differentials of a field with a $p$-basis) in a comment before Lemma 6.12.15. The theorem numbers 29.4 and 26.5 were not compared with the book.
